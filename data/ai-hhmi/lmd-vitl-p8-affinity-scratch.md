# ai-hhmi/lmd-vitl-p8-affinity-scratch

## Resumen

lmd-vitl-p8-affinity-scratch es un modelo de segmentación de imágenes volumetricas especializado en microscopia electronica y de expansion 3D, desarrollado por AI-HHMI. Predice afinidades por voxel entre neuronas, es decir, la probabilidad de que dos voxeles separados por un desplazamiento concreto pertenezcan al mismo objeto biologico. El modelo resuelve el cuello de botella de la segmentacion neuronal en connectomica, donde reconstruir el cableado del tejido nervioso a escala de nanometros requiere separar membranas y procesos neuronales de forma automatica y fiable.

Tecnicamente es un hibrido entre un encoder Vision Transformer 3D (DINOv3 ViT-L adaptado a parches de 8³ voxeles) y un decoder UNETR ligero de 1,85 M de parametros. El encoder parte de inicializacion aleatoria y se preentrena con SimMIM sobre el dataset LMD, tras lo cual se afina de extremo a extremo con el decoder sobre 41 volumenes etiquetados. El checkpoint publicado corresponde al paso 75.000 de una ejecucion de 100.000 pasos, seleccionado por su rendimiento en el split de ajuste del benchmark.

El modelo es relevante porque ofrece una via reproducible y abierta para la segmentacion de neuronas en volumenes de microscopia con resolucion de 8 nm, con pesos en fp32, configuracion explicita de los desplazamientos de afinidad y un pipeline de inferencia documentado para ventanas de 256³. Su licencia DINOv3 y su dependencia del repositorio mia-train condicionan su uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer 3D (DINOv3 ViT-L) con decoder UNETR |
| Parametros totales | 304.815.008 (303 M encoder + 1,85 M decoder) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de inferencia documentada de 256³ voxeles) |
| Tipos de cuantizacion | no disponible (pesos publicados en fp32) |
| Idiomas soportados | no aplica (modelo de vision, sin capacidades linguisticas) |
| Licencia | dinov3-license (other) |
| Formato de pesos | safetensors (fp32, 1,22 GB) |

## Arquitectura y entrenamiento

El encoder es un DINOv3 ViT-L adaptado a datos 3D, con parches de 8³ voxeles y 303 M de parametros. Se inicializa de forma aleatoria y se preentrena con SimMIM sobre el dataset LMD durante 100.000 pasos. Sobre esa base, el modelo completo anade un decoder UNETR de 1,85 M de parametros que lee los bloques 8, 16 y 24 del encoder (skip_layers [7, 15, 23], indexados desde cero) junto con la imagen cruda, y realiza tres upsamplings por factor 2 con 64, 32 y 16 canales a strides 4, 2 y 1 respectivamente. La salida son seis canales de logits de afinidad, uno por cada desplazamiento definido en config["offsets"].

El afinamiento se realizo de extremo a extremo sobre 41 volumenes etiquetados. El checkpoint publicado es el paso 75.000 de una ejecucion de 100.000 pasos y fue el que mejor puntuo en el split de ajuste del benchmark. La innovacion principal reside en la combinacion de un encoder ViT 3D preentrenado con SimMIM y un decoder UNETR ligero que explota caracteristicas intermedias multi-escala, manteniendo el coste del decoder muy bajo respecto al del encoder.

## Capacidades

- Prediccion de afinidades por voxel para segmentacion de neuronas en volumenes 3D de microscopia electronica y de expansion.
- Salida de seis canales de afinidad correspondientes a los desplazamientos (1,0,0), (0,1,0), (0,0,1), (10,0,0), (0,10,0) y (0,0,10) en voxeles.
- Procesamiento de imagenes de un solo canal con ejes ordenados (x, y, z) e intensidades normalizadas en [0, 1].
- Inferencia sobre ventanas de 256³ voxeles con solapamiento y promedio ponderado para cubrir volumenes completos.
- Extraccion de caracteristicas intermedias del encoder para reutilizarlas con otras cabezas de segmentacion.
- No dispone de tool calling, capacidades de agente, generacion de texto ni procesamiento de lenguaje.

## Casos de uso

- Reconstruccion de connectomas: el modelo genera afinidades que, tras un watershed mutex y el filtrado de segmentos menores de 20.000 voxeles, permiten reconstruir el cableado neuronal de un volumen de microscopia electronica.
- Segmentacion de neuronas en microscopia de expansion: al operar a 8 nm isotropicos y aceptar intensidades normalizadas, se aplica directamente a volumenes de expansion microscopy previamente remuestreados.
- Analisis de organulos y estructuras celulares: el encoder puede reutilizarse con otras cabezas, como demuestra el modelo hermano lmd-vitl-p8-cellmap-lvd entrenado para clases de organulos CellMap.
- Pipelines de neurociencia a gran escala: la prediccion por ventanas de 256³ con stride de 128 y promedio ponderado permite procesar volumenes completos de forma paralelizable en GPU.
- Investigacion en segmentacion 3D: sirve como baseline reproducible para comparar estrategias de preentrenamiento (SimMIM desde cero frente a inicializacion DINOv3) y de decodificacion.
- Prototipado de nuevos dominios de microscopia: la separacion entre encoder y decoder facilita sustituir la cabeza UNETR por otra tarea de segmentacion manteniendo el encoder preentrenado.
- Curacion de datos de entrenamiento: las afinidades predichas pueden usarse para preetiquetar volumenes y acelerar la anotacion manual por expertos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica unicamente que el checkpoint del paso 75.000 fue el que mejor puntuo en el split de ajuste del benchmark interno, sin detallar metricas numericas.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en fp32 ocupan 1,22 GB; con autocast bf16 y ventanas de 256³ el consumo es mayor por las activaciones, aunque no se especifica una cifra concreta.
- GPU recomendadas: no disponible en la informacion proporcionada; el codigo soporta CUDA y CPU, con autocast bf16 solo en CUDA.
- Cabe en GPU de consumo: previsiblemente si para ventanas moderadas, aunque no se confirma en la documentacion.
- Opciones de despliegue: PyTorch 2.13 con el codigo de mia-train en el commit 0fe3872; tambien es posible usar el trainer propio de mia-train y predict.py, que requieren miao-io y connected-components-3d.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Inicializacion | Entrenamiento | Parametros encoder | Licencia |
|---|---|---|---|---|
| lmd-vitl-p8-affinity-scratch (este) | aleatoria + SimMIM en LMD | afinidades, 75k pasos | 303 M | dinov3-license |
| lmd-vitl-p8-affinity-lvd | DINOv3 ViT-L/16, LVD-1689M + SimMIM en LMD | afinidades, 100k pasos | 303 M | dinov3-license |
| lmd-vitl-p8-simmim-scratch | aleatoria + SimMIM en LMD | solo preentrenamiento | 303 M | dinov3-license |
| lmd-vitl-p8-cellmap-lvd | DINOv3 ViT-L/16, LVD-1689M + SimMIM en LMD | clases de organulos CellMap, 15k pasos | 303 M | dinov3-license |

## Limitaciones y advertencias

- La licencia dinov3-license impone restricciones especificas; es necesario revisar sus terminos antes de cualquier uso comercial.
- El modelo esta entrenado exclusivamente para microscopia electronica y de expansion a 8 nm isotropicos; otros datos deben remuestrearse y normalizarse segun las convenciones indicadas.
- Requiere que cada lado del volumen sea multiplo de 8 voxeles; el entrenamiento y la evaluacion usaron ventanas de 256³ y no se probaron otros tamanos.
- Depende del codigo de mia-train en un commit concreto; sus paquetes de nivel superior (models, layers, utils, distributed, data) pueden sombrear paquetes homonimos como distributed de Dask.
- El checkpoint corresponde al paso 75.000 de 100.000 y fue seleccionado por el split de ajuste, lo que puede introducir cierto sesgo de seleccion.
- No se han publicado metricas de benchmarks ni analisis de sesgos; se desconoce el comportamiento en dominios de imagen distintos al entrenamiento.
- El modelo no procesa lenguaje ni tiene capacidades generativas fuera de la prediccion de afinidades.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ai-hhmi/lmd-vitl-p8-affinity-scratch
- Modelo base (encoder preentrenado): https://huggingface.co/ai-hhmi/lmd-vitl-p8-simmim-scratch
- Variante con inicializacion DINOv3: https://huggingface.co/ai-hhmi/lmd-vitl-p8-simmim-lvd
- Variante de afinidades con inicializacion DINOv3: https://huggingface.co/ai-hhmi/lmd-vitl-p8-affinity-lvd
- Variante para clases de organulos CellMap: https://huggingface.co/ai-hhmi/lmd-vitl-p8-cellmap-lvd
- Codigo de entrenamiento e inferencia: https://github.com/AI-HHMI/mia-train (commit 0fe3872)
- Herramientas de evaluacion: https://github.com/AI-HHMI/mia-evals
- Licencia DINOv3: https://ai.meta.com/resources/models-and-libraries/dinov3-license
- Paper de referencia: https://arxiv.org/abs/2508.10104
