# Ariaj/birefnet-lite-matting-webgpu

## Resumen

BiRefNet Lite Matting WebGPU es una exportación a ONNX FP16 del modelo ZhengPeng7/BiRefNet_lite-matting, orientada a ejecución de segmentación y matting de imágenes directamente en navegador mediante WebGPU. Lo publica el usuario Ariaj en Hugging Face y hereda la licencia MIT del modelo original de Peng Zheng et al. Su propósito es resolver la eliminación de fondos y la obtención de máscaras alfa de alta calidad (matting) con un grafos ONNX limpio de operaciones problemáticas en WebGPU, sin necesidad de backend Python.

El modelo no es un modelo de lenguaje ni un transformer: es una red de segmentación de imágenes (BiRefNet, basada en arquitectura de segmentación de alta resolución con decodificación de doble nivel y convoluciones deformables). Se distribuye en dos variantes por resolución de entrada (1024×1024 y 512×512), con pesos FP16 y entrada/salida FP32, y un tamaño total de repositorio de 0,2 GB.

Es relevante porque permite integrar matting de calidad profesional (tipo eliminación de fondo para retratos, producto o vídeo) en aplicaciones web sin servidor, usando WebGPU en GPUs del cliente, y porque las reescrituras de grafo (convoluciones deformables descompuestas en GridSample + 1×1 Conv, eliminación de GatherND/ScatterND/Clip/int64 y partición de Concat/Split con fan-out ≤ 6) resuelven incompatibilidades prácticas de los runtimes WebGPU actuales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red de segmentación BiRefNet (encoder-decoder de alta resolución con convoluciones deformables; no es un transformer) |
| Parametros totales | no disponible (el repo pesa 0,2 GB; los ONNX individuales pesan 96,58 MiB y 90,08 MiB en FP16) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de imagen 1024×1024 o 512×512) |
| Tipos de cuantizacion | FP16 (pesos), entrada y salida FP32 |
| Idiomas soportados | no aplica (modelo de imagen; no es multilingüe) |
| Licencia | MIT |
| Formato de pesos | ONNX (`onnx/model_1024_fp16.onnx`, `onnx/model_512_fp16.onnx`) |

## Arquitectura y entrenamiento

El modelo base BiRefNet_lite-matting sigue la arquitectura BiRefNet, especializada en segmentación de alta resolución y matting de imágenes. En esta exportación, el grafo ONNX ha sido reescrito para ser compatible con WebGPU: las convoluciones deformables se han descompuesto en muestreo bilineal por punta (GridSample) más convoluciones 1×1, eliminando operaciones problemáticas como GatherND, ScatterND, Clip y aritmética de índices int64. También se han descompuesto los nodos Concat y Split en árboles con fan-out ≤ 6 (máximo de buffers de almacenamiento por nodo: 6), se han sustituido los nodos Sum variádicos por cadenas de Add, y se han deduplicado los inicializadores del backbone por SHA-256.

Los pesos se han convertido a FP16 manteniendo entrada y salida en FP32 (`keep_io_types=True`). El modelo original proviene de ZhengPeng7/BiRefNet_lite-matting en el commit fijado `7eb42d5a026708c6e032cf862a071c81aaf5fbdc`, con licencia MIT. Los datos de entrenamiento exactos (número de tokens/imágenes, composición del dataset, uso de RLHF/DPO) no están disponibles en la información proporcionada. La paridad frente a la referencia PyTorch sin parchear es de `mean_alpha = 0,000053` a 1024 px y `0,000050` a 512 px.

Preprocesamiento: RGB redimensionado a la entrada del modelo, escalado a [0,1] y normalizado con media ImageNet [0.485, 0.456, 0.406] y desviación [0.229, 0.224, 0.225]. Postprocesamiento: `sigmoid(logits)` sobre la salida.

## Capacidades

- Segmentación de imágenes y matting (predicción de máscara alfa de un solo canal a partir de una imagen RGB).
- Eliminación de fondo (*background removal*) de alta calidad, orientada a bordes finos y detalles (pelo, pelusa, transparencias).
- Salida de *logits* en [1,1,H,W] y máscara alfa tras aplicar función sigmoide.
- Ejecución en navegador con WebGPU y ONNX Runtime Web (grafo purgado de operadores incompatibles).
- Dos resoluciones de inferencia: 1024×1024 y 512×512.
- Inferencia offline/en cliente: no requiere llamadas a servidor ni GPU en la nube.
- No dispone de generación de texto, *tool calling*, razonamiento, agentes ni capacidades multilingües (no es un modelo de lenguaje).

## Casos de uso

- Eliminación de fondo en aplicaciones web: el modelo se ejecuta en el navegador vía WebGPU y devuelve una máscara alfa a 1024 px; es adecuado para editores de fotos online porque todo el procesamiento ocurre en el cliente y no envía imágenes a un servidor.
- Retoque de retratos y cabello: el matting tipo BiRefNet está diseñado para preservar detalles finos en bordes; se usaría para componer retratos sobre fondos nuevos con la máscara alfa generada.
- Composición de imágenes de producto en e-commerce: generar fondos transparentes para catálogos de forma masiva desde el navegador, con la variante 512 px para previsualizaciones rápidas y la 1024 px para exportación final.
- Integración en herramientas de vídeo o captura de cámara en tiempo real: con la variante 512 px se puede procesar fotograma a fotograma en GPU del cliente para *chroma key* ligero o superposición de fondos en streaming.
- Preprocesamiento en pipelines de difusión generativa: usar las máscaras alfa como entrada para *inpainting* o composición en aplicaciones de edición generativa que se ejecutan en navegador.
- Aplicaciones de privacidad y moderación: tarjetar fondos de imágenes subidas por usuarios antes de mostrarlas en un foro o red social, sin transferir los datos a infraestructura externa.
- Despliegue edge/IoT con WebGPU o entornos ONNX: el paquete ONNX compacto (≈96 MiB FP16) puede cargarse en runtime de inferencia ONNX en dispositivos con aceleración gráfica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Solo se documenta una métrica de paridad del export: `mean_alpha = 0,000053` (1024 px) y `0,000050` (512 px) frente a la referencia PyTorch sin parchear. No se aportan métricas de calidad (SAD, MSE, IoU) ni comparativas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,1 GB de pesos FP16 (96,58 MiB para 1024 px; 90,08 MiB para 512 px) más memoria intermedia de activaciones; no se proporcionan cifras exactas de pico de VRAM.
- GPU recomendadas: cualquier GPU con soporte WebGPU en navegador (Chrome/Edge en Windows, macOS con Metal, Android con Vulkan) o GPU NVIDIA/AMD/Apple accesible por ONNX Runtime. No se especifican modelos concretos (A100, H100, RTX 4090) en la documentación.
- Cabe en GPU de consumo: el tamaño de pesos (~100 MB) es compatible con GPUs integradas e incluso con aceleración por CPU, aunque no se confirman cifras de rendimiento.
- Opciones de despliegue: ONNX Runtime Web con WebGPU en navegador; ONNX Runtime (CPU/GPU) en servidor o escritorio; cualquier runtime compatible con ONNX.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Resolución de entrada | Licencia | Formato / despliegue | Notas |
|---|---|---|---|---|---|
| Ariaj/birefnet-lite-matting-webgpu | BiRefNet lite matting | 512 / 1024 | MIT | ONNX FP16, WebGPU | Export optimizado para navegador |
| ZhengPeng7/BiRefNet_lite-matting | BiRefNet lite matting | no disponible | MIT | PyTorch (base) | Modelo original; sin reescritura WebGPU |
| Alternativas de matting (p. ej. modelos tipo U2Net, MODNet, RMBG) | Segmentación/matting | variable | variable | PyTorch / ONNX | No se dispone de datos comparativos en la información proporcionada; no disponible |

No se aportan resultados de benchmarks ni comparativas de rendimiento con estas alternativas.

## Limitaciones y advertencias

- No se han publicado evaluaciones de sesgo, robustez ni calidad en dominios específicos; el comportamiento fuera de imágenes naturales (gráficos, documentos, escenas nocturnas) no está documentado.
- Riesgo de errores en bordes finos o fondos complejos: aunque el matting está orientado a detalles, no hay métricas de calidad publicadas.
- El modelo procesa imágenes; no admite texto, voz ni otras modalidades.
- No hay idiomas soportados porque no es un modelo de lenguaje.
- Licencia MIT para los pesos y las exportaciones del grafo; la model card advierte de que los términos de los datasets de matting originales deben comprobarse por separado si se evalúa el uso comercial.
- El autor del paquete es un tercero (Ariaj) que re-exporta el modelo base; la procedencia debe verificarse frente al modelo original ZhengPeng7/BiRefNet_lite-matting.
- La compatibilidad depende del soporte WebGPU del navegador y del runtime; las reescrituras del grafo (GridSample, fan-out ≤ 6) asumen implementaciones concretas de operadores que pueden variar entre versiones.
- Repositorio con 0 descargas y 0likes en el momento de la consulta; sin comunidad ni mantenimiento demostrado.

## Enlaces

- Hugging Face: https://huggingface.co/Ariaj/birefnet-lite-matting-webgpu
- Modelo base: https://huggingface.co/ZhengPeng7/BiRefNet_lite-matting
- Repositorio BiRefNet (referencia de la arquitectura): no disponible en la información proporcionada
- Paper de BiRefNet: no disponible en la información proporcionada
- Demo: no disponible en la información proporcionada
