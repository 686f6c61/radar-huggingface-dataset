# Mtothexmax/docshadow

## Resumen

DocShadow es una red neuronal de eliminación de sombras en documentos de alta resolución, publicada originalmente en ICCV 2023 por Li, Chen, Pun y Cun bajo el título *High-Resolution Document Shadow Removal via A Large-Scale Real-World Dataset and A Frequency-Aware Shadow Erasing Net*. El modelo resuelve un problema concreto de procesamiento de imagen documental: eliminar sombras proyectadas sobre fotografías de papel (capturas con móvil, escáneres de mano, fotografía de libros) preservando el contenido textual y la fidelidad cromática del fondo.

El repositorio `Mtothexmax/docshadow` no es el modelo original, sino un espejo sin modificar del export ONNX `docshadow_sd7k.onnx`, alojado en Hugging Face para que pueda cargarse directamente desde el navegador gracias a las cabeceras CORS que sirve la plataforma. El autor del repositorio declara explícitamente que no ha entrenado ni modificado el modelo; todo el crédito corresponde a los autores originales (CXH-Research) y al autor del export ONNX (fabio-sim).

Se trata de un modelo de imagen a imagen (image-to-image) de tipo red convolucional especializada, no de un modelo generativo de lenguaje. Su relevancia actual radica en que permite ejecutar eliminación de sombras documentales íntegramente en cliente mediante `onnxruntime-web` (WebGPU y WASM), sin enviar imágenes a un servidor, lo que resulta útil para aplicaciones de edición fotográfica y digitalización en el navegador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional especializada en eliminación de sombras (Frequency-Aware Shadow Erasing Net, según el paper ICCV 2023) |
| Parametros totales | no disponible (pesos ONNX de 120.041.674 bytes en float32) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen, no de texto) |
| Tipos de cuantizacion | no disponible (el export publicado es float32; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | MIT |
| Formato de pesos | ONNX (opset 12, float32) |
| Entrada | `image`: float32 `[1, 3, H, W]`, RGB, valores 0..1, sin normalización media/std |
| Salida | `result`: float32 `[1, 3, H, W]`, RGB, valores 0..1 (imagen sin sombras) |
| Resoluciones probadas | 512 × 512 y 1024 × 1024 |
| Tamano del repositorio | 0.1 GB |
| Pipeline | image-to-image |

## Arquitectura y entrenamiento

La arquitectura corresponde a la Frequency-Aware Shadow Erasing Net descrita en el paper ICCV 2023, una red convolucional diseñada específicamente para eliminar sombras en documentos de alta resolución. El paper introduce además el dataset SD7K, un conjunto a gran escala de imágenes reales de documentos con sombras, sobre el que se entrenaron los pesos incluidos en este repositorio. El modelo opera en el dominio de la frecuencia para separar la componente de sombra del contenido del documento, lo que le permite preservar texto y estructura mientras elimina el gradiente de iluminación.

El export ONNX incluido corresponde a opset 12 en precisión float32 y no incluye información sobre el número exacto de tokens de entrenamiento, composición del dataset ni si se aplicaron técnicas de refinamiento posteriores. Los pesos están entrenados sobre SD7K; los términos de licencia del propio dataset no se especifican en el repositorio upstream. No se documentan innovaciones adicionales como decodificación especulativa o atención lineal, al no tratarse de un modelo autoregresivo.

## Capacidades

- Eliminación de sombras en imágenes de documentos, incluyendo sombras duras y suaves proyectadas sobre papel.
- Procesamiento de imágenes en color RGB de alta resolución (probado a 512 × 512 y 1024 × 1024).
- Inferencia en navegador mediante `onnxruntime-web` con backend WebGPU y WASM.
- Ejecución local sin dependencia de servidor, adecuada para aplicaciones web del lado del cliente.
- Integración como paso de preprocesado en pipelines de digitalización y OCR.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (no procesa texto).

## Casos de uso

- Digitalización de documentos desde el navegador: el modelo puede cargarse vía `onnxruntime-web` y aplicarse a fotografías de papel tomadas con móvil para obtener una versión limpia antes de pasarla a OCR.
- Herramientas de edición fotográfica web: integración como filtro "Remove Document Shadows", tal y como hace la aplicación `paint.svelte` del autor del espejo.
- Preprocesado para pipelines de OCR: eliminar sombras antes de enviar la imagen a un motor de reconocimiento de texto mejora la binarización y reduce errores de segmentación.
- Escaneo de libros y archivos: procesar páginas fotografiadas con iluminación desigual para producir imágenes homogéneas aptas para archivo digital.
- Aplicaciones de privacidad: al ejecutarse en cliente, las imágenes no salen del dispositivo, lo que resulta adecuado para documentos sensibles.
- Procesamiento por lotes en servidor: el ONNX puede ejecutarse con ONNX Runtime o TensorRT (el repositorio de fabio-sim incluye soporte TensorRT) para digitalización masiva.
- Corrección de iluminación en capturas de pizarras o notas manuscritas fotografiadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas cuantitativas (PSNR, SSIM, etc.) ni comparaciones numéricas con otros métodos; únicamente indica cualitativamente que a 1024 × 1024 la eliminación de sombras suaves es notablemente mejor que a 512 × 512.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el fichero ONNX ocupa aproximadamente 120 MB en float32, por lo que la inferencia requiere del orden de varios cientos de MB de memoria incluyendo activaciones, dependiendo de la resolución de entrada.
- GPU recomendadas: no documentadas. Al ser un modelo pequeño, cabe en GPU consumer (RTX 3060, RTX 4090, etc.) y en GPUs de datacenter (A100, H100) sin problema.
- Cabe en GPU consumer: sí, con margen amplio dado el tamaño reducido del modelo.
- Opciones de despliegue: `onnxruntime-web` (WebGPU y WASM) en navegador; ONNX Runtime en servidor; TensorRT según el repositorio de fabio-sim; cualquier runtime compatible con ONNX opset 12.
- Latencia y throughput: no disponibles. La model card solo menciona que se ha probado a 512 × 512 y 1024 × 1024.

## Comparativa con modelos similares

No se dispone de datos cuantitativos de benchmarks en la información proporcionada para establecer una comparativa rigurosa con alternativas. Como referencia cualitativa, el propio paper ICCV 2023 compara DocShadow con métodos previos de eliminación de sombras documentales, pero esos números no se recogen en esta ficha. Se indica por tanto: no disponible.

## Limitaciones y advertencias

- Es un espejo no oficial: el autor del repositorio no ha entrenado ni modificado el modelo; para soporte o actualizaciones debe acudirse a los repositorios upstream.
- No es un modelo de lenguaje: no procesa texto, no soporta tool calling ni agentes; cualquier expectativa en ese sentido es incorrecta.
- Resolución: el modelo se ha probado a 512 × 512 y 1024 × 1024; el comportamiento a otras resoluciones no está documentado.
- El export es float32 sin cuantización publicada; no se ofrecen variantes ligeras para dispositivos con recursos muy limitados.
- Los términos de licencia del dataset SD7K no se especifican en el repositorio upstream, lo que puede afectar a la trazabilidad legal del uso comercial de los pesos, pese a que el código y el export sean MIT.
- Riesgo de artefactos en documentos con texturas complejas, sombras muy duras o contenido no documental; no hay evaluación publicada en esta ficha.
- No se documentan sesgos específicos, pero al ser un modelo de imagen entrenado en un dataset concreto, su generalización a dominios distintos (idiomas de escritura, tipos de papel, iluminación) no está garantizada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Mtothexmax/docshadow
- Modelo original y código del paper: https://github.com/CXH-Research/DocShadow-SD7K
- Export ONNX y TensorRT: https://github.com/fabio-sim/DocShadow-ONNX-TensorRT
- Release del export ONNX v1.0.0: https://github.com/fabio-sim/DocShadow-ONNX-TensorRT/releases/tag/v1.0.0
- Paper (arXiv): https://arxiv.org/abs/2308.14221
- Aplicación que lo integra: https://github.com/Mtothexmax/paint.svelte
