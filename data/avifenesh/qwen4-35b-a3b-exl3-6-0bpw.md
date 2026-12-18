# Avifenesh/Qwen4-35B-A3B-EXL3-6.0bpw

## Resumen

Qwen4-35B-A3B-EXL3-6.0bpw es una cuantizacion en formato EXL3 (ExLlamaV3) del modelo Qwen4-35B-A3B de Qwen, publicada por el usuario Avifenesh. El modelo base es un transformer de tipo Mixture-of-Experts (MoE) con 35.000 millones de parametros totales y aproximadamente 3.000 millones de parametros activos por token, disenado para tareas de generacion de texto y razonamiento. Esta version cuantizada reduce el peso en disco a 49,3 GB con una media de 5,9667 bits por peso en los expertos enrutados y 8 bits en la cabeza de salida.

La relevancia de este checkpoint radica en que permite ejecutar un modelo MoE de 35B en una unica GPU de 128 GB (DGX Spark) con una cache de 1.048.576 tokens, usando 49,56 GiB de memoria CUDA. El autor reporta una fidelidad muy alta respecto a BF16: un KL medio de 0,01668 y una perplejidad de 1,2763 frente a los 0,01730 y 1,2757 de la build de referencia de turboderp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (3B) |
| Longitud de contexto | 1.048.576 tokens (cache probada por el autor) |
| Tipos de cuantizacion | EXL3 6.0 bpw (expertos a 5,9667 bpw, cabeza de salida a 8 bits) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (ExLlamaV3 / exl3) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de tipo Mixture-of-Experts con 35B de parametros totales y 3B activos por token. La cuantizacion se realizo con la herramienta drinkme del autor sobre los expertos enrutados y la cabeza de salida; el resto de tensores del backbone, la tabla de embeddings y un drafter opcional de 6 bits provienen de la rama 6.08bpw_h6_ng8 de turboderp. Los expertos enrutados promedian 5,9667 bits por peso y la cabeza de salida usa 8 bits.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base. El autor menciona que el checkpoint se evaluo con 49.749 tokens de asistente extraidos de 120 conversaciones para ajustar las builds, pero no detalla el proceso de entrenamiento original.

## Capacidades

- Generacion de texto y razonamiento en modo estandar y con etiquetas think para razonamiento explicito.
- Soporte de razonamiento multi-paso y agentes, segun la arquitectura MoE del modelo base.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- El prompt de ejemplo de la model card usa el formato de chat con etiquetas im_start e im_end y un bloque think, lo que indica soporte de chat template.
- No se documentan capacidades de vision, audio ni tool calling en la informacion disponible.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto muy largo gracias a su ventana de hasta 1.048.576 tokens, lo que permite mantener historiales extensos sin truncar.
- Generacion de codigo en produccion: al ser un MoE con 3B parametros activos, ofrece un equilibrio entre calidad y coste computacional adecuado para pipelines de generacion de codigo con latencia moderada.
- Analisis de documentos extensos: la ventana de 1M tokens permite procesar libros completos, informes o repositorios de codigo en una sola pasada, algo especialmente util en investigacion y auditoria.
- Razonamiento multi-paso con modo think: el soporte de etiquetas think permite activar cadenas de razonamiento para tareas de matematicas, logica y planificacion.
- Despliegue en hardware de gama alta unica: al caber en una DGX Spark de 128 GB con cache de 1M tokens, es adecuado para entornos donde no se dispone de un cluster multi-GPU.
- Evaluacion comparativa de cuantizaciones: el checkpoint incluye metricas KL y perplejidad frente a BF16, lo que lo hace util como referencia para estudiar el impacto de la cuantizacion EXL3 en modelos MoE.

## Benchmarks y rendimiento

El autor publica una comparativa de fidelidad frente a BF16 y frente a la build de turboderp, medida en una RTX PRO 6000 Blackwell con cache de 64K:

| Checkpoint | Memoria cargada (64K) | KL medio | Perplejidad |
|---|---:|---:|---:|
| turboderp 6.08 | 28,02 GiB | 0,01730 | 1,2757 |
| Este checkpoint | 28,01 GiB | 0,01668 | 1,2763 |

El autor indica que su build sigue mas de cerca las probabilidades de BF16 en los cinco dominios evaluados, aunque turboderp obtiene una perplejidad ligeramente inferior en las respuestas registradas. La evaluacion se realizo sobre 49.749 tokens de asistente de 120 conversaciones. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 49,3 GB de pesos en disco; con cache de 64K el modelo carga en 28,01 GiB en una RTX PRO 6000 Blackwell. Con cache de 1.048.576 tokens en una DGX Spark se usaron 49,56 GiB de CUDA y 63,89 GiB disponibles en Linux.
- La tabla de embeddings de 20,8 GB comparte memoria con la GPU en DGX Spark; en una GPU discreta debe presupuestarse aparte en RAM del sistema.
- GPU recomendadas: DGX Spark (128 GB), RTX PRO 6000 Blackwell; no se documenta compatibilidad con GPUs consumer de 24 GB.
- Opciones de despliegue: ExLlamaV3 (version 1.7.4 usada por el autor) con CUDA. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Existe una build alternativa de 32 GB (Avifenesh/Qwen4-35B-A3B-EXL3-32GB) que ahorra 2 GiB con la misma cache.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | KL medio vs BF16 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (EXL3 6.0 bpw) | 35B totales / 3B activos | 1.048.576 | 0,01668 | Apache 2.0 | Hugging Face |
| turboderp 6.08bpw_h6_ng8 | 35B totales / 3B activos | no disponible | 0,01730 | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B (BF16) | 35B totales / 3B activos | no disponible | referencia | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks estandar para comparar con otros modelos de la misma categoria.

## Limitaciones y advertencias

- El autor no ha probado un prompt de un millon de tokens; solo genero respuestas cortas con esa cache asignada.
- En GPUs discretas, la tabla de embeddings de 20,8 GB debe presupuestarse en RAM del sistema, lo que incrementa los requisitos totales de memoria.
- La cuantizacion EXL3 a 6.0 bpw introduce una degradacion minima pero no nula respecto a BF16 (KL medio de 0,01668).
- No se dispone de informacion sobre sesgos, riesgo de alucinacion ni limitaciones idiomaticas del modelo base.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar las condiciones del modelo base Qwen4-35B-A3B.
- El checkpoint requiere ExLlamaV3 con CUDA; no es compatible con otros runtimes sin conversion previa.
- El ejemplo de la model card usa etiquetas think y un formato de chat especifico; es necesario respetar el chat template para obtener resultados correctos.

## Enlaces

- Hugging Face: https://huggingface.co/Avifenesh/Qwen4-35B-A3B-EXL3-6.0bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Build de referencia de turboderp: https://huggingface.co/turboderp/Qwen4-35B-A3B-exl3/tree/6.08bpw_h6_ng8
- Build alternativa de 32 GB: https://huggingface.co/Avifenesh/Qwen4-35B-A3B-EXL3-32GB
- Repositorio drinkme: https://github.com/avifenesh/drinkme
- Metodologia de evaluacion: https://github.com/avifenesh/drinkme/blob/main/docs/results.md#qwen4-35b-a3b
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
