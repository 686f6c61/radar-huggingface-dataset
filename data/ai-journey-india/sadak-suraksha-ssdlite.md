# ai-journey-india/sadak-suraksha-ssdlite

## Resumen

Sadak Suraksha SSDLite es un detector de objetos orientado a la identificacion de danos en carreteras (baches y tres tipos de grietas) a partir de fotografias RGB. Lo desarrollan Raj y Bhavesh Patil dentro del proyecto ai-journey-india, y supone la linea base del proyecto Sadak Suraksha, cuyo objetivo es explorar como el rendimiento de un detector depende del pais donde se despliega. El modelo emplea la arquitectura SSDLite con backbone MobileNetV3-Large de torchvision, con anclas rediseñadas mas pequeñas y planas, y un total de 2.248.100 parametros (9,2 MB en safetensors).

El modelo se entrena sobre el dataset RDD2022 (fotografias de carreteras de India, Japon, Chequia, Noruega, Estados Unidos y China) y se distribuye con licencia CC BY-SA 4.0, heredada del propio dataset. Su relevancia radica en que sirve como ejemplo reproducible de deteccion de danos viales con un modelo lo bastante pequeno para ejecutarse en un movil o en el navegador (ONNX de 4,6 MB en 16 bits), y en que documenta de forma transparente sus limitaciones: en carreteras indias detecta aproximadamente uno de cada cinco danos y solo la mitad de sus cajas son correctas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SSDLite con backbone MobileNetV3-Large (torchvision) |
| Parametros totales | 2.248.100 (2,28 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | FP32 en safetensors; ONNX con pesos en 16 bits (4,6 MB) |
| Idiomas soportados | en, hi (etiquetas de clase en ingles; nombres en hindi en la demo) |
| Licencia | CC BY-SA 4.0 (pesos); codigo MIT |
| Formato de pesos | safetensors (PyTorch) y ONNX |

## Arquitectura y entrenamiento

El modelo es un detector de una etapa SSDLite, la variante ligera de SSD pensada para dispositivos con recursos limitados, con backbone MobileNetV3-Large preentrenado en COCO (`SSDLite320_MobileNet_V3_Large_Weights.COCO_V1`). Los autores modifican las anclas por defecto para hacerlas mas pequeñas y planas, lo que favorece la deteccion de grietas alargadas y baches pequenos. La entrada es una unica imagen RGB reescalada a 320 x 320 con valores en [0, 1]; la salida son cajas, puntuaciones y cuatro clases: grieta longitudinal, grieta transversal, grieta de cocodrilo y bache. La version ONNX devuelve 3.234 cajas como fracciones de la imagen y requiere supresion no maxima con IoU 0,5.

El entrenamiento se realizo en una unica GPU RTX 3050 Ti de portatil (4 GB) en fp16, con batch de 32, optimizador AdamW con one-cycle learning rate (pico de 1e-3), 12 epocas y una duracion total de 33 minutos. Se usaron 21.455 imagenes de entrenamiento, 3.713 de validacion y 5.757 de test procedentes de RDD2022, excluyendo 1.533 imagenes casi duplicadas de alguna de test. El 80 % de las fotos de entrenamiento muestran dano y el 20 % son carreteras limpias, de modo que el modelo tambien aprende a distinguir ausencia de dano. Se aplican aumentos ligeros (ventanas aleatorias, espejo horizontal y variaciones de iluminacion) y se selecciona la epoca con mejor mAP@0.5 en validacion.

## Capacidades

- Deteccion de objetos en imagenes RGB con cuatro clases: grieta longitudinal, grieta transversal, grieta de cocodrilo y bache.
- Salida con cajas delimitadoras, puntuaciones de confianza y etiquetas de clase.
- Inferencia en PyTorch (safetensors) y en ONNX Runtime, incluida ejecucion en navegador.
- Ejecucion en CPU con latencia p95 de 35 ms por imagen en ONNX, lo que permite uso en tiempo casi real sobre dispositivos modestos.
- Discriminacion de carreteras sin dano gracias al 20 % de imagenes limpias en entrenamiento.
- No soporta tool calling, agentes, razonamiento multi-paso, vision generativa ni audio; es un detector puro.

## Casos de uso

- Educacion y aprendizaje de deteccion de objetos: el modelo sirve como ejemplo completo y reproducible (entrenamiento, evaluacion, exportacion a ONNX) para cursos y talleres sobre vision por computador, con un coste de entrenamiento de 33 minutos en una GPU de portatil.
- Estudio de sesgo geografico en modelos de vision: comparar el rendimiento en India (mAP@0.5 de 0,208) frente a otros paises (0,297) permite ilustrar como la distribucion del dataset afecta a la generalizacion.
- Demo interactiva en navegador: la exportacion ONNX de 4,6 MB con pesos en 16 bits se integra en una aplicacion web (Hugging Face Spaces) para subir una foto y visualizar detecciones en el cliente sin servidor.
- Prototipado de aplicaciones moviles de inspeccion vial: con 9,2 MB de pesos y 35 ms por imagen en CPU, cabe en un movil para experimentar con captura y analisis de fotos de carretera en campo.
- Etiquetado asistido de datos: usar las detecciones como preetiquetas para acelerar la anotacion manual de nuevos datasets de danos viales, revisando y corrigiendo las cajas propuestas.
- Investigacion sobre deteccion de objetos pequenos y alargados: las anclas rediseñadas y la evaluacion por clase (AP@0.5 de 0,488 en grietas de cocodrilo frente a 0,089 en longitudinales) ofrecen un punto de partida para estudiar el efecto de la geometria de las anclas.
- Comparativa de arquitecturas ligeras frente a transformadores: el par SSDLite/RT-DETRv2 publicado por los autores permite analizar el compromiso entre precision (RT-DETRv2 mejor en otros paises) y latencia (SSDLite 35 ms frente a 176 ms en CPU).

## Benchmarks y rendimiento

Evaluacion sobre 1.155 fotos de test de India y 4.602 de los otros cinco paises:

| Metrica | SSDLite | RT-DETRv2 |
|---|---|---|
| India, mAP@0.5 | 0,208 (0,175-0,260) | 0,179 (0,162-0,204) |
| India, mAP@0.5:0.95 | 0,076 | 0,073 |
| India, AP@0.5 baches | 0,175 | 0,230 |
| India, AP@0.5 grieta de cocodrilo | 0,488 | 0,353 |
| India, AP@0.5 grieta longitudinal | 0,089 | 0,119 |
| Otros paises, mAP@0.5 | 0,297 (0,279-0,313) | 0,427 (0,409-0,446) |
| Otros paises, mAP@0.5:0.95 | 0,120 | 0,211 |
| Tiempo CPU por foto con ONNX, p95 | 35 ms | 176 ms |

Los intervalos entre parentesis corresponden al rango donde cae el 95 % de las puntuaciones al remuestrear las fotos de test. En India ambos modelos no se distinguen con seguridad; la clase grieta transversal solo tiene 13 instancias en el test indio y su resultado no es informativo.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en inferencia fp32; el entrenamiento completo cupo en 4 GB (RTX 3050 Ti de portatil, fp16, batch 32).
- GPU recomendadas: cualquier GPU consumer moderna sirve para inferencia; el entrenamiento de referencia se hizo en una RTX 3050 Ti. No se requieren A100 ni H100.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con 4 GB o mas, e incluso en CPU.
- Opciones de despliegue: PyTorch con safetensors (codigo propio del repositorio), ONNX Runtime (CPU o navegador), y exportacion a otros runtimes compatibles con ONNX. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un detector de vision.
- Latencia y throughput: 35 ms p95 por imagen en CPU con ONNX; no se publican cifras de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | mAP@0.5 India | mAP@0.5 otros paises | Licencia |
|---|---|---|---|---|---|
| Sadak Suraksha SSDLite | 2,28 M | Imagen 320x320 | 0,208 | 0,297 | CC BY-SA 4.0 |
| Sadak Suraksha RT-DETRv2 | No disponible | No disponible | 0,179 | 0,427 | No disponible |
| SSDLite320 MobileNetV3-Large (torchvision, COCO) | ~3,4 M (referencia) | Imagen 320x320 | No evaluado en RDD2022 | No evaluado en RDD2022 | BSD-3-Clause |

El unico comparable directo con resultados publicados es la variante RT-DETRv2 del mismo proyecto, que gana en precision fuera de India pero es cinco veces mas lenta en CPU. El modelo base de torchvision no esta evaluado sobre RDD2022 en la informacion disponible.

## Limitaciones y advertencias

- Bajo recall en India: con umbral de confianza del 25 %, detecta el 22 % de los danos y el 14 % de los baches; solo el 55 % de sus cajas son correctas.
- Los baches pequenos (menos del 6 % del ancho de la foto) se detectan en un 7 % de los casos.
- Falsos positivos frecuentes con sombras, manchas de humedad, lineas de carril desgastadas y regueros de aceite.
- No ha visto practicamente carreteras mojadas: casi todas las fotos indias son de dias secos y soleados.
- Cobertura geografica limitada: India equivale a Delhi, Gurugram y Haryana vistos desde un coche; faltan zonas de montana, costa y carreteras rurales.
- Etiquetas imperfectas en el dataset: danos claros sin etiquetar y areas agrietadas con varias cajas, lo que penaliza tanto el entrenamiento como la evaluacion.
- Posible fuga entre particiones: se eliminaron casi duplicados, pero no todas las fotos del mismo lugar, por lo que en carreteras realmente nuevas el rendimiento sera algo menor.
- No modela profundidad, trafico ni urgencia de reparacion; la prioridad de reparacion de la demo es una regla heuristica propia.
- Los nombres en hindi de la demo no han sido revisados por un ingeniero.
- Uso previsto exclusivamente educativo y de demostracion: no debe emplearse para inventarios oficiales de carreteras, planes de reparacion, pagos a contratistas, seguros ni avisos a conductores.
- Licencia CC BY-SA 4.0: cualquier trabajo derivado debe compartirse bajo los mismos terminos y acreditar el dataset RDD2022.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ai-journey-india/sadak-suraksha-ssdlite
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/ai-journey-india/sadak-suraksha
- Repositorio del proyecto: https://github.com/bhaveshvinodpatil20/ai-journey/tree/main/04-sadak-suraksha
- Notebook de evaluacion: https://github.com/bhaveshvinodpatil20/ai-journey/blob/main/04-sadak-suraksha/notebooks/03_evaluation.ipynb
- Dataset RDD2022 (DOI): https://doi.org/10.6084/m9.figshare.21431547
- Paper RDD2022 (arXiv): https://arxiv.org/abs/2209.08538
- Modelo comparable RT-DETRv2: https://huggingface.co/ai-journey-india/sadak-suraksha-rtdetr
