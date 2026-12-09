# mrsirg97-rgb/Qwen4-35B-A3B-FP8-GGUF

## Resumen

Qwen4-35B-A3B-FP8-GGUF es una conversión a formato GGUF v3 del checkpoint oficial Qwen/Qwen4-35B-A3B-FP8, publicada por el usuario mrsirg97-rgb para su motor de inferencia libosmos. Se trata de un modelo de arquitectura Mixture of Experts (MoE) con 35.896.231.808 parámetros totales y aproximadamente 3.000 millones de parámetros activos por token (la nomenclatura A3B indica 3B activos). El paquete está pensado para ejecución local de alta fidelidad, preservando el 100% de los valores de peso del checkpoint FP8 original sin recuantización.

La relevancia de esta ficha radica en que no es un modelo nuevo, sino un artefacto de distribución: un GGUF que replica bit a bit los pesos FP8 del modelo base, junto con las permutaciones y metadatos necesarios (DeltaNet V-head, attention indexer QK split, MTP inline) para que libosmos pueda ejecutarlo con paridad exacta respecto a PyTorch. Incluye además una tabla Engram en BF16 emparejada externamente, que se transmite por NVMe mediante O_DIRECT.

El modelo base Qwen4-35B-A3B-FP8 pertenece a la familia Qwen4 y está publicado bajo licencia Apache 2.0. La conversión mantiene esa licencia y está orientada a despliegues en hardware con memoria unificada grande (el autor reporta pruebas en AMD Strix Halo con 128 GB), con soporte de contexto nativo de hasta 1M tokens según las pruebas de rendimiento incluidas en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con capas DeltaNet, atención con indexer y MTP inline (según model card) |
| Parametros totales | 35.896.231.808 |
| Parametros activos | Aproximadamente 3B (nomenclatura A3B; valor exacto no disponible) |
| Longitud de contexto | Hasta 1M tokens (probado en la model card; contexto nativo del modelo base no disponible) |
| Tipos de cuantizacion | FP8 (float8_e4m3fn con escalas 1x128), BF16 para proyecciones densas, embeddings, output head, router, shared experts y ple_conv1d; sin recuantizacion |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF v3 (tipo ggml 30 para BF16, tipo libosmos 60 para FP8_128) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 35.900 millones de parámetros totales y aproximadamente 3.000 millones activos por token. La model card de esta conversión detalla que la red contiene 40 capas backbone más 1 capa MTP inline, con 256 expertos enrutados por capa y expertos compartidos (shared experts). Incorpora capas DeltaNet con una permutación específica de cabezas V (perm[h] = (h % 16) * 2 + (h // 16)), un indexer de atención con split QK y una convolución ple_conv1d. Los pesos enrutados se almacenan en FP8_128 con bloques 1x128, replicando las escalas F32 de los bloques 128x128 del checkpoint original.

No se dispone de información sobre el dataset de entrenamiento, el número de tokens, ni si hubo RLHF/DPO en la información proporcionada. La model card de esta conversión se centra en el proceso de conversión y validación, no en el entrenamiento. La innovación técnica destacable de este artefacto es la preservación bit a bit (0 ULP) de los pesos FP8 mediante la replicación de escalas y la verificación con `qwen4_fp8_gguf.py --check`, además del soporte de decodificación especulativa mediante la capa MTP inline, que alcanza tasas de aceptación del 71,4–90,8% según las pruebas del autor.

## Capacidades

- Generación de texto conversacional y razonamiento multi-turno, según el tag `conversational` y las pruebas de sesiones de codificación.
- Generación de código: HumanEval-164 reportado con 153/164 (93,3%) en la model card.
- Razonamiento matemático: GSM8K-100 reportado con 99/100 (99,0%).
- Tool calling y respuestas de herramientas: la prueba de replay de sesión de codificación reporta 8/8 tool/text replies parsed.
- Razonamiento multi-paso y agentes: prueba con 4 agentes concurrentes × 8 turnos y 98.757 tokens de prompt.
- Decodificación especulativa mediante MTP inline, con aceptación del 71,4–90,8% y aceleración de hasta 4,47× en multi-stream.
- Contexto largo: pruebas de barrido hasta 256K tokens dentro de una ventana de 1M, con decaimiento de solo −6,5% en decode entre 4K y 128K.
- Capacidades multilingües: no disponible en la información proporcionada.
- Capacidades de visión: no disponibles; el paquete es text-only (model.visual.* omitido).
- Audio: no disponible.

## Casos de uso

- Asistentes de codificación en local: el modelo puede integrarse en un IDE o CLI para autocompletado y generación de funciones, aprovechando su rendimiento en HumanEval (93,3%) y su capacidad de tool calling para ejecutar tests y aplicar parches. La decodificación especulativa con MTP reduce la latencia en sesiones interactivas.

- Agentes autónomos multi-turno: con contexto de hasta 1M tokens y soporte de tool calling, se puede usar para orquestar pipelines de varios pasos (lectura de repositorio, edición, verificación) manteniendo el estado completo de la conversación. La prueba de 4 agentes concurrentes con 98.757 tokens de prompt valida este escenario.

- Análisis de repositorios y codebases extensas: la ventana de 1M tokens permite cargar árboles de código completos y realizar preguntas de arquitectura o refactorización sin truncar. El prefill sostenido de 1.341–1.789 tok/s según profundidad hace viable la carga inicial.

- Atención al cliente técnica automatizada: conversaciones multi-turno con historial largo, donde el modelo puede mantener contexto de incidencias previas y ejecutar funciones de consulta a sistemas internos mediante tool calling.

- Procesamiento por lotes de documentos largos: resúmenes, extracción de entidades y Q&A sobre contratos o informes de decenas de miles de tokens, con throughput multi-stream de 131,2 tok/s en modo plain con S=8.

- Evaluación y benchmarking de motores de inferencia: al ser una conversión bit-exacta, sirve como referencia para validar implementaciones de GGUF, FP8 y decodificación especulativa contra el checkpoint oficial, comparando PPL y KLD en WikiText-2.

- Despliegue en estaciones de trabajo con memoria unificada: el autor reporta ejecución en AMD Strix Halo con 128 GB, con 57,80 GiB all-resident y 29,03 GiB mínimos en streaming, lo que permite ejecutar el modelo en hardware de escritorio de gama alta sin GPUs de datacenter.

## Benchmarks y rendimiento

Resultados reportados en la model card de esta conversión:

| Benchmark | Resultado |
|---|---|
| HumanEval-164 | 153/164 (93,3%), 153/158 finalizados, 0 errores, 134,1 tok/s agregados |
| GSM8K-100 | 99/100 (99,0%), 100/100 finalizados, 0 errores, 141,6 tok/s agregados |
| WikiText-2 PPL (10.239 tokens puntuados) | 6,3784 (FP8 + BF16 Engram, referencia) |
| KLD medio vs FP8 + BF16 Engram | 0,000000 (referencia) |
| Top-1 agreement | 100,00% |

Comparativa de calidad incluida en la model card:

| Configuración | PPL Wiki10K | KLD medio | Top-1 agreement |
|---|---:|---:|---:|
| FP8 + BF16 Engram (esta conversión) | 6,3784 | 0,000000 (ref) | 100,00% |
| FP8 + Engram FP8 oficial | 6,3834 | 0,012259 | 95,93% |
| UD-Q4_K_M + BF16 Engram | 6,3847 | 0,033761 | 92,86% |

Rendimiento en AMD Strix Halo 128 GB con libosmos v0.25.1:

| Métrica | Valor |
|---|---|
| Contexto 1M all-resident | 57,80 GiB (51,32 GiB libres) |
| Contexto 1M mínimo en streaming | 29,03 GiB |
| Prefill 0→D (4K/16K/32K/64K/128K/256K) | 1.789 / 1.679 / 1.644 / 1.590 / 1.497 / 1.341 tok/s |
| Decode single-stream (4K/16K/32K/64K/128K/256K) | 29,2 / 29,1 / 28,7 / 28,2 / 27,3 / 25,6 tok/s |
| Multi-stream plain S=1/2/4/8 (32K ctx) | 29,4 / 50,6 / 84,5 / 131,2 tok/s |
| Multi-stream drafted S=1/2/4/8 (32K ctx) | 45,2 / 76,7 / 118,2 / 174,6 tok/s |
| Replay de sesión de codificación (1M ctx) | 44,7 tok/s mediana drafted / 29,8 tok/s plain |
| 4 agentes × 8 turnos (98.757 tokens) | 147,0 s drafted, p50/p95 primer token 1,00/14,21 s |
| Swaps SSD S=1/2/4/8 drafted | 50,1 / 71,7 / 89,2 / 104,5 tok/s |

## Requisitos de hardware

- VRAM/RAM estimada: el repo ocupa 39,8 GB (archivo GGUF de 37,09 GiB). En contexto 1M, el autor reporta 57,80 GiB all-resident y 29,03 GiB mínimos en streaming con GPU de 30 GiB.
- GPU recomendadas: el autor valida en AMD Strix Halo con 128 GB de memoria unificada. Para GPUs discretas, se requiere al menos 30 GiB para modo streaming y alrededor de 58 GiB para residencia completa en contexto 1M. No se reportan pruebas en A100, H100 ni RTX 4090.
- ¿Cabe en GPU consumer? No en GPUs de 24 GB o menos sin streaming agresivo por NVMe; el modelo completo en BF16/FP8 supera los 37 GiB. Cabe en configuraciones con memoria unificada grande o GPUs de 48 GB o más.
- Opciones de despliegue: libosmos v0.25.1 o superior (motor para el que está diseñado el GGUF). No se confirma compatibilidad con llama.cpp, Ollama, vLLM o TGI; el formato FP8_128 tipo 60 es específico de libosmos.
- Latencia y throughput: prefill de 1.341–1.789 tok/s y decode single-stream de 25,6–29,2 tok/s en Strix Halo; drafted multi-stream hasta 174,6 tok/s con S=8. En sesión de codificación real, mediana de 44,7 tok/s drafted.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | HumanEval | GSM8K | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-FP8-GGUF (esta conversión) | 35,9B totales / ~3B activos | 1M (probado) | 93,3% | 99,0% | Apache 2.0 | GGUF para libosmos |
| Qwen/Qwen4-35B-A3B-FP8 (base oficial) | 35,9B totales / ~3B activos | No disponible | No disponible | No disponible | Apache 2.0 | Safetensors FP8 |
| unsloth/Qwen4-35B-A3B-GGUF | 35,9B totales / ~3B activos | No disponible | No disponible | No disponible | Apache 2.0 | GGUF (incluye Engram BF16) |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada; la comparativa se limita a parámetros, contexto reportado, licencia y formato. No se identifican alternativas de otros fabricantes con datos verificables en esta búsqueda.

## Limitaciones y advertencias

- El paquete es text-only: omite `model.visual.*`, por lo que no soporta entrada de imágenes aunque el modelo base pudiera tener visión.
- Dependencia estricta de libosmos v0.25.1 o superior: el tipo de tensor FP8_128 (tipo 60) y las permutaciones DeltaNet son específicos de este motor; no se garantiza compatibilidad con otros runners GGUF.
- La tabla Engram BF16 no está incluida en este repo; debe descargarse por separado desde unsloth/Qwen4-35B-A3B-GGUF y transmitirse por NVMe con `--stream-ngram`. Sin ella, el modelo no funciona según el diseño previsto.
- El rendimiento reportado se ha medido exclusivamente en AMD Strix Halo con 128 GB; no hay datos en GPUs NVIDIA ni en otros entornos.
- Riesgo de alucinación: no cuantificado en la información disponible; aplicable el riesgo habitual de los modelos generativos.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Idiomas soportados: no disponibles; no se puede confirmar cobertura multilingüe.
- Licencia Apache 2.0 permite uso comercial, pero el usuario debe verificar las condiciones del modelo base Qwen4-35B-A3B-FP8 y de la tabla Engram de unsloth.
- El autor declara paridad bit-exacta y 0 ULP, pero estas afirmaciones provienen de sus propias herramientas de verificación; conviene reproducirlas de forma independiente antes de usarlo en producción.
- El número de descargas (729) y la ausencia de likes sugieren adopción temprana; el proyecto libosmos es de un único autor y debe evaluarse su madurez y soporte a largo plazo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mrsirg97-rgb/Qwen4-35B-A3B-FP8-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Tabla Engram BF16 (unsloth): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Repositorio libosmos: https://github.com/mrsirg97-rgb/libosmos
- Script de conversión: `tools/convert/qwen4_fp8_gguf.py` en el repositorio libosmos
