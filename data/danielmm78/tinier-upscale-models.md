# Danielmm78/tinier-upscale-models

## Resumen

Tinier upscale models es un repositorio de exportaciones ONNX de los pesos oficiales de Real-ESRGAN, publicadas por Danielmm78 para alimentar el upscaler de imagenes que se ejecuta en el navegador en tinier.app/upscale-image mediante onnxruntime-web con backends WebGPU y WASM. No se trata de un modelo de lenguaje ni de un modelo entrenado desde cero: es una conversion de formato de dos redes de superresolucion ya existentes, empaquetadas para inferencia en cliente sin dependencias de Python ni de CUDA.

El repositorio incluye dos variantes con compromisos distintos entre calidad y coste computacional. La primera, `realesr-general-x4v3.onnx`, deriva de los pesos realesr-general-x4v3.pth con arquitectura SRVGGNetCompact, tiene 1,2 millones de parametros y ocupa 4,6 MB. La segunda, `realesrgan-x4plus.onnx`, deriva de RealESRGAN_x4plus.pth con arquitectura RRDBNet, cuenta con 16,7 millones de parametros y pesa 64 MB. Ambas realizan un reescalado fijo de factor 4 en cada eje espacial.

Su relevancia es practica: permite incorporar superresolucion de imagenes en aplicaciones web o de escritorio sin servidor, con un contrato de entrada y salida sencillo y verificado numericamente frente a los originales de PyTorch. El repositorio no registra descargas ni interacciones en el momento de la consulta y no dispone de model card extendida mas alla de la tabla de ficheros y los detalles de exportacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SRVGGNetCompact (`realesr-general-x4v3`) y RRDBNet (`realesrgan-x4plus`) |
| Parametros totales | 1,2 M (`realesr-general-x4v3`) y 16,7 M (`realesrgan-x4plus`) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de texto) |
| Tipos de cuantizacion | no disponible; los ficheros publicados son fp32 |
| Idiomas soportados | no aplica |
| Licencia | BSD-3-Clause (heredada de los pesos originales de Real-ESRGAN) |
| Formato de pesos | ONNX (opset 17, ejes H/W dinamicos) |

Detalles adicionales del contrato de inferencia:

| Parametro | Valor |
|---|---|
| Entrada | `float32 [1, 3, h, w]`, RGB en rango `[0, 1]`, formato NCHW |
| Salida | `float32 [1, 3, 4h, 4w]` |
| Factor de escala | 4x en ambos ejes espaciales |
| Tamano de los ficheros | 4,6 MB y 64 MB |
| Tamano del repositorio | 0,1 GB |
| Verificacion numerica | diferencia absoluta maxima aproximada de 1e-6 frente a los pesos de PyTorch |

## Arquitectura y entrenamiento

Las dos redes son arquitecturas convolucionales de superresolucion, no transformers. `realesr-general-x4v3` emplea SRVGGNetCompact, una variante compacta de red VGG con conexiones residuales pensada para un coste de inferencia bajo, con 1,2 millones de parametros. `realesrgan-x4plus` emplea RRDBNet, la red generativa adversarial basada en bloques residuales densos de Real-ESRGAN, con 16,7 millones de parametros y mayor capacidad de reconstruccion de detalle.

El entrenamiento no se ha realizado en este repositorio: los pesos proceden del proyecto oficial Real-ESRGAN de xinntao. Este trabajo unicamente realiza la exportacion a ONNX en fp32 con opset 17 y ejes de altura y anchura dinamicos, lo que permite procesar imagenes de cualquier resolucion sin recompilar el grafo. La conversion se documento en el script `scripts/export-onnx-models.py` del repositorio Tinier y se valido numericamente contra las implementaciones originales en PyTorch. No se dispone de informacion sobre el dataset de entrenamiento, el numero de pasos, el uso de RLHF/DPO ni otras innovaciones de entrenamiento en la informacion proporcionada.

## Capacidades

- Superresolucion de imagenes con factor de escala fijo de 4x en altura y anchura.
- Restauracion de detalle en imagenes degradadas, funcion para la que Real-ESRGAN fue disenado originalmente.
- Inferencia en navegador mediante onnxruntime-web con ejecucion en WebGPU o WASM.
- Procesamiento de imagenes de resolucion arbitraria gracias a los ejes dinamicos del grafo ONNX.
- Ejecucion sin dependencias de Python, CUDA ni servidor de inferencia.
- Modelo exclusivamente de vision: no soporta generacion de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingues.

## Casos de uso

- Upscaling en el navegador: integracion directa en una aplicacion web con onnxruntime-web y WebGPU para reescalar imagenes del usuario sin enviar datos a un servidor, lo que reduce costes de infraestructura y mejora la privacidad.
- Previsualizacion de imagenes en herramientas de edicion: uso de la variante de 4,6 MB para reescalar miniaturas o vistas previas en tiempo real dentro de un editor web, dado su bajo coste computacional.
- Procesamiento por lotes en cliente: la variante RRDBNet de 64 MB permite reescalar lotes de imagenes en un equipo de escritorio con WebGPU, sin necesidad de GPU dedicada en servidor.
- Restauracion de fotografia antigua o de baja resolucion: aplicacion de la variante RRDBNet para recuperar detalle en imagenes degradadas antes de su archivado o impresion.
- Mejora de material grafico para documentacion o presentaciones: reescalado de capturas y diagramas a 4x para su inclusion en documentos con mayor resolucion.
- Empaquetado en aplicaciones de escritorio con Electron o Tauri: inclusion de los ficheros ONNX como recursos estaticos para ofrecer upscaling offline sin conexion.
- Canalizacion previa a modelos de vision: uso del upscaler como paso de preprocesado para aumentar la resolucion de imagenes antes de pasarlas a un detector o clasificador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica de validacion aportada es la diferencia absoluta maxima de aproximadamente 1e-6 entre las salidas ONNX y las salidas de los pesos originales en PyTorch, que mide fidelidad de la conversion, no calidad perceptual ni PSNR/SSIM frente a imagenes de referencia.

## Requisitos de hardware

- La variante `realesr-general-x4v3` (1,2 M de parametros, 4,6 MB en fp32) requiere un consumo de memoria minimo y puede ejecutarse en CPU mediante WASM en navegadores modernos.
- La variante `realesrgan-x4plus` (16,7 M de parametros, 64 MB en fp32) se beneficia de aceleracion por GPU; con WebGPU el consumo de VRAM depende de la resolucion de entrada, ya que la salida cuadruplica la altura y la anchura y, por tanto, la memoria de activaciones crece de forma cuadratica con la resolucion.
- No se dispone de estimaciones de VRAM, latencia ni throughput en la informacion proporcionada.
- GPU recomendadas: no disponible. Al ejecutarse en navegador, el backend depende del soporte WebGPU del navegador y del sistema operativo; en servidor seria compatible con cualquier runtime ONNX (onnxruntime con CUDA o TensorRT, entre otros), aunque no se han publicado mediciones.
- Opciones de despliegue: onnxruntime-web (WebGPU o WASM) para navegador, onnxruntime para Python, C++, C# o Java en escritorio y servidor. No se distribuyen ficheros GGUF ni versiones para llama.cpp u Ollama, al no tratarse de un modelo de lenguaje.
- No cabe plantear latencia ni throughput estimados sin datos publicados.

## Comparativa con modelos similares

| Modelo | Parametros | Factor de escala | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tinier upscale models (`realesr-general-x4v3`) | 1,2 M | 4x | ONNX | BSD-3-Clause | Hugging Face |
| Tinier upscale models (`realesrgan-x4plus`) | 16,7 M | 4x | ONNX | BSD-3-Clause | Hugging Face |
| Real-ESRGAN original (xinntao) | 1,2 M y 16,7 M segun variante | 4x | PyTorch (.pth) | BSD-3-Clause | GitHub |
| Otros modelos de superresolucion | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita a los pesos originales de Real-ESRGAN, de los que estas exportaciones derivan directamente y con los que comparten arquitectura, parametros y licencia. La diferencia practica es el formato ONNX con ejes dinamicos, que habilita la ejecucion en navegador y en runtimes sin PyTorch.

## Limitaciones y advertencias

- Modelo exclusivamente de vision: no procesa texto, codigo ni audio, y no dispone de ventana de contexto ni capacidades conversacionales.
- Factor de escala fijo de 4x: no admite otros factores sin reescalado adicional posterior o previo.
- Al ser una red generativa adversarial, puede introducir artefactos, texturas sinteticas o alucinacion de detalle en zonas con poca informacion, un riesgo conocido de Real-ESRGAN.
- El consumo de memoria de activaciones crece con la resolucion de entrada; imagenes muy grandes pueden agotar la memoria del navegador o de la GPU, por lo que conviene trocear la imagen en parches.
- No se han publicado evaluaciones de sesgo, calidad perceptual ni robustez en este repositorio; la unica validacion es la equivalencia numerica con los pesos originales.
- La licencia BSD-3-Clause permite uso comercial con atribucion, pero conviene revisar las condiciones del proyecto Real-ESRGAN original y de los datasets empleados en su entrenamiento antes de un despliegue en produccion.
- El repositorio no registra descargas ni interacciones en el momento de la consulta, por lo que no existe evidencia de uso en produccion por terceros.
- No se dispone de informacion sobre mantenimiento, versionado ni soporte del autor.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Danielmm78/tinier-upscale-models
- Proyecto Real-ESRGAN (pesos originales): https://github.com/xinntao/Real-ESRGAN
- Repositorio Tinier y script de exportacion: https://github.com/jonathanst29/tinier
- Demo del upscaler en navegador: https://tinier.app/upscale-image
