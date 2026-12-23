# alphaedge-ai/mbart-large-50-ukr-32768

## Resumen

`alphaedge-ai/mbart-large-50-ukr-32768` es una versión recortada (trimmed) de `facebook/mbart-large-50`, el modelo multilingüe seq2seq de traducción de Meta AI. El autor, alphaedge-ai, ha aplicado la técnica de trimming de vocabulario para reducir el tokenizador original de 250.054 tokens a 32.768, lo que rebaja el tamaño del modelo de 611.129.542 a 388.411.392 parámetros (un 36,44 % menos) y el repositorio a 1,6 GB.

El objetivo es obtener un modelo de traducción y generación texto-a-texto optimizado para ucraniano (`uk`) con una huella de memoria mucho menor, manteniendo los 52 códigos de idioma de mBART-50 y el formato original `[lang_code] X [eos]`. Es relevante para despliegues en entornos con VRAM limitada o para servir traducción ucraniano-castellano/inglés sin cargar el modelo completo de 611 M de parámetros.

El modelo base es un transformer encoder-decoder preentrenado con denoising multilingüe; esta variante no añade entrenamiento nuevo, solo recorta el vocabulario mediante minería de tokens sobre 200.000 textos del dataset `lbourdois/fineweb-2-trimming`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (mBART-50) |
| Parametros totales | 388.411.392 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no especificada en la model card; mBART-50 base usa 1024 tokens de posición) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; admite cuantización estándar de transformers) |
| Idiomas soportados | 52 códigos de idioma de mBART-50; optimizado para ucraniano (`uk`) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es la de mBART-50: un transformer encoder-decoder con atención completa, preentrenado por Meta AI mediante denoising de texto multilingüe sobre corpus de 50 idiomas (Tang et al., 2020, arXiv:2008.00401). No se ha realizado fine-tuning adicional en esta variante; el único cambio respecto al modelo original es la reducción del vocabulario.

El trimming se aplica sobre el tokenizador: se minaron 200.000 textos del dataset `lbourdois/fineweb-2-trimming` para identificar los tokens más frecuentes en ucraniano y se conservaron los 32.768 tokens resultantes, junto con los 52 códigos de idioma y el token `<mask>`. La matriz de embeddings y la capa de salida se recortan en consecuencia, lo que explica la reducción del 86,90 % en vocabulario y del 36,44 % en parámetros. No hay datos de RLHF, DPO ni entrenamiento adicional en la información disponible.

## Capacidades

- Generación texto-a-texto (seq2seq) para traducción y tareas de transformación.
- Traducción multilingüe entre los 52 idiomas de mBART-50, con rendimiento optimizado para ucraniano.
- Soporte del formato de prompt original de mBART: `[lang_code] X [eos]`.
- No se documenta soporte de tool calling, function calling ni agentes.
- No se documenta modo thinking, visión ni audio.
- Capacidad multilingüe limitada: la model card advierte que el rendimiento en otros idiomas puede degradarse porque se eliminaron tokens poco frecuentes en ellos.

## Casos de uso

- Traducción ucraniano-castellano en producción: el modelo puede servir como motor de traducción para pares con ucraniano gracias a su vocabulario recortado y su huella de 1,6 GB, adecuado para APIs de traducción con requisitos de memoria moderados.
- Traducción ucraniano-inglés en pipelines de datos: útil para normalizar corpus ucranianos antes de entrenar modelos downstream, con menor coste de carga que el mBART-50 completo.
- Servicio de traducción en edge o contenedores pequeños: al reducir parámetros un 36,44 %, cabe en GPUs consumer y en despliegues con VRAM limitada donde el modelo original no entra.
- Localización de documentación técnica: traducción de manuales y fichas de producto del ucraniano a otros idiomas europeos usando los códigos de idioma de mBART.
- Preprocesado de datasets multilingües: generación de traducciones sintéticas para aumentar datos de entrenamiento en ucraniano.
- Sistemas de atención al cliente en ucraniano: traducción de consultas de usuarios a un idioma pivote para su procesamiento posterior por otro modelo.
- Investigación en compresión de modelos: caso de estudio reproducible de trimming de vocabulario con dataset y blog públicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta estadísticas de tamaño (vocabulario 250.054 → 32.768 tokens; parámetros 611.129.542 → 388.411.392) y afirma que el modelo "debería rendir de forma similar al original" en ucraniano, sin cifras de BLEU, MMLU ni otras métricas.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,55 GB solo de pesos (388 M × 4 bytes), más overhead de activaciones.
- VRAM estimada en fp16/bf16: aproximadamente 0,78 GB de pesos.
- VRAM estimada en int8: aproximadamente 0,39 GB de pesos.
- GPU recomendadas: cualquier GPU consumer con 4 GB o más (RTX 3060, RTX 4060, RTX 4090) es suficiente; A100/H100 no son necesarias.
- Cabe en GPU consumer: sí, en la mayoría de tarjetas con 4 GB o más.
- Opciones de despliegue: transformers (AutoModel/AutoTokenizer según la model card), y en principio vLLM, TGI o llama.cpp si se convierte a los formatos soportados; no se documentan recetas específicas.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Vocabulario | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/mbart-large-50-ukr-32768 | 388.411.392 | 32.768 | no disponible | MIT | Hugging Face |
| facebook/mbart-large-50 | 611.129.542 | 250.054 | 1024 tokens (posición) | MIT | Hugging Face |
| facebook/mbart-large-50-many-to-many-mmt | 611.129.542 | 250.054 | 1024 tokens (posición) | MIT | Hugging Face |
| Helsinki-NLP/opus-mt-uk-es | no disponible | no disponible | no disponible | no disponible | Hugging Face |

La ventaja principal frente a `facebook/mbart-large-50` es el menor tamaño (36,44 % menos parámetros) y la menor huella de memoria; la contrapartida es la pérdida de cobertura léxica en idiomas distintos del ucraniano.

## Limitaciones y advertencias

- Rendimiento degradado en idiomas distintos del ucraniano: la model card advierte explícitamente que los tokens poco frecuentes en otros idiomas fueron eliminados del vocabulario.
- Riesgo de alucinación y errores de traducción propio de modelos seq2seq sin fine-tuning específico de tarea.
- No hay benchmarks publicados que validen la calidad de traducción frente al modelo original.
- La longitud de contexto no está documentada en la model card; se asume la del mBART-50 base (1024 tokens de posición) pero no se confirma.
- Licencia MIT: permite uso comercial, pero conviene revisar las condiciones del modelo base `facebook/mbart-large-50` (también MIT según los metadatos).
- Modelo con muy poca tracción (28 descargas, 0 likes en el momento de la consulta): no hay evidencia comunitaria de uso en producción.
- El pipeline no está declarado en los metadatos del Hub; la model card usa `AutoModel` en lugar de `AutoModelForSeq2SeqLM`, lo que puede requerir ajuste en el código de carga.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/mbart-large-50-ukr-32768
- Modelo base: https://huggingface.co/facebook/mbart-large-50
- Blog de introducción a trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Dataset de minería: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Paper de mBART: https://arxiv.org/abs/2008.00401
