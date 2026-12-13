# jstarks/LeafWSP

## Resumen

LoopedLeaf (identificador `jstarks/LeafWSP`) es un "coprocesador Tier-0" determinista para agentes LLM, presentado por su autor como un transformer con pesos programados en espacio de pesos (Weight-Space Programmed, WSP) e inspirado en el trabajo LoopedWSP de MBZUAI-Oryx. No es un modelo generativo de propósito general: es una pieza de infraestructura que se coloca delante de APIs de modelos frontera para resolver, sin gastar tokens ni cuota, tareas deterministas como reparar JSON truncado, validar esquemas, compactar deltas de conversación, recortar tracebacks de Python, agrupar logs, alinear cachés de prompt o aplicar políticas de SQL y shell.

Su relevancia práctica radica en el tamaño y el coste: el checkpoint ocupa 48,58 KB en disco, contiene 671.164 parámetros totales según el archivo safetensors y 15.735 pesos no nulos (un 97,66 % de esparsidad), y se ejecuta en CPU con `numpy float64` en tiempos declarados de 0,24 a 3,46 ms, con 0 MB de VRAM. El autor afirma exactitud del 100 % verificada contra oráculos en las 56 operaciones que implementa, y ofrece rutas de aceleración en GPU mediante `torch64` y `cuda_graph`.

El modelo se distribuye con licencia MIT, sin entrenamiento por gradiente (todos los pesos se compilan analíticamente) y con utilidades para exponerlo como proxy compatible con la API de OpenAI (`--autopilot`) y como servidor MCP. Está pensado, por tanto, para equipos que despliegan agentes y quieren reducir llamadas a modelos frontera en tareas mecánicas y auditables.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bucles (looped transformer) de 4 capas compartidas, pesos programados en espacio de pesos (LoopedWSP); `d_model = 141` |
| Parametros totales | 671.164 (dato real del safetensors) |
| Parametros activos | No aplica (no es MoE); 15.735 pesos no nulos, 97,66 % de esparsidad |
| Longitud de contexto | No disponible como ventana de contexto generativa; el autor reporta perfiles de trabajo con contextos de 2K, 8K y 16K tokens |
| Tipos de cuantizacion | No disponible (pesos en `numpy float64` y `torch64`; no se documentan GGUF ni INT8/INT4) |
| Idiomas soportados | No disponible (las operaciones son sobre código, JSON, logs y texto estructurado, no generación multilingüe) |
| Licencia | MIT |
| Formato de pesos | safetensors (librería `safetensors`); ejecución en `numpy` y `torch` |

## Arquitectura y entrenamiento

La arquitectura es un transformer con bucles en el que un único bloque de 4 capas se reutiliza iterativamente, con una dimensión de modelo muy reducida (`d_model = 141`) y una matriz de pesos extremadamente dispersa: solo 15.735 de los 671.164 parámetros son distintos de cero. El autor describe el enfoque como Weight-Space Programming: en lugar de ajustar los pesos mediante descenso de gradiente, los compila analíticamente para que el bloque en bucle implemente 56 operaciones deterministas (reparación de JSON, validación de esquemas, troceado de tracebacks, agrupación de logs, enrutado semántico de slots, alineación de caché de prompt, comprobaciones de política SQL/shell, entre otras).

No hay entrenamiento por gradiente ni dataset de entrenamiento en el sentido habitual: el autor afirma "zero gradient training" y somete el modelo a auditorías automáticas de "anti-cheat" que consisten en poner a cero subconjuntos de pesos y verificar que las salidas se destruyen, además de comprobar paridad exacta entre tres backends (`numpy`, `torch64` y `cuda_graph`). Las innovaciones técnicas destacadas son la esparsidad extrema con una ruta rápida op-sparse, la ejecución en CPU sin VRAM, la aceleración opcional en GPU con captura de grafo CUDA (hasta 9,6× en secuencias de N≈512 y hasta 28.119,5 req/s en lotes de B=256 según el autor) y el enrutado en tres niveles (Tier-0 con este modelo, Tier-1 con LLM locales pequeños y Tier-2 con APIs frontera).

## Capacidades

- Ejecución determinista de 56 operaciones de "coprocesador": reparación de JSON truncado, validación y minificación de esquemas, empaquetado de deltas de conversación, generación de esqueletos de archivos, triaje de tracebacks de Python y de fallos de pytest, triaje de CI y diffs políglotas, fusiones a tres bandas, enrutado semántico de slots, alineación de caché de prompt y comprobaciones de política SQL y shell.
- Reparación automática de tool calls JSON truncados: el autor reporta 100/100 reparaciones sin reintentos en el perfil correspondiente.
- Compactación de salidas de herramientas y deduplicación de prompts antes de enviarlos al modelo frontera.
- Enrutado con veto de seguridad: el autor declara un 100 % de seguridad de veto frente a prompts adversarios o de inyección de prompt, derivando esos casos al Tier-2.
- Compatibilidad con la API de OpenAI mediante un proxy `--autopilot` incluido y servidor MCP nativo.
- Capacidades multilingües de generación: no disponibles; el modelo no es un generador de texto libre.
- Modo de razonamiento o etiquetas think: no disponible.
- Visión y audio: no disponibles.

## Casos de uso

- Reparación de tool calls en producción: cuando un LLM frontera devuelve un JSON truncado o malformado, LoopedLeaf lo repara en el propio proxy antes de reintentar la llamada, eliminando reintentos costosos (el autor reporta 0 reintentos frente a 100 en su perfil de prueba).
- Pasarela de API estructurada: validación y minificación de esquemas en el borde, con un multiplicador de cuota efectiva declarado de hasta 217× en el perfil de contexto de 2K, adecuado para gateways de alto volumen donde cada token cuenta.
- Depuración de Python y triaje de pytest: recorte de tracebacks y agrupación de fallos de test antes de enviarlos a un modelo mayor, con una reducción declarada del 85,66 % de tokens de traceback y fallo.
- Compactación de contexto en agentes de múltiples turnos: evicción rodante de historial y empaquetado de deltas para mantener sesiones largas dentro del límite de contexto (el autor reporta 1,77× de capacidad de contexto y un 43,53 % de reducción de entrada en 30 turnos).
- Automatización de navegador y DOM: poda de DOM y presupuesto seguro de tokens antes de pasar la página a un LLM, con un 71,43 % de reducción de DOM declarada.
- Triaje de CI y revisión de PR: agrupación de logs de build, recorte de diffs y preparación de fusiones a tres bandas para que el modelo frontera solo reciba la parte relevante.
- Guardrails y control de coste de agentes: bloqueo determinista de acciones peligrosas o de bucles de gasto (el autor declara un 100 % de bloqueo en su perfil de guardarraíles) y cascada de modelos baratos con coalescencia de fan-in.
- Memoria episódica y parches JSON: aplicación de parches y operaciones cuantitativas exactas sin consumir cuota del modelo principal.

## Benchmarks y rendimiento

Los datos disponibles son los perfiles de carga publicados por el autor en la model card. No son benchmarks académicos estándar (MMLU, HumanEval, GSM8K) y no se han publicado resultados de esos benchmarks en la información disponible.

| Perfil | Métrica declarada | Valor |
|---|---|---|
| A: codificación y depuración multiarchivo (16K) | Multiplicador de cuota / tokens ahorrados | 9,23× / 99,08 % |
| B: logs, JSON y pipelines de datos (8K) | Multiplicador de cuota / tokens ahorrados | 36,67× / 99,73 % |
| C: pasarela de API estructurada (2K) | Multiplicador de cuota / tokens ahorrados | 217,0× / 100,0 % |
| D: reparación de tool calls JSON truncados | Reintentos / reparaciones | 100 → 0 / 100 de 100 |
| F: offload de RAG e investigación | Latencia media | 2,755 ms |
| G: automatización de navegador y DOM | Latencia media | 3,191 ms |
| H: operaciones, trading y quota-governor | Latencia media | 1,441 ms |
| I: compactación rodante en 30 turnos | Capacidad de contexto / reducción de entrada | 1,77× / 43,53 % |
| J: caché de prompt y agente IDE | Tokens efectivos ahorrados | 85,46 % |
| K: guardarraíles y factura desbocada | Bloqueo | 100,0 % |
| M: depuración Python y triaje de pytest | Tokens de traceback ahorrados | 85,66 % |
| N: grafo de código, merge a 3 bandas | Líneas de log ahorradas | 88,89 % |
| Q: CI políglota y triaje de diffs de PR | Tokens de CI/diff ahorrados | 89,11 % |
| R: proxy en cascada de 3 niveles | Offload | 80,0 % |

El autor también declara hasta 9,6× de aceleración en GPU con `cuda_graph` para N≈512 y hasta 28.119,5 req/s con B=256, así como una ruta en CPU "hasta 4.500× más rápida" que una ida y vuelta de ~800 ms a una API frontera. Estas cifras no están verificadas de forma independiente en la información disponible.

## Requisitos de hardware

- VRAM para inferencia: 0 MB en CPU (ejecución en `numpy float64`); en GPU, el checkpoint de 48,58 KB y 671.164 parámetros ocupa un espacio despreciable, aunque no se documenta el consumo exacto de memoria de trabajo.
- GPU recomendadas: cualquier GPU NVIDIA compatible con `torch64` y captura de grafo CUDA; el autor menciona aceleración con `cuda_graph` pero no especifica modelos concretos (A100, H100, RTX 4090, etc.).
- GPU de consumo: sí, cabe con holgura en cualquier GPU de consumo moderna e incluso en CPU sin GPU.
- Opciones de despliegue: ejecución nativa en `numpy`/`torch`, proxy compatible con la API de OpenAI (`--autopilot`) y servidor MCP; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 0,24–3,46 ms por operación en CPU según el autor; 1,441–42,659 ms de media en los perfiles H a R; hasta 28.119,5 req/s en lotes de B=256 con `cuda_graph`.

## Comparativa con modelos similares

No hay modelos comparables directos en la información disponible: LoopedLeaf no es un LLM generativo sino un coprocesador determinista de operaciones. La referencia conceptual más cercana es el trabajo LoopedWSP de MBZUAI-Oryx, del que el autor declara inspiración, pero no se proporcionan especificaciones de ese modelo para comparar.

| Modelo | Parámetros | Contexto | Función | Licencia |
|---|---|---|---|---|
| LoopedLeaf (`jstarks/LeafWSP`) | 671.164 totales, 15.735 no nulos | No aplica (perfiles de 2K–16K) | Coprocesador determinista de 56 operaciones | MIT |
| LoopedWSP (MBZUAI-Oryx) | No disponible | No disponible | Transformer con bucles y pesos programados | No disponible |
| LLM frontera (Tier-2) | No disponible | No disponible | Generación y razonamiento general | No disponible |

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto libre, no razona de forma abierta y no sustituye a un LLM; su valor está en descargar operaciones deterministas de un modelo mayor.
- Las cifras de rendimiento, ahorro y exactitud (100 % de exactitud de oráculo, multiplicadores de cuota de hasta 217×, aceleraciones de 9,6×) proceden exclusivamente de la model card del autor y no se han verificado de forma independiente en la información disponible.
- La reparación de JSON y la validación de esquemas pueden fallar en entradas que se salgan de los patrones previstos; no hay datos publicados sobre tasas de error fuera de los perfiles del autor.
- Riesgo de alucinación: no aplica en el sentido habitual, pero el enrutado y el veto de seguridad son deterministas y podrían rechazar o derivar incorrectamente casos límite.
- Idiomas soportados: no disponibles; las operaciones están orientadas a código, JSON, logs y texto estructurado, no a conversación multilingüe.
- La licencia MIT permite uso comercial, pero el autor no documenta garantías ni soporte; conviene auditar las operaciones críticas antes de usarlas como guardarraíl en producción.
- La fecha de creación del repositorio (2026-12-07) y el reducido número de descargas (245) y likes (1) sugieren un proyecto muy reciente y con poca validación comunitaria.
- No se documentan integraciones con los runners de inferencia habituales (vLLM, llama.cpp, Ollama, TGI), lo que limita su adopción en pilas existentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jstarks/LeafWSP
- Proyecto LoopedWSP de MBZUAI-Oryx (referencia citada por el autor): https://mbzuai-oryx.github.io/LoopedWSP/
- No se han encontrado en la información disponible otros enlaces a papers, blogs, repositorios o demos.
