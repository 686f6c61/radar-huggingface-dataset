# joshuapeterloo/manicule-judges-v3

## Resumen

Manicule Judges v3 es un conjunto de cinco adaptadores LoRA en BF16 para clasificación de texto, orientados a la detección de intertextualidad en textos de la Edad Moderna temprana (early modern). Lo publica el usuario joshuapeterloo y se apoya en tres modelos base distintos: nvidia/NVIDIA-Nemotron-3.5-Decision-8B-BF16, Qwen/Qwen3-Reranker-4B y Cloudflare/clef-flash. El repo completo ocupa 1,0 GB y suma unos 947 MB en adaptadores más el script de puntuación `score_with_v3_adapters.py`.

El problema que resuelve es distinguir préstamos y traducciones reales entre lenguas de coincidencias superficiales: citas compartidas (Escritura, autores clásicos, proverbios), similitud temática y pares sin relación. Para ello se entrenó sobre 9.470 pares de pasajes de la Edad Moderna temprana con solapamiento cero y cuatro clases (`taken`, `same_subject`, `unrelated`, `common`).

Es relevante ahora porque propone una arquitectura de jueces en cascada (etiquetado, filtrado de solapamiento léxico y puerta de cita compartida) con métricas publicadas de precisión media (AP) sobre conjuntos de evaluación limpios, en ocho idiomas (en, fr, la, de, it, es, nl, pt). El modelo está pensado para humanidades digitales e investigación filológica, no como asistente general.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores LoRA (PEFT) sobre modelos transformer base; el adaptador `v3_clef_shared` y `v3_clef_q2` usan LoRA r=64 con cabeza de clasificación |
| Parametros totales | No disponible (adaptadores LoRA; el repo pesa 1,0 GB, unos 947 MB de adaptadores) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (depende del modelo base; no se indica en la model card) |
| Tipos de cuantizacion | No disponible; los adaptadores se publican en BF16 |
| Idiomas soportados | en, fr, la, de, it, es, nl, pt |
| Licencia | CC-BY-4.0 (los modelos base conservan sus licencias originales) |
| Formato de pesos | safetensors (adaptadores PEFT/LoRA), más script Python de puntuación |

## Arquitectura y entrenamiento

El sistema no es un único modelo sino un ensamblaje de cinco adaptadores LoRA entrenados sobre tres bases: `v3_nemo_dec` sobre Nemotron-3.5-Decision-8B-BF16 (puntuación empaquetada de tres preguntas: `taken`, `shared` y `q2`), dos adaptadores `v3_qwen_rr4b` y `v3_qwen_rr4b_ep1` sobre Qwen3-Reranker-4B (reranker bidireccional, épocas 1 y 2), y dos puertas sobre Cloudflare/clef-flash: `v3_clef_shared` (filtro de solapamiento de formulación `Q_SHARED`, LoRA `noul` con r=64 más cabeza) y `v3_clef_q2` (puerta que separa préstamo de cita compartida, también LoRA `noul` r=64 más cabeza).

El entrenamiento se realizó sobre el dataset `joshuapeterloo/manicule-benchmarks`, con 9.470 pares de pasajes de la Edad Moderna temprana sin solapamiento entre particiones y cuatro clases etiquetadas. No se proporcionan detalles sobre la composición exacta del corpus, el número de tokens, ni sobre uso de RLHF o DPO. La innovación principal es el diseño de puertas explícitas: una rama de solapamiento léxico (`Q_SHARED`) combinada con una rama de decisión de cita compartida (`q2`) y una puntuación simétrica del reranker. La fórmula de ensamblaje recomendada es `0.45 * nemo_dec_v3_taken_meta + 0.30 * (clef_shared_meta * clef_q2_ctx_meta) + 0.25 * qwen3_rr4b_v3_sym_sent`.

## Capacidades

- Clasificación binaria y multiclase de pares de pasajes en cuatro categorías: `taken`, `same_subject`, `unrelated` y `common`.
- Detección de traducciones y préstamos entre lenguas frente a citas compartidas.
- Filtrado de solapamiento de formulación (puerta `Q_SHARED`) para separar plagio textual de coincidencia temática.
- Puntuación bidireccional (simétrica) mediante el reranker Qwen3-Reranker-4B.
- Soporte multilingüe en ocho idiomas, incluido latín, con evaluación específica para pares no ingleses.
- Puntuación condicionada por metadatos: autor, título, fecha, contexto y lengua opcionales por pasaje.
- Script de puntuación reutilizable con procesamiento por lotes (hasta batch-size 64 en los adaptadores Clef y Qwen).
- No se describe soporte de tool calling, ni de agentes, ni de generación de texto general, ni de modo de razonamiento: el pipeline es clasificación.

## Casos de uso

- Detección de préstamos entre Erasmus y traductores vernáculos: se puntúan pares alineados con `v3_qwen_rr4b` y se filtran falsos positivos por citas bíblicas compartidas con las puertas `clef_shared` y `clef_q2`.
- Estudio de la transmisión de sentencias clásicas: al distinguir `common` de `taken`, permite separar proverbios y citas de Séneca reutilizados por múltiples autores de citas directas de un autor concreto.
- Limpieza de candidatos en un pipeline de descubrimiento de textos: descarta pares `unrelated` y `same_subject` antes de la inspección humana, reduciendo el volumen de revisión manual en corpus digitales de gran tamaño.
- Análisis de concordancia interlingüe en proyectos de humanidades digitales: el ensamblaje produce una puntuación continua (AP sobre pares) utilizable como ranking para priorizar casos a revisar por filólogos.
- Evaluación de reutilización textual en corpus multilingües (en, fr, la, de, it, es, nl, pt): la rama `qwen3_rr4b_v3_ep1` mantiene una tasa de falsos positivos nula en la clase `common` para pares no ingleses (0,0 % FPR, 0,557 AP en 212 pares).
- Filtrado previo en procesos de OCR o transcripción de impresos: la puerta `clef_shared` basada en solapamiento léxico puede emplearse como primer filtro de bajo coste sobre candidatos ruidosos (batch-size 64).
- Replicación de experimentos de intertextualidad: los adaptadores y el script permiten reproducir la tabla de resultados del bench, lo que resulta útil para validar metodologías de detección de préstamos.

## Benchmarks y rendimiento

| Split | Filas | Mejor puntuación | Modelo / ensamblaje |
|---|---:|---|---|
| `judge_clean_bench.parquet` | 702 | 0,886 AP | `ens_v3_nemo_clef_meta` |
| `judge_clean_bench_ext.parquet` | 363 | 0,573 AP | `clef_v3 × q2` |
| Subconjunto no inglés (`lang_a != 'eng' & lang_b != 'eng'`) | 212 | 0,557 AP, 0,0 % FPR en `common` | `qwen3_rr4b_v3_ep1` |

## Requisitos de hardware

- GPU recomendada: CUDA con BF16, según la propia model card.
- Memoria: el repo pesa 1,0 GB (unos 947 MB en adaptadores LoRA BF16), pero el consumo real de VRAM depende de la carga del modelo base (Nemotron-3.5-Decision-8B-BF16, Qwen3-Reranker-4B o clef-flash), no indicado en la documentación.
- Cabe en GPUs de consumo: no disponible con cifras concretas; los modelos base de 4B–8B en BF16 suelen requerir entre 8 y 16 GB de VRAM según se cuantifiquen o no, extremo no confirmado por la card.
- Despliegue: los adaptadores se cargan con `peft` + `transformers` + `accelerate`; la puntuación se hace mediante `score_with_v3_adapters.py` con `--adapter-dir`, `--input-parquet`, `--output-parquet`, `--modes` (p. ej. `meta`, `ctx_meta`, `sent`) y `--device`.
- Batch-size recomendado: 1 para `v3_nemo_dec`; hasta 64 para `v3_qwen_rr4b`, `v3_clef_shared` y `v3_clef_q2`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Aspecto | Manicule Judges v3 | Sistemas de detección de plagio / intertextualidad transversales | Rerankers multilingües genéricos | No disponible |
|---|---|---|---|---|
| Naturaleza | Ensamblaje de 5 LoRA de clasificación de pares | comparadores filológicos y herramientas n-gram (p. ej. TRACER, Tracer, panopticon) | marchas de reranking tipo BGE o mE5 | — |
| Idiomas | 8 (incluye latín) | Variable, a menudo grecolatino | decenas | — |
| Contexto | no disponible | no disponible | no disponible | — |
| Licencia | CC-BY-4.0 | Mixtas | Mixtas | — |
| Evaluación publicada | AP 0,886 / 0,573 / 0,557 en tres splits | dependiente del protocolo | no comparable | — |

No se han publicado comparativas directas frente a modelos concretos en la información disponible; las alternativas se describen a nivel de categoría y los datos numéricos de esas alternativas no están disponibles.

## Limitaciones y advertencias

- Modelo especializado: no es un asistente generativo, no admite tool calling ni instrucciones libres; solo clasificación de pares con el script y formatos previstos.
- Riesgo de alucinación reducido en concepto, pero las puntuaciones son probabilísticas y dependen de los umbrales elegidos; el ensamblaje exige multiplicar y sumar con pesos fijos (0,45 / 0,30 / 0,25).
- Dependencia fuerte de los modelos base: las licencias y restricciones de Nemotron-3.5, Qwen3-Reranker-4B y clef-flash se mantienen y pueden limitar el uso comercial en producción.
- Rendimiento desigual entre dominios: la AP cae de 0,886 en el split principal a 0,573 en el split extendido y 0,557 en el subconjunto no inglés, lo que anticipa degradación en pares no ingleses y dominios distintos del de entrenamiento.
- Contexto y longitud máxima no documentados: los pares muy largos o con contexto extenso pueden truncarse sin aviso explícito.
- Corpus de entrenamiento cerrado a la Edad Moderna temprana: no hay evidencia de generalización fuera de ese registro cronológico e idiomático.
- Cero descargas y cero likes en el momento de la consulta: proyecto reciente con validación externa muy limitada.
- Los adaptadores se publican solo en BF16: no hay GGUFs ni cuantizaciones listas, de modo que la inferencia en CPU o GPUs de gama baja no está cubierta de serie.
- Ninguna de las limitaciones sobre sesgos está documentada; conviene auditar sesgos contextuales propios de corpus históricos antes de usarlo en decisiones.

## Enlaces

- Repositorio del modelo en Hugging Face: https://huggingface.co/joshuapeterloo/manicule-judges-v3
- Dataset de benchmarks: https://huggingface.co/datasets/joshuapeterloo/manicule-benchmarks
- Modelo base Nemotron-3.5-Decision-8B-BF16: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Decision-8B-BF16
- Modelo base Qwen3-Reranker-4B: https://huggingface.co/Qwen/Qwen3-Reranker-4B
- Modelo base clef-flash: https://huggingface.co/Cloudflare/clef-flash
