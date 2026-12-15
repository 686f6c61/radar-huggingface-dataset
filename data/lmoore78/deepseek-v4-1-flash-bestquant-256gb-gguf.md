# Lmoore78/DeepSeek-V4.1-Flash-BestQuant-256GB-GGUF

## Resumen

DeepSeek-V4.1-Flash-BestQuant-256GB-GGUF es una cuantización mixta en formato GGUF del modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1017`, publicada por el usuario Lmoore78. El modelo base es un transformer MoE de 763,2B parámetros totales con atención MLA, expertos enrutados con cuantización nativa MXFP4, tablas Engram N-gram y un codificador de visión nativo. Esta variante redistribuye el peso entre cuantizaciones de 2 a 5 bits para que el modelo activo ocupe 192,32 GiB y pueda servirse en un clúster doméstico de 256 GB de memoria unificada (Mac M4 Max de 128 GB más Jetson AGX Thor de 128 GB).

La ficha técnica destaca por su enfoque de optimización formal: la asignación de bits por capa se obtiene resolviendo un problema de mochila múltiple (Multiple-Choice Knapsack) verificado en Lean 4, con restricciones de RAM por nodo. Incluye además un proyector de visión en BF16, un drafter MTP `DSpark` de 3 capas afinado con 135K tokens de estados ocultos y un parche de `llama.cpp` para decodificación especulativa y carga diferida de las tablas Engram desde NVMe.

Es relevante porque demuestra que un modelo frontier de ~763B parámetros puede ejecutarse fuera de datacenter, en hardware de consumo de gama alta, manteniendo los 384 expertos por capa sin poda, a costa de una latencia mayor y de requerir almacenamiento NVMe rápido para las tablas Engram. El repositorio ocupa 610,7 GB y tiene licencia MIT.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención MLA, `mHC×4`, expertos compartidos, tablas Engram N-gram y codificador de visión |
| Parámetros totales | 763,2B (modelo base `DeepSeek-V4.1-Flash-1017`) |
| Parámetros activos | No disponible (el modelo base es MoE con `k=6` de 384 expertos por capa en 40 capas; no se indica el total activo) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | GGUF mixto: `BF16` (embed, lm_head, Engram, mmproj), `Q5_K`/`Q6_K` (spine), `MXFP4` (5 capas), `IQ3_S` (11), `Q2_K` (7), `IQ2_S` (17); drafter en `Q8_0` + `IQ3_S` |
| Idiomas soportados | No disponible (el corpus de calibración incluye dominios `en_to_code`, `agentic_tool`, `reasoning_math`, `en_prose`, `jp_learning`) |
| Licencia | MIT |
| Formato de pesos | GGUF (46 shards, 192,32 GiB de pesos activos + 366,22 GiB de tablas Engram en BF16) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con atención MLA (Multi-head Latent Attention), 40 capas con 384 expertos enrutados cada una (`k=6`) en precisión nativa MXFP4, expertos compartidos, routers, `embed` y `lm_head`, más dos capas de tablas Engram N-gram (capas 1 y 14, 768M × 256, 196,61B parámetros) y un codificador de visión nativo de 0,485B parámetros. La cuantización de esta variante se ha realizado con la metodología AxiomQuant/BestQuant: se mide la sensibilidad exacta (ΔKLD) de cada grupo del spine y de cada capa MoE frente a un teacher 100% lossless de 284,5 GiB en cinco dominios, con 140 sondas en vivo sobre dos nodos, y se resuelve un Multiple-Choice Knapsack en Lean 4 con restricciones de RAM por nodo (102,45 GiB en Mac M4 Max y 89,87 GiB en Thor).

El reparto resultante mantiene los 384/384 expertos de todas las capas: 5 capas en MXFP4 lossless, 11 en `IQ3_S`, 7 en `Q2_K` y 17 en `IQ2_S`, con el spine en `Q5_K`/`Q6_K` y `embed`/`lm_head` en BF16. Las tablas Engram se mantienen en BF16 100% lossless (366,22 GiB en disco) pero con 0 GiB fijados en memoria: se cargan de forma diferida desde NVMe (`--lazy-mode on`). El drafter `DSpark` MTP de 3 capas (14,23B parámetros, 128 expertos, `k=3`) está afinado on-policy durante 14 épocas con 135K tokens DSP2 de estados ocultos y se despliega en `Q8_0` + `IQ3_S` (6,1 GiB). Se incluye un parche endurecido de `llama.cpp` para decodificación especulativa y carga RPC de shards desde el NVMe del dock Thunderbolt 5.

## Capacidades

- Generación de texto conversacional y de código, con soporte de razonamiento y matemáticas (dominios de calibración `reasoning_math`, `en_to_code`, `agentic_tool`).
- Capacidad multimodal imagen-texto a texto mediante el proyector de visión BF16 (`--mmproj`), con OCR y razonamiento visual (el autor reporta ~21,7 tok/s en visión).
- Tool calling y uso en modo agente (el dominio `agentic_tool` forma parte del corpus de calibración).
- Razonamiento multi-paso y decodificación especulativa mediante el drafter `DSpark` MTP de 3 capas.
- Capacidades multilingües: el corpus de calibración incluye `jp_learning`, pero no se detalla la lista de idiomas soportados.
- Modo de carga diferida de tablas Engram desde NVMe para liberar memoria fijada.
- Ejecución distribuida por RPC entre dos nodos (Mac M4 Max + Jetson AGX Thor).

## Casos de uso

- Asistente de código en local para un equipo de desarrollo: el modelo mantiene los 384 expertos por capa y el spine en `Q5_K`/`Q6_K`, lo que permite generar y revisar código en un clúster de escritorio sin depender de APIs cloud, con tool calling para integrarse en editores y flujos de revisión.
- Razonamiento matemático y verificación formal: el modelo base está orientado a dominios `reasoning_math` y el repositorio incluye pruebas Lean 4; puede usarse para asistir en demostraciones y comprobaciones simbólicas junto con herramientas externas.
- Atención al cliente automatizada multi-turno: el modelo es conversacional y soporta tool calling; la ventana de contexto no está publicada, por lo que debe validarse el límite real antes de desplegarlo en producción.
- Procesamiento de documentos con OCR y razonamiento visual: el codificador de visión BF16 permite extraer texto de capturas y facturas y razonar sobre imágenes, con un rendimiento reportado de ~21,7 tok/s en visión.
- Agentes autónomos con decodificación especulativa: el drafter `DSpark` de 3 capas acelera la generación en tareas de varios pasos, adecuado para pipelines de agentes que encadenan llamadas a herramientas.
- Inferencia distribuida en hardware de consumo: el reparto de shards entre Mac M4 Max y Jetson AGX Thor vía Thunderbolt 5 y RPC permite servir el modelo en un entorno doméstico de 256 GB de memoria unificada, útil para investigación y prototipado sin datacenter.
- Evaluación de cuantizaciones: el repositorio incluye scripts reproducibles y pruebas Lean 4 que sirven como referencia para estudiar el impacto de cuantizaciones mixtas en modelos MoE grandes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor menciona que el modelo base "rivaliza y supera a modelos clase Opus en varias evaluaciones de código y razonamiento", pero no se aportan números concretos ni tablas comparativas.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: 192,32 GiB de pesos activos (repartidos en 102,45 GiB en Mac M4 Max y 89,87 GiB en Jetson AGX Thor) más 6,1 GiB del drafter y 0,9 GiB del proyector de visión; las tablas Engram (366,22 GiB en BF16) se cargan de forma diferida desde NVMe y no consumen memoria fijada.
- Hardware de referencia del autor: MacBook Pro M4 Max de 128 GB (546 GB/s) más Jetson AGX Thor de 128 GB (273 GB/s), unidos por Thunderbolt 5 con enlace 10Gbase-T (MTU 9000, 0,18 ms RTT) y NVMe de 2 TB en el dock para cachear shards RPC.
- No cabe en una GPU de consumo individual (RTX 4090 de 24 GB, etc.); requiere un clúster de memoria unificada de al menos 256 GB o GPUs de datacenter con suficiente VRAM agregada.
- Opciones de despliegue: `llama.cpp` con el parche incluido, modo RPC para shards distribuidos, `--lazy-mode on` para Engram y `--mmproj` para visión. No se indica compatibilidad con vLLM, Ollama ni TGI.
- Latencia y throughput: no se publican cifras globales; solo ~21,7 tok/s en visión. El autor reporta ausencia de thermal throttling en barridos de prefill de más de 40 minutos con el Mac en un soporte de refrigeración impreso en 3D.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| DeepSeek-V4.1-Flash-BestQuant-256GB-GGUF (esta ficha) | 763,2B totales (MoE) | No disponible | MIT | GGUF en Hugging Face, 610,7 GB |
| DeepSeek-V4.1-Flash-1017 (modelo base) | 763,2B totales (MoE) | No disponible | No disponible en la información | Hugging Face |
| GLM-5.3-Flash-AxiomQuant-128GB-GGUF (mismo autor) | No disponible | No disponible | No disponible en la información | GGUF en Hugging Face |
| Qwen 3.8 Flash Next (variante NVFP4 del mismo autor) | No disponible | No disponible | No disponible en la información | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- El modelo es una cuantización agresiva: 17 capas de expertos en `IQ2_S` y 7 en `Q2_K`, lo que introduce pérdida de calidad frente al modelo base BF16/MXFP4; el autor solo reporta la ΔKLD frente a su teacher, no evaluaciones estándar.
- Las tablas Engram se cargan de forma diferida desde NVMe; el rendimiento depende críticamente de la velocidad del almacenamiento y del enlace RPC entre nodos.
- Requiere un clúster de 256 GB de memoria unificada y un parche específico de `llama.cpp`; no es un despliegue estándar y la reproducibilidad depende de los scripts incluidos.
- La longitud de contexto y los idiomas soportados no están documentados, lo que impide garantizar su comportamiento en conversaciones largas o en idiomas distintos del inglés y el japonés.
- Riesgo de alucinación inherente a modelos de razonamiento de gran tamaño; no se han publicado evaluaciones de fiabilidad.
- La licencia MIT del repositorio de cuantización no aclara si cubre los pesos derivados del modelo base; debe verificarse la licencia de `deepseek-ai/DeepSeek-V4.1-Flash-1017` antes de uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria del funcionamiento.
- El pipeline declarado es `image-text-to-text`, pero no se detallan límites de resolución de imagen ni de número de imágenes por petición.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Lmoore78/DeepSeek-V4.1-Flash-BestQuant-256GB-GGUF
- Modelo base: `deepseek-ai/DeepSeek-V4.1-Flash-1017` (referenciado en la model card; no se proporciona URL directa)
- Repositorio previo del autor con la metodología AxiomQuant: https://huggingface.co/catplusplus/Inkling-2-Nano-160K-v2
- Cuantización previa del autor: https://huggingface.co/catplusplus/GLM-5.3-Flash-AxiomQuant-128GB-GGUF
- Exploración previa de poda y FP4: https://huggingface.co/catplusplus/GLM-5.3-Flash-UniqueREAP-128-GrandHybrid-NVFP4-MXFP8
- Modelo Qwen 3.8 Flash Next NVFP4: https://huggingface.co/catplusplus/Qwen3.8-Flash-Next-uncensored-NVFP4-mixed
- Drafter especulativo Qwen 3.8 Flash Next: https://huggingface.co/catplusplus/Qwen3.8-Flash-Next-DSpark-V2-QAT-MXFP8-MLP
- Pruebas Lean 4 y scripts reproducibles: carpeta `extras/` del repositorio (sin URL directa en la información disponible)
