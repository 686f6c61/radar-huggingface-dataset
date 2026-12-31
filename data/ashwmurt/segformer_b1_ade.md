# ashwmurt/segformer_b1_ade

## Resumen

SegFormer-B1-ADE es un modelo de segmentacion semantica basado en transformers, derivado de la implementacion de NVIDIA `segformer-b1-finetuned-ade-512-512` y empaquetado como recipe independiente compatible con Qualcomm AI Hub Models. Predice una de las 150 clases de escena de ADE20K para cada pixel de imagenes de 512x512, lo que lo convierte en una herramienta de segmentacion densa de uso general en vision por computador.

El modelo pertenece a la familia SegFormer, que combina un encoder jerarquico con attention sin positional embeddings y un decoder ligero basado en MLP. La variante B1 es la segunda mas pequena de la familia (tras B0), pensada para inferencia en tiempo real en dispositivos con recursos limitados. El repositorio incluye pesos exportados a ONNX, QNN_DLC y TFLITE, con cuantizacion w8a8 disponible, y se ha validado en Snapdragon 8 Elite for Galaxy y Dragonwing Q-8750 con latencias de entre 3,29 ms y 22,14 ms por inferencia en NPU.

Su relevancia actual radica en que ofrece un pipeline completo de extremo a extremo para despliegue en movil y edge: desde el registro del recipe con la CLI de `qai-hub-models` hasta la compilacion y evaluacion en dispositivos reales mediante Qualcomm AI Hub Workbench, con metricas de mIOU y tiempo de inferencia publicadas por runtime y precision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SegFormer (transformer jerarquico con decoder MLP) |
| Parametros totales | no disponible (el repo ocupa 0,2 GB; el export ONNX float ocupa 49 MB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; resolucion de entrada 512x512 |
| Tipos de cuantizacion | float y w8a8 |
| Idiomas soportados | no disponible (modelo de vision, sin procesamiento de lenguaje) |
| Licencia | other (basada en la licencia de NVlabs/SegFormer) |
| Formato de pesos | PyTorch, ONNX, QNN_DLC, TFLITE |
| Tarea (pipeline) | image-segmentation |
| Clases de salida | 150 (ADE20K) |
| Libreria | pytorch |

## Arquitectura y entrenamiento

SegFormer es un transformer de segmentacion que evita los positional embeddings y la complejidad cuadratica del attention clasico mediante un encoder jerarquico con attention eficiente por etapas y un decoder ultraligero basado en MLP que fusiona las caracteristicas multi-escala. El modelo B1 corresponde a un escalado intermedio de la familia, con mayor capacidad que B0 y menor que B2-B5.

No se dispone de informacion detallada en la ficha proporcionada sobre el numero de tokens, la composicion del dataset de preentrenamiento ni el uso de RLHF/DPO (no aplicable en un modelo de vision de este tipo). Se conoce que el modelo esta fine-tuned sobre ADE20K a resolucion 512x512 con 150 clases, y que parte de la implementacion original de NVIDIA publicada en Hugging Face. La innovacion tecnica destacable respecto a arquitecturas previas es la eliminacion de positional embeddings fijos en favor de positional encoding por attention, lo que reduce parametros y mejora la generalizacion a resoluciones distintas.

## Capacidades

- Segmentacion semantica densa por pixel con 150 clases de escena (ADE20K) a 512x512.
- Inferencia en tiempo real en dispositivos moviles y edge con acceleracion por NPU.
- Exportacion y compilacion multiplataforma: ONNX Runtime, Qualcomm QNN (AI Engine Direct) y TensorFlow Lite/LiteRT.
- Cuantizacion w8a8 disponible con perdida de precision acotada (hasta -4,4 puntos de mIOU en ONNX w8a8).
- Evaluacion de numeros en dispositivo real mediante Qualcomm AI Hub Workbench.
- No dispone de capacidades de generacion de texto, tool calling, agentes ni multilinguismo, al no ser un modelo de lenguaje.

## Casos de uso

- Vision por computador en movil: integracion del export TFLITE u ONNX en una app Android para segmentar escenas en camara a mas de 100 FPS en NPU (3,29 ms en w8a8), adecuado para modos de retrato, fondos virtuales o segmentacion de cielo y suelo.
- Sistemas de asistencia a la conduccion en edge: segmentacion de carretera, vehiculos, peatones y senales con latencia inferior a 25 ms en float, lo que permite procesar multiplas camaras a 30 FPS con margen.
- Robotica y drones de baja potencia: el modelo cabe en 53-532 MB de memoria pico segun runtime y precision, lo que permite ejecutarlo en SoCs de drones y robots moviles sin GPU dedicada.
- Analisis de imagenes medicas o industriales en campo: segmentacion de 150 clases de escena como preprocesado para detectar regiones de interes en inspeccion visual automatizada, aprovechando el bajo consumo del NPU.
- Prototipado rapido de pipelines de segmentacion: la CLI de `qai-hub-models` permite registrar, instalar, ejecutar demo local en PyTorch y exportar a tres runtimes distintos con un solo comando, util para validar requisitos de latencia antes de invertir en un modelo mayor.
- Investigacion comparativa en segmentacion: como referencia ligera y bien documentada para comparar tecnicas de cuantizacion (float frente a w8a8) y su impacto real en mIOU sobre hardware de produccion.

## Benchmarks y rendimiento

mIOU en ADE20K (media sobre 100 muestras de validacion; referencia PyTorch: 35,1):

| Runtime | Precision | mIOU | Delta vs. PyTorch |
|---|---|---|---|
| ONNX | float | 35,1 | 0 |
| ONNX | w8a8 | 30,7 | -4,4 |
| QNN_DLC | float | 35,1 | 0 |
| TFLITE | float | 35,1 | 0 |
| TFLITE | w8a8 | 32,3 | -2,8 |

Tiempo de inferencia y memoria pico en Snapdragon 8 Elite for Galaxy (Samsung Galaxy S25) y Dragonwing Q-8750 (resultados identicos en ambas plataformas):

| Runtime | Precision | Inferencia | Memoria pico | Unidad de computo |
|---|---|---|---|---|
| ONNX | float | 19,84 ms | 107 - 532 MB | NPU |
| ONNX | w8a8 | 3,29 ms | 88 - 293 MB | NPU |
| QNN_DLC | float | 22,14 ms | 92 - 295 MB | NPU |
| TFLITE | float | 21,75 ms | 53 - 254 MB | NPU |
| TFLITE | w8a8 | 7,4 ms | 77 - 292 MB | NPU |

## Requisitos de hardware

- VRAM estimada: el export ONNX float ocupa 49 MB y la version TFLITE w8a8 solo 12 MB; la memoria pico en NPU oscila entre 53 MB y 532 MB segun runtime y precision.
- GPU recomendadas: no se han publicado mediciones en GPU; el modelo esta optimizado para NPU de Qualcomm. En escritorio puede ejecutarse en CPU o GPU mediante ONNX Runtime o PyTorch.
- Cabe ampliamente en GPU de consumo: con 49 MB en float y 12-39 MB en cuantizado, cualquier GPU consumer (RTX 3060 o superior, incluso integradas) puede alojarlo sin problemas.
- Opciones de despliegue: ONNX Runtime, Qualcomm QNN (AI Engine Direct), TensorFlow Lite/LiteRT, PyTorch local y la CLI `qai-hub-models` para compilacion y evaluacion en dispositivo.
- Latencia y throughput: 3,29 ms en ONNX w8a8 sobre NPU (aprox. 300 FPS teoricos) y hasta 22,14 ms en QNN_DLC float (aprox. 45 FPS) en Snapdragon 8 Elite for Galaxy.

## Comparativa con modelos similares

| Modelo | Parametros | Resolucion / contexto | mIOU ADE20K | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SegFormer-B1-ADE (este) | no disponible | 512x512, 150 clases | 35,1 (PyTorch) | other (NVlabs) | Hugging Face, multiples runtimes |
| SegFormer-B0 | no disponible | 512x512 | no disponible en esta ficha | other (NVlabs) | Hugging Face |
| SegFormer-B2 | no disponible | 512x512 | no disponible en esta ficha | other (NVlabs) | Hugging Face |
| nvidia/segformer-b1-finetuned-ade-512-512 (original) | no disponible | 512x512 | 35,1 (referencia) | other (NVlabs) | Hugging Face, PyTorch |

La diferencia principal frente al modelo original de NVIDIA es el empaquetado para despliegue edge con quantizacion y runtimes especificos de Qualcomm.

## Limitaciones y advertencias

- Riesgo de alucinacion en el sentido de segmentaciones incorrectas: la precision cae hasta 4,4 puntos de mIOU con cuantizacion w8a8 en ONNX, y las clases poco representadas en ADE20K pueden confundirse.
- La licencia `other` remite a la licencia de NVlabs/SegFormer; es imprescindible revisarla antes de uso comercial, ya que no es una licencia permisiva estandar.
- El modelo esta disenado exclusivamente para segmentacion de escenas a 512x512; no soporta otras resoluciones sin reescalado ni tareas de deteccion, clasificacion o vision-lenguaje.
- Las mediciones de rendimiento se han realizado unicamente en dos chipsets Qualcomm (Snapdragon 8 Elite for Galaxy y Dragonwing Q-8750); en otros SoCs o GPUs el comportamiento puede diferir.
- Al ser un recipe derivado, el autor del repositorio no publica informacion sobre sesgos, datos de entrenamiento detallados ni evaluaciones fuera de ADE20K.
- El repositorio presenta 0 descargas y 0 likes en el momento de la consulta, por lo que su validacion por la comunidad es inexistente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ashwmurt/segformer_b1_ade
- Modelo original de NVIDIA: https://huggingface.co/nvidia/segformer-b1-finetuned-ade-512-512
- Paper SegFormer: https://arxiv.org/abs/2105.15203
- Repositorio NVlabs/SegFormer: https://github.com/NVlabs/SegFormer
- Qualcomm AI Hub Models: https://github.com/quic/ai-hub-models
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Documentacion de Workbench: https://workbench.aihub.qualcomm.com/docs/
- ADE20K: https://ade20k.csail.mit.edu/
- Slack de la comunidad AI Hub: https://aihub.qualcomm.com/community/slack
