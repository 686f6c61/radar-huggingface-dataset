# mobilint/hrnet_w18_small_gluon_in1k

## Resumen

`mobilint/hrnet_w18_small_gluon_in1k` es una publicacion de Mobilint del modelo de clasificacion de imagenes HRNet-W18-Small, originalmente entrenado y distribuido por el proyecto `timm` (PyTorch Image Models) de Hugging Face sobre el conjunto de datos ImageNet-1k. No es un modelo generativo ni un LLM: es una red convolucional de vision para clasificacion en 1000 clases, empaquetada en formato ONNX/MXQ para su despliegue en el runtime `mobilint` y en el acelerador `aries-rb`.

La arquitectura HRNet (High-Resolution Network) mantiene ramas paralelas de alta resolucion a lo largo de toda la red, con intercambios de informacion entre ramas, lo que la hace especialmente adecuada para tareas que requieren localizacion precisa. La variante `w18_small` reduce el ancho de los canales respecto a la HRNet-W18 estandar, lo que da un modelo compacto (del orden de 13-14 millones de parametros, segun la implementacion de timm) pensado para inferencia de bajo coste.

Su relevancia es practica: proporciona un checkpoint verificado con metricas reproducibles de accuracy top-1 (0,73576 sobre las 50.000 imagenes de validacion de ImageNet) y una huella de 16.498.127 bytes, lo que lo convierte en una opcion ligera y con licencia Apache-2.0 para clasificacion de imagenes en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | HRNet (High-Resolution Network), variante W18-Small, red convolucional |
| Parametros totales | No disponible en la informacion proporcionada (del orden de 13-14 M segun timm) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de vision, no de texto) |
| Tipos de cuantizacion | No disponible; el artefacto se distribuye como MXQv7 (formato compilado de Mobilint) |
| Idiomas soportados | No disponible (modelo de vision, sin componente linguistico) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX / MXQv7 (16498127 bytes, SHA-256 `f347207c02563cb72f719df3e496f6a619a928a8dc6dc61d4883f96c89353f92`) |

## Arquitectura y entrenamiento

HRNet es una red convolucional que, a diferencia de las arquitecturas clasicas que reducen progresivamente la resolucion, mantiene varias ramas paralelas a distintas resoluciones y las fusiona de forma repetida. El resultado es una representacion de alta resolucion preservada hasta las capas finales, lo que mejora la precision en tareas de localizacion y segmentacion. La variante `w18_small` de timm reduce el numero de canales de las etapas iniciales y del bloque de fusión, dando un modelo mas ligero que el HRNet-W18 completo.

El entrenamiento se realizo sobre ImageNet-1k, con 1.000 clases y 50.000 imagenes de validacion. El origen del checkpoint es el modelo `timm/hrnet_w18_small.gluon_in1k`, entrenado con la receta de timm y pesos inicializados desde Gluon (MXNet). No se dispone de informacion detallada sobre el numero exacto de epocas, composicion del dataset mas alla de ImageNet-1k ni sobre tecnicas de aumento o regularizacion empleadas. No hay RLHF ni DPO, al no tratarse de un modelo de lenguaje.

La innovacion tecnica destacable es el propio empaquetado de Mobilint: el checkpoint se compila a MXQv7 y se evalua con su toolchain (release check 1.5.1, run `20261205T111608Z-745deae2`, toolchain `2ce0bc8a4676`), con modos de ejecucion soportados `single`, `multi`, `global4` y `global8`.

## Capacidades

- Clasificacion de imagenes en 1.000 clases de ImageNet-1k.
- Extraccion de caracteristicas visuales de alta resolucion (util para tareas derivadas como deteccion o segmentacion con cabezales adicionales).
- Inferencia en el runtime `mobilint` y en el acelerador `aries-rb`, con modos de ejecucion `single`, `multi`, `global4` y `global8`.
- No soporta generacion de texto, razonamiento, codigo, matematicas ni tool calling.
- No dispone de capacidades multilingues ni de modo de razonamiento.
- Retencion de accuracy top-1 del 99,5266 % respecto al modelo de referencia tras la compilacion.

## Casos de uso

- Clasificacion de imagenes en produccion: el modelo alcanza un 73,576 % de accuracy top-1 en ImageNet-1k con un artefacto de ~16,5 MB, adecuado para etiquetar imagenes en pipelines de bajo coste.
- Filtrado y moderacion de contenido visual: clasificar imagenes entrantes en categorias predefinidas antes de un analisis mas profundo, aprovechando su baja huella de memoria.
- Organizacion automatica de bibliotecas de imagenes: etiquetado masivo de fotos o catalogo de productos en 1.000 categorias para busqueda y recomendacion.
- Preprocesado para sistemas de vision mayores: usar las caracteristicas de alta resolucion de HRNet como backbone congelado para tareas de deteccion o segmentacion con cabezales especificos.
- Inferencia en el borde con el acelerador `aries-rb`: despliegue en dispositivos con el runtime `mobilint` y los modos `single`/`multi`/`global4`/`global8` para clasificacion local sin conexion.
- Control de calidad industrial: clasificacion de piezas o productos en linea de produccion, donde un modelo de 16 MB y baja latencia permite inferencia en tiempo real.
- Verificacion de pipelines de compilacion: el artefacto incluye metricas reproducibles y hashes SHA-256, por lo que sirve como caso de prueba para validar el toolchain de Mobilint.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Dataset | ImageNet (50.000 muestras de validacion) |
| Accuracy top-1 | 0,73576 (73,576 %) |
| Protocolo | `imagenet/imagenet-top1@1` |
| Retencion top-1 tras compilacion | 99,5266 % |
| Release check | 1.5.1, run `20261205T111608Z-745deae2` |
| Toolchain | `2ce0bc8a4676` |

No se han publicado resultados de benchmarks adicionales (top-5, throughput, latencia) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con un artefacto de 16,5 MB y ~13-14 M de parametros, la inferencia cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no se especifican; el modelo esta pensado para el acelerador `aries-rb` de Mobilint y para GPUs convencionales via ONNX.
- Cabe en GPU consumer: si, con un consumo de memoria muy bajo (del orden de cientos de MB incluyendo activaciones, aunque no se proporciona cifra exacta).
- Opciones de despliegue: runtime `mobilint` (formato MXQv7), ONNX Runtime; no se indica soporte de vLLM, llama.cpp, Ollama ni TGI (no aplica a un modelo de vision).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Accuracy top-1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mobilint/hrnet_w18_small_gluon_in1k | No disponible (~13-14 M segun timm) | No aplica | 73,576 % (ImageNet) | Apache-2.0 | Hugging Face, ONNX/MXQv7 |
| timm/hrnet_w18_small.gluon_in1k | No disponible (~13-14 M segun timm) | No aplica | No disponible en la informacion | Apache-2.0 | Hugging Face, PyTorch |
| ResNet-18 (referencia de tamano similar) | ~11,7 M | No aplica | No disponible en la informacion | Apache-2.0 / BSD | Ampliamente disponible |
| MobileNetV3-Small (referencia compacta) | ~2,5 M | No aplica | No disponible en la informacion | Apache-2.0 | Ampliamente disponible |

Los datos de los modelos comparables no se han extraido de la informacion proporcionada; se indican como referencia de categoria y deben verificarse en sus respectivas fichas.

## Limitaciones y advertencias

- Modelo de vision: no procesa texto, no tiene contexto ni capacidades de generacion; no debe evaluarse con criterios de LLM.
- Sesgos conocidos: al entrenarse sobre ImageNet-1k, hereda los sesgos de clases y distribucion de ese dataset; no se documentan analisis de sesgo en la informacion disponible.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero si existe riesgo de clasificacion erronea en imagenes fuera de la distribucion de ImageNet.
- Limitaciones de idioma: no aplica (sin componente linguistico).
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribucion y conservacion del aviso de licencia; la model card advierte de que la licencia upstream de timm sigue siendo aplicable y la publicacion no concede derechos adicionales.
- Caveat de produccion: el formato MXQv7 esta ligado al runtime `mobilint`; para otros entornos sera necesario usar la version ONNX o el checkpoint original de timm.
- No se registraron terminos de dataset en el onboarding; el uso de ImageNet-1k puede estar sujeto a condiciones adicionales no documentadas aqui.
- El modelo se publico con 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/hrnet_w18_small_gluon_in1k
- Modelo upstream (timm): https://huggingface.co/timm/hrnet_w18_small.gluon_in1k/blob/4e9b9a3974e2927bd0c99b8b2a8ba64bb8dca88e/README.md
- Repositorio timm: https://github.com/huggingface/pytorch-image-models
- Licencia timm: https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del modelo en mblt-model-arxiv: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/hrnet_w18_small_gluon_in1k
