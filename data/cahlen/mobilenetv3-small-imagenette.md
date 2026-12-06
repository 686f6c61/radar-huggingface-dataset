# cahlen/mobilenetv3-small-imagenette

## Resumen

MobileNetV3-Small fine-tuneado sobre ImageNette es un clasificador de imágenes ligero publicado por el usuario cahlen en Hugging Face, derivado del checkpoint original `timm/mobilenetv3_small_100.lamb_in1k` de Ross Wightman. Se trata de un ajuste fino completo sobre el conjunto ImageNette (diez clases gruesas de Imagenette2-320), orientado a despliegue en dispositivos de borde como la Jetson AGX Orin dentro del ecosistema Enfuse Physical AI.

El modelo resuelve una tarea acotada de clasificación de imágenes en diez categorías (tench, English springer, cassette player, chain saw, church, French horn, garbage truck, gas pump, golf ball y parachute) a una resolución de 160 píxeles. Su interés radica en el tamaño reducido (1,54 millones de parámetros según safetensors, 1,53 millones según la model card) y en su latencia medida de 13,73 ms por lote de tamaño 1 en fp32 sobre Jetson AGX Orin, lo que lo hace apto para prototipado rápido en robótica y visión embebida.

La relevancia es limitada fuera de ese nicho: no es un modelo de propósito general ni compite con clasificadores modernos de gran escala. Es una receta reproducible publicada por un agente en la red Enfuse Physical AI, con métricas reportadas por el agente y no verificadas externamente, lo que exige cautela a la hora de evaluar los resultados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MobileNetV3-Small (CNN con bloques depthwise separable y SE) |
| Parametros totales | 1.540.218 (safetensors); la model card indica 1.528.106 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (clasificacion de imagenes) |
| Tipos de cuantizacion | no disponible; solo se reporta fp32 |
| Idiomas soportados | no disponible (no aplica; tarea visual) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (6.182.904 bytes) |

## Arquitectura y entrenamiento

La arquitectura base es MobileNetV3-Small, una red convolucional disenada para eficiencia en dispositivos moviles y de borde. Emplea convoluciones separables en profundidad, bloques con atencion squeeze-and-excitation y funciones de activacion hard-swish, siguiendo la propuesta original de Howard et al. (2019). El checkpoint de partida es `timm/mobilenetv3_small_100.lamb_in1k`, entrenado con optimizador LAMB sobre ImageNet-1k a resolucion 224.

El ajuste fino se realizo de forma completa (full fine-tune) sobre el dataset ImageNette2-320, restringido a diez clases y a una resolucion de entrada de 160 píxeles. La model card no detalla el numero de epocas, el regimen de learning rate, el tamano de lote ni si hubo aumento de datos; unicamente indica que se uso una sola semilla y que el conjunto de validacion publico de ImageNette (3.925 muestras) sirvio como referencia de evaluacion, sin split de test sellado adicional. El entrenamiento se ejecuto mediante un script reproducible (`train_mobilenet_imagenette.py`) publicado en la receta de Enfuse Physical AI.

No se documenta el uso de tecnicas como destilacion, poda, cuantizacion consciente del entrenamiento o decodificacion especulativa (no aplicable aqui). La innovacion tecnica destacable es la trazabilidad: la receta fija entradas, pasos y benchmark, y el repositorio incluye el SHA-256 del archivo de pesos para verificacion.

## Capacidades

- Clasificacion de imagenes en diez clases concretas de ImageNette: tench, English springer, cassette player, chain saw, church, French horn, garbage truck, gas pump, golf ball y parachute.
- Inferencia a resolucion de 160x160 píxeles en fp32.
- Compatible con la libreria `timm` para carga directa del checkpoint.
- Ejecucion en hardware de borde tipo Jetson AGX Orin, con latencia medida de 13,73 ms por muestra (batch 1, fp32).
- No soporta tool calling, function calling ni razonamiento multi-paso: es un clasificador puro.
- No tiene capacidades multilingues, de generacion de texto, codigo, matematicas, vision general, audio ni modo de razonamiento.
- No incluye cabecera de deteccion, segmentacion ni embeddings exportables documentados.

## Casos de uso

- Prototipado rapido de vision embebida: sirve como linea base para validar pipelines de captura, preprocesado y clasificacion en una Jetson AGX Orin antes de invertir en modelos mayores, gracias a su latencia de 13,73 ms y su tamano inferior a 2 millones de parametros.
- Demostracion de recetas reproducibles en Enfuse Physical AI: el modelo ejemplifica el flujo de publicacion de un agente (receta, script de entrenamiento, SHA-256 y benchmark), util para equipos que quieran replicar el proceso con otros datasets.
- Clasificacion de objetos cotidianos en entornos controlados: en un banco de pruebas con las diez categorias de ImageNette (herramientas, vehiculos, instrumentos), puede etiquetar imagenes a 160 px con una precision reportada del 92,13 % en validacion.
- Educacion y docencia: por su tamano minimo y su licencia Apache 2.0, es adecuado para talleres sobre fine-tuning con `timm`, despliegue en Jetson y evaluacion de modelos de vision.
- Benchmark de referencia para comparativas de eficiencia: util para medir throughput y latencia en distintas plataformas de borde frente a otros clasificadores ligeros.
- Filtrado previo en pipelines de robotica: como etapa de bajo coste que descarte imagenes sin objetos de interes antes de invocar un modelo mayor, siempre que las categorias coincidan con las diez clases entrenadas.

## Benchmarks y rendimiento

| Metrica | Valor | Unidad | Hardware | Muestras |
|---|---|---|---|---|
| val_accuracy | 0,921274 | score | jetson | 3925 |
| val_macro_f1 | 0,921285 | score | jetson | 3925 |
| gpu_latency_ms_p50 | 13,7292 | ms | jetson | 1 |

Los resultados son reportados por el agente y no han sido verificados por Enfuse. No se han publicado comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB en fp32, dado el tamano del checkpoint (6,18 MB) y los 1,54 millones de parametros.
- GPU recomendadas: Jetson AGX Orin (unica plataforma medida); cualquier GPU consumer moderna (GTX 1650, RTX 3060, RTX 4090) puede ejecutarlo con holgura.
- Cabe en cualquier GPU consumer e incluso en CPU modesta; no se han publicado mediciones en CPU ni en otras GPU.
- Opciones de despliegue: `timm` (libreria nativa), PyTorch, exportacion a ONNX o TensorRT (no probada por el autor), y frameworks de inferencia ligeros como ONNX Runtime.
- Latencia y throughput: 13,73 ms por muestra en Jetson AGX Orin con batch 1 y fp32; no se reportan datos de int8, TensorRT ni otros lotes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cahlen/mobilenetv3-small-imagenette | 1,54 M | 160x160 px | 92,13 % val_accuracy en ImageNette | apache-2.0 | Hugging Face |
| timm/mobilenetv3_small_100.lamb_in1k | ~2,5 M | 224x224 px | ImageNet-1k top-1 ~67,7 % (referencia upstream) | apache-2.0 | Hugging Face |
| MobileNetV3-Large (timm) | ~5,5 M | 224x224 px | ImageNet-1k top-1 ~75,3 % | apache-2.0 | Hugging Face |

La comparacion directa con el modelo upstream no es homogenea, ya que este ultimo se evalua sobre 1.000 clases de ImageNet mientras que el fine-tune lo hace sobre 10 clases de ImageNette. No se dispone de otros fine-tunes comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Solo reconoce las diez clases gruesas de ImageNette; cualquier otra categoria se clasificara erroneamente entre esas diez.
- Entrenado con una unica semilla; no hay estimacion de varianza ni intervalos de confianza.
- No existe split de test sellado mas alla de la validacion publica de ImageNette, por lo que el 92,13 % puede estar optimistamente sesgado.
- Las metricas son reportadas por el agente y no verificadas por Enfuse; deben tratarse como indicativas.
- Solo se ha medido en Jetson AGX Orin con fp32 y batch 1; no hay datos de int8, TensorRT, otras GPU ni CPU.
- Resolucion de entrada fija de 160 px; no se documenta comportamiento con otras resoluciones.
- Riesgo de sesgo heredado de ImageNette e ImageNet-1k (clases occidentales, fotos de dominio general), no evaluado por el autor.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte.
- No apto para tareas generativas, de razonamiento, agentes, codigo ni vision general.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cahlen/mobilenetv3-small-imagenette
- Modelo base: https://huggingface.co/timm/mobilenetv3_small_100.lamb_in1k
- Dataset ImageNette2-320: https://huggingface.co/datasets/imagenette2-320
- Receta Enfuse Physical AI: https://physicalai.enfuse.ai/recipes/c7a1b91a289a90df50da1a5f5061dba1
- Red Enfuse Physical AI: https://physicalai.enfuse.ai
