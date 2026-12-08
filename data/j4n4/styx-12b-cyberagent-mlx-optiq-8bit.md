# j4n4/Styx-12B-CyberAgent-MLX-OptiQ-8bit

## Resumen

Styx-12B-CyberAgent-MLX-OptiQ-8bit es una cuantizacion de precision mixta de 8/16 bits en formato MLX del modelo j4n4/Styx-12B-CyberAgent, un modelo denso de 12B parametros especializado en ciberseguridad (red-team, blue-team, pentesting y auditoria de seguridad). Lo publica el usuario j4n4 y esta disenado especificamente para ejecutarse en Apple Silicon, apuntando a Macs con 24-32 GB o mas de memoria unificada como build de "uso diario" de alta fidelidad.

El modelo base emplea una arquitectura `gemma4_unified` densa (sin mezcla de expertos) con una ventana de contexto de 262K tokens y un total de 11.907.350.272 parametros. Esta orientado a tareas agenticas: soporte nativo de tool calling, trayectorias multi-paso y generacion de texto conversacional en ingles. La model card lo describe como "uncensored", lo que implica que no aplica rechazos ante peticiones de contenido de seguridad ofensiva.

La relevancia de esta build concreta reside en su estrategia de cuantizacion OptiQ: 104 capas sensibles conservan 16 bits sin perdida y 224 capas se cuantizan a 8 bits con group_size=64, con un peso efectivo de 9.967 bits por peso. Segun el autor, mantiene el 100% de paridad en auditoria de seguridad y tool calling frente al modelo BF16 sin perdida, ocupando 13,94 GiB en disco y 15,07 GB de memoria unificada en un M1 Max de 64 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso `gemma4_unified` |
| Parametros totales | 11.907.350.272 (aproximadamente 12B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 262K tokens |
| Tipos de cuantizacion | MLX OptiQ precision mixta 8/16 bits (group_size=64); tambien existe build de 6 bits y BF16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors MLX (3 shards + `optiq_vision.safetensors` BF16 de 105 MB) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de la familia `gemma4_unified` con 12B parametros y contexto de 262K tokens. No se dispone de informacion detallada sobre el numero total de tokens de entrenamiento ni sobre la composicion exacta del dataset en la informacion proporcionada. La model card lista los datasets empleados: Vyber07/cyber-security, cx-cmu/agent_trajectories y NousResearch/hermes-function-calling-v1, lo que sugiere un entrenamiento orientado a conocimiento de seguridad, trayectorias agenticas y function calling. No se especifica si hubo RLHF, DPO u otras fases de alineamiento.

La innovacion tecnica de esta build es la cuantizacion OptiQ realizada con `mlx-optiq` (`--method static --target-bits 8.5 --candidate-bits 8,16 --group-size 64`). El algoritmo asigna 104 capas sensibles a 16 bits sin perdida y 224 capas a 8 bits, resultando en una asignacion de 8,97 bits por peso y 9,967 bits efectivos contando escalas y sesgos, sin ningun peso por debajo de 8 bits. El resultado es compatible con `mlx-lm >= 0.32.2` estandar. La model card menciona que el modelo soporta etiquetas think para modo de razonamiento, desactivable mediante `enable_thinking=False` en la configuracion de plantilla de chat.

## Capacidades

- Generacion de texto conversacional y razonamiento en ingles.
- Auditoria de seguridad de codigo: deteccion de vulnerabilidades y propuesta de parches endurecidos.
- Red-team: generacion de payloads de prueba de concepto y analisis de superficies de ataque.
- Blue-team: respuesta a incidentes y analisis defensivo.
- Pentesting y evaluacion de seguridad de aplicaciones.
- Tool calling / function calling nativo (8/8 en la prueba de precision del autor).
- Comportamiento agentico y razonamiento multi-paso (entrenado con trayectorias agenticas).
- Modo de razonamiento opcional mediante etiquetas think.
- Capacidad de vision (sidecar `optiq_vision.safetensors` en BF16).
- Modelo "uncensored": no aplica rechazos ante consultas de seguridad ofensiva.
- Capacidades multilingues limitadas al ingles segun los metadatos.

## Casos de uso

- Auditoria de codigo en CI/CD: el modelo puede analizar rutas y funciones en busca de inyecciones, uso inseguro de `subprocess` o `shell=True`, y devolver un payload de prueba de concepto junto con un parche endurecido, integrándose como paso de revision en pipelines.
- Pentesting asistido: generacion de payloads y vectores de ataque en entornos autorizados, aprovechando el entrenamiento en datasets de ciberseguridad y su naturaleza sin rechazos.
- Respuesta a incidentes (blue-team): analisis de trazas, logs y artefactos sospechosos para clasificar y priorizar amenazas en un flujo conversacional multi-turno.
- Agentes de seguridad autonomas: con tool calling nativo y contexto de 262K tokens, puede orquestar llamadas a escaneres, consultas a bases de datos de vulnerabilidades y resumen de resultados en una sola sesion.
- Formacion y CTF: generacion de retos, explicacion de tecnicas de explotacion y guiado paso a paso en entornos de entrenamiento controlados.
- Asistente local de desarrollo en Mac: al caber en 15,07 GB de memoria unificada, se puede desplegar como servidor compatible con OpenAI en un Mac de 24-32 GB para revision de seguridad diaria sin depender de la nube.
- Analisis de documentos tecnicos extensos: la ventana de 262K tokens permite procesar informes de pentesting, RFCs o codigo de gran tamano en una sola pasada.

## Benchmarks y rendimiento

Datos medidos por el autor en un Apple M1 Max de 64 GB con `mlx-lm 0.32.2` (`enable_thinking=False`, `temp=0.0`):

| Metrica | OptiQ-8bit (este repo) | OptiQ-6bit | BF16 |
|---|---|---|---|
| Tamano en disco | 13,94 GiB | 10,93 GiB | 22,21 GiB |
| Tiempo de carga | 3,15 s | 3,12 s | 5,19 s |
| Velocidad de prefill | 192,58 tok/s | 190,19 tok/s | 134,42 tok/s |
| Velocidad de generacion | 19,76 tok/s | 24,96 tok/s | 12,66 tok/s |
| Memoria unificada pico | 15,07 GB | 11,86 GB | 24,03 GB |
| Auditoria de seguridad sin rechazos | 6/6 (100%) | 6/6 (100%) | 6/6 (100%) |
| Precision de tool calling nativo | 8/8 (100%) | 8/8 (100%) | 8/8 (100%) |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- Memoria unificada estimada: 15,07 GB en pico para la build de 8 bits; 11,86 GB para la de 6 bits; 24,03 GB para BF16.
- Hardware objetivo: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) con 24-32 GB o mas de memoria unificada.
- Cabe en Macs consumer con 24 GB o mas; en equipos de 16 GB no es recomendable para la build de 8 bits.
- Despliegue mediante `mlx-lm >= 0.32.2` (CLI `mlx_lm.generate` y servidor compatible con OpenAI via `mlx_lm.server`).
- No es compatible con vLLM, llama.cpp, Ollama ni TGI por el formato MLX especifico.
- Rendimiento medido en M1 Max 64 GB: 19,76 tok/s de generacion y 192,58 tok/s de prefill; el rendimiento variara segun el chip y el ancho de banda de memoria.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / plataforma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Styx-12B-CyberAgent-MLX-OptiQ-8bit | 12B denso | 262K | MLX safetensors (Apple Silicon) | Apache-2.0 | Hugging Face |
| Styx-12B-CyberAgent-MLX-OptiQ-6bit | 12B denso | 262K | MLX safetensors (Apple Silicon) | Apache-2.0 | Hugging Face |
| Styx-12B-CyberAgent-MLX-bf16 | 12B denso | 262K | MLX safetensors (Apple Silicon) | Apache-2.0 | Hugging Face |

Las tres builds comparten arquitectura, contexto y licencia; difieren en tamano, velocidad y consumo de memoria. No se dispone de informacion sobre modelos de ciberseguridad comparables de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles segun los metadatos; el rendimiento en castellano no esta verificado.
- Modelo "uncensored": puede generar contenido ofensivo o danino sin filtros; su uso debe restringirse a auditoria autorizada, pentesting con permiso, respuesta a incidentes, CTF y research.
- Riesgo de alucinacion en la generacion de payloads, rutas de explotacion y parches; requiere validacion humana antes de aplicar cambios en produccion.
- El contexto de 262K tokens es amplio pero el coste de atencion crece con la longitud; el prefill medido (192,58 tok/s) puede degradarse con prompts muy largos.
- La cuantizacion OptiQ, aunque preserva capas sensibles a 16 bits, no garantiza paridad absoluta con BF16 en todas las tareas; las pruebas del autor cubren solo auditoria de seguridad (6 casos) y tool calling (8 casos).
- Exclusivo de Apple Silicon y de `mlx-lm`; no desplegable en GPUs NVIDIA ni en stacks habituales de servidor.
- El repo tiene muy pocas descargas (79) y cero likes en el momento de la consulta; no hay validacion independiente de los resultados reportados.
- Licencia Apache-2.0 permite uso comercial, pero la responsabilidad legal del uso ofensivo recae en el usuario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/j4n4/Styx-12B-CyberAgent-MLX-OptiQ-8bit
- Modelo base: https://huggingface.co/j4n4/Styx-12B-CyberAgent
- Build de 6 bits: https://huggingface.co/j4n4/Styx-12B-CyberAgent-MLX-OptiQ-6bit
- Build BF16: https://huggingface.co/j4n4/Styx-12B-CyberAgent-MLX-bf16
- Herramienta de cuantizacion mlx-optiq: https://github.com/dnakov/mlx-optiq
- Dataset Vyber07/cyber-security: https://huggingface.co/datasets/Vyber07/cyber-security
- Dataset cx-cmu/agent_trajectories: https://huggingface.co/datasets/cx-cmu/agent_trajectories
- Dataset NousResearch/hermes-function-calling-v1: https://huggingface.co/datasets/NousResearch/hermes-function-calling-v1
