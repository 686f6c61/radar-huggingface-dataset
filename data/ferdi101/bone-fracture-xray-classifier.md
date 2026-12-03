# Ferdi101/bone-fracture-xray-classifier

## Resumen

El modelo `Ferdi101/bone-fracture-xray-classifier` es un clasificador binario de imagenes de rayos X para detectar fracturas oseas en multiples regiones anatomicas (mano, pie, codo, hombro, entre otras). Lo desarrolla Dwi Ferdianto (autor de Hugging Face Ferdi101) como trabajo de evaluacion de la asignatura de Computer Vision de quinto semestre, y se publica bajo licencia Apache 2.0. El repositorio contiene dos variantes entrenadas mediante transfer learning sobre arquitecturas convolucionales clasicas: MobileNetV2 y ResNet50, ambas preentrenadas en ImageNet y ajustadas sobre un dataset publico de fracturas multi-region.

El modelo resuelve una tarea de clasificacion de imagen binaria: dada una radiografia RGB de 224x224 pixeles, devuelve una probabilidad sigmoide que indica si la imagen corresponde a la clase `not fractured` o a `fractured`. No es un modelo de lenguaje ni un sistema multimodal: es un clasificador de vision puro, empaquetado en formato nativo de Keras 3 (`.keras`) y exportado tambien a ONNX, con un tamano de repositorio de 0,2 GB. Resulta relevante como ejemplo didactico de transfer learning aplicado a imagen medica y como punto de partida reproducible para experimentos de clasificacion de fracturas con datasets publicos.

Las cifras reportadas por el autor (hasta 0,9933 de accuracy en test) deben interpretarse con cautela, ya que el propio autor advierte de una posible fuga de datos entre train y test por la presencia de variantes aumentadas de la misma imagen en el dataset original. La relevancia practica del modelo es, por tanto, formativa y de investigacion, no clinica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN con transfer learning: MobileNetV2 y ResNet50 (base ImageNet + GlobalAveragePooling2D + Dropout + Dense(1, sigmoid)) |
| Parametros totales | no disponible (no se indica el recuento exacto; MobileNetV2 ~3,5 M y ResNet50 ~25,6 M en su version estandar, dato no confirmado en la model card) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada fija de 224x224x3) |
| Tipos de cuantizacion | no disponible (se distribuyen pesos en `.keras` y ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | no aplica (clasificador de imagen; etiquetas en ingles: `fractured`, `not fractured`) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.keras` (Keras 3 / TensorFlow) y ONNX |

## Arquitectura y entrenamiento

Ambas variantes siguen el mismo esquema: un backbone convolucional preentrenado en ImageNet (MobileNetV2 o ResNet50) seguido de `GlobalAveragePooling2D`, una capa `Dropout` y una capa densa de una unidad con activacion sigmoide para clasificacion binaria. El entrenamiento se realiza en dos fases: primero se congela el backbone y se entrena solo la cabeza durante 5 epocas con Adam; despues se descongelan las 30 capas superiores del backbone (manteniendo `BatchNormalization` en modo congelado) y se reduce la tasa de aprendizaje a una decima parte durante otras 5 epocas. Se emplean callbacks `EarlyStopping` (sobre `val_loss`, paciencia 3, restauracion de mejores pesos) y `ReduceLROnPlateau`.

Los datos provienen del dataset publico `bmadushanirodrigo/fracture-multi-region-x-ray-data` (licencia PDDL), del que se toman 1.500 imagenes por clase (3.000 en total) y se dividen de forma estratificada 70/15/15 (2.100 entrenamiento, 450 validacion, 450 test). La aumentacion aplicada en entrenamiento incluye rotacion de 15 grados, desplazamiento 0,1, cizalladura 0,1, zoom 0,1, brillo entre 0,8 y 1,2 y volteo horizontal. El ajuste de hiperparametros de ResNet50 se realizo mediante grid search, seleccionando learning rate 1e-3 y dropout 0,2; para MobileNetV2 se uso dropout 0,3 y learning rate 1e-3. No se documenta uso de RLHF ni de tecnicas de alineacion, algo esperable en un clasificador de vision.

## Capacidades

- Clasificacion binaria de imagenes de rayos X en las clases `fractured` y `not fractured`.
- Procesamiento de radiografias multi-region (mano, pie, codo, hombro, entre otras) segun la composicion del dataset de entrenamiento.
- Salida de una probabilidad calibrada implicitamente mediante sigmoide, util para umbralizar y para calcular confianza.
- Dos variantes de arquitectura intercambiables (MobileNetV2 ligera y ResNet50 mas pesada) con la misma interfaz de entrada y salida.
- Exportacion a ONNX, lo que permite despliegue en runtimes fuera de TensorFlow.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un modelo puramente perceptivo de vision.
- No dispone de modo thinking, vision adicional, audio ni generacion de texto.

## Casos de uso

- Prototipado academico de clasificacion de fracturas: sirve como linea base reproducible en asignaturas de vision por computador, con scripts de inferencia incluidos en el repositorio.
- Triaje preliminar en entornos de investigacion: permite filtrar grandes volumenes de radiografias etiquetandolas como posibles fracturas para su revision posterior por un especialista, siempre como herramienta auxiliar no diagnostica.
- Aplicaciones de demostracion en educacion medica: el modelo puede integrarse en notebooks o demos interactivas para ilustrar como un CNN distingue patrones de fractura en imagenes de rayos X.
- Benchmarking de tecnicas de transfer learning: al ofrecer dos backbones (MobileNetV2 y ResNet50) con el mismo pipeline, permite comparar coste computacional frente a precision en tareas de imagen medica.
- Despliegue en dispositivos con recursos limitados: la variante MobileNetV2 (aproximadamente 21,7 MB) puede ejecutarse en CPU o en hardware embebido para demos de clasificacion en tiempo casi real.
- Integracion en pipelines de preprocesamiento de datasets medicos: el modelo puede usarse para etiquetar automaticamente subconjuntos de imagenes y acelerar la curacion de datos antes de entrenar modelos mayores.
- Experimentacion con exportacion ONNX: el formato ONNX permite probar el modelo en frameworks como ONNX Runtime, TensorRT o navegadores, util para evaluar latencia en distintos entornos.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre el conjunto de test (450 imagenes):

| Modelo | Test accuracy | Recall clase `fractured` |
|---|---|---|
| MobileNetV2 (baseline) | 0,9933 | 0,99 |
| ResNet50 (tuned) | 0,9911 | 0,99 |
| MobileNetV2 (tuned) | 0,9889 | 0,99 |
| ResNet50 (baseline) | 0,9778 | 0,96 |

El autor advierte explicitamente de que estas cifras pueden estar infladas por fuga de datos: el dataset original contiene variantes aumentadas de la misma imagen y la division aleatoria puede situar variantes de una misma radiografia en train y test simultaneamente. No se proporcionan resultados en un conjunto de test independiente ni comparaciones con otros modelos publicos.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB para MobileNetV2 en FP32 con lotes pequenos; en torno a 1-2 GB para ResNet50 en FP32. No se documentan requisitos oficiales.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; una RTX 3060, RTX 4060 o superior ejecuta ambos modelos sin problemas. Para lotes grandes o entrenamiento, se recomienda RTX 4090, A100 o H100.
- Cabe en GPU consumer: si, tanto MobileNetV2 como ResNet50 caben holgadamente en GPUs con 4 GB o mas de VRAM.
- Opciones de despliegue: TensorFlow/Keras nativo (formato `.keras`), ONNX Runtime (por la exportacion ONNX), y potencialmente TensorFlow Serving o TFLite si se convierte el modelo. No se documenta soporte para vLLM, llama.cpp ni Ollama, que no aplican a modelos de vision.
- Latencia y throughput estimados: no disponibles en la model card. Por el tamano de las arquitecturas, se espera latencia de milisegundos por imagen en GPU y decenas de milisegundos en CPU, pero son estimaciones no confirmadas por el autor.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Ferdi101/bone-fracture-xray-classifier (MobileNetV2) | CNN clasificacion binaria | no disponible (~3,5 M estimado) | 224x224x3 | 0,9933 accuracy en test propio (con posible fuga) | Apache 2.0 | Hugging Face |
| Ferdi101/bone-fracture-xray-classifier (ResNet50) | CNN clasificacion binaria | no disponible (~25,6 M estimado) | 224x224x3 | 0,9911 accuracy en test propio (con posible fuga) | Apache 2.0 | Hugging Face |
| Modelos de clasificacion de fracturas en Kaggle/Hugging Face | CNN o ViT | variable | variable | no disponible | variable | variable |

No se dispone de informacion sobre modelos comparables directos con benchmarks publicos en la documentacion proporcionada; la comparativa con alternativas concretas queda como no disponible.

## Limitaciones y advertencias

- No es una herramienta de diagnostico medico: el propio autor lo declara explicitamente y prohibe su uso para decisiones clinicas.
- Riesgo de fuga de datos: el dataset original contiene variantes aumentadas de las mismas imagenes y la division aleatoria puede mezclar variantes entre train y test, por lo que las metricas reportadas probablemente sobreestiman el rendimiento real.
- Sesgos desconocidos: no se documenta la composicion demografica, el origen de los equipos de rayos X ni la distribucion anatomica del dataset, lo que impide evaluar sesgos por poblacion, equipo o region corporal.
- Generalizacion limitada: el modelo se entrena con 3.000 imagenes de un unico dataset publico; su comportamiento en radiografias de otras fuentes, calidades o protocolos no esta validado.
- Dependencia del preprocesado: cada variante requiere su propia funcion `preprocess_input` (MobileNetV2 escala a [-1, 1]; ResNet50 usa estilo caffe BGR). Un preprocesado incorrecto degrada la salida sin aviso.
- Ambiguedad en la salida: la sigmoide representa la probabilidad de `not fractured`, no de `fractured`; invertir la interpretacion produce resultados erroneos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el dataset de origen tiene licencia PDDL y el uso clinico sigue siendo responsabilidad del usuario.
- Sin mantenimiento documentado: el repositorio tiene 46 descargas y 0 likes, creado y actualizado el mismo dia, sin garantias de soporte, versionado ni correccion de errores.
- Idiomas y contexto: al ser un clasificador de vision, no aplican capacidades linguisticas ni de contexto largo; las etiquetas estan en ingles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ferdi101/bone-fracture-xray-classifier
- Dataset de origen (Kaggle): https://www.kaggle.com/datasets/bmadushanirodrigo/fracture-multi-region-x-ray-data
- Referencia del dataset en Hugging Face: https://huggingface.co/datasets/bmadushanirodrigo/fracture-multi-region-x-ray-data
