# kingsidharth/deed-dino-v3-student

## Resumen

Deed DINOv3-S Multi-Head Student (identificador `kingsidharth/deed-dino-v3-student`) es un modelo de extracción de características de imagen desarrollado por el usuario kingsidharth sobre el backbone congelado facebook/dinov3-vits16-pretrain-lvd1689m. Se trata de un destilado multi-cabeza que, en una única pasada forward sobre una imagen de 256×256 píxeles, devuelve embeddings de recuperación, anotaciones de calidad y seguridad, detección de imágenes sintéticas y mapas espaciales de saliencia. El problema que resuelve es la consolidación de varios modelos pesados (Qwen3-VL-Embedding-2B, Qwen3-Embedding-0.6B y clasificadores auxiliares) en un único estudiante de 62,6 millones de parámetros.

El modelo combina un ViT-S/16 de DINOv3 con siete cabezas especializadas que suman el grueso de los parámetros. Su relevancia actual radica en la eficiencia: alcanza 4.310 imágenes por segundo en una RTX 4090 con `torch.compile` en bf16, lo que supone una aceleración de 33,9 veces respecto al modelo profesor. Además, ofrece formatos ONNX (fp32 e int8) y portabilidad a Apple Silicon vía CoreML y MLX, lo que facilita su despliegue en pipelines de curación de datos y moderación de contenido.

El contexto de uso es claramente industrial: catalogación de datasets, filtrado de calidad, detección de contenido sintético y recuperación imagen-texto sin necesidad de generar subtítulos. La licencia es la DINOv3 License para los pesos que incluyen el backbone, mientras que las cabezas por separado se distribuyen bajo Apache-2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ViT-S/16 con backbone DINOv3 congelado y 7 cabezas de destilación |
| Parámetros totales | 62.955.751 (62,63 M según desglose del autor) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada fija de 256×256 píxeles) |
| Tipos de cuantización | fp32, bf16, fp16, int8 dinámica (ONNX) |
| Idiomas soportados | no disponible (modelo de visión; las cabezas de texto heredan el comportamiento de Qwen3) |
| Licencia | DINOv3 License (pesos completos); Apache-2.0 (solo cabezas) |
| Formato de pesos | safetensors, ONNX (fp32 e int8), PyTorch `.pt`, MLX/CoreML en preparación |

## Arquitectura y entrenamiento

El modelo sigue un esquema de destilación con backbone congelado. El tronco es un ViT-S/16 de DINOv3 con parches de 16×16 y cuatro tokens de registro, que procesa imágenes de 256×256 y aporta 21,60 M de parámetros (34,5 % del total). Sobre las características del backbone se montan siete cabezas entrenadas por separado: `head_qvl` (24,44 M, destila Qwen3-VL-Embedding-2B a 2048 dimensiones), `head_q06` (10,31 M, destila Qwen3-Embedding-0.6B a 1024 dimensiones con reducción PCA a 320 componentes para evitar fugas de información), `head_flags_issues` (1,87 M, 25 flags calibrados por temperatura), `head_tier` (0,67 M, regresión de calidad visual), `head_people_demo` (1,86 M, cinco salidas de personas, rostro, género y edad), `head_synthetic` (1,86 M, probabilidad de imagen sintética) y `spatial_3ch` (0,03 M, mapas 3×16×16 de saliencia, rostro y pose).

La innovación principal es la consolidación: una sola pasada forward produce diez tensores calibrados más características opcionales del backbone (CLS, tokens de parche y atención de la última capa). El modelo acepta además un vector de 24 dimensiones con estadísticas LAB, saturación y geometría calculadas en CPU (`compute_lab_stats`, ~0,2 ms), lo que aporta información de bajo nivel que el ViT no captura por sí solo. No se dispone de información sobre el volumen exacto de tokens de entrenamiento ni sobre la composición del dataset más allá de las referencias a los modelos profesores y a las 9.315 subtítulos usados para evaluar la recuperación de `q06`.

## Capacidades

- Extracción de embeddings de imagen de 2048 dimensiones destilados de Qwen3-VL-Embedding-2B, con coseno de 0,8579 y R@10 de 1,000 frente al profesor.
- Embeddings de texto/imagen de 1024 dimensiones (PCA-320) destilados de Qwen3-Embedding-0.6B, con R@1 del 53,0 % en una galería de 9.315 subtítulos; permite recuperación imagen-prompt sin generar subtítulos.
- Clasificación de 25 flags de contenido, seguridad y defectos: `is_document`, `nsfw`, `csam`, `flip_safe`, `has_ocr_text`, `text_overlay`, `watermark`, `logo`, `is_collage`, `is_split_grid`, `ai_artifacts`, `wrong_anatomy` y trece problemas visuales de entrenamiento, con probabilidades calibradas por temperatura.
- Regresión de calidad visual continua en una escala de 1,0 a 5,0.
- Detección de personas en cinco buckets (0, 1, 2, 3-5, 6+), rostro en cuatro clases, género en dos y edad en cinco.
- Detección de imágenes sintéticas con probabilidad calibrada entre fuentes.
- Mapas espaciales de 3×16×16 para saliencia, máscara facial y máscara de pose corporal.
- Exportación a ONNX Runtime (CPU y CUDA), MLX y CoreML para Apple Silicon.
- No soporta tool calling, agentes ni razonamiento multi-paso; es un modelo puramente perceptivo de una sola pasada.

## Casos de uso

- Curación de datasets de entrenamiento: el modelo evalúa cada imagen con los 25 flags y la escala de calidad, permitiendo filtrar documentos, marcas de agua, collages o artefactos de IA antes de incorporar los datos a un pipeline de entrenamiento. La velocidad de 4.310 img/s en RTX 4090 hace viable procesar millones de imágenes en horas.
- Moderación de contenido: los flags `nsfw`, `csam` y `ai_artifacts` con probabilidades calibradas permiten construir un filtro previo de bajo coste que reduzca la carga sobre clasificadores más pesados o revisiones humanas.
- Detección de imágenes sintéticas en plataformas: la cabeza `head_synthetic` proporciona una probabilidad entre fuentes que puede integrarse en flujos de verificación de autenticidad de contenido subido por usuarios.
- Recuperación imagen-texto sin subtítulos: el embedding `q06` permite indexar imágenes y buscar por prompt directamente, útil en motores de búsqueda visual interna o sistemas de recomendación donde no se dispone de descripciones textuales.
- Etiquetado automático de personas y demografía: los buckets de personas, rostro, género y edad sirven para auditar la diversidad de un dataset o para enrutar imágenes a revisores especializados según su contenido.
- Análisis espacial de saliencia y pose: los mapas de 3×16×16 permiten recortes inteligentes, generación de thumbnails centrados en el sujeto o detección aproximada de encuadres incorrectos en fotografía de producto.
- Despliegue en dispositivos Apple: con CoreML alcanza 282,2 img/s en un M4 y con MLX 216,1 img/s, lo que habilita aplicaciones de escritorio o móviles que clasifiquen imágenes localmente sin enviar datos a la nube.
- Preprocesamiento en CPU de bajo coste: la versión ONNX int8 de 64 MB procesa 25,4 img/s en 2 vCPU, adecuada para entornos sin GPU.

## Benchmarks y rendimiento

| Runtime / hardware | Precisión | Batch | Throughput / latencia | Paridad frente a PyTorch FP32 |
|---|---|---:|---|---|
| RTX 4090, `torch.compile` | bf16 | 32 | 4.310,1 img/s (0,23 ms/img) | Referencia |
| RTX 4090, eager | bf16 | 32 | 2.187,4 img/s (0,46 ms/img) | Referencia |
| L4, `torch.compile` | bf16 | 32 | 1.169,4 img/s (0,86 ms/img) | Referencia |
| L4, eager | bf16 | 32 | 695,9 img/s (1,44 ms/img) | Referencia |
| Apple M4, CoreML (ANE + GPU) | fp16 | 8 | 282,2 img/s (3,54 ms/img) | `qvl_cos = 0,999993`, `q06_cos = 0,999991`, `flags_mae = 4,54e-4` |
| Apple M4, MLX (`mx.compile`) | fp16 | 16 | 216,1 img/s (4,63 ms/img) | `qvl_cos = 0,999999`, `q06_cos = 0,999999`, `flags_mae = 2,41e-4` |
| CPU, ONNX Runtime fp32 | fp32 | 1 | 46,9 ms/img (21,3 img/s, 2 vCPU) | `max_diff = 1e-6`, `qvl_cos = 1,0000` |
| CPU, ONNX Runtime int8 | int8 dinámica | 1 | 39,3 ms/img (25,4 img/s, 2 vCPU) | `qvl_cos = 0,9909`, `q06_cos = 0,9633`, `flags_mae = 0,0058` |

Métricas de destilación frente a los profesores: `qvl` alcanza coseno de 0,8579 y R@10 de 1,000; `q06` alcanza R@1 del 53,0 % en una galería de 9.315 subtítulos. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, ya que el modelo no es de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en fp16/bf16 para los pesos completos (251,9 MB en fp32), más el espacio de activaciones según el tamaño de lote.
- GPU recomendadas: RTX 4090 (4.310 img/s con `torch.compile`), NVIDIA L4 (1.169 img/s), A100 y H100 no reportadas pero compatibles por arquitectura.
- Cabe en GPU de consumo: sí, cualquier GPU con al menos 2 GB de VRAM; también en Apple Silicon M4 (282 img/s vía CoreML) y en CPU de 2 vCPU (21-25 img/s con ONNX).
- Opciones de despliegue: PyTorch eager y `torch.compile`, ONNX Runtime (CPU y CUDA), MLX, CoreML (port en preparación), integración con llama.cpp no aplica por ser modelo de visión.
- Latencia y throughput: 0,23 ms/img en RTX 4090 con bf16 y `torch.compile`; 3,54 ms/img en M4 con CoreML; 39,3 ms/img en CPU con ONNX int8.
- Tamaño en disco: 251,9 MB (safetensors completo), 252,2 MB (ONNX fp32), 64,0 MB (ONNX int8), 165,4 MB (solo cabezas).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| deed-dino-v3-student | 62,63 M | 256×256 px | DINOv3 License / Apache-2.0 (cabezas) | Hugging Face, ONNX, MLX, CoreML | Multi-cabeza, 10 salidas por pasada |
| facebook/dinov3-vits16-pretrain-lvd1689m | 21,60 M | 224×224 px (típico) | DINOv3 License | Hugging Face | Backbone base, sin cabezas de tarea |
| Qwen3-VL-Embedding-2B | ~2.000 M | multimodal | no disponible en la información | Hugging Face | Profesor de `qvl`, mucho más pesado |
| Qwen3-Embedding-0.6B | ~600 M | texto | no disponible en la información | Hugging Face | Profesor de `q06`, solo texto |

No se dispone de datos de benchmarks comparativos directos con otros estudiantes multi-cabeza en la información proporcionada.

## Limitaciones y advertencias

- El backbone DINOv3 está congelado: el modelo no puede adaptarse a dominios nuevos sin reentrenar las cabezas.
- La entrada es fija a 256×256 píxeles; imágenes de mayor resolución requieren redimensionado, lo que puede perder detalle en objetos pequeños.
- La cuantización int8 reduce la calidad de `q06` en un 3,7 % de coseno (0,9633 frente a 1,0), lo que puede degradar la recuperación texto-imagen.
- El flag `csam` es una predicción probabilística calibrada, no un detector certificado; no debe usarse como único mecanismo de cumplimiento legal.
- Los buckets demográficos (género, edad) son categorías gruesas y pueden introducir sesgos; su uso para decisiones sobre personas requiere auditoría.
- La licencia DINOv3 License impone restricciones que deben revisarse antes de uso comercial; solo las cabezas por separado son Apache-2.0.
- El modelo no genera texto ni razona: cualquier tarea que requiera lenguaje natural debe combinarse con un LLM externo.
- No hay información sobre el dataset de entrenamiento de las cabezas, por lo que se desconoce la distribución de dominios cubierta.
- El port a MLX y CoreML está marcado como "en progreso" en la model card; los artefactos definitivos pueden no estar disponibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kingsidharth/deed-dino-v3-student
- Demo interactiva: https://huggingface.co/spaces/kingsidharth/deed-dino-v3-student
- Modelo base: https://huggingface.co/facebook/dinov3-vits16-pretrain-lvd1689m
- Profesor de embeddings visuales: https://huggingface.co/Qwen/Qwen3-VL-Embedding-2B
- Profesor de embeddings de texto: https://huggingface.co/Qwen/Qwen3-Embedding-0.6B
