# iaac-maai/hackathon-team7-material-finder-ae

## Resumen

Material Finder v3 es un modelo de extracción de características de imagen especializado en reconocimiento de materiales de construcción, desarrollado por el equipo 7 (Ugo, Alvaro, Sneha) durante el hackathon AI Methods I del IAAC en noviembre de 2026. El modelo parte de un DINOv2-small congelado (22 M de parámetros) y añade un autoencoder supervisado propio de 410.912 parámetros que comprime las 768 dimensiones de salida del backbone en un código latente de 32 números, entrenado con una combinación de error de reconstrucción y pérdida contrastiva supervisada.

El problema que resuelve es concreto: dada una fotografía de una superficie (fachada, suelo o acabado de pared), devuelve los 5 parches de material más similares de una galería de 3.900 parches, una respuesta de material clasificada (por ejemplo "carpet 60% · tile 20% · ceramic 20%") y una señal de "foto inusual" basada en el error de reconstrucción del autoencoder. Está empaquetado como un único archivo ONNX de 90 MB, lo que facilita su despliegue en entornos de producción sin dependencias de frameworks de deep learning pesados.

Es relevante porque demuestra que un backbone congelado de tamaño pequeño, combinado con una cabeza ligera entrenada de forma supervisada, puede alcanzar un precision@5 de 0,765 en la galería de la aplicación, muy por encima del 0,647 de la versión anterior sin supervisión y del 0,14 de la primera aproximación basada en píxeles. El modelo se distribuye con licencia MIT y todos los artefactos necesarios para reproducir la búsqueda por similitud.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DINOv2-small congelado (ViT) + autoencoder supervisado (MLP) |
| Parametros totales | 22 M (backbone) + 410.912 (autoencoder propio) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada 224 × 224 px) |
| Tipos de cuantizacion | no disponible (se distribuye en ONNX float32) |
| Idiomas soportados | no disponible (modelo de imagen, sin componente textual) |
| Licencia | MIT |
| Formato de pesos | ONNX (material_finder.onnx, 90 MB) y PyTorch (material_finder_ae.pt) |

## Arquitectura y entrenamiento

La arquitectura es un pipeline de dos etapas. Primero, una imagen RGB se recorta al cuadrado central, se conserva su mitad central, se redimensiona a 224 × 224 con interpolación bilineal de PIL y se normaliza con estadísticas de ImageNet. Esa imagen pasa por un DINOv2-small congelado que produce un vector de 768 dimensiones (concatenación del token de clase y la media de los tokens de parche). Después, un autoencoder propio estandariza esas 768 características con la media y desviación del conjunto de entrenamiento y las comprime mediante `Linear(768→256) → ReLU → Linear(256→32)` hasta un código latente de 32 dimensiones, normalizado a longitud 1. El decodificador `Linear(32→256) → ReLU → Linear(256→768)` solo se usa para calcular el error de reconstrucción que alimenta la puntuación de "foto inusual".

El entrenamiento del autoencoder (410.912 parámetros) usa una pérdida combinada: error de reconstrucción MSE sobre las características estandarizadas con ruido gaussiano 0,5 en la entrada (denoising) más 0,3 veces una pérdida contrastiva supervisada (Khosla et al. 2020, temperatura 0,1) aplicada sobre el código de longitud 1. El optimizador es AdamW con learning rate 1e-3, weight decay 1e-4, batch size 256, 30 épocas y semilla 42. Los datos provienen de MINC-2500 (split 1, licencia CC BY 4.0), restringido a las 13 clases de materiales de construcción: 27.625 parches de entrenamiento, 1.625 de validación y 3.250 de test. La búsqueda se realiza por distancia euclídea entre códigos de longitud 1, equivalente a distancia coseno.

## Capacidades

- Extracción de características de imagen: genera un código latente de 32 dimensiones a partir de una imagen de 224 × 224 px.
- Búsqueda por similitud: recupera los 5 parches de material más cercanos de una galería de 3.900 parches (300 por cada uno de los 13 materiales).
- Clasificación de material: agrega los votos de los 5 vecinos y devuelve los materiales con una cuota de al menos 0,2, con un máximo de 3.
- Detección de fotos inusuales: el error de reconstrucción del autoencoder actúa como puntuación de rareza.
- Procesamiento de imágenes de superficies del entorno construido: fachadas, suelos y acabados de pared.
- Inferencia vía ONNX Runtime, sin necesidad de PyTorch en producción.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente visual de extracción de características.

## Casos de uso

- Catalogación automática de materiales en estudios de arquitectura: el modelo permite subir fotos de obra y obtener los materiales más probables con sus códigos latentes, agilizando la documentación de acabados en proyectos existentes.
- Asistentes de selección de materiales para interiorismo: integrado en una aplicación web, el usuario fotografía una pared o suelo y recibe sugerencias de materiales similares de un catálogo curado, con la ventaja de que la búsqueda se hace sobre códigos de 32 números y es inmediata.
- Control de calidad en obra: comparar fotografías de acabados instalados contra una galería de referencia para detectar desviaciones (por ejemplo, un tile que no coincide con la especificación) usando la puntuación de foto inusual como alerta.
- Gestión de bibliotecas de texturas para renderizado 3D: indexar automáticamente texturas por material para que los artistas encuentren rápidamente sustitutos coherentes en proyectos de visualización arquitectónica.
- Detección de materiales en imágenes de satélite o dron a baja altura: el modelo puede aplicarse a parches de fachada o cubierta para inventariar materiales en entornos urbanos, siempre que se respete la resolución de entrada de 224 px.
- Filtrado previo en pipelines de anotación: usar la clasificación de material como etiquetado automático de primer paso en conjuntos de imágenes de construcción, reduciendo el esfuerzo manual de anotación.
- Recomendación de materiales sostenibles: dado que la galería incluye swatches CC0 de ambientCG y Poly Haven, el modelo puede mapear una foto real a materiales de catálogo con enlaces a su origen, facilitando la sustitución por alternativas documentadas.

## Benchmarks y rendimiento

La model card reporta la evolución del precision@5 sobre el mismo split, semilla y métrica (aleatorio = 1/13 ≈ 0,077):

| Configuracion | precision@5 |
|---|---|
| v1: autoencoder convolucional sobre píxeles 64 px, latente 32, euclídea | 0,140 |
| Ronda 1: más píxeles, zoom central, 5 regularizadores | 0,138–0,149 |
| Ronda 1: ResNet-18 congelado + autoencoder de características | 0,414 |
| Ronda 2: características de textura Gram de ResNet-18 | 0,363 |
| Ronda 2: DINOv2-small, parche completo, coseno | 0,582 |
| Ronda 2: DINOv2-small, recorte central, coseno (v2) | 0,647 |
| Ronda 2: DINOv2-small, media de completo + espejo + centro, coseno | 0,652 |
| v3: DINOv2-small, recorte central, autoencoder supervisado (reconstrucción + contrastiva), coseno | 0,765 |

Además, la model card indica que el material correcto es la primera sugerencia para el 80 % de las fotos de test y está en el top 3 para el 88 % (aleatorio: 8 %). Los materiales más difíciles son metal, espejo y paredes pintadas.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo ONNX pesa 90 MB en float32, por lo que la inferencia cabe holgadamente en cualquier GPU con al menos 1 GB de VRAM; en CPU también es viable.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) o superior; también funciona en Apple Silicon vía ONNX Runtime con CoreML.
- Cabe en GPU consumer: sí, en prácticamente todas, incluidas integradas con suficiente memoria compartida.
- Opciones de despliegue: ONNX Runtime (recomendado, es el formato distribuido), conversión a otros runtimes ONNX, o uso del archivo PyTorch `material_finder_ae.pt` si se quiere integrar en un pipeline PyTorch con DINOv2.
- Latencia y throughput estimados: no disponibles en la información proporcionada; al tratarse de un backbone ViT-small con una cabeza MLP de 410 K parámetros, la latencia esperada es de milisegundos por imagen en GPU y decenas de milisegundos en CPU, pero no se han publicado cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | precision@5 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Material Finder v3 (este) | 22 M + 410 K | 224 × 224 px | 0,765 | MIT | Hugging Face, ONNX |
| DINOv2-small sin ajuste (v2) | 22 M | 224 × 224 px | 0,647 | Apache 2.0 (DINOv2) | Hugging Face |
| ResNet-18 + autoencoder | 11 M + cabeza | 224 × 224 px | 0,414 | BSD-3 (ResNet) | PyTorch Hub |
| Autoencoder convolucional v1 | no disponible | 64 × 64 px | 0,140 | MIT (equipo) | Repo del hackathon |

La comparativa se limita a las variantes evaluadas por el propio equipo, ya que no se han publicado comparaciones con otros modelos de reconocimiento de materiales en la información disponible.

## Limitaciones y advertencias

- El modelo está entrenado exclusivamente con las 13 clases de materiales de construcción de MINC-2500; no reconoce materiales fuera de ese conjunto (comida, cielo, piel, follaje, etc.) y los tratará como "inusuales" o los mapeará erróneamente.
- Los materiales más difíciles son metal, espejo y paredes pintadas, según reconoce la propia model card; la precisión cae en esos casos.
- El preprocesado asume que el material de interés está en el centro de la imagen y recorta la mitad central; fotos con el material descentrado o con mucho contexto alrededor pueden degradar el resultado.
- La puntuación de "foto inusual" se basa en el error de reconstrucción y puede dar falsos positivos con texturas poco representadas en el entrenamiento.
- El modelo no procesa texto ni mantiene conversaciones; no es adecuado para tareas de razonamiento, código o agentes.
- La licencia MIT permite uso comercial, pero el dataset MINC-2500 es CC BY 4.0 y requiere citar a Bell et al. (2015) si se redistribuye o se usa en trabajos derivados.
- No se han publicado análisis de sesgos demográficos ni geográficos; al ser un modelo de materiales, el riesgo principal es de cobertura (materiales de construcción poco comunes en el dataset) más que social.
- El repositorio tiene solo 197 descargas y 2 likes, por lo que no hay validación externa independiente de los resultados reportados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/iaac-maai/hackathon-team7-material-finder-ae
- Código del hackathon: https://github.com/iaac-maai/hackathon-team7-MINC_2500_material_patches
- Dataset MINC-2500 (split 1): https://huggingface.co/datasets/mcimpoi/minc-2500_split_1
- Modelo base DINOv2-small: https://huggingface.co/facebook/dinov2-small
- Paper MINC (Bell et al., 2015): https://arxiv.org/abs/1506.02753
- Paper de pérdida contrastiva supervisada (Khosla et al., 2020): https://arxiv.org/abs/2004.11362
- Swatches CC0 de ambientCG: https://ambientcg.com/
- Swatches CC0 de Poly Haven: https://polyhaven.com/
