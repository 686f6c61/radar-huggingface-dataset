# moinen/steppe-flux2-onnx-web

## Resumen

Steppe + FLUX.2 VAE, split fp16 ONNX export for the browser es una conversion a ONNX de dos componentes independientes: por un lado, Steppe, un upscaler latente de un solo paso (`steppe_flux_2_200M_1step`) desarrollado por TensorForger; por otro, el codificador y el decodificador VAE de FLUX.2 de Black Forest Labs. El paquete lo publica el usuario moinen y su objetivo es ejecutar el pipeline completo de superresolucion 2x (encadenable a 4x) dentro del navegador mediante onnxruntime-web sobre WebGPU, sin necesidad de servidor ni de GPU dedicada en el cliente.

No se trata de un modelo nuevo ni de un fine-tuning: los pesos son los originales, unicamente convertidos a fp16 y troceados en segmentos ONNX independientes para evitar que ONNX Runtime Web retenga todos los tensores intermedios de una pasada completa en memoria de GPU. El repositorio ocupa 0,6 GB y ofrece ejes espaciales dinamicos, de modo que un mismo conjunto de ficheros sirve para cualquier tamano de tile multiplo de 64 px.

La relevancia actual esta en que demuestra un patron de despliegue practico para modelos de vision en el cliente: segmentacion manual de grafos, cuantizacion fp16, gestion explicita de la mascara de atencion de ventana desplazada como entrada y normalizacion batch-norm del VAE plegada en los extremos de la cadena. Es material de referencia para quien quiera portar VAEs o upscalers de difusion a WebGPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Steppe: transformer latente de 1 paso para upscaling 2x; FLUX.2 VAE: autoencoder convolucional con latentes de 32 canales |
| Parametros totales | Steppe: 200M (segun nombre del checkpoint); VAE FLUX.2: no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen; ejes espaciales dinamicos, tiles multiplos de 64 px) |
| Tipos de cuantizacion | fp16 (pesos y activaciones); entrada de imagen en float32; fallback a fp32 recomendado en caso de overflow |
| Idiomas soportados | no disponible (modelo de imagen, sin procesamiento de texto) |
| Licencia | Mixta: Steppe bajo MIT; VAE FLUX.2 bajo Apache 2.0 (ver NOTICE) |
| Formato de pesos | ONNX opset 17, segmentado en ficheros `.onnx` con manifiestos JSON (`enc_fp16.json`, `steppe_fp16.json`, `dec_fp16.json`) |

## Arquitectura y entrenamiento

Steppe es un upscaler latente de un solo paso que opera sobre el espacio latente del VAE de FLUX.2 (32 canales, normalizado con las estadisticas batch-norm del VAE). Recibe un latente de origen `[1, 32, h, w]`, ruido gaussiano estandar del tamano de salida `[1, 32, 2h, 2w]`, un parametro escalar de nitidez `hff` en el rango -1..1 (0,9 por defecto) y una mascara de atencion de ventana desplazada tipo Swin. Produce un latente `[1, 32, 2h, 2w]`, es decir, un factor 2x por pasada. La implementacion de referencia es el nodo de ComfyUI-Steppe (commit `0267ec1`), y el checkpoint original es `steppe_flux_2_200M_1step.safetensors` con sha256 `66adb14dab1db5115f3db3d9ee439ca528d630c92734ecc6542c8284b48a092a`.

El VAE de FLUX.2 es el autoencoder de Black Forest Labs: el codificador toma una imagen RGB float32 en 0..1 de forma `[1, 3, H, W]` y devuelve un latente `[1, 32, H/8, W/8]`; el decodificador hace la operacion inversa y devuelve `[1, 3, 8h, 8w]` con clamp de salida. La exportacion se hizo con el exportador TorchScript de PyTorch 2.13 (`dynamo=False`), opset 17 y constant folding activado; `RMSNorm` se sustituyo por operaciones equivalentes en primitivas porque el exportador legacy no soporta `rms_norm`. No hay entrenamiento ni RLHF: la model card es explicita en que solo se ha convertido y casteado a fp16. La innovacion tecnica del paquete es la segmentacion en cadenas (5 segmentos para el encoder, 20 para Steppe, 9 para el decoder) con manifiestos JSON que describen entradas, salidas y bytes de cada segmento, para poder mantener los tensores intermedios en GPU entre sesiones sin que una sola ejecucion los materialice todos.

## Capacidades

- Superresolucion de imagen 2x en una sola pasada de Steppe; encadenando dos pasadas se obtiene 4x.
- Upscaling en espacio latente sobre el VAE de FLUX.2, con control de nitidez mediante el parametro `hff`.
- Codificacion imagen a latente y decodificacion latente a imagen con el VAE de FLUX.2.
- Ejecucion en navegador con onnxruntime-web sobre WebGPU, sin backend Python.
- Ejes espaciales dinamicos: el mismo conjunto de ficheros sirve para cualquier tamano de tile multiplo de 64 px.
- Integracion en pipelines image-to-image (pipeline_tag declarado: `image-to-image`).
- No soporta tool calling, agentes, razonamiento multi-paso ni procesamiento de lenguaje; es exclusivamente un componente de vision.

## Casos de uso

- Mejora de resolucion en el cliente: una aplicacion web puede subir una imagen, codificarla con el VAE, aplicar Steppe una o dos veces y devolver una version 2x o 4x sin enviar la imagen a un servidor, lo que resulta adecuado para privacidad y para reducir costes de backend.
- Edicion fotografica en navegador: integrar el pipeline en un editor web para previsualizar ampliaciones con control de nitidez (`hff`) antes de exportar, aprovechando que los ejes son dinamicos y no hay que recompilar por tamano.
- Preprocesado para pipelines de difusion: usar el encoder y el decoder de FLUX.2 como piezas de un flujo mayor (por ejemplo, img2img o inpainting) dentro del navegador, manteniendo los latentes en GPU entre segmentos.
- Prototipado de demos de IA generativa: publicar una demo estatica en Hugging Face Spaces o en una web propia que corra enteramente en WebGPU, sin GPU de servidor, gracias a los 0,6 GB del repositorio en fp16.
- Restauracion de material de baja resolucion: ampliar capturas, escaneos o fotos antiguas en 2x como paso previo a un reescalado clasico, con la ventaja de que el modelo opera en el espacio latente de un VAE moderno.
- Investigacion sobre despliegue ONNX en el navegador: servir como referencia reproducible del patron de segmentacion de grafos y de gestion de la mascara de ventana desplazada como entrada, reutilizable para otros transformers de vision.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de PSNR, SSIM, LPIPS ni comparaciones cuantitativas con otros upscalers.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repositorio pesa 0,6 GB en fp16, pero el consumo en GPU depende del tamano de tile y de los tensores intermedios retenidos entre segmentos.
- GPU recomendadas: cualquier GPU con soporte WebGPU en el navegador (por ejemplo, integradas recientes y dedicadas de escritorio); no se documentan modelos concretos como A100, H100 o RTX 4090 porque el objetivo es el cliente.
- Cabe en GPU de consumo: si, el diseno esta pensado para ejecucion en navegador; conviene usar tiles moderados y tamanos multiplos de 64 px.
- Opciones de despliegue: onnxruntime-web con WebGPU; los ficheros ONNX tambien pueden ejecutarse con otros runtimes ONNX en servidor si se respetan los manifiestos de segmentacion.
- Latencia y throughput: no disponibles. La model card advierte de que fp16 puede desbordar en entradas extremas (la salida contiene NaN) y recomienda reducir el tile o pasar a fp32 en ese caso.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / dominio | Licencia | Disponibilidad |
|---|---|---|---|---|
| Steppe + FLUX.2 VAE ONNX (este) | Steppe 200M; VAE no disponible | Imagen, upscaling 2x/4x en latente FLUX.2 | MIT + Apache 2.0 | ONNX segmentado para WebGPU |
| TensorForger/Steppe-Flux.2 (original) | 200M | Imagen, upscaling 2x en latente FLUX.2 | MIT | Pesos safetensors en PyTorch/ComfyUI |
| black-forest-labs/FLUX.2-dev (VAE) | no disponible | Imagen, autoencoder de FLUX.2 | Apache 2.0 (solo el autoencoder) | Pesos originales; el transformer completo es no comercial |

No se dispone de datos de rendimiento comparado entre estas opciones en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no procesa texto, no soporta tool calling ni agentes, y su pipeline es exclusivamente image-to-image.
- Al ser una conversion, hereda los sesgos y artefactos de los modelos originales; la model card remite a sus fichas para el comportamiento cualitativo.
- Riesgo de NaN por desbordamiento en fp16 con entradas extremas; hay que prever fallback a fp32 o tiles mas pequenos.
- Solo se han probado tamanos de imagen multiplos de 64 px; otros tamanos pueden fallar o degradar la calidad.
- La mascara de atencion de ventana desplazada debe construirse una vez por tamano de salida y alimentarse solo a las sesiones que la declaran como entrada; un uso incorrecto rompe la inferencia.
- Licencia mixta: Steppe es MIT y el VAE es Apache 2.0, pero el transformer completo de FLUX.2 [dev] esta bajo licencia no comercial y no se incluye aqui; hay que revisar el NOTICE antes de un uso comercial.
- El repositorio no esta afiliado ni respaldado por TensorForger ni por Black Forest Labs.
- Sin descargas ni likes en el momento de la consulta: no hay validacion comunitaria del export.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/moinen/steppe-flux2-onnx-web
- Aviso de licencias: https://huggingface.co/moinen/steppe-flux2-onnx-web/blob/main/NOTICE
- Modelo base Steppe: https://huggingface.co/TensorForger/Steppe-Flux.2
- Codigo de Steppe para ComfyUI: https://github.com/TensorForger/ComfyUI-Steppe
- Modelo base FLUX.2-dev: https://huggingface.co/black-forest-labs/FLUX.2-dev
- Repositorio de FLUX.2: https://github.com/black-forest-labs/flux2
- Seccion del autoencoder FLUX.2: https://github.com/black-forest-labs/flux2#flux2-autoencoder
