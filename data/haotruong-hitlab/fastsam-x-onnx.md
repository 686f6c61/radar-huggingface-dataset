# haotruong-hitlab/fastsam-x-onnx

## Resumen

FastSAM-X ONNX es una exportación del modelo FastSAM-X (Fast Segment Anything, variante large) al formato ONNX para su ejecución con ONNX Runtime en precisión float32. FastSAM es un modelo de segmentación de instancias desarrollado por el CASIA-IVA-Lab que reformula la tarea de Segment Anything como una segmentación de objetos guiada por detección, sustituyendo el pesado decodificador de máscaras de SAM por una arquitectura basada en YOLOv8-seg. Esta ficha concreta no es un modelo nuevo: es una copia sin modificar de los ficheros publicados por Qualcomm AI Hub en su release qai-hub-models v0.53.1, reempaquetada por el usuario haotruong-hitlab.

El interés de esta versión radica en su formato: al estar en ONNX con pesos float32, puede desplegarse con ONNX Runtime en CPU, GPU o aceleradores compatibles sin depender del stack original de PyTorch, lo que simplifica la integración en pipelines de producción y en dispositivos con runtimes heterogéneos. El repositorio ocupa 0,3 GB, con un grafo de 138 KB y un fichero de pesos de 289 MB.

No se dispone de información sobre el número de parámetros totales ni sobre la longitud de contexto (no aplica, al ser un modelo de visión), y la model card no documenta datos de entrenamiento, benchmarks ni idiomas, por lo que estos apartados se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv8-seg adaptada a segmentación de instancias (FastSAM) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de imagen 640x640) |
| Tipos de cuantizacion | float32 (esta release); el formato ONNX admite cuantización posterior con herramientas externas, no documentada en la model card |
| Idiomas soportados | no disponible (modelo de visión, sin componente lingüístico) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX (grafo `fastsam_x.onnx` + pesos externos `fastsam_x.data`) |

## Arquitectura y entrenamiento

FastSAM-X sigue la arquitectura de YOLOv8-seg: un backbone y una cabeza de detección que predicen cajas delimitadoras, puntuaciones de confianza y coeficientes de máscara, junto con un conjunto de prototipos de máscara de baja resolución (32 x 160 x 160). La máscara final de cada instancia se obtiene combinando linealmente los coeficientes con los prototipos, lo que evita el decodificador transformer de SAM y reduce drásticamente el coste computacional en inferencia.

La model card de esta exportación no documenta el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron etapas de RLHF o ajuste fino preferencial; esa información corresponde al repositorio original de FastSAM (CASIA-IVA-Lab), no incluida aquí. La innovación destacable es la propia reformulación "segment anything" como detección de instancias: el modelo produce máscaras para todas las instancias detectadas en una sola pasada, sin necesidad de prompts por punto o caja, lo que lo hace adecuado para segmentación genérica de alta velocidad. Esta release concreta no introduce cambios en los pesos: es una conversión a ONNX float32 realizada por Qualcomm AI Hub.

## Capacidades

- Segmentación de instancias genérica sobre imágenes RGB de 640 x 640, devolviendo cajas, puntuaciones, coeficientes de máscara y prototipos.
- Segmentación "everything": genera máscaras para todas las instancias detectadas sin prompt explícito.
- Salida estructurada compatible con posprocesado tipo YOLO-seg (NMS + combinación de coeficientes y prototipos).
- Ejecución con ONNX Runtime en CPU y en proveedores de ejecución acelerados (CUDA, TensorRT, etc., según disponibilidad del runtime).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente visual.
- No dispone de modo thinking ni de entrada de texto.

## Casos de uso

- Segmentación de objetos en imágenes de catálogo: el modelo devuelve máscaras por instancia que permiten recortar productos sobre fondo para fichas de e-commerce, con una sola pasada por imagen.
- Análisis de imágenes médicas o científicas de apoyo: segmentación de regiones de interés para conteo y medición de áreas, integrada en pipelines con ONNX Runtime en servidores CPU.
- Automatización de anotación de datasets: generación de máscaras preliminares que un humano revisa, reduciendo el coste de etiquetado en proyectos de visión por computador.
- Control de calidad industrial: detección y segmentación de defectos o piezas en líneas de inspección, desplegando el ONNX en equipos con aceleradores compatibles.
- Procesado de imágenes satelitales o de dron: segmentación de edificios, vehículos o vegetación en lotes, aprovechando el formato ONNX para ejecución en entornos heterogéneos.
- Aplicaciones de edición de imagen: generación de máscaras para recorte, sustitución de fondo o retoque selectivo en herramientas de escritorio o web.
- Despliegue en dispositivos edge: al ser un ONNX float32 de 289 MB de pesos, puede ejecutarse con ONNX Runtime en hardware con soporte de proveedores de ejecución, incluidos algunos aceleradores de Qualcomm (origen de la release).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card de esta exportación no incluye métricas de mAP, IoU ni latencia, y no se han proporcionado datos del repositorio original de FastSAM.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con pesos float32 de 289 MB, el modelo requiere del orden de 1 GB de memoria para pesos y activaciones a 640 x 640, aunque la cifra exacta depende del runtime.
- GPU recomendadas: cualquier GPU con soporte de ONNX Runtime (CUDA o TensorRT), incluidas A100, H100, RTX 4090 y RTX 3090; también puede ejecutarse en CPU.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con al menos 2-4 GB de VRAM, aunque no se documenta el consumo exacto.
- Opciones de despliegue: ONNX Runtime (CPUExecutionProvider, CUDAExecutionProvider, TensorrtExecutionProvider), con posibilidad de conversión a otros formatos mediante herramientas externas.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FastSAM-X ONNX (esta ficha) | no disponible | imagen 640x640 | ONNX float32 | AGPL-3.0 | Hugging Face |
| FastSAM-X original (CASIA-IVA-Lab) | no disponible | imagen 640x640 | PyTorch | AGPL-3.0 | GitHub |
| Segment Anything (SAM) | no disponible | imagen + prompts | PyTorch | Apache-2.0 (SAM original) | Meta AI |
| SAM 2 | no disponible | imagen/vídeo + prompts | PyTorch | Apache-2.0 | Meta AI |

No se dispone de datos de rendimiento comparativo en la información proporcionada para establecer diferencias cuantitativas entre estos modelos.

## Limitaciones y advertencias

- Licencia AGPL-3.0: el uso en servicios de red puede obligar a liberar el código fuente del servicio; es una licencia copyleft fuerte, no apta para muchos productos comerciales cerrados sin revisión legal.
- Es una copia sin modificar de los ficheros de Qualcomm AI Hub; el autor del repositorio no aporta mejoras ni garantías sobre el modelo.
- No se documentan sesgos del modelo en la model card; como modelo de visión entrenado sobre datasets de imágenes, puede heredar sesgos de representación del dataset original de FastSAM.
- Riesgo de falsos positivos y negativos en la detección de instancias, especialmente en escenas densas u objetos pequeños; la segmentación "everything" puede fragmentar objetos o fusionar instancias cercanas.
- El posprocesado de las salidas (NMS, combinación de coeficientes y prototipos) no está incluido en el grafo ONNX y debe implementarse aparte.
- No hay información sobre idiomas ni sobre capacidades de texto porque el modelo no las tiene.
- La fecha de creación del repositorio (2026) y la ausencia de descargas o likes indican que es una publicación reciente y sin validación comunitaria.
- No se garantiza compatibilidad con todas las versiones de ONNX Runtime; conviene verificar el opset y los proveedores de ejecución antes de desplegar en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/haotruong-hitlab/fastsam-x-onnx
- Repositorio original de FastSAM: https://github.com/CASIA-IVA-Lab/FastSAM
- Release de Qualcomm AI Hub (qai-hub-models v0.53.1): https://qaihub-public-assets.s3.us-west-2.amazonaws.com/qai-hub-models/models/fastsam_x/releases/v0.53.1/fastsam_x-onnx-float.zip
- ONNX Runtime: https://onnxruntime.ai/
