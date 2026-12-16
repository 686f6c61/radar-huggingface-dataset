# mobilint/YOLOv5l

## Resumen

`mobilint/YOLOv5l` es una versión cuantizada y empaquetada del detector de objetos YOLOv5l de Ultralytics, distribuida por Mobilint para su ejecución sobre aceleradores de la familia Aries (etiqueta `aries-rb`). No se trata de un modelo de lenguaje, sino de un modelo de visión por computador para detección de objetos en imágenes, exportado en el formato propietario MXQv7 y con soporte declarado para los modos de núcleo `single`, `multi`, `global4` y `global8`.

El repositorio ocupa 0,4 GB y contiene el artefacto `aries-rb/` generado por la comprobación de release 1.5.1, con un fichero MXQ de 49 046 662 bytes (SHA-256 `716a53b0b3a26e05e6943f1ed21c2ba6222d3ee4e216e9063c179cee13bc44f6`). La evaluación publicada sobre COCO val2017 (5000 muestras) reporta un mAP@[0.5:0.95] de 0,4823, con una retención del 98,59 % respecto al modelo de referencia.

Su relevancia es acotada pero concreta: sirve como referencia reproducible de despliegue de YOLOv5l cuantizado en hardware Aries de Mobilint, con metadatos de evaluación verificables (hashes de anotaciones y de lista de muestras) y soporte multi-modo de compilación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv5l (detector de objetos de una etapa, familia YOLOv5 de Ultralytics) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | cuantización incluida en el artefacto MXQv7; esquema exacto no disponible |
| Idiomas soportados | no disponible (etiquetas de clase COCO en inglés) |
| Licencia | GPL-3.0 |
| Formato de pesos | MXQv7 (formato propietario de Mobilint); etiqueta `onnx` en el repo |
| Tamano del artefacto | 49 046 662 bytes (MXQ); repo completo 0,4 GB |
| Resolución de entrada | no disponible |
| Clases | 80 clases de COCO (inferido del protocolo de evaluación `coco/coco-bbox-map@1`) |
| Modos de núcleo soportados | `single`, `multi`, `global4`, `global8` |
| Versión de release | 1.5.1 (run `20261205T102850Z-ce8ba7cb`, toolchain `2ce0bc8a4676`) |

## Arquitectura y entrenamiento

YOLOv5l es la variante grande de la familia YOLOv5 de Ultralytics: un detector de objetos de una sola etapa basado en una red backbone CSPDarknet con cuello PANet y cabeza de detección anclada, que predice cajas delimitadoras y clases en una pasada. El modelo base es `Ultralytics/YOLOv5`; Mobilint no ha reentrenado desde cero, sino que ha cuantizado y compilado el modelo para su acelerador Aries, según indica `base_model_relation: quantized`.

Los detalles de entrenamiento del modelo original (número de épocas, composición del dataset, aumentos de datos, función de pérdida) no se documentan en esta ficha. La información disponible se limita al proceso de compilación y verificación: el artefacto se generó con la release check 1.5.1, con `inference_scheme: all`, y se validó sobre COCO val2017 completo (5000 muestras) usando el protocolo `coco/coco-bbox-map@1`. La retención de precisión tras la cuantización es del 98,59 % en mAP@[0.5:0.95], lo que indica una degradación mínima respecto al modelo original.

## Capacidades

- Detección de objetos en imágenes con cajas delimitadoras y etiquetas de clase sobre las 80 categorías de COCO.
- Inferencia en cuatro modos de núcleo (`single`, `multi`, `global4`, `global8`), lo que permite ajustar el reparto de cómputo en el acelerador Aries.
- Ejecución compilada para hardware Aries mediante el formato MXQv7 y la librería `mobilint`.
- No soporta generación de texto, razonamiento, código, matemáticas, visión-lenguaje, tool calling ni agentes: es exclusivamente un detector de objetos.
- No se documentan capacidades multilingües ni modos especiales (thinking, audio, etc.).

## Casos de uso

- Detección de objetos en flujos de videovigilancia en el borde: el modelo puede procesar fotogramas en un acelerador Aries con los modos `single` o `multi`, ofreciendo detección de personas y vehículos con latencia baja y sin depender de GPU de propósito general.
- Automatización industrial y control de calidad: inspección de piezas en líneas de producción usando las clases COCO como aproximación o como base para fine-tuning posterior; el formato MXQ permite desplegar en dispositivos embebidos con acelerador Aries.
- Análisis de imágenes en vehículos o robótica: detección de peatones, señales y obstáculos en plataformas con presupuesto térmico reducido, aprovechando los modos `global4`/`global8` para ajustar el rendimiento energético.
- Procesamiento por lotes de imágenes en servidor: evaluación masiva de datasets o pipelines de anotación asistida, con el modelo ejecutándose en hardware Aries dedicado.
- Prototipado de sistemas de conteo y seguimiento: combinado con un tracker externo (por ejemplo, ByteTrack), el detector sirve como etapa de percepción en aplicaciones de aforo o análisis de tráfico.
- Referencia de despliegue cuantizado: como ejemplo reproducible de cómo cuantizar y compilar un YOLOv5l para Aries, útil para equipos que quieran portar sus propios modelos a esa plataforma.

## Benchmarks y rendimiento

Evaluación publicada en la model card sobre COCO val2017 (5000 muestras), protocolo `coco/coco-bbox-map@1`:

| Metrica | Valor |
|---|---|
| mAP@[0.5:0.95] | 0,4823 |
| Retencion respecto al modelo de referencia | 98,59 % |
| Dataset | COCO val2017 (5000 muestras) |
| Release check | 1.5.1 (run `20261205T102850Z-ce8ba7cb`) |

No se han publicado en la información disponible resultados de otros benchmarks (mAP@0.5, latencia, throughput) ni comparativas con modelos alternativos.

## Requisitos de hardware

- Hardware objetivo: aceleradores Aries de Mobilint (etiqueta `aries-rb`); no se documenta soporte para GPU NVIDIA, CPU ni otros aceleradores.
- VRAM estimada: no disponible; el artefacto MXQ ocupa 49 046 662 bytes, pero el consumo en memoria del acelerador no se especifica.
- GPU recomendadas: no aplica; el modelo está compilado para Aries, no para CUDA.
- Compatibilidad con GPU de consumo: no disponible; el formato MXQv7 es propietario y no se distribuye en GGUF, safetensors ni ONNX listo para ejecutar en RTX 4090 u otras consumer GPU.
- Opciones de despliegue: librería `mobilint` con el runtime de Aries; no se documenta soporte en vLLM, llama.cpp, Ollama ni TGI (son herramientas de LLM y no aplican).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mobilint/YOLOv5l | no disponible | no aplica | mAP@[0.5:0.95] 0,4823 en COCO val2017 | GPL-3.0 | Hugging Face, formato MXQv7 para Aries |
| Ultralytics/YOLOv5 (YOLOv5l original) | no disponible en esta ficha | no aplica | referencia de la que deriva la retención del 98,59 % | GPL-3.0 | GitHub de Ultralytics, pesos PyTorch |
| YOLOv8l (Ultralytics) | no disponible en esta ficha | no aplica | no disponible en esta ficha | GPL-3.0 | Ultralytics |
| YOLOv5m / YOLOv5s | no disponible en esta ficha | no aplica | no disponible en esta ficha | GPL-3.0 | Ultralytics |

La comparativa se limita a señalar que el modelo es una variante cuantizada del YOLOv5l original; no se dispone de datos de rendimiento de las alternativas en la información proporcionada.

## Limitaciones y advertencias

- Licencia GPL-3.0: el uso comercial exige cumplir las obligaciones de copyleft de la GPL, lo que puede ser restrictivo para productos propietarios.
- Formato propietario MXQv7: el modelo solo es ejecutable con el runtime de Mobilint para Aries; no es portable a GPU NVIDIA, CPU u otros aceleradores sin reconversión.
- Solo 80 clases de COCO: no detecta categorías fuera de ese conjunto sin fine-tuning.
- Sesgos del dataset COCO: el modelo hereda los sesgos de COCO en cuanto a distribución geográfica, demografía de personas y contextos representados.
- Riesgo de falsos positivos y negativos en escenas con oclusión, objetos pequeños o condiciones de iluminación adversas, habitual en detectores de una etapa.
- No se documentan detalles de cuantización (bits, calibración), lo que dificulta estimar el impacto en precisión fuera del conjunto de evaluación publicado.
- El repositorio tiene 4 descargas y 0 likes: es un artefacto de publicación reciente y con poca validación comunitaria.
- No se documenta soporte multilingüe ni metadatos de idioma; las etiquetas de clase están en inglés.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/YOLOv5l
- Repositorio de artefactos de Mobilint (arxiv): https://github.com/mobilint/mblt-model-arxiv/tree/main/models/object_detection/YOLOv5l
- Código fuente de YOLOv5 (Ultralytics): https://github.com/ultralytics/yolov5
- Modelo base: https://huggingface.co/Ultralytics/YOLOv5
