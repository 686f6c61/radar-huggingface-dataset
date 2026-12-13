# Asher-Wu/vectaix-c1-ultra

## Resumen

Vectaix C1 Ultra es un modelo multimodal de razonamiento quimico desarrollado por Shuai Wu (University of Colorado Boulder) y Zhijun Wang (University of North Dakota). Se construye como un fine-tuning especializado del modelo base Qwen/Qwen4-35B-A3B, del que hereda la arquitectura Mixture-of-Experts (MoE) y la capacidad de procesar imagen y texto. El modelo forma parte de la familia Vectaix C1, compuesta por seis variantes, y esta orientado a tareas de quimica general, inorganica, organica, fisica y analitica, asi como a la interpretacion de estructuras moleculares en imagenes.

La relevancia del modelo radica en su posicion en el leaderboard oficial de ChemBench (split 2.0.9, N = 2.785), donde la variante Standalone Solo alcanza 0.6582 y la configuracion Cross-Scale Fusion llega a 0.6948, superando en ambos casos a modelos de referencia como Claude Opus 4.5, DeepSeek-V3.2, DeepSeek-R1, o1-preview, Gemini 2.5 Flash y Qwen3-235B-A22B. El modelo combina una tabla de embeddings N-gram de 20,5B parametros fijada en CPU con un nucleo MoE de aproximadamente 3,0B parametros activos por token, lo que permite un despliegue relativamente contenido en cuanto a computo activo pese al total de 56B parametros.

El entrenamiento se realizo de extremo a extremo en una unica GPU NVIDIA RTX PRO 6000 Blackwell de 96 GB en el cluster CURC Alpine, e incorpora tecnicas como WiSE-FT y un mecanismo propietario denominado ScreamingFace para la fusion y verificacion de respuestas. El modelo se distribuye bajo licencia Apache 2.0 y esta pensado para investigadores y desarrolladores que necesiten asistencia quimica especializada con capacidad multimodal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) multimodal, basada en Qwen4-35B-A3B |
| Parametros totales | 55.964.637.040 (aprox. 56B, incluye tabla de embeddings N-gram de 20,5B fijada en CPU) |
| Parametros activos | 3,0B por token |
| Longitud de contexto | 16.384 tokens (segun el ejemplo de despliegue con `--max-model-len 16384`) |
| Tipos de cuantizacion | BF16 (pesos publicados); el ejemplo de despliegue usa KV cache en nvfp4 e indexer KV en fp8; no se detallan otras cuantizaciones |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (22 shards, 105 GB, BF16 sin perdida, verificados por SHA256SUMS) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Qwen4-35B-A3B, un transformer MoE multimodal que procesa entradas de imagen y texto (pipeline `image-text-to-text`). La particularidad de Vectaix C1 Ultra es la incorporacion de una tabla de embeddings N-gram de 20,5B parametros que permanece fijada en CPU, mientras que el nucleo MoE activa aproximadamente 3,0B parametros por token. Esta separacion permite mantener un coste de computo activo bajo en GPU pese al total de 56B parametros. El fine-tuning se realizo de extremo a extremo sobre una unica GPU RTX PRO 6000 Blackwell de 96 GB.

El entrenamiento incorpora la tecnica WiSE-FT (Weight-Space Ensembling Fine-Tuning), que combina los pesos del modelo ajustado con los del modelo base para preservar capacidades generales y mitigar el olvido catastrofico. Ademas, el autor describe un mecanismo denominado ScreamingFace, desarrollado con Irina Bejan, Osam Kyemenu-Sarsah y OpenMined, orientado a la verificacion calibrada y la fusion multi-modelo. La familia incluye variantes de fusion (Cross-Scale Fusion, Vote, Adjudicator) que combinan las salidas de varios modelos de la familia para mejorar la precision. La curacion de datos quimicos conto con validacion experimental guiada por investigacion revisada por pares en sintesis organica y electroquimica de baterias acuosas de la University of North Dakota.

## Capacidades

- Generacion de texto y razonamiento especializado en quimica (general, inorganica, organica, fisica y analitica).
- Procesamiento multimodal de imagen y texto: interpretacion de estructuras moleculares, diagramas y figuras quimicas (evaluado en ChemVision-120).
- Razonamiento sobre estereoquimica, incluida la asignacion de configuracion quiral R/S y formula molecular a partir de representaciones `mol2d`.
- Modo de razonamiento (reasoning) con parser especifico `qwen4` en vLLM, que emplea etiquetas think para separar el razonamiento de la respuesta final.
- Capacidades multilingues limitadas a ingles y chino.
- Soporte de despliegue compatible con endpoints (tag `endpoints_compatible`) y con el servidor OpenAI de vLLM.
- Integracion con herramientas de optimizacion matematica (mencion de licencia academica de Gurobi), lo que sugiere uso en problemas de optimizacion quimica.
- No se documenta explicitamente soporte de tool calling, function calling ni agentes multi-paso en la informacion disponible.

## Casos de uso

- Asistencia en investigacion quimica: el modelo puede responder preguntas de quimica general, inorganica, organica, fisica y analitica con un rendimiento en ChemBench superior al de modelos generalistas como Claude Opus 4.5 u o1-preview, lo que lo hace adecuado como copiloto para investigadores que necesiten consultas tecnicas rapidas.
- Interpretacion de estructuras moleculares en imagenes: gracias a su capacidad image-text-to-text, puede procesar figuras de articulos o dibujos de laboratorio para extraer formulas y asignar estereoquimica R/S, con una precision del 95,95% en el conjunto `mol2d` cuando se usa el adjudicador multimodal.
- Analisis de literatura cientifica: con 16.384 tokens de contexto, puede procesar fragmentos de articulos, metodos experimentales o tablas de resultados y responder preguntas sobre ellos, integrado en pipelines de revision bibliografica.
- Verificacion cruzada de respuestas quimicas: el mecanismo ScreamingFace y las variantes de fusion (Vote, Adjudicator) permiten construir comites de modelos que comparan y consolidan respuestas, util en entornos donde la fiabilidad es critica.
- Docencia y formacion: puede generar explicaciones de conceptos quimicos y resolver problemas paso a paso, aprovechando el modo de razonamiento con etiquetas think para mostrar el proceso.
- Optimizacion y quimica computacional: la mencion a Gurobi sugiere su uso en la formulacion y resolucion de problemas de optimizacion relacionados con sintesis o electroquimica, aunque no se detalla la integracion exacta.
- Despliegue en infraestructura contenida: con 3,0B parametros activos y soporte para una unica GPU de 96 GB, puede servir como endpoint interno de consultas quimicas en laboratorios o departamentos con recursos limitados.

## Benchmarks y rendimiento

Resultados en el leaderboard oficial de ChemBench (split 2.0.9, N = 2.785):

| Modelo / sistema | Overall | General | Inorganic | Organic | Physical | Analytical |
|---|---|---|---|---|---|---|
| Vectaix C1 Ultra Cross-Scale Fusion | 0.6948 | 0.9597 | 0.9239 | 0.8881 | 0.8848 | 0.7237 |
| Claude Opus 4.8 | 0.6729 | 0.9329 | 0.9022 | 0.9044 | 0.8545 | 0.8092 |
| Kimi K2.5 | 0.6722 | 0.9128 | 0.9130 | 0.8741 | 0.8909 | 0.6513 |
| Vectaix C1 Ultra Solo (3B activos) | 0.6582 | 0.9396 | 0.9348 | 0.8718 | 0.8667 | 0.6908 |
| Claude Opus 4.5 | 0.6553 | 0.9262 | 0.8913 | 0.8811 | 0.8364 | 0.6908 |
| DeepSeek-V3.2 | 0.6528 | 0.9195 | 0.8696 | 0.8535 | 0.8485 | 0.6250 |
| Llama-4-Maverick | 0.6454 | 0.8926 | 0.8913 | 0.8415 | 0.8364 | 0.6513 |
| o1-preview | 0.6435 | 0.8993 | 0.8913 | 0.8695 | 0.8424 | 0.6579 |
| Gemini 2.5 Flash | 0.6411 | 0.9060 | 0.9022 | 0.8601 | 0.8424 | 0.6447 |
| DeepSeek-R1 (671B) | 0.6373 | 0.8456 | 0.9130 | 0.8252 | 0.8485 | 0.5789 |
| Qwen3-235B-A22B | 0.6108 | 0.8725 | 0.8696 | 0.8089 | 0.8242 | 0.5592 |
| GLM-5 | 0.5928 | 0.7785 | 0.7609 | 0.7855 | 0.6848 | 0.5263 |
| Vectaix C1 Fusion Adjudicator (<=9B) | 0.5867 | 0.8188 | 0.8370 | 0.7483 | 0.7939 | 0.5724 |
| Llama-3.1-405B-Instruct | 0.5793 | 0.7919 | 0.7717 | 0.7558 | 0.7091 | 0.4868 |

Resultados multimodales y fuera de dominio:

| Modelo / receta | ChemVision-120 | mol2d R/S y formula (n=74) | MMLU-Pro Chemistry (n=1.132) | McNemar vs stock |
|---|---|---|---|---|
| Qwen4-35B-A3B stock | 0.9500 (114/120) | 0.9189 (68/74) | 0.8587 (972/1.132) | — |
| Vectaix C1 Ultra Solo (WiSE-FT) | 0.9583 (115/120) | 0.9324 (69/74) | 0.8657 (980/1.132) | Mejora al stock en ambas, mas corto y rapido |
| Ultra SF Multimodal Adjudicator | 0.9583 (115/120) | 0.9595 (71/74) | 0.8648 (979/1.132) | +4,06 pp en mol2d |
| Ultra SF Vote (comite de 3) | — | — | 0.8763 (992/1.132) | +1,76 pp, p = 5,52e-3 |
| Cross-Scale SF Fusion (3x Ultra + Pro + C1) | — | — | 0.8825 (999/1.132) | +2,38 pp, p = 3,55e-4 |
| Panel Oracle Ultra/Familia | 1.0000 (120/120) | 1.0000 (74/74) | 0.9002 / 0.9408 | — |

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 105 GB de pesos, por lo que requiere una GPU de 96 GB o superior con margen para KV cache; el autor cita una RTX PRO 6000 Blackwell de 96 GB o una H200 de 141 GB.
- GPU recomendadas: NVIDIA RTX PRO 6000 Blackwell (96 GB) o H200 (141 GB) para el modelo completo en BF16. No se documenta despliegue en GPUs de consumo.
- No cabe en GPUs de consumo (RTX 4090, 3090, etc.) en BF16 sin cuantizacion adicional, que no se detalla en la informacion disponible.
- Opciones de despliegue: vLLM con la imagen `vllm/vllm-openai:qwen4`, usando `--dtype bfloat16`, `--kv-cache-dtype nvfp4`, `--attention-config.indexer_kv_dtype fp8`, `--reasoning-parser qwen4`, `--mm-encoder-attn-backend TORCH_SDPA`, `--max-model-len 16384` y `--gpu-memory-utilization 0.92`. Tambien es compatible con endpoints (tag `endpoints_compatible`) y con la libreria `transformers`.
- No se publican datos de latencia o throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | ChemBench (overall) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Vectaix C1 Ultra (Solo) | 56B totales / 3B activos | 16.384 | 0.6582 | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B (base) | 35B clase A3B | no disponible | no disponible en la ficha | no disponible | Hugging Face |
| Claude Opus 4.5 | no disponible | no disponible | 0.6553 | propietaria | API |
| DeepSeek-V3.2 | no disponible | no disponible | 0.6528 | open (pesos) | Hugging Face |
| Qwen3-235B-A22B | 235B totales / 22B activos | no disponible | 0.6108 | open (pesos) | Hugging Face |

## Limitaciones y advertencias

- El modelo esta especializado en quimica; su rendimiento en tareas generales fuera de ese dominio no se documenta y podria degradarse respecto al modelo base, aunque WiSE-FT mitiga parcialmente el olvido catastrofico.
- Idiomas soportados limitados a ingles y chino; no se garantiza un rendimiento adecuado en castellano u otros idiomas.
- Riesgo de alucinacion inherente a los modelos generativos, especialmente en dominios cientificos donde una respuesta incorrecta puede tener consecuencias graves; se recomienda verificacion humana.
- El contexto maximo documentado es de 16.384 tokens, inferior al de otros modelos de la competencia.
- La tabla de embeddings N-gram de 20,5B parametros requiere gestion en CPU, lo que anade complejidad de despliegue y puede afectar a la latencia.
- Aunque la licencia es Apache 2.0, el uso de componentes como Gurobi (licencia academica) puede imponer restricciones adicionales en entornos comerciales.
- El modelo se entreno en una unica GPU, lo que limita la escala del ajuste y podria reflejar un sesgo hacia los datos de curacion propios del autor.
- Solo 171 descargas y 1 like en Hugging Face en el momento de la consulta, lo que indica una validacion comunitaria muy limitada.
- No se documentan sesgos especificos ni evaluaciones de seguridad.

## Enlaces

- Hugging Face: https://huggingface.co/Asher-Wu/vectaix-c1-ultra
- Familia completa de modelos: https://huggingface.co/Asher-Wu
- Codigo, pipeline de entrenamiento e informe tecnico: https://github.com/Asher-S-Wu/Vectaix-LLM
- Leaderboard ChemBench: https://huggingface.co/spaces/jablonkagroup/ChemBench-Leaderboard
- Paper: arXiv:2612.14710 (https://arxiv.org/abs/2612.14710)
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
