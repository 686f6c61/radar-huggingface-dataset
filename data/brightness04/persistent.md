# brightness04/persistent

## Resumen

`brightness04/persistent` es un modelo de deteccion de objetos publicado en Hugging Face por el usuario brightness04. A diferencia de los grandes modelos de lenguaje, se trata de un detector especializado en un dominio muy concreto: la identificacion visual de elementos de una estacion de servicio (surtidor de combustible, manguera, marquesina y panel de precios). El modelo se distribuye en formato ONNX, lo que facilita su despliegue en entornos de inferencia ligeros sin depender de frameworks de deep learning pesados.

La model card es extremadamente escasa: no se especifican arquitectura de red, numero de parametros, resolucion de entrada ni composicion del dataset de entrenamiento. El repositorio ocupa 0.0 GB segun los metadatos, lo que sugiere que los pesos no estan realmente alojados o son de tamano minimo, y no registra descargas ni likes. A pesar de ello, la presencia de un script de inferencia (`miner.py`) con una API concreta (`Miner(path).predict_batch(batch_images, offset, n_keypoints)`) y un fichero de configuracion de servicio (`chute_config.yml`) indica que fue concebido para un pipeline de produccion especifico.

Su relevancia es limitada fuera de ese contexto: no es un modelo de proposito general ni compite con detectores como YOLO o DETR en benchmarks publicos. Resulta util unicamente como referencia de un detector de cuatro clases de dominio muy restringido, y su licencia AGPL-3.0 impone obligaciones copyleft relevantes para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (detector de objetos; red no especificada) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | no disponible (pesos ya en ONNX; cuantizacion no documentada) |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX (`weights.onnx`) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna de la red. El unico dato tecnico es que el modelo se exporta a ONNX, lo que implica un grafo computacional estatico compatible con ONNX Runtime y con aceleradores como CUDA, TensorRT o CPU. La API de inferencia (`predict_batch(batch_images, offset, n_keypoints)`) sugiere procesamiento por lotes de imagenes y devolucion de keypoints ademas de cajas delimitadoras, aunque no se detalla el numero ni la semantica de esos keypoints.

No hay informacion sobre el volumen de datos de entrenamiento, la composicion del dataset, el uso de aumento de datos, ni sobre tecnicas de ajuste fino o post-procesado (NMS, umbrales de confianza). Tampoco se documenta si el entrenamiento partio de un backbone preentrenado o se entreno desde cero. El fichero `chute_config.yml` parece describir la imagen de contenedor o la configuracion de servicio para el despliegue, pero su contenido no se proporciona.

## Capacidades

- Deteccion de objetos en cuatro clases: surtidor de combustible (petrol pump), manguera de combustible (petrol hose), marquesina (roof canopy) y panel de precios (price board).
- Inferencia por lotes de imagenes mediante `predict_batch`.
- Salida de keypoints junto con las detecciones, segun la firma del metodo de inferencia.
- Ejecucion via ONNX Runtime, lo que permite despliegue en CPU, GPU o aceleradores compatibles.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo puramente perceptivo.
- No tiene capacidades multilingues ni de generacion de texto.
- No se documentan capacidades de segmentacion, clasificacion ni vision-lenguaje.

## Casos de uso

- Inventario automatico de estaciones de servicio: el detector permite localizar surtidores, mangueras, marquesinas y paneles de precios en imagenes aereas o de satelite, facilitando el recuento y la geolocalizacion de infraestructura energetica a escala.
- Monitorizacion de estado de instalaciones: comparando detecciones entre pasadas periodicas se pueden identificar surtidores retirados, marquesinas danadas o paneles de precios sustituidos, usando el modelo como primer filtro visual.
- Verificacion de cumplimiento de rotulacion de precios: al detectar el panel de precios y su posicion, un pipeline posterior puede recortar la region y aplicar OCR para comprobar que el precio mostrado cumple la normativa.
- Analisis de competencia y expansion comercial: procesando imagenes de carreteras o mapas satelitales se puede estimar la densidad de estaciones y su distribucion por marca a partir de la presencia de marquesinas y paneles.
- Enriquecimiento de bases de datos geoespaciales: integracion del detector en un ETL que procese imagenes de Street View o vuelos de dron para anadir capas de puntos de interes de combustible.
- Control de calidad en inspeccion de instalaciones: el detector actua como etapa de localizacion previa a modelos mas costosos (OCR, segmentacion de mangueras) para reducir el area de analisis y el coste computacional.
- Prototipado rapido en entornos ONNX: al ser un grafo ONNX, sirve como ejemplo de integracion de un detector de dominio especifico en aplicaciones de borde o contenedores ligeros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; al no conocerse el tamano de los pesos ni la resolucion de entrada, no puede estimarse con rigor.
- GPU recomendadas: no disponible. Cualquier GPU compatible con ONNX Runtime (por ejemplo, series RTX, A100, H100) podria ejecutar el grafo, pero se desconoce si el modelo aprovecha aceleracion por GPU.
- Compatibilidad con GPU de consumo: probable en principio por el formato ONNX, pero sin datos de tamano no puede confirmarse.
- Opciones de despliegue: ONNX Runtime (CPU/GPU), TensorRT, y contenedores descritos por `chute_config.yml`. No hay soporte documentado para vLLM, llama.cpp ni Ollama, que estan orientados a modelos de lenguaje.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| brightness04/persistent | no disponible | no aplica | Deteccion de 4 clases de estaciones de servicio | AGPL-3.0 | Hugging Face (0 descargas) |
| YOLOv8 (Ultralytics) | 3,2M–68M segun variante | no aplica | Deteccion de objetos general (COCO, 80 clases) | AGPL-3.0 | GitHub, pip, Hugging Face |
| DETR / RT-DETR | 20M–42M | no aplica | Deteccion de objetos general | Apache-2.0 (RT-DETR) | Hugging Face, torchvision |

La comparacion es asimetrica: `persistent` esta especializado en cuatro clases de un dominio concreto y carece de documentacion publica, mientras que YOLOv8 y RT-DETR son detectores de proposito general con benchmarks publicos y ecosistemas amplios. Para un caso de uso generico, estos ultimos serian la opcion razonable; `persistent` solo tendria sentido si el dominio de estaciones de servicio es exactamente el objetivo y se acepta la falta de garantias documentales.

## Limitaciones y advertencias

- Documentacion practicamente inexistente: no se detallan arquitectura, datos de entrenamiento, metricas ni resolucion de entrada, lo que impide evaluar su calidad de forma objetiva.
- Sin descargas ni validacion de la comunidad: el modelo no ha sido probado publicamente, por lo que su robustez ante variaciones de iluminacion, angulo, oclusion o dominio geografico es desconocida.
- Dominio ultraespecifico: solo detecta cuatro clases; cualquier uso fuera de estaciones de servicio producira resultados no fiables.
- Riesgo de alucinacion de detecciones: como todo detector, puede generar falsos positivos y falsos negativos; sin datos de precision/recall no puede calibrarse el umbral de confianza.
- Licencia AGPL-3.0: el uso en servicios en red obliga a liberar el codigo fuente derivado bajo la misma licencia, lo que puede ser incompatible con productos comerciales cerrados.
- Repositorio de 0.0 GB: conviene verificar que `weights.onnx` esta realmente disponible antes de integrarlo en cualquier pipeline.
- Sesgos desconocidos: al no documentarse el dataset, no puede evaluarse el sesgo geografico ni la representatividad de las imagenes de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/brightness04/persistent
- No se han encontrado en la busqueda web papers, blogs, repositorios ni demos adicionales asociados a este modelo.
