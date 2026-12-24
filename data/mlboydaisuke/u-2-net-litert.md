# mlboydaisuke/U-2-Net-LiteRT

## Resumen

U-2-Net-LiteRT es una conversion a formato LiteRT (`.tflite`) del modelo U²-Net, una red convolucional de estructura U anidada ("U-net de U-nets") desarrollada originalmente por xuebinqin para segmentacion de objetos salientes y eliminacion de fondos. Esta version, publicada por el usuario mlboydaisuke, traduce los pesos oficiales de U²-Net a un grafo TFLite cuantizado en FP16 (88 MB) que se ejecuta integramente en la GPU del dispositivo mediante el acelerador CompiledModel de LiteRT (ML Drift), sin fallback a CPU ni operaciones Flex.

El modelo resuelve un problema concreto en el borde: la generacion de mascaras de saliencia y el recorte de sujetos en Android sin depender de la nube. La relevancia de esta ficha es practica: permite ejecutar segmentacion de imagen en dispositivos moviles con una fidelidad verificada (correlacion de 1.0 frente a la referencia en FP32, aproximadamente 0.9999 en la build FP16) y un unico fichero de 88 MB.

No es un modelo de lenguaje ni un transformer: es una CNN pura de 44 millones de parametros que recibe una imagen RGB de 320x320 y devuelve una mascara de saliencia de un canal en el rango [0, 1].

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U²-Net (CNN pura con estructura U anidada, "U-net de U-nets") |
| Parametros totales | 44 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada fija de 320x320) |
| Tipos de cuantizacion | FP16 (float16); archivo `u2net_fp16.tflite` de 88 MB |
| Idiomas soportados | no disponible (modelo de vision, sin componente textual) |
| Licencia | Apache-2.0 |
| Formato de pesos | LiteRT / TFLite (`.tflite`); repo de 0.1 GB |

## Arquitectura y entrenamiento

U²-Net es una red totalmente convolucional con dos niveles de estructura U: un encoder-decoder externo del que penden bloques residuales RSU (ReSidual U-blocks) internos, cada uno con su propia miniatura de encoder-decoder. La salida es una cabecera de fusion que combina las predicciones de cada etapa del decoder en una unica mascara de saliencia con activacion sigmoide. En esta conversion se mantiene la arquitectura completa (44M parametros) sin cambios estructurales.

Los detalles de entrenamiento del modelo base (composicion del dataset, numero de etapas, funcion de perdida detallada) no se incluyen en la informacion proporcionada; la model card remite al repositorio original de xuebinqin/U-2-Net. La unica innovacion tecnica documentada aqui es de despliegue: la conversion se realizo con `litert-torch` sin reescrituras personalizadas (al ser una CNN pura), seguida de cuantizacion float16 con `ai-edge-quantizer`. Se verifico que todas las operaciones son nativas de GPU, con correlacion de salida de 1.0 frente a la referencia PyTorch FP32 y de aproximadamente 0.9999 en la build FP16. El modelo se ha ejecutado en un Pixel 8a (Tensor G3, GPU Mali).

## Capacidades

- Segmentacion de objetos salientes: predice una mascara de saliencia de un canal para el sujeto principal de la imagen.
- Eliminacion de fondos: la mascara se reescala al tamano original y se usa como canal alfa de primer plano, lo que permite剪纸/composicion sobre transparencia.
- Ejecucion integra en GPU del dispositivo mediante LiteRT CompiledModel (ML Drift), sin fallback a CPU.
- Compatible con Android mediante la API `CompiledModel`, con entradas y salidas en buffers float.
- No soporta generacion de texto, razonamiento, codigo, tool calling, agentes ni capacidades multimodales mas alla de la segmentacion de imagen.
- Sin soporte de diezma/idiomas: no aplica.
- No dispone de modo de razonamiento (etiquetas think) ni de componentes de audio o video.

## Casos de uso

- Eliminacion de fondos en aplicaciones Android: el desarrollador carga `u2net_fp16.tflite` con `CompiledModel.create(... Accelerator.GPU)`, ejecuta la inferencia sobre una imagen reescalada a 320x320 y aplica la mascara resultante como canal alfa. El modelo cabes en un dispositivo movil de gama media-alta y no requiere conectividad.
- Recorte de sujetos en tiempo real con la camara: la muestra oficial de google-ai-edge/litert-samples combina captura de camara en vivo y galeria; el modelo procesa un fotograma RGB de 320x320 en GPU, adecuado para un flujo de previsualizacion.
- Edicion fotografica local en apps de galeria: permite separar sujeto y fondo sin enviar imgagenes a servidores, lo que ayuda a cumplir requisitos de privacidad y reducir costes de inferencia en la nube.
- Aplicaciones de e-commerce: generacion automatica de imagenes de producto con fondo transparente para catalogos, procesando lotes de fotos en el propio dispositivo del operador.
- Herramientas de accesibilidad: creacion de recortes y composiciones para personas con baja vision o para generar miniaturas limpias de sujetos en aplicaciones moviles.
- Preprocesado para otros modelos en el dispositivo: una mascara de saliencia generada localmente puede recortar la region de interes antes de pasar la imagen a un modelo de clasificacion o reconocimiento en el mismo telefono.
- Filtros y efectos creativos en camara: usar la mascara para aplicar desenfoques selectivos, cambios de fondo sintetico o enfoque automatico en el sujeto sin recurrir a procesadores externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta verificaciones de fidelidad tras la conversion: correlacion de salida de 1.0 frente a la referencia PyTorch en FP32 y aproximadamente 0.9999 en la build FP16, ademas de ejecucion confirmada en GPU de un Pixel 8a (Tensor G3). No se proporcionan metricas de calidad de segmentacion (IoU, DICE, S-measure) ni latencia o throughput medidos.

## Requisitos de hardware

- Tamanio del artefacto: un unico fichero `u2net_fp16.tflite` de 88 MB con pesos en float16.
- Memoria estimada: no disponible de forma explicita; el modelo esta pensado para ejecutarse en GPU movil, y la model card confirma su funcionamiento en Pixel 8a (Tensor G3, Mali).
- Aceleracion: requiere un backend LiteRT CompiledModel con acelerador GPU (ML Drift) y operaciones todas nativas de GPU, sin Flex ops.
- GPU de escritorio: no se documenta soporte ni recomendaciones para NVIDIA (A100, H100, RTX 4090) ni para AMD; el perfil objetivo es Android/litert.
- Opciones de despliegue: LiteRT CompiledModel en Android (Kotlin) y, de forma implicita, cualquier runtime TFLite/LiteRT compatible; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Ejemplo de integracion: disponible en el repositorio google-ai-edge/litert-samples.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| U-2-Net-LiteRT (este) | 44M | 320x320 RGB | LiteRT / TFLite FP16 | Apache-2.0 | Hugging Face (repo 0.1 GB) |
| U²-Net original (xuebinqin/U-2-Net) | 44M | 320x320 RGB | PyTorch (`.pth`) | Apache-2.0 | GitHub / modelo base |
| Otras conversiones de U²-Net a TFLite u ONNX (p. ej. segmentaciones de terceros) | 44M (tipicamente) | 320x320 RGB | TFLite / ONNX | variable | no verificado en esta informacion |

La comparativa se limita a la familia U²-Net porque no se han proporcionado datos de modelos alternativos de segmentacion saliente (como IS-Net o modelos de matting basados en transformer). En particular, la version de este repositorio se diferencia por su cuantizacion FP16 y por estar verificada para ejecucion integra en GPU LiteRT sin reescrituras personalizadas.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no tiene capacidades de texto, razonamiento, tool calling ni agentes; cualquier expectativa en ese sentido es inaplicable.
- La entrada esta fijada a 320x320 RGB con preprocesado especifico (redimensionado, division por el maximo por imagen y normalizacion ImageNet con mean [0.485, 0.456, 0.406] y std [0.229, 0.224, 0.225]); no respetar ese preprocesado degrada la mascara.
- El orden de tensor es NCHW, poco habitual en entornos TFLite; conviene validar el layout al integrarlo.
- La mascara de salida es de 320x320 y debe reescalarse al tamano original, lo que puede introducir artefactos en bordes finos o en imagenes de alta resolucion.
- Riesgo de alucinacion: en segmentacion, esto se traduce en mascaras incorrectas en escenas con multiples objetos, fondos complejos o sujetos de bajo contraste; no hay metricas publicadas que acoten ese error.
- Sesgos conocidos: no se documenta evaluacion de sesgo ni cobertura por tipo de imagen; el modelo hereda las limitaciones del U²-Net original y de su dataset de entrenamiento, no descrito en esta ficha.
- Licencia Apache-2.0: permite uso comercial con atribucion a los autores originales de U²-Net; esta conversion no anade restricciones propias segun la model card.
- La build documentada es FP16; no se describe una version FP32 en el repositorio, por lo que la precision maxima verificable es la de la build cuantizada.
- Dependencia de la API LiteRT `CompiledModel` con acelerador GPU: en dispositivos sin GPU compatible o con controladores problematicos el modelo puede no ejecutarse, ya que no hay fallback a CPU documentado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/mlboydaisuke/U-2-Net-LiteRT
- Modelo base (U²-Net original): https://huggingface.co/xuebinqin/U-2-Net
- Codigo y licencia de U²-Net: https://github.com/xuebinqin/U-2-Net y https://github.com/xuebinqin/U-2-Net/blob/master/LICENSE
- LiteRT (Google AI Edge): https://ai.google.dev/edge/litert
- litert-torch: https://github.com/google-ai-edge/ai-edge-torch
- Muestra de Android (camara + galeria): https://github.com/google-ai-edge/litert-samples
- Solicitudes de modelos on-device: https://github.com/john-rocky/on-device-requests
