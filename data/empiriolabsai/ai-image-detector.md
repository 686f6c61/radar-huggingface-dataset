# empiriolabsai/ai-image-detector

## Resumen

AI Image Detector es un clasificador binario de imágenes desarrollado por EmpirioLabs AI que distingue fotografías reales de imágenes generadas por IA. Se trata de un fine-tuning de `facebook/convnextv2-base-22k-384`, una red neuronal convolucional moderna de la familia ConvNeXt V2, con 87,7 millones de parámetros y una entrada fija de 384x384 píxeles en RGB. Devuelve probabilidades calibradas sobre dos etiquetas: `real` y `ai_generated`.

El modelo está pensado como señal de triaje para moderación de contenido, colas de trust and safety y verificaciones de procedencia. Su relevancia radica en que ofrece un rendimiento notablemente superior a detectores open source previos en conjuntos de prueba con modelos generativos no vistos durante el entrenamiento (macro F1 del 95,55% frente a valores por debajo del 80% de alternativas como Ateeqq o Organika), además de incluir versiones ONNX FP32 e INT8 listas para despliegue en navegador mediante transformers.js.

La ficha se basa únicamente en la información publicada en el repositorio de Hugging Face; no se han encontrado detalles sobre el dataset de entrenamiento ni la metodología de ajuste más allá de lo indicado en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvNeXt V2 (CNN), fine-tuning de `facebook/convnextv2-base-22k-384` |
| Parametros totales | 87.694.850 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada fija 384x384 RGB) |
| Tipos de cuantizacion | FP32 (ONNX, 351,0 MB), INT8 (ONNX, 226,0 MB), q8 en transformers.js |
| Idiomas soportados | en (etiqueta de idioma del repo; la tarea es de visión, no lingüística) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX (FP32 e INT8) |
| Tamano del repo | 0,9 GB |
| Pipeline | image-classification |
| Etiquetas de salida | `real`, `ai_generated` |
| Umbral recomendado | `ai_generated` >= 0,5 |

## Arquitectura y entrenamiento

El modelo parte de `facebook/convnextv2-base-22k-384`, un backbone ConvNeXt V2 preentrenado con el esquema FCMAE (Fully Convolutional Masked Autoencoder) sobre ImageNet-22k y ajustado a resolución 384x384. Sobre esa base, EmpirioLabs AI ha realizado un fine-tuning supervisado para clasificación binaria (`real` frente a `ai_generated`), con una cabeza de clasificación de dos clases y salidas calibradas como probabilidades.

La model card no detalla el número de tokens, la composición del dataset de entrenamiento, el número de épocas ni si se aplicaron técnicas de regularización específicas o aumentos de datos. Tampoco se documenta el uso de RLHF/DPO (no aplica a un clasificador de imágenes). El único dato metodológico explícito es que los benchmarks se midieron el 21 de diciembre de 2026 sobre conjuntos equilibrados 50/50 entre fotografías reales e imágenes generadas por IA, incluyendo conjuntos con recompresión social (JPEG/WebP, redimensionado a 1.024 px y recorte central).

## Capacidades

- Clasificación binaria de imágenes en dos etiquetas: `real` y `ai_generated`, con probabilidades calibradas.
- Detección de imágenes generadas por modelos de IA abiertos y comerciales no vistos durante el entrenamiento.
- Robustez frente a recompresión social (JPEG/WebP, redimensionado y recorte central), con F1 del 91,81% en ese escenario.
- Inferencia en Python vía `transformers.pipeline("image-classification")`.
- Inferencia en JavaScript/navegador vía `@huggingface/transformers` con cuantización `q8`.
- Inferencia con ONNX Runtime en FP32 o INT8, con precisión de coincidencia del 100,00% (FP32) y 99,75% (INT8) frente a PyTorch en 400 imágenes de test.
- No soporta tool calling, agentes, razonamiento multi-paso ni generación de texto: es exclusivamente un clasificador de imágenes.
- No dispone de modo thinking, visión generativa, audio ni capacidades multilingües más allá de la etiqueta de idioma del repositorio.

## Casos de uso

- Moderación de contenido en plataformas: el modelo actúa como primera barrera para marcar imágenes potencialmente generadas por IA en colas de revisión, con un FPR de solo el 1,50% en imágenes recomprimidas socialmente, lo que reduce falsos positivos sobre fotos reales de usuarios.
- Verificación de procedencia en medios: integrado en pipelines de comprobación de imágenes recibidas por redacciones, aporta una señal probabilística que se combina con metadatos EXIF/C2PA y revisión humana antes de publicar.
- Detección de deepfakes en contenido de redes sociales: su rendimiento en el conjunto social (F1 91,81%, AUROC 96,70%) lo hace adecuado para escaneo masivo de publicaciones recompresas por las plataformas.
- Triaje en marketplaces y clasificados: filtrar imágenes de producto sospechosas de ser generadas por IA antes de la revisión manual, con umbral 0,5 sobre `ai_generated`.
- Despliegue en navegador para herramientas de usuario final: la versión ONNX INT8 (226 MB) y el soporte de transformers.js permiten ejecutar la detección en cliente sin enviar imágenes a un servidor, útil en extensiones de navegador o demos web.
- Auditoría de datasets de entrenamiento: detectar imágenes sintéticas infiltradas en corpus de imágenes etiquetadas como reales, usando el modelo como filtro previo a la curación.
- Sistemas de confianza y seguridad en banca o seguros: verificación de documentos fotográficos (DNI, matrículas, daños) donde una imagen generada podría indicar fraude, siempre como señal complementaria a revisión humana.

## Benchmarks y rendimiento

Resultados publicados por EmpirioLabs AI el 21 de diciembre de 2026. Cada benchmark está equilibrado 50/50 entre fotografías reales e imágenes generadas por IA. Se compara con tres detectores open source de la misma categoría.

| Modelo | Unseen open F1 | AUROC | Real FPR | Commercial F1 | AUROC | Real FPR | Social F1 | AUROC | Real FPR |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| AI Image Detector | **95,55%** | **98,28%** | **2,80%** | **86,96%** | **93,88%** | **2,82%** | **91,81%** | **96,70%** | **1,50%** |
| Ateeqq AI vs Human | 79,65% | 86,98% | 21,10% | 79,63% | 88,85% | 21,64% | 83,97% | 91,48% | 11,80% |
| umm-maybe AI Image Detector | 57,09% | 62,62% | 18,00% | 47,67% | 51,00% | 19,82% | 56,33% | 63,49% | 14,10% |
| Organika SDXL Detector | 74,10% | 81,02% | 26,80% | 72,86% | 81,46% | 28,91% | 69,65% | 78,17% | 41,50% |

Composición de los conjuntos según la model card: 2.000 imágenes JPEG emparejadas de modelos abiertos no vistos con fotos reales (unseen open), 2.200 imágenes de sistemas comerciales no vistos con fotos reales (commercial) y 2.000 imágenes redimensionadas a 1.024 px, recortadas al centro y recomprimidas como JPEG o WebP (social).

Consistencia de cuantización: sobre 400 imágenes de test, la etiqueta top coincidió con PyTorch en el 100,00% con ONNX FP32 y en el 99,75% con ONNX INT8.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,4 GB en FP32 (351 MB de pesos ONNX más activaciones) y unos 0,25-0,3 GB en INT8 (226 MB de pesos más activaciones).
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM es suficiente; el modelo se ejecuta sin problemas en RTX 3060, RTX 4090, A100, H100 y GPUs integradas modestas.
- Cabe en GPU consumer y en CPU: al ser un ConvNeXt V2 base con entrada 384x384, la inferencia es rápida incluso en CPU; en GPUs consumer el throughput es alto para lotes moderados.
- Opciones de despliegue: `transformers` (PyTorch), ONNX Runtime (FP32 o INT8), `@huggingface/transformers` en navegador con `dtype: "q8"`, y cualquier runtime compatible con ONNX (por ejemplo, servidores de inferencia ONNX).
- Latencia y throughput: no se han publicado cifras concretas de latencia o throughput en la información disponible. El tamaño del modelo (87,7 M de parámetros) y la resolución de entrada (384x384) permiten esperar latencias del orden de milisegundos por imagen en GPU y decenas de milisegundos en CPU, pero estos valores no están confirmados por el autor.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Rendimiento (unseen open F1) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EmpirioLabs AI Image Detector | 87,7 M | Imagen 384x384 RGB | 95,55% | Apache 2.0 | Hugging Face, ONNX, transformers.js |
| Ateeqq AI vs Human | no disponible | Imagen (no especificada) | 79,65% | no disponible | Hugging Face |
| umm-maybe AI Image Detector | no disponible | Imagen (no especificada) | 57,09% | no disponible | Hugging Face |
| Organika SDXL Detector | no disponible | Imagen (no especificada) | 74,10% | no disponible | Hugging Face |

El modelo de EmpirioLabs AI supera a las tres alternativas en todos los conjuntos evaluados (unseen open, commercial y social) tanto en F1 como en AUROC, y reduce el FPR sobre fotos reales de forma notable (1,50%-2,82% frente a 11,80%-41,50% de las alternativas). La comparativa se basa en las mediciones publicadas por el propio autor; no se dispone de evaluaciones independientes.

## Limitaciones y advertencias

- No es infalible: la model card advierte explícitamente de que ediciones intensas, capturas de pantalla, compresión extrema, ilustraciones digitales y modelos generativos futuros pueden provocar falsos positivos o falsos negativos.
- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; al estar entrenado sobre conjuntos equilibrados 50/50, el rendimiento en dominios muy alejados (ilustración, arte digital, imágenes médicas) no está caracterizado.
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí existe riesgo de clasificación errónea en imágenes ambiguas o muy procesadas; el umbral 0,5 es el punto de operación recomendado y no se han publicado curvas de calibración detalladas.
- Limitaciones de contexto o idioma: la entrada es una imagen RGB fija de 384x384; no se admiten resoluciones variables ni texto. La etiqueta de idioma `en` no implica capacidades lingüísticas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución y conservación del aviso de licencia y NOTICE. No se han identificado restricciones adicionales.
- Caveat para producción: el autor recomienda usar el modelo como señal de triaje y combinar sus puntuaciones con metadatos de procedencia y revisión humana antes de tomar acciones consecuentes. No debe emplearse como única evidencia para acusaciones, moderación definitiva o decisiones legales.
- La evaluación se ha realizado con conjuntos equilibrados 50/50; en producción con prevalencias muy sesgadas hacia imágenes reales, el FPR observado (1,50%-2,82%) se traducirá en un volumen absoluto de falsos positivos proporcional al tráfico.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/empiriolabsai/ai-image-detector
- Licencia: https://huggingface.co/empiriolabsai/ai-image-detector/blob/main/LICENSE
- NOTICE: https://huggingface.co/empiriolabsai/ai-image-detector/blob/main/NOTICE
- Demo en navegador (Vision models): https://huggingface.co/spaces/empiriolabsai/vision-models
- Web de EmpirioLabs AI: https://empiriolabs.ai
- Plataforma: https://platform.empiriolabs.ai
- Documentación: https://docs.empiriolabs.ai
- Discord: https://discord.gg/bM52azW4ZD
- Modelo base: https://huggingface.co/facebook/convnextv2-base-22k-384
- Alternativas comparadas:
  - https://huggingface.co/Ateeqq/ai-vs-human-image-detector
  - https://huggingface.co/umm-maybe/AI-image-detector
  - https://huggingface.co/Organika/sdxl-detector
