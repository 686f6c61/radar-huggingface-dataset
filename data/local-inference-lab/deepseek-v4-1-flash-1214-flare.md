# local-inference-lab/DeepSeek-V4.1-Flash-1214-FLARE

## Resumen

DeepSeek V4.1 Flash 1214 FLARE es un paquete de inferencia firmado para el runtime Flare, desarrollado por local-inference-lab sobre el checkpoint `deepseek-ai/DeepSeek-V4.1-Flash-1214`. Flare es el runtime de inferencia open source de NVIDIA escrito en Rust, que sirve paquetes preparados y firmados directamente en GPU con kernels precompilados y grafos de ejecución capturados, sin Python ni compilación en tiempo de ejecución. Los pesos corresponden a un modelo mixto de texto e imagen con arquitectura de mezcla de expertos (MoE), licencia MIT y ventana de contexto de 1.048.576 tokens.

El modelo base tiene 40 capas, ancho oculto de 5.120, 64 cabezas de atención, 384 expertos enrutados más un experto compartido, enrutamiento top-6, vocabulario de 129.280 entradas y tres capas MTP (multi-token prediction) de borrador. Los pesos de los expertos se almacenan en MXFP4 con bloques de 32×32 y escalas E8M0. Su relevancia actual radica en que permite servir un modelo de esta escala en configuraciones locales de 1 a 4 GPUs (GB300, RTX PRO 6000 Blackwell, DGX Spark) con hasta 1.048.576 tokens de contexto y API compatible con OpenAI.

El paquete incluye variantes para `gb300` (TP=1 en una GB300), `gb202` (TP=3 con DCP=3 o TP=4 en RTX PRO 6000 Blackwell) y `gb10` (clústeres de 3 o 4 DGX Spark sobre RoCEv2). El tamaño del repositorio es de 1879,3 GB y las descargas registradas ascienden a 1557 con 30 likes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE) con 40 capas, 64 cabezas de atencion, 384 expertos enrutados + 1 compartido, top-6, 3 capas MTP de borrador |
| Parametros totales | No disponible (ancho oculto 5.120, 384 expertos enrutados, top-6) |
| Parametros activos | No disponible |
| Longitud de contexto | 1.048.576 tokens (1.048.320 en DCP=3) |
| Tipos de cuantizacion | MXFP4 en expertos (bloques 32×32, escalas E8M0); MXFP4-CSF con escalas inline de 1 bit; MXFP8 en `lm_head` y `draft_head`; NVFP4 en cabecera de borrador DSpark; FP8 en cabecera Markov |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | Paquete propietario de Flare (contiene `model.safetensors` con metadatos firmados y kernels compilados; no compatible con Transformers, vLLM, SGLang ni llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 40 capas, ancho oculto de 5.120, 64 cabezas de atencion, 384 expertos enrutados y un experto compartido con enrutamiento top-6. El vocabulario tiene 129.280 entradas y la ventana de contexto alcanza 1.048.576 tokens. Incluye tres capas MTP de borrador que Flare utiliza para decodificacion especulativa adaptativa (MTP-7, MTP-5 y DSpark segun la variante). Los pesos de expertos se almacenan en MXFP4 con bloques de 32×32 y escalas E8M0.

Cada revisión del repositorio es un paquete autocontenido firmado con pesos preparados, kernels compilados, grafos de ejecución capturados y metadatos firmados. La variante `gb300` mantiene los 15.360 paquetes de escalas de los expertos de las 40 capas residentes en HBM mediante MXFP4-CSF con decodificador de escalas Warp-3, 8 capas fijas completas (384/384) y 32 capas dinámicas gestionadas por un mover GPU persistente de 8 SM sobre Grace NVLink-C2C. Las variantes `gb202` y `gb10` comparten fragmentos canónicos MXFP4 CSF con LCM=12 y tablas Engram particionadas en 12 vías con escalas CSF de 1 bit inline. El entrenamiento del modelo base (datos, composición del dataset, RLHF/DPO) no se detalla en la información disponible.

## Capacidades

- Generación de texto e imágenes (pipeline `image-text-to-text`).
- Razonamiento en tareas de ciencia, matemáticas de investigación y GUI, según la model card del modelo base.
- Programación y agentes de código, con mejoras declaradas en benchmarks de agentes de programación.
- Llamada paralela a herramientas (parallel tool calling).
- Ventana de contexto de hasta 1.048.576 tokens por petición.
- Decodificación especulativa mediante capas MTP (MTP-7 en gb300 y gb202-tp4, MTP-5 en gb202-tp3, DSpark con 7 borradores en gb10).
- API compatible con OpenAI bajo el nombre de modelo `DeepSeek-V4.1-Flash`.
- Verificación de firmas del publicador antes de cargar el paquete.

## Casos de uso

- Agentes de programación autónomos: el modelo soporta tool calling paralelo y 1.048.576 tokens de contexto, lo que permite mantener repositorios completos en ventana y encadenar acciones multi-paso en pipelines de CI/CD.
- Atención al cliente automatizada: conversaciones multi-turno con contexto largo y salida por API compatible con OpenAI, desplegable en una GB300 o en un clúster de DGX Spark.
- Análisis de documentos extensos con imágenes: el pipeline image-text-to-text permite procesar informes, capturas y diagramas junto con texto dentro de una única petición de hasta 1M tokens.
- Investigación matemática asistida: el modelo base declara mejoras en benchmarks de matemáticas de investigación y ciencia, apto para generación y verificación de demostraciones.
- Automatización de interfaces gráficas (GUI): las mejoras declaradas en benchmarks de GUI permiten agentes que interpretan capturas de pantalla y ejecutan acciones.
- Inferencia local en clústeres pequeños: las variantes `gb10-tp3` y `gb10-tp4` sirven el modelo en 3 o 4 DGX Spark sobre RoCEv2 con hasta 3,45M tokens de KV en disco, útil para entornos sin acceso a GPUs de centro de datos.
- Servicio de alto rendimiento en una sola GPU: la variante `gb300` (TP=1) alcanza 90,4K–94,2K tok/s en prefill en frío de 32K–140K y 2.982–3.620 tok/s con concurrencia C=32.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card incluye métricas de rendimiento del runtime Flare, no de calidad del modelo:

| Variante | Prefill en frío | Decodificación C=1 | Decodificación concurrente | KV | Errores |
|---|---|---|---|---|---|
| gb300 (TP=1) | 90,4K–94,2K tok/s (32K–140K) | 456–486 tok/s | 2.982–3.620 tok/s (C=32) | 5,34M tokens (4,5 GiB) | No disponible |
| gb202-tp4 | 88,0K (64K) / 87,5K (128K) | 453,8 tok/s | 4.294,1 tok/s (C=64) | 23,08M tokens (77,3 GiB) | 0 |
| gb202-tp3 | 66,6K (128K) | 391,3 tok/s | 2.386,0 tok/s (C=32) | 5,59M tokens | 0 |
| gb10-tp4-cluster | 15,6K–16,1K tok/s | 115,9 tok/s | 638,2 tok/s (C=32) | 1,36M (híbrida) / ~31M (disco) | No disponible |
| gb10-tp3-cluster | 12,67K tok/s | 87,5 tok/s | 307,9 tok/s (C=16) | 3,45M tokens (disco) | No disponible |

## Requisitos de hardware

- VRAM estimada: no disponible como cifra de inferencia estándar; el repositorio ocupa 1879,3 GB. Las configuraciones soportadas son GB300 de 462,33 GiB (TP=1), 3 o 4 RTX PRO 6000 Blackwell de 96 GB (481,28 GiB efectivos con LCM=12) y 3 o 4 DGX Spark (481,19 GiB efectivos).
- GPUs recomendadas: NVIDIA GB300 (SM103), RTX PRO 6000 Blackwell (SM120), DGX Spark (GB10) en configuraciones de 3 o 4 nodos sobre RoCEv2.
- GPU de consumo: no se declara soporte para GPUs de consumo; las variantes requieren GB300, RTX PRO 6000 Blackwell o DGX Spark.
- Opciones de despliegue: exclusivamente el runtime Flare (contenedor o ejecutable `flare` desde repositorio APT firmado), con API compatible con OpenAI. Transformers, vLLM, SGLang y llama.cpp no pueden cargar este formato.
- Versiones mínimas: `flare` con Execution ABI 6 y soporte `persistent_workers` para gb300; `flare >= v0.7.7` (verificado en v0.7.8) para gb202-tp3 con DCP=3; `flare >= v0.7.5` (Execution ABI 6, RoCE Proxy ABI 15) para gb10.
- Latencia y throughput: según la tabla anterior, entre 391 y 486 tok/s en C=1 y hasta 4.294 tok/s con C=64 en gb202-tp4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Runtime | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek V4.1 Flash 1214 FLARE | MoE, 384 expertos + 1 compartido, top-6 (totales no disponibles) | 1.048.576 | MIT | Flare (Rust, NVIDIA) | Hugging Face, paquete firmado |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 | Mismo checkpoint base | 1.048.576 | MIT | Ecosistema estándar | Hugging Face |
| Otros modelos comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El formato de paquete de Flare es incompatible con Transformers, vLLM, SGLang y llama.cpp; la adopción queda ligada al runtime de NVIDIA.
- Requiere hardware Blackwell específico (GB300 SM103, RTX PRO 6000 SM120 o DGX Spark); no hay soporte declarado para GPUs de consumo ni para arquitecturas anteriores.
- Las variantes gb202 y gb10 dependen de versiones mínimas concretas de `flare` (v0.7.5, v0.7.7), lo que impone restricciones de actualización.
- El paquete incluye kernels compilados y grafos de ejecución capturados por plataforma; no es portable entre configuraciones de GPU.
- Los idiomas soportados no se detallan en la información disponible.
- No se han publicado números de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K) en la información proporcionada; el riesgo de alucinación y los sesgos conocidos no están documentados.
- La licencia MIT del modelo base permite uso comercial, pero el uso del runtime Flare está sujeto a los términos de su propio repositorio.
- En los clústeres gb10-tp3 y gb10-tp4, el almacenamiento KV en disco (3,45M y ~31M tokens respectivamente) implica dependencia de almacenamiento local y latencias distintas a las configuraciones residentes en HBM.
- El tamaño del repositorio (1879,3 GB) exige capacidad de almacenamiento y ancho de banda considerables para la descarga y el despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/local-inference-lab/DeepSeek-V4.1-Flash-1214-FLARE
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Runtime Flare (NVIDIA): https://github.com/NVIDIA/flare-local-inference
