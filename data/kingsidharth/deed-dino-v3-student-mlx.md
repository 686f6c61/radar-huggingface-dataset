# kingsidharth/deed-dino-v3-student-mlx

## Resumen

Deed DINOv3-S Multi-Head Student MLX es un port nativo para Apple Silicon del modelo `kingsidharth/deed-dino-v3-student`, un extractor de características visuales basado en DINOv3-S/16 con 62,9 millones de parámetros y siete cabezas independientes. Lo desarrolla el usuario kingsidharth y se publica bajo licencia DINOv3. Su propósito no es generar texto, sino producir un vector de características visuales rico y múltiples predicciones auxiliares en una sola pasada de 256×256 píxeles.

El modelo resuelve el problema de evaluar calidad, defectos y seguridad de imágenes, además de detectar imágenes sintéticas, estimar demografía y generar mapas de saliencia, rostro y pose, todo con un único backbone. Incluye además cabezas de recuperación (retrieval) compatibles con Qwen3-VL-2B y Qwen3-Embedding-0.6B, lo que permite indexar imágenes en espacios de embedding alineados con modelos de lenguaje y visión de Qwen.

Esta variante MLX/CoreML es relevante porque empaqueta el modelo en pesos FP16 de 120,7 MB y un `.mlpackage` de CoreML de 121 MB con funciones estáticas para lotes de 1, 8, 16 y 32, alcanzando hasta 282 img/s en un Apple M4 Mac mini base. Está pensada para despliegue en dispositivos Apple (ANE y GPU Metal) sin dependencia de PyTorch en tiempo de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DINOv3-S/16 (ViT) con 7 cabezas independientes |
| Parametros totales | 62.955.751 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada 256×256) |
| Tipos de cuantizacion | FP16 (pesos principales), FP32 (buffers de calibración), bf16 y fp32 en MLX |
| Idiomas soportados | no disponible (modelo de visión, sin capacidades linguisticas) |
| Licencia | dinov3-license |
| Formato de pesos | safetensors (MLX), `.mlpackage` (CoreML) |

## Arquitectura y entrenamiento

El modelo es un estudiante destilado de DINOv3-S/16, un Vision Transformer con parches de 16×16 y resolución de entrada de 256×256. Sobre el backbone se montan siete cabezas independientes que comparten la representación visual: 25 flags calibrados de calidad, defecto y seguridad; atributos de personas y demografía; detección de imágenes sintéticas; mapas espaciales de saliencia, rostro y pose de 3 canales; y embeddings de recuperación alineados con Qwen3-VL-2B y Qwen3-Embedding-0.6B.

La información proporcionada no detalla el número de tokens de entrenamiento ni la composición del dataset del modelo base. Se sabe que el estudiante se entrenó por destilación desde DINOv3-S/16 y que el port MLX reproduce numéricamente la referencia PyTorch FP32 con alta fidelidad (coseno mínimo de 0,999999 en FP16 para `qvl_cos` y `q06_cos`). El export a CoreML incluye una innovación técnica destacable: en la capa 0 de atención se aplica centrado de claves (`K - mean(K)`) y escalado dinámico por consulta para evitar desbordamientos FP16 en el ANE, donde los logits de atención sin tratar alcanzan ~2,5e6 frente al máximo FP16 de 65.504.

## Capacidades

- Extracción de características visuales DINOv3 a partir de una imagen de 256×256.
- 25 flags calibrados de calidad, defecto y seguridad de imagen.
- Detección de imágenes sintéticas (generadas por IA).
- Estimación de atributos de personas y demografía.
- Mapas espaciales de saliencia, rostro y pose de 3 canales.
- Embeddings de recuperación alineados con Qwen3-VL-2B y Qwen3-Embedding-0.6B.
- Inferencia nativa en Apple Silicon vía MLX (Metal) y CoreML (ANE + GPU).
- Ejecución por lotes con funciones estáticas para `bs1`, `bs8`, `bs16` y `bs32`.
- Sin dependencia de PyTorch en tiempo de inferencia en la ruta MLX.
- No soporta generación de texto, tool calling ni razonamiento multi-paso; es un modelo puramente visual.

## Casos de uso

- Moderación de contenido visual: los 25 flags calibrados permiten filtrar imágenes por calidad, defectos y seguridad en pipelines de subida de contenido, ejecutándose a más de 250 img/s en un M4.
- Detección de imágenes sintéticas: la cabeza `synth` identifica imágenes generadas por IA, útil para verificación de autenticidad en plataformas editoriales o de noticias.
- Indexación y búsqueda multimodal: los embeddings compatibles con Qwen3-VL-2B y Qwen3-Embedding-0.6B permiten construir índices de imágenes consultables desde un espacio de embedding alineado con modelos Qwen.
- Evaluación automática de datasets de imágenes: el script `score_dataset.py` procesa carpetas y Parquet por lotes con salida en Parquet comprimido con zstd, adecuado para auditar corpus de entrenamiento.
- Análisis de saliencia y pose: los mapas espaciales de 3 canales sirven para recorte inteligente, análisis de encuadre o preprocesado en aplicaciones de fotografía.
- Procesamiento en dispositivo en apps iOS/macOS: el `.mlpackage` de CoreML con funciones estáticas y pesos deduplicados (121 MB) permite inferencia en el ANE sin conexión a servidores.
- Enriquecimiento de catálogos de producto: clasificación de calidad y defectos de imágenes de e-commerce antes de publicación.

## Benchmarks y rendimiento

Rendimiento medido en Apple M4 (16 GB, macOS 26.7.3) sobre 32 imágenes reales retenidas:

| Runtime / backend | Precision | bs=1 | bs=8 | bs=16 | bs=32 | Colocacion |
|---|---|---:|---:|---:|---:|---|
| CoreML `ALL` | fp16 | 231,9 img/s (4,31 ms) | 282,2 img/s (3,54 ms) | 269,4 img/s (3,71 ms) | 252,6 img/s (3,96 ms) | ANE + GPU Metal |
| CoreML `CPU_AND_GPU` | fp16 | 130,0 img/s (7,69 ms) | 215,0 img/s (4,65 ms) | 219,4 img/s (4,56 ms) | 223,2 img/s (4,48 ms) | GPU Metal |
| MLX (SDPA + `mx.compile`) | fp16 | 132,3 img/s (7,56 ms) | 215,4 img/s (4,64 ms) | 216,1 img/s (4,63 ms) | 214,5 img/s (4,66 ms) | GPU Metal |
| MLX (SDPA + `mx.compile`) | bf16 | 127,9 img/s (7,82 ms) | 210,5 img/s (4,75 ms) | 213,1 img/s (4,69 ms) | 213,5 img/s (4,68 ms) | GPU Metal |
| MLX (SDPA + `mx.compile`) | fp32 | 105,0 img/s (9,52 ms) | 159,3 img/s (6,28 ms) | 156,7 img/s (6,38 ms) | 157,7 img/s (6,34 ms) | GPU Metal |

Paridad numérica frente a PyTorch FP32 (mínimos de coseno y MAE):

| Runtime / precision | `qvl_cos` (min) | `q06_cos` (min) | `flags_mae` | `tier_mae` | `spatial_mae` | `synth_mae` |
|---|---:|---:|---:|---:|---:|---:|
| MLX `float32` | 1,000000 | 1,000000 | 2,19e-7 | 2,76e-7 | 1,85e-7 | 8,01e-8 |
| MLX `float16` | 0,999999 | 0,999999 | 2,41e-4 | 4,03e-4 | 1,86e-4 | 2,01e-4 |
| CoreML FP16 `ALL` (bs1) | 0,999993 | 0,999991 | 4,54e-4 | 8,98e-4 | 3,80e-4 | 4,55e-4 |
| CoreML FP16 `ALL` (bs8) | 0,999993 | 0,999991 | 4,78e-4 | 7,46e-4 | 1,10e-3 | 5,27e-4 |
| CoreML FP16 `CPU_AND_GPU` (bs8) | 0,999999 | 0,999999 | 2,07e-4 | 5,40e-4 | 1,69e-4 | 5,66e-5 |
| MLX `bfloat16` | 0,999910 | 0,999912 | 1,75e-3 | 4,15e-3 | 1,46e-3 | 1,48e-3 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) porque el modelo no es de lenguaje. El preprocesado CPU (`preprocess_images` + estadísticas LAB de 24 dimensiones) corre a 252 img/s en un solo hilo.

## Requisitos de hardware

- VRAM/memoria unificada: los pesos FP16 ocupan 120,7 MB; el `.mlpackage` de CoreML ocupa 121 MB. La memoria de trabajo para lotes de 32 es moderada gracias al tamaño reducido del backbone.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) con Metal y ANE. Los benchmarks se midieron en un M4 base de 16 GB.
- Cabe en GPU de consumo: sí, en cualquier Mac con Apple Silicon. No está pensado para GPU NVIDIA; la ruta MLX y CoreML es específica de Apple.
- Opciones de despliegue: MLX (`mlx_student.py`, sin PyTorch), CoreML (`.mlpackage` para iOS 18+ y macOS), script `score_dataset.py` para procesamiento por lotes. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: hasta 282,2 img/s (3,54 ms/img) con CoreML `ALL` en bs=8; 216,1 img/s con MLX FP16 en bs=16; 231,9 img/s con CoreML `ALL` en bs=1.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| deed-dino-v3-student-mlx (este) | 62,9 M | 256×256 | Features DINOv3 + 7 cabezas + retrieval Qwen | dinov3-license | MLX / CoreML |
| kingsidharth/deed-dino-v3-student | 62,6 M | 256×256 | Igual, referencia PyTorch/ONNX | dinov3-license | PyTorch / ONNX |
| DINOv3-S/16 (original) | no disponible | variable | Features visuales auto-supervisadas | dinov3-license | PyTorch |

No se dispone de datos de benchmarks comparativos frente a otros extractores visuales en la información proporcionada. La comparación principal es con su modelo base, del que este port mantiene paridad numérica casi exacta en FP16.

## Limitaciones y advertencias

- Modelo puramente visual: no genera texto, no soporta tool calling ni razonamiento multi-paso.
- La entrada está fijada a 256×256; no se documenta soporte de resoluciones variables en este port.
- Los flags de demografía y personas pueden introducir sesgos; no se detalla la composición del dataset de entrenamiento ni auditorías de sesgo.
- La detección de imágenes sintéticas puede degradarse frente a generadores no representados en el entrenamiento.
- La licencia `dinov3-license` impone restricciones; es necesario revisar el archivo `LICENSE.md` antes de uso comercial.
- El port CoreML requiere iOS 18+ o macOS compatible con el `.mlpackage` multi-función.
- La ruta MLX no depende de PyTorch, pero el modelo base y la referencia de paridad sí lo requieren.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta; no hay validación comunitaria independiente.
- Los benchmarks se midieron en un único dispositivo (M4, 16 GB); el rendimiento en otros chips Apple puede variar.

## Enlaces

- Hugging Face: https://huggingface.co/kingsidharth/deed-dino-v3-student-mlx
- Modelo base: https://huggingface.co/kingsidharth/deed-dino-v3-student
- Demo interactiva: https://huggingface.co/spaces/kingsidharth/deed-dino-v3-student
- Licencia: https://huggingface.co/kingsidharth/deed-dino-v3-student-mlx/blob/main/LICENSE.md
