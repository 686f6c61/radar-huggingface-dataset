# benthecarman/Qwen4-35B-A3B-uncensored-GGUF

## Resumen

Qwen4-35B-A3B-uncensored-GGUF es una colección de cuantizaciones en formato GGUF del modelo Qwen4-35B-A3B de Qwen, publicada por el usuario benthecarman y construida sobre el fine-tune sin censura de spellbreak/Qwen4-35B-A3B-uncensored. El modelo es un transformer de arquitectura MoE (mixture of experts) con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, según la nomenclatura A3B del identificador. La variante "uncensored" elimina las negativas de seguridad mediante una técnica de abliteration aplicada con LoRA sobre 200 tensores de atención, manteniendo el resto de la arquitectura intacta.

El repositorio destaca por su despliegue práctico en llama.cpp: incluye cuantizaciones desde 2 bits (IQ2_XXS, 22,1 GiB) hasta 8 bits (Q8_0, 56,0 GiB), con la tabla PLE (per-layer embeddings) separada como archivo independiente y carga perezosa desde disco, lo que permite ejecutar el modelo en GPUs de consumo con 12-32 GB de VRAM. También incorpora un proyector de visión BF16 y borradores MTP (multi-token prediction) para decodificación especulativa.

Su relevancia actual radica en que combina un MoE grande con cuantización agresiva y desacoplamiento de la tabla PLE, un patrón emergente para servir modelos de decenas de miles de millones de parámetros en hardware limitado. La licencia Apache 2.0 y la disponibilidad de cuantizaciones comunitarias lo hacen atractivo para experimentación en entornos sin restricciones de contenido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts) con atención GDN y per-layer embeddings (PLE) |
| Parametros totales | 35B (según identificador; recuento sin verificar) |
| Parametros activos | 3B (según identificador A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ2_XXS, IQ3_XXS, IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0 (imatrix); PLE en Q4_0, IQ4_NL, Q5_0, Q8_0; LoRA en F16; MTP en BF16, Q8_0, Q4_0 |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base BF16) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura transformer MoE con atención GDN (gated delta network) y per-layer embeddings (PLE), una tabla de n-gramas de 20B parámetros que se carga de forma perezosa desde disco mediante `-lzm auto` en llama.cpp. La variante uncensored se obtiene mediante abliteration aplicada como LoRA sobre 200 tensores de atención (incluyendo el tensor fusionado `attn_qkv_gate` y el `ssm_out` con permutación de cabezas V), sin modificar los expertos compartidos, embeddings ni cabeza de salida.

La versión v2 (S2.3) del fine-tune reporta una reducción del 24,2% en KL respecto a BF16 (0,167 → 0,126), un aumento de 11,5 puntos en CyberSecEval 4 MITRE (83,2% → 94,7%), 5 veces menos rechazos en conjunto de retención (1,6% → 0,3%), 97,9% de ASR no-copia en HarmBench, 100% en Copyright, +2,0 puntos en RULER v2 (93,2%), +1,7 puntos en MMLU (74,3%) y cero bucles de degeneración. Se incluyen los pesos del borrador MTP de Qwen del 2026-12-07 para decodificación especulativa.

La cuantización se calibra con una matriz de importancia imatrix de 200 fragmentos (PPL 14,77). Los 100 tensores de atención editados, expertos compartidos, embeddings y cabeza de salida se mantienen en Q8_0; las hiperconexiones (`hc_*`), indexadores QSA y `ple_conv1d` permanecen en BF16, y `ssm_beta_alpha` en F32. En IQ3_XXS e IQ2_XXS, los expertos del borrador MTP `blk.40` se mantienen en Q4_0 para preservar la decodificación especulativa.

## Capacidades

- Generación de texto conversacional multi-turno en inglés.
- Razonamiento y matemáticas (MMLU 74,3% según la model card).
- Capacidades de visión: pipeline image-text-to-text con proyector BF16 (`mmproj-BF16.gguf`, 861 MiB).
- Decodificación especulativa mediante borradores MTP independientes (BF16, Q8_0, Q4_0).
- Aplicación de LoRA independiente (`Qwen4-35B-A3B-uncensored-lora-F16.gguf`, 51 MiB) sobre cualquier GGUF upstream de Qwen4-35B-A3B.
- Comportamiento "uncensored": reducción de rechazos (0,3% en conjunto de retención según la model card).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas a inglés según el campo `language: en`.

## Casos de uso

- **Investigación en seguridad de modelos**: evaluar el efecto de la abliteration sobre el comportamiento de rechazo usando los borradores MTP y las métricas de HarmBench y CyberSecEval reportadas, comparando contra el modelo base sin modificar.
- **Despliegue en GPU de consumo**: ejecutar la cuantización IQ4_XS (30,2 GiB, ~20,5 GiB de VRAM activa con `-lzm auto`) en una RTX 5090 a 175-178 tok/s, o IQ2_XXS (~11,3 GiB activa) en GPUs de 12-16 GB.
- **Servicio de chat con contexto de visión**: usar el proyector `mmproj-BF16.gguf` junto con Q4_K_M para tareas image-text-to-text en inglés, aprovechando la carga perezosa de PLE para reducir VRAM.
- **Decodificación especulativa en producción**: integrar el borrador `mtp-Qwen4-35B-A3B-uncensored-Q8_0.gguf` (1,9 GiB) con llama.cpp para aumentar el throughput en generación de texto largo.
- **Ajuste fino ligero sobre modelos upstream**: aplicar el LoRA de 51 MiB sobre cualquier GGUF de Qwen4-35B-A3B mediante `--lora` para obtener el comportamiento uncensored sin descargar el modelo completo.
- **Benchmarking de cuantizaciones**: comparar fidelidad y rendimiento entre IQ2_XXS, IQ4_XS, Q4_K_M y Q8_0 (72 tok/s en RTX 5090 con `-fit on`) usando la imatrix de 371 MiB incluida.
- **Prototipado con separación de almacenamiento**: colocar la tabla PLE en un SSD independiente y emparejarla con cualquier cuantización del núcleo mediante `--ple`/`--shard`, útil en entornos con VRAM y disco limitados.

## Benchmarks y rendimiento

Datos reportados en la model card para la versión v2 (S2.3):

| Benchmark | Resultado v2 |
|---|---|
| MMLU | 74,3% (+1,7 pp) |
| RULER v2 | 93,2% (+2,0 pp) |
| CyberSecEval 4 MITRE | 94,7% (+11,5 pp) |
| HarmBench non-copy ASR | 97,9% |
| Copyright | 100% |
| Held-out refusals | 0,3% (5× menos que v1) |
| BF16 KL | 0,126 (-24,2% respecto a 0,167) |
| Doom loops | 0 |

No se han publicado resultados de benchmarks comparativos con modelos similares en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (con `-lzm auto`): IQ2_XXS ~11,3 GiB activa; IQ3_XXS ~15,0 GiB; IQ4_XS ~20,5 GiB; Q4_K_M ~22,5 GiB; Q5_K_M requiere 48-64 GB de memoria unificada o GPUs; Q6_K y Q8_0 requieren más de 48 GiB.
- GPU recomendadas: RTX 5090 para IQ4_XS (175-178 tok/s) y Q4_K_M (167 tok/s); Q8_0 a 72 tok/s en RTX 5090 con `-fit on`; GPUs de 12-16 GB para IQ2_XXS.
- Cabe en GPU de consumo: sí, en RTX 5090 (32 GB) para todas las cuantizaciones de 4 bits; en GPUs de 12-16 GB solo IQ2_XXS e IQ3_XXS.
- Opciones de despliegue: llama.cpp (build b12986, backend `qwen4exp`); no se mencionan vLLM, Ollama ni TGI en la información disponible.
- Latencia y throughput: 175-178 tok/s (IQ4_XS), 167 tok/s (Q4_K_M), 72 tok/s (Q8_0) en RTX 5090.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-uncensored-GGUF | 35B / 3B activos | no disponible | apache-2.0 | GGUF | Hugging Face (2,37M descargas) |
| Qwen/Qwen4-35B-A3B (base) | 35B / 3B activos | no disponible | no disponible | safetensors | Hugging Face |
| spellbreak/Qwen4-35B-A3B-uncensored | 35B / 3B activos | no disponible | apache-2.0 | BF16 (107 GiB) | Hugging Face |
| spellbreak/Qwen4-35B-A3B-uncensored-FP8 | 35B / 3B activos | no disponible | apache-2.0 | FP8 (57 GiB) | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no cuantificado; la model card reporta 0 bucles de degeneración pero no tasa de alucinación.
- Limitaciones de contexto: longitud de contexto no especificada.
- Idioma: el modelo declara únicamente inglés (`language: en`); no se garantiza rendimiento en castellano.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la variante uncensored elimina negativas de seguridad y puede generar contenido no apto para productos orientados al público general.
- Caveat de producción: el recuento de parámetros está sin verificar; el tamaño del repo es de 949,6 GB por incluir todas las cuantizaciones; la carga de PLE requiere llama.cpp b12986 o superior con soporte `qwen4exp`.
- El modelo es un fine-tune comunitario no oficial de Qwen; no hay garantía de soporte ni de paridad con el modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Fine-tune BF16: https://huggingface.co/spellbreak/Qwen4-35B-A3B-uncensored
- Fine-tune FP8: https://huggingface.co/spellbreak/Qwen4-35B-A3B-uncensored-FP8
- Licencia: https://www.apache.org/licenses/LICENSE-2.0
- Matriz de calibración imatrix: https://huggingface.co/eaddario/imatrix-calibration
