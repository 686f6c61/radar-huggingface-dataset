# Jimbojim2179/Qwen4-35B-A3B-NVFP4-Spark

## Resumen

Qwen4-35B-A3B-NVFP4-Spark es una cuantización NVFP4 del modelo multimodal Qwen/Qwen4-35B-A3B, publicada por el usuario Jimbojim2179. El objetivo es reducir el peso en disco y memoria del modelo base (unos 114 GB en BF16) hasta aproximadamente 43 GB, manteniendo la mayor parte de la calidad y habilitando su despliegue en una única máquina NVIDIA GB10 (clase DGX Spark, 128 GB de memoria unificada). Emplea NVIDIA Model Optimizer 0.48.0 y se sirve con vLLM usando el backend `modelopt`.

La particularidad de esta build es que replica, capa por capa, la receta que NVIDIA publicó para su propio Qwen3.6-35B-A3B-NVFP4: expertos en W4A16 NVFP4 (pesos de 4 bits, activaciones de 16 bits) y atención en FP8 con escalas estáticas por tensor. Se diferencia así de otras cuantizaciones NVFP4 del mismo modelo base que usan W4A4 o `compressed-tensors`. El encoder de visión y la cabeza MTP se conservan en BF16, de modo que la entrada de imágenes y la decodificación especulativa siguen funcionando.

El modelo base es un MoE con arquitectura Qwen4 (atención lineal combinada con atención dispersa, hiper-conexiones y proyecciones PLE). Los safetensors del repositorio suman 56.823.261.843 parámetros totales, aunque el nombre comercial indica 35B-A3B (35.000 millones totales con unos 3.000 millones activos por token). Es relevante ahora porque demuestra una ruta práctica para servir un modelo multimodal de este tamaño en hardware de escritorio profesional con memoria unificada, sin renunciar a visión ni a tool calling.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4) con atención lineal + atención dispersa, hiper-conexiones y proyecciones PLE |
| Parametros totales | 56.823.261.843 (según safetensors); denominación comercial 35B-A3B |
| Parametros activos | Aproximadamente 3.000 millones por token (según nomenclatura A3B) |
| Longitud de contexto | Hasta 65.536 tokens en la configuración de ejemplo (`--max-model-len 65536`) |
| Tipos de cuantizacion | NVFP4 W4A16 (expertos, grupo 16), FP8 por tensor (atención y tabla n-gram), BF16 (lm_head, router, normas, embeddings, encoder de visión, MTP) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers, compatible con vLLM) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos. Cada capa contiene 256 expertos enrutados más un experto compartido. La atención combina capas de atención lineal (`in_proj_qkv`, `in_proj_z`, `out_proj`) con capas de atención dispersa (`q/k/v/o_proj`), e incorpora mecanismos nuevos de Qwen4 como un indexador de atención dispersa, hiper-conexiones y proyecciones PLE. El pipeline es `image-text-to-text`, con un encoder de visión que en esta build se mantiene íntegro en BF16.

Esta publicación no entrena el modelo: solo lo cuantiza. La conversión se hizo con NVIDIA Model Optimizer 0.48.0 sobre transformers 5.26.0, partiendo de la revisión `849378c8db0d4537b7c6731738147378729d8920` de Qwen/Qwen4-35B-A3B. La calibración usó 512 muestras de `abisee/cnn_dailymail` (la receta original de NVIDIA también emplea Nemotron-Post-Training-Dataset-v2, pero ese dataset está restringido y no se utilizó). Primero se cuantizó como `nvfp4` y después las 160 capas MLP se reetiquetaron como `W4A16_NVFP4` para coincidir con las etiquetas por capa de NVIDIA. La tabla n-gram se convirtió a FP8 en un paso final. Una diferencia deliberada respecto a la receta de NVIDIA: `lm_head` se mantiene en BF16 porque el cargador de Qwen4 en vLLM no admite un `lm_head` de 4 bits a fecha de diciembre de 2026.

## Capacidades

- Generación de texto y razonamiento general, con modo de razonamiento configurable mediante el parser `qwen4` de vLLM (etiquetas think).
- Generación de código: la suite privada del autor reporta 37/37 tareas de coding resueltas.
- Tool calling y function calling nativos, con `--tool-call-parser qwen4` y `--enable-auto-tool-choice`.
- Entrada multimodal de imágenes: el encoder de visión en BF16 permite procesar fotos, capturas y documentos escaneados.
- Extracción estructurada de documentos: recibos, facturas y capturas con campos tabulares (173 campos evaluados en la suite del autor).
- Decodificación especulativa mediante la cabeza MTP conservada en BF16.
- Soporte de contexto largo (hasta 65.536 tokens en la configuración probada).
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Extracción de datos de facturas y recibos: el modelo acepta la imagen del documento y devuelve campos estructurados; la suite del autor evalúa 173 campos sobre fotos y capturas, lo que lo hace adecuado para digitalización de gastos en back office.
- Asistente de atención al cliente multi-turno: con 65.536 tokens de contexto puede mantener historiales largos de conversación y consultar documentación adjunta sin truncar.
- Generación de código en pipelines de CI/CD: el soporte de tool calling y el parser `qwen4` permiten integrarlo como agente que invoca herramientas de build, test o despliegue.
- Agente autónomo de múltiples pasos: la combinación de razonamiento, tool calling y decodificación especulativa MTP reduce la latencia por paso, lo que abarata bucles de agente largos.
- Procesamiento de documentación técnica extensa: con contexto de 64k tokens puede resumir o responder preguntas sobre manuales y contratos sin trocear en exceso.
- Despliegue en estación de trabajo con memoria unificada: al ocupar unos 43 GB en disco y caber en una GB10 de 128 GB, sirve para prototipado local de un modelo multimodal de 35B sin depender de clústeres.
- Análisis de capturas de pantalla en herramientas de soporte: al aceptar imágenes, puede interpretar interfaces y extraer información de ellas en flujos de automatización.

## Benchmarks y rendimiento

Los datos disponibles provienen de una suite privada del autor (no son benchmarks estándar) ejecutada en una única GB10 con vLLM y batch 1. Se comparan contra la release FP8 oficial de Qwen.

| Suite | Qwen 4 FP8 (release de Qwen) | Este modelo |
|---|---|---|
| General (28 tareas) | 27/28 | 26–28/28 en 3 ejecuciones |
| Coding (37 tareas) | 37/37 | 37/37 |
| Writing (12 tareas con límites de longitud y formato) | 12/12 | 11/12, sin alucinaciones |
| Tool calls (10) | 10/10, 3,8 s de media | 10/10, 1,9 s de media |
| Extracción de documentos desde imagen (173 campos) | 119/173 | 117/173 |
| Velocidad de decodificación, 500 tokens | 35–40 tok/s | 55–57 tok/s |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor advierte que estas cifras son una comprobación de que la cuantización no degrada la calidad de forma apreciable, no números de leaderboard.

## Requisitos de hardware

- VRAM/memoria estimada: el repositorio ocupa 43 GB en disco; en ejecución con caché KV en FP8 y contexto de 65k conviene reservar bastante más. La configuración de ejemplo usa `--gpu-memory-utilization 0.62` sobre 128 GB unificados, es decir, unos 79 GB.
- GPU recomendadas: NVIDIA GB10 (DGX Spark, 128 GB de memoria unificada) es el único hardware probado. Cualquier GPU Blackwell con memoria suficiente debería poder cargarlo, pero no está verificado.
- Cabe en GPU de consumo: no hay datos que confirmen su funcionamiento en RTX 4090 (24 GB) u otras consumer; el tamaño del modelo lo hace inviable en esas tarjetas sin offload.
- Opciones de despliegue: vLLM con `--quantization modelopt` (imagen `vllm/vllm-openai:qwen4` de diciembre de 2026) es la vía probada. SGLang y TensorRT-LLM no están testeados.
- Latencia y throughput: 55–57 tok/s de decodificación en GB10 con batch 1; tiempo de carga aproximado de 130 s. Las llamadas a herramientas bajan de 3,8 s a 1,9 s de media frente a la release FP8.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato de cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-NVFP4-Spark (este) | 56,8B totales / ~3B activos | 65.536 | W4A16 NVFP4 + FP8 atención | Apache 2.0 | Hugging Face, 78 descargas |
| Qwen/Qwen4-35B-A3B (base BF16) | 56,8B totales / ~3B activos | no disponible | BF16 | Apache 2.0 | Hugging Face |
| Qwen 4 FP8 (release oficial) | 56,8B totales / ~3B activos | no disponible | FP8 | Apache 2.0 | Hugging Face |
| Otras builds NVFP4 (RadixArk, local-inference-lab, cfkydev) | 56,8B totales / ~3B activos | no disponible | W4A4 NVFP4, atención FP8/MXFP8/BF16 | Apache 2.0 | Hugging Face |
| Builds NVFP4A16 (primitive-ai, philbert440, kadiraltan) | 56,8B totales / ~3B activos | no disponible | W4A16 NVFP4, atención BF16 | Apache 2.0 | Hugging Face |

La diferencia frente a las demás builds NVFP4 está en el equilibrio entre precisión y tamaño: mantener activaciones de 16 bits en los expertos y atención en FP8 busca conservar calidad mientras se reduce el fichero respecto a una build con atención en BF16.

## Limitaciones y advertencias

- Solo se ha probado en GB10 con vLLM; otros GPUs y motores (SGLang, TensorRT-LLM) no están verificados.
- Model Optimizer 0.48.0 soporta oficialmente transformers < 5.19; se ejecutó con 5.26.0 y emite un aviso de "no testeado".
- La calibración usó únicamente texto de noticias (`cnn_dailymail`), por lo que dominios distintos pueden perder algo más de precisión.
- El `lm_head` se mantiene en BF16 por una limitación del cargador de Qwen4 en vLLM a diciembre de 2026; si esa limitación se resuelve, el tamaño podría reducirse algo más.
- Riesgo de alucinación inherente al modelo base; la suite del autor detectó un fallo en la prueba de escritura con límites de formato, aunque sin alucinaciones.
- En la prueba sintética de "needle" de 50k tokens con una frase repetida unas 4.000 veces se produjeron fallos ocasionales, también presentes en la build FP8 de Qwen; en documentos realistas de 48k tokens la recuperación fue correcta.
- Los idiomas soportados no están documentados en la información disponible.
- Se aplican todas las limitaciones y términos de uso del modelo base.
- Licencia Apache 2.0, igual que el modelo base, con el `LICENSE` original incluido en el repositorio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Jimbojim2179/Qwen4-35B-A3B-NVFP4-Spark
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Dataset de calibración: https://huggingface.co/datasets/abisee/cnn_dailymail
- Documentación de vLLM: https://docs.vllm.ai
- NVIDIA Model Optimizer: https://github.com/NVIDIA/TensorRT-Model-Optimizer
- NVIDIA Qwen3.6-35B-A3B-NVFP4 (receta de referencia): no disponible como enlace directo en la información proporcionada
