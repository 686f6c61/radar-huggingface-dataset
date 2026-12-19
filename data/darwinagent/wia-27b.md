# darwinagent/WIA-27B

## Resumen

WIA-27B es un modelo de lenguaje de 27.320.697.856 parámetros (aproximadamente 27,3 mil millones) desarrollado por el proyecto World Intelligence Agent (WIA) y publicado bajo el identificador `darwinagent/WIA-27B` en Hugging Face. No es un asistente conversacional generalista: es un *world model* de texto (sin cadena de pensamiento, "No Cot") entrenado para predecir observaciones condicionadas por acciones en siete dominios de agente digital: Android, MCP, sistema operativo de escritorio, búsqueda, ingeniería de software (SWE), terminal y web.

El modelo parte de un backbone Qwen3.5 de 27B y se entrena en tres fases: WIA-CPT (preentrenamiento continuado), WIA-SFT con observaciones únicamente y RL de world model basado en GSPO (WIA-WM). Su propósito declarado es la evaluación de world models, la generación de datos sintéticos para entrenamiento de agentes y el *test-time action lookahead* (simular el resultado de una acción antes de ejecutarla). Es relevante ahora porque propone una alternativa abierta a los modelos propietarios en una tarea emergente —predecir el estado siguiente de un entorno digital— con resultados competitivos en el benchmark propio WIA-Bench.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (backbone Qwen3.5), tipo `qwen3_5_text` |
| Parámetros totales | 27.320.697.856 (≈27,3B) |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (el repo distribuye safetensors en precisión completa; no se documentan cuantizaciones oficiales) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | No disponible |
| Formato de pesos | Safetensors (librería `transformers`, requiere `transformers>=5.8.0`) |
| Tamaño del repositorio | 54,7 GB |
| Pipeline | `text-generation` |
| Tags | world-model, digital-agents, qwen3.5, wia, conversational, endpoints_compatible |

## Arquitectura y entrenamiento

WIA-27B es un transformer denso inicializado desde un backbone Qwen3.5 de 27B. El entrenamiento se organiza en tres etapas documentadas en la model card: WIA-CPT (preentrenamiento continuado sobre datos de interacción agente-entorno), WIA-SFT (ajuste supervisado con observaciones únicamente, es decir, el modelo aprende a predecir la observación siguiente sin generar trazas de razonamiento) y WIA-WM (RL de world model basado en GSPO, *Group Sequence Policy Optimization*). El resultado es un modelo "No Cot" que emite directamente la observación predicha en lugar de un razonamiento intermedio.

El entrenamiento cubre siete dominios de entorno digital (Android, MCP, OS de escritorio, Search, SWE, Terminal y Web), y la evaluación se realiza con un juez externo (`DeepSeek-V4-Pro`) sobre el benchmark WIA-Bench en sus variantes *out-of-distribution* (OOD) e *in-distribution* (ID). No se detallan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo etapas adicionales de DPO o RLHF fuera del RL de world model descrito.

## Capacidades

- Predicción de observaciones condicionadas por acciones en siete dominios: Android, MCP, sistema operativo de escritorio, búsqueda web, ingeniería de software, terminal y web.
- Modelado de mundo (*world model*) para *test-time action lookahead*: simular el resultado probable de una acción antes de ejecutarla.
- Generación de datos sintéticos para entrenamiento de agentes digitales.
- Evaluación de world models mediante el benchmark WIA-Bench (OOD e ID).
- Modo "No Cot": produce la observación directamente, sin cadena de pensamiento explícita.
- Capacidad conversacional básica (tag `conversational`), aunque el autor advierte explícitamente que no es un asistente de chat generalista.
- Compatibilidad con endpoints (`endpoints_compatible`), lo que facilita su despliegue como servicio de inferencia.
- Soporte multilingüe limitado al inglés.

## Casos de uso

- **Simulación de acciones en agentes de escritorio**: antes de ejecutar un clic o un comando en un entorno OS, el modelo predice la observación resultante (ventana, diálogo, cambio de estado) y permite descartar acciones con alto riesgo de fallo.
- **Generación de datos sintéticos para entrenar agentes**: el modelo produce trayectorias de observación realistas en dominios como Android, Terminal o Web, que se usan para aumentar datasets de SFT o RL de agentes sin necesidad de interactuar con entornos reales.
- **Evaluación de world models**: WIA-27B sirve como referencia y como sujeto de evaluación en WIA-Bench (OOD e ID), permitiendo comparar arquitecturas y estrategias de entrenamiento en la tarea de predicción de observaciones.
- **Lookahead en pipelines de agentes SWE**: en un flujo de edición de código y ejecución de tests, el modelo predice la salida esperada de un comando o de un parche antes de aplicarlo, lo que ayuda a filtrar acciones costosas o destructivas.
- **Automatización de búsqueda y navegación web**: dado un estado de página y una acción (clic, consulta, scroll), el modelo estima la página o resultado siguiente, útil para planificación de agentes web y para depurar fallos de navegación.
- **Orquestación de herramientas MCP**: el modelo predice la respuesta de una llamada a una herramienta MCP a partir de su descripción y del estado actual, lo que permite validar secuencias de llamadas antes de ejecutarlas contra el servidor real.
- **Depuración de terminales y entornos de línea de comandos**: simular la salida de un comando en un terminal para anticipar errores de sintaxis, permisos o rutas antes de lanzarlo en producción.

## Benchmarks y rendimiento

Resultados de WIA-Bench OOD (escala 0-100, juez `DeepSeek-V4-Pro`; `Avg` ponderado por muestras, `MAvg` media macro sobre siete dominios):

| Modelo | Android | MCP | OS | Search | SWE | Terminal | Web | Avg | MAvg |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| WIA-WM-27B | 50,51 | 52,53 | 63,42 | 46,36 | 59,92 | 60,73 | 54,52 | 55,45 | 55,43 |
| Qwen3.5-27B (base) | 47,84 | 42,56 | 64,29 | 33,75 | 48,10 | 55,09 | 52,78 | 49,15 | 49,20 |
| Qwen-AgentWorld | 47,43 | 42,63 | 64,21 | 45,02 | 56,31 | 57,22 | 53,68 | 52,87 | 52,36 |
| GPT-5.6-sol | 49,39 | 45,75 | 59,70 | 39,99 | 58,61 | 63,63 | 55,00 | 53,58 | 53,15 |
| Claude-Opus-4.8 | 48,98 | 53,97 | 63,02 | 39,10 | 58,15 | 57,93 | 55,26 | 53,40 | 53,77 |
| DeepSeek-V4-Pro | 47,87 | 43,92 | 61,93 | 38,77 | 51,14 | 57,77 | 52,63 | 50,73 | 50,57 |

Resultados de WIA-Bench ID:

| Modelo | Android | MCP | OS | Search | SWE | Terminal | Web | Avg | MAvg |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| WIA-WM-27B | 43,21 | 67,74 | 35,28 | 88,54 | 66,24 | 80,85 | 73,84 | 66,41 | 65,10 |
| Qwen3.5-27B (base) | 41,24 | 57,26 | 32,09 | 45,92 | 43,77 | 57,37 | 64,72 | 48,91 | 48,91 |
| Qwen-AgentWorld | 39,03 | 56,99 | 32,49 | 63,68 | 45,60 | 61,33 | 64,54 | 52,51 | 51,95 |
| GPT-5.6-sol | 43,62 | 61,02 | 33,08 | 50,66 | 53,11 | 59,96 | 62,38 | 52,04 | 51,98 |
| Claude-Opus-4.8 | 41,59 | 59,08 | 33,00 | 63,50 | 56,46 | 65,91 | 66,21 | 55,76 | 55,11 |
| DeepSeek-V4-Pro | 41,54 | 59,06 | 32,31 | 55,72 | 45,65 | 55,51 | 64,51 | 50,76 | 50,61 |

En OOD, WIA-WM-27B obtiene 55,45 de media ponderada, superando a GPT-5.6-sol (53,58) y Claude-Opus-4.8 (53,40). En ID alcanza 66,41, con ventajas notables en Search (88,54) y Terminal (80,85). La mejora frente a su backbone Qwen3.5-27B es de +6,30 puntos en OOD y +17,50 en ID.

## Requisitos de hardware

- **VRAM estimada para inferencia**: en FP16/BF16, aproximadamente 54-60 GB solo para los pesos (27,3B × 2 bytes), más overhead de activaciones y KV cache. En cuantización de 8 bits, alrededor de 28-32 GB; en 4 bits, alrededor de 15-18 GB. No se publican cuantizaciones oficiales, por lo que estos valores son estimaciones basadas en el tamaño de los pesos.
- **GPU recomendadas**: A100 80GB o H100 80GB para FP16/BF16 sin cuantizar; A100 40GB o L40S 48GB con cuantización de 8 bits; RTX 4090 24GB o RTX 6000 Ada con cuantización de 4 bits.
- **Consumer GPU**: cabe en RTX 4090 (24GB) únicamente con cuantización de 4 bits y contexto moderado; no cabe en GPUs de 16GB o menos sin cuantizaciones agresivas.
- **Opciones de despliegue**: `transformers>=5.8.0` con `huggingface_hub` (flujo oficial documentado), vLLM y TGI para serving de alto rendimiento, llama.cpp/Ollama si se generan cuantizaciones GGUF (no publicadas oficialmente). El tag `endpoints_compatible` indica compatibilidad con endpoints gestionados.
- **Latencia y throughput**: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | WIA-Bench OOD Avg | WIA-Bench ID Avg | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| WIA-WM-27B | 27,3B (denso) | No disponible | 55,45 | 66,41 | No disponible | Hugging Face (abierto) |
| Qwen3.5-27B | 27B (denso) | No disponible | 49,15 | 48,91 | No disponible | Hugging Face (abierto) |
| Qwen-AgentWorld | No disponible | No disponible | 52,87 | 52,51 | No disponible | Hugging Face (abierto) |
| WIA-WM-9B | ≈9B | No disponible | 54,49 | 61,99 | No disponible | Hugging Face (abierto) |
| GPT-5.6-sol | No disponible | No disponible | 53,58 | 52,04 | Propietaria | API |
| Claude-Opus-4.8 | No disponible | No disponible | 53,40 | 55,76 | Propietaria | API |

WIA-WM-27B es el modelo abierto de su escala con mejor media en WIA-Bench OOD e ID dentro de la tabla publicada, por delante de su backbone Qwen3.5-27B y de Qwen-AgentWorld. Frente a los propietarios, supera a GPT-5.6-sol y Claude-Opus-4.8 en OOD y a ambos en ID.

## Limitaciones y advertencias

- **No es un asistente generalista**: el autor indica explícitamente que el modelo está pensado para evaluación de world models, generación de datos sintéticos y lookahead de acciones, no para conversación general.
- **Solo inglés**: el modelo está etiquetado únicamente con `en`; no hay soporte multilingüe documentado.
- **Licencia no disponible**: no se especifica licencia en la información proporcionada, lo que impide confirmar si el uso comercial está permitido. Es un bloqueo importante para producción.
- **Longitud de contexto no documentada**: no se publica la ventana de contexto, lo que dificulta planificar despliegues con trayectorias largas de agente.
- **Riesgo de alucinación en observaciones**: al predecir observaciones de entornos, el modelo puede generar estados plausibles pero incorrectos; conviene validar sus predicciones contra el entorno real antes de usarlas para decisiones críticas.
- **Dependencia del juez de evaluación**: los resultados de WIA-Bench se evalúan con `DeepSeek-V4-Pro` como juez, lo que introduce sesgo del evaluador y limita la comparabilidad con evaluaciones humanas.
- **Cuantizaciones no oficiales**: no se publican versiones cuantizadas; el despliegue en GPUs de consumo requiere generar cuantizaciones propias y validar su degradación de calidad.
- **Configuración 122B-A10B distinta**: la variante de mayor escala del proyecto usa un setup de RL distinto (solo RL, datos y recompensas diferentes), por lo que no es directamente comparable con el resto de escalas WIA-WM.

## Enlaces

- Hugging Face: https://huggingface.co/darwinagent/WIA-27B
- Repositorio de pesos y model card: https://huggingface.co/darwinagent/WIA-27B/tree/main
- Informe técnico WIA (referenciado en la model card, sin URL directa en la información disponible): no disponible
- Repositorio del proyecto World Intelligence Agent (WIA): no disponible en la información proporcionada
