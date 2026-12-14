# crumeike/astra-mobilenet-v3-large

## Resumen

ASTRA MobileNetV3-Large es un clasificador de imagenes de vision por computador desarrollado por crumeike (Robinson Umeike y colaboradores) y publicado junto al articulo "ASTRA: Architectural Insights for Post-Tornado Damage Recognition" en Expert Systems with Applications (2026). El modelo resuelve una tarea concreta: clasificar el estado de dano de edificios a partir de imagenes de calle (street-view) tras el paso de un tornado, usando la taxonomia IN-CORE de seis niveles (DS0 a DS5, desde sin dano hasta escombros).

Se trata de un fine-tuning de MobileNetV3-Large, una CNN ligera de 4,23 millones de parametros, sobre el dataset Quad-State Tornado Damage (QSTD). Su interes practico radica en la relacion entre coste computacional y utilidad operativa: un modelo de apenas 4 millones de parametros que alcanza un 74,97 % de accuracy y un 91,22 % de accuracy ordinal top-1 en el conjunto de test de QSTD, lo que lo hace viable para despliegue en campo o en dispositivos con recursos limitados.

El modelo llega con licencia MIT, pesos en safetensors y PyTorch, y una evaluacion zero-shot sobre el dataset TMTD que evidencia su capacidad de generalizacion limitada fuera del dominio de entrenamiento (43,29 % de accuracy). Es relevante ahora porque aborda la evaluacion automatizada de danos en infraestructura tras desastres naturales, un ambito donde la inspeccion manual es lenta y costosa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MobileNetV3-Large (CNN, red neuronal convolucional) |
| Parametros totales | 4.234.118 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada 224x224 px) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (clasificacion de imagenes, sin componente textual) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria PyTorch) |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de MobileNetV3-Large, una CNN disenada para eficiencia computacional mediante bloques invertidos con conexiones residuales y funciones de activacion tipo hard-swish. La entrada se redimensiona a 224x224 pixeles y se normaliza con la media y desviacion estandar de ImageNet. La capa de clasificacion se adapta a seis clases correspondientes a los estados de dano DS0-DS5 de la taxonomia IN-CORE.

El entrenamiento se realizo sobre el dataset QSTD con las siguientes hiperparametros: batch size de 64, optimizador Adam con learning rate 0,001, sin weight decay ni scheduler, funcion de perdida focal con gamma 7 y alpha 0,75, sin dropout, aumento de datos basico, 100 epocas con paciencia de 10 y semilla 42. La ejecucion registrada es `mobilenet_v3_large_20260618_014820`. No se especifica el numero de imagenes del dataset ni su composicion detallada; los datasets QSTD y TMTD estan pendientes de publicacion segun la model card. No se menciona uso de RLHF ni de tecnicas de alineacion, algo esperable en un clasificador de vision.

## Capacidades

- Clasificacion de imagenes de calle en seis estados de dano estructural (DS0 sin dano, DS1 leve, DS2 moderado, DS3 extenso, DS4 completo, DS5 escombros).
- Evaluacion ordinal: ademas de la clase predicha, el modelo permite medir accuracy ordinal top-1, que penaliza menos los errores entre clases adyacentes.
- Inferencia sobre imagenes de 224x224 px con normalizacion ImageNet.
- Capacidad de generalizacion zero-shot limitada a dominios no vistos (evaluado en TMTD).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un clasificador de vision puro.
- No dispone de modo thinking, vision generativa, audio ni generacion de texto.

## Casos de uso

- Evaluacion rapida de danos tras un tornado: el modelo clasifica imagenes de calle en los seis estados IN-CORE, permitiendo a equipos de emergencia priorizar zonas con dano extenso (DS3-DS4) o escombros (DS5) sin inspeccion manual previa.
- Triaje de imagenes en plataformas de reporte ciudadano: integrado en una aplicacion donde los ciudadanos suben fotos de edificios, el modelo preclasifica el estado de dano y enruta los casos graves a revisores humanos.
- Procesamiento por lotes de imagenes de dron o vehiculo: al ser una CNN de 4,2 millones de parametros, puede ejecutarse sobre grandes volumenes de imagenes en GPU de gama media o incluso en CPU, generando mapas de dano agregados por zona.
- Despliegue en dispositivos de borde: su tamano reducido permite ejecutarlo en equipos de campo con recursos limitados (Raspberry Pi, moviles o portatiles sin GPU dedicada) para clasificacion offline durante la respuesta a desastres.
- Investigacion en evaluacion de desastres: sirve como linea base reproducible (licencia MIT, pesos publicos, semilla fija) para comparar futuras arquitecturas en la tarea de clasificacion de dano por tornado.
- Preentrenamiento o destilacion: al ser un modelo ligero y abierto, puede usarse como profesor o inicializacion para modelos mas grandes o para adaptacion a otros tipos de desastre (huracanes, inundaciones) mediante fine-tuning.
- Analisis post-evento para aseguradoras y administraciones: clasificacion automatizada de inmuebles danados a partir de imagenes de calle para estimar la distribucion de severidades y dimensionar la respuesta.

## Benchmarks y rendimiento

| Evaluacion | Accuracy | Macro-F1 | Weighted-F1 | Accuracy ordinal top-1 |
|---|---|---|---|---|
| QSTD test | 74,97 | 64,29 | 74,12 | 91,22 |
| TMTD (zero-shot) | 43,29 | 32,51 | 43,06 | 68,28 |

Los resultados de TMTD son zero-shot: el modelo no se entreno con imagenes de TMTD. No se han publicado en la informacion disponible resultados comparativos con otros modelos en estos mismos conjuntos.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision FP32 (4,23 millones de parametros); en la practica, unos pocos cientos de MB incluyendo buffers de activacion para lotes pequenos.
- GPU recomendadas: cualquier GPU moderna es suficiente; una RTX 3060, RTX 4090, A100 o H100 no suponen cuello de botella. Tambien es viable en CPU.
- Cabe en cualquier GPU de consumo, incluidas integradas, y en dispositivos de borde.
- Opciones de despliegue: PyTorch nativo (via el codigo ASTRA en GitHub), exportacion a TorchScript u ONNX para inferencia optimizada, y ejecucion en CPU con PyTorch. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos de lenguaje.
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano del modelo se espera un throughput alto en GPU y aceptable en CPU, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ASTRA MobileNetV3-Large | 4,23 M | Clasificacion de dano por tornado (6 clases) | Imagen 224x224 | MIT | Hugging Face |
| MobileNetV3-Large (ImageNet) | 5,48 M | Clasificacion generica de imagenes (1000 clases) | Imagen 224x224 | BSD/Apache (segun implementacion) | Amplia (torchvision) |
| ResNet-50 | 25,6 M | Clasificacion generica de imagenes | Imagen 224x224 | BSD | Amplia (torchvision) |
| EfficientNet-B0 | 5,3 M | Clasificacion generica de imagenes | Imagen 224x224 | Apache 2.0 | Amplia (torchvision) |

La comparativa con alternativas especificas de clasificacion de dano por desastre no esta disponible en la informacion proporcionada. Los modelos genericos citados sirven como referencia de tamano y coste, no como comparacion de rendimiento en la tarea concreta.

## Limitaciones y advertencias

- Generalizacion limitada: el rendimiento zero-shot en TMTD cae al 43,29 % de accuracy y 32,51 de macro-F1, muy por debajo de los resultados en QSTD; el modelo no debe usarse fuera del dominio de entrenamiento sin validacion previa.
- Posible sesgo hacia las clases mayoritarias: el macro-F1 (64,29) es notablemente inferior al weighted-F1 (74,12) y a la accuracy (74,97), lo que sugiere un desequilibrio de clases en el dataset y peor rendimiento en las clases minoritarias.
- Riesgo de error en clases adyacentes: aunque la accuracy ordinal top-1 es alta (91,22 %), la clasificacion exacta entre estados contiguos (por ejemplo DS2 y DS3) puede ser menos fiable.
- Dependencia de la calidad y perspectiva de la imagen: al entrenarse con imagenes de calle, el rendimiento puede degradarse con angulos, iluminacion o resolucion distintos a los del dataset QSTD.
- Datasets no publicados: QSTD y TMTD estan pendientes de publicacion, lo que limita la reproducibilidad completa de los resultados.
- Sin documentacion sobre sesgos demograficos o geograficos: no se especifica la distribucion de las imagenes de entrenamiento, por lo que no puede descartarse un sesgo hacia ciertas tipologias de vivienda o regiones.
- Licencia MIT: permite uso comercial y modificacion, pero el autor no ofrece garantias sobre el rendimiento en produccion; se recomienda validacion en el dominio de aplicacion antes de desplegar.
- No es un modelo generativo ni de lenguaje: no admite instrucciones en texto, tool calling ni razonamiento; cualquier uso fuera de la clasificacion de imagenes es inadecuado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/crumeike/astra-mobilenet-v3-large
- Codigo ASTRA: https://github.com/crumeike/ASTRA
- Paper (DOI): https://doi.org/10.1016/j.eswa.2026.133915
