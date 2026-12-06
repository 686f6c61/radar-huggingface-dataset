# LTM-Lab/Qwen3.8-40B-Ultimate-Heretic-Uncensored-Build2-v16

## Resumen

Qwen3.8-40B-Ultimate-Heretic-Uncensored-Build2-v16 es un modelo multimodal de tipo image-text-to-text publicado por LTM-Lab, derivado del checkpoint de DavidAU Qwen3.8-40B-Ultimate-Heretic-Uncensored-Build2 (Build2). Se trata de una conversión arquitectónica, no de un reentrenamiento: los pesos BF16 (79,9 GB, 39.958.026.224 parámetros) se mantienen congelados y sus hashes coinciden con la release anterior (v15). La novedad de la v16 es la adopción de la arquitectura de memoria episódica `Qwen3_5V16ForConditionalGeneration`, que añade un almacén de eventos clave-valor persistente entre peticiones y reinicios del servidor.

El modelo parte de un backbone denso de 96 capas con cabeza MTP (multi-token prediction), del cual 24 capas de atención completa alimentan las claves y valores que se guardan en la memoria episódica. La conversión registra `qwen_dense_v16_memory_config` y dos ficheros de código remoto (`configuration_qwen_dense_v16.py` y `modeling_qwen_dense_v16.py`), manteniendo tokenizer y processor del checkpoint original. Está afinado sobre datasets propietarios del autor (Polar-STRICT y F451-STRICT) y se distribuye con licencia Apache 2.0.

Su relevancia actual es doble: por un lado, explora memoria episódica persistente en un LLM servido con SGLang, con direccionamiento de eventos por ID y un proceso de consolidación en reposo ("sleep"); por otro, conserva el perfil "abliterated/uncensored" del modelo base, orientado a escritura creativa, roleplay y casos de uso sin filtros. El soporte declarado abarca 16 idiomas, incluido el español.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso con memoria episódica (`Qwen3_5V16ForConditionalGeneration`), 96 capas, 24 de atención completa como fuente de KV para la memoria; cabeza MTP |
| Parámetros totales | 39.958.026.224 (~40B) |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 65.536 tokens en la configuración de servicio SGLang publicada |
| Tipos de cuantización | Pesos publicados en BF16; el servicio usa KV cache en `fp8_e4m3`. Otras cuantizaciones: no disponibles |
| Idiomas soportados | ar, zh, en, fr, de, hi, id, it, ja, ko, pl, pt, ru, es, th, vi |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16), con código remoto Python; existe un pack `.ninfer` separado en el repositorio Coder390 |

## Arquitectura y entrenamiento

La arquitectura es un transformer denso de 96 capas heredado del Build2 de DavidAU, con una cabeza MTP incluida en el checkpoint fuente. Sobre esa base, la v16 introduce un mecanismo de memoria episódica: durante la inferencia, las capas de atención completa generan claves y valores que se almacenan como eventos junto con las posiciones de token y, en las capas recurrentes, factores de estado. Ante un nuevo prompt, las queries "votan" por eventos anteriores; el lector carga los spans KV seleccionados en la atención y puede reinstaurar el estado recurrente de los eventos recuperados directamente. El llamante también puede direccionar un evento por su ID almacenado.

No hay evidencia en la información disponible de un reentrenamiento: los pesos son idénticos a la release v15 y la conversión solo añade configuración y código de modelado. El ajuste fino previo del modelo base se realizó en múltiples etapas (multi-stage tuning, "Cold Fusion", "GAIN Training") sobre los datasets DavidAU/Polar-STRICT-Datasets y DavidAU/F451-STRICT-Datasets, e incluye el proceso de abliteration que da lugar al perfil "heretic/uncensored". La memoria episódica incorpora además un mecanismo de consolidación en reposo ("sleep"): cuando el servicio SGLang está inactivo, el modelo congelado reproduce observaciones nuevas, contrasta ejemplos antiguos potencialmente confundibles y registra los pasajes que sustentan una relación o corrección, conservando la versión anterior. El intervalo de inactividad se controla con `SGLANG_V16_SLEEP_AFTER`.

## Capacidades

- Generación de texto y razonamiento, con etiquetas think y parser de razonamiento `qwen3-thinking` en SGLang.
- Generación de código con soporte de tool calling mediante el parser `qwen3_coder`.
- Procesamiento de imagen y texto (pipeline image-text-to-text).
- Memoria episódica persistente: almacenamiento de observaciones con dirección propia, recuperación por voto de queries o por ID, y persistencia entre reinicios mediante volumen Docker.
- Relectura y corrección de experiencias previas con versionado (la versión anterior se conserva).
- Escritura creativa, ficción, roleplay y "todos los géneros", según los tags del autor.
- Multilingüismo declarado en 16 idiomas, incluido el español.
- Modos declarados por el autor en los tags: 27 modos de razonamiento, 27 modos instruct, 9 modos Xhigh reasoning, 15 AI Constructs y 5 Super AI Constructs (Brainstorm, Brainstorm Business, Universal Teacher, Agent, Coder) y "Turbo-Brilliance". No se documenta en la información disponible cómo se activan estos modos.
- Decodificación especulativa EAGLE configurable en el servicio SGLang.

## Casos de uso

- Asistentes con memoria de usuario entre sesiones: el almacén de eventos permite recuperar datos concretos (por ejemplo, un código de taquilla) en una conversación posterior o tras reiniciar el servidor, usando un volumen Docker por usuario.
- Atención al cliente multi-turno con historial largo: con 65.536 tokens de contexto y memoria episódica, el modelo puede mantener el hilo de incidencias previas sin reenviar todo el historial en cada petición.
- Agentes multi-paso con tool calling: el parser `qwen3_coder` y los modos Agent declarados permiten integrar el modelo en pipelines de automatización que encadenan llamadas a funciones.
- Generación de código en producción: adecuado para tareas de autocompletado y refactorización dentro de pipelines CI/CD, con decodificación especulativa EAGLE para reducir latencia.
- Escritura creativa y ficción de largo aliento: la memoria de eventos facilita mantener coherencia de personajes y tramas a lo largo de capítulos, y el perfil sin censura amplía el rango temático.
- Roleplay y narrativa interactiva: la recuperación de eventos con texto idéntico pero origen distinto permite distinguir repeticiones y correcciones en la narrativa.
- Análisis de documentos con imagen y texto: al ser image-text-to-text, puede procesar capturas, diagramas o páginas escaneadas junto con instrucciones textuales.
- Docencia y tutoría: el "Universal Teacher AI Construct" declarado apunta a escenarios de explicación y corrección de ejercicios, aunque no se detalla su funcionamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye cifras de MMLU, HumanEval, GSM8K ni de evaluaciones multimodales, y al tratarse de una conversión de pesos congelados no se aportan métricas nuevas.

## Requisitos de hardware

- VRAM estimada: los pesos BF16 suman 79,9 GB, por lo que la inferencia en BF16 requiere al menos ~80 GB solo para pesos, más KV cache y estados de memoria. La configuración publicada está dimensionada para una GPU de 96 GB.
- GPU recomendadas: una GPU de 96 GB (perfil H100/H200 o similar) para el perfil de servicio publicado con contexto de 65.536 tokens y dos slots de petición. Para GPUs de 80 GB (A100 80GB) sería necesario reducir contexto, slots o usar cuantización, no documentada en esta release.
- GPU de consumo: no cabe en GPUs consumer (RTX 4090 con 24 GB) en BF16 sin cuantización agresiva, que no está publicada en este repositorio.
- Despliegue: SGLang mediante la imagen Docker `lovewin10/sglang-v16` (con backend de atención flashinfer, linear-attn triton, mamba-ssm en float32, decodificación especulativa EAGLE y KV cache fp8_e4m3). También es compatible con Transformers usando `trust-remote-code`. Existe un servidor nativo C++/CUDA (NInfer) para el repositorio Coder390, no para estos pesos.
- Latencia y throughput: no disponibles. La configuración usa `--max-running-requests 2`, `--max-prefill-tokens 16384` y `--mem-fraction-static 0.92`, lo que sugiere un despliegue de baja concurrencia orientado a sesiones individuales con memoria persistente.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Memoria persistente | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-40B-Ultimate-Heretic-Uncensored-Build2-v16 | ~40B densos | 65.536 (config. publicada) | Sí (episódica, con volumen Docker) | Apache 2.0 | Hugging Face, 75 descargas, 0 likes |
| LTM-Lab/Qwen3.8-40B-Ultimate-Heretic-Uncensored-Build2-v15 | ~40B densos | No disponible | No | Apache 2.0 | Hugging Face (checkpoint fuente) |
| DavidAU/Qwen3.8-40B-Ultimate-Heretic-Uncensored-Build2 | ~40B densos | No disponible | No | No disponible en la información | Hugging Face (modelo base) |

No se dispone de datos de benchmarks ni de otros modelos comparables de la misma categoría (LLM denso de ~40B con memoria episódica) en la información proporcionada.

## Limitaciones y advertencias

- Modelo "uncensored/abliterated": los filtros de seguridad han sido eliminados deliberadamente, por lo que puede generar contenido inapropiado, ofensivo o dañino sin rechazo. No es apto para aplicaciones orientadas al público general sin capas de moderación externas.
- Riesgo de alucinación: la memoria episódica almacena y recupera eventos, pero no garantiza que el contenido recuperado sea veraz; una corrección mal consolidada puede propagarse a respuestas futuras.
- La memoria es persistente y direccionable: requiere aislamiento por usuario (un volumen por historial) para evitar filtraciones de datos entre sesiones.
- Los pesos son idénticos a la v15; los cambios se limitan a configuración y código remoto, por lo que los sesgos del modelo base se mantienen.
- El código remoto (`trust-remote-code`) debe auditarse antes de desplegar en producción, ya que ejecuta Python arbitrario del repositorio.
- Contexto de 65.536 tokens solo en la configuración publicada; no se documenta la longitud máxima nativa del modelo base.
- El rendimiento multilingüe está declarado por tags, sin evaluaciones publicadas; el español figura en la lista pero no hay métricas.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento del modelo ni sobre el cumplimiento normativo del contenido generado.
- Los "modos" y "constructs" declarados en los tags no están documentados en la model card; su activación y comportamiento no están verificados.
- El despliegue de referencia usa una única GPU de 96 GB y dos slots de petición; el throughput en producción con alta concurrencia no está caracterizado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LTM-Lab/Qwen3.8-40B-Ultimate-Heretic-Uncensored-Build2-v16
- Checkpoint fuente v15 (pinned): https://huggingface.co/LTM-Lab/Qwen3.8-40B-Ultimate-Heretic-Uncensored-Build2-v15/tree/dd6fa6414a3d336d8253525ca61a663871f82592
- Modelo base de DavidAU: https://huggingface.co/DavidAU/Qwen3.8-40B-Ultimate-Heretic-Uncensored-Build2
- Imagen Docker SGLang V16: https://hub.docker.com/r/lovewin10/sglang-v16
- Parche SGLang V16 en el repositorio: https://huggingface.co/LTM-Lab/Qwen3.8-40B-Ultimate-Heretic-Uncensored-Build2-v16/tree/main/sglang-v16-patch
- Dataset Polar-STRICT: https://huggingface.co/datasets/DavidAU/Polar-STRICT-Datasets
- Dataset F451-STRICT: https://huggingface.co/datasets/DavidAU/F451-STRICT-Datasets
