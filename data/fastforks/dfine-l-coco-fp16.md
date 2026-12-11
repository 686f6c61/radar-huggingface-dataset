# fastforks/dfine-l-coco-fp16

## Resumen

dfine-l-coco-fp16 es una conversión a float16 del modelo de detección de objetos D-FINE-Large entrenado sobre COCO, publicado por el colectivo fastforks. No se trata de un modelo nuevo ni de un reentrenamiento: es el checkpoint original de ustc-community/dfine-large-coco (125,6 MB en float32) con las 169 capas BatchNorm plegadas en las convoluciones o capas lineales previas y con parte de los tensores convertidos a float16, sin ningún ajuste posterior. El resultado ocupa 90,0 MB, un 28 % menos, y mantiene la licencia Apache-2.0 del original.

D-FINE es un detector de objetos de la familia DETR (transformer con decoder de consultas) que emplea un backbone jerárquico tipo HGNetv2 y un esquema de refinamiento iterativo de las cajas delimitadoras. La variante "large" es la de mayor capacidad de la familia y se distribuye con pesos preentrenados en COCO (80 clases). Este fork es relevante para quien quiera servir el detector en GPU con menor huella de memoria y menor ancho de banda de carga, ya que fastforks verifica que la salida es byte-idéntica a la del modelo float32 original en sus modos portable y kernels.

La conversión es conservadora: solo 101 de los 601 tensores en coma flotante pasan a float16; el resto (estadísticas de normalización, embeddings, tensores 0-d/1-d, matrices sensibles a la precisión y todos los tensores bajo el encoder y las proyecciones de entrada) permanecen en float32 porque el runner de fastforks los computa así. El fichero se distribuye como safetensors plano y está pensado para cargarse con la librería fastforks, aunque también puede consumirse como un safetensors convencional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | D-FINE (detector DETR con backbone HGNetv2 y refinamiento iterativo de cajas) |
| Parametros totales | no disponible (pesos en 90,0 MB en float16) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no generativo de texto) |
| Tipos de cuantizacion | float16 (mixta: 101 de 601 tensores en fp16, resto fp32) |
| Idiomas soportados | no disponible (no procesa lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo subyacente es D-FINE-Large, un detector de objetos de la estirpe DETR que combina un backbone convolucional jerárquico (HGNetv2) con un encoder y un decoder transformer. La innovación principal de D-FINE es el refinamiento iterativo de las cajas: cada capa del decoder ajusta las coordenadas de las consultas de detección de forma progresiva, lo que mejora la localización fina sin necesidad de mecanismos auxiliares costosos. La cabeza de predicción produce clasificación de 80 clases COCO y regresión de cajas.

No se dispone de información sobre el dataset de entrenamiento más allá de COCO, ni sobre el número de tokens o imágenes, la composición exacta del conjunto ni si hubo fases de ajuste fino adicionales. La model card de este fork no documenta el entrenamiento del modelo base, solo el proceso de conversión: plegado de 169 capas BatchNorm en float32 con la fórmula w' = w·γ/√(σ²+ε) y b' = (b−μ)·γ/√(σ²+ε)+β, seguido de la conversión selectiva a float16. La herramienta `tools/fp16_autokeep.py` verifica que cada tensor computado por el runner es byte-idéntico al del original antes de conservar el plegado.

## Capacidades

- Detección de objetos en imágenes: localización y clasificación de las 80 clases del dataset COCO (personas, vehículos, animales, mobiliario, utensilios, etc.).
- Predicción de cajas delimitadoras con refinamiento iterativo, orientada a una localización precisa de instancias.
- Inferencia en float16 sobre CUDA con verificación de equivalencia numérica respecto al modelo float32.
- Carga en modo portable y en modo kernels dentro del runner de fastforks.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generación de texto: es exclusivamente un modelo de visión para detección.
- No tiene capacidades multilingües ni procesamiento de lenguaje natural.

## Casos de uso

- Moderación de contenido visual: el detector puede identificar personas, objetos o escenas en imágenes subidas por usuarios y activar revisiones automáticas; su tamaño reducido (90 MB) permite desplegarlo en el mismo nodo que el servicio de subida.
- Análisis de imágenes en aplicaciones móviles o de borde: al ocupar menos de 100 MB en float16, cabe en dispositivos con memoria limitada y se puede servir con latencias bajas en GPUs de consumo.
- Automatización de inventario y logística: detección de cajas, palés y productos en imágenes de almacén para conteo y control de stock, aprovechando las 80 clases COCO como base y ajustando la cabeza si se requiere un dominio específico.
- Seguridad y videovigilancia: detección de personas y vehículos en fotogramas de cámara, con el ahorro de memoria que permite procesar varios flujos en una sola GPU.
- Preetiquetado para pipelines de anotación: generar cajas candidatas sobre grandes lotes de imágenes antes de la revisión humana, reduciendo el coste de etiquetado en proyectos de visión.
- Prototipado e investigación en detección de objetos: servir de baseline reproducible y ligero para comparar arquitecturas DETR o para experimentar con el plegado de BatchNorm y la conversión fp16 sin perder fidelidad numérica.
- Despliegue en entornos con restricciones de ancho de banda: el fichero de 90 MB frente a los 125,6 MB del original acelera la descarga y el arranque en contenedores efímeros o funciones serverless.

## Benchmarks y rendimiento

La model card no publica métricas de precisión (mAP, AP50, etc.) del modelo base ni de esta conversión. Solo documenta la verificación de equivalencia numérica frente al original:

| Modo | Este fichero: error medio / máximo | Original: error medio / máximo | Salida vs original | Resultado |
|---|---|---|---|---|
| portable | boxes: 0,04295 / 0,1604 (límite 0,2 / 1) | boxes: 0,04295 / 0,1604 (límite 0,2 / 1) | idéntica | PASS |
| kernels | boxes: 0,04474 / 0,1577 (límite 0,2 / 1) | boxes: 0,04474 / 0,1577 (límite 0,2 / 1) | idéntica | PASS |

No se han publicado resultados de benchmarks de detección (mAP en COCO u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; los pesos ocupan 90 MB en float16, por lo que la inferencia cabe holgadamente en cualquier GPU con al menos 1-2 GB libres, incluyendo las integradas.
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA; la verificación se realizó en una NVIDIA GeForce RTX 5060 Ti con torch 2.14.1+cu130.
- Cabe en GPU de consumo: sí, en modelos como RTX 3060, RTX 4060, RTX 4090 o superiores, y también en GPUs de portátil.
- Opciones de despliegue: la librería fastforks (modos portable y kernels); al ser un safetensors plano, puede cargarse con PyTorch estándar si se reconstruye el modelo D-FINE original.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros / tamano | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dfine-l-coco-fp16 (este) | 90,0 MB en fp16 | no aplica | equivalente al original (verificado) | Apache-2.0 | Hugging Face |
| ustc-community/dfine-large-coco | 125,6 MB en fp32 | no aplica | referencia float32 | Apache-2.0 | Hugging Face |
| Otros detectores DETR de la familia D-FINE (small, medium) | no disponible | no aplica | no disponible | Apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks comparativos con otros detectores en la información proporcionada.

## Limitaciones y advertencias

- Solo detecta las 80 clases de COCO; cualquier objeto fuera de ese vocabulario no se reconocerá.
- No es un modelo generativo: no produce texto, no razona y no soporta agentes ni tool calling.
- La conversión a float16 es selectiva y depende de que el runner de fastforks compute ciertos tensores en float32; usarlo con otro framework sin respetar ese esquema puede degradar la precisión o fallar la carga.
- Riesgo de alucinación en el sentido de falsos positivos y cajas mal localizadas en escenas con oclusión, objetos pequeños o dominios distintos a COCO; no hay métricas publicadas para cuantificarlo.
- Sesgos conocidos: los del dataset COCO (posible sesgo hacia ciertas categorías, contextos urbanos y demografía de las imágenes de entrenamiento); no se documentan análisis adicionales.
- Licencia Apache-2.0 permite uso comercial, pero los derechos de autor permanecen con los autores originales; la conversión es de los mantenedores de fastforks.
- fastforks no está afiliado a los autores del modelo base.
- No se documentan limitaciones idiomáticas porque el modelo no procesa lenguaje.

## Enlaces

- Hugging Face: https://huggingface.co/fastforks/dfine-l-coco-fp16
- Modelo base: https://huggingface.co/ustc-community/dfine-large-coco
- Repositorio fastforks: https://github.com/kleinicke/fastforks
- Herramienta de conversión fp16: https://github.com/kleinicke/fastforks/blob/2d336cac46fc4adf2f242c197ff615e1a09e6a71/tools/fp16_autokeep.py
- Repositorio D-FINE: https://github.com/Peterande/D-FINE
- Licencia upstream: https://github.com/Peterande/D-FINE/blob/HEAD/LICENSE
