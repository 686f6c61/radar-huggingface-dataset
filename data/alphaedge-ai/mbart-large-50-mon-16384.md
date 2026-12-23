# alphaedge-ai/mbart-large-50-mon-16384

## Resumen
`mbart-large-50-mon-16384` es una variante "trimmed" (podada) de `facebook/mbart-large-50`, desarrollada por el usuario `alphaedge-ai` y optimizada para el idioma mongol (`mn`) mediante reducción del vocabulario. El modelo conserva la arquitectura mBART-50 original (transformer encoder-decoder seq2seq) pero reduce el vocabulario de 250.054 a 16.384 tokens, lo que elimina el 93,45% de las entradas del vocabulario y reduce el tamaño del modelo un 39,19% (de 611.129.542 a 371.617.792 parámetros).

La motivación es reducir la huella de memoria y el coste computacional para despliegues centrados en mongol, manteniendo un rendimiento esperado similar al modelo original en ese idioma. Se conservan los 52 códigos de idioma de mBART-50 y el token `<mask>`, con el formato de tokenizer original (`[lang_code] X [eos]`). El modelo se publica bajo licencia MIT y está pensado para tareas de generación texto-a-texto (traducción, resumen, etc.) en mongol.

La relevancia actual es práctica: permite desplegar un modelo multilingüe de traducción de tamaño medio en hardware más modesto cuando el caso de uso está acotado a un solo idioma, a costa de perder capacidad en el resto de idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (mBART-50) |
| Parametros totales | 371.617.792 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (mBART-50 original: 1024 tokens) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion posterior posible con herramientas estándar) |
| Idiomas soportados | `mn` (mongol); se conservan los 52 códigos de idioma de mBART-50 pero el rendimiento en otros idiomas puede degradarse |
| Licencia | MIT |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento
El modelo hereda la arquitectura de `facebook/mbart-large-50`: un transformer encoder-decoder de tipo seq2seq con 12 capas en encoder y 12 en decoder, dimensión oculta 1024 y 16 cabezas de atención (configuración estándar de mBART-large). La innovación respecto al modelo base es la poda de vocabulario ("trimming"): se seleccionaron 16.384 tokens representativos para mongol a partir de 200.000 textos del dataset `lbourdois/fineweb-2-trimming`, eliminando el resto del vocabulario original de 250.054 tokens.

No se ha realizado un reentrenamiento completo del modelo; se trata de una reducción de la matriz de embeddings y de la capa de salida (lm_head), manteniendo los pesos del resto de capas del modelo base. El modelo base mBART-50 fue preentrenado con un objetivo de denoising (span masking) sobre corpus multilingües y posteriormente afinado para traducción multilingüe. No se dispone de información sobre RLHF, DPO ni datos adicionales de ajuste en esta variante podada.

## Capacidades
- Generación texto-a-texto (seq2seq): traducción, paráfrasis, resumen y reescritura.
- Traducción entre mongol y los idiomas cubiertos por los códigos de idioma de mBART-50 (con rendimiento esperado óptimo solo en mongol).
- Soporte del formato de prompt de mBART: `[lang_code] texto [eos]`, lo que permite controlar el idioma de salida.
- Capacidad de enmascarado (`<mask>`) heredada del preentrenamiento.
- No dispone de tool calling, function calling, modo de razonamiento explícito, visión ni audio.
- Capacidad multilingüe nominal (52 códigos de idioma), pero degradada fuera del mongol por la poda del vocabulario.

## Casos de uso
- Traducción automática mongol-español o mongol-inglés en producción: el modelo puede recibir texto en mongol con el código de idioma correspondiente y generar la traducción, con una huella de memoria un 39% menor que el mBART-50 completo, lo que abarata el despliegue en infraestructura compartida.
- Traducción de documentación técnica y manuales al mongol: su contexto de 1024 tokens (heredado) permite procesar párrafos completos y mantener coherencia terminológica dentro de cada segmento.
- Localización de interfaces y contenidos web: integrable en pipelines de CI/CD que traduzcan cadenas de recursos (JSON, PO) al mongol antes de cada release.
- Procesamiento de contenido generado por usuarios en mongol: normalización, resumen o reescritura de reseñas y comentarios en plataformas con audiencia mongolohablante.
- Sistemas de atención al cliente en mongol: generación de respuestas o resúmenes de conversaciones multi-turno (procesadas por segmentos de hasta 1024 tokens) en un modelo desplegable en una sola GPU consumer.
- Investigación en PLN de bajos recursos: punto de partida ligero para fine-tuning en tareas downstream en mongol (clasificación, extracción, generación) con menor coste de entrenamiento que el modelo completo.
- Evaluación comparativa de técnicas de trimming: referencia reproducible para medir la pérdida de calidad al reducir el vocabulario en un modelo multilingüe.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta métricas de tamaño (vocabulario y parámetros) y no incluye evaluaciones de BLEU, MMLU ni otras tareas.

## Requisitos de hardware
- VRAM estimada para inferencia en fp32: aproximadamente 1,5 GB solo de pesos (371,6 M parámetros × 4 bytes), más overhead de activaciones y KV cache.
- VRAM estimada en fp16/bf16: aproximadamente 750 MB de pesos, más overhead; cómodo en GPUs de 4-8 GB.
- VRAM estimada en int8: aproximadamente 370 MB de pesos.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; también cabe en CPU para inferencia por lotes pequeños.
- GPUs de datacenter (A100, H100) no son necesarias; el modelo es pequeño para ese hardware y se desaprovecharía.
- Opciones de despliegue: `transformers` (Python), servidores de inferencia compatibles con `text2text-generation` (por ejemplo, TGI o endpoints de Hugging Face), y exportación a ONNX para despliegue en CPU.
- Latencia y throughput estimados: no disponibles en la información proporcionada; al ser un modelo de ~372 M parámetros, la latencia por petición en GPU consumer debería ser de decenas de milisegundos para secuencias cortas, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Vocabulario | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `alphaedge-ai/mbart-large-50-mon-16384` | 371,6 M | 16.384 | no disponible (base: 1024) | MIT | Hugging Face |
| `facebook/mbart-large-50` | 611,1 M | 250.054 | 1024 | MIT | Hugging Face |
| `facebook/mbart-large-50-many-to-many-mmt` | ~611 M | 250.054 | 1024 | MIT | Hugging Face |
| `Helsinki-NLP/opus-mt-mn-en` (referencia de traducción mongol-inglés) | ~77 M | específico del par | 512 aprox. | CC-BY-4.0 (según modelo) | Hugging Face |

El modelo podado ofrece un 39% menos de parámetros que mBART-large-50 con la misma arquitectura, a cambio de perder cobertura léxica fuera del mongol. Frente a modelos de traducción específicos de par (como los de Helsinki-NLP), es más grande pero conserva la flexibilidad multilingüe nominal y el formato de prompt de mBART.

## Limitaciones y advertencias
- La poda del vocabulario elimina tokens poco frecuentes en mongol; el rendimiento en otros idiomas distintos del mongol puede degradarse significativamente respecto al modelo original.
- No hay benchmarks publicados que cuantifiquen la pérdida de calidad frente a `facebook/mbart-large-50`; la afirmación de "rendimiento similar" es una expectativa del autor, no un resultado medido.
- Riesgo de alucinación inherente a los modelos seq2seq de traducción/generación, especialmente en entradas fuera de dominio o con vocabulario técnico no cubierto.
- La longitud de contexto no está documentada explícitamente en la model card; se asume la del modelo base (1024 tokens), pero conviene verificarla antes de usarlo en producción con secuencias largas.
- Licencia MIT: permite uso comercial sin restricciones, pero el modelo base `facebook/mbart-large-50` también es MIT, por lo que no hay conflicto de licencias conocido.
- El modelo tiene muy poca tracción en el Hub (26 descargas, 0 likes, creado en marzo de 2026): no hay evidencia comunitaria de calidad ni mantenimiento continuado.
- No incluye pipeline declarado en el Hub (`pipeline: no disponible`), lo que puede requerir configuración manual al cargarlo.
- La fecha de actualización (diciembre de 2026) es posterior a la de creación, pero no se documentan cambios entre versiones.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/mbart-large-50-mon-16384
- Modelo base: https://huggingface.co/facebook/mbart-large-50
- Dataset de minería: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper de mBART-50: https://arxiv.org/abs/2008.00401
