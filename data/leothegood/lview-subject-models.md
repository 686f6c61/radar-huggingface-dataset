# LeoTheGood/lview-subject-models

## Resumen

`LeoTheGood/lview-subject-models` es una coleccion de modelos ONNX pensada para ejecutarse directamente en el navegador mediante `onnxruntime-web`, con aceleracion WebGPU o WebAssembly. El repositorio agrupa tareas de vision por computador orientadas a edicion de imagen en cliente: eliminacion de fondo y segmentacion de objeto saliente (BiRefNet lite, BiRefNet lite 2K e ISNet), segmentacion interactiva por clic (SlimSAM), inpainting (LaMa), estimacion de profundidad (Depth Anything V2 Small), superresolucion x4 (Real-ESRGAN) y colorizacion (siggraph17).

El problema que resuelve es la ausencia de una bateria coherente de modelos de vision ligeros, exportados y verificados para ejecucion local en el navegador, sin backend Python. Cada archivo ONNX ha sido exportado o adaptado con comprobaciones de diferencias numericas frente al modelo original en PyTorch y con hashes SHA-256 documentados, lo que permite un despliegue reproducible en aplicaciones web.

Es relevante porque evita subir imagenes a un servidor: todo el procesado ocurre en el dispositivo del usuario. El repositorio ocupa 1,1 GB en total y los modelos individuales van desde 4,9 MB (Real-ESRGAN) hasta 245 MB (BiRefNet lite 2K), con variantes fp16 que reducen aproximadamente a la mitad el peso. No es un modelo de lenguaje ni tiene contexto, parametros activos ni capacidades conversacionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multiples arquitecturas de vision: BiRefNet (segmentacion con convoluciones deformables), ISNet/DIS, SlimSAM (variante destilada de Segment Anything), LaMa (inpainting), Depth Anything V2 Small (estimacion de profundidad), Real-ESRGAN (superresolucion), siggraph17 (colorizacion) |
| Parametros totales | no disponible (no se declara el numero de parametros por modelo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelos de vision sin ventana de contexto textual) |
| Tipos de cuantizacion | fp32 por defecto; variantes fp16 para BiRefNet lite, BiRefNet lite 2K e ISNet; pesos mayoritariamente en 8 bits en `lama-fill.onnx`, `depth-anything-small.onnx` y `siggraph17-color.onnx`; pesos mayoritariamente en 16 bits en `real-esrgan-general.onnx` |
| Idiomas soportados | no disponibles (no aplica) |
| Licencia | MIT, Apache-2.0, BSD-2-Clause y BSD-3-Clause segun el archivo (etiqueta agregada `mit-apache-2.0-and-bsd`) |
| Formato de pesos | ONNX |
| Tamano del repositorio | 1,1 GB |
| Libreria | onnx |
| Pipeline | image-segmentation |
| Resolucion de entrada | 1024x1024 (BiRefNet lite, ISNet), 2560x1440 (BiRefNet lite 2K), variable en el resto |
| Salida | logits por pixel en segmentacion (aplicar sigmoid), imagenes en inpainting, superresolucion, profundidad y colorizacion |

## Arquitectura y entrenamiento

El repositorio no entrena modelos propios: recopila, exporta y adapta pesos de terceros. BiRefNet (Zheng Peng et al.) es una red de segmentacion de objeto saliente que emplea convoluciones deformables; la exportacion se realizo con el script de `CoderViking/birefnet-lite-onnx`, que reconstruye dichas convoluciones mediante `GridSample` porque la exportacion estandar usa operadores que WebGPU no soporta y que desbordan la memoria de WebAssembly (issue 21968 de onnxruntime). La diferencia maxima frente al modelo PyTorch es de 1,2e-4 antes de la sigmoid en la variante lite y de 7,4e-4 en la variante 2K (2,4e-8 despues de la sigmoid).

El resto de componentes proceden de modelos conocidos: ISNet (DIS) del conversor ONNX de `rembg`, sin cambios; SlimSAM, dividido en dos archivos (`slimsam-reader.onnx` para procesar la imagen y `slimsam-click.onnx` para responder a un clic); LaMa en su version `big-lama`; Depth Anything V2 Small; Real-ESRGAN `realesr-general-x4v3`, con un parametro de suavizado de grano; y siggraph17 para colorizacion de fotografia en blanco y negro. Varios archivos llevan la anotacion "changed, see below", lo que indica modificaciones respecto al original cuya descripcion completa no esta disponible en el extracto facilitado. No se documenta informacion sobre datasets de entrenamiento, numero de tokens ni procesos de RLHF/DPO, que no aplican en este tipo de modelos.

## Capacidades

- Eliminacion de fondo y segmentacion de objeto saliente con matiz suave que respeta pelo y pelaje, mediante BiRefNet lite, BiRefNet lite 2K e ISNet.
- Segmentacion interactiva por clic sobre un punto de la imagen, mediante SlimSAM en dos etapas (reader y click).
- Inpainting: relleno de huecos en la imagen a partir del contexto circundante con LaMa.
- Estimacion de profundidad por pixel con Depth Anything V2 Small.
- Superresolucion x4 con Real-ESRGAN y control del suavizado de grano.
- Colorizacion de imagenes en blanco y negro con siggraph17.
- Ejecucion en navegador con WebGPU o WebAssembly a traves de `onnxruntime-web`.
- Soporte de precision reducida (fp16) en los tres modelos de segmentacion de objeto, con reduccion aproximada del 50 % en peso.
- No dispone de generacion de texto, razonamiento, codigo, tool calling, capacidades de agente ni multilingues.

## Casos de uso

- Editor de fotos en el navegador: eliminacion de fondo en cliente con BiRefNet lite (1024x1024) para avatares o productos de comercio electronico, sin enviar imagenes a servidores y con latencias de 7-12 s en hardware de escritorio.
- Recorte de alta resolucion para prensa o catalogo: BiRefNet lite 2K a 2560x1440 obtiene bordes mas finos en fotos grandes y sujetos pequenos, pensado para equipos con WebGPU.
- Herramienta de seleccion de objetos por clic: SlimSAM permite al usuario pulsar sobre un elemento de la imagen y obtener la mascara sin modelos de lenguaje ni prompts de texto, util en interfaces de anotacion o retoque.
- Borrado de objetos no deseados: LaMa rellena la zona seleccionada con textura coherente del entorno, adecuado para quitar marcas de agua propias, personas al fondo o elementos distractorios en fotos de producto.
- Restauracion y mejora de imagenes antiguas: Real-ESRGAN escala x4 con opcion de suavizado de grano, y siggraph17 anade color a fotografias en blanco y negro escaneadas.
- Efectos de profundidad y paralaje: Depth Anything V2 Small genera mapas de profundidad que alimentan desenfoque de fondo simulado, bokeh o animaciones 2.5D en paginas web.
- Procesado por lotes en el cliente para privacidad: un portal de documentos o tramites puede eliminar fondos y normalizar imagenes sin que los ficheros abandonen el dispositivo del usuario, cumpliendo con requisitos de privacidad estrictos.
- Integracion en extensiones de navegador o PWA: el formato ONNX con `onnxruntime-web` permite empaquetar los modelos junto al frontend y actualizarlos por separado, con verificacion de integridad mediante los SHA-256 publicados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los unicos datos de rendimiento facilitados son tiempos de inferencia en un equipo de escritorio de 2017 (GTX 1080 Ti, i7-7800X) y diferencias numericas frente al modelo original:

| Modelo | Precision de salida frente a PyTorch | Tiempo |
|---|---|---|
| `birefnet-lite-1024.onnx` | Diferencia maxima 1,2e-4 antes de sigmoid | ~7 s en WebGPU, ~12 s en WebAssembly |
| `birefnet-lite-2k.onnx` | Diferencia maxima 7,4e-4 antes de sigmoid, 2,4e-8 despues | ~12-18 s en WebGPU; falla en WebAssembly (`std::bad_alloc`) |

## Requisitos de hardware

- Inferencia en cliente: no requiere GPU dedicada para los modelos lite; BiRefNet lite, ISNet, SlimSAM, LaMa, Depth Anything V2 Small, Real-ESRGAN y siggraph17 pueden ejecutarse sobre WebAssembly en CPU.
- BiRefNet lite 2K exige WebGPU: en WebAssembly agota la memoria con `std::bad_alloc`.
- Memoria estimada: los modelos fp32 de segmentacion ocupan entre 178 MB (ISNet) y 245 MB (BiRefNet lite 2K) en disco; las variantes fp16 bajan a 90-124 MB. La memoria de trabajo depende de la resolucion de entrada (1024x1024 o 2560x1440) y del backend.
- GPU de referencia documentada: GTX 1080 Ti con WebGPU; no se han publicado requisitos para GPUs mas modernas.
- No se especifican requisitos de VRAM ni compatibilidad con GPUs de datacenter (A100, H100) ni con RTX 4090, aunque al ser ONNX podrian ejecutarse con `onnxruntime` en servidor.
- Despliegue: `onnxruntime-web` (WebGPU y WebAssembly) es el objetivo principal; los mismos archivos ONNX son compatibles con otros runtimes de ONNX, no documentados por el autor.
- Throughput: no disponible; solo se documentan latencias puntuales para los dos modelos BiRefNet citados.

## Comparativa con modelos similares

| Modelo | Tipo | Resolucion / peso | Licencia | Ejecucion en navegador | Notas |
|---|---|---|---|---|---|
| BiRefNet lite (este repo) | Segmentacion de objeto saliente | 1024x1024, 200 MB fp32 / 101 MB fp16 | MIT | Si (WebGPU y Wasm) | Exportacion adaptada con GridSample |
| BiRefNet lite 2K (este repo) | Segmentacion de objeto saliente | 2560x1440, 245 MB fp32 / 124 MB fp16 | MIT | Solo WebGPU | Mejores bordes en imagenes grandes |
| ISNet / DIS (este repo) | Segmentacion de objeto saliente | 1024x1024, 179 MB fp32 / 91 MB fp16 | Apache-2.0 | Si (WebGPU y Wasm) | Conversion estandar de rembg |
| SlimSAM (este repo) | Segmentacion interactiva | Dos archivos, 41 MB en total | Apache-2.0 | Si | Version destilada de Segment Anything |
| Segment Anything (SAM) original | Segmentacion interactiva | ~2,5 GB en ViT-H | Apache-2.0 | No practico en navegador | Referencia de la que deriva SlimSAM |

Para inpainting, profundidad, superresolucion y colorizacion no se proporcionan comparativas en la informacion disponible.

## Limitaciones y advertencias

- No hay datos sobre sesgos del modelo ni evaluaciones de robustez frente a distintos tipos de imagen.
- Riesgo de artefactos: BiRefNet lite 2K no funciona en WebAssembly por falta de memoria; en equipos sin WebGPU solo estan disponibles los modelos lite a 1024x1024.
- La exportacion de BiRefNet introduce diferencias numericas pequenas (hasta 7,4e-4 antes de sigmoid en la variante 2K), aceptables para matices pero no identicas al modelo PyTorch.
- Las entradas deben normalizarse exactamente con media y desviacion de ImageNet (0,485, 0,456, 0,406 / 0,229, 0,224, 0,225) y rango 0-1; un preprocesado distinto degrada la salida.
- La licencia es mixta: cada archivo tiene su propia licencia (MIT para BiRefNet, Apache-2.0 para ISNet, SlimSAM, LaMa y Depth Anything, BSD-2-Clause para siggraph17, BSD-3-Clause para Real-ESRGAN). Es obligatorio revisar la licencia del archivo concreto antes de uso comercial y conservar las atribuciones.
- Varios archivos estan marcados como "changed, see below" y la descripcion detallada de los cambios no figura en el extracto disponible; conviene consultar la model card completa antes de usarlos en produccion.
- El autor recomienda verificar el SHA-256 de cada archivo antes de su uso.
- El repositorio tiene 0 descargas y 0 likes en el momento de redactar esta ficha, por lo que no hay evidencia de uso en produccion ni de mantenimiento a largo plazo.
- No se especifican idiomas, contexto ni parametros, ya que son modelos de vision y esos campos no aplican.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/LeoTheGood/lview-subject-models
- Licencia BiRefNet: https://huggingface.co/LeoTheGood/lview-subject-models/blob/main/LICENSE-BiRefNet.txt
- BiRefNet (codigo): https://github.com/ZhengPeng7/BiRefNet
- Pesos BiRefNet lite: https://huggingface.co/ZhengPeng7/BiRefNet_lite
- Pesos BiRefNet lite 2K: https://huggingface.co/ZhengPeng7/BiRefNet_lite-2K
- Script de exportacion BiRefNet ONNX: https://huggingface.co/CoderViking/birefnet-lite-onnx
- Issue de onnxruntime sobre exportacion: https://github.com/microsoft/onnxruntime/issues/21968
- Referencias arXiv citadas en las etiquetas: arXiv:2109.07161, arXiv:2406.09414, arXiv:2107.10833, arXiv:1705.02999
