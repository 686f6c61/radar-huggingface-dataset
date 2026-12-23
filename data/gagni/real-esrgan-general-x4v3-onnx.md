# gagni/real-esrgan-general-x4v3-onnx

## Resumen

Real-ESRGAN general x4v3 (ONNX) es un modelo de superresolucion de imagenes que amplia una fotografia 4 veces en cada dimension (16 veces en area) reconstruyendo detalles y bordes. Se trata del modelo pequeno de la familia Real-ESRGAN, desarrollado por Xintao Wang y colaboradores, en su variante general x4v3 orientada a imagenes del mundo real con degradaciones diversas. Este repositorio concreto es un espejo en formato ONNX del export realizado por tamnvcc a partir de los pesos oficiales publicados bajo licencia BSD 3-Clause.

El modelo resuelve el problema de la superresolucion en condiciones reales, donde las imagenes presentan ruido, compresion JPEG, desenfoque y artefactos, no solo un simple submuestreo bicubico. Su relevancia practica radica en que es extremadamente ligero (unos 4,9 MB en disco) y se distribuye como grafo ONNX con opset 20, lo que permite ejecutarlo en CPU, GPU o aceleradores sin depender de PyTorch, integrarlo en pipelines de procesamiento de imagen o desplegarlo en entornos con recursos limitados.

La arquitectura es una red convolucional de tipo RRDB (Residual in Residual Dense Block) con conexiones residuales y mecanismo de atencion por pixeles, sin componente generativa adversarial en esta variante general. El modelo no procesa texto ni lenguaje: es puramente image-to-image, con una entrada fija de 128x128 y una salida de 512x512, gestionando imagenes mayores mediante procesamiento por teselas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red convolucional RRDB (Real-ESRGAN general x4v3), sin componente GAN en esta variante |
| Parametros totales | No disponible (el fichero ONNX ocupa 4.876.654 bytes; el modelo cuenta con 101 tensores de pesos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de imagen; entrada fija de 128x128 px, salida 512x512 px) |
| Tipos de cuantizacion | No disponible en este repositorio; el modelo base float32 se exporta como ONNX float32 |
| Idiomas soportados | No aplica (modelo de vision, no de lenguaje) |
| Licencia | BSD 3-Clause |
| Formato de pesos | ONNX (opset 20), fichero `realesr-general-x4v3.onnx` |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura de Real-ESRGAN general x4v3: una red totalmente convolucional basada en bloques RRDB (Residual in Residual Dense Block) con una capa de atencion por pixeles y un cabezal de upsampling x4 mediante PixelShuffle. A diferencia de las variantes Real-ESRGAN con discriminador, esta version "general" no incluye una rama GAN en la inferencia, lo que reduce artefactos generativos y la hace mas estable para ampliacion fotografica general. La entrada esperada es un tensor float32 de forma 1x3x128x128 con valores RGB normalizados en [0, 1]; la salida es un tensor float32 de forma 1x3x512x512 en el mismo rango, sin recorte (no clipped). Las imagenes de mayor tamano se procesan por teselas.

Los detalles de entrenamiento (numero de tokens o imagenes, composicion del dataset, uso de RLHF/DPO) no estan disponibles en la informacion proporcionada. La model card indica que los 101 tensores de pesos del repositorio coinciden bit a bit con los pesos oficiales `realesr-general-x4v3.pth` publicados por los autores en la release v0.2.5.0 del repositorio GitHub de Real-ESRGAN. Esta variante ONNX fue exportada por tamnvcc y este repositorio es un espejo byte a byte del fichero `onnx/model.onnx` de `tamnvcc/Real-ESRGAN-General-x4v3_float` en el commit `5d54986bf904e8d88e3b0a26957ff40e3af7463c`.

## Capacidades

- Superresolucion de imagenes x4 (ampliacion de 128x128 a 512x512 por tesela).
- Reconstruccion de detalles y bordes en imagenes del mundo real con degradaciones (ruido, compresion, desenfoque).
- Procesamiento por teselas para imagenes de mayor resolucion que la ventana de entrada.
- Inferencia puramente image-to-image, sin texto, sin tool calling ni capacidades de agentes.
- Ejecucion portable mediante ONNX Runtime (opset 20) en CPU, GPU o aceleradores compatibles.
- No dispone de modo thinking, vision de alto nivel, audio ni capacidades multilingues (no aplica).

## Casos de uso

- Restauracion de fotografias antiguas o de baja resolucion: el modelo amplia la imagen x4 y reconstruye bordes y texturas, adecuado por su entrenamiento orientado a degradaciones reales y su ligereza para procesar lotes grandes.
- Mejora de miniaturas y assets web: se puede integrar en un pipeline de subida de imagenes para generar versiones de alta resolucion a partir de originales pequenos, usando ONNX Runtime en el servidor sin dependencias de PyTorch.
- Preprocesado para modelos de vision: ampliar imagenes de entrada antes de pasarlas a detectores o clasificadores que rinden mejor con mayor resolucion, aprovechando la salida 4x y el procesamiento por teselas.
- Escalado en dispositivos con recursos limitados: al ocupar unos 4,9 MB y ejecutarse en ONNX Runtime, es viable en CPU, Raspberry Pi o GPUs consumer para aplicaciones de escritorio o moviles.
- Restauracion de fotogramas de video: aplicar el modelo fotograma a fotograma (o por teselas) para mejorar grabaciones de baja calidad antes de reescalar o archivar.
- Generacion de datasets sinteticos de alta resolucion: ampliar imagenes de entrenamiento de baja resolucion para aumentar el volumen de datos de vision con calidad mejorada.
- Integracion en herramientas de edicion de imagen: como paso de upscaling dentro de un flujo de postprocesado, aprovechando la portabilidad del formato ONNX para distintos backends.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; el fichero ONNX pesa 4,9 MB y la entrada es 1x3x128x128, por lo que el consumo de memoria es de decenas de MB en funcion del backend y del tamano de las teselas.
- GPU recomendadas: cualquier GPU con soporte ONNX Runtime (CUDA, DirectML, ROCm); no requiere GPUs de gama alta como A100 o H100.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer (GTX 10xx en adelante, RTX 20/30/40, integradas con DirectML) y tambien en CPU.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, JS), TensorRT, OpenVINO, DirectML; no es un modelo de lenguaje, por lo que no aplica vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; dependen del backend, del hardware y del numero de teselas de la imagen.

## Comparativa con modelos similares

| Modelo | Parametros | Escala | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Real-ESRGAN general x4v3 (este, ONNX) | No disponible (101 tensores, fichero 4,9 MB) | x4 | 128x128 por tesela | BSD 3-Clause | ONNX en HF (espejo) |
| Real-ESRGAN general x4v3 (tamnvcc, float) | No disponible | x4 | 128x128 por tesela | No indicada en el repo base | HF (`tamnvcc/Real-ESRGAN-General-x4v3_float`) |
| Real-ESRGAN x4plus (oficial) | No disponible | x4 | Variable | BSD 3-Clause | GitHub xinntao/Real-ESRGAN |
| Real-ESRGAN x2plus (oficial) | No disponible | x2 | Variable | BSD 3-Clause | GitHub xinntao/Real-ESRGAN |

Los datos de parametros y benchmarks de los modelos comparados no estan disponibles en la informacion proporcionada; la comparativa se limita a escala, licencia y formato de distribucion.

## Limitaciones y advertencias

- Modelo de vision: no procesa texto, no tiene capacidades de lenguaje, tool calling ni agentes; cualquier uso en ese sentido no aplica.
- Entrada fija de 128x128: las imagenes mayores deben procesarse por teselas, lo que puede introducir costuras si no se solapan adecuadamente.
- Salida sin recorte (no clipped): los valores pueden salir del rango [0, 1] y requieren saturacion o normalizacion en postprocesado.
- Riesgo de artefactos en imagenes muy degradadas o con contenido textual fino; la variante general sin GAN prioriza estabilidad sobre detalle generativo.
- Licencia BSD 3-Clause: permite uso comercial con atribucion y sin endoso; revisar los terminos exactos del fichero LICENSE del repositorio.
- El repositorio base copiado no declaraba licencia; la model card justifica la BSD 3-Clause por coincidencia bit a bit con los pesos oficiales, pero conviene verificar la procedencia antes de uso en produccion.
- Repositorio espejo con 0 descargas y 0 likes: no hay evidencia de mantenimiento ni de soporte por parte del autor del espejo.
- No se han publicado datos de entrenamiento ni benchmarks en la informacion disponible, lo que limita la evaluacion cuantitativa de calidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/gagni/real-esrgan-general-x4v3-onnx
- Repositorio base (float): https://huggingface.co/tamnvcc/Real-ESRGAN-General-x4v3_float
- Codigo y pesos oficiales de Real-ESRGAN: https://github.com/xinntao/Real-ESRGAN
- Release v0.2.5.0 con `realesr-general-x4v3.pth`: https://github.com/xinntao/Real-ESRGAN/releases/tag/v0.2.5.0
- Paper Real-ESRGAN: https://arxiv.org/abs/2107.10833
