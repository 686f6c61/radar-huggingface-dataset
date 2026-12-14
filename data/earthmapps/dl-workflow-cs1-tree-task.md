# earthmapps/dl-workflow-cs1-tree-task

## Resumen

Tree-Task es una familia de detectores de objetos D-FINE-S publicada por earthmapps para la deteccion de plantas lenosas individuales en ortomosaicos de UAV (dron) de un paisaje de tierras secas del norte de Senegal. El modelo resuelve una tarea de teledeteccion muy concreta: identificar arboles y arbustos sobre imagenes aereas de muy alta resolucion, con una ventana de unos 5 metros de terreno por tesela a resolucion nativa. Se distribuye en tres variantes segun la entrada: solo RGB, solo multiespectral de cuatro bandas (verde, rojo, red edge e infrarrojo cercano) y la combinacion de ambos sensores.

La arquitectura es D-FINE-S, un detector de la familia D-FINE (Peng et al., 2025) afinado desde el checkpoint COCO `ustc-community/dfine-small-coco`. Los modelos RGB y multiespectral tienen 11,7 millones de parametros; la variante combinada, que usa un backbone por sensor y fusiona caracteristicas mediante atencion deformable, alcanza los 14,9 millones. El repositorio ocupa 1,9 GB e incluye 36 checkpoints (12 por variante) procedentes de validacion cruzada dejando fuera un area.

El interes practico del modelo esta en su caracter reproducible y en la documentacion exhaustiva de su protocolo experimental: cada checkpoint incluye configuracion y metricas, y los resultados se reportan por area retenida con media y desviacion tipica sobre tres semillas. Es un ejemplo de como publicar un modelo de teledeteccion con trazabilidad completa del flujo de decision, aunque su alcance geografico y temporal es muy limitado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | D-FINE-S (detector); variante `rgb_ms` con un backbone por sensor y fusion por atencion deformable |
| Parametros totales | 11,7 M (`rgb`, `ms`); 14,9 M (`rgb_ms`) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision); teselas de unos 5 m de terreno, 768 x 768 px en RGB |
| Tipos de cuantizacion | no disponible (pesos en safetensors sin cuantizaciones publicadas) |
| Idiomas soportados | no aplica (modelo de vision) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors (`model.safetensors`), con `config.json` y `metrics.json` por checkpoint |
| Pipeline | object-detection |
| Libreria | pytorch |
| Dataset de entrenamiento | earthmapps/dl-workflow-cs1-tree-data |
| Clases | 1 (tree) |
| Tamano del repositorio | 1,9 GB |

## Arquitectura y entrenamiento

D-FINE-S es un detector denso basado en transformer con cabeza de deteccion, afinado desde el checkpoint COCO `ustc-community/dfine-small-coco` (licencia Apache 2.0). En la variante `rgb_ms` cada sensor dispone de su propio backbone y las caracteristicas se combinan en la misma posicion de terreno mediante atencion deformable, lo que permite alinear informacion RGB y multiespectral a pesar de que los pixeles multiespectrales son mayores. La entrada se procesa en teselas de unos 5 m de terreno a resolucion nativa, sin reescalado, con solapamiento del 50 % entre teselas que luego se fusionan en un unico mapa por area.

El entrenamiento usa AdamW con weight decay 0,0001, learning rate de 0,0002 para la cabeza y 0,0001 para el backbone, batch de 32 teselas y un maximo de 200 epocas con parada temprana tras 10 validaciones sin mejora. La aumentacion se limita a volteos aleatorios y rotaciones de 90 grados. Cada epoca incluye todas las teselas de entrenamiento con al menos un arbol y un numero igual de teselas sin arboles. No se realizo busqueda de hiperparametros: se usaron los valores publicados para D-FINE-S. Los checkpoints provienen de validacion cruzada dejando fuera un area (leave-one-area-out), con tres semillas por pliegue, lo que da 12 checkpoints por variante y 36 en total. Los datos de validacion son bloques de 75 m dentro de las tres areas de entrenamiento, separados de las teselas de entrenamiento por un buffer de 10 m.

## Capacidades

- Deteccion de objetos de una sola clase (arbol) sobre ortomosaicos de UAV, devolviendo cajas con puntuacion de confianza.
- Procesamiento de imagenes RGB de alta resolucion (768 x 768 px en RGB, 544 x 544 px en AOI10).
- Procesamiento de imagenes multiespectrales de cuatro bandas (verde, rojo, red edge, infrarrojo cercano).
- Fusion multimodal RGB + multiespectral en la variante `rgb_ms`, con alineacion de caracteristicas por atencion deformable.
- Prediccion sobre teselas con solapamiento del 50 % y fusion en un mapa unico por area.
- Umbral de confianza por ejecucion, seleccionado sobre el mapa de validacion y registrado en `metrics.json`.
- No soporta tool calling, agentes, razonamiento multi-paso ni generacion de texto: es exclusivamente un detector de vision.
- Capacidades multilingues: no aplica.

## Casos de uso

- Inventario forestal y de vegetacion lenosa en zonas aridas: el modelo permite contar y localizar arboles y arbustos individuales sobre ortomosaicos de dron, sustituyendo el conteo manual en campo por un mapa de detecciones con cajas y confianza.
- Monitorizacion de reforestacion y restauracion: comparando mapas de deteccion entre vuelos sucesivos en la misma area se puede estimar la supervivencia de plantaciones, siempre que se mantengan las condiciones de sensor y epoca.
- Seguimiento de cubierta vegetal con sensores multiespectrales: la variante `ms` aprovecha el red edge y el infrarrojo cercano para discriminar vegetacion, lo que resulta util en paisajes donde el RGB solo ofrece poco contraste.
- Investigacion en teledeteccion y aprendizaje profundo: los 36 checkpoints con configuracion y metricas documentadas permiten reproducir el protocolo de validacion cruzada por area y comparar con la variante de backbone congelado DINOv3.
- Validacion de pipelines de adquisicion UAV: el modelo sirve como referencia para verificar que la preparacion de bandas, tamano de tesela y normalizacion de un nuevo vuelo coinciden con las condiciones de entrenamiento.
- Docencia y formacion en flujos de trabajo de deep learning para observacion de la Tierra: el repositorio de codigo y la estructura de checkpoints facilitan explicar el ciclo completo desde la anotacion hasta la evaluacion por area retenida.
- Analisis de cobertura en estudios ecologicos de pequeña escala: para areas de paisaje similar y misma temporada, la variante `rgb_ms` ofrece el mejor equilibrio entre precision media (0,848) y F1 (0,787) de las tres variantes.

## Benchmarks y rendimiento

Resultados por area retenida sobre el mapa fusionado, media ± desviacion tipica sobre tres semillas, extraidos de `metrics.json`.

| Entrada | Area retenida | Average precision | F1-score |
|---|---|---|---|
| rgb | AOI7 | 0,899 ± 0,008 | 0,848 ± 0,009 |
| rgb | AOI8 | 0,841 ± 0,007 | 0,809 ± 0,003 |
| rgb | AOI9 | 0,735 ± 0,011 | 0,714 ± 0,010 |
| rgb | AOI10 | 0,812 ± 0,011 | 0,716 ± 0,030 |
| rgb | todas | 0,822 | 0,772 |
| ms | AOI7 | 0,920 ± 0,006 | 0,833 ± 0,005 |
| ms | AOI8 | 0,885 ± 0,005 | 0,832 ± 0,004 |
| ms | AOI9 | 0,777 ± 0,007 | 0,718 ± 0,012 |
| ms | AOI10 | 0,774 ± 0,009 | 0,718 ± 0,031 |
| ms | todas | 0,839 | 0,775 |
| rgb_ms | AOI7 | 0,912 ± 0,007 | 0,841 ± 0,011 |
| rgb_ms | AOI8 | 0,866 ± 0,006 | 0,817 ± 0,014 |
| rgb_ms | AOI9 | 0,796 ± 0,005 | 0,756 ± 0,004 |
| rgb_ms | AOI10 | 0,818 ± 0,012 | 0,735 ± 0,006 |
| rgb_ms | todas | 0,848 | 0,787 |

El F1-score corresponde al umbral de confianza seleccionado sobre el mapa de validacion de cada ejecucion. La model card remite al preprint para el analisis de diferencias entre entradas con sus intervalos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; con 11,7-14,9 M de parametros el modelo es muy ligero y cabe holgadamente en cualquier GPU consumer, pero el consumo real depende del tamano de tesela y del batch.
- GPU recomendadas: cualquier GPU con suficiente memoria para procesar teselas de 768 x 768 px; no se especifican modelos concretos en la documentacion.
- Cabe en GPU consumer: si, por el reducido numero de parametros; no se detalla el minimo exacto.
- Opciones de despliegue: carga mediante `safetensors.torch.load_file` y el codigo del repositorio GitHub (`cs1_multispectral_drone/`), con `snapshot_download` de `huggingface_hub`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un detector de vision de este tipo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Contexto / tesela | Rendimiento | Licencia |
|---|---|---|---|---|---|
| earthmapps/dl-workflow-cs1-tree-task (este) | 11,7-14,9 M | RGB, MS o ambos | unos 5 m de terreno por tesela | AP 0,822-0,848; F1 0,772-0,787 | CC BY 4.0 |
| earthmapps/dl-workflow-cs1-tree-fm | no disponible | RGB, MS o ambos | misma preparacion | no disponible en esta ficha | no disponible |
| D-FINE-S COCO (`ustc-community/dfine-small-coco`) | 11,7 M (aprox.) | RGB | deteccion generica COCO | no comparable (otra tarea) | Apache 2.0 |

La model card indica que la comparacion directa relevante es con `earthmapps/dl-workflow-cs1-tree-fm`, que usa la misma cabeza de deteccion sobre un backbone DINOv3 congelado; los resultados de esa comparacion estan en el preprint y no se reproducen aqui.

## Limitaciones y advertencias

- Entrenado y evaluado en cuatro areas de un unico paisaje, en una sola temporada (abril de 2026, estacion seca) y con un unico dron (DJI Mavic 3 Multispectral); no se ha probado en otros paisajes, estaciones ni sensores.
- La referencia son las plantas lenosas visibles en al menos una imagen por los anotadores, no todas las plantas del area, lo que puede infravalorar el recuento real.
- En el umbral seleccionado sobre validacion, los mapas contenian demasiados pocos arboles en tres de las cuatro areas retenidas, llegando al 63-66 % de los arboles de referencia en AOI10; conviene revisar los recuentos en cada area nueva.
- La preparacion de la entrada debe replicar exactamente la de entrenamiento (orden de bandas, tamano de tesela y normalizacion); el codigo del repositorio lo gestiona, pero un error en este paso invalida las predicciones.
- Riesgo de alucinacion en el sentido de falsos positivos y falsos negativos en zonas con vegetacion similar o con sombras; no se documentan analisis de sesgo especificos.
- Licencia CC BY 4.0: permite uso comercial con atribucion, pero conviene verificar las condiciones de los datos de origen y del checkpoint base Apache 2.0.
- No es un modelo generativo ni conversacional: no admite instrucciones en lenguaje natural ni razonamiento multi-paso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/earthmapps/dl-workflow-cs1-tree-task
- Dataset: https://huggingface.co/datasets/earthmapps/dl-workflow-cs1-tree-data
- Modelo comparativo con backbone DINOv3: https://huggingface.co/earthmapps/dl-workflow-cs1-tree-fm
- Codigo: https://github.com/earthmapps/dl4rs-decision-workflow (carpeta `cs1_multispectral_drone/`)
- Checkpoint base D-FINE-S COCO: `ustc-community/dfine-small-coco` (referenciado en la model card)
- Preprint: enlace pendiente en la model card (TODO(preprint link))
