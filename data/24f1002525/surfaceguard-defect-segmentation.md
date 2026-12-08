# 24f1002525/SurfaceGuard-defect-segmentation

## Resumen

SurfaceGuard-defect-segmentation es un conjunto de modelos de segmentación de imágenes diseñado para detectar y delimitar píxeles defectuosos en imágenes en escala de grises de láminas de acero de 128 × 800 píxeles. Lo desarrolla Pavithra (usuario 24f1002525) en el marco del curso "Intro to Deep Learning and Generative AI" (T3-2026) del IIT Madras, como solución a la competición de Kaggle "SurfaceGuard AI: Industrial Surface Anomaly Segmentation". El modelo distingue cuatro tipos de defecto: `defect_a`, `defect_b`, `defect_c` y `defect_d`.

El repositorio incluye cuatro variantes: una U-Net escrita a mano y entrenada desde cero (7,8 M de parámetros, 0,7260 de validación), una U-Net con encoder ResNet-34 preentrenado en ImageNet (24,4 M, 0,7567), una U-Net con encoder EfficientNet-B0 (6,3 M, 0,7659) y un ensemble final de las dos variantes preentrenadas (30,7 M, 0,7734 de validación, 0,69071 en el leaderboard de Kaggle).

Se trata de un modelo pequeño y especializado, no de un modelo de propósito general: no procesa texto ni lenguaje natural, sino únicamente segmentación binaria de defectos sobre imágenes industriales. Su relevancia es la de un artefacto académico reproducible y ligero (repo de 0,2 GB, licencia MIT) que sirve como referencia para pipelines de inspección visual automatizada en entornos de fabricación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-Net (encoder ResNet-34 o EfficientNet-B0 preentrenados en ImageNet, o U-Net desde cero); ensemble final de ResNet-34 + EfficientNet-B0 |
| Parametros totales | 7,8 M (scratch), 24,4 M (ResNet-34), 6,3 M (EfficientNet-B0), 30,7 M (ensemble) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada fija de 128 × 800 píxeles) |
| Tipos de cuantizacion | no disponible (pesos en `.pth` de PyTorch, sin versiones cuantizadas publicadas) |
| Idiomas soportados | no aplica (modelo de segmentación de imágenes, sin capacidades lingüísticas) |
| Licencia | MIT |
| Formato de pesos | `.pth` (checkpoints de PyTorch) |

## Arquitectura y entrenamiento

El modelo se basa en U-Net, una arquitectura encoder-decoder con conexiones skip diseñada para segmentación semántica densa. La variante principal combina dos encoders preentrenados en ImageNet (ResNet-34 y EfficientNet-B0) con decoders U-Net, y promedia las probabilidades de ambos en la inferencia. La U-Net desde cero (7,8 M de parámetros) sirve como baseline. La entrada es una imagen en escala de grises normalizada (dividida por 255 y estandarizada con media 0,340 y desviación típica 0,196).

El entrenamiento usa únicamente el conjunto de entrenamiento de la competición (11.393 imágenes, 88 % entrenamiento / 12 % validación), con recortes de 128 × 256 píxeles de los cuales el 70 % se coloca sobre un defecto, y aumentación de datos con volteos aleatorios, cambios de brillo y contraste, nitidez y ruido. La función de pérdida combina entropía cruzada binaria y Dice loss (por lote y por imagen), con optimizador AdamW (weight decay 1e-4), scheduler one-cycle, precisión mixta y batch size 32. Se entrenan 40 épocas para la U-Net desde cero (lr máximo 1e-3) y 80 épocas para las variantes preentrenadas (lr 3e-4 y 5e-4). El mejor checkpoint se selecciona por la métrica de validación de la competición y los experimentos se registran con Weights & Biases.

En inferencia se aplica test-time augmentation: predicción sobre la imagen completa más volteos izquierda-derecha, arriba-abajo y ambos, promediados; después se promedian las probabilidades de los dos modelos preentrenados y se aplica posprocesado por tipo de defecto (umbral de píxel, corte de presencia y área mínima). Las máscaras se codifican en RLE numerando los píxeles desde 1 columna a columna.

## Capacidades

- Segmentación binaria de píxeles defectuosos en imágenes industriales en escala de grises de 128 × 800 píxeles.
- Clasificación de cuatro tipos de defecto (`defect_a`, `defect_b`, `defect_c`, `defect_d`) con una máscara por tipo.
- Salida de máscaras codificadas en RLE, compatible con el formato de competición de Kaggle.
- Test-time augmentation con volteos horizontales y verticales para robustez.
- Ensemble de dos arquitecturas para reducir varianza en la predicción.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No dispone de modo de razonamiento explícito ni de etiquetas think.

## Casos de uso

- Inspección visual automatizada en líneas de laminación de acero: el modelo recibe imágenes de 128 × 800 píxeles de la banda y devuelve máscaras por tipo de defecto, lo que permite señalizar píxeles concretos para revisión o corte.
- Control de calidad en producción de chapa: integrado en un pipeline de adquisición de imágenes, el ensemble puede procesar cada captura y comparar el área defectuosa contra umbrales para disparar alertas.
- Clasificación y priorización de defectos: al separar `defect_a`, `defect_b`, `defect_c` y `defect_d`, el operario puede priorizar la revisión según el tipo de anomalía detectada.
- Generación de datasets anotados: las máscaras RLE producidas pueden usarse como preetiquetado para acelerar el etiquetado manual en nuevas líneas de producción.
- Prototipado académico y docencia: por su tamaño reducido (30,7 M de parámetros, repo de 0,2 GB) y licencia MIT, es adecuado como referencia reproducible en cursos de deep learning aplicado a visión.
- Despliegue en hardware modesto: al ser un modelo pequeño, puede ejecutarse en GPU de consumo para pruebas de concepto o en entornos de borde con GPU integrada, siempre que se disponga de PyTorch y `segmentation-models-pytorch`.
- Investigación en detección de anomalías industriales: sirve como baseline para comparar arquitecturas encoder-decoder en tareas de segmentación de defectos con pocos datos.

## Benchmarks y rendimiento

Los únicos datos publicados son las puntuaciones de validación y del leaderboard de la competición, no benchmarks estándar (MMLU, HumanEval, etc.), que no aplican a este modelo.

| Modelo | Parametros | Puntuacion de validacion | Leaderboard Kaggle |
|---|---|---|---|
| U-Net desde cero (baseline) | 7,8 M | 0,7260 | no disponible |
| U-Net + ResNet-34 | 24,4 M | 0,7567 | no disponible |
| U-Net + EfficientNet-B0 | 6,3 M | 0,7659 | no disponible |
| Ensemble ResNet-34 + EfficientNet-B0 (final) | 30,7 M | 0,7734 | 0,69071 (corte 0,65) |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; por el tamaño del modelo (30,7 M de parámetros, aproximadamente 120 MB en FP32) se estima un consumo inferior a 1 GB, aunque es una estimación, no un dato publicado.
- GPU recomendadas: cualquier GPU con soporte CUDA y al menos 2 GB de VRAM; el modelo es lo bastante pequeño para ejecutarse en GPU de consumo como RTX 3060, RTX 4060 o superiores.
- Cabe en GPU de consumo: sí, con margen amplio dado el reducido número de parámetros.
- Opciones de despliegue: PyTorch nativo con `segmentation-models-pytorch`; no se han publicado pesos en GGUF, ONNX ni integraciones con vLLM, llama.cpp u Ollama (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos en la información disponible. Como referencia cualitativa, dentro del propio repositorio se comparan las cuatro variantes entre sí (U-Net desde cero, ResNet-34, EfficientNet-B0 y ensemble), con los resultados de la tabla de benchmarks. No hay datos de modelos externos de segmentación de defectos industriales con los que contrastar parámetros, contexto o licencia.

## Limitaciones y advertencias

- `defect_b` es el tipo más difícil: solo hay 313 imágenes de entrenamiento y las líneas finas junto al borde de la banda de acero suelen pasarse por alto.
- El modelo genera falsos positivos en `defect_a` y `defect_c`.
- Las puntuaciones de validación son superiores a la del leaderboard (0,7734 frente a 0,69071), lo que sugiere que las imágenes de test difieren ligeramente de las de entrenamiento; el rendimiento en producción podría degradarse de forma similar.
- El modelo está entrenado exclusivamente con imágenes de 128 × 800 píxeles en escala de grises; entradas con otras dimensiones, color o dominios distintos requerirán reentrenamiento o adaptación.
- No es un modelo de lenguaje: no procesa texto, no soporta tool calling ni razonamiento, y no tiene capacidades multilingües.
- Licencia MIT: permite uso comercial y modificación, pero el autor no ofrece garantías ni soporte; conviene validar el modelo en el dominio concreto antes de usarlo en producción.
- Riesgo de sobreajuste al conjunto de la competición (11.393 imágenes), con un conjunto de validación reducido (12 %).
- No se han publicado pesos cuantizados ni versiones optimizadas para despliegue en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/24f1002525/SurfaceGuard-defect-segmentation
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información proporcionada.
