# Antinet/ppe-detector

## Resumen

Antinet/ppe-detector es un modelo de deteccion de objetos basado en RT-DETRv2-R18, ajustado por el autor Antinet para identificar personas, cascos y chalecos de alta visibilidad en fotografias de entornos industriales. Parte del checkpoint PekingU/rtdetr_v2_r18vd y se ha entrenado con 959 imagenes de Open Images y Wikimedia Commons, con 123 imagenes de validacion y un conjunto de test independiente de 168 fotografias.

El modelo resuelve una tarea acotada de vision por computador orientada a la seguridad laboral: localizar trabajadores y determinar si portan casco o chaleco reflectante. Con 20,1 millones de parametros y un peso de repositorio de 0,2 GB, es lo bastante ligero para ejecutarse en tiempo real (unos 77 ms por imagen en un Apple M4), lo que permite plantearlo como componente de sistemas de vigilancia o revision de imagenes en planta.

Es relevante ahora porque se trata de un modelo recien actualizado (2 de enero de 2027) que mejora de forma medible la deteccion de chalecos respecto a la version anterior (AP50 de 0,818 frente a 0,763), aunque el propio autor lo marca explicitamente como experimental y advierte de que no debe ser el unico control de seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RT-DETRv2-R18 (detector de objetos transformer end-to-end, sin NMS) |
| Parametros totales | 20.110.848 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision, sin procesamiento de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un RT-DETRv2-R18: un detector de objetos transformer end-to-end que emplea un backbone ResNet-18 y un decodificador tipo DETR con consultas de objetos, eliminando la necesidad de supresion de no maximos (NMS). Se ha obtenido por fine-tuning del checkpoint PekingU/rtdetr_v2_r18vd sobre un conjunto de datos propio.

Los datos de entrenamiento constan de 959 imagenes de entrenamiento y 123 de validacion, repartidas entre Open Images (665) y Wikimedia Commons (417). El conjunto de test usa 148 fotografias adicionales de Wikimedia Commons y 20 fotogramas de camaras de almacen (Mendeley Data, CC BY 4.0), excluyendo las obras de los autores de las imagenes de test del entrenamiento. Las cajas se generaron inicialmente con Grounding DINO tiny sobre recortes ampliados de cada persona, seguidas de correccion mediante reglas y asistencia de IA. No hay informacion sobre uso de RLHF o DPO (no aplica en un detector).

## Capacidades

- Deteccion de personas, cascos y chalecos de alta visibilidad en imagenes RGB.
- Clasificacion de casco: cascos rigidos de proteccion (obra, escalada, bicicleta, moto y bomberos). No incluye gorras, gorros, boinas, gorras de policia ni capuchas.
- Clasificacion de chaleco: chalecos, chaquetas y ropa de trabajo en color senal con bandas reflectantes. No incluye uniformes lisos, monos, camisas brillantes lisas, chalecos salvavidas ni abrigos oscuros con bandas.
- Salida de cajas en pixeles (izquierda, arriba, derecha, abajo) con puntuacion de confianza por deteccion.
- Umbral de confianza configurable (`threshold`) para ajustar el equilibrio entre falsos positivos y falsos negativos.
- Salida estandar compatible con el pipeline `object-detection` de transformers (`AutoImageProcessor` y `RTDetrV2ForObjectDetection`).
- No soporta tool calling, agentes, generacion de texto, razonamiento ni capacidades multilingues: es un modelo puramente de vision.

## Casos de uso

- Revision de fotos de obra para auditoria de seguridad: el modelo localiza personas y determina si llevan casco y chaleco, sirviendo como primera pasada antes de la revision humana.
- Analisis por lotes de imagenes de inspeccion: dado su peso reducido (0,2 GB) y la inferencia en decenas de milisegundos, se pueden procesar cientos de fotografias por minuto en una CPU o GPU de gama media.
- Prototipos de vigilancia en planta con camaras fijas: permite marcar fotogramas donde se detecten personas sin casco o sin chaleco para alertar al responsable de prevencion, aunque el autor advierte de que apenas se ha probado con camaras industriales.
- Anotacion asistida de datasets de seguridad: las cajas generadas pueden prellenar etiquetas de personas, cascos y chalecos para que un anotador las corrija, acelerando la creacion de nuevos conjuntos.
- Investigacion en deteccion de objetos: al ser un fine-tuning publico de RT-DETRv2-R18 con licencia Apache 2.0, sirve como linea base reproducible para comparar tecnicas de deteccion o de aumento de datos.
- Filtrado de contenido en plataformas de imagenes de construccion o bicicleta: separar imagenes que contienen cascos o chalecos para catalogarlas o priorizarlas.
- Integracion en aplicaciones moviles o de escritorio: los 77 ms por imagen en Apple M4 permiten ejecucion local sin GPU dedicada, por ejemplo en una app de campo para tecnicos de prevencion.

## Benchmarks y rendimiento

Resultados sobre 168 fotografias de test (no usadas en entrenamiento ni en seleccion), con umbral de puntuacion 0,5 y solapamiento minimo de la mitad:

| Metrica | Version anterior | Version actual |
|---|---:|---:|
| Chalecos detectados | 101 de 156 | 123 de 156 |
| Chalecos erroneos | 32 | 42 |
| Cascos detectados | 205 de 248 | 210 de 248 |
| Cascos erroneos | 57 | 51 |
| Personas detectadas | 452 de 491 | 462 de 491 |
| Personas erroneas | 55 | 59 |
| AP50 chaleco | 0,763 | 0,818 |
| AP50 casco | 0,848 | 0,864 |
| AP50 persona | 0,965 | 0,976 |

La mejora en AP50 de chaleco es mayor de lo que explicaria el azar (intervalo del 95 %: +0,020 a +0,098); la mejora en cascos no lo es (-0,001 a +0,034). En un test mas antiguo y facil de 54 fotos ambas versiones empatan aproximadamente (67 de 76 chalecos cada una; 94 frente a 93 de 101 cascos). El autor advierte de que las etiquetas de test fueron propuestas por un modelo y comprobadas por una persona, con asistencia de IA, y que la ultima revision se hizo despues de evaluar ambas versiones, lo que puede favorecer ligeramente a la version actual. No se han publicado comparaciones con otros detectores de EPI.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. Con 20,1 millones de parametros en FP32, el modelo ocupa aproximadamente 80 MB de pesos; la VRAM total depende del tamano de la imagen y del batch.
- Tiempo de inferencia medido: unos 77 ms por fotografia en un Apple M4.
- GPU recomendadas: cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superior) es suficiente para lotes pequenos; para servir en produccion se puede usar una GPU de centro de datos (A100, H100) o incluso CPU para lotes moderados.
- Cabe en GPU consumer: si, practicamente en cualquier tarjeta grafica de los ultimos anos, y tambien en equipos con Apple Silicon sin GPU discreta.
- Opciones de despliegue: transformers con PyTorch (torchvision y pillow), compatible con endpoints (`endpoints_compatible` en los tags del Hub); no se menciona soporte explicito para vLLM, llama.cpp, Ollama ni TGI (no aplica a un detector).
- Latencia y throughput estimados: 77 ms por imagen en Apple M4 (unos 13 fotogramas por segundo en serie). No hay datos de throughput con GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Licencia | Disponibilidad | Notas |
|---|---:|---|---|---|---|
| Antinet/ppe-detector | 20,1 M | Deteccion de personas, cascos y chalecos | Apache 2.0 | Hugging Face | Fine-tuning experimental, AP50 persona 0,976 |
| PekingU/rtdetr_v2_r18vd (modelo base) | no disponible | Deteccion de objetos generica (COCO) | no disponible | Hugging Face | Backbone y arquitectura de partida; no tiene clases de EPI |
| Grounding DINO tiny | no disponible | Deteccion abierta guiada por texto | no disponible | Hugging Face | Usado por el autor para preanotar; detecta por prompt de texto pero es mas pesado |
| RT-DETRv2 (familia completa) | hasta decenas de millones | Deteccion de objetos generica | no disponible | Hugging Face | Alternativas R50/R101 de mayor precision y mayor coste |

No se dispone de datos publicados para comparar el rendimiento de este modelo con otros detectores de EPI especializados.

## Limitaciones y advertencias

- Modelo experimental: probado con 168 fotografias, no en una obra o planta real; el autor subraya que no debe ser el unico control de seguridad.
- Falsos positivos frecuentes: chalecos salvavidas, camisas brillantes y chaquetas brillantes sin bandas reflectantes suelen clasificarse como chaleco; gorras, capuchas y gorros se confunden a veces con cascos.
- Falsos negativos: los chalecos parcialmente ocultos o lejanos se omiten, y los chalecos de dos personas solapadas pueden fusionarse en una sola caja.
- Sesgo de dominio: la mayoria de las fotos proceden de sitios de intercambio de imagenes, no de camaras fijas industriales; condiciones de noche, polvo, vapor y angulos pronunciados apenas se han probado (solo 20 fotos de camaras fijas, sin ningun chaleco anotado). Se recomienda validar con imagenes de las camaras propias antes de desplegar.
- Calidad de las etiquetas: las cajas de entrenamiento provienen de Grounding DINO tiny con correcciones parciales por reglas e IA; quedan errores en las anotaciones.
- Datos de test con revision limitada: las marcas fueron propuestas por un modelo y comprobadas por una sola persona asistida por IA, con cambios posteriores a la evaluacion que pueden favorecer a la version actual.
- Licencias de las imagenes de entrenamiento: Open Images declara CC BY 2.0 pero Google no lo garantiza y el autor no ha comprobado cada fotografia; las fotos de Wikimedia Commons son de dominio publico o CC0/CC BY/CC BY-SA. El repositorio no incluye imagenes.
- Cumplimiento legal: la videovigilancia de trabajadores esta sujeta a normativa de proteccion de datos y derecho laboral en muchos paises; hay que aclararlo antes de usar el modelo.
- Licencia del modelo: Apache 2.0, que permite uso comercial, pero el autor recomienda prudencia dada la naturaleza experimental.
- El modelo informa de lo que ve y no decide quien incumple la normativa (por ejemplo, no determina si alguien carece de casco).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Antinet/ppe-detector
- Modelo base: https://huggingface.co/PekingU/rtdetr_v2_r18vd
- Grounding DINO tiny: https://huggingface.co/IDEA-Research/grounding-dino-tiny
- Open Images: https://storage.googleapis.com/openimages/web/index.html
- Wikimedia Commons: https://commons.wikimedia.org
- Dataset de camaras de almacen (Mendeley Data, CC BY 4.0): https://data.mendeley.com/datasets/3gsccdgbjw/1
- Revision anterior del checkpoint: `revision="4a48aaff518847259f0f9d3415f2e21b6292876e"`
