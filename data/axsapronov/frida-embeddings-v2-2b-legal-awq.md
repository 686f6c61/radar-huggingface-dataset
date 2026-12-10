# axsapronov/FRIDA-Embeddings-V2-2B-Legal-AWQ

## Resumen

FRIDA-Embeddings-V2-2B-Legal-AWQ es la versión cuantizada en AWQ W4A16 del modelo de embeddings `axsapronov/FRIDA-Embeddings-V2-2B-Legal`, un fine-tune mediante LoRA del modelo `ai-forever/FRIDA-Embeddings-V2-2B` orientado a recuperación de información (retrieval) en el dominio jurídico ruso. Lo publica el usuario axsapronov y está pensado para servirse con vLLM mediante batching continuo, con un tamaño de repositorio de 1,73 GB frente a los 4,2 GB del checkpoint en bf16.

El modelo no es generativo: es un extractor de características (feature-extraction) que produce embeddings densos de 2048 dimensiones con normalización L2 y truncamiento Matryoshka heredado de la arquitectura base. Su propósito es alimentar pipelines de búsqueda semántica y RAG sobre corpus legales en ruso, como legislación, actos plenarios y bases de preguntas y respuestas jurídicas.

La relevancia de esta variante concreta reside en el formato de despliegue: al reducir el peso a 4 bits con activaciones de 16 bits, permite servir el modelo en GPUs de consumo con 16 GB o más de VRAM (validado en una RTX 3090 de 24 GB) con un rendimiento aproximado de 50 documentos por segundo. El autor advierte que la calidad de recuperación tras la cuantización no se ha medido de forma independiente respecto al checkpoint bf16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3.5, tag `qwen3_5`), modelo de embeddings con cabeza dense de 2048 dimensiones |
| Parametros totales | 1.881.825.088 (aprox. 1,88 mil millones) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | Entrenado y validado con 1024 tokens; el servidor vLLM admite hasta 4096 |
| Tipos de cuantizacion | AWQ W4A16 (pesos de 4 bits, activaciones de 16 bits); existe versión BF16 y GGUF del mismo modelo |
| Idiomas soportados | Ruso (ru) e inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (compressed-tensors), cuantización AWQ; compatible con vLLM |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de la familia Qwen3.5 con aproximadamente 1,88 mil millones de parámetros, adaptado como modelo de embeddings. Sobre él se aplicó un fine-tune mediante LoRA para especializarlo en recuperación jurídica rusa, dando lugar a `FRIDA-Embeddings-V2-2B-Legal`, cuyo checkpoint fusionado en bf16 se comprime aquí a AWQ W4A16. La rama dense es la que se ha ajustado; la rama de token/multivector permanece congelada, igual que en el modelo original. El vector resultante es de 2048 dimensiones con normalización L2 y admite truncamiento Matryoshka.

Los datos de entrenamiento citados en la model card son conjuntos jurídicos rusos: `irlspbru/RusLawOD` (corpus legislativo), `kamjke/federal-general-courts-ru` (resoluciones de tribunales federales), `Alexey5676/russian-supreme-court-plenum-acts` (actos plenarios del Tribunal Supremo) y `letitbE/russian-legal-contradiction-benchmark` (benchmark de contradicciones legales). No se detallan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO, ya que esos detalles remiten a la model card del modelo base.

La innovación principal de este artefacto no es arquitectónica sino de despliegue: la cuantización AWQ W4A16 reduce el peso a 1,73 GB y habilita el servicio mediante vLLM con batching continuo y un plugin FRIDA específico, lo que permite procesar lotes grandes de documentos con un consumo en reposo de hasta 3 GB de VRAM.

## Capacidades

- Generación de embeddings de texto para búsqueda semántica y recuperación de información (retrieval).
- Producción de vectores densos de 2048 dimensiones con normalización L2, aptos para similitud coseno.
- Truncamiento Matryoshka: permite reducir la dimensionalidad del embedding manteniendo parte de la calidad, útil para índices de menor coste.
- Especialización en dominio jurídico ruso: legislación, actos plenarios, resoluciones judiciales y preguntas y respuestas legales.
- Soporte bilingüe ruso-inglés, aunque el rendimiento óptimo se espera en ruso jurídico.
- Integración con vLLM mediante plugin FRIDA para servir embeddings con batching continuo.
- No es un modelo generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso, y no tiene modo de pensamiento ni capacidades de visión o audio.

## Casos de uso

- Búsqueda semántica sobre bases de legislación rusa: indexación de artículos y recuperación por similitud semántica, aprovechando el ajuste específico sobre RusLawOD y los buenos resultados en precisión normativa (artículo y parte).
- RAG para asistentes jurídicos: generación aumentada por recuperación en asistentes legales en producción, como el asistente «Усидчивый Юрист» (LawIQ) que el autor menciona como caso real de despliegue de esta variante AWQ.
- Recuperación de actos plenarios y jurisprudencia: consulta de resoluciones del Tribunal Supremo ruso y tribunales federales, donde el modelo supera al baseline en los conjuntos plenum y parlorsky.
- Deduplicación y agrupación de documentos legales: uso de los embeddings para detectar documentos o cláusulas similares dentro de grandes corpus jurídicos, apoyándose en la normalización L2 y el truncamiento Matryoshka para índices ligeros.
- Detección de contradicciones normativas: comparación semántica entre disposiciones legales para señalar posibles conflictos, alineado con el benchmark de contradicciones legales incluido en el entrenamiento.
- Servicio de alto rendimiento con VRAM limitada: despliegue en una RTX 3090 (24 GB) o GPU de 16 GB o más mediante vLLM, con un throughput aproximado de 50 documentos por segundo y consumo en reposo de hasta 3 GB.
- Búsqueda multilingüe ruso-inglés en contextos jurídicos: recuperación de documentos en ruso a partir de consultas en inglés, dentro de las limitaciones del soporte bilingüe declarado.

## Benchmarks y rendimiento

Los resultados publicados corresponden al checkpoint bf16 del modelo base (`FRIDA-Embeddings-V2-2B-Legal`); la variante AWQ no tiene métricas de recuperación medidas de forma independiente. Métricas: Recall@5 / nDCG@10 (%).

| Modelo | plenum | parlorsky | MIRACL-ru | norm-precision | RusLawOD |
|---|---|---|---|---|---|
| bge-m3-russian-legal (baseline) | 30,3 / 24,8 | 1,2 / 75,4 | 16,4 / 30,7 | 56,4 / 48,8 | 43,5 / 54,5 |
| FRIDA-V2-2B out-of-box | 40,2 / 35,7 | 1,1 / 75,6 | 6,0 / 11,2 | 66,7 / 57,6 | 50,6 / 64,1 |
| FRIDA-Embeddings-V2-2B-Legal (bf16) | 42,1 / 35,5 | 1,2 / 79,3 | 6,1 / 12,4 | 68,6 / 59,3 | 51,8 / 65,1 |

Tamaños de los conjuntos: plenum 271 consultas / 13.597 documentos; parlorsky 22 / 9.162; MIRACL-ru 100 / 219.114; norm-precision 204 / 2.765; RusLawOD 4.951 / 43.399. La evaluación se realizó en condiciones idénticas para los tres modelos (mismos fragmentos, mismo índice, misma política de prefijos). No se han publicado resultados de benchmarks específicos de la variante AWQ en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 16 GB o más; el autor valida el despliegue en una RTX 3090 de 24 GB, con un consumo en reposo de hasta 3 GB.
- Tamaño de pesos: 1,73 GB en AWQ W4A16, frente a 4,2 GB en bf16.
- GPUs recomendadas: RTX 3090 (validada), GPUs de consumo con 16 GB o más; para mayor concurrencia, A100 o H100 aunque no se documentan mediciones específicas.
- Cabe en GPU de consumo: sí, en tarjetas con al menos 16 GB de VRAM.
- Opciones de despliegue: vLLM con el plugin FRIDA (formato principal); el autor publica también una versión GGUF para llama.cpp.
- Throughput estimado: aproximadamente 50 documentos por segundo en RTX 3090 con vLLM y batching continuo. No se documentan cifras de latencia por consulta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FRIDA-Embeddings-V2-2B-Legal-AWQ | ~1,88 B | 1024 (hasta 4096 en vLLM) | Embeddings jurídicos rusos, AWQ W4A16 | MIT | Hugging Face, vLLM |
| FRIDA-Embeddings-V2-2B-Legal (bf16) | ~1,88 B | 1024 (hasta 4096 en vLLM) | Embeddings jurídicos rusos, bf16 | MIT | Hugging Face |
| ai-forever/FRIDA-Embeddings-V2-2B | ~1,88 B | No disponible | Embeddings generales ruso-inglés | No disponible en la información | Hugging Face |
| Roflmax/bge-m3-russian-legal | No disponible | No disponible | Embeddings jurídicos rusos (baseline de producción) | No disponible en la información | Hugging Face |

En los conjuntos evaluados, el fine-tune jurídico supera al baseline bge-m3-russian-legal en plenum, norm-precision y RusLawOD, mientras que el baseline obtiene mejor Recall@5 en MIRACL-ru (16,4 frente a 6,1). La variante AWQ mantiene la misma arquitectura y licencia que el modelo bf16, diferenciándose solo en el formato de pesos y el consumo de VRAM.

## Limitaciones y advertencias

- La calidad de recuperación tras la cuantización AWQ no se ha medido de forma independiente; el autor lo indica explícitamente y no publica un `model-index` para esta variante.
- El modelo está entrenado y validado con 1024 tokens de contexto; aunque vLLM permite subir a 4096, no hay garantía de calidad más allá de la longitud de entrenamiento.
- Especialización muy marcada en derecho ruso: el rendimiento en dominios generales o en otros idiomas distintos del ruso e inglés será limitado.
- Caída notable en MIRACL-ru (Recall@5 de 6,1) respecto al baseline, lo que sugiere cierto olvido catastrófico en recuperación generalista.
- No es un modelo generativo: no puede redactar respuestas ni razonar; debe combinarse con un LLM en pipelines RAG.
- Riesgo de sesgos derivados del corpus jurídico de entrenamiento; no se documentan análisis de sesgo en la información disponible.
- La licencia MIT permite uso comercial, pero el autor no detalla restricciones adicionales sobre los datos de entrenamiento ni sobre el modelo base.
- Requiere el plugin FRIDA y una imagen de vLLM compatible; no es un despliegue estándar de transformers sin configuración adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/axsapronov/FRIDA-Embeddings-V2-2B-Legal-AWQ
- Modelo base (bf16): https://huggingface.co/axsapronov/FRIDA-Embeddings-V2-2B-Legal
- Versión GGUF: https://huggingface.co/axsapronov/FRIDA-Embeddings-V2-2B-Legal-GGUF
- Modelo original ai-forever: https://huggingface.co/ai-forever/FRIDA-Embeddings-V2-2B
- vLLM: https://www.vllm.ai/
- Asistente jurídico LawIQ: https://lawiq.ru/
- Dataset RusLawOD: https://huggingface.co/datasets/irlspbru/RusLawOD
- Dataset tribunales federales: https://huggingface.co/datasets/kamjke/federal-general-courts-ru
- Dataset actos plenarios del Tribunal Supremo: https://huggingface.co/datasets/Alexey5676/russian-supreme-court-plenum-acts
- Dataset benchmark de contradicciones legales: https://huggingface.co/datasets/letitbE/russian-legal-contradiction-benchmark
