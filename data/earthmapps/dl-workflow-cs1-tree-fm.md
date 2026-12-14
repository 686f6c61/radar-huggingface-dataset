# earthmapps/dl-workflow-cs1-tree-fm

## Resumen

Tree-FM es un modelo de deteccion de objetos para teledeteccion desarrollado por earthmapps, orientado a la identificacion de plantas lenosas individuales en ortomosaicos RGB capturados con UAV en un paisaje de tierras secas del norte de Senegal. Combina un backbone DINOv3 ViT-L/16 preentrenado con imagenes de satelite (SAT-493M), que permanece congelado, con una cabeza de deteccion D-FINE-S y un adaptador entrenados especificamente para la tarea.

El modelo forma parte del estudio de caso sobre arboles del preprint *From Application to Evidence: A Decision Workflow for Deep Learning in Remote Sensing*, donde se compara con detectores D-FINE-S ajustados de forma completa para la misma tarea. De sus aproximadamente 320 millones de parametros, solo 17 millones fueron entrenados (7,8 millones en el adaptador y 9,4 millones en la cabeza de deteccion), lo que lo convierte en un ejemplo de enfoque de modelo fundacional con ajuste ligero.

Es relevante porque demuestra que reutilizar un backbone de modelo fundacional preentrenado en imagenes de satelite, congelado, y entrenar solo una cabeza ligera puede alcanzar un rendimiento competitivo en deteccion de arboles con muy pocos parametros entrenables, reduciendo coste de entrenamiento y riesgo de sobreajuste en un dominio con datos escasos como es la teledeteccion de ecosistemas aridos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer ViT-L/16 (backbone DINOv3) congelado + cabeza de deteccion D-FINE-S con adaptador |
| Parametros totales | Aproximadamente 320 millones |
| Parametros activos | No aplica (no es MoE); 17 millones entrenados (7,8 M adaptador + 9,4 M cabeza) |
| Longitud de contexto | No disponible (modelo de deteccion, no de lenguaje) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo de vision, sin capacidades linguisticas) |
| Licencia | CC BY 4.0 para los pesos entrenados; backbone bajo DINOv3 License; pesos iniciales D-FINE bajo Apache 2.0; codigo MIT |
| Formato de pesos | safetensors (solo capas entrenadas, 71 MB por checkpoint) |
| Entrada | Tile RGB de 768 x 768 px (544 x 544 px en AOI10), aproximadamente 5 m de terreno a resolucion nativa |
| Salida | Cajas con puntuacion de confianza, una clase (arbol) |
| Tamano del repositorio | 0,8 GB |

## Arquitectura y entrenamiento

La arquitectura es un hibrido de dos componentes. El backbone es un DINOv3 ViT-L/16 preentrenado en el dataset SAT-493M de imagenes de satelite, que se mantiene congelado durante todo el entrenamiento. Sobre sus caracteristicas se situa un adaptador y una cabeza de deteccion D-FINE-S (Peng et al., 2025) con encoder y decoder, que opera sobre cuatro niveles de caracteristicas y parte de los pesos de `ustc-community/dfine-small-coco` (Apache 2.0).

El entrenamiento se realizo con el optimizador AdamW, tasa de aprendizaje 0,0002 y weight decay 0,0001, con un tamano de lote de 16 tiles. Cada epoch incluye todos los tiles de entrenamiento con al menos un arbol y un numero igual de tiles sin arboles. Se entreno como maximo 30 epochs con parada temprana tras 5 validaciones sin mejora, conservando el checkpoint con mayor precision media de validacion. Los checkpoints provienen de validacion cruzada dejando un area fuera: cada pliegue se entreno en tres areas y se evaluo en la restante, con tres semillas por pliegue (12 checkpoints en total). La validacion uso bloques de 75 m dentro de las areas de entrenamiento, separados de los tiles de entrenamiento por un buffer de 10 m.

## Capacidades

- Deteccion de objetos de una sola clase (arbol / planta lenosa) en ortomosaicos RGB de UAV.
- Prediccion sobre tiles con solapamiento del 50 % y fusion de detecciones en un mapa unico por area.
- Salida de cajas delimitadoras con puntuacion de confianza y umbral de confianza seleccionable por ejecucion.
- Aprovechamiento de caracteristicas de un modelo fundacional de teledeteccion (DINOv3 SAT-493M) sin reentrenar el backbone.
- Inferencia a resolucion nativa del ortomosaico sin reescalado de los tiles.
- No soporta tool calling, agentes, razonamiento multi-paso, capacidades multilingues ni modalidades distintas de la vision RGB.

## Casos de uso

- Inventario forestal en tierras secas: el modelo detecta plantas lenosas individuales en ortomosaicos de UAV, permitiendo contar y cartografiar arboles en paisajes aridos donde el inventario de campo es costoso.
- Monitorizacion de reforestacion: al procesar vuelos periodicos con el mismo UAV y sensor, se pueden comparar mapas de deteccion entre fechas para estimar supervivencia de plantaciones.
- Cartografia de cobertura lenosa a escala de paisaje: la prediccion por tiles con solapamiento del 50 % y fusion de detecciones permite generar mapas continuos de un area completa a partir de un ortomosaico.
- Investigacion en teledeteccion: sirve como linea base de enfoque de modelo fundacional con backbone congelado para comparar con detectores ajustados de forma completa, tal como se hace en el preprint asociado.
- Evaluacion de tecnicas de ajuste ligero: con solo 17 millones de parametros entrenables, es un caso practico para estudiar eficiencia de adaptadores en dominios con pocos datos etiquetados.
- Prototipado rapido de deteccion en nuevos vuelos del mismo paisaje y temporada: dado que los checkpoints cubren cuatro areas de un mismo paisaje volado en abril de 2026 con un DJI Mavic 3 Multispectral, puede reutilizarse para vuelos comparables.
- Docencia y reproduccion de flujos de trabajo: el codigo asociado (MIT) y los checkpoints permiten reproducir el flujo completo de validacion cruzada dejando un area fuera.

## Benchmarks y rendimiento

Resultados sobre el area retenida en cada pliegue, por arbol en el mapa fusionado, media ± desviacion tipica sobre tres semillas, segun `metrics.json`:

| Area retenida | Precision media (AP) | F1-score |
|---|---|---|
| AOI7 | 0,918 ± 0,002 | 0,846 ± 0,006 |
| AOI8 | 0,859 ± 0,003 | 0,822 ± 0,010 |
| AOI9 | 0,756 ± 0,010 | 0,737 ± 0,007 |
| AOI10 | 0,797 ± 0,013 | 0,718 ± 0,007 |
| Todas | 0,832 | 0,781 |

El F1-score se calcula en el umbral de confianza seleccionado sobre el mapa de validacion de cada ejecucion. La comparacion con el modelo Tree-Task, con sus intervalos, se remite al preprint.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con un backbone ViT-L/16 de aproximadamente 300 millones de parametros congelados y una cabeza ligera, se estima un consumo moderado, pero el autor no publica cifras.
- GPU recomendadas: no disponible; por el tamano del backbone, una GPU con al menos 16 GB de VRAM es un punto de partida razonable, aunque no confirmado por el autor.
- Cabe en GPU de consumo: probablemente en modelos con 16 GB o mas (por ejemplo RTX 4080/4090), aunque no verificado en la informacion disponible.
- Opciones de despliegue: el modelo se construye con el codigo del repositorio de GitHub, que carga el backbone DINOv3 desde su propio repositorio y superpone los pesos entrenados; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (herramientas orientadas a modelos de lenguaje).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tree-FM (este modelo) | ~320 M totales, 17 M entrenados | Tiles RGB 768 x 768 px | AP 0,832 media en areas retenidas | CC BY 4.0 (pesos entrenados) | Hugging Face, requiere backbone DINOv3 aparte |
| Tree-Task (`earthmapps/dl-workflow-cs1-tree-task`) | No disponible | No disponible | Comparado en el preprint; intervalos alli | No disponible en la informacion | Hugging Face |
| D-FINE-S COCO (`ustc-community/dfine-small-coco`) | No disponible | Deteccion generica COCO | No comparable directamente (dominio distinto) | Apache 2.0 | Hugging Face |

La comparacion cuantitativa con Tree-Task se remite al preprint, que no esta enlazado en la informacion disponible.

## Limitaciones y advertencias

- Entrenado y evaluado en cuatro areas de un unico paisaje, en una sola temporada (abril de 2026, estacion seca) y con un unico UAV (DJI Mavic 3 Multispectral); no se ha probado en otros paisajes, temporadas o sensores.
- La referencia son las plantas lenosas visibles en al menos una imagen por los anotadores, no todas las plantas de las areas.
- En el umbral seleccionado sobre validacion, los mapas contenian demasiados pocos arboles en tres de las cuatro areas retenidas (hasta el 64 % de los arboles de referencia en AOI10); conviene revisar los recuentos en cada area nueva.
- El backbone se preentreno con imagenes RGB de satelite, por lo que el modelo no utiliza las bandas red-edge ni infrarrojo cercano.
- Las puntuaciones se obtuvieron con el backbone tal como se almaceno durante el entrenamiento; el promediado de pesos redondeo ligeramente los valores (como maximo un 0,012 % por peso), por lo que con los pesos oficiales del backbone las puntuaciones pueden diferir en los ultimos digitos.
- Riesgo de alucinacion y sesgos: no documentados de forma explicita por el autor; al ser un detector, el riesgo principal es de falsos positivos y falsos negativos en condiciones no vistas.
- Restricciones de licencia: los pesos entrenados son CC BY 4.0 y el codigo MIT, pero el backbone DINOv3 esta bajo la DINOv3 License y su acceso debe solicitarse a Meta; los pesos iniciales de D-FINE son Apache 2.0. El uso comercial debe respetar la licencia del backbone.
- El backbone no se redistribuye en el repositorio; es necesario cargarlo desde su propio repositorio con la revision indicada.
- No se han publicado datos de sesgo, robustez frente a cambios de iluminacion o estacionalidad, ni evaluacion fuera del paisaje de origen.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/earthmapps/dl-workflow-cs1-tree-fm
- Modelo comparativo Tree-Task: https://huggingface.co/earthmapps/dl-workflow-cs1-tree-task
- Dataset: https://huggingface.co/datasets/earthmapps/dl-workflow-cs1-tree-data
- Codigo: https://github.com/earthmapps/dl4rs-decision-workflow
- Backbone DINOv3: https://huggingface.co/facebook/dinov3-vitl16-pretrain-sat493m
- Pesos iniciales D-FINE: https://huggingface.co/ustc-community/dfine-small-coco
- Preprint: enlace pendiente de publicacion (TODO en la model card)
