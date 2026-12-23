# gagni/modnet-onnx

## Resumen

MODNet (ONNX) es un espejo del archivo `onnx/model.onnx` de Xenova/modnet, publicado por el usuario gagni con el nombre `modnet-onnx`. Se trata de un modelo de *matting* de retrato sin trimap: dada una imagen RGB, produce una máscara alfa suave (matte) del sujeto, incluyendo el detalle fino del pelo. El modelo original fue desarrollado por Zhanghan Ke, Jiayu Sun, Kaican Li, Qiong Yan y Rynson W.H. Lau, y el archivo ONNX fue compartido por Xenova.

Su relevancia práctica reside en que ofrece una solución ligera (25,9 MB en disco) para segmentación de retratos y eliminación de fondos en tiempo real, empaquetada en ONNX (opset 11) para su despliegue en entornos sin PyTorch. No es un modelo de lenguaje: la ficha se adapta a su naturaleza de modelo de visión por computador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal para matting de retrato (MODNet); detalles internos no disponibles en la información proporcionada |
| Parametros totales | No disponible (tamaño del archivo ONNX: 25.888.640 bytes) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No aplica (modelo de imagen) |
| Tipos de cuantizacion | No disponible (el archivo publicado es ONNX float32) |
| Idiomas soportados | No disponible (modelo de imagen, independiente del idioma) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (opset 11) |

## Arquitectura y entrenamiento

El modelo original MODNet es una red neuronal dedicada al *portrait matting* sin trimap, es decir, genera la máscara alfa del sujeto directamente desde la imagen sin necesidad de una guía manual. La información proporcionada no detalla la arquitectura interna (capas, bloques, mecanismos de atención) ni el proceso de entrenamiento (número de tokens, composición del dataset, uso de RLHF/DPO o técnicas equivalentes). El paper de referencia es arXiv:2011.11961.

La única innovación técnica documentada en la información disponible es la interfaz del modelo ONNX: entrada `input` float32 con forma batch x 3 x alto x ancho, RGB normalizado de -1 a 1, con ambas dimensiones múltiplos de 32 (diseñado para un lado corto de 512); salida `output` float32 con forma batch x 1 x alto x ancho, matte en el rango 0 a 1.

## Capacidades

- Generación de matte (máscara alfa) de retratos sin trimap.
- Segmentación de personas en imágenes, con detalle fino en el pelo.
- Eliminación de fondo a partir de la máscara generada.
- Procesamiento por lotes (dimensión batch en entrada y salida).
- Entrada RGB normalizada en rango [-1, 1] y salida en rango [0, 1].
- No dispone de capacidades de generación de texto, razonamiento, código, matemáticas, tool calling, agentes, multilingüismo ni visión general más allá del matting de retrato.

## Casos de uso

- Eliminación de fondos en aplicaciones de retoque fotográfico: el modelo genera el matte suave del sujeto y el fondo se sustituye o elimina mediante composición alfa, con detalle en el pelo gracias a la salida continua en [0, 1].
- Videollamadas y conferencias con fondo virtual: al ser un ONNX de 25,9 MB, puede ejecutarse en tiempo real en el cliente y aplicarse fotograma a fotograma para segmentar al hablante.
- Generación de avatares y miniaturas para perfiles: se procesa la foto del usuario para aislar la figura y componerla sobre fondos corporativos o plantillas.
- Automatización de catálogos de moda y e-commerce: extracción del modelo de la imagen para montarlo sobre fondos neutros de producto, reduciendo el trabajo manual de recorte.
- Integración en pipelines de edición por lotes: la dimensión batch permite procesar varias imágenes por inferencia en servidores sin GPU, usando el runtime de ONNX.
- Prototipado de efectos de cámara en aplicaciones móviles o web: el formato ONNX y el tamaño reducido facilitan el despliegue en navegador (ONNX Runtime Web) o en dispositivos con recursos limitados.
- Preprocesado para otras tareas de visión: la máscara de persona puede usarse como entrada para modelos posteriores de análisis de pose, reidentificación o segmentación semántica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el archivo ONNX ocupa 25,9 MB en float32, por lo que la huella en memoria es reducida y cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no se especifican en la información; por tamaño, es viable en GPUs consumer (RTX 3060, RTX 4090, etc.) y en CPU.
- Cabe en GPU consumer: sí, por el tamaño del archivo (25,9 MB).
- Opciones de despliegue: ONNX Runtime (incluido ONNX Runtime Web), y cualquier runtime compatible con ONNX opset 11.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gagni/modnet-onnx | No disponible (archivo 25,9 MB) | No aplica | No disponible | Apache 2.0 | Hugging Face, ONNX |
| Xenova/modnet | No disponible | No aplica | No disponible | Apache 2.0 | Hugging Face (origen del espejo) |
| MODNet original (ZHKKKe/MODNet) | No disponible | No aplica | No disponible | Apache 2.0 | GitHub (código y pesos) |

No se dispone de datos de benchmarks ni de parámetros para establecer una comparativa cuantitativa con alternativas como U2-Net o Rembg; la información proporcionada solo cubre el espejo ONNX y su modelo base.

## Limitaciones y advertencias

- Es un espejo byte a byte del archivo `onnx/model.onnx` de Xenova/modnet (commit `fa2fa546052fba4c08921230a26cc69a333fca12`); no introduce mejoras ni cambios respecto al original.
- El modelo está especializado en retratos de personas; no se garantiza su comportamiento en otros tipos de imagen.
- La entrada debe tener ambas dimensiones múltiplos de 32 y estar normalizada en RGB de -1 a 1; un preprocesado incorrecto degrada la máscara.
- No se dispone de información sobre sesgos, riesgo de alucinación (no aplica a un modelo de segmentación) ni evaluación de calidad en condiciones difíciles (pelo, ropa translúcida, fondos complejos).
- La licencia Apache 2.0 permite uso comercial, pero se recomienda conservar el aviso de licencia y la atribución a los autores originales.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; su mantenimiento futuro no está garantizado.
- No se documentan requisitos de hardware ni latencias, por lo que el rendimiento en producción debe medirse directamente.

## Enlaces

- Hugging Face: https://huggingface.co/gagni/modnet-onnx
- Modelo base: https://huggingface.co/Xenova/modnet
- Paper: https://arxiv.org/abs/2011.11961
- Código y pesos originales: https://github.com/ZHKKKe/MODNet
