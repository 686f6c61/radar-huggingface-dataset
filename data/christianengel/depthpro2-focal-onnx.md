# christianengel/DepthPro2-focal-ONNX

## Resumen

DepthPro2-focal-ONNX es una exportación no oficial a formato ONNX del modelo apple/DepthPro2-focal, una red neuronal diseñada para estimar la longitud focal (en píxeles) de una fotografía sin necesidad de calibración previa. El modelo original lo desarrolla Apple Machine Learning Research y forma parte de la familia Depth Pro 2, presentada en el artículo arXiv:2611.26603, centrada en estimación de profundidad monocular métrica con consistencia temporal. Esta exportación la mantiene el usuario independiente christianengel y no está afiliada ni respaldada por Apple.

El repositorio incluye, además del grafo de estimación de focal, dos grafos "auto" que encadenan la predicción de focal con los modelos de profundidad DepthPro2-S y DepthPro2-B, de modo que el usuario introduce una imagen RGB y obtiene directamente un mapa de profundidad en metros junto con la focal estimada. Los grafos tienen formas estáticas (480x640 para 4:3 y 384x672 para 16:9), operan en FP16 (con algunas partes en FP32) y están pensados para ejecutarse con ONNX Runtime o TensorRT.

La relevancia de esta ficha radica en que ofrece una vía práctica para desplegar estimación de profundidad métrica y calibración de focal en producción sin depender de PyTorch, con latencias medidas del orden de milisegundos en GPU. La contrapartida es una licencia estrictamente de investigación (Apple AMLR, solo uso no comercial) y una precisión de la focal estimada que se degrada notablemente en primeros planos y ópticas atípicas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer para estimación de profundidad y focal (familia Depth Pro 2); detalles internos no disponibles en la información proporcionada |
| Parametros totales | 23,5 M (red de focal, según la model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión, no de texto) |
| Tipos de cuantizacion | FP32 y FP16 (grafos ONNX estáticos); no se documentan otras cuantizaciones |
| Idiomas soportados | No disponible (modelo de visión, sin procesamiento de lenguaje) |
| Licencia | apple-amlr (Apple Machine Learning Research Model License), solo investigación no comercial |
| Formato de pesos | ONNX (opset 18), formas estáticas; repositorio de 1,0 GB |
| Resolución de entrada | 480x640 (4:3) y 384x672 (16:9), RGB en [0,1], NCHW, sin normalizar externamente |
| Salidas | f_px (focal en píxeles), fov_deg (campo de visión horizontal y vertical), depth_meters (profundidad z en metros) |
| Runtime soportado | ONNX Runtime (CUDA/CPU), TensorRT |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo original más allá de que se trata de la red DepthPro2-focal (23,5 M de parámetros) y de que los modelos de profundidad asociados son DepthPro2-S y DepthPro2-B. La exportación mantiene el tronco en FP16, mientras que la atención del bloque 0, las tablas RoPE, la cabeza de focal y la cabeza de profundidad permanecen en FP32 para preservar precisión numérica.

Entre los cambios introducidos en la exportación destacan: entrada de un solo fotograma sin redimensionado ni recorte interno (las resoluciones de entrada son ya las nativas de la red), normalización ImageNet y conversión de campo de visión a f_px integradas en el grafo, y sustitución de la función 1/tan por cos/sin porque ONNX Runtime no dispone de Tan en CUDA. Los grafos "auto" encadenan la salida de focal con los grafos de profundidad FP16 de DepthPro2-S o B. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO, dado que es un modelo de visión.

## Capacidades

- Estimación de longitud focal en píxeles (f_px) a partir de una imagen RGB, sin calibración de cámara.
- Cálculo del campo de visión horizontal y vertical (fov_deg) derivado de la focal.
- Estimación de profundidad métrica monocular en metros (z-depth), con valor infinito donde la escena es infinitamente lejana.
- Modo "auto": encadenamiento focal + profundidad en un único grafo, con variantes S y B de distinta capacidad.
- Procesamiento de vídeo mediante estrategia de focal fija: estimar f_px en los primeros fotogramas, tomar la mediana y mantenerla constante (Apple usa los primeros 16).
- Ejecución en ONNX Runtime (CUDA y CPU) y TensorRT, con grafos de formas estáticas optimizados.
- No soporta tool calling, agentes, razonamiento multi-turno ni capacidades de lenguaje: es un modelo puramente visual.

## Casos de uso

- Robótica móvil y manipulación: estimar profundidad métrica de la escena para planificación de movimiento y agarre; los grafos auto S/B ofrecen latencias de 7,3 a 10,4 ms por fotograma en TensorRT FP16 sobre RTX 3090, adecuadas para bucles de control en tiempo real.
- Reconstrucción 3D y fotogrametría: obtener mapas de profundidad métricos a partir de imágenes sin datos de calibración, útiles para generar nubes de puntos o mallas en pipelines de investigación.
- Realidad aumentada y efectos visuales: insertar objetos virtuales con escala métrica coherente usando la profundidad estimada y el campo de visión calculado.
- Procesamiento de vídeo con cámara desconocida: estimar la focal en los primeros fotogramas, fijarla por mediana y ejecutar los grafos de solo profundidad para obtener mapas temporales consistentes.
- Despliegue en entornos sin PyTorch: integración en servicios C++/Python mediante ONNX Runtime, con versiones CPU (297,5 ms por fotograma para el grafo de focal FP32) para entornos sin GPU.
- Investigación en visión por computador: banco de pruebas para estudiar el impacto del error de focal en la profundidad (un 17 % de error de focal implica un 17 % de error de profundidad), útil para analizar robustez de métodos de calibración automática.
- Automatización de análisis de imágenes aéreas o de interiores: estimación de profundidad en escenas de escala de habitación, donde la focal estimada se mantiene dentro del 3,4 % de error según las pruebas del autor.

## Benchmarks y rendimiento

Paridad numérica frente a PyTorch FP32 sobre un conjunto de 17 fotogramas (errores del export, no precisión contra verdad de referencia):

| Grafo | Entrada | Precisión | Tamaño (MB) | Error máx. f_px | AbsRel profundidad |
|---|---|---:|---:|---:|---:|
| focal | 480x640 | FP32 | 95 | 0,01 % | - |
| focal_fp16 | 480x640 | FP16 | 53 | 0,02 % | - |
| auto_s_fp16 | 480x640 | FP16 | 104 | 0,02 % | 0,0008 |
| auto_b_fp16 | 480x640 | FP16 | 252 | 0,02 % | 0,0007 |
| focal (384x672) | 384x672 | FP32 | 95 | 0,02 % | - |
| auto_b_fp16 (384x672) | 384x672 | FP16 | 252 | 0,12 % | 0,0009 |

Precisión de la focal estimada frente a cámaras calibradas (sin distorsión):

| Cámara | fx calibrada | fx estimada | Error |
|---|---:|---:|---:|
| Cenital, vista de habitación, 1920x1080 | 445,8 | 430,7 | -3,4 % |
| Muñeca, primer plano de pinza y mesa, 640x480 | 557,2 | 460,6 | -17,3 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, etc.) en la información disponible, al no ser aplicables a un modelo de visión.

## Requisitos de hardware

- VRAM pico medida en RTX 3090 a 480x640: 540 MB (focal ORT CUDA FP16), 800 MB (auto S), 1314 MB (auto B); con TensorRT, 434 MB (focal), 534 MB (auto S) y 750 MB (auto B).
- Cabe holgadamente en GPUs de consumo: cualquier tarjeta con 2 GB o más de VRAM (RTX 3060, RTX 4090, etc.) puede ejecutar los grafos auto B en FP16.
- GPU recomendadas: RTX 3090 o superior para latencias de referencia; H100/A100 no son necesarias, pero reducen latencia adicionalmente.
- CPU: el grafo de focal FP32 tarda 297,5 ms por fotograma en ORT CPU; viable para procesamiento por lotes no interactivo.
- Despliegue: ONNX Runtime (CUDAExecutionProvider o CPUExecutionProvider) y TensorRT (motores FP16). No se mencionan vLLM, llama.cpp ni Ollama, al no ser un modelo de lenguaje.
- Throughput estimado (RTX 3090, un fotograma por llamada, de array host a array host): focal 7,7 ms (ORT CUDA) y 3,3 ms (TensorRT); auto S 16,2 ms y 7,3 ms; auto B 22,6 ms y 10,4 ms.

## Comparativa con modelos similares

| Modelo | Parámetros | Entrada | Salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DepthPro2-focal-ONNX (este) | 23,5 M (focal) | 480x640 / 384x672 | f_px, fov, profundidad | apple-amlr (solo investigación) | ONNX en HF |
| DepthPro2-S-ONNX | No disponible | No disponible | Profundidad | apple-amlr | ONNX en HF |
| DepthPro2-B-ONNX | No disponible | No disponible | Profundidad | apple-amlr | ONNX en HF |
| apple/DepthPro2-focal (original) | 23,5 M | No disponible | f_px, fov | apple-amlr | PyTorch en HF |

Las alternativas S y B del mismo autor no estiman focal: requieren pasar fx calibrada, lo que las hace más rápidas y más precisas cuando existe calibración. No se dispone de datos de otros modelos comparables de estimación de focal en la información proporcionada.

## Limitaciones y advertencias

- Licencia apple-amlr: uso exclusivamente de investigación y académico no comercial; los pesos son un "Model Derivative" de Apple y no se permite uso comercial sin licencia adicional.
- Exportación no oficial: no está afiliada ni respaldada por Apple; posibles divergencias futuras respecto al modelo original.
- La focal estimada puede fallar en primeros planos y ópticas atípicas: el error medido llega al -17,3 % en una cámara de muñeca con vista cercana, y ese error se propaga linealmente a la profundidad.
- Formas de entrada estáticas: solo 480x640 y 384x672; imágenes de otras proporciones deben redimensionarse y recortarse externamente (véase example.py), lo que puede alterar la focal efectiva si no se gestiona con cuidado.
- Sin capacidades de lenguaje, tool calling ni agentes: no es un modelo de propósito general.
- No se documentan sesgos específicos, pero al ser un modelo de visión entrenado con datos no descritos en la información disponible, el comportamiento en dominios fuera de distribución (microscopía, satélite, visión nocturna) no está caracterizado.
- En vídeo, la focal fija estimada en los primeros fotogramas puede desviarse si hay zoom o cambio de óptica durante la secuencia.
- Para cámaras calibradas se recomienda usar DepthPro2-S-ONNX o B-ONNX pasando fx: una focal medida es más fiable y el grafo es más rápido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/christianengel/DepthPro2-focal-ONNX
- Demo en el navegador (Space): https://huggingface.co/spaces/christianengel/DepthPro2-ONNX
- Modelo base de focal: https://huggingface.co/apple/DepthPro2-focal
- Modelo de profundidad S: https://huggingface.co/christianengel/DepthPro2-S-ONNX
- Modelo de profundidad B: https://huggingface.co/christianengel/DepthPro2-B-ONNX
- Código de exportación: https://github.com/protortyp/depthpro2-onnx
- Artículo: arXiv:2611.26603, "Depth Pro 2: Sharp and Temporally Consistent Metric Monocular Depth" (Hu et al., 2026)
