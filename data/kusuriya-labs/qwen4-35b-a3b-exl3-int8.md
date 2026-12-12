# kusuriya-labs/Qwen4-35B-A3B-EXL3-INT8

## Resumen

Qwen4-35B-A3B-EXL3-INT8 es un repositorio de cuantizacion del modelo base Qwen/Qwen4-35B-A3B, un transformer de tipo Mixture-of-Experts (MoE) desarrollado por el equipo Qwen de Alibaba. Este repositorio, publicado por kusuriya-labs, no contiene pesos en formato estandar sino pesos cuantizados en formato EXL3-INT8 y tablas PLE (Per-Layer Embedding / N-gram) para el motor de inferencia `shelf`, una implementacion propia orientada a GPUs AMD ROCm.

El modelo base combina una arquitectura MoE con 35 mil millones de parametros totales y 3 mil millones activos por token, e incorpora capacidades multimodales de entrada imagen-texto. La cuantizacion aqui presentada ofrece tres niveles de precision (4, 5 y 6 bits por peso) que reducen el peso del cuerpo del modelo a entre 18,35 y 26,12 GiB, ademas de tablas N-gram complementarias de 4, 6 y 8 bits.

La relevancia de este repositorio es doble: por un lado permite ejecutar un modelo MoE multimodal de 35B en una unica GPU de consumo profesional con 32 GB (AMD Radeon AI PRO R9700), y por otro documenta con detalle metricas de fidelidad (KLD, PPL, coincidencia top-1) frente a la referencia BF16, algo poco habitual en cuantizaciones comunitarias. Es importante senalar que estos pesos no son cargables por Transformers, vLLM ni ExLlamaV3 estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) multimodal con MTP (multi-token prediction) |
| Parametros totales | 35 mil millones (modelo base) |
| Parametros activos | 3 mil millones (modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3-INT8 con variantes 4 bpw, 5 bpw y 6 bpw; tablas PLE en ngram-q v1 (4, 6 y 8 bits) |
| Idiomas soportados | Ingles (en), japones (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | EXL3-INT8 (`mul1 = 0x00DCD12D`) y `ngram-q` v1 para `shelf`; no compatible con safetensors estandar, GGUF, Transformers, vLLM ni ExLlamaV3 |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE con 35B parametros totales y 3B activos, con capacidad multimodal de entrada imagen-texto. La model card del repositorio de cuantizacion menciona componentes GDN, MoE y QSA (atención con proyecciones q/k/v/o), asi como una cabeza MTP (multi-token prediction) que actua como draft head para decodificacion especulativa. No se dispone de informacion sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO, ya que la model card del repositorio cuantizado no los detalla.

La innovacion tecnica principal de este repositorio es el esquema de cuantizacion EXL3-INT8 combinado con tablas PLE (Per-Layer Embedding / N-gram). El cuerpo se cuantiza de forma mixta: en la variante 4 bpw el tronco principal usa 4 bits con capas QSA `k/v/o_proj` a 6 bpw, `q_proj` y `shared_expert` a 5 bpw (media de 4,015 bpw), LM head y vision a 6 bpw, y MTP fijo a 4 bpw en las tres variantes. `embed_tokens` usa `Int8W32` y el esquema Hybrid-HC mantiene las capas L0-L19 en F16 y L20-L39 en Int8W32. Las tablas PLE usan cuantizacion Lloyd-Max por filas (4 bits), block quant de grupo 32 (6 bits) o cuantizacion por filas (8 bits), con 16 cabezas de 128 dimensiones y 160.003.086 filas.

## Capacidades

- Generacion de texto y razonamiento en ingles y japones.
- Procesamiento de entrada imagen-texto (pipeline `image-text-to-text`), heredado del modelo base multimodal.
- Decodificacion especulativa mediante cabeza MTP, con aceleracion medida en modo MTP k=2 + ngram.
- Soporte de tablas N-gram externas (ngram4, ngram6, ngram8) que actuan como memoria de embeddings por capa.
- Capacidades de codigo y matematicas: no confirmadas explicitamente en la informacion disponible, aunque plausibles en un modelo Qwen de esta generacion.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking (etiquetas think): no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en GPU AMD de 32 GB: el modelo en 4 bpw ocupa 17,08 GiB de arena de pesos y deja 11,09 GiB de KV, permitiendo servir un MoE de 35B en una unica Radeon AI PRO R9700 sin infraestructura multi-GPU.
- Despliegue de bajo coste con ROCm: al usar el motor `shelf` sobre ROCm, encaja en entornos donde no hay GPUs NVIDIA disponibles pero si aceleradores AMD profesionales.
- Procesamiento de imagenes y texto combinados: el pipeline image-text-to-text permite tareas de descripcion de imagenes o VQA en ingles y japones, util para moderacion de contenido visual o catalogacion.
- Atencion al cliente en japones: el soporte nativo de `ja` y `en` lo hace adecuado para asistentes conversacionales bilingues en mercados nipones.
- Servicio de alta concurrencia con KV amplio: la variante 4 bpw admite hasta 2.184.496 tokens de KV en modo MTP, adecuada para sesiones multi-turno largas o lotes grandes.
- Experimentacion con cuantizacion y decodificacion especulativa: investigadores pueden comparar las tres variantes (4/5/6 bpw) con metricas KLD y PPL publicadas para estudiar el compromiso precision-velocidad.
- Prototipado de pipelines multimodales en local: la combinacion de vision a 6 bpw y LM head a 6 bpw permite probar aplicaciones imagen-texto sin depender de APIs en la nube.

## Benchmarks y rendimiento

Metricas publicadas por el autor, medidas en 1x AMD Radeon AI PRO R9700 (32 GB, arena de 30,98 GiB), KV `rotg4:k4v4`, `mc=1`, con `ple-ngram4`, `head_bits=6`, `vision_bits=6` y `mtp_bits=4` fijo. Referencia BF16 con PPL 1,8810 sobre 8 casos y 20.841 posiciones.

| Metrica | 4 bpw | 5 bpw | 6 bpw |
|---|---:|---:|---:|
| Tamano de rama | 18,35 GiB | 22,21 GiB | 26,12 GiB |
| Arena de pesos en GPU | 17,08 GiB | 20,93 GiB | 24,85 GiB |
| KV residual (MTP) | 11,09 GiB (2.184.496 tok) | 8,43 GiB (1.660.848 tok) | 4,52 GiB (888.128 tok) |
| KV residual (AR) | 11,78 GiB (2.321.392 tok) | 8,94 GiB (1.760.720 tok) | 5,03 GiB (988.000 tok) |
| mean KLD (KV bf16) / top-1 | 0,025020 / 96,11% | 0,019522 / 96,31% | 0,016307 / 96,68% |
| mean KLD (KV rotg4:k4v4) / top-1 | 0,026700 / 95,89% | 0,021963 / 96,32% | 0,018652 / 96,52% |
| PPL (rotg4:k4v4, delta) | 1,8889 (+0,42%) | 1,8898 (+0,47%) | 1,8862 (+0,28%) |
| pp_2k / pp_16k (tok/s GPU) | 8.642,42 / 8.458,09 | 8.608,41 / 8.524,11 | 8.500,87 / 8.509,31 |
| Serve AR c1 | 117,69 tok/s | 117,40 tok/s | 111,94 tok/s |
| Serve MTP k=2 + ngram | 198,37 tok/s | 140,82 tok/s | 138,95 tok/s |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: entre 17,08 GiB (4 bpw) y 24,85 GiB (6 bpw) solo para pesos, mas el KV cache (hasta 11,09 GiB adicionales en 4 bpw).
- GPU probada: 1x AMD Radeon AI PRO R9700 (32 GB) con ROCm; el autor documenta un presupuesto de arena de 30,98 GiB.
- GPUs NVIDIA (A100, H100, RTX 4090): no validadas en la informacion disponible; el motor `shelf` esta orientado a ROCm.
- Cabe en GPU de consumo profesional de 32 GB (R9700). En GPUs de 24 GB (RTX 4090) el 6 bpw no cabria con KV; el 4 bpw podria ajustarse pero no esta confirmado.
- Opciones de despliegue: exclusivamente `shelf` (https://github.com/kusuriya-labs/shelf). No es compatible con vLLM, llama.cpp, Ollama, TGI, Transformers ni ExLlamaV3.
- Throughput medido: prefill de 8.458-8.642 tok/s a 2k-16k; decodificacion AR de 111-118 tok/s; decodificacion con MTP k=2 + ngram de 138-198 tok/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / motor | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | Apache 2.0 | Safetensors, Transformers, vLLM | Hugging Face oficial |
| Qwen4-35B-A3B-EXL3-INT8 (este) | 35B totales / 3B activos | no disponible | Apache 2.0 | EXL3-INT8 + ngram-q, solo `shelf` | Hugging Face (kusuriya-labs) |
| Otras cuantizaciones GGUF/AWQ del base | 35B / 3B | no disponible | Apache 2.0 | GGUF, AWQ, GPTQ | Depende del publicador |

No se dispone de datos de benchmarks comparativos con modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Incompatibilidad de motor: los pesos EXL3-INT8 y las tablas `ngram-q` solo cargan con `shelf` sobre ROCm; no funcionan en Transformers, vLLM, llama.cpp, Ollama, TGI ni ExLlamaV3. Esto limita drasticamente la portabilidad.
- La cabeza MTP esta fija a 4 bpw en las tres variantes, lo que puede afectar a la calidad de la decodificacion especulativa frente al modelo original.
- Idiomas limitados a ingles y japones; el rendimiento en castellano no esta garantizado ni documentado.
- Riesgo de alucinacion y sesgos: no documentado en la model card del repositorio cuantizado; se heredan los del modelo base Qwen4-35B-A3B, no descritos aqui.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre la fidelidad de la cuantizacion en dominios distintos a los medidos (8 casos, 20.841 posiciones).
- El repositorio tiene muy poca traccion (27 descargas, 0 likes) y fue creado en diciembre de 2026; no hay validacion independiente de las metricas publicadas.
- El modelo base referenciado (Qwen4-35B-A3B) no dispone de model card detallada en la informacion proporcionada, por lo que se desconocen detalles de entrenamiento, contexto maximo y sesgos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kusuriya-labs/Qwen4-35B-A3B-EXL3-INT8
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Revision del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/e45bb9529f2e6c3f4c2c91926a3e1619f296d
- Revision alternativa del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/c93e56b88723044caa5fb44d752795e41f7a0cc8
- Motor de inferencia `shelf`: https://github.com/kusuriya-labs/shelf
