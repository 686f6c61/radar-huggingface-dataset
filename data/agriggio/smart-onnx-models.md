# agriggio/smart-onnx-models

## Resumen

`agriggio/smart-onnx-models` es un repositorio de modelos ONNX creado por el desarrollador agriggio para alimentar SMART, un asistente de IA integrado en el editor de fotografia ART (Art Raw Editor). No es un modelo de lenguaje: es una coleccion de modelos de vision y restauracion de imagen empaquetados en formato ONNX para ejecutarse exclusivamente con onnxruntime, sin depender de PyTorch en tiempo de inferencia. El repositorio agrupa tres familias funcionales: segmentacion de imagenes con SAM 2.1 (Meta), inpainting con LaMa y eliminacion de ruido en archivos RAW.

La relevancia practica esta en el empaquetado: convierte modelos de investigacion dispersos (SAM 2.1 en cuatro tamanos, big-lama y varios denoisers para mosaico Bayer, X-Trans y lineal) en artefactos ONNX con interfaces documentadas, listos para integrarse en una aplicacion de escritorio de revelado fotografico. Incluye ademas una variante de LaMa adaptada para el proveedor CoreML de onnxruntime, de modo que pueda acelerarse por GPU en macOS.

El repositorio tiene 2,7 GB, licencia Apache-2.0 declarada en la cabecera (aplicable solo a los ficheros SAM 2.1 y LaMa, segun el propio autor), y los modelos de denoising conservan sus licencias originales GPL-3.0 y MIT. No hay datos de parametros totales, contexto ni idiomas porque no es un modelo generativo de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Varias: SAM 2.1 (Hiera image encoder + prompt encoder/mask decoder), LaMa (inpainting), denoisers CNN/transformer para RAW (TreeNet, greycard) |
| Parametros totales | no disponible (depende del fichero; cuatro tamanos SAM 2.1: tiny, small, base_plus, large) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelos de vision, no de texto) |
| Tipos de cuantizacion | no disponible (los ficheros se distribuyen en ONNX; el autor no documenta variantes cuantizadas) |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | Apache-2.0 para SAM 2.1 y LaMa; GPL-3.0 para denoise-v15/v19/v20 y xtrans-fast/balanced/best; MIT para treenet-light/treenet/treenet-heavy |
| Formato de pesos | ONNX (ejecutable con onnxruntime; proveedor CoreML soportado en LaMa) |

## Arquitectura y entrenamiento

El repositorio no entrena modelos propios: redistribuye y adapta pesos de terceros. SAM 2.1 procede de Meta (Apache-2.0) y se convierte con `tools/export_sam2_onnx.py`, derivado de samexporter. Cada tamano se divide en dos grafos: un encoder que recibe la imagen [1,3,1024,1024] normalizada con media y desviacion estandar de ImageNet y produce tres mapas de caracteristicas (`high_res_feats_0` [1,32,256,256], `high_res_feats_1` [1,64,128,128], `image_embed` [1,256,64,64]), y un decoder que integra el prompt encoder y el mask decoder con salida de mascara unica (`multimask_output=False` y fallback basado en estabilidad). El decoder acepta coordenadas de punto en el espacio 1024x1024, etiquetas (1 primer plano, 0 fondo, 2/3 esquinas de caja), `mask_input` [1,1,256,256] y `has_mask_input`, y devuelve logits `low_res_masks` [1,1,256,256] mas `iou_predictions`. La validacion frente al `SAM2ImagePredictor` de PyTorch reporta IoU de mascara >= 0,99998 sobre secuencias aleatorias de clics con refinamiento, para los cuatro tamanos.

LaMa (big-lama, Apache-2.0) parte de la exportacion ONNX de greycard y se reescriben operadores (`Gather` a `Slice`+`Squeeze`, `Neg` a `Mul`, `ConvTranspose` con `output_padding` a `ConvTranspose`+`Slice`) para que el proveedor CoreML de onnxruntime pueda ejecutarlo en GPU. La diferencia maxima respecto al original es de aproximadamente 1e-5 y funciona en todos los proveedores. Los denoisers son copias sin modificar: greycard para mosaico Bayer y X-Trans (GPL-3.0) y RawForge TreeNet para imagenes lineales desmosaicadas (MIT). No se documentan tokens de entrenamiento ni procesos de RLHF/DPO, al no ser modelos de lenguaje.

## Capacidades

- Segmentacion de imagenes interactiva con SAM 2.1 en cuatro tamanos, mediante clics de punto o cajas, con refinamiento iterativo realimentando `low_res_masks` como `mask_input`.
- Prediccion de calidad de mascara mediante `iou_predictions`, util para descartar segmentaciones poco fiables.
- Inpainting y healing de imagen con LaMa, recibiendo imagen y mascara de dimensiones multiplos de 8.
- Eliminacion de ruido en archivos RAW: tres denoisers para mosaico Bayer, tres para mosaico X-Trans y tres para imagenes lineales desmosaicadas, en variantes small, medium y large.
- Ejecucion sin PyTorch: solo onnxruntime, lo que simplifica el despliegue en aplicaciones de escritorio.
- Aceleracion por GPU en macOS mediante el proveedor CoreML de onnxruntime (LaMa adaptado; SAM 2.1 exportado a ONNX estandar).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: no es un modelo de lenguaje.

## Casos de uso

- Mascaras de ajuste en revelado RAW: el editor ART usa SAM 2.1 para que el fotografo seleccione un sujeto con uno o varios clics y obtenga una mascara precisa; el encoder se ejecuta una vez por imagen y el decoder se reutiliza para refinar, lo que abarata la interaccion.
- Eliminacion de objetos no deseados (healing): LaMa rellena la region enmascarada con contenido coherente, integrado en el flujo de retoque de ART sin salir de la aplicacion.
- Reduccion de ruido en fotografia nocturna o de alto ISO: los denoisers Bayer y X-Trans procesan el mosaico antes del revelado, con tres niveles de calidad para equilibrar tiempo y resultado.
- Procesado por lotes en catalogos fotograficos: al ejecutarse con onnxruntime, se puede automatizar la generacion de mascaras o la limpieza de ruido sobre cientos de imagenes en un pipeline de escritorio o servidor sin dependencias de PyTorch.
- Integracion en herramientas de edicion propias: los grafos ONNX tienen interfaces documentadas (nombres y formas de tensores), lo que permite incorporarlos en otra aplicacion de vision por computador que necesite segmentacion o inpainting.
- Prototipado rapido de segmentacion: SAM 2.1 tiny y small ofrecen un punto de entrada ligero para experimentar con segmentacion promptable en un portatil, mientras que base_plus y large cubren casos de mayor calidad.
- Despliegue en macOS con aceleracion GPU: la variante CoreML de LaMa permite inpainting acelerado por hardware en equipos Apple sin cambiar el codigo de inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato cuantitativo es la equivalencia funcional declarada por el autor: IoU de mascara >= 0,99998 frente al `SAM2ImagePredictor` de PyTorch en SAM 2.1 (con refinamiento, cuatro tamanos) y diferencia maxima de aproximadamente 1e-5 en LaMa respecto al original.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; depende del fichero y del proveedor de ejecucion. SAM 2.1 large es el mas pesado del repositorio (el conjunto completo ocupa 2,7 GB).
- GPU recomendadas: no documentadas por el autor. En macOS se puede usar el proveedor CoreML de onnxruntime; en otras plataformas, los proveedores CUDA, DirectML o CPU de onnxruntime.
- Cabe en GPU consumer: previsiblemente si para los tamanos tiny y small de SAM 2.1 y para LaMa, aunque el autor no publica cifras de memoria; los tamanos base_plus y large requieren mas recursos.
- Opciones de despliegue: onnxruntime (unico runtime soportado y documentado), con proveedores CPU, CUDA, CoreML y otros; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a estos modelos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| agriggio/smart-onnx-models (SAM 2.1) | Segmentacion promptable en ONNX | Cuatro tamanos (tiny a large), cifras no disponibles | no aplica | Apache-2.0 | Hugging Face, 2,7 GB |
| SAM 2.1 original (Meta) | Segmentacion promptable en PyTorch | Mismos pesos que la version ONNX | no aplica | Apache-2.0 | GitHub facebookresearch/sam2 |
| big-lama original (advimman) | Inpainting | no disponible | no aplica | Apache-2.0 | GitHub advimman/lama |
| greycard-denoise (jessolmstead) | Denoising RAW Bayer/X-Trans | no disponible | no aplica | GPL-3.0 | Hugging Face |

La comparativa relevante es de empaquetado mas que de rendimiento: este repositorio ofrece los mismos pesos que los originales, pero en ONNX y con interfaces fijas, lo que elimina la dependencia de PyTorch. No hay datos de benchmarks que permitan comparar calidad frente a alternativas.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona, no soporta tool calling ni agentes; cualquier uso en ese sentido es inadecuado.
- La licencia Apache-2.0 de la cabecera solo cubre los ficheros SAM 2.1 y LaMa; los denoisers Bayer y X-Trans son GPL-3.0 y los TreeNet son MIT. El uso comercial debe respetar la licencia de cada fichero, y la GPL-3.0 impone obligaciones de copyleft.
- Los denoisers son copias sin modificar de terceros; el autor no garantiza su mantenimiento ni su actualizacion.
- SAM 2.1 esta limitado a la resolucion de entrada 1024x1024 (la imagen se estira) y a la salida de mascara unica; no se expone la salida multimascara del modelo original.
- LaMa exige dimensiones de imagen multiplos de 8; en CoreML hay que fijar tamanos por sesion con overrides de dimension `8*hk` y `8*wk`.
- Riesgo de segmentaciones erroneas en escenas ambiguas o de bajo contraste; el propio modelo devuelve `iou_predictions` para estimar la calidad, pero no se documentan umbrales recomendados.
- No se documentan sesgos, idiomas ni rendimiento en produccion; al ser modelos de vision, los sesgos relevantes serian los de los datasets originales de SAM 2.1, LaMa y los denoisers, no descritos aqui.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que sugiere poca validacion externa.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/agriggio/smart-onnx-models
- SMART (asistente de IA para ART): https://github.com/artraweditor/SMART
- ART (Art Raw Editor): https://artraweditor.github.io/
- onnxruntime: https://onnxruntime.ai/
- SAM 2.1 (Meta): https://github.com/facebookresearch/sam2
- samexporter: https://github.com/vietanhdev/samexporter
- LaMa: https://github.com/advimman/lama
- Exportacion ONNX de LaMa de greycard: https://huggingface.co/jessolmstead/greycard-lama
- Denoisers greycard: https://huggingface.co/jessolmstead/greycard-denoise
- RawForge TreeNet empaquetados: https://huggingface.co/AyedaOk/rawlab-models
