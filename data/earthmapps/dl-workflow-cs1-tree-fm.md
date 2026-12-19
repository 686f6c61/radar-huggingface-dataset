# earthmapps/dl-workflow-cs1-tree-fm

## Resumen

Tree-FM es un modelo de deteccion de objetos para teledeteccion que identifica plantas lenosas individuales en ortomosaicos RGB capturados con UAV (dron) en un paisaje de tierras secas del norte de Senegal. Lo desarrolla earthmapps y combina un backbone DINOv3 ViT-L/16 congelado, preentrenado sobre imagenes de satelite (SAT-493M), con una cabeza de deteccion D-FINE-S y un adaptador entrenados sobre las caracteristicas extraidas. Del total de 320 millones de parametros, solo 17 millones se entrenaron (7,8 millones en el adaptador y 9,4 millones en la cabeza de deteccion).

Es la variante de enfoque de modelo fundacional del caso de estudio de arboles del preprint *From Application to Evidence: A Decision Workflow for Deep Learning in Remote Sensing*, donde se compara con detectores D-FINE-S ajustados especificamente para la tarea. La relevancia radica en que demuestra que congelar un backbone de gran escala preentrenado en satelite y entrenar solo una cabeza ligera puede alcanzar precision media de 0,832 y F1 de 0,781 en areas no vistas del mismo paisaje, reduciendo drasticamente el coste de entrenamiento frente al ajuste completo.

El modelo trabaja sobre recortes (tiles) de unos 5 m de terreno a resolucion nativa (768 x 768 px, o 544 x 544 px en AOI10), sin reescalado, y produce cajas con puntuacion de confianza para una unica clase (arbol). El repositorio pesa 0,8 GB y solo contiene los pesos de las capas entrenadas (71 MB por checkpoint); el backbone DINOv3 no se redistribuye.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone ViT-L/16 (DINOv3, congelado) + adaptador + cabeza de deteccion D-FINE-S |
| Parametros totales | 320 millones (17 millones entrenados: 7,8 M adaptador + 9,4 M cabeza) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision; entrada en tiles de 768 x 768 px o 544 x 544 px) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision, sin capacidades de lenguaje) |
| Licencia | CC BY 4.0 (pesos entrenados); backbone bajo DINOv3 License; pesos iniciales D-FINE bajo Apache 2.0; codigo MIT |
| Formato de pesos | safetensors (solo capas entrenadas, 71 MB por checkpoint) |

## Arquitectura y entrenamiento

El modelo sigue un esquema de transferencia con backbone congelado. El backbone es un Vision Transformer ViT-L/16 DINOv3 preentrenado sobre SAT-493M (imagenes de satelite), cargado desde `facebook/dinov3-vitl16-pretrain-sat493m` (revision `f692fa42da72c6797b67cd73494a168d1120d3ee`). Sobre sus caracteristicas se anade un adaptador y una cabeza de deteccion D-FINE-S (encoder y decoder con cuatro niveles de caracteristicas), inicializada desde `ustc-community/dfine-small-coco` (Apache 2.0). El entrenamiento solo actualiza el adaptador y la cabeza.

Los datos de entrenamiento provienen del dataset `earthmapps/dl-workflow-cs1-tree-data`: ortomosaicos RGB de cuatro areas (AOI7, AOI8, AOI9, AOI10) y las cajas de 3.366 registros de campo (2.546 arboles de referencia y 820 zonas de ignorar). Se usan tiles de unos 5 m a resolucion nativa con 50 % de solapamiento. El optimizador es AdamW con learning rate 0,0002 y weight decay 0,0001, batch de 16 tiles, hasta 30 epocas con early stopping tras 5 validaciones sin mejora, y se conserva el checkpoint con mayor precision media de validacion. Cada epoca incluye todos los tiles de entrenamiento con al menos un arbol y un numero igual de tiles sin arboles. Los checkpoints proceden de validacion cruzada leave-one-area-out: cada fold tiene tres semillas (0-2), dando 12 checkpoints en total. La validacion usa bloques de 75 m dentro de las tres areas de entrenamiento, separados de los tiles de entrenamiento por un buffer de 10 m.

## Capacidades

- Deteccion de objetos de una sola clase (arbol) en imagenes RGB de ortomosaicos UAV.
- Produccion de cajas delimitadoras con puntuacion de confianza por instancia.
- Prediccion sobre tiles con solapamiento del 50 % y fusion de detecciones en un mapa unico por area.
- Funcionamiento a resolucion nativa del ortomosaico sin reescalado (768 x 768 px, o 544 x 544 px en AOI10).
- Normalizacion de entrada con la media y desviacion tipica del backbone, indicadas en `config.json`.
- Umbral de confianza por ejecucion seleccionado sobre el mapa de validacion (registrado en `metrics.json`).
- No dispone de soporte de tool calling, agentes, razonamiento multi-paso, capacidades multilingues ni modos especiales como thinking, vision general o audio: es un detector de objetos especializado.

## Casos de uso

- Inventario forestal en tierras secas: el modelo detecta plantas lenosas individuales en ortomosaicos de dron para estimar densidad y recuento de arboles por area, aprovechando que trabaja a resolucion nativa sobre tiles de unos 5 m.
- Seguimiento de cubierta vegetal con drones: integrado en el pipeline de fusion de tiles con 50 % de solapamiento, permite generar mapas de arboles por area de vuelo y comparar campañas en el mismo paisaje.
- Validacion de modelos especializados: sirve como referencia de enfoque de modelo fundacional frente a detectores D-FINE-S ajustados a la tarea, util para decidir si conviene congelar el backbone o hacer ajuste completo en nuevos proyectos de teledeteccion.
- Prototipado rapido en nuevos dominios de teledeteccion: al entrenar solo 17 millones de parametros (adaptador y cabeza), reduce el coste computacional y de anotacion necesario para adaptar el detector a una nueva tarea de deteccion.
- Investigacion metodologica en teledeteccion: el modelo forma parte del caso de estudio del preprint sobre flujos de decision para deep learning en teledeteccion, y puede reproducirse con los 12 checkpoints de validacion cruzada leave-one-area-out.
- Deteccion en zonas aridas con UAV: entrenado con imagenes de un paisaje de tierras secas del norte de Senegal capturadas en estacion seca con un DJI Mavic 3 Multispectral, es adecuado para escenarios similares de vegetacion dispersa.
- Analisis de zonas de ignorar: el dataset incluye 820 zonas de ignorar ademas de 2.546 arboles de referencia, lo que permite usar el modelo en flujos que distinguen arboles confirmados de areas ambiguas.

## Benchmarks y rendimiento

Resultados por area no vista (media ± desviacion tipica sobre tres semillas, en el mapa fusionado):

| Area no vista | Precision media | F1-score |
|---|---|---|
| AOI7 | 0,918 ± 0,002 | 0,846 ± 0,006 |
| AOI8 | 0,859 ± 0,003 | 0,822 ± 0,010 |
| AOI9 | 0,756 ± 0,010 | 0,737 ± 0,007 |
| AOI10 | 0,797 ± 0,013 | 0,718 ± 0,007 |
| Todas | 0,832 | 0,781 |

Las puntuaciones son por arbol en el mapa fusionado del area no vista. El F1-score se calcula en el umbral de confianza seleccionado sobre el mapa de validacion de cada ejecucion. La comparacion con Tree-Task y sus intervalos se remite al preprint.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el backbone ViT-L/16 (320 millones de parametros totales) mas la cabeza D-FINE-S sugiere un requisito moderado, pero no se publican cifras.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el modelo se construye con el codigo de modelo fundacional del repositorio de GitHub `earthmapps-io/dl4rs-decision-workflow`, que carga el backbone DINOv3 desde su propio repositorio y los pesos entrenados encima. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un detector de vision).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tree-FM (este modelo) | 320 M totales, 17 M entrenados | Tiles de 768 x 768 px (544 x 544 px en AOI10) | Precision media 0,832; F1 0,781 (todas las areas) | CC BY 4.0 (pesos entrenados); backbone DINOv3 License | Hugging Face, requiere solicitar acceso al backbone a Meta |
| Tree-Task (`earthmapps/dl-workflow-cs1-tree-task`) | no disponible | no disponible | Comparado en el preprint; intervalos no disponibles aqui | no disponible | Hugging Face |
| DINOv3 ViT-L/16 (SAT-493M) | no disponible | no disponible | no disponible (es el backbone, no un detector) | DINOv3 License | Hugging Face, acceso bajo solicitud a Meta |
| D-FINE-S (`ustc-community/dfine-small-coco`) | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face (pesos iniciales de la cabeza) |

## Limitaciones y advertencias

- Entrenado y probado en cuatro areas de un unico paisaje, en una sola estacion (abril de 2026, estacion seca) y con un solo UAV (DJI Mavic 3 Multispectral); no se ha probado en otros paisajes, estaciones o sensores.
- La referencia son las plantas lenosas que los anotadores pudieron ver en al menos una imagen, no todas las plantas de las areas.
- En el umbral seleccionado sobre validacion, los mapas contenian demasiados pocos arboles en tres de las cuatro areas no vistas (hasta el 64 % de los arboles de referencia en AOI10); hay que comprobar los recuentos en cada nueva area.
- El backbone se preentreno con imagenes RGB de satelite, por lo que el modelo no usa las bandas red-edge ni infrarrojo cercano.
- Las puntuaciones se obtuvieron con el backbone tal como estaba almacenado durante el entrenamiento; el promediado de pesos durante el entrenamiento lo redondeo ligeramente (como maximo un 0,012 % por peso), por lo que con los pesos oficiales del backbone las puntuaciones pueden diferir en los ultimos digitos.
- El backbone DINOv3 no se redistribuye: su acceso debe solicitarse a Meta bajo la DINOv3 License, lo que anade una dependencia externa para el despliegue.
- La licencia CC BY 4.0 de los pesos entrenados permite uso comercial con atribucion, pero las licencias del backbone (DINOv3 License) y de los pesos iniciales de D-FINE (Apache 2.0) deben respetarse por separado.
- No se ha publicado ejemplo de carga; la model card indica que se anadira con la publicacion del codigo.
- Riesgo de alucinacion y sesgos: no disponibles como tales, pero al ser un detector especializado el riesgo se traduce en falsos positivos y falsos negativos en condiciones fuera de dominio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/earthmapps/dl-workflow-cs1-tree-fm
- Modelo comparado Tree-Task: https://huggingface.co/earthmapps/dl-workflow-cs1-tree-task
- Dataset: https://huggingface.co/datasets/earthmapps/dl-workflow-cs1-tree-data
- Backbone DINOv3 ViT-L/16 (SAT-493M): https://huggingface.co/facebook/dinov3-vitl16-pretrain-sat493m
- Pesos iniciales D-FINE-S: https://huggingface.co/ustc-community/dfine-small-coco
- Codigo: https://github.com/earthmapps-io/dl4rs-decision-workflow
- Preprint (enlace pendiente en la model card): no disponible
