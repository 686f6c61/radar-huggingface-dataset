# alphaedge-ai/mmBERT-small-min-32768

## Resumen

mmBERT-small-min-32768 es un modelo encoder multilingüe derivado de jhu-clsp/mmBERT-small, especializado mediante reducción de vocabulario (trimming) para el idioma minangkabau. Lo publica alphaedge-ai como una versión cuantizada/recortada del modelo base, reduciendo el tamaño de 140.493.696 a 51.940.224 parámetros (un 63,03% menos) y el vocabulario de 256.000 a 25.392 tokens (un 90,08% menos). El resultado es un modelo de extracción de características y fill-mask con una huella de memoria mucho menor, adecuado para despliegue en entornos con recursos limitados.

La reducción de vocabulario se realizó con el método de trimming sobre un corpus de minería de 200.000 textos de minangkabau del dataset lbourdois/fineweb-2-trimming. Aunque el nombre del repositorio indica 32768, el vocabulario final tiene 25.392 tokens porque el corpus solo contenía 22.418 tokens distintos, a los que se añadieron los tokens especiales, los tokens de fallback de bytes y los tokens intermedios de merge BPE necesarios.

Su relevancia radica en que permite ejecutar un encoder multilingüe moderno en escenarios de baja latencia y poca memoria para una lengua de bajos recursos como el minangkabau, manteniendo la arquitectura y el comportamiento del modelo original para ese idioma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) |
| Parametros totales | 51.940.224 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (repo en safetensors; el autor indica relación "quantized" respecto al base) |
| Idiomas soportados | min (minangkabau) |
| Licencia | MIT |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura ModernBERT de jhu-clsp/mmBERT-small, un encoder transformer moderno orientado a representaciones multilingües y publicado en el paper "mmBERT: A Modern Multilingual Encoder with Annealed Language Learning" (arXiv:2509.06888). No se ha entrenado desde cero: es un derivado del modelo base jhu-clsp/mmBERT-small con el vocabulario recortado.

El proceso de trimming consistió en minar 200.000 textos del dataset lbourdois/fineweb-2-trimming para identificar los tokens realmente usados en minangkabau, conservar los 22.418 tokens distintos encontrados y añadir los tokens especiales, los tokens de fallback de bytes y los tokens intermedios de merge BPE necesarios para reconstruir esos tokens. El vocabulario resultante es de 25.392 tokens frente a los 256.000 del original. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset de preentrenamiento ni si hubo fases de RLHF o DPO.

## Capacidades

- Extracción de características (feature-extraction) y representaciones contextuales de texto en minangkabau.
- Rellenado de máscaras (fill-mask), tarea declarada en el pipeline del modelo.
- Procesamiento de texto en minangkabau con un vocabulario optimizado para ese idioma.
- Compatible con la librería transformers y con endpoints del Hub (tag endpoints_compatible).
- No se documentan capacidades de generación de texto libre, tool calling, agentes, razonamiento multi-paso, visión ni audio.
- Capacidad multilingüe limitada: el propio autor advierte de que el rendimiento puede degradarse en otros idiomas porque se eliminaron tokens poco usados en minangkabau.

## Casos de uso

- Clasificación de textos en minangkabau: usar las representaciones del encoder como entrada a un clasificador ligero (por ejemplo, análisis de sentimiento o detección de spam) en un corpus de baja recursos, aprovechando el vocabulario reducido para menor consumo de memoria.
- Búsqueda semántica y recuperación de información: generar embeddings de documentos y consultas en minangkabau para un motor de búsqueda vectorial, con un modelo de 51,9 millones de parámetros que se ejecuta con baja latencia.
- Rellenado de máscaras para corrección o autocompletado: emplear el pipeline fill-mask para sugerir tokens faltantes en textos de minangkabau, útil en herramientas de edición o normalización de corpus.
- Etiquetado y anonimización de entidades: extraer representaciones por token para alimentar modelos NER o de detección de datos personales en documentos en minangkabau.
- Investigación lingüística de bajos recursos: analizar similitudes semánticas y agrupamientos de textos en minangkabau con un modelo ajustado a su vocabulario, reduciendo el coste computacional frente al modelo multilingüe completo.
- Despliegue en entornos con recursos limitados: servir el modelo en CPU o en GPUs de gama baja para tareas de inferencia por lotes, gracias a su huella de 0,2 GB en el repositorio y a los 51,9 millones de parámetros.
- Filtrado y deduplicación de corpus: calcular embeddings de documentos para detectar duplicados o contenido similar en pipelines de curación de datos en minangkabau.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 51,9 millones de parámetros en safetensors (repo de 0,2 GB), la inferencia en fp32 requiere aproximadamente 0,2 GB de pesos, y en fp16/bf16 alrededor de 0,1 GB, más el overhead de activaciones y tokenizador.
- GPU recomendadas: no se especifican; por tamaño, el modelo cabe en cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) e incluso en CPU.
- Cabe en GPU consumer: sí, con amplio margen.
- Opciones de despliegue: transformers (AutoModel/AutoTokenizer, según el ejemplo de la model card); no se documentan integraciones específicas con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| alphaedge-ai/mmBERT-small-min-32768 | 51.940.224 | no disponible | min | MIT | Versión trimmed de mmBERT-small, vocabulario de 25.392 tokens |
| jhu-clsp/mmBERT-small | 140.493.696 | no disponible | multilingüe | no disponible en la información | Modelo base original, vocabulario de 256.000 tokens |
| Alternativas de encoder multilingüe de tamaño similar | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la información proporcionada |

## Limitaciones y advertencias

- Rendimiento degradado en idiomas distintos del minangkabau: el autor advierte explícitamente de que los tokens poco usados en minangkabau fueron eliminados del vocabulario.
- El nombre del repositorio (32768) no coincide con el vocabulario real (25.392 tokens); hay que tenerlo en cuenta al configurar el tokenizador.
- Riesgo de alucinación: no aplica de forma directa a un encoder de extracción de características, pero sí a cualquier cabeza generativa que se le añada.
- Sesgos: no se documentan sesgos conocidos en la información disponible; el corpus de minería (200.000 textos de fineweb-2) puede introducir sesgos de dominio.
- Restricciones de licencia: licencia MIT, que permite uso comercial con atribución; no se detallan restricciones adicionales.
- Caveat para producción: el modelo está orientado a feature-extraction y fill-mask, no a generación de texto; no se han publicado benchmarks que validen su rendimiento frente al modelo base.
- Longitud de contexto no disponible; conviene verificar la configuración del tokenizador y del modelo antes de usarlo con secuencias largas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/mmBERT-small-min-32768
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Dataset de minería: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper mmBERT: https://arxiv.org/abs/2509.06888
