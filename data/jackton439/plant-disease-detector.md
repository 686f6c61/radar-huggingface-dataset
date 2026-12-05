# jackton439/plant-disease-detector

## Resumen

Plant disease detector es un modelo de clasificacion de imagenes publicado en Hugging Face por el usuario jackton439 bajo el identificador `jackton439/plant-disease-detector`. Se trata de un clasificador basado en la arquitectura MobileNetV2, una red neuronal convolucional disenada originalmente por Google para inferencia eficiente en dispositivos con recursos limitados. El modelo tiene 2.306.662 parametros totales, lo que lo situa en la categoria de modelos ultraligeros, aptos para despliegue en movil, Raspberry Pi o navegador.

El proposito declarado por el nombre del repositorio es la deteccion de enfermedades en plantas a partir de imagenes, una tarea de clasificacion visual con aplicaciones directas en agricultura de precision. Sin embargo, la model card esta practicamente vacia: fue generada automaticamente por la plataforma y no incluye informacion sobre datos de entrenamiento, clases del dataset, metricas de evaluacion ni procedencia de los pesos. El repositorio tiene un tamano de 0.0 GB (redondeado), 114 descargas y 1 like, lo que indica un uso marginal dentro del ecosistema.

Su relevancia actual es limitada como modelo de referencia, pero resulta interesante como ejemplo de fine-tuning ligero de MobileNetV2 con `transformers` para tareas de vision muy especificas. Para cualquier evaluacion seria en produccion seria necesario auditar los pesos y validar el rendimiento sobre un conjunto de datos propio, dado que no hay documentacion tecnica publicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MobileNetV2 (CNN, red neuronal convolucional) |
| Parametros totales | 2.306.662 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion posible via ONNX/TFLite, no documentada) |
| Idiomas soportados | no disponible (modelo de vision, sin procesamiento de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | safetensors (compatible con transformers) |

## Arquitectura y entrenamiento

La arquitectura es MobileNetV2, introducida por Sandler et al. en 2018, caracterizada por bloques residuales invertidos con conexiones lineales de cuello de botella (*inverted residuals*) y convoluciones separables en profundidad (*depthwise separable convolutions*). Esta diseno reduce drasticamente el coste computacional frente a CNN clasicas como ResNet, lo que explica su uso habitual en vision embebida. El modelo aqui publicado emplea la implementacion disponible en la libreria `transformers` bajo la etiqueta `mobilenet_v2` y esta configurado para la tarea `image-classification`.

No hay informacion publicada sobre el proceso de entrenamiento: se desconoce el dataset utilizado, el numero de imagenes, las clases objetivo, si se partio de pesos preentrenados en ImageNet o se entreno desde cero, la funcion de perdida, el regimen de precision (fp32, fp16, bf16) ni si se aplicaron tecnicas de aumento de datos. La model card no incluye hiperparametros, curvas de aprendizaje ni detalles del *fine-tuning*. Tampoco consta si se aplico destilacion, pruning o cuantizacion posterior al entrenamiento. La unica referencia tecnica externa que aparece en los tags es el paper `arxiv:1910.09700`, que corresponde al calculo de impacto medioambiental de Lacoste et al., no a la arquitectura ni al entrenamiento del modelo.

## Capacidades

- Clasificacion de imagenes en categorias (presumiblemente enfermedades de plantas, segun el nombre del repositorio).
- Inferencia ultraligera: 2,3 M de parametros permiten ejecucion en CPU, movil y dispositivos embebidos.
- Compatible con el pipeline `image-classification` de `transformers`.
- Exportacion potencial a ONNX, TFLite o Core ML (no documentada en el repositorio).
- Sin soporte de tool calling ni function calling (no es un modelo de lenguaje).
- Sin capacidades de agentes ni razonamiento multi-paso.
- Sin capacidades multilingues (no procesa texto).
- Sin modo thinking, vision generativa, audio ni ninguna capacidad multimodal mas alla de la clasificacion visual.

## Casos de uso

- **Diagnostico preliminar de enfermedades foliares en campo**: integrado en una aplicacion movil, el modelo puede clasificar una foto de una hoja y devolver la clase de enfermedad mas probable. Su tamano reducido permite inferencia offline en el propio telefono sin conexion.
- **Monitorizacion en invernadero con Raspberry Pi**: desplegado sobre una camara conectada a una Raspberry Pi, el modelo puede ejecutarse en tiempo real a varios FPS y disparar alertas cuando detecta una clase asociada a patologia.
- **Triaje en estaciones de bajo coste**: en escenarios con conectividad limitada, el modelo puede prefiltrar imagenes en el borde y enviar solo las sospechosas a un sistema central mas pesado.
- **Etiquetado asistido en anotacion de datasets agricolas**: usar el modelo como preanotador para reducir el coste de etiquetado manual, con revision humana posterior.
- **Prototipado rapido de pipelines de vision con transformers**: sirve como base para experimentar con `Trainer`, `pipeline` y exportaciones a otros runtimes sin requerir GPU.
- **Educacion y demos de fine-tuning de CNN**: por su tamano minimo, es util en cursos y talleres donde se quiere mostrar el ciclo completo de entrenamiento y despliegue en pocos minutos.
- **Filtro previo en sistemas de recomendacion agronomica**: descartar imagenes no relevantes (hojas sanas, ruido) antes de invocar modelos mas costosos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de exactitud, F1, matriz de confusion ni comparacion con otros modelos. Tampoco se especifica el conjunto de evaluacion ni el numero de clases.

## Requisitos de hardware

- **VRAM estimada para inferencia**: inferior a 100 MB en fp32; aproximadamente 10-20 MB en fp16. Cabe holgadamente en cualquier GPU consumer, incluso en GPUs integradas.
- **GPU recomendadas**: no requiere GPU dedicada. Funciona en CPU moderna (Intel/AMD) y en GPUs integradas. Una RTX 4090 o A100 estarian sobredimensionadas para este modelo.
- **Cabe en consumer GPU**: si, en cualquier GPU consumer de los ultimos 15 anos, asi como en telefonos moviles y SBCs (Raspberry Pi 4/5, Coral, Jetson Nano).
- **Opciones de despliegue**: `transformers` (PyTorch), exportacion a ONNX Runtime, TFLite, Core ML, `optimum` para aceleracion, y potencialmente `llama.cpp` no aplica (no es un LLM). Para servidores, se puede envolver en FastAPI o TorchServe.
- **Latencia y throughput estimados**: no disponibles en la documentacion. Por el tamano del modelo, se espera latencia de pocos milisegundos en CPU moderna para una imagen de 224x224, y throughput de cientos a miles de imagenes por segundo en GPU, aunque estas cifras son estimaciones teoricas y no medidas publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| jackton439/plant-disease-detector | 2,3 M | Clasificacion de imagenes (plantas) | Imagen (resolucion no documentada) | no disponible | Hugging Face |
| google/mobilenet_v2_1.0_224 | 3,5 M | Clasificacion ImageNet (1000 clases) | Imagen 224x224 | Apache 2.0 | TensorFlow Hub / transformers |
| microsoft/resnet-18 | 11,7 M | Clasificacion ImageNet | Imagen 224x224 | MIT | Hugging Face |
| google/efficientnet-b0 | 5,3 M | Clasificacion ImageNet | Imagen 224x224 | Apache 2.0 | TensorFlow Hub / transformers |

La comparativa es aproximada: no se dispone de metricas del modelo de plantas para contrastar rendimiento. Frente a `mobilenet_v2_1.0_224` de Google, este modelo tiene menos parametros (2,3 M frente a 3,5 M), lo que sugiere una variante con menos canales o una cabeza de clasificacion mas pequena; sin la configuracion exacta no es posible confirmarlo.

## Limitaciones y advertencias

- **Documentacion inexistente**: la model card esta vacia y fue generada automaticamente; no hay informacion sobre datos, clases, metricas ni procedencia de los pesos.
- **Licencia no especificada**: no se puede garantizar el uso comercial. Es imprescindible contactar con el autor o asumir que no hay permiso explicito.
- **Riesgo de sesgo en el dataset**: al desconocerse la procedencia de las imagenes, es probable que el modelo este sesgado hacia especies, condiciones de iluminacion o regiones geograficas concretas.
- **Riesgo de alucinacion / falsos positivos**: en clasificacion, esto se traduce en predicciones erroneas con alta confianza; sin calibracion ni umbrales documentados, el riesgo en produccion es alto.
- **Sin garantias de generalizacion**: no se ha validado sobre datasets externos; su uso en campo requiere reentrenamiento o validacion local.
- **Modelo de vision, no de lenguaje**: no soporta texto, tool calling ni agentes; cualquier caso de uso conversacional queda fuera de su alcance.
- **Repo de 0.0 GB**: el peso real del checkpoint es minimo, pero conviene verificar que los safetensors esten completos antes de desplegar.
- **Autor unico sin historial**: 114 descargas y 1 like indican poca validacion por parte de la comunidad; no hay issues ni discusiones publicas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jackton439/plant-disease-detector
- Paper de MobileNetV2 (Sandler et al., 2018): https://arxiv.org/abs/1801.04381
- Paper citado en los tags (Lacoste et al., 2019, impacto medioambiental): https://arxiv.org/abs/1910.09700
- Documentacion de MobileNetV2 en transformers: https://huggingface.co/docs/transformers/model_doc/mobilenet_v2
- Calculadora de impacto ML: https://mlco2.github.io/impact
