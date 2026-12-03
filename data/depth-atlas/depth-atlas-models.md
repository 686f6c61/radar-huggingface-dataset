# depth-atlas/depth-atlas-models

## Resumen

depth-atlas-models es un repositorio espejo de tres modelos ONNX que la aplicacion Depth Atlas descarga directamente en el navegador. No se trata de un modelo de lenguaje ni de un modelo entrenado por el autor del repositorio: es una copia byte a byte de tres exportaciones ONNX alojadas originalmente en repositorios de terceros, fijadas a revisiones concretas para evitar que cambios, renombrados o eliminaciones en los repositorios upstream rompan la aplicacion.

Los tres modelos cubren dos tareas de vision por computador: segmentacion de imagen (BiRefNet_lite en dos resoluciones, 1024 px y 512 px, en fp16) y deteccion de bordes (TEED, en fp32). Todos estan licenciados bajo MIT y pensados para ejecutarse en el navegador mediante onnxruntime-web, con variantes para WebGPU (1024 px) y WASM (512 px).

Su relevancia es practica mas que investigadora: sirve como ejemplo de patron de despliegue de vision en el cliente (sin servidor, sin subida de imagenes) y como referencia de como fijar dependencias de pesos en produccion. El repositorio ocupa 0,2 GB y no incluye pesos de ningun modelo de lenguaje, por lo que las secciones de contexto, parametros y benchmarks no aplican en el sentido habitual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BiRefNet (segmentacion dicotomica de alta resolucion) y TEED (deteccion de bordes); ambos exportados a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelos de vision, no de texto) |
| Tipos de cuantizacion | fp16 (BiRefNet_lite 1024 y 512) y fp32 (TEED); sin cuantizacion adicional |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | MIT (los tres modelos) |
| Formato de pesos | ONNX (model_fp16.onnx, teed.onnx) |

## Arquitectura y entrenamiento

BiRefNet es una red de segmentacion dicotomica de alta resolucion basada en referencias bilaterales, descrita en el articulo "Bilateral Reference for High-Resolution Dichotomous Image Segmentation" (Peng Zheng et al., CAAI AIR 2024). La variante lite reduce el coste computacional para permitir inferencia en el navegador; las exportaciones incluidas usan precision fp16 y resoluciones de entrada de 1024 px (orientada a WebGPU) y 512 px (orientada a WASM). TEED, por su parte, es un detector de bordes descrito en "Tiny and Efficient Model for the Edge Detection Generalization" (Xavier Soria et al., ICCV Workshops 2023), exportado en fp32.

El repositorio no aporta informacion sobre el entrenamiento de estos modelos: no se detallan volumenes de datos, composicion del dataset ni tecnicas de ajuste, porque el autor del espejo no los entreno ni los modifico. La model card indica explicitamente que ningun archivo fue reentrenado, cuantizado ni alterado, y que las exportaciones ONNX originales corresponden a jiabins0303 (1024), studioludens (512) y Shaboomi (TEED). Cada archivo incluye su hash sha256 y la revision upstream fijada.

## Capacidades

- Segmentacion de imagen de proposito general (separacion figura-fondo) con BiRefNet_lite a 1024 px y 512 px.
- Deteccion de bordes con TEED en precision fp32.
- Inferencia en el navegador mediante onnxruntime-web, sin backend servidor.
- Aceleracion por WebGPU (variante 1024 px) y ejecucion por WebAssembly (variante 512 px).
- Procesamiento local de imagenes: los datos no salen del dispositivo del usuario.
- No soporta generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes ni capacidades multilingues.
- No dispone de modo thinking, vision multimodal ni audio.

## Casos de uso

- Edicion fotografica en el navegador: la variante BiRefNet_lite 1024 permite recortar sujetos con bordes finos (pelo, ramas) sin subir la imagen a un servidor, gracias a la ejecucion via WebGPU.
- Eliminacion de fondo en herramientas web de diseno: la variante 512 px en WASM funciona en equipos sin WebGPU, con menor resolucion de entrada pero sin dependencia de hardware grafico.
- Preprocesado para pipelines de vision: TEED genera mapas de bordes que pueden alimentar etapas posteriores de deteccion, seguimiento o estilizado, todo en el cliente.
- Aplicaciones de privacidad estricta: al ejecutarse en onnxruntime-web, las imagenes medicas, documentos o fotos personales no abandonan el dispositivo.
- Prototipado rapido de demos de segmentacion: el repositorio pinned evita que una demo se rompa si el repositorio upstream cambia o desaparece, lo que lo hace util como dependencia estable en ejemplos y tutoriales.
- Integracion en aplicaciones de escritorio basadas en web (Electron, Tauri): los mismos archivos ONNX sirven para segmentacion y deteccion de bordes sin empaquetar un runtime de Python.
- Referencia de empaquetado de pesos: util para equipos que necesitan un ejemplo de fijado por hash y revision de artefactos de modelos en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta hashes sha256 y revisiones upstream; no incluye metricas de IoU, F1, latencia ni throughput para ninguno de los tres modelos.

## Requisitos de hardware

- VRAM estimada: no disponible. Al ejecutarse en el navegador, el consumo depende del backend; la variante 1024 px en fp16 requiere WebGPU y la 512 px puede correr en WASM sobre CPU.
- GPU recomendadas: cualquier GPU con soporte WebGPU para la variante 1024 px; la variante 512 px no requiere GPU dedicada.
- Cabe en GPU de consumo: si, al estar disenado para navegador; no se especifican modelos concretos.
- Opciones de despliegue: onnxruntime-web (WebGPU y WASM); tambien puede ejecutarse con onnxruntime nativo en Python, C++ o C# al ser archivos ONNX estandar.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tarea | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| depth-atlas-models (BiRefNet_lite + TEED) | Segmentacion y bordes | no disponible | no aplica | MIT | ONNX en HF |
| BiRefNet original (ZhengPeng7/BiRefNet) | Segmentacion dicotomica | no disponible | no aplica | MIT | PyTorch en GitHub |
| TEED original (xavysp/TEED) | Deteccion de bordes | no disponible | no aplica | MIT | PyTorch en GitHub |
| Segment Anything (SAM) | Segmentacion promptable | no disponible | no aplica | Apache 2.0 (variantes) | Pesos en Meta/HF |

La comparacion relevante es con los repositorios upstream: depth-atlas-models no anade capacidades, solo fija versiones y empaqueta en ONNX para navegador. Frente a SAM, BiRefNet_lite esta especializado en segmentacion dicotomica sin prompts y con menor coste, mientras que SAM ofrece segmentacion guiada por puntos o cajas con mayor flexibilidad.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona, no responde preguntas ni soporta tool calling.
- No hay informacion sobre sesgos, alucinacion o limitaciones de idioma porque no procesa lenguaje.
- La calidad de segmentacion y de deteccion de bordes depende de los modelos upstream; el espejo no garantiza resultados distintos a los originales.
- La licencia MIT permite uso comercial, pero conviene conservar los avisos de copyright de BiRefNet (ZhengPeng) y TEED (Xavier Soria Poma) incluidos en cada carpeta.
- El repositorio depende de terceros para futuras actualizaciones: si los upstream cambian, este espejo no se actualiza automaticamente.
- La fecha de creacion indicada (2026-12-03) es futura respecto a la redaccion habitual de fichas; conviene verificar la integridad de los hashes antes de usarlo en produccion.
- Para reportar problemas con el espejo, la model card remite al repositorio luclacombe/depth-atlas, no a los autores originales.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/depth-atlas/depth-atlas-models
- Aplicacion Depth Atlas: https://github.com/luclacombe/depth-atlas
- Incidencias del espejo: https://github.com/luclacombe/depth-atlas/issues
- BiRefNet (codigo y pesos): https://github.com/ZhengPeng7/BiRefNet
- Exportacion BiRefNet_lite 1024: https://huggingface.co/jiabins0303/birefnet-lite-1024-webgpu
- Exportacion BiRefNet_lite 512: https://huggingface.co/studioludens/birefnet-lite-512
- Exportacion TEED ONNX: https://huggingface.co/Shaboomi/teed-onnx
- TEED (codigo y pesos): https://github.com/xavysp/TEED
