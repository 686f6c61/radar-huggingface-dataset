# etaishi/Wildfire-Detection

## Resumen

Wildfire-Detection es un conjunto de dos checkpoints de deteccion de objetos basados en torchvision, entrenados especificamente para detectar humo en imagenes de incendios forestales en fase temprana. Lo desarrolla el usuario etaishi y esta pensado como el motor de inferencia de una aplicacion Streamlit de demostracion (Wildfire-Smoke-Detection). No es un modelo de lenguaje ni un modelo fundacional: son pesos de deteccion visual con una unica clase funcional (`smoke`), empaquetados como `state_dict` de PyTorch.

El repositorio incluye dos arquitecturas: Faster R-CNN con backbone ResNet-50 FPN (`model_baseline.pt`) y RetinaNet con el mismo backbone (`model_retinanet.pt`). Ambas se entrenaron sobre el dataset wildfire-smoke distribuido por Roboflow, con una sola clase de interes ademas del fondo. El tamano total del repositorio es de aproximadamente 0,3 GB, coherente con dos detectores ResNet-50.

Su relevancia es practica y acotada: ofrece un punto de partida reproducible para sistemas de alerta temprana de incendios basados en camaras (por ejemplo, las desplegadas por HPWREN), con metricas publicadas y codigo de carga disponibles. No compite con modelos multimodales generales; su valor esta en la especializacion y en la licencia MIT de los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Faster R-CNN (ResNet-50 FPN) y RetinaNet (ResNet-50 FPN) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada de imagen redimensionada a 640 px en el lado mayor) |
| Tipos de cuantizacion | no disponible (checkpoints `state_dict` en FP32) |
| Idiomas soportados | no aplica (deteccion visual, sin componente de texto) |
| Licencia | MIT |
| Formato de pesos | PyTorch `state_dict` (`.pt`) |

## Arquitectura y entrenamiento

Se trata de dos detectores de dos etapas y una etapa respectivamente. El baseline es un Faster R-CNN con backbone ResNet-50 FPN (`trainable_layers=5`, `returned_layers=[1, 2, 3, 4]`) y `num_classes=2` (fondo y humo). El segundo es un RetinaNet ResNet-50 FPN al que se le sustituye la cabeza de clasificacion por una `RetinaNetClassificationHead` con normalizacion `BatchNorm2d`, tambien con dos clases. Las imagenes se redimensionan de modo que el lado mas largo quede en 640 px antes de la inferencia.

El entrenamiento se realizo sobre el dataset wildfire-smoke de Roboflow (publicado por AI For Mankind y HPWREN bajo CC BY-NC-SA 4.0), que contiene una unica clase `smoke`. La model card no detalla el numero de imagenes, la division train/val/test, el numero de epocas, la funcion de perdida ni si hubo aumento de datos o ajuste fino desde pesos preentrenados de ImageNet. Tampoco se documenta ningun proceso de RLHF, DPO ni innovacion arquitectonica adicional (no hay decodificacion especulativa ni atencion lineal, al no ser un modelo generativo).

## Capacidades

- Deteccion de objetos de una sola clase: localiza regiones de humo (`smoke`) en imagenes de escenas forestales o de montana.
- Salida de cajas delimitadoras con puntuaciones de confianza por deteccion, en el formato estandar de torchvision (`boxes`, `labels`, `scores`).
- Dos variantes con distinto compromiso velocidad/precision: RetinaNet es mas rapido; Faster R-CNN es mas preciso.
- Carga directa desde `state_dict` con reconstruccion manual de la arquitectura (el codigo de ejemplo esta en la model card).
- Integracion con la aplicacion Streamlit del autor, que autodetecta la arquitectura a partir de las claves del `state_dict`.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, texto, audio ni modo thinking: es exclusivamente un detector visual.
- Capacidades multilingues: no aplica.

## Casos de uso

- Vigilancia temprana con camaras fijas: procesar fotogramas de camaras de montana (por ejemplo, la red HPWREN) y emitir una alerta cuando la puntuacion de deteccion de humo supera un umbral configurable, con la ventaja de que el modelo esta entrenado sobre ese tipo de escenas.
- Triaje de imagenes satelitales o aereas: filtrar grandes lotes de imagenes para priorizar las que contienen humo y enviar solo esas a revision humana, reduciendo el coste de inspeccion manual.
- Prototipado rapido de sistemas de alerta: al ser pesos MIT y cargarse con pocas lineas de torchvision, sirven para validar un pipeline de deteccion antes de invertir en un modelo propio.
- Integracion en aplicaciones de escritorio o web: el repositorio incluye una app Streamlit lista para ejecutar, util para demos, docencia o pruebas de concepto.
- Investigacion sobre deteccion de humo: como baseline reproducible con metricas publicadas (mAP@0.50 y mAP@0.50:0.95) para comparar nuevas tecnicas de deteccion en este dominio.
- Despliegue en edge con RetinaNet: su menor coste computacional (25-35% mas rapido que Faster R-CNN en las imagenes de muestra del proyecto) lo hace candidato para dispositivos con recursos limitados, siempre que se acepte la perdida de precision indicada.
- Analisis forense posterior a un incendio: ejecutar el detector sobre archivos de video o secuencias de imagenes para localizar el primer fotograma con humo visible.

## Benchmarks y rendimiento

Datos publicados en la model card (conjunto de evaluacion no especificado):

| Modelo | Arquitectura | Backbone | mAP@0.50 | mAP@0.50:0.95 | mAR |
|---|---|---:|---:|---:|---:|
| `model_baseline.pt` | Faster R-CNN | ResNet-50 FPN | 0,9788 | 0,5696 | 0,9730 |
| `model_retinanet.pt` | RetinaNet | ResNet-50 FPN | 0,9590 | 0,5283 | 0,9730 |

Segun el autor, RetinaNet es entre un 25% y un 35% mas rapido que Faster R-CNN en las imagenes de muestra del proyecto, a costa de unos 4 puntos de mAP@0.50:0.95 y 2 puntos de mAP@0.50. No se proporcionan latencias absolutas (ms por imagen) ni throughput (imagenes por segundo) en ningun hardware concreto.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por el tamano de los checkpoints (repo de 0,3 GB para dos modelos) y la resolucion de entrada (640 px), se espera que quepa holgadamente en GPUs de consumo, aunque no hay cifras publicadas.
- GPU recomendadas: no disponibles. Cualquier GPU con soporte CUDA para PyTorch deberia poder ejecutar ambos detectores; el autor no documenta pruebas en hardware concreto.
- GPU de consumo: no se confirma oficialmente, pero por las dimensiones del modelo es plausible que funcione en tarjetas consumer con suficiente VRAM; verificar empiricamente.
- Opciones de despliegue: PyTorch nativo (carga de `state_dict`), aplicacion Streamlit incluida en el repositorio. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a un detector de este tipo); tampoco se menciona exportacion a ONNX o TensorRT.
- Latencia y throughput: no disponibles; solo la comparacion relativa RetinaNet vs Faster R-CNN (25-35% mas rapido).

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. Como referencia interna, la comparativa entre las dos variantes del propio repositorio es la siguiente:

| Modelo | Arquitectura | mAP@0.50 | mAP@0.50:0.95 | Velocidad relativa | Licencia |
|---|---|---:|---:|---|---|
| `model_baseline.pt` | Faster R-CNN | 0,9788 | 0,5696 | referencia | MIT |
| `model_retinanet.pt` | RetinaNet | 0,9590 | 0,5283 | 25-35% mas rapido | MIT |

Comparativas con detectores de humo de terceros: no disponible.

## Limitaciones y advertencias

- Entrenado con una unica clase (`smoke`): no distingue humo de incendio forestal de otras fuentes de humo (industriales, niebla, nubes bajas) y no detecta llamas ni otros objetos.
- El dataset de entrenamiento es limitado y de un unico origen (Roboflow, AI For Mankind y HPWREN): el rendimiento puede degradarse en condiciones de iluminacion, sensores o geografia distintas a las del conjunto original.
- Las metricas publicadas no especifican el conjunto de evaluacion ni el protocolo; deben tomarse como referencia interna del autor, no como garantia en produccion.
- Riesgo de falsos positivos y negativos no cuantificado en la model card; en un sistema de alerta real es imprescindible validar con datos propios y establecer umbrales de confianza.
- Licencia de los pesos: MIT, lo que permite uso comercial. Atencion: el dataset de entrenamiento se distribuye bajo CC BY-NC-SA 4.0 (no comercial), lo que puede afectar a la redistribucion o al uso comercial del modelo derivado; conviene revisar las implicaciones legales antes de un despliegue comercial.
- No hay informacion sobre sesgos demograficos ni geograficos mas alla de la composicion del dataset.
- Sin soporte documentado de cuantizacion, exportacion a ONNX/TensorRT ni despliegue en servidores de inferencia estandar; la integracion requiere reconstruir la arquitectura manualmente.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso comunitario ni de mantenimiento continuado.
- La fecha de creacion y actualizacion del repositorio es 2026-12-14, posterior a la fecha habitual de referencia; verificar la vigencia del contenido antes de depender de el.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/etaishi/Wildfire-Detection
- Repositorio GitHub: https://github.com/Etaishi/Wildfire-Smoke-Detection
- Dataset wildfire-smoke (Roboflow): https://universe.roboflow.com/brad-dwyer/wildfire-smoke
- Checkpoints: https://huggingface.co/etaishi/Wildfire-Detection (misma URL que el modelo)
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada.
