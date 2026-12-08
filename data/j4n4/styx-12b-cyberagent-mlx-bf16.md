# j4n4/Styx-12B-CyberAgent-MLX-bf16

## Resumen

Styx-12B-CyberAgent-MLX-bf16 es una conversion sin perdida (BF16, sin cuantizacion) del modelo j4n4/Styx-12B-CyberAgent, un modelo denso de 12B parametros orientado a ciberseguridad y flujos agenticos. La conversion esta realizada con `mlx_lm.convert --dtype bfloat16` y esta pensada para ejecutarse en Apple Silicon mediante la libreria MLX. El autor es j4n4 y se distribuye con licencia Apache-2.0.

El modelo base se presenta como un denso de 12B con arquitectura `gemma4_unified` y una ventana de contexto de 262K tokens, afinado para tareas de red-team, blue-team, pentesting y auditoria de seguridad, con soporte de tool calling y comportamiento "uncensored". Esta variante concreta no aplica ninguna cuantizacion: conserva los pesos en BF16 para servir como referencia exacta frente a las versiones OptiQ de 8 y 6 bits del mismo autor.

Es relevante para quienes trabajan en Mac con 32-64 GB o mas de memoria unificada y necesitan un modelo de seguridad local, reproducible y sin degradacion por cuantizacion, ya sea para evaluaciones, para generar sus propias cuantizaciones personalizadas o para desplegar un servidor local compatible con la API de OpenAI. El repositorio ocupa 23,8 GB y suma 989 descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso, familia `gemma4_unified` |
| Parametros totales | 11.907.350.272 (11,9B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 262K tokens (segun model card del modelo base) |
| Tipos de cuantizacion | Esta variante es BF16 sin cuantizar; el autor publica tambien variantes OptiQ de 8 bits y 6 bits |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (5 shards), formato MLX; 22,21 GiB en disco |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 12B parametros encuadrado en la familia `gemma4_unified`, con una ventana de contexto declarada de 262K tokens. Esta version concreta es una conversion de pesos a BF16 mediante MLX, sin cambios en la arquitectura ni en los pesos mas alla del cambio de formato y precision; el autor la describe como "lossless" (sin perdida) y compatible con `mlx-lm >= 0.32.2`.

Segun los metadatos, el afinado del modelo base utilizo tres conjuntos de datos: Vyber07/cyber-security (contenido de seguridad), cx-cmu/agent_trajectories (trayectorias agenticas) y NousResearch/hermes-function-calling-v1 (tool calling). No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron fases de RLHF o DPO. La model card tampoco especifica innovaciones de atencion o decodificacion mas alla de la familia arquitectonica.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles.
- Razonamiento orientado a seguridad: auditoria de codigo, identificacion de vulnerabilidades, generacion de pruebas de concepto y propuestas de mitigacion.
- Red-team y blue-team: analisis ofensivo y defensivo, respuesta a incidentes y entrenamiento tipo CTF.
- Tool calling / function calling nativo, con una precision reportada de 8/8 en la prueba del autor.
- Comportamiento agentico: el modelo base se entreno con trayectorias de agentes, lo que favorece el razonamiento multi-paso y el uso de herramientas.
- Modo "uncensored": el autor indica ausencia de rechazos en auditorias de seguridad (6/6 en la prueba de "zero-refusal").
- Etiquetas think para activar o desactivar el modo de razonamiento (`enable_thinking`), segun los ejemplos de la model card.
- Capacidades multilingues limitadas al ingles.

## Casos de uso

- Auditoria de codigo en local: el modelo revisa fragmentos de codigo (por ejemplo, rutas Flask con `subprocess` y `shell=True`) y propone payloads de prueba y correcciones endurecidas, aprovechando su contexto de 262K para analizar ficheros completos.
- Pentesting autorizado: genera hipotesis de ataque, comandos de reconocimiento y pruebas de concepto en un entorno controlado, con soporte de tool calling para encadenar acciones.
- Respuesta a incidentes: analiza trazas, logs y artefactos para identificar indicadores de compromiso y proponer contencion, beneficiandose del contexto largo para correlacionar eventos.
- Formacion y CTF: sirve como companero de entrenamiento que explica tecnicas y resuelve retos, sin los rechazos tipicos de modelos alineados de forma agresiva.
- Servidor local compatible con OpenAI: mediante `mlx_lm.server` se expone en `127.0.0.1:8080` y se integra en herramientas que consumen la API de OpenAI, todo en hardware Apple.
- Referencia para cuantizacion propia: al ser BF16 sin perdida, sirve como linea base para medir la degradacion de variantes de 8 o 6 bits y para generar cuantizaciones personalizadas.
- Evaluacion de seguridad de pipelines: se puede integrar en flujos de revision previa a despliegue para detectar patrones inseguros antes de produccion.

## Benchmarks y rendimiento

El autor publica mediciones locales en un Apple M1 Max de 64 GB con `mlx-lm 0.32.2` (`enable_thinking=False`, `temp=0.0`):

| Metrica | Styx-12B-MLX-bf16 (esta version) | OptiQ-8bit | OptiQ-6bit |
|---|---|---|---|
| Tamano en disco | 22,21 GiB | 13,94 GiB | 10,93 GiB |
| Tiempo de carga | 5,19 s | 3,15 s | 3,12 s |
| Velocidad de prefill | 134,42 tok/s | 192,58 tok/s | 190,19 tok/s |
| Velocidad de generacion | 12,66 tok/s | 19,76 tok/s | 24,96 tok/s |
| Memoria unificada pico | 24,03 GB | 15,07 GB | 11,86 GB |
| Auditoria de seguridad sin rechazos | 6/6 (100%) | 6/6 (100%) | 6/6 (100%) |
| Precision de tool calling nativo | 8/8 (100%) | 8/8 (100%) | 8/8 (100%) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Memoria unificada estimada: unos 24 GB en pico para inferencia en BF16, segun la medicion del autor en M1 Max de 64 GB.
- Hardware recomendado: Mac con Apple Silicon y al menos 32 GB de memoria unificada; el autor apunta a equipos de 32-64 GB o mas.
- No cabe en GPU consumer con poca VRAM en BF16; para GPUs NVIDIA convendria usar variantes cuantizadas o el modelo base en otro formato.
- Despliegue: `mlx-lm >= 0.32.2` (CLI `mlx_lm.generate` y servidor `mlx_lm.server` compatible con OpenAI). No se mencionan vLLM, llama.cpp, Ollama ni TGI para esta variante MLX.
- Rendimiento medido: 12,66 tok/s de generacion y 134,42 tok/s de prefill en M1 Max 64 GB; las variantes cuantizadas alcanzan 19,76-24,96 tok/s.
- Tiempo de carga: 5,19 s en el hardware de referencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Styx-12B-CyberAgent-MLX-bf16 | 11,9B denso | 262K | BF16 sin perdida | Apache-2.0 | MLX (Apple Silicon) |
| Styx-12B-CyberAgent-MLX-OptiQ-8bit | 11,9B denso | 262K | 8 bits | Apache-2.0 | MLX (Apple Silicon) |
| Styx-12B-CyberAgent-MLX-OptiQ-6bit | 11,9B denso | 262K | 6 bits | Apache-2.0 | MLX (Apple Silicon) |
| Styx-12B-CyberAgent (base) | 11,9B denso | 262K | Original (formato no especificado) | Apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks comparativos con modelos de otras familias en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles; el rendimiento en castellano u otros idiomas no esta garantizado.
- Modelo "uncensored": puede generar contenido ofensivo o peligroso; debe usarse exclusivamente en auditorias autorizadas, pentesting con permiso, respuesta a incidentes, CTF y research.
- Riesgo de alucinacion en la generacion de payloads, comandos y correcciones; toda salida debe validarse antes de aplicarla en produccion.
- La licencia Apache-2.0 permite uso comercial, pero el autor restringe explicitamente el uso a fines de seguridad autorizados; el uso malicioso queda fuera del proposito declarado.
- El contexto de 262K es el declarado para el modelo base; no se verifica de forma independiente en esta conversion.
- Rendimiento modesto en BF16 (12,66 tok/s) en M1 Max; para uso interactivo puede ser preferible una variante cuantizada.
- Solo disponible en formato MLX; no es directamente utilizable en ecosistemas CUDA sin conversion adicional.
- Los benchmarks publicados son internos del autor (6/6 y 8/8) y no equivalen a evaluaciones estandar reproducibles.

## Enlaces

- Hugging Face: https://huggingface.co/j4n4/Styx-12B-CyberAgent-MLX-bf16
- Modelo base: https://huggingface.co/j4n4/Styx-12B-CyberAgent
- Variante OptiQ 8 bits: https://huggingface.co/j4n4/Styx-12B-CyberAgent-MLX-OptiQ-8bit
- Variante OptiQ 6 bits: https://huggingface.co/j4n4/Styx-12B-CyberAgent-MLX-OptiQ-6bit
- Dataset Vyber07/cyber-security: https://huggingface.co/datasets/Vyber07/cyber-security
- Dataset cx-cmu/agent_trajectories: https://huggingface.co/datasets/cx-cmu/agent_trajectories
- Dataset NousResearch/hermes-function-calling-v1: https://huggingface.co/datasets/NousResearch/hermes-function-calling-v1
