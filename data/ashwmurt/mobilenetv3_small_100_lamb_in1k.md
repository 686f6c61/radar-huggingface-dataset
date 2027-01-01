# ashwmurt/mobilenetv3_small_100_lamb_in1k

## Resumen

`ashwmurt/mobilenetv3_small_100_lamb_in1k` es un clasificador de imagenes y backbone de proposito general basado en MobileNetV3-Small (variante 100, factor de expansion de canales 1,0), entrenado sobre ImageNet-1k con el optimizador LAMB. Lo publica el usuario `ashwmurt` como receta independiente compatible con Qualcomm AI Hub Models, de modo que puede compilarse, perfilbarse y evaluarse en dispositivos Snapdragon reales mediante Qualcomm AI Hub Workbench.

El modelo parte de la implementacion de referencia `timm/mobilenetv3_small_100.lamb_in1k` y mantiene la tarea de `image-classification`. Su interes practico esta en que sirve como punto de partida ligero para despliegue en movil y edge: puede exportarse a TensorFlow Lite, ONNX Runtime o Qualcomm AI Engine Direct desde una CLI unica, y tambien reutilizarse como columna vertebral congelable en modelos de vision mas complejos.

No es un modelo generativo ni multimodal: es una red convolucional de clasificacion de imagenes con 1000 clases de ImageNet-1k y pesos en formato PyTorch. No se ha publicado informacion sobre discriminacion de sesgos, idiomas aplicables ni resultados de benchmark en esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MobileNetV3-Small (CNN convolucional con bloques depthwise separable y SE, factor de expansion 1,0) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada; exportable a TensorFlow Lite, ONNX Runtime y Qualcomm AI Engine Direct |
| Idiomas soportados | no disponible (la salida es de 1000 clases de ImageNet-1k, no texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch (libreria `pytorch`; exportable a TFLite/ONNX/QNN) |

## Arquitectura y entrenamiento

La arquitectura corresponde a MobileNetV3-Small-100, tal como se describe en el articulo "Searching for MobileNetV3" (arXiv:1905.02244). Es una red convolucional compuesta por bloques separables en profundidad con modulos de atencion estilo squeeze-excitation, y con una cabeza de clasificacion que produce logits sobre las 1000 clases de ImageNet-1k. El sufijo `100` indica el factor de anchura (1,0), no el numero de clases.

El entrenamiento se realizo sobre ImageNet-1k utilizando el optimizador LAMB, que es un optimizador de paso adaptativo a escala de capa disenado para lotes grandes. El modelo publica la receta de exportacion y evaluacion, pero no detalla el numero de tokens, el numero de epochs ni si emplea tecnicas de regularizacion adicionales (mixing, etiquetado suave, recorte, etc.). Tampoco se reporta un proceso de ajuste alineado tipo RLHF o DPO, que no aplica a un clasificador de imagenes.

## Capacidades

- Clasificacion de imagenes en las 1000 clases de ImageNet-1k en una sola pasada.
- Extraccion de caracteristicas intermedias como backbone de proposito general para modelos de vision de mayor complejidad.
- Prediccion de logits y probabilidades por clase para tareas de etiquetado de imagen.
- Compatible con exportacion a formatos edge (TensorFlow Lite, ONNX Runtime, Qualcomm AI Engine Direct) mediante la CLI de Qualcomm AI Hub Models.
- Integracion con Qualcomm AI Hub Workbench para compilacion, perfilado y evaluacion en dispositivo Snapdragon alojado en la nube.
- No dispone de tool calling, function calling, soporte de agentes, razonamiento multi-paso, ni generacion de texto.
- No dispone de capacidades multilingues ni de vision multimodal (no procesa texto ni audio).

## Casos de uso

- **Clasificacion de imagenes en aplicaciones moviles Android:** el modelo puede exportarse a TensorFlow Lite o QNN y ejecutarse en dispositivo con inferencia de bajo coste, usando la CLI `qai-hub-models export` para generar el paquete de despliegue.
- **Preetiquetado y filtrado de grandes colecciones de imagenes:** al ser un clasificador de 1000 clases, permite etiquetar lotes y reducir el trabajo manual antes de revision humana, aprovechando su bajo coste computacional.
- **Backbone para modelos especializados en edge:** sirve como base congelada o parcialmente ajustada para cabezas de deteccion, segmentacion o reconocimiento de atributos; las caracteristicas intermedias son utiles para tareas con pocos datos.
- **Verificacion end-to-end de pipelines de compilacion:** la receta esta disenada para ser registrada con `qai-hub-models register`, instalada con `install` y ejecutada con `demo` o `export`, por lo que se puede usar como caso de prueba para validar el flujo completo de despliegue edge.
- **Evaluacion comparativa de cuantizacion:** al ser un modelo pequeno de ImageNet, resulta idoneo para medir perdida de precision tras cuantizar a 8 bits o menores y comparar baselines en dispositivos moviles.
- **Sistemas de monitorizacion y control de calidad industrial con camara:** el modelo puede clasificar categorias visuales en tiempo real en dispositivos de baja potencia que no ejecutan modelos de vision generativos.
- **Aplicaciones de accesibilidad en dispositivo:** clasificacion basica de escenas o tipos de objetos combinada con voz del sistema en un telefono, sin enviar imagenes a la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Por el tipo de arquitectura (MobileNetV3-Small-100) el modelo es de tamano compacto y cabe en memoria de GPU de 4 GB o menos, incluso con margen para procesamiento por lotes.
- GPU recomendadas: no se especifican en la ficha del modelo. Al tratarse de un modelo de vision ligero, cualquier GPU moderna es suficiente; el caso de uso principal es, sin embargo, CPU de movil y NPU Snapdragon, no GPU de servidor.
- Cabe en GPU consumer: si, por la naturaleza compacta de MobileNetV3-Small; no obstante, no se dan cifras concretas en la informacion disponible.
- Opciones de despliegue: `qai-hub-models` CLI con `register`, `install`, `demo` y `export`; exportacion a TensorFlow Lite, ONNX Runtime y Qualcomm AI Engine Direct; ejecucion en Snapdragon mediante Qualcomm AI Hub Workbench. No se menciona soporte para vLLM, llama.cpp u Ollama, que no aplican a un clasificador de vision.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ashwmurt/mobilenetv3_small_100_lamb_in1k | MobileNetV3-Small-100 (CNN) | no disponible | no aplica | Apache-2.0 | Hugging Face, receta para AI Hub Models |
| timm/mobilenetv3_small_100.lamb_in1k | MobileNetV3-Small-100 (CNN) | no disponible | no aplica | Apache-2.0 | Hugging Face, libreria timm |
| Otras variantes MobileNetV3 (Small/ Large) | CNN | no disponible | no aplica | Apache-2.0 | Hugging Face, timm |

La primera fila es la receta derivada y compatible con Qualcomm AI Hub Models; la segunda es la implementacion fuente de la que parte. La tercera agrupa las variantes restantes de la familia MobileNetV3, sin datos concretos de parametros ni benchmarks disponibles en esta informacion.

## Limitaciones y advertencias

- **Sesgos:** no se proporciona informacion sobre evaluacion de sesgos demograficos o de dominios fuera de ImageNet-1k; como cualquier clasificador entrenado en ImageNet, hereda las distribuciones y sesgos del conjunto de datos.
- **Riesgo de alucinacion:** no aplica en el sentido generativo, pero si existe riesgo de asignar una clase incorrecta con alta confianza cuando la imagen pertenece a una categoria fuera del conjunto de las 1000 clases cubiertas.
- **Limitaciones de dominio:** el modelo esta entrenado exclusivamente para las 1000 clases de ImageNet-1k; no reconoce categorias fuera de ese vocabulario ni devuelve bounding boxes ni mascaras.
- **Idiomas:** no aplica porque la salida no es texto; no se dispone de informacion sobre el etiquetado multilingue.
- **Restricciones de licencia:** la ficha indica Apache-2.0, lo que permite uso comercial sujeto a los terminos de la licencia Apache 2.0; conviene revisar tambien las condiciones del modelo fuente `timm/mobilenetv3_small_100.lamb_in1k`.
- **Uso en produccion:** la receta requiere la instalacion de `qai-hub-models` y, para evaluacion en dispositivo, una cuenta y token de Qualcomm AI Hub; el modelo publicado no incluye pesos en formatos TFLite u ONNX pregenerados, por lo que el export debe ejecutarse desde la CLI.
- **Calidad de la publicacion:** el repositorio se creo el 2026-12-31 y no presenta descargas ni likes al momento de la consulta, por lo que su mantenimiento y validacion externa no estan confirmados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ashwmurt/mobilenetv3_small_100_lamb_in1k
- Implementacion fuente (timm): https://huggingface.co/timm/mobilenetv3_small_100.lamb_in1k
- Articulo "Searching for MobileNetV3": https://arxiv.org/abs/1905.02244
- Qualcomm AI Hub Models (repositorio): https://github.com/quic/ai-hub-models
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Documentacion de Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com/docs/
- Comunidad de Slack de Qualcomm AI Hub: https://aihub.qualcomm.com/community/slack
