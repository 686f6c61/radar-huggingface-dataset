# KaLM-Embedding/KaLM-Reranker-V1-Nano-R2

## Resumen

KaLM-Reranker-V1-Nano-R2 es un modelo de reranking (reordenación de documentos candidatos) desarrollado por el equipo KaLM-Embedding, pensado para integrarse en pipelines de recuperación aumentada por generación (RAG) y búsqueda semántica multilingüe. Se construye sobre el checkpoint `google/t5gemma-2-270m-270m`, un modelo encoder-decoder de la familia T5Gemma 2, y emplea la arquitectura propietaria FBNL (fast but not late interaction), que permite comprimir las representaciones de los documentos y ajustar el coste de inferencia en tiempo de ejecución.

La versión R2 es una revisión sustancialmente mejorada del checkpoint original KaLM-Reranker-V1: mantiene la misma interfaz de inferencia, pero introduce una receta de entrenamiento en tres etapas (SFT supervisado, destilación con etiquetas suaves y model soup) que amplía el rango validado de compresión Matryoshka (MEP) de 32x a 128x y mejora el rendimiento multilingüe de forma notable, con incrementos de hasta +9,03 puntos de nDCG@10 en MIRACL para el tamaño Nano.

Con 786 millones de parámetros totales, licencia Apache 2.0 y soporte multilingüe, el modelo está orientado a entornos de producción donde el coste por consulta importa: permite desde un cribado barato con representaciones muy comprimidas hasta una reordenación fina solo de los candidatos más prometedores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder T5Gemma 2 (base `google/t5gemma-2-270m-270m`) con interacción FBNL (fast but not late interaction) y pooling Matryoshka (MEP) |
| Parametros totales | 786.029.296 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el repositorio no detalla cuantizaciones publicadas) |
| Idiomas soportados | multilingüe (MIRACL cubre 18 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de T5Gemma 2, una arquitectura encoder-decoder derivada de Gemma 2 que combina un encoder y un decoder con atención completa. Sobre esa base, KaLM aplica su esquema FBNL: en lugar de la interacción tardía clásica (late interaction) típica de los rerankers tipo ColBERT, el modelo comprime las representaciones de los documentos mediante pooling Matryoshka (MEP), de modo que un único checkpoint puede operar con distintos ratios de compresión (de 1x a 128x) y ajustar el equilibrio entre coste y calidad en tiempo de inferencia.

El entrenamiento de la versión R2 sigue tres etapas: primero un ajuste supervisado (SFT) de alta calidad; después una destilación con etiquetas suaves que genera dos checkpoints intermedios (configuraciones `r64-a32` y `r96-a48`); y finalmente un model soup que combina ambos para producir el modelo final. Los datos de entrenamiento provienen de los conjuntos `KaLM-Embedding/KaLM-reranker-training-data`, `KaLM-Embedding/KaLM-embedding-finetuning-data` y `Shitao/bge-m3-data`; el número exacto de tokens no está disponible en la información proporcionada. La innovación principal es la robustez frente a compresión extrema: incluso a 128x, los tres tamaños conservan al menos el 92 % de su nDCG@10 medio a 2x en BEIR y MIRACL.

## Capacidades

- Reordenación de documentos (reranking) para recuperación de información: puntúa pares consulta-documento y reordena los candidatos devueltos por un retriever.
- Compresión ajustable de representaciones (MEP de 1x a 128x) para escalar el coste de inferencia según la carga.
- Cascada coarse-to-fine: cribado barato con representaciones muy comprimidas y reordenación fina solo de los candidatos más prometedores.
- Multilingüe: evaluación sobre los 18 idiomas de MIRACL.
- Multidominio: evaluación sobre BEIR (conjuntos heterogéneos de dominios).
- Integración con `sentence-transformers` y `transformers` (pipeline `text-ranking`).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible (el modelo no es generativo de propósito general, es un reranker).
- Capacidades especiales (thinking mode, visión, audio): no disponibles.

## Casos de uso

- **RAG en producción**: reordenar los documentos recuperados por un retriever vectorial antes de pasarlos al LLM generador; el ratio de compresión ajustable permite mantener latencias bajas en picos de tráfico.
- **Búsqueda empresarial multilingüe**: ordenar resultados en 18 idiomas con un único modelo, útil en bases documentales con contenido en varias lenguas.
- **Cascada de bajo coste en buscadores**: cribar miles de candidatos con compresión 128x y reordenar solo los 50-100 mejores con compresión 2x-4x, reduciendo el coste computacional total.
- **Atención al cliente con base de conocimiento**: mejorar la precisión de las respuestas recuperadas al reordenar artículos de ayuda antes de la generación.
- **Reordenación en comercio electrónico**: ordenar productos candidatos por relevancia semántica frente a la consulta del usuario, con control del coste por consulta.
- **Pipelines de evaluación de retrieval**: usar los checkpoints intermedios (Stage 1 y Stage 2) para experimentar con distintas configuraciones de destilación y compresión.
- **Sistemas de preguntas y respuestas sobre documentación técnica**: reordenar fragmentos de manuales y documentación antes de la síntesis.

## Benchmarks y rendimiento

Resultados publicados en la model card (nDCG@10, ratio de compresión por defecto r=4):

| Modelo | BEIR (V1) | BEIR (R2) | Delta | MIRACL (V1) | MIRACL (R2) | Delta |
|---|---:|---:|---:|---:|---:|---:|
| Nano | 57,41 | **58,54** | +1,13 | 62,08 | **71,11** | +9,03 |
| Small | 60,01 | **61,07** | +1,06 | 66,89 | **74,06** | +7,17 |
| Large | 62,87 | **63,53** | +0,66 | 70,07 | **74,92** | +4,85 |

Robustez frente a compresión en BEIR (nDCG@10):

| Modelo | 2x | 4x | 8x | 16x | 32x | 64x | 128x |
|---|---:|---:|---:|---:|---:|---:|---:|
| KaLM-Reranker-V1-Nano | 57,69 | 57,41 | 56,46 | 55,19 | 52,88 | — | — |
| KaLM-Reranker-V1-Nano-R2 | no disponible en el extracto | 58,54 | no disponible en el extracto | no disponible en el extracto | no disponible en el extracto | no disponible en el extracto | no disponible en el extracto |

La model card indica que, a 128x de compresión, los tres tamaños conservan al menos el 92 % de su nDCG@10 medio a 2x en BEIR y MIRACL. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K) en la información disponible, ya que no son tareas propias de un reranker.

## Requisitos de hardware

- **VRAM estimada**: con 786 M de parámetros en precisión completa (fp32) el modelo ocupa aproximadamente 3,1 GB; en fp16/bf16 unos 1,6 GB; en cuantización de 8 bits alrededor de 0,8 GB y en 4 bits unos 0,4 GB (estimaciones teóricas, no publicadas por el autor).
- **GPU recomendadas**: para producción en lote, A100 o H100; para desarrollo y despliegues pequeños, RTX 4090, RTX 3090 o incluso GPUs consumer de gama media (RTX 4060 Ti 16 GB, RTX 3060 12 GB).
- **¿Cabe en GPU consumer?** Sí, con holgura: el tamaño del repositorio es de 1,6 GB y el modelo en fp16 ocupa menos de 2 GB.
- **Opciones de despliegue**: `sentence-transformers` (librería declarada), `transformers` con pipeline `text-ranking`, y servidores de inferencia compatibles con modelos de ranking; también hay un playground en Replicate.
- **Latencia y throughput**: no disponibles en la información proporcionada. El coste es proporcional al ratio de compresión elegido (1x a 128x).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KaLM-Reranker-V1-Nano-R2 | 786 M | no disponible | Encoder-decoder FBNL con MEP 1x-128x | Apache 2.0 | Hugging Face, Replicate |
| KaLM-Reranker-V1-Nano (versión original) | 786 M (misma base) | no disponible | FBNL con MEP 1x-32x | Apache 2.0 | Hugging Face |
| KaLM-Reranker-V1-Small-R2 | no disponible | no disponible | FBNL con MEP 1x-128x | Apache 2.0 | Hugging Face |
| KaLM-Reranker-V1-Large-R2 | no disponible | no disponible | FBNL con MEP 1x-128x | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks de rerankers de terceros (por ejemplo, bge-reranker o modelos ColBERT) en la información proporcionada para una comparación cuantitativa fiable.

## Limitaciones y advertencias

- **Sesgos**: no se documentan sesgos específicos en la model card; al entrenarse con datos multilingües de recuperación, puede heredar sesgos de las fuentes subyacentes.
- **Alucinación**: el modelo no genera texto libre, por lo que el riesgo de alucinación se limita a puntuaciones de relevancia incorrectas en dominios alejados de los datos de entrenamiento.
- **Contexto e idioma**: la longitud máxima de contexto no está publicada; el soporte multilingüe se ha validado en los 18 idiomas de MIRACL, pero el rendimiento en lenguas de bajos recursos puede ser inferior.
- **Licencia**: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base `google/t5gemma-2-270m-270m` y de los datasets de entrenamiento.
- **Producción**: el rendimiento depende del ratio de compresión elegido; ratios muy altos (64x-128x) degradan la precisión y deben reservarse para cribado. Los checkpoints intermedios (Stage 1 y Stage 2) no son modelos finales y no deberían usarse en producción sin validación.
- **Datos incompletos**: no se publican cifras de latencia, throughput ni requisitos de hardware oficiales.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/KaLM-Embedding/KaLM-Reranker-V1-Nano-R2)
- [Playground en Replicate](https://replicate.com/itsukifujii/kalm-reranker-v1-nano-r2)
- [Colección KaLM-Reranker y JEV en Hugging Face](https://huggingface.co/collections/KaLM-Embedding/lychee-kalm-reranker-and-jev)
- [Paper arXiv 2606.22807](https://arxiv.org/abs/2606.22807)
- [Paper arXiv 2506.20923](https://arxiv.org/abs/2506.20923)
- [Paper arXiv 2501.01028](https://arxiv.org/abs/2501.01028)
- [Repositorio GitHub Lychee-Reranker](https://github.com/HITsz-TMG/Lychee-Reranker)
- [Licencia Apache 2.0](https://www.apache.org/licenses/LICENSE-2.0)
- [Modelo base google/t5gemma-2-270m-270m](https://huggingface.co/google/t5gemma-2-270m-270m)
- [Checkpoint Stage 1](https://huggingface.co/Yuki131/KaLM-Reranker-V1-Nano-R2-Stage1)
- [Checkpoint Stage 2 r64-a32](https://huggingface.co/Yuki131/KaLM-Reranker-V1-Nano-R2-Stage2-r64-a32)
- [Checkpoint Stage 2 r96-a48](https://huggingface.co/Yuki131/KaLM-Reranker-V1-Nano-R2-Stage2-r96-a48)
- [Versión Small R2](https://huggingface.co/KaLM-Embedding/KaLM-Reranker-V1-Small-R2)
- [Versión Large R2](https://huggingface.co/KaLM-Embedding/KaLM-Reranker-V1-Large-R2)
