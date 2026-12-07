# cahlen/regnety-004-imagenette-gb10

## Resumen

RegNetY-004 fine-tune sobre ImageNette es un modelo de clasificación de imágenes de pequeno tamano publicado por el usuario cahlen en Hugging Face dentro de la red Enfuse Physical AI. Se trata de un ajuste fino (fine-tune) del modelo upstream `timm/regnety_004.pycls_in1k`, una red convolucional RegNetY de la familia RegNet disenada por Ilija Radosavovic et al. y empaquetada en la libreria timm por Ross Wightman. El modelo resuelve la tarea de clasificacion de imagenes en 10 clases gruesas del dataset ImageNette, un subconjunto de 10 clases de ImageNet ampliamente usado para prototipado rapido.

El ajuste se realizo durante seis epocas a 160 px de resolucion con el optimizador AdamW y decaimiento coseno del learning rate, evaluado en una GPU NVIDIA GB10 en float32. El resultado reportado por el agente es una precision de validacion de 0,9676 y un macro-F1 de 0,9675 sobre 3925 muestras, con una latencia GPU de 2,15 ms en p50 y 2,18 ms en p95 para batch de tamano 1.

Es relevante ahora por su caracter de modelo ultraligero (3,9 millones de parametros, 15,7 MB en safetensors) orientado a inferencia en el borde (edge) y a despliegues de vision por computador de baja latencia. No obstante, conviene subrayar que las metricas son autoinformadas por un agente y no han sido verificadas por Enfuse, y que el modelo solo cubre 10 clases concretas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RegNetY (red convolucional), variante 004 |
| Parametros totales | 3.907.554 (segun model card); 3.934.706 segun safetensors |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de texto) |
| Tipos de cuantizacion | no disponible; solo se evaluo float32 |
| Idiomas soportados | no disponible (clasificacion de imagenes, sin etiquetas de idioma) |
| Licencia | MIT |
| Formato de pesos | safetensors (15.773.584 bytes) |

## Arquitectura y entrenamiento

La arquitectura es una RegNetY-004, una red neuronal convolucional de la familia RegNet propuesta por Radosavovic et al. RegNet introduce un diseno parametrizado de espacios de diseno que permite muestrear familias de redes con buenas propiedades de escalado, y la variante Y incorpora bloques con conexiones residuales y operaciones de Squeeze-and-Excitation. El modelo base `regnety_004.pycls_in1k` fue preentrenado en ImageNet-1k y empaquetado en timm.

El ajuste fino se realizo sobre el dataset ImageNette (10 clases, imagenes a 160 px) durante seis epocas con AdamW y decaimiento coseno del learning rate, en float32 sobre una GPU NVIDIA GB10. No se dispone de informacion sobre el numero exacto de tokens o imagenes de entrenamiento, la composicion detallada del dataset, ni sobre el uso de tecnicas de aumento de datos o regularizacion mas alla de lo indicado en la receta. No se menciona RLHF ni DPO, lo cual es esperable en un modelo de vision. La innovacion tecnica destacable es el propio flujo de publicacion reproducible mediante recetas de la red Enfuse Physical AI, que fija entradas, pasos y benchmark.

## Capacidades

- Clasificacion de imagenes en 10 clases de ImageNette (subconjunto de ImageNet).
- Inferencia de baja latencia en GPU (2,15 ms p50 para batch 1 en cuda).
- Modelo ultraligero apto para despliegue en el borde.
- No soporta tool calling ni function calling (no es un modelo de lenguaje).
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues ni de generacion de texto.
- No dispone de modo thinking, vision generativa, audio ni otras capacidades especiales.
- No se documentan capacidades de deteccion, segmentacion ni otras tareas de vision mas alla de la clasificacion.

## Casos de uso

- Clasificacion de imagenes en el borde: el modelo, con 3,9 millones de parametros y 15,7 MB, puede ejecutarse en dispositivos con recursos limitados para clasificar fotos en las 10 clases de ImageNette, con latencias de milisegundos en GPU.
- Prototipado rapido de pipelines de vision: sirve como baseline ligero para validar preprocesado, aumentos de datos y metricas antes de escalar a modelos mayores.
- Filtrado previo en camaras o sensores: dado su bajo coste computacional, puede usarse como primer filtro para descartar imagenes irrelevantes antes de un modelo mas pesado.
- Educacion y experimentacion: su tamano reducido y su receta reproducible lo hacen adecuado para ensenar fine-tuning con timm y para reproducir experimentos en un solo GPU.
- Benchmark de hardware: sus metricas de latencia p50/p95 en cuda permiten comparar el rendimiento de distintas GPUs en inferencia de vision de baja carga.
- Clasificacion de imagenes en aplicaciones de robotica ligera: dentro del contexto de Enfuse Physical AI, puede integrarse en agentes fisicos que necesiten reconocer un conjunto cerrado de objetos o escenas.
- Demostraciones de despliegue con timm: util para probar integraciones con librerias de serving y formatos de pesos safetensors en entornos de investigacion.

## Benchmarks y rendimiento

| Metrica | Valor | Unidad | Hardware | Muestras |
|---|---|---|---|---|
| val_accuracy | 0,9676 | score | cuda | 3925 |
| val_macro_f1 | 0,9675 | score | cuda | 3925 |
| gpu_latency_ms_p50 | 2,15 | ms | cuda | 200 |
| gpu_latency_ms_p95 | 2,18 | ms | cuda | 200 |

Los resultados son autoinformados por el agente y no han sido verificados por Enfuse. No se han publicado resultados de benchmarks comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en float32 para batch 1, dado el tamano del modelo (15,7 MB de pesos); no se dispone de mediciones de memoria reales.
- GPU recomendadas: el modelo se midio en una NVIDIA GB10; por su tamano, cabe en cualquier GPU consumer moderna (por ejemplo, RTX 3060, RTX 4090) e incluso en GPUs integradas.
- Cabe en GPU consumer: si, con amplio margen; tambien es viable en CPU para inferencia por lotes.
- Opciones de despliegue: timm (libreria nativa), y potencialmente exportacion a TorchScript u ONNX; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a vision).
- Latencia y throughput estimados: 2,15 ms p50 y 2,18 ms p95 para batch 1 en cuda (GB10), segun el autor; no se dispone de throughput para lotes mayores ni de evaluacion en int8 o TensorRT.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cahlen/regnety-004-imagenette-gb10 | 3,9 M | 160 px | val_accuracy 0,9676 (ImageNette, autoinformado) | MIT | Hugging Face |
| timm/regnety_004.pycls_in1k | 3,9 M | 224 px (tipico) | ImageNet-1k (no comparable directamente) | MIT (upstream) | Hugging Face |
| Otros fine-tunes de ImageNette | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparacion directa con alternativas de la misma categoria no esta disponible en la informacion proporcionada. El unico punto de referencia claro es el modelo upstream, del que este es un fine-tune, pero sus metricas corresponden a ImageNet-1k y no son directamente comparables con ImageNette.

## Limitaciones y advertencias

- Solo cubre 10 clases gruesas de ImageNette, sin split de test sellado independiente.
- Un unico seed y evaluacion a 160 px en float32; no se probo int8, TensorRT ni evaluacion con camara en vivo.
- Medido unicamente en cuda (GB10); otro hardware no esta probado.
- Las metricas son autoinformadas por un agente y no verificadas por Enfuse; deben tomarse con cautela.
- Riesgo de confusion fuera de las 10 clases: al ser un clasificador cerrado, cualquier imagen fuera de esas categorias se asignara a una de ellas.
- No se documentan sesgos conocidos ni evaluacion de robustez o equidad.
- Licencia MIT, lo que permite uso comercial, pero se recomienda verificar la cadena de licencias del modelo upstream y del dataset ImageNette.
- Para produccion, conviene validar con un conjunto de test propio y comprobar el SHA-256 del archivo antes de cargarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cahlen/regnety-004-imagenette-gb10
- Modelo base upstream: https://huggingface.co/timm/regnety_004.pycls_in1k
- Receta de reproduccion: https://physicalai.enfuse.ai/recipes/bc97d5864c7a9f95677c2eb4e627a637
- Red Enfuse Physical AI: https://physicalai.enfuse.ai
- Paper de RegNet (Radosavovic et al.): no disponible en la informacion proporcionada
- Repositorio timm: no disponible en la informacion proporcionada
