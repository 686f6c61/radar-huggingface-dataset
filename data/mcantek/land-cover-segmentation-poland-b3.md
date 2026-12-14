# McAntek/land-cover-segmentation-poland-b3

## Resumen

El modelo `McAntek/land-cover-segmentation-poland-b3` es un modelo de segmentacion semantica de imagenes desarrollado por el usuario McAntek, un fine-tune de SegFormer B3 (partiendo de `nvidia/mit-b3`) especializado en la identificacion de cobertura del suelo en ortofotos aereas de Polonia. Resuelve un problema concreto de teledeteccion: clasificar cada pixel de una imagen aerea en cuatro categorias (fondo, bosque, agua y carretera) para su uso en cartografia automatizada y analisis geoespacial.

El modelo se entrena sobre ortofotos RGB del Geoportal polaco (GUGiK) remuestreadas a 0,5 m por pixel, con etiquetas derivadas automaticamente de la base de datos topografica BDOT10k. Forma parte del proyecto BIRD, donde complementa a un modelo de segmentacion de edificios. Su relevancia actual radica en que demuestra un flujo de trabajo completo de etiquetado debil (weak supervision) a partir de bases de datos cartograficas existentes, evitando la anotacion manual.

Con 0,4 GB de pesos, licencia Apache 2.0 y una arquitectura transformer jerarquica bien establecida, es un modelo ligero y desplegable en hardware modesto, orientado a experimentacion e investigacion mas que a produccion directa, segun advierte el propio autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SegFormer B3 (transformer jerarquico con decoder MLP ligero) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada de 512 x 512 px) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion estandar de PyTorch) |
| Idiomas soportados | no aplica (modelo de vision, sin procesamiento de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

SegFormer B3 es un transformer jerarquico para segmentacion semantica que combina un encoder tipo Mix Transformer (MiT) con atencion eficiente sin positional encoding fijo, y un decoder ligero basado en perceptron multicapa que fusiona caracteristicas multi-escala. El modelo recibe mosaicos RGB de 512 x 512 pixeles a 0,5 m por pixel (256 m x 256 m por tesela) y produce un mapa de clases por pixel con cuatro categorias: fondo (0), bosque (1), agua (2) y carretera (3).

El entrenamiento parte de los pesos de `nvidia/mit-b3` y se realiza sobre ortofotos del Geoportal polaco con etiquetas generadas automaticamente desde BDOT10k: las areas de bosque y agua se rasterizan directamente, mientras que rios, canales y carreteras (almacenados como lineas en BDOT10k) se engrosan segun su anchura registrada. La particion train/validation/test se hace por bloques geograficos de 1 km x 1 km, garantizando que las areas de test nunca sean adyacentes a las de entrenamiento. La funcion de perdida combina entropia cruzada ponderada hacia las clases raras (agua, carretera) con Dice loss. El checkpoint evaluado corresponde a la mejor validacion de una ejecucion de 30 epocas.

## Capacidades

- Segmentacion semantica de imagenes aereas RGB en cuatro clases: fondo, bosque, agua y carretera.
- Trabajo a resolucion fija de 0,5 m por pixel; otras resoluciones degradan la precision.
- Procesamiento de areas extensas mediante teselado con solapamiento y seleccion de la clase de mayor probabilidad por pixel.
- Generacion de capas de contexto para deteccion de edificios (uso complementario dentro del proyecto BIRD).
- Salida vectorizable: el autor indica que los mapas de clase se limpian y convierten en poligonos suavizados (bosque, agua) y lineas centrales con anchura estimada (carreteras).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues (es un modelo puramente visual).

## Casos de uso

- Cartografia forestal automatizada: el modelo clasifica bosque con IoU de 0,708 sobre el conjunto de test, lo que permite generar capas preliminares de masa forestal a partir de ortofotos y reducir el trabajo de digitalizacion manual.
- Inventario de masas de agua: con IoU de 0,832 y precision de 0,948 en la clase agua, es adecuado para detectar lagos, embalses y cursos de agua anchos en imagenes aereas de Polonia, sirviendo como capa de contraste frente a bases de datos existentes.
- Capa de contexto para deteccion de edificios: al complementar el modelo de segmentacion de edificios del mismo proyecto, permite enmascarar zonas de bosque y agua antes de buscar construcciones, reduciendo falsos positivos.
- Analisis geoespacial e investigacion: sirve como base para estudiar tecnicas de weak supervision, ya que sus etiquetas provienen de BDOT10k y no de anotacion manual, lo que permite analizar la brecha entre cartografia oficial e imagen real.
- Extraccion preliminar de red viaria: pese a ser la clase menos fiable (IoU de 0,567), puede usarse para generar candidatos de ejes de carretera que luego se revisan o refinan manualmente en flujos de actualizacion cartografica.
- Prototipado de pipelines de teledeteccion: su tamano reducido (0,4 GB) y licencia Apache 2.0 permiten integrarlo rapidamente en entornos de experimentacion con `SegformerForSemanticSegmentation` de Transformers para validar flujos de teselado, normalizacion y vectorizacion antes de escalar a modelos mayores.

## Benchmarks y rendimiento

Resultados sobre el conjunto de test separado geograficamente (mejor checkpoint de validacion de 30 epocas), segun la model card:

| Clase | IoU | Precision | Recall |
|---|---|---|---|
| Fondo | 0,880 | 0,930 | 0,942 |
| Bosque | 0,708 | 0,841 | 0,817 |
| Agua | 0,832 | 0,948 | 0,872 |
| Carretera | 0,567 | 0,712 | 0,736 |

- mIoU (bosque, agua, carretera): 0,702
- mIoU (cuatro clases): 0,747
- Precision a nivel de pixel: 0,904

No se han publicado comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por el tamano del repo (0,4 GB) y la arquitectura SegFormer B3, es esperable que quepa en GPUs consumer con 4-8 GB de VRAM, aunque el dato no esta confirmado en la model card.
- GPU recomendadas: no disponibles en la informacion proporcionada; cualquier GPU con soporte CUDA y suficiente memoria para el modelo y los lotes de teselas de 512 x 512 px deberia ser suficiente.
- Cabe en GPU consumer: probablemente si, dado el tamano del modelo, aunque no se confirma oficialmente.
- Opciones de despliegue: `transformers` con `SegformerForSemanticSegmentation` y `SegformerImageProcessor` (unico entorno indicado por el autor).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| land-cover-segmentation-poland-b3 | no disponible | 512 x 512 px a 0,5 m/px | mIoU 0,702 (3 clases), 0,747 (4 clases) | Apache 2.0 | Hugging Face |
| nvidia/mit-b3 (modelo base) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Alternativas de segmentacion aerea | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de modelos comparables en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa rigurosa.

## Limitaciones y advertencias

- La clase carretera es la menos fiable (IoU de 0,567); el propio autor advierte que las predicciones deben validarse antes de usos operativos o consecuentes.
- Las etiquetas provienen de BDOT10k y no de anotacion manual, por lo que no siempre coinciden con la imagen: pistas forestales ocultas bajo arboles cuentan como carretera, mientras que aceras y aparcamientos no se etiquetan.
- El modelo esta entrenado exclusivamente para Polonia y para ortofotos del Geoportal; su uso fuera de esa region o con otras fuentes de imagen degradara la precision.
- Requiere entrada a 0,5 m por pixel; otras resoluciones reducen la exactitud, segun la model card.
- No se documentan sesgos especificos, pero al derivar de una base cartografica oficial puede heredar sesgos de cobertura o actualizacion de BDOT10k.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero si existe riesgo de clasificaciones erroneas en zonas ambiguas (vegetacion baja, superficies impermeables no etiquetadas).
- La licencia Apache 2.0 permite uso comercial, pero el autor orienta el modelo a experimentacion e investigacion, no a produccion directa.
- No se especifican idiomas ni capacidades de lenguaje porque el modelo es puramente visual.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/McAntek/land-cover-segmentation-poland-b3
- Modelo base: https://huggingface.co/nvidia/mit-b3
- No se han encontrado en la busqueda web enlaces adicionales relevantes (papers, blogs, repos o demos) relacionados con este modelo.
