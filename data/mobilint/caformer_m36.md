# mobilint/CAFormer_M36

## Resumen

CAFormer_M36 es un modelo de clasificación de imágenes publicado por Mobilint, derivado de `timm/caformer_m36.sail_in1k` y distribuido en formato ONNX/MXQ para su despliegue en el hardware de aceleración de Mobilint (familia Aries, modo `aries-rb`). Se trata de un modelo cuantizado y compilado para inferencia eficiente, no de un modelo de lenguaje: su única tarea es la clasificación de imágenes en las 1000 clases de ImageNet.

La relevancia de esta ficha radica en que documenta un artefacto de despliegue concreto, con métricas de retención de precisión tras la cuantización (99,35 % de la precisión top-1 original) y una huella muy reducida (88 MB en disco), lo que lo hace adecuado para entornos de borde o aceleradores dedicados. La información disponible es escasa en cuanto a arquitectura detallada y datos de entrenamiento, por lo que varios campos se marcan como no disponibles.

El modelo se ofrece bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones significativas, siempre que se respete la atribución correspondiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CAFormer (ConvNeXt + Transformer híbrido, según el modelo base `timm/caformer_m36.sail_in1k`) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, clasificación de imágenes) |
| Tipos de cuantizacion | Cuantización incluida en el formato MXQv7; modos soportados: `single`, `multi`, `global4`, `global8` |
| Idiomas soportados | no disponible (tarea de visión, sin componente lingüístico) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX / MXQv7 (carpeta `aries-rb/`, 88.093.646 bytes) |

## Arquitectura y entrenamiento

El modelo base `timm/caformer_m36.sail_in1k` pertenece a la familia CAFormer, una arquitectura híbrida que combina bloques convolucionales (estilo ConvNeXt) en las etapas iniciales con bloques de atención tipo Transformer en las etapas posteriores. El sufijo `sail_in1k` indica que fue preentrenado en ImageNet-1k con el esquema de entrenamiento SAIL (Self-supervised pre-training followed by supervised fine-tuning) de la librería `timm`.

Mobilint ha tomado ese checkpoint y lo ha cuantizado y compilado para su runtime y hardware Aries, generando el artefacto MXQv7. La model card no detalla el número de tokens ni la composición del dataset de entrenamiento, ni si hubo etapas de RLHF o DPO (no aplicables a un modelo de visión). La innovación técnica destacable es la propia cuantización: el modelo reporta una retención del 99,35 % de la precisión top-1 respecto al modelo original, lo que indica una pérdida mínima por la compresión.

## Capacidades

- Clasificación de imágenes en las 1000 clases de ImageNet.
- Inferencia en modo `single`, `multi`, `global4` y `global8` (modos de ejecución del runtime de Mobilint).
- Ejecución sobre hardware Aries de Mobilint (carpeta `aries-rb`).
- No soporta generación de texto, razonamiento, código, matemáticas, visión generativa, tool calling ni agentes.
- No dispone de capacidades multilingües ni de modo de razonamiento extendido.

## Casos de uso

- Clasificación de imágenes en producción con acelerador dedicado: el modelo puede desplegarse en el hardware Aries de Mobilint para tareas de etiquetado automático de imágenes con una huella de 88 MB, lo que facilita la integración en dispositivos con recursos limitados.
- Filtrado y moderación de contenido visual: al clasificar imágenes en categorías de ImageNet, puede usarse como primera etapa de un pipeline de moderación para descartar o etiquetar contenido antes de un análisis más profundo.
- Indexación y búsqueda de imágenes: la salida de clasificación permite asignar etiquetas automáticas a grandes volúmenes de imágenes para su posterior búsqueda y organización.
- Control de calidad en líneas de inspección: en entornos industriales, el modelo puede clasificar imágenes de producto para detectar categorías o anomalías básicas, aprovechando su baja latencia en hardware dedicado.
- Preprocesado para pipelines de visión más complejos: como clasificador rápido, puede actuar como router que decida qué modelo más pesado procesar cada imagen según su categoría.
- Investigación y benchmarking de cuantización: el artefacto incluye métricas de retención de precisión y hashes de verificación, lo que lo convierte en un caso de estudio reproducible para evaluar técnicas de cuantización en modelos de visión.

## Benchmarks y rendimiento

| Benchmark | Metrica | Valor | Notas |
|---|---|---|---|
| ImageNet (val, 50.000 muestras) | Top-1 accuracy | 0,84664 | Release check 1.5.1, run `20261205T091501Z-8cf9e2bf` |
| Retención de precision | Top-1 retention | 99,35 % | Respecto al modelo base |

No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el artefacto MXQ ocupa 88 MB en disco, por lo que la memoria en inferencia será del orden de decenas o centenas de MB según el modo de ejecución.
- GPU recomendadas: hardware Aries de Mobilint (carpeta `aries-rb`); no se especifican GPU convencionales.
- Compatibilidad con GPU de consumo: no disponible; el formato MXQv7 está orientado al runtime de Mobilint, no a CUDA genérica.
- Opciones de despliegue: runtime `mobilint` (librería declarada), con los modos `single`, `multi`, `global4` y `global8`. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CAFormer_M36 (este) | no disponible | no aplica | Top-1 0,84664 en ImageNet | Apache 2.0 | Hugging Face (mobilint) |
| timm/caformer_m36.sail_in1k | no disponible | no aplica | no disponible en la información | Apache 2.0 | Hugging Face (timm) |
| Otros clasificadores ImageNet | no disponible | no aplica | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas concretas; la única referencia directa es el modelo base `timm/caformer_m36.sail_in1k`, del que este artefacto es una versión cuantizada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; al estar entrenado en ImageNet, hereda los sesgos de ese dataset.
- Riesgo de alucinación: no aplica en el sentido generativo, pero la clasificación puede ser errónea en imágenes fuera de la distribución de ImageNet.
- Limitaciones de contexto o idioma: no aplica (modelo de visión); no procesa texto.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución; no se identifican restricciones adicionales.
- Caveat para producción: el formato MXQv7 y el runtime `mobilint` limitan el despliegue al hardware Aries; no es un modelo portable a CUDA estándar sin conversión. La información sobre arquitectura, parámetros y entrenamiento es incompleta en la model card.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/CAFormer_M36
- Repositorio de modelos de Mobilint: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/CAFormer_M36
- Librería timm (modelo base): https://github.com/huggingface/pytorch-image-models
