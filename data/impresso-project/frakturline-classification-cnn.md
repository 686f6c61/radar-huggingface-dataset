# impresso-project/frakturline-classification-cnn

## Resumen

Fraktur/Other Text-Line Classifier es un modelo de clasificación binaria de imágenes desarrollado por el proyecto Impresso (EPFL) para distinguir si una línea de texto escaneada de un documento histórico está compuesta en tipografía Fraktur (gótica o blackletter) o en otra tipografía (fundamentalmente latina, romana o Antiqua). El modelo resuelve un problema previo y crítico en pipelines de OCR histórico: enrutar cada línea hacia el motor de reconocimiento adecuado, ya que los modelos de OCR entrenados para letra latina funcionan mal sobre Fraktur y viceversa.

Se trata de una CNN de tres capas con LayerNorm y Dropout, de aproximadamente 2,1 millones de parámetros, que recibe una imagen en escala de grises redimensionada a 60 × 800 píxeles y emite un único logit (positivo = Fraktur). La versión actual es la v1.2.0, entrenada con 33 091 líneas curadas manualmente o asistidas por IA (13 701 Fraktur y 19 390 otras), y alcanza un 99,95 % de accuracy y un F1 de 99,95 % para la clase Fraktur sobre un conjunto de test congelado de 2 000 imágenes.

Su relevancia actual radica en el contexto de digitalización masiva de prensa histórica europea (millones de páginas en alemán, francés y luxemburgués) dentro del proyecto Impresso, donde la clasificación previa de tipografía condiciona la calidad del OCR posterior. El modelo es ligero, desplegable en CPU y publicado bajo licencia AGPL-3.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BinaryClassificationCNN: CNN de 3 capas con LayerNorm y Dropout |
| Parametros totales | ~2,1 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (clasificador de imagen; entrada fija de 60 × 800 px) |
| Tipos de cuantizacion | no disponible (no se documentan formatos cuantizados) |
| Idiomas soportados | de, fr, lb (idiomas de los documentos históricos procesados) |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch (checkpoint; pipeline.py en el repositorio) |

## Arquitectura y entrenamiento

La red es una CNN secuencial de tres bloques convolucionales seguidos de dos capas totalmente conectadas. La entrada es una imagen en escala de grises de 1 × 60 × 800 píxeles. El primer bloque aplica Conv2d(1→32), ReLU y MaxPool2d, con LayerNorm de forma [32, 30, 400]. El segundo aplica Conv2d(32→64), ReLU, MaxPool2d, LayerNorm [64, 15, 200] y Dropout(0,15). El tercero aplica Conv2d(64→128), LayerNorm [128, 15, 200], ReLU y AdaptiveMaxPool2d(1×8), aplanando a 1 024 dimensiones antes de una capa FC(128) con ReLU y la capa final FC(1). La salida es un único logit: si es mayor que 0 se clasifica como Fraktur (equivalente a sigmoid > 0,5).

El entrenamiento usa BCEWithLogitsLoss, optimizador Adam con lr = 1e-4 y ReduceLROnPlateau (factor 0,5, paciencia 2), hasta 20 épocas con early stopping (paciencia 8); el mejor checkpoint de la v1.2.0 se alcanzó en la época 18, con semilla 42. Las aumentaciones incluyen rotación aleatoria de ±2°, ruido gaussiano (σ = 0,05) y enmascarado aleatorio a la derecha (p = 0,15, hasta el 50 % del ancho) para mejorar la robustez en líneas cortas. Se equilibró la clases con WeightedRandomSampler (aproximadamente 19,4 k de "other" frente a 13,7 k de "fraktur"). La versión v1.2.0 parte de un lote de entrenamiento de Hamburgo/SUB depurado y verificado (se reclasificaron 2 líneas de Antiqua de fraktur a other y se movieron 21 líneas de Fraktur de crap a fraktur). La v1.1.0 había añadido unas 570 líneas curadas del *Hamburger Echo* (1887-1932) y muestras menores de otros periódicos de Hamburgo.

## Capacidades

- Clasificación binaria de líneas de texto: determina si una imagen de línea escaneada corresponde a Fraktur o a otra tipografía (principalmente Antiqua).
- Entrada de imagen en escala de grises redimensionada y rellenada a 60 × 800 píxeles.
- Compatible con entradas en lote y con rutas locales o URLs remotas a través del pipeline `FrakturPipeline`.
- Diseñado específicamente para documentos históricos europeos en alemán, francés y luxemburgués.
- Capacidades de OCR en sí: no aplica; el modelo solo clasifica la tipografía, el reconocimiento se delega a otros motores.
- Tool calling / function calling: no disponible (no aplica).
- Soporte de agentes o razonamiento multi-paso: no disponible (no aplica).
- Modo thinking, visión general o audio: no disponible (no aplica).

## Casos de uso

- Enrutado previo de OCR en pipelines de digitalización: segmentar una página histórica en líneas, ejecutar este clasificador por línea y enviar las líneas Fraktur a un modelo de OCR especializado en blackletter y las demás a un modelo de OCR latino estándar. Es el caso de uso original en Impresso y reduce los errores de reconocimiento.
- Procesamiento masivo de prensa histórica europea: con un modelo de 2,1 M de parámetros se puede inferir sobre millones de líneas en CPU, integrándolo en un pipeline ya existente de segmentación de líneas.
- Investigación en humanidades digitales: clasificar automáticamente cuántas líneas o qué proporción de un periódico histórico está en Fraktur frente a Antiqua, lo que permite estudiar la evolución tipográfica de una cabecera a lo largo de sus años de publicación (por ejemplo, el *Hamburger Echo* entre 1887 y 1932).
- Catalogación y priorización de fondos de archivo: etiquetar previamente conjuntos de páginas para decidir qué material requiere revisión humana o un OCR más caro.
- Validación de calidad de OCR: usar las líneas clasificadas con alta confianza (el clasificador devuelve un score) como conjunto de control para detectar cabeceras o secciones con problemas de reconocimiento.
- Construcción de conjuntos de datos anotados: como primer filtro para seleccionar líneas Fraktur que alimenten futuros ciclos de entrenamiento de modelos de OCR, tal como ha hecho el propio proyecto con las líneas del *Hamburger Echo*.

## Benchmarks y rendimiento

Evaluación oficial sobre el conjunto de test congelado `impresso-project/frakturline-testset` (2 000 imágenes equilibradas, 1 000 por clase, excluidas estrictamente del entrenamiento; commit del dataset `1b2bb656f6b0162ceac8c905ca4f773a8c918468`):

| Metrica | v1.2.0 | v1.1.0 | legacy |
|---|---:|---:|---:|
| Accuracy | 99,95 % | 99,80 % | 99,75 % |
| Precision (Fraktur) | 100,0 % | 100,0 % | 100,0 % |
| Recall (Fraktur) | 99,9 % | 99,6 % | 99,5 % |
| F1 (Fraktur) | 99,95 % | 99,80 % | 99,75 % |
| FP / FN | 0 FP / 1 FN | 0 FP / 4 FN | 0 FP / 5 FN |

Nota: el conjunto de test congelado no incluye líneas de los periódicos de Hamburgo añadidos en la v1.1.0, por lo que estas métricas demuestran que el rendimiento se mantiene en el benchmark existente, no la mejora sobre el *Hamburger Echo*.

## Requisitos de hardware

- VRAM estimada para inferencia: marginal (el modelo tiene ~2,1 M de parámetros y entradas de 1 × 60 × 800 px). Inferencia totalmente viable en CPU; se pueden procesar lotes grandes de líneas en una GPU de gama media sin superar los cientos de MB.
- GPU recomendadas: cualquier GPU con PyTorch disponible (A100, H100, L40S, RTX 4090, RTX 3090, T4). No requiere aceleradores de mayor calibre.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer, incluido GPU integrada o incluso sin GPU (CPU).
- Opciones de despliegue: PyTorch directamente con el `pipeline.py` publicado en el repositorio de Hugging Face; integración en pipelines de segmentación/línea propios; no se documenta soporte oficial para vLLM, llama.cpp, Ollama o TGI (no aplica a un CNN de imagen).
- Latencia y throughput estimados: no publicados. Por el tamaño del modelo (2,1 M de parámetros) se espera un throughput muy elevado por lotes en CPU y GPU, pero no hay cifras oficiales documentadas.

## Comparativa con modelos similares

No se han publicado comparativas con otros clasificadores de tipografía en la información disponible. En el ámbito de separación Fraktur/Antiqua sí existen trabajos de la comunidad de reconocimiento de documentos históricos, pero el autor no ofrece referencias directas en la model card. Se provee por tanto una tabla con los datos propios y se marca como no disponible cualquier alternativa comparable.

| Modelo | Parametros | Entrada | Licencia | Contexto / tarea | Datos |
|---|---|---|---|---|---|
| impresso-project/frakturline-classification-cnn v1.2.0 | ~2,1 M | imagen 60 × 800 | AGPL-3.0 | clasificación binaria de línea | 99,95 % accuracy, F1 99,95 % |
| Alternativas comunidad | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: el modelo se ha entrenado con prensa histórica europea (alemán, francés y luxemburgués). La distribución de estilos tipográficos, grabados y calidad de escaneo fuera de esos fondos puede degradar la generalización.
- Riesgo de alucinación: no aplica (clasificador binario); el principal riesgo es la clasificación errónea con scores próximos a 0,5, especialmente en líneas cortas o degradadas.
- Limitación de contexto: la entrada está fijada a 60 × 800 píxeles; líneas extremadamente altas, muy bajas o con proporciones muy distintas deben redimensionarse y rellenarse antes de la inferencia.
- Rendimiento reportado en el *Hamburger Echo*: la mejora de la v1.1.0 no está medida en el test congelado; en cabeceras tipográficamente muy distintas a las del entrenamiento podría seguir habiendo errores.
- Licencia AGPL-3.0: si se integra el modelo en un servicio en red, la AGPL obliga a distribuir el código fuente correspondiente; evaluar antes de un despliegue comercial cerrado.
- Calidad de las etiquetas: parte del conjunto de entrenamiento se curó con asistencia de IA; la model card documenta depuración en la v1.2.0 pero no una auditoría exhaustiva del resto del corpus.
- No usar el testset congelado para entrenamiento; está publicado como dataset separado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/impresso-project/frakturline-classification-cnn
- Dataset de entrenamiento: https://huggingface.co/datasets/impresso-project/frakturline-dataset (tag v1.2.0, commit 1c53a82153aebe17d50a4d3b4d2cac80c7eefc5a)
- Testset congelado: https://huggingface.co/datasets/impresso-project/frakturline-testset
- Repositorio workbench de entrenamiento: https://github.com/impresso/impresso-frakturline-classifier-workbench
- Proyecto Impresso: https://impresso-project.ch/
- Pipeline de uso (`pipeline.py`) en el repositorio del modelo: disponible en el propio repo de Hugging Face
