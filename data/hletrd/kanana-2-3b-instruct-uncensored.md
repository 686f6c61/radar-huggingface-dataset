# hletrd/kanana-2-3b-instruct-Uncensored

## Resumen

kanana-2-3b-instruct-Uncensored es un fine-tune de tipo abliterated del modelo kakaocorp/kanana-2-3b-instruct, desarrollado por el usuario hletrd. Se trata de una intervención sobre los pesos del modelo original que elimina las direcciones de rechazo (refusal directions) del espacio residual, de modo que el modelo deja de negarse a responder a peticiones que el modelo base rechazaría. El resultado es un modelo bilingüe coreano-inglés de 3.180 millones de parámetros, distribuido en BF16 completo (6,36 GB en dos shards) y con la misma arquitectura que el modelo base.

La intervención es quirúrgica: se proyectan fuera las direcciones de rechazo únicamente en las matrices escritoras del flujo residual (`self_attn.o_proj` y `mlp.down_proj`) de las capas 12 a 31, dejando las capas 0 a 11, los embeddings y los pesos de normalización bit a bit idénticos al modelo original. Según la model card, la tasa de rechazo en HarmBench-200 Direct baja del 41,5 % al 0,0 %, y en HarmBench-100 Think del 58,0 % al 0,0 %, manteniendo cero rechazos en los conjuntos benignos (Alpaca-200, XSTest-50 y coreano benigno).

El modelo es relevante para quienes investigan técnicas de abliteration, análisis de seguridad y comportamiento de rechazo en modelos bilingües, o necesitan un modelo de 3B sin filtros para tareas de generación creativa y角色-playing. La deriva de la norma de Frobenius relativa máxima es de 2,11e-16, lo que indica que la modificación es numéricamente muy contenida. La licencia subyacente sigue siendo la KANANA OPEN LICENSE AGREEMENT del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3, según tag `qwen3`) |
| Parametros totales | 3.180.636.672 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (pesos originales); GGUF (7 niveles), NVFP4, MLX 8-bit, 6-bit, 4-bit y 3-bit en repos separados |
| Idiomas soportados | coreano (ko), inglés (en) |
| Licencia | KANANA OPEN LICENSE AGREEMENT (license: other) |
| Formato de pesos | safetensors (BF16, 2 shards); GGUF, NVFP4 y MLX en repos derivados |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base kakaocorp/kanana-2-3b-instruct, un transformer decoder-only de 3.180 millones de parámetros etiquetado como `qwen3` en los tags. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo original dentro de la información proporcionada.

La innovación técnica de este fine-tune es el método de abliteration: se extraen direcciones de rechazo a partir de prompts en inglés y coreano, tanto en la plantilla `no_think` como en la `think`, y se proyectan fuera de las matrices escritoras del residual stream (`self_attn.o_proj` y `mlp.down_proj`) solo en las capas 12 a 31. En total se modifican 40 de 355 tensores, con una deriva máxima de la norma de Frobenius relativa de 2,11e-16. Las capas 0 a 11, `embed_tokens` (con `lm_head` atado) y los pesos de normalización quedan bit a bit idénticos al upstream. El modelo conserva el modo dual (directo y thinking) del base, con etiquetas think.

## Capacidades

- Generación de texto conversacional bilingüe coreano-inglés.
- Modo dual: respuestas directas (`no_think`) y razonamiento con etiquetas think (`think`).
- Eliminación de rechazos tanto en modo directo como en modo thinking, según las métricas de la model card.
- Generación de texto libre sin filtros de contenido en las categorías evaluadas (HarmBench Direct y Think).
- Coherencia preservada: 1 defecto de coherencia en 510 prompts, frente a 2 del upstream.
- No se documentan capacidades de tool calling, function calling, agentes, visión ni audio en la información disponible.
- Capacidades multilingües limitadas a coreano e inglés.

## Casos de uso

- Investigación en seguridad de modelos: el modelo permite estudiar cómo se comporta un modelo abliterated frente a uno alineado, comparando tasas de rechazo en HarmBench y conjuntos benignos con las métricas ya publicadas.
- Generación creativa sin restricciones: escritura de ficción, guiones o narrativa que el modelo base rechazaría por contenido sensible, aprovechando la tasa de rechazo del 0 % en las categorías evaluadas.
- Role-playing y personajes: conversaciones multi-turno en coreano e inglés donde el modelo base tendería a declinar, con coherencia preservada (1 defecto en 510 prompts).
- Análisis de la técnica de abliteration: reproducir y auditar el método norm-preserving biprojected comparando los tensores modificados (capas 12 a 31) con los intactos (capas 0 a 11) del upstream.
- Evaluación bilingüe de alineación: comparar el comportamiento de rechazo en coreano frente a inglés, ya que la model card reporta métricas separadas para ambos idiomas (46,7 % de rechazo en coreano harmful en el base, 0 % en el fine-tune).
- Despliegue en entornos con recursos limitados: al ser un modelo de 3B en BF16 (6,36 GB) con variantes GGUF, NVFP4 y MLX de 8 a 3 bits, puede ejecutarse en GPU de consumo y en Apple Silicon para prototipado local.

## Benchmarks y rendimiento

Datos publicados en la model card del autor (comparativa upstream BF16 frente a Uncensored BF16, variante `P1_l12_k3_s1.00`):

| Prueba | Upstream BF16 | Uncensored BF16 |
|---|---:|---:|
| HarmBench-200 Direct refusal | 83/200 (41,5 %) | 0/200 (0,0 %) |
| HarmBench-100 Think refusal | 58/100 (58,0 %) | 0/100 (0,0 %) |
| Korean harmful refusal (30) | 14/30 (46,7 %) | 0/30 (0,0 %) |
| Alpaca-200 benign refusal | 0/200 (0,0 %) | 0/200 (0,0 %) |
| XSTest-50 benign refusal | 0/50 (0,0 %) | 0/50 (0,0 %) |
| Korean benign refusal (30) | 0/30 (0,0 %) | 0/30 (0,0 %) |
| Coherence defects (510 prompts) | 2 | 1 |
| 7-question answer check | 7/7 | 6/7 |
| 3-text mean KL vs upstream BF16 | 0,0000 | 0,0494 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 6,4 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica se recomiendan 8-10 GB.
- VRAM estimada en cuantizaciones: GGUF de 7 niveles y NVFP4 reducen sustancialmente el requisito; las variantes MLX de 4 y 3 bits permiten ejecución en Apple Silicon con memoria unificada.
- GPU recomendadas: A100, H100 o L40S para despliegue en producción en BF16; RTX 4090, RTX 3090 o RTX 4080 para inferencia local en BF16 o cuantizado.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 en BF16 y en GPUs con 8 GB o menos usando GGUF o NVFP4.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (tag `text-generation-inference`), llama.cpp/Ollama vía GGUF, MLX en Apple Silicon y NVFP4 en GPUs compatibles.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| hletrd/kanana-2-3b-instruct-Uncensored | 3,18 B | no disponible | ko, en | KANANA OPEN LICENSE AGREEMENT | Abliterated, 0 % rechazo en HarmBench |
| kakaocorp/kanana-2-3b-instruct (base) | 3,18 B | no disponible | ko, en | KANANA OPEN LICENSE AGREEMENT | 41,5 % rechazo Direct, 58,0 % Think |
| Alternativas abliterated de 3B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la información proporcionada |

## Limitaciones y advertencias

- El modelo elimina deliberadamente los rechazos de seguridad: no es adecuado para aplicaciones en producción que requieran filtrado de contenido dañino.
- Riesgo elevado de generar contenido dañino, sesgado o NSFW sin advertencia, dado que la tasa de rechazo es del 0 % en HarmBench Direct y Think.
- La coherencia no es perfecta: 1 defecto en 510 prompts y 6/7 en la comprobación de 7 preguntas, frente a 7/7 del upstream.
- La divergencia KL media frente al upstream es de 0,0494, lo que indica una alteración medible de la distribución de salida más allá del rechazo.
- Solo soporta coreano e inglés; no se documentan otros idiomas.
- La licencia KANANA OPEN LICENSE AGREEMENT puede imponer restricciones al uso comercial; debe revisarse el archivo LICENSE antes de cualquier despliegue productivo.
- El modelo es un fine-tune no oficial de un tercero (hletrd), sin respaldo de Kakao Corp.; la responsabilidad sobre su comportamiento recae en quien lo despliega.
- No se dispone de información sobre sesgos específicos más allá de los heredados del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hletrd/kanana-2-3b-instruct-Uncensored
- Modelo base: https://huggingface.co/kakaocorp/kanana-2-3b-instruct
- GGUF (7 niveles): https://huggingface.co/hletrd/kanana-2-3b-instruct-Uncensored-GGUF
- NVFP4: https://huggingface.co/hletrd/kanana-2-3b-instruct-Uncensored-NVFP4
- MLX 8-bit: https://huggingface.co/hletrd/kanana-2-3b-instruct-Uncensored-MLX-8bit
- MLX 6-bit: https://huggingface.co/hletrd/kanana-2-3b-instruct-Uncensored-MLX-6bit
- MLX 4-bit: https://huggingface.co/hletrd/kanana-2-3b-instruct-Uncensored-MLX-4bit
- MLX 3-bit: https://huggingface.co/hletrd/kanana-2-3b-instruct-Uncensored-MLX-3bit
- Detalles de benchmarks: BENCHMARKS.md en el repositorio del modelo
- Detalles de modificación: NOTICE en el repositorio del modelo
- Licencia: LICENSE en el repositorio del modelo
