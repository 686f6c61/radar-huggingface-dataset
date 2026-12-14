# Jugan1996/GLM-4.7-Flash-WarpBit-T1.5

## Resumen

GLM-4.7-Flash-WarpBit-T1.5 es una cuantización extrema del modelo `zai-org/GLM-4.7-Flash` de Zhipu AI, un transformer MoE con Multi-Head Latent Attention (MLA) de clase 30B orientado a razonamiento y generación de código. El autor, Jugan1996, aplica la técnica propietaria WarpBit v0.6 en su variante T1.5, un esquema de cuantización data-free (sin calibración ni destilación) que reduce el checkpoint original de 58,16 GiB en BF16 a 7,336 GiB en disco, un factor de compresión de 7,93×.

La relevancia de esta ficha radica en que el modelo resultante cabe en GPUs de consumo de 8 y 12 GB con cero offloading, alcanzando 7,024 GiB residentes y 7,100 GiB de pico en una RTX 3060 de 12 GB. El autor reporta 14,38 tok/s en decodificación eager con batch 1 y un 80,0% de pass@1 en una suite propia de ejecución real de Python.

La cuantización es selectiva por componente: los expertos MoE enrutados (46 capas × 64 expertos) se comprimen a 1,50 bits por peso, mientras que las proyecciones densas y los expertos compartidos se mantienen a 4,125 bits. Los cuellos de botella MLA, los routers y las normas se conservan en BF16/FP32 sin pérdida para proteger la compresión latente y RoPE.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con Multi-Head Latent Attention (MLA), 47 capas principales, 64 expertos enrutados + 1 compartido, capa MTP nativa (47) |
| Parametros totales | 30B-class (46 capas × 64 expertos, 28,39B en expertos enrutados + 2,70B densos + 138,6M protegidos) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | WarpBit v0.6 T1.5: 1,50 b/w en expertos MoE, 4,125 b/w en densos, BF16/FP32 en MLA bottlenecks, routers y normas |
| Idiomas soportados | en, zh |
| Licencia | MIT (la model card menciona además AGPL 3.0 / comercial en el runtime WarpBit) |
| Formato de pesos | safetensors (2 shards) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con atención latente multi-cabeza (MLA), 47 capas principales y 64 expertos enrutados más uno compartido por capa, con una capa MTP (multi-token prediction) nativa en la posición 47 que se preserva en el checkpoint para pipelines de decodificación especulativa. El modelo original es un checkpoint de razonamiento con RLHF orientado a thinking.

La cuantización WarpBit v0.6 T1.5 es 100% data-free: no requiere calibración ni destilación. Aplica una asignación de precisión consciente de la arquitectura: los expertos enrutados usan un esquema de 1024 estados `F2-FastReg-v3` a 1,50 b/w con 8,873 dB de SQNR; las proyecciones densas, expertos compartidos, `q_b`, `kv_b`, `o_proj` y `lm_head` usan `H4-Chirp` a 4,125 b/w con 19,877 dB de SQNR; y los cuellos de botella MLA (`q_a_proj`, `kv_a_proj_with_mqa`), routers, `e_score_correction_bias` y normas se mantienen íntegros en BF16/FP32. El runtime requiere compilar kernels CUDA propios mediante el repositorio WarpBit.

## Capacidades

- Generación de texto y razonamiento: el modelo base es un modelo de razonamiento nativo con modo thinking activable mediante etiquetas think.
- Generación de código: verificado con un 80,0% de pass@1 en una suite de ejecución real de Python con `enable_thinking=False`.
- Razonamiento multi-paso y agentes: etiquetado explícitamente como modelo orientado a agentes en la model card.
- Capacidades multilingües limitadas a inglés y chino.
- Decodificación especulativa: la capa MTP 47 se conserva para pipelines de speculative decoding.
- Tool calling / function calling: no disponible en la información proporcionada.
- Visión y audio: no disponible.

## Casos de uso

- Despliegue en GPUs de consumo: el modelo cabe en 7,10 GiB de pico en una RTX 3060 de 12 GB, lo que permite ejecutar un MoE de clase 30B en hardware de gama media sin offloading a CPU.
- Asistente de código local: con un 80,0% de pass@1 en ejecución real de Python y `enable_thinking=False`, es adecuado para autocompletado y generación de funciones en entornos sin conectividad o con requisitos de privacidad.
- Prototipado de agentes: la capa MTP preservada y el soporte de decodificación especulativa permiten construir pipelines de agentes con latencia reducida en estaciones de trabajo modestas.
- Evaluación de técnicas de cuantización: sirve como referencia reproducible para investigadores que comparan esquemas data-free frente a calibrados, dado que el autor publica SQNR por componente.
- Razonamiento en chino e inglés: útil para tareas de análisis y resumen bilingüe en despliegues con recursos limitados.
- Educación e investigación: permite estudiar el comportamiento de un MoE de 64 expertos en una sola GPU, algo inviable con el checkpoint BF16 de 58,16 GiB.

## Benchmarks y rendimiento

| Benchmark | Resultado | Protocolo |
|---|---|---|
| Python exec() pass@1 | 80,0% (8/10) | Suite de tests reales, `enable_thinking=False` |
| Velocidad de decodificación eager B=1 | 14,38 tok/s | Generación de 128 tokens, sin CUDA Graph |
| WikiText-2 test PPL | 23,5063 | Split exacto 32 × 512 de wikitext-2-raw-v1 |
| VRAM residente / pico | 7,02 / 7,10 GiB | RTX 3060 12 GB, cero offloading |

Los datos proceden de la model card del autor y no han sido verificados de forma independiente.

## Requisitos de hardware

- VRAM estimada: 7,02 GiB residentes y 7,10 GiB de pico en inferencia.
- GPU verificada: NVIDIA RTX 3060 12 GB; según el autor, cabe en GPUs de 8 y 12 GB sin offloading.
- GPUs recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090; el runtime indica kernels compilados para RTX 30/40/50.
- Cabe en GPU de consumo: sí, en cualquier GPU con al menos 8 GB de VRAM.
- Opciones de despliegue: exclusivamente el runtime WarpBit v0.6 (repositorio GitHub, compilación de kernels CUDA mediante `warpbit build`). No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 14,38 tok/s en decodificación eager batch 1; el autor indica que aún no hay CUDA Graph.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| GLM-4.7-Flash-WarpBit-T1.5 | 30B-class MoE (cuantizado a 7,34 GiB) | no disponible | MIT | Hugging Face, ModelScope |
| zai-org/GLM-4.7-Flash (base BF16) | 30B-class MoE | no disponible | no disponible | Hugging Face |
| Alternativas de tamaño similar | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos con otros modelos en la información proporcionada.

## Limitaciones y advertencias

- El modelo solo soporta inglés y chino; no se garantiza un rendimiento adecuado en castellano.
- La cuantización a 1,50 b/w en los expertos introduce pérdida (8,873 dB SQNR); el rendimiento puede degradarse en tareas distintas a las evaluadas.
- Los benchmarks publicados son de elaboración propia del autor, con una muestra pequeña (10 tests de Python) y sin verificación independiente.
- El modelo base es de razonamiento nativo; con thinking activado requiere al menos 768 tokens de salida para funcionar correctamente, lo que afecta a la latencia.
- Dependencia total del runtime WarpBit: no hay soporte para ecosistemas estándar como vLLM, llama.cpp u Ollama, lo que limita la portabilidad.
- La licencia del checkpoint figura como MIT, pero la model card enlaza una licencia AGPL 3.0 / comercial para el runtime WarpBit; conviene revisar ambas antes de un uso comercial.
- Riesgo de alucinación y sesgos: no disponible en la información proporcionada.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado en diciembre de 2026; se trata de una publicación muy reciente y sin validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/Jugan1996/GLM-4.7-Flash-WarpBit-T1.5
- Modelo base: https://huggingface.co/zai-org/GLM-4.7-Flash
- Repositorio runtime WarpBit: https://github.com/Lishu-Technologies/WarpBit
- Documentación de arquitectura: https://github.com/Lishu-Technologies/WarpBit/blob/main/docs/ARCHITECTURE_V6.md
- Licencia comercial: https://github.com/Lishu-Technologies/WarpBit/blob/main/COMMERCIAL_LICENSE.md
- Espejo en ModelScope: https://modelscope.cn/models/jugan96/GLM-4.7-Flash-WarpBit-T1.5
