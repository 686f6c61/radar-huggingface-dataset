# khyentsevision/minilm-bo-en-sim

## Resumen

`minilm-bo-en-sim` es un modelo de embeddings de frases (sentence transformer) entrenado para medir la similitud semántica entre una frase en tibetano (`bo`) y otra en inglés (`en`). Lo desarrolla el usuario khyentsevision y parte del modelo base `sentence-transformers/all-MiniLM-L6-v2`, un encoder BERT de 22,7 millones de parámetros al que se ha realizado un ajuste fino específico para alineamiento bilingüe tibetano-inglés.

El modelo resuelve un problema concreto: a medida que se digitalizan grandes volúmenes de literatura budista tibetana y se traducen al inglés, hace falta una herramienta que empareje pasajes equivalentes entre textos paralelos. El modelo devuelve una puntuación de similitud coseno entre -1 y 1 para cualquier par tibetano-inglés, lo que permite alinear segmentos, ordenar candidatos de traducción o construir herramientas de control de calidad.

Es relevante porque el tibetano es un idioma de bajos recursos con muy pocos modelos de embeddings disponibles. Con 22,7 millones de parámetros, un tamaño de repositorio de 0,1 GB y licencia Apache 2.0, es un modelo ligero, desplegable en CPU y fácil de integrar en pipelines de procesamiento de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder basado en BERT con mean pooling |
| Parametros totales | 22.713.216 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (longitud máxima de secuencia) |
| Tipos de cuantizacion | no disponible (pesos en fp32/fp16; compatible con cuantización estándar de sentence-transformers) |
| Idiomas soportados | Tibetano (`bo`) e inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Dimension de salida | 384 dimensiones |
| Funcion de similitud | Similitud coseno |
| Modelo base | sentence-transformers/all-MiniLM-L6-v2 |
| Tamano del repositorio | 0,1 GB |
| Libreria | sentence-transformers |

## Arquitectura y entrenamiento

El modelo es un sentence transformer construido sobre un encoder BERT de 6 capas y 384 dimensiones de salida (la arquitectura de all-MiniLM-L6-v2), con pooling por media de los tokens. Se ajustó con el objetivo `CosineSimilarityLoss` combinado con MSE, entrenando el modelo para predecir la similitud coseno entre pares de frases tibetano-inglés.

El conjunto de entrenamiento consta de 3.400.000 muestras con columnas de tibetano (`bo`), inglés (`en`) y una puntuación de similitud derivada de comparaciones monolingües. El entrenamiento usó 3 épocas, tasa de aprendizaje de 2e-05, `warmup_ratio` de 0,1, precisión fp16 y `auto_find_batch_size` activado, con batch size de 8 por dispositivo y semilla 42. No se indica en la información disponible si hubo fases de RLHF o DPO.

## Capacidades

- Generación de embeddings de frases en tibetano e inglés en un mismo espacio vectorial de 384 dimensiones.
- Cálculo de similitud semántica cross-lingüe entre un pasaje tibetano y uno inglés con puntuación coseno entre -1 y 1.
- Ranking de múltiples candidatos en inglés frente a una fuente tibetana (útil para comparar opciones de traducción).
- Detección de pares con significado equivalente, no relacionado o contrastante.
- Procesamiento de secuencias de hasta 512 tokens.
- Integración con la librería `sentence-transformers` y con `text-embeddings-inference` (el modelo está marcado como compatible con endpoints).
- No dispone de tool calling, capacidades de agente, visión ni modo de razonamiento: es exclusivamente un modelo de embeddings.

## Casos de uso

- Alineamiento de textos paralelos budistas: dado un corpus tibetano y su traducción inglesa, el modelo puntúa cada par de segmentos y permite emparejar pasajes equivalentes mediante similitud coseno, algo crítico cuando los textos no están alineados a nivel de párrafo.
- Construcción de memorias de traducción: para un segmento tibetano nuevo, se pueden recuperar los pasajes ingleses más similares de una base de datos vectorial y reutilizar traducciones previas como referencia.
- Evaluación de calidad de traducción: comparando la similitud entre la fuente tibetana y distintas traducciones candidatas al inglés se obtiene una señal automática de fidelidad semántica.
- Búsqueda semántica cross-lingüe: indexar un catálogo de textos ingleses en un almacén vectorial y consultarlo con preguntas o pasajes en tibetano para recuperar documentos relevantes.
- Deduplicación y detección de paráfrasis en corpus tibetanos: detectar pasajes repetidos o variantes textuales comparando embeddings dentro del mismo idioma.
- Herramientas de investigación filológica: localizar citas o pasajes paralelos entre distintas ediciones y traducciones de un mismo texto canónico.
- Pipeline de control de calidad en digitalización: marcar automáticamente segmentos cuya traducción inglesa se desvía semánticamente del original tibetano para revisión humana.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Correlación de Pearson (similitud semántica, pares tibetano-inglés reservados) | 0,9391 |

La evaluación se realizó sobre pares tibetano-inglés reservados que cubren rangos de similitud alta, baja y cercana a cero. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ya que el modelo no es generativo sino de embeddings.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (22,7 millones de parámetros, unos 91 MB de pesos); menos de 0,5 GB en fp16.
- GPU recomendadas: cualquier GPU moderna sirve; el modelo es tan pequeño que no requiere A100 ni H100. Funciona con GPUs consumer como RTX 3060, RTX 4090 o incluso GPUs integradas.
- Cabe en cualquier GPU consumer y también en CPU: el repositorio completo ocupa 0,1 GB.
- Opciones de despliegue: `sentence-transformers` (vía Python), `text-embeddings-inference` (TEI, marcado como compatible con endpoints), y despliegue en Hugging Face Spaces (el autor ofrece un Space de alineamiento).
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo se espera inferencia en milisegundos por lote en GPU y decenas de milisegundos en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| khyentsevision/minilm-bo-en-sim | 22,7 M | 512 tokens | bo, en | Apache 2.0 | Ajustado para similitud tibetano-inglés; Pearson 0,9391 |
| sentence-transformers/all-MiniLM-L6-v2 | 22,7 M | 512 tokens | principalmente inglés | Apache 2.0 | Modelo base; no entrenado para tibetano |
| khyentsevision/labse-bo-en-qe | no disponible | no disponible | bo, en | no disponible | Modelo hermano del mismo autor orientado a calidad de traducción, no a similitud |
| LaBSE (Language-agnostic BERT Sentence Embedding) | no disponible en la información | no disponible | multilingüe (incluye tibetano según el ecosistema) | no disponible | Alternativa multilingüe genérica; no específicamente ajustada a literatura budista tibetana |

No se dispone de datos comparativos de rendimiento entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- El modelo está especializado en pares tibetano-inglés; su uso con otros idiomas o con textos tibetanos fuera del dominio budista puede degradar la calidad de los embeddings.
- La puntuación de similitud es una señal relativa: valores cercanos a 0,71 se presentan como coincidencia fuerte en la model card, pero los umbrales deben calibrarse por caso de uso.
- Ventana máxima de 512 tokens: pasajes más largos deben dividirse en segmentos, lo que puede fragmentar el contexto semántico.
- Riesgo de falsos positivos en pasajes con vocabulario religioso recurrente pero significado distinto (fórmulas rituales, invocaciones), donde la similitud léxica y semántica pueden confundirse.
- No es un modelo generativo: no produce traducciones, solo puntuaciones de similitud; para calidad de traducción el autor remite a `labse-bo-en-qe`.
- Licencia Apache 2.0: permite uso comercial con atribución y sin restricciones copyleft, pero conviene revisar las condiciones del modelo base all-MiniLM-L6-v2 (también Apache 2.0).
- El modelo tiene un uso muy limitado en la comunidad (101 descargas, 3 likes en el momento de la consulta), por lo que la validación externa es escasa.
- No se documentan sesgos específicos ni evaluación por subdominios; el conjunto de evaluación es reservado y no se detalla su composición.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/khyentsevision/minilm-bo-en-sim
- Modelo base: https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2
- Space de alineamiento tibetano-inglés: https://huggingface.co/spaces/khyentsevision/tibetan-english-aligner
- Modelo hermano de calidad de traducción: https://huggingface.co/khyentsevision/labse-bo-en-qe
- Colección KVP Tibetan Translation Benchmark: https://huggingface.co/collections/khyentsevision/kvp-tibetan-translation-benchmark-6b182c60a5272823dafacf65
- Documentación de Sentence Transformers: https://sbert.net
- Repositorio de Sentence Transformers en GitHub: https://github.com/huggingface/sentence-transformers
- Modelos con la librería sentence-transformers en Hugging Face: https://huggingface.co/models?library=sentence-transformers
- Paper de referencia (Sentence-BERT): arXiv:1908.10084
