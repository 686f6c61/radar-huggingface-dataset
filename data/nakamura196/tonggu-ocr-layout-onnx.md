# nakamura196/tonggu-ocr-layout-onnx

## Resumen

TongGuOCR layout ONNX es una conversión a ONNX del detector de líneas de texto del modelo TongGuOCR, desarrollado originalmente por el grupo de investigación de Lianwen Jin (Universidad de Tecnología del Sur de China, según el paper citado). El modelo original es un MLLM (multimodal large language model) orientado a OCR de documentos históricos chinos; esta conversión aísla únicamente el submódulo de detección de líneas de texto (`layout/finetune_infer.pth`), que localiza las líneas de una página de documento histórico chino, incluidas las anotaciones interlineales, sin realizar reconocimiento de texto.

La conversión, no oficial y sin afiliación con los autores originales, está publicada por el usuario nakamura196 bajo licencia Apache-2.0. El detector se ha dividido en tres grafos ONNX (opset 17, float32) que suman unos 123 MB: un extractor de características con backbone HorNet, una cabeza de cajas y una cabeza de máscaras. Es relevante para pipelines de digitalización de patrimonio documental en entornos donde se requiere inferencia en CPU sin dependencias de PyTorch.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector de objetos basado en HorNet backbone con propuestas y RoI pooling rotado (extraído de TongGuOCR) |
| Parametros totales | No disponible (peso de los tres grafos ONNX: 103.822.306 + 8.949.117 + 10.494.202 bytes) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | Float32 únicamente; los pesos no se cuantizaron respecto al original |
| Idiomas soportados | zh (chino, documentos históricos) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (opset 17), tres grafos: `features.onnx`, `box.onnx`, `mask.onnx` |

## Arquitectura y entrenamiento

El detector procede del checkpoint `layout/finetune_infer.pth` de TongGuOCR (revisión `0ead38f11dfcf4bb81aa200f20a413cc027c8575`). La arquitectura emplea un backbone HorNet cuyas llamadas `rfft2`/`irfft2` se han reescrito como productos con matrices de coseno y seno, con una diferencia relativa máxima de 2,4e-6 respecto al original. El pipeline se divide en tres grafos: `features.onnx` recibe una imagen (1, 3, H, W) con H y W múltiplos de 32 y produce mapas de características p2–p5, puntuaciones de propuesta cls0–cls4 y offsets reg0–reg4; `box.onnx` recibe RoIs (N, 256, 7, 7) y devuelve clasificación y regresión de cajas; `mask.onnx` recibe RoIs (N, 256, 14, 14) y devuelve máscaras (N, 1, 28, 28).

Los grafos no detectan líneas por sí solos: la decodificación de propuestas, el RoI pooling rotado, la supresión de cajas rotadas solapadas, el pegado de máscaras y el orden de lectura se ejecutan fuera de ONNX, con una implementación en numpy y OpenCV integrada en Local OCR (PR nakamura196/local-ocr#77). Los pesos no se reentrenaron ni se cuantizaron. El paso que aplana papel curvado no está incluido. No se dispone de detalles sobre el dataset de entrenamiento ni sobre el número de tokens o imágenes utilizadas en el entrenamiento original en la información proporcionada.

## Capacidades

- Detección de líneas de texto en páginas de documentos históricos chinos, incluidas anotaciones interlineales.
- Salida de cajas rotadas y máscaras por línea (grafo `mask.onnx`).
- Orden de lectura de las líneas detectadas (ejecutado fuera de los grafos ONNX).
- Inferencia en CPU mediante ONNX Runtime.
- No realiza reconocimiento de texto (OCR): solo localiza líneas.
- No soporta tool calling, agentes ni razonamiento multi-paso (no es un modelo de lenguaje).
- Soporte multilingüe limitado a chino según la model card.

## Casos de uso

- Digitalización de canon budista xilográfico: el modelo localiza las líneas de cada página escaneada para alimentar posteriormente un motor de OCR; en la validación con 35 páginas encontró 1.323 de 1.325 líneas con IoU ≥ 0,9.
- Pipelines de patrimonio documental en CPU: al ejecutarse con ONNX Runtime sin PyTorch, permite procesar lotes de páginas en servidores sin GPU a unos 2,7 s por página (mediana en CPU de Apple silicon).
- Preprocesado para OCR histórico: la detección de líneas con cajas rotadas y máscaras permite recortar y enderezar líneas antes de pasarlas a un reconocedor, útil en documentos con anotaciones interlineales.
- Integración en Local OCR: la implementación numpy/OpenCV del postprocesado ya está fusionada en el proyecto, por lo que puede usarse como componente de un pipeline OCR local completo.
- Segmentación de layout para indexación de archivos: las máscaras por línea y el orden de lectura permiten construir índices de texto por línea en repositorios digitales.
- Prototipado e investigación en detección de líneas: los tres grafos ONNX con entradas y salidas documentadas facilitan experimentar con postprocesado (supresión rotada, orden de lectura) sin reentrenar.
- Despliegue en dispositivos sin GPU: el tamaño total de 0,1 GB del repositorio y el formato ONNX lo hacen adecuado para entornos de borde con CPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ya que el modelo no es un modelo de lenguaje. La única validación reportada es la comparación con el original:

| Prueba | Resultado |
|---|---|
| Páginas evaluadas | 35 imágenes de un canon budista xilográfico |
| Líneas detectadas por el original | 1.325 |
| Líneas con IoU ≥ 0,9 | 1.323 |
| Líneas con diferencia ≤ 2 px en los cuatro lados | 1.313 |
| Líneas perdidas | 1 línea pequeña |
| Líneas con diferencia | 1 (causa desconocida) |
| Tiempo por página | ~2,7 s (mediana), ONNX Runtime en CPU de Apple silicon |

No probado en Windows, GPU ni otros tipos de documento.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; el modelo está pensado para inferencia en CPU con ONNX Runtime.
- GPU recomendadas: no disponibles; no se ha probado en GPU según la model card.
- Cabe en consumer GPU: no aplica (inferencia en CPU); el tamaño total de los tres grafos es de unos 123 MB en float32.
- Opciones de despliegue: ONNX Runtime; el postprocesado requiere numpy y OpenCV (implementación en nakamura196/local-ocr#77).
- Latencia y throughput estimados: ~2,7 s por página (mediana) en CPU de Apple silicon; no se han publicado datos de throughput en GPU ni en otras plataformas.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada. Como referencia, el modelo base jzzh2004/TongGuOCR es el MLLM completo del que se extrae este detector; esta conversión solo cubre el submódulo de detección de líneas.

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nakamura196/tonggu-ocr-layout-onnx | Detector de líneas ONNX | No disponible | No aplica | Apache-2.0 | Hugging Face |
| jzzh2004/TongGuOCR | MLLM OCR completo | No disponible | No disponible | No disponible | Hugging Face |
| Otros detectores de líneas | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Los tres grafos ONNX no detectan líneas por sí solos: requieren postprocesado externo (decodificación de propuestas, RoI pooling rotado, supresión de cajas rotadas, pegado de máscaras y orden de lectura) implementado en numpy y OpenCV.
- No realiza reconocimiento de texto; solo localiza líneas.
- No se ha probado en Windows, GPU ni en otros tipos de documento distintos del canon budista xilográfico evaluado.
- El paso que aplana papel curvado no está incluido en la conversión.
- La conversión es no oficial y no está afiliada con los autores originales; los pesos no se reentrenaron ni cuantizaron.
- El idioma soportado es únicamente chino (zh), orientado a documentos históricos.
- La licencia Apache-2.0 permite uso comercial, pero debe citarse el paper original y revisarse `THIRD_PARTY_NOTICES.md` y `HorNet-MIT.md`.
- En la validación se perdió una línea pequeña y una línea difirió del original por causa desconocida; el rendimiento en documentos con líneas muy pequeñas o layouts atípicos no está caracterizado.
- Riesgo de alucinación no aplica (no es un modelo generativo), pero sí existe riesgo de falsos positivos/negativos en la detección de líneas.

## Enlaces

- Hugging Face: https://huggingface.co/nakamura196/tonggu-ocr-layout-onnx
- Modelo base: https://huggingface.co/jzzh2004/TongGuOCR
- Paper: https://arxiv.org/abs/2608.07917
- Código original: https://github.com/jzzh2004/TongGuOCR
- Implementación del postprocesado: https://github.com/nakamura196/local-ocr/pull/77
