# kornia/affnet

## Resumen

AffNet es una red neuronal convolucional desarrollada por Dmytro Mishkin, Filip Radenovic y Jiri Matas (ECCV 2018) que estima la matriz de forma afín de 2×2 para un parche de keypoint ya detectado. El objetivo es que los descriptores calculados posteriormente sobre el parche normalizado sean invariantes a transformaciones afines, algo crítico en tareas de correspondencia de imágenes con cambios de perspectiva o escala. Los pesos se distribuyen como checkpoint de PyTorch bajo el identificador `kornia/affnet` y se consumen desde la librería Kornia mediante `kornia.feature.LAFAffineShapeEstimator`.

El modelo se entrenó de forma conjunta con HardNet para maximizar la discriminabilidad de los parches normalizados afínmente, no solo su repetibilidad geométrica. Es un componente auxiliar dentro de pipelines de visión por computador clásica-moderna: detección de keypoints (por ejemplo, con DoG o Hessian), estimación de forma afín con AffNet y descripción con HardNet o SIFT. No es un modelo de lenguaje ni un modelo generativo: no procesa texto y no tiene ventana de contexto en el sentido habitual.

Su relevancia actual radica en que sigue siendo un bloque de referencia en librerías de visión open source (Kornia) para tareas de homografía, emparejamiento de imágenes (image matching), reconstrucción 3D y SLAM basado en features, con licencia MIT y pesos ligeros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN (estimador de forma afín sobre parches de keypoint) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de texto) |
| Tipos de cuantizacion | no disponible (checkpoint PyTorch de precisión estándar) |
| Idiomas soportados | no aplica (modelo de visión) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`AffNet.pth`) |

## Arquitectura y entrenamiento

AffNet es una red convolucional que recibe un parche de imagen centrado en un keypoint y devuelve la matriz de forma afín de 2×2 que describe la elipse/región afín óptima para ese parche. El entrenamiento se realizó de forma conjunta con HardNet (descriptor de parches), de modo que la señal de supervisión no es solo la repetibilidad geométrica de los keypoints, sino la discriminabilidad de los descriptores extraídos tras normalizar el parche con la transformación estimada. Este planteamiento corresponde al trabajo "Repeatability is Not Enough: Learning Affine Regions via Discriminability" (ECCV, 2018).

No se dispone en la información proporcionada de detalles cuantitativos sobre número de capas, canales, tamaño del dataset de entrenamiento ni número de iteraciones. Se sabe que el checkpooint por defecto es `AffNet.pth`, distribuido desde el repositorio de Hugging Face de kornia y vinculado al repositorio original `ducha-aiki/affnet`.

## Capacidades

- Estimación de la matriz de forma afín de 2×2 para un parche de keypoint detectado previamente.
- Normalización geométrica de parches para hacer que los descriptores posteriores sean invariantes a cambios de perspectiva, escala no uniforme y rotación.
- Integración directa en Kornia mediante `kornia.feature.LAFAffineShapeEstimator`.
- Trabajo conjunto con descriptores como HardNet para matching de imágenes.
- Uso dentro de pipelines de detección de keypoints + estimación de orientación + descripción.
- No soporta tool calling, agentes, razonamiento multi-paso, generación de texto, matemáticas ni capacidades multilingües.
- No incluye visión generativa, audio ni modo de razonamiento ("thinking mode").

## Casos de uso

- Emparejamiento de imágenes con cambios de perspectiva: AffNet estima la forma afín de cada keypoint antes de calcular el descriptor, de modo que puntos vistos desde ángulos distintos producen descriptores comparables. Es especialmente útil en pares de imágenes con rotaciones y vistas oblicuas.
- Homografía y stitching de panorámicas: en la construcción de mosaicos, el emparejamiento entre imágenes con perspectiva diferente mejora cuando los parches se normalizan afínmente con AffNet antes de describirlos.
- Reconstrucción 3D y estructura a partir del movimiento (SfM): como bloque de extracción de correspondencias en pipelines tipo COLMAP o similares, donde la invariancia afín reduce falsos emparejamientos entre vistas con ángulos diversos.
- SLAM basado en features: en entornos donde la cámara cambia de inclinación, AffNet aporta normalización de parches que mejora la asociación entre frames consecutivos o frente a un mapa de landmarks.
- Reconocimiento de objetos y localización: para localizar un objeto concreto en imágenes capturadas desde distintos ángulos, usando AffNet+HardNet como back-end de matching.
- Registro de imágenes médicas o satelitales con transformaciones afines: en aplicaciones donde se alinean dos imágenes de la misma escena con distorsiones de perspectiva y escala, AffNet normaliza los parches de correspondencia.
- Investigación en visión por computador: como punto de comparación o módulo base en experimentos sobre estimación de regiones afines, repetibilidad y discriminabilidad en descriptores locales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Al ser una CNN ligera sobre parches de tamaño reducido, el checkpoint cabe en GPU de consumo; el uso típico en Kornia es en CPU o en GPU modesta.
- No se han publicado cifras de VRAM concreta en la información disponible; el tamaño del repositorio en Hugging Face es de 0.0 GB (checkpoint pequeño).
- GPU recomendadas: no disponible en la información proporcionada; por su naturaleza CNN de matching, caben en RTX 4090, RTX 3090, A100, H100 sin problema, y probablemente en cualquier GPU consumer con suficiente VRAM para cargar parches en batch.
- Opciones de despliegue: uso directo con PyTorch y Kornia (`kornia.feature.LAFAffineShapeEstimator`), sin necesidad de servidores de inferencia como vLLM, TGI o llama.cpp (no aplican a este tipo de modelo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| kornia/affnet | CNN de estimación afín | no disponible | no aplica | no disponible | MIT | Hugging Face (kornia), repo original ducha-aiki/affnet |
| Otras alternativas | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la información proporcionada para establecer una comparativa numérica con modelos como HardNet, SIFT o variantes afines.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no procesa texto, no tiene contexto y no soporta idiomas.
- Requiere un keypoint ya detectado como entrada; no detecta keypoints por sí mismo.
- Su rendimiento depende de la calidad de los parches de keypoint y del pipeline en el que se integre.
- Riesgo de emparejamientos incorrectos en escenas con texturas repetitivas o cambios de iluminación severos (comportamiento típico de descriptores locales, sin datos específicos publicados aquí).
- Licencia MIT: permite uso comercial con atribución, sin restricciones conocidas de uso.
- No se han publicado en la información proporcionada datos de sesgos, benchmarks ni comparativas; cualquier afirmación de rendimiento debe validarse en el pipeline concreto.
- En despliegues de producción, debe considerarse el coste de ejecutar AffNet sobre cada keypoint (normalmente en batch) y su integración con el detector y el descriptor elegidos.

## Enlaces

- Hugging Face: https://huggingface.co/kornia/affnet
- Repositorio original: https://github.com/ducha-aiki/affnet
- Documentación de Kornia (`LAFAffineShapeEstimator`): https://kornia.readthedocs.io/en/latest/feature.html
- Paper (ECCV 2018) — citado en la model card como "Repeatability is Not Enough: Learning Affine Regions via Discriminability" (Mishkin, Radenovic, Matas)
