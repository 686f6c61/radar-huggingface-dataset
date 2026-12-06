# FluidInference/gliner2-5-decide-coreml

## Resumen

GLiNER2.5-Decide para Core ML es una exportación optimizada del modelo de clasificación de texto fastino/GLiNER2.5-Decide, convertida por Fluid Inference para su ejecución nativa en Apple Silicon mediante Core ML. El modelo original, desarrollado por Fastino bajo licencia Apache-2.0, está diseñado para tareas de clasificación zero-shot: dado un texto y un conjunto de etiquetas definidas en tiempo de inferencia, el modelo devuelve la probabilidad de cada etiqueta. Esta versión Core ML exporta únicamente la ruta de clasificación (encoder DeBERTa-v3-large más clasificador de etiquetas compartido), omitiendo las cabezas de span y de conteo del modelo original.

La relevancia de esta conversión radica en que permite ejecutar un modelo de 436 millones de parámetros exportados directamente en hardware Apple (M-series) sin necesidad de cargar pesos de PyTorch, con latencias de decenas de milisegundos. El paquete soporta hasta cuatro cabezas de decisión simultáneas sobre el mismo texto (por ejemplo, intención, urgencia y ruta), lo que lo hace adecuado para pipelines de clasificación multi-etiqueta en producción.

La exportación se ofrece en tres precisiones (fp16, w8 y lut6) con distintos tamaños y latencias, y se distribuye en paquetes de forma fija según la longitud de contexto (128, 256 o 512 tokens). Es una pieza de infraestructura para despliegue en dispositivos Apple, no un modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder DeBERTa-v3-large con clasificador de etiquetas compartido (ruta de clasificación de GLiNER2.5-Decide) |
| Parametros totales | 436.022.273 (parámetros exportados) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Fija por paquete: 128, 256 o 512 tokens |
| Tipos de cuantizacion | fp16, w8 (compresión lineal weight-only), lut6 (paletización LUT de 6 bits por tensor) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Core ML (.mlpackage), generado con coremltools |
| Cabezas de decisión | Hasta 4 cabezas × hasta 32 etiquetas por llamada |
| Modelo base | fastino/GLiNER2.5-Decide (revisión 65624f1a0265b3f612bae66a2685a06b94a68a9d) |
| Tamaño del repo | 1,8 GB |
| Pipeline | text-classification |

## Arquitectura y entrenamiento

El modelo subyacente es GLiNER2.5-Decide, de Fastino, construido sobre un encoder DeBERTa-v3-large. La ruta de clasificación exportada a Core ML incluye el encoder completo y un clasificador de etiquetas compartido que puntúa marcadores de etiqueta insertados en el esquema de entrada. El host tokeniza el esquema con el procesador GLiNER2 original y pasa las posiciones de cada marcador de etiqueta (`marker_indices`) junto con el texto; el paquete devuelve logits por cabeza. Las cabezas de etiqueta única usan softmax y las multi-etiqueta usan sigmoid con umbral `cls_threshold`, replicando el comportamiento de `classify_text` del modelo original.

La conversión a Core ML fue realizada por Fluid Inference. El script `convert-coreml.py` verifica la envoltura de exportación contra los logits nativos (diferencia de 4,8e-7) y el paquete convertido contra la clasificación nativa. No se dispone de información sobre el dataset de entrenamiento original, el número de tokens ni si hubo RLHF/DPO en la información proporcionada. La innovación técnica destacable es la exportación de forma fija con compresión weight-only (w8 y lut6) que reduce el tamaño de descarga sin acelerar la inferencia, y la verificación de equivalencia funcional entre el paquete Core ML y el checkpoint nativo en el split de desarrollo de Fast Decisions.

## Capacidades

- Clasificación de texto zero-shot: clasifica texto contra etiquetas definidas en tiempo de inferencia, sin reentrenamiento.
- Clasificación multi-cabeza: hasta cuatro cabezas de decisión simultáneas sobre el mismo texto (por ejemplo, intención, urgencia, ruta, sentimiento).
- Etiqueta única y multi-etiqueta: softmax para cabezas de etiqueta única, sigmoid con umbral configurable para cabezas multi-etiqueta.
- Hasta 32 etiquetas por cabeza en los paquetes L256 y L512; hasta 8 etiquetas por cabeza en L128.
- Ejecución nativa en Apple Silicon mediante Core ML, sin cargar pesos de PyTorch en el runtime.
- No incluye generación de texto, razonamiento generativo, código, matemáticas, visión ni tool calling: es exclusivamente un modelo de clasificación.
- No se documentan capacidades multilingües en la información disponible.

## Casos de uso

- Clasificación de intención en atención al cliente: el modelo recibe el mensaje del usuario y un conjunto de intenciones (por ejemplo, transferencia pendiente, cancelación, alta de beneficiario, tarjeta perdida) y devuelve la probabilidad de cada una en una sola llamada, con latencia de decenas de milisegundos en un M5 Pro.
- Enrutamiento de tickets de soporte: con dos cabezas simultáneas (categoría y urgencia) se puede dirigir cada ticket al equipo adecuado y priorizarlo, usando el paquete L256 que cubre el 95% de las cabezas de Fast Decisions.
- Análisis de sentimiento y aspectos en reseñas de producto: una cabeza de sentimiento (positivo, negativo, mixto, neutro) y una cabeza multi-etiqueta de aspectos (batería, teclado, pantalla, precio) con umbral configurable, como muestra el ejemplo de la model card.
- Moderación de contenido en aplicaciones locales: clasificación de textos contra etiquetas de política (spam, ofensivo, seguro) ejecutada en el dispositivo, sin enviar datos a servidores externos.
- Procesamiento de documentos en el dispositivo: clasificación de fragmentos de texto contra esquemas de campos o categorías documentales en aplicaciones macOS/iOS, aprovechando la compilación Core ML y la ausencia de dependencia de PyTorch.
- Clasificación por lotes en pipelines de datos: dado que el paquete L512 cubre el 100% de las cabezas de Fast Decisions y mantiene la precisión nativa (62,93% en fp16), puede integrarse en procesos de etiquetado automático de datasets o de validación de esquemas.

## Benchmarks y rendimiento

Resultados en el split de desarrollo de Fast Decisions (revisión 1a33070c, 17 dominios × 100 filas, 2.900 cabezas, protocolo del dataset card: una llamada por cabeza, coincidencia exacta de conjunto, media de las 17 precisiones por dominio). El bucket de 512 tokens cubre todas las filas.

| Paquete (L512) | Tamaño | Media | Pooled | Cabezas cambiadas vs nativo |
|---|---:|---:|---:|---:|
| PyTorch nativo | — | 62,93% | 61,38% | — |
| fp16 | 936 MB | 62,93% | 61,38% | 0 |
| w8 | 477 MB | 63,01% | 61,52% | 7 |
| lut6 | 361 MB | 63,03% | 61,52% | 42 |

El 60,2% publicado en la model card original corresponde al split de test reservado (300 filas por dominio, no público); la model card pide no reportar los resultados del split de desarrollo como benchmark. La tabla anterior demuestra que los paquetes Core ML reproducen el checkpoint nativo en el split público.

Latencias p50 de 100 llamadas `predict` en Python para una petición de tres cabezas con `compute_units=ALL` en un M5 Pro con macOS 27.0, tras 10 calentamientos:

| Bucket | Tokens | Cabezas × etiquetas | Cobertura Fast Decisions | fp16 | w8 | lut6 |
|---|---:|---:|---:|---:|---:|---:|
| L128_H4_K8 | 128 | 4 × 8 | 10,7% | 8,2 ms | 10,1 ms | 9,9 ms |
| L256_H4_K32 | 256 | 4 × 32 | 95,0% | 14,7 ms | 20,6 ms | 17,6 ms |
| L512_H4_K32 | 512 | 4 × 32 | 100% | 44,0 ms | 42,9 ms | 62,9 ms |

Verificación de equivalencia en las primeras 20 filas por dominio que caben en cada bucket: fp16 173/173 y 345/345; w8 172/173 y 345/345; lut6 169/173 y 342/345. Con `CPU_AND_NE` la latencia es mucho mayor (689 ms frente a 14,7 ms p50 para fp16 L256), por lo que se recomienda `ALL`.

## Requisitos de hardware

- Ejecución exclusiva en Apple Silicon mediante Core ML; no hay soporte para GPU NVIDIA ni otros aceleradores en esta exportación.
- VRAM equivalente: no aplica; el modelo se ejecuta en memoria unificada del chip Apple. Tamaños de paquete: fp16 936 MB, w8 477 MB, lut6 361 MB (bucket L512).
- Hardware de referencia: M5 Pro con macOS 27.0. No se han publicado mediciones en otros chips M-series en la información disponible.
- Cabe en cualquier Mac con Apple Silicon; el paquete L128 fp16 (8,2 ms p50) es el más ligero en cómputo para tareas con textos cortos.
- Despliegue: runtime Python propio (`runtime.py`) que carga solo los ficheros del tokenizador y el paquete Core ML, sin pesos de PyTorch. No se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a este formato.
- Al descargar con `huggingface_hub.snapshot_download`, pasar `local_dir=` para materializar los paquetes, ya que la compilación Core ML rechaza los ficheros simbólicos de la caché por defecto del Hub.
- Las peticiones que exceden la longitud del bucket lanzan `ValueError`; no hay truncado automático.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Precisión Fast Decisions (dev) |
|---|---:|---|---|---|---:|
| GLiNER2.5-Decide (nativo PyTorch) | 436 M exportados | Variable | PyTorch | Apache-2.0 | 62,93% |
| Este paquete (Core ML fp16 L512) | 436 M exportados | 512 tokens fijos | Core ML | Apache-2.0 | 62,93% |
| Este paquete (Core ML lut6 L512) | 436 M exportados | 512 tokens fijos | Core ML | Apache-2.0 | 63,03% |

No se dispone de datos de otros modelos de clasificación zero-shot comparables en la información proporcionada. La comparativa relevante es entre el checkpoint nativo y sus exportaciones Core ML, que reproducen la precisión del original con reducciones de tamaño de hasta el 61% (lut6 frente a fp16).

## Limitaciones y advertencias

- Solo cubre la ruta de clasificación: las cabezas de span y de conteo del modelo original no están exportadas, por lo que no puede usarse para extracción de entidades ni conteo.
- Longitud de contexto fija por paquete (128, 256 o 512 tokens); los textos que exceden el bucket lanzan una excepción y deben gestionarse en el host.
- El paquete L128 solo admite 4 cabezas × 8 etiquetas y cubre el 10,7% de las cabezas de Fast Decisions; para cobertura completa se necesita L512.
- lut6 cambia 42 cabezas de decisión respecto al nativo y pierde aproximadamente 4 puntos en `paper_field` en la variante LUT4 descartada; aunque lut6 mantiene la media, conviene validar en el dominio concreto antes de producción.
- w8 y lut6 son compresión weight-only: reducen el tamaño de descarga pero no aceleran la inferencia (lut6 es incluso más lento que fp16 en L512: 62,9 ms frente a 44,0 ms).
- El 60,2% publicado corresponde a un split de test no público; los resultados del split de desarrollo no deben presentarse como benchmark oficial.
- No se documentan sesgos, riesgo de alucinación (el modelo no genera texto) ni limitaciones idiomáticas en la información disponible; los idiomas soportados figuran como no disponibles.
- Restricción de plataforma: requiere Apple Silicon y Core ML; no es desplegable en servidores Linux con GPU sin reconvertir el modelo.
- Licencia Apache-2.0, que permite uso comercial con las obligaciones habituales de atribución y aviso de licencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FluidInference/gliner2-5-decide-coreml
- Modelo base: https://huggingface.co/fastino/GLiNER2.5-Decide
- Dataset de evaluación Fast Decisions: https://huggingface.co/datasets/fastino/fast-decisions
