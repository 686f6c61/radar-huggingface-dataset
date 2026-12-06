# cahlen/efficientnet-lite0-imagenette

## Resumen

EfficientNet-Lite0 fine-tuned on ImageNette es un clasificador de imagenes de proposito especifico publicado por el usuario cahlen en Hugging Face, generado de forma automatica por un agente dentro de la red Enfuse Physical AI. Se trata de un ajuste fino completo (full fine-tune) del modelo upstream `timm/efficientnet_lite0.ra_in1k` sobre el conjunto de fotografias ImageNette en su variante de 320 px, reescalado a 160 px de entrada, y limitado a las diez clases gruesas de ImageNette.

El modelo resuelve una tarea muy acotada: clasificacion de imagenes en diez categorias (las clases de ImageNette derivadas de ImageNet) con un presupuesto computacional minimo. Con 3,4 millones de parametros y un peso en safetensors de unos 13,7 MB, esta pensado para desplegarse en dispositivos de borde, y de hecho las mediciones que acompanan a la model card se realizaron sobre una Jetson AGX Orin.

Su relevancia es principalmente como ejemplo de flujo de trabajo reproducible en entornos de IA fisica: la model card enlaza una recipe concreta con los pasos, los datos y el benchmark, e incluye hashes SHA-256 del archivo de pesos. No es un modelo de proposito general ni compite con clasificadores de gran escala; es una pieza de referencia para pipelines de vision embebida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EfficientNet-Lite0 (CNN, familia EfficientNet con ajustes Lite) |
| Parametros totales | 3.383.818 segun model card; 3.425.834 segun safetensors |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada de imagen 160 px) |
| Tipos de cuantizacion | no disponible (solo se documenta fp32) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (13.730.048 bytes) |

## Arquitectura y entrenamiento

La arquitectura es EfficientNet-Lite0, una variante de la familia EfficientNet de Tan et al. orientada a inferencia en dispositivos de borde: sustituye las operaciones de convolucion separables con activaciones SiLU por variantes mas baratas (ReLU6) y elimina operaciones no soportadas por aceleradores de movil, manteniendo el escalado compuesto de profundidad, anchura y resolucion. El modelo base `timm/efficientnet_lite0.ra_in1k` fue preentrenado en ImageNet-1k con Random Erasing y aumentacion, y aqui se ajusta completamente sobre ImageNette.

El ajuste fino se realizo sobre el conjunto ImageNette2-320, reescalado a 160 px, con las diez clases de ImageNette y una unica semilla. El script de reproduccion es `train_efficientnet_lite0_imagenette.py` y la recipe esta publicada en physicalai.enfuse.ai. No se documentan en la informacion disponible el numero de epochs, la composicion exacta del dataset, ni si se aplicaron tecnicas de regularizacion o destilacion adicionales.

## Capacidades

- Clasificacion de imagenes en diez clases gruesas de ImageNette (tench, English springer, cassette player, chain saw, church, French horn, garbage truck, gas pump, golf ball, parachute).
- Inferencia de baja latencia en hardware de borde: 13,66 ms p50 por imagen en batch 1 fp32 sobre Jetson AGX Orin.
- Entrada de imagen a 160 px, adecuada para pipelines de vision embebida con presupuesto de memoria minimo.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues: es exclusivamente un clasificador visual.
- No dispone de modo thinking, vision generativa, audio ni ninguna capacidad multimodal mas alla de la clasificacion.

## Casos de uso

- Clasificacion en tiempo real en drones o robots de bajo consumo: el modelo cabe en memoria embebida y ofrece latencia de decenas de milisegundos en Jetson, lo que permite procesar flujos de camara a baja frecuencia sin GPU dedicada.
- Preprocesado en pipelines de vision industrial: filtrar y etiquetar imagenes de camara en cadenas de inspeccion antes de enviarlas a modelos mayores, reduciendo coste computacional.
- Prototipado rapido de clasificadores de diez clases: sirve como linea base reproducible para comparar tecnicas de aumentacion o ajuste fino en entornos con recursos limitados.
- Educacion y docencia en vision artificial: el modelo, su recipe y su script de entrenamiento constituyen un ejemplo completo y verificable de fine-tune con metricas y hash de pesos.
- Despliegue en dispositivos IoT con aceleradores NPU: al ser EfficientNet-Lite, es compatible con runtimes de borde que esperan operaciones ReLU6 y convoluciones estandar.
- Validacion de pipelines de MLOps en redes de IA fisica: la recipe publicada permite reproducir el entrenamiento y el benchmark con un agente propio, util para auditar flujos de publicacion automatica de modelos.

## Benchmarks y rendimiento

| Metrica | Valor | Unidad | Hardware | Muestras |
|---|---|---|---|---|
| val_accuracy | 0.969427 | score | jetson | 3925 |
| val_macro_f1 | 0.969302 | score | jetson | 3925 |
| gpu_latency_ms_p50 | 13.6562 | ms | jetson | 1 |

Los resultados son reportados por el agente y no han sido verificados por Enfuse. No se han publicado resultados comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32, dado el tamano de pesos de 13,7 MB y una entrada de 160x160x3.
- GPU recomendadas: cualquier GPU consumer moderna (GTX 1650, RTX 3060, RTX 4090) es sobradamente suficiente; el modelo esta disenado para Jetson AGX Orin y otros dispositivos de borde.
- Cabe en cualquier GPU consumer e incluso en CPU y en aceleradores integrados; no requiere GPU dedicada para inferencia por lotes pequenos.
- Opciones de despliegue: timm (carga directa con `timm.create_model`), exportacion a ONNX y TensorRT para borde, y frameworks de inferencia ligeros; no se documenta soporte nativo en vLLM, llama.cpp, Ollama ni TGI porque no es un modelo de lenguaje.
- Latencia y throughput: 13,66 ms p50 por imagen en batch 1 fp32 sobre Jetson AGX Orin; no se documentan mediciones en otras plataformas ni en int8.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cahlen/efficientnet-lite0-imagenette | 3,4 M | imagen 160 px | val_accuracy 0,9694 en ImageNette | apache-2.0 | Hugging Face |
| timm/efficientnet_lite0.ra_in1k (upstream) | ~3,4 M | imagen 224 px | no disponible en la informacion | apache-2.0 | Hugging Face |
| EfficientNet-B0 | ~5,3 M | imagen 224 px | no disponible en la informacion | apache-2.0 (implementacion) | Hugging Face / timm |
| MobileNetV3-Small | ~2,5 M | imagen 224 px | no disponible en la informacion | apache-2.0 (implementacion) | Hugging Face / timm |

La comparativa se limita a familias de CNN ligeras para clasificacion de imagenes; no se dispone de datos de rendimiento de los alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Solo clasifica las diez clases gruesas de ImageNette; cualquier imagen fuera de esas categorias se asignara a una de ellas sin senal de rechazo.
- Entrenado con una unica semilla y sin split de test sellado mas alla de la validacion publica de ImageNette, lo que limita la robustez estadistica de las metricas.
- Solo se ha medido en Jetson AGX Orin; el rendimiento en otras GPUs, CPUs o aceleradores no esta verificado.
- No se documentan cuantizacion int8 ni exportacion a TensorRT, por lo que el despliegue en borde requiere trabajo adicional de conversion.
- Los numeros de la model card son reportados por el agente y no han sido verificados por Enfuse; conviene reproducirlos antes de usarlos en produccion.
- No es un modelo de lenguaje: no soporta generacion de texto, razonamiento, codigo ni conversacion, y no debe evaluarse con benchmarks de LLM.
- La licencia apache-2.0 permite uso comercial, pero el autor no ofrece garantias sobre el modelo ni sobre los datos de entrenamiento.
- Riesgo de sesgo heredado de ImageNet/ImageNette en la seleccion de clases y en la distribucion de las imagenes de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cahlen/efficientnet-lite0-imagenette
- Modelo base: https://huggingface.co/timm/efficientnet_lite0.ra_in1k
- Dataset ImageNette2-320: https://huggingface.co/datasets/imagenette2-320
- Recipe de reproduccion: https://physicalai.enfuse.ai/recipes/9dbf63e186cac505da1fa0ac3bcea43a
- Red Enfuse Physical AI: https://physicalai.enfuse.ai
- Paper de EfficientNet (Tan et al.): no disponible en la informacion proporcionada
