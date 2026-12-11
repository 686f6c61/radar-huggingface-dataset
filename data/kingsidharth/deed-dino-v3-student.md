# kingsidharth/deed-dino-v3-student

## Resumen

Deed DINOv3-S Multi-Head Student (identificador `kingsidharth/deed-dino-v3-student`) es un modelo de extracción de características visuales publicado por el autor independiente kingsidharth. Se trata de un modelo "student" destilado que envuelve un backbone DINOv3-S/16 congelado (ViT-S/16, parches de 16×16 con 4 registros, entrada de 256×256 píxeles) y le acopla siete cabezas especializadas que se ejecutan en una única pasada forward. El resultado es un extractor compacto de 62,96 millones de parámetros totales que devuelve, además de las características DINOv3, embeddings destilados de Qwen3-VL-Embedding-2B y Qwen3-Embedding-0.6B, 25 flags calibrados de contenido/seguridad/defecto, un nivel de calidad visual, conteos de personas y caras, demografía, detección de imagen sintética y mapas espaciales de saliencia, cara y pose.

El modelo es relevante para pipelines de curación y moderación de datasets de imagen a escala: sustituye varias llamadas a modelos distintos (un clasificador de calidad, un detector NSFW, un extractor de embeddings multimodales, un detector de imágenes sintéticas) por una sola inferencia de bajo coste. Según la model card, en una NVIDIA L4 con `torch.compile` y `bf16` alcanza 1.169,4 img/s (0,86 ms/img) con batch 32, y en CPU de 2 vCPU con ONNX Runtime en fp32 rinde 46,9 ms/img (21,3 img/s), con una variante INT8 de 64 MB que baja a 39,3 ms/img.

La arquitectura es un transformer ViT-S/16 con backbone congelado y cabezas ligeras entrenadas por destilación y calibración de temperatura. El modelo se distribuye en safetensors, ONNX (fp32 e INT8) y está preparado para MLX, con licencia DINOv3 (no comercial por defecto) para los pesos que incluyen el backbone, y Apache-2.0 para el paquete de solo cabezas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT-S/16 (DINOv3-S/16 congelado) + 7 cabezas ligeras multi-tarea |
| Parametros totales | 62.955.751 (62,96 M; 62,63 M segun desglose de la model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision; entrada fija 256×256 RGB) |
| Tipos de cuantizacion | FP32, BF16, FP16 (MLX), INT8 dinamica (ONNX) |
| Idiomas soportados | No disponible (modelo de vision; los embeddings de texto destilados heredan el multilingueismo de Qwen3-Embedding, no confirmado en la card) |
| Licencia | DINOv3 License (pesos con backbone); Apache-2.0 para `heads_only` |
| Formato de pesos | safetensors, ONNX (fp32 e INT8), PyTorch `.pt`, MLX (en progreso), CoreML (en progreso) |

## Arquitectura y entrenamiento

El modelo combina un backbone DINOv3-S/16 congelado (21,60 M de parámetros, 34,5 % del total) que procesa imágenes de 256×256 con parches de 16×16 y 4 tokens de registro, con siete cabezas entrenadas encima. La cabeza `head_qvl` (24,44 M, 39,0 %) destila el embedding multimodal de Qwen3-VL-Embedding-2B en 2048 dimensiones, con una similitud coseno reportada de 0,8579 y R@10 = 1,000. La cabeza `head_q06` (10,31 M, 16,5 %) destila Qwen3-Embedding-0.6B en 1024 dimensiones reducidas por PCA a 320, con R@1 = 53,0 % en una galería de 9.315 captions; la card la describe como "anti-leakage". Las cabezas restantes son clasificadores ligeros: `head_flags_issues` (1,87 M) para 25 flags calibrados por temperatura, `head_tier` (0,67 M) para calidad visual continua, `head_people_demo` (1,86 M) para personas/caras/género/edad, `head_synthetic` (1,86 M) para detección de imagen sintética y `spatial_3ch` (0,03 M) para mapas espaciales 3×16×16.

La innovación principal es la unificación: una sola pasada forward devuelve diez tensores calibrados más, opcionalmente, el CLS de DINOv3, los tokens de parche 16×16 y la atención de la última capa. El modelo incorpora estadísticas de normalización (`NORM_STATS`) y los buffers PCA-320 en el propio checkpoint, de modo que el preprocesado se reduce a calcular 24 estadísticas LAB/saturación/geometría con `compute_lab_stats` (~0,2 ms en CPU). No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO; al ser un modelo de visión y destilación, estos mecanismos no aplican del mismo modo.

## Capacidades

- Extracción de características visuales DINOv3-S/16 sobre imágenes de 256×256.
- Embedding multimodal de 2048 dimensiones destilado de Qwen3-VL-Embedding-2B (cos = 0,8579, R@10 = 1,000).
- Embedding de texto/caption de 1024 dimensiones (PCA-320) destilado de Qwen3-Embedding-0.6B, que permite recuperación imagen↔prompt sin caption.
- 25 flags calibrados de contenido, seguridad y defectos: `is_document`, `nsfw`, `csam`, `flip_safe`, `has_ocr_text`, `text_overlay`, `watermark`, `logo`, `is_collage`, `is_split_grid`, `ai_artifacts`, `wrong_anatomy` y 13 issues visuales de entrenamiento.
- Estimación continua de calidad visual (`tier`, rango ~1,0–5,0).
- Conteo de personas en 5 buckets (0, 1, 2, 3-5, 6+).
- Detección de caras en 4 buckets (AUC = 0,988).
- Atributos demográficos: género (AUC = 0,983) y edad en 5 franjas (AUC = 0,946).
- Detección de imagen sintética (`synthetic_prob`).
- Mapas espaciales 3×16×16 de saliencia, máscara facial y máscara de pose corporal.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso (no es un modelo generativo).

## Casos de uso

- Curación de datasets de entrenamiento a gran escala: el modelo etiqueta en una sola pasada calidad (`tier`), defectos (`ai_artifacts`, `wrong_anatomy`) y flags de issue, lo que permite filtrar millones de imágenes con un coste de 0,86 ms/img en L4.
- Moderación de contenido: los flags `nsfw` y `csam` calibrados por temperatura permiten un primer filtro automático antes de la revisión humana, con umbrales ajustables por probabilidad.
- Detección de imágenes sintéticas en pipelines de verificación: `synthetic_prob` sirve para marcar contenido generado por IA antes de publicarlo o indexarlo.
- Recuperación imagen-texto sin caption: el embedding `q06` (R@1 = 53,0 % en galería de 9.315 captions) permite búsqueda semántica de imágenes por prompt sin disponer de descripciones previas.
- Indexación multimodal: el embedding `qvl` de 2048 dimensiones, alineado con Qwen3-VL-Embedding-2B, se puede usar en sistemas de búsqueda visual o como sustituto ligero del modelo grande en producción.
- Análisis demográfico agregado de colecciones de imágenes: los conteos de personas, caras, género y edad permiten auditar sesgos de representación en datasets antes de entrenar.
- Preprocesado para modelos de difusión o clasificación: los mapas espaciales de saliencia, cara y pose (3×16×16) y las características DINOv3 sirven como entrada auxiliar en tareas downstream.
- Despliegue en CPU o edge: la variante `student_int8.onnx` de 64 MB con 39,3 ms/img en 2 vCPU permite moderación y curación en entornos sin GPU.

## Benchmarks y rendimiento

| Metrica | Valor | Contexto |
|---|---|---|
| Throughput L4 (torch.compile, bf16, batch 32) | 1.169,4 img/s (0,86 ms/img) | Referencia de paridad |
| Throughput L4 (eager, bf16, batch 32) | 695,9 img/s (1,44 ms/img) | Referencia de paridad |
| Latencia CPU ONNX fp32 (2 vCPU) | 46,9 ms/img (21,3 img/s) | max_diff = 1e-6, qvl_cos = 1,0000 |
| Latencia CPU ONNX INT8 (2 vCPU) | 39,3 ms/img (25,4 img/s) | qvl_cos = 0,9909, q06_cos = 0,9633, flags_mae = 0,0058 |
| Similitud coseno embedding `qvl` | 0,8579 | Destilacion vs Qwen3-VL-Embedding-2B |
| R@10 embedding `qvl` | 1,000 | Recuperacion |
| R@1 embedding `q06` | 53,0 % | Galeria de 9.315 captions |
| AUC `has_face` | 0,988 | Deteccion de caras |
| AUC genero | 0,983 | Atributo demografico |
| AUC edad | 0,946 | 5 franjas |
| MLX / CoreML (Apple Silicon) | En progreso | Pendiente de benchmark y paridad |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, ya que el modelo no es generativo de texto.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en FP32 para el checkpoint completo (251,9 MB de pesos); en BF16/FP16 aproximadamente 126 MB.
- GPU recomendadas: NVIDIA L4 para throughput alto (1.169 img/s con `torch.compile`); A100/H100 no son necesarias por el tamano del modelo, pero escalarian el batch.
- Cabe en GPU consumer: si, en cualquier GPU con al menos 2 GB de VRAM (RTX 3060, RTX 4090, etc.), e incluso en iGPU y CPU.
- Despliegue: PyTorch eager o `torch.compile`, ONNX Runtime (CPU/CUDA), MLX y CoreML en preparacion; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de vision no generativo).
- Latencia: 0,86 ms/img en L4 bf16; 46,9 ms/img en CPU 2 vCPU fp32; 39,3 ms/img en CPU 2 vCPU INT8.
- Almacenamiento: 1,1 GB de repo total; el checkpoint unificado safetensors ocupa 251,9 MB y la variante INT8 ONNX 64,0 MB.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `kingsidharth/deed-dino-v3-student` | 62,96 M (21,60 M backbone + 41,36 M cabezas) | 256×256 | No aplica | DINOv3 (con backbone) / Apache-2.0 (solo cabezas) | HF, ONNX, MLX en progreso |
| `facebook/dinov3-vits16-pretrain-lvd1689m` | 21,60 M | Variable (parches 16×16) | No aplica | DINOv3 | HF |
| `Qwen/Qwen3-VL-Embedding-2B` | 2 B | Multimodal | No disponible | No disponible en la informacion | HF |
| `Qwen/Qwen3-Embedding-0.6B` | 0,6 B | Texto | No disponible | No disponible en la informacion | HF |

El modelo student ofrece las capacidades combinadas de DINOv3-S/16 y de los dos embeddings de Qwen con un coste de parametros dos ordenes de magnitud inferior al de Qwen3-VL-Embedding-2B, a cambio de una perdida de fidelidad (cos = 0,8579 en `qvl` y R@1 = 53,0 % en `q06`). No se dispone de datos de benchmarks de terceros para comparar con otros modelos multi-cabeza de calidad de imagen.

## Limitaciones y advertencias

- Licencia DINOv3: los pesos que incluyen el backbone estan sujetos a la DINOv3 License, que restringe el uso comercial; solo el paquete `heads_only` es Apache-2.0, y en ese caso el usuario debe aportar su propio DINOv3-S/16.
- Entrada fija de 256×256: no admite resoluciones variables ni imágenes no cuadradas sin recorte o redimensionado, lo que puede degradar la deteccion de objetos pequenos.
- Riesgo de alucinacion en clasificadores: los flags calibrados y el `tier` son estimaciones probabilisticas; los umbrales deben validarse por dominio antes de usarse en produccion.
- Sesgos demograficos: las cabezas de genero y edad (AUC 0,983 y 0,946) pueden reflejar sesgos del dataset de entrenamiento; no se documenta la composicion ni la metodologia de evaluacion por subgrupos.
- Deteccion de CSAM y NSFW: son flags de primera linea, no sustitutos de revision humana ni de sistemas especializados; no se documentan tasas de falsos positivos y negativos.
- Embedding `q06` con R@1 = 53,0 %: la recuperacion texto-imagen es moderada y puede no ser suficiente para busqueda de alta precision sin re-ranking.
- Sin datos de entrenamiento publicados: no se especifican tokens, composicion del dataset ni proceso de calibracion, lo que dificulta la reproducibilidad.
- MLX y CoreML aun en progreso: no hay benchmarks ni paridad confirmada en Apple Silicon.
- Modelo no generativo: no soporta tool calling, agentes ni razonamiento multi-paso; su uso esta limitado a extraccion de caracteristicas y clasificacion.

## Enlaces

- Hugging Face: https://huggingface.co/kingsidharth/deed-dino-v3-student
- Demo interactiva: https://huggingface.co/spaces/kingsidharth/deed-dino-v3-student
- Modelo base: https://huggingface.co/facebook/dinov3-vits16-pretrain-lvd1689m
- Qwen3-VL-Embedding-2B: https://huggingface.co/Qwen/Qwen3-VL-Embedding-2B
- Qwen3-Embedding-0.6B: https://huggingface.co/Qwen/Qwen3-Embedding-0.6B
- Licencia DINOv3: LICENSE.md (en el repositorio del modelo)
