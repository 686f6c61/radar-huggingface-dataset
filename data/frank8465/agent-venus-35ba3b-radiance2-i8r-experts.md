# frank8465/Agent-Venus-35BA3B-radiance2-i8r-experts

## Resumen

Agent-Venus-35BA3B-radiance2-i8r-experts es una cuantización post-entrenamiento del modelo multimodal inclusionAI/Agent-Venus-35BA3B, publicada por el usuario frank8465 en Hugging Face. El modelo base es un transformer MoE de tipo image-text-to-text (entrada de imagen y texto, salida de texto) con una tabla PLE (n-gram) integrada; esta versión concreta cuantiza los expertos enrutados a int8 rotado (i8r) para reducir el peso en disco y memoria.

La relevancia de esta ficha radica en que el artefacto está orientado a despliegue en hardware AMD ROCm, concretamente gfx1151 (Strix Halo), con verificación de arranque y mediciones de latencia y throughput publicadas. El contenedor `.rad` ocupa 75,58 GiB en disco, de los cuales 38,15 GiB corresponden a la tabla PLE en BF16, y el autor reporta una validación KL frente a BF16 con acuerdo top-1 del 97,028 %.

Limitación crítica: el formato `.rad` solo carga en radiance, no en GGUF ni en safetensors, por lo que la portabilidad a otros runners es nula sin reconversión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text) con MTP y tabla PLE de n-gramas |
| Parametros totales | 35BA3B (según el modelo base; desglose total/activos no publicado aparte) |
| Parametros activos | 3B (indicado por el sufijo A3B del modelo base) |
| Longitud de contexto | No disponible en la información proporcionada (se sirve con `max-model-len=8192`) |
| Tipos de cuantizacion | Routed experts en i8r (int8 rotado, `i8*bf16[1x128]/fwht128`) y 4 tensores en IQ6R (trellis, `tcq=16`, `tcq_code=mad`, `transform=fwht128`); resto de tensores y tabla PLE en BF16 |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | `.rad` (radiance 2.13.0); no compatible con GGUF ni safetensors |
| Tamano del repositorio | 162,3 GB en Hugging Face; archivo `.rad` de 81.157.042.176 bytes (75,58 GiB) |
| SHA256 del archivo | `6dc01f347277816119d027872b0d337127dd8f18872bfdba9e76f4838f01ca79` |
| Revision del modelo base | `f24ab44072b4ab86b52c4c4ea2d2571aaf64b403` |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 40 capas de tronco más una capa MTP, orientado a entradas imagen-texto. El contenedor cuantizado incluye 22.148 pesos: 20.992 tensores de expertos enrutados cuantizados y 1.156 tensores mantenidos en BF16. De los expertos enrutados, 2 expertos (4 tensores) en la capa 0 llevan semillas IQ6R trellis con los Grams de calibración de este checkpoint, y los 10.494 expertos restantes están cuantizados a i8r mediante RTN sin calibración. Ningún experto enrutado queda en BF16. La tabla PLE `blk.1.ple_ngram.weight` (BF16, 160003584×128, 40,96 GB) se conserva intacta.

La conversión se hizo con radiance 2.13.0 en una tarjeta gfx1151 con `--gpus 0 --gpu-workers 1`. La validación KL se midió sobre 10.194 posiciones de 42 documentos (191.920 tokens) frente a una referencia BF16 del mismo checkpoint en el mismo host y motor: KL media 0,028327, mediana 0,0000066, p90 0,045526, p95 0,124925, p99 0,484004, p99,9 2,755853, p99,99 7,676547, máximo 8,934249; acuerdo top-1 del 97,028 %; ratio de PPL 0,9985 (2,1508 frente a 2,1541). El autor indica que cumple el umbral de KL media ≤ 0,03 y acuerdo top-1 ≥ 95 %. No se detalla en la información disponible el dataset de entrenamiento del modelo base ni si hubo RLHF o DPO.

## Capacidades

- Entrada multimodal image-text-to-text: el pipeline declarado es `image-text-to-text`, por lo que acepta imágenes junto a texto.
- Generación de texto en inglés.
- Razonamiento de tipo agente y uso de herramientas, coherente con el nombre del modelo base (Agent-Venus); no se detallan capacidades específicas de tool calling en la model card.
- Modelo MoE con 35B totales y 3B activos, pensado para equilibrio entre calidad y coste de inferencia.
- Tabla PLE de n-gramas para predicción de tokens, mantenida en BF16 para no degradar la calidad.
- No se documentan capacidades de audio, visión avanzada ni modos de pensamiento explícitos en la información disponible.

## Casos de uso

- Atención al cliente multimodal en inglés: el modelo acepta imagen y texto, y puede gestionar conversaciones con ventana de 8.192 tokens en la configuración de servicio publicada, suficiente para historiales multi-turno con capturas o adjuntos.
- Despliegue local en hardware AMD Strix Halo (gfx1151): con `ngram-placement: disk` el peso residente baja a 37,43 GiB, lo que permite ejecutarlo en una única tarjeta con 36,40 GiB ocupados según la prueba de arranque del autor.
- Procesamiento de documentos con código y herramientas: la prueba de decodificación del autor usa un documento `code+prose+tools` de 7.151 tokens, lo que indica uso previsto en análisis de documentos técnicos mixtos.
- Servicio HTTP compatible con `/v1/completions` y `/health`: puede integrarse detrás de un API gateway que consuma endpoints estilo OpenAI siempre que el backend sea radiance.
- Evaluación de calidad de cuantizaciones: el artefacto incluye informe KL y脚本 de receta, útil como referencia para comparar i8r frente a BF16 en modelos MoE.
- Prototipado de agentes sobre GPU AMD: al estar verificado en ROCm gfx1151 con TP=1, sirve para entornos de desarrollo sin CUDA.
- Experimentación con cuantización por expertos: los 20.992 tensores cuantizados y la separación entre table PLE y resto permiten estudiar el impacto del tiering (disk vs RAM) en latencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Los únicos datos publicados son de validación de cuantización y velocidad de decodificación:

| Metrica | Valor |
|---|---|
| KL media frente a BF16 | 0,028327 |
| KL mediana | 0,0000066 |
| KL p90 / p95 / p99 | 0,045526 / 0,124925 / 0,484004 |
| KL p99,9 / p99,99 / max | 2,755853 / 7,676547 / 8,934249 |
| Acuerdo top-1 | 97,028 % |
| Ratio de PPL | 0,9985 (2,1508 vs 2,1541) |
| Posiciones evaluadas | 10.194 sobre 42 documentos (191.920 tokens) |
| Tiempo de carga | 13,1 s (36,40 GiB residentes, PLE en disco) |
| Primer token (mediana) | 2,561161 s (min 2,552394, max 2,796772) |
| Throughput de decodificación (mediana) | 32,2566 tok/s (min 31,9291, max 38,9528) |

Condiciones del benchmark de decodificación: Strix Halo `gfx1151`, TP=1, `expert_tiered`, KV en BF16, PLE en disco, `max-model-len=8192`, `max-num-seqs=1`, `max-num-batched-tokens=2048`, `host-pool-mib=28672`, especulación desactivada, prompt de 7.151 tokens, 256 tokens de salida, `temperature=0`, `ignore_eos=true`, 3 repeticiones.

## Requisitos de hardware

- VRAM/residente con `ngram-placement: disk`: 37,43 GiB de pesos no-PLE más KV y buffers; la prueba de arranque reporta 36,40 GiB residentes en una gfx1151.
- VRAM/RAM con `ngram-placement: ram`: añadir los 38,15 GiB de la tabla PLE en memoria fijada, lo que eleva el total por encima de 75 GiB.
- Disco: 75,58 GiB para el archivo `.rad`.
- GPU recomendada: AMD gfx1151 (Strix Halo); el autor solo verifica arranque en esa tarjeta. No hay datos de A100, H100 ni RTX 4090 en la información disponible.
- Cabe en GPU consumer AMD de gama alta con memoria unificada; no se documenta compatibilidad con GPU consumer NVIDIA.
- Motor de despliegue: exclusivamente radiance 2.13.0. No hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ~2,56 s hasta el primer token y ~32,26 tok/s de decodificación en un único stream en gfx1151.
- KV cache: 8.192 tokens en un solo slot, respaldado íntegramente en BF16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| frank8465/Agent-Venus-35BA3B-radiance2-i8r-experts | 35B totales / 3B activos | No disponible (servido a 8.192) | KL 0,0283 vs BF16; 32,26 tok/s en gfx1151 | apache-2.0 | Solo radiance `.rad` |
| inclusionAI/Agent-Venus-35BA3B (BF16) | 35B totales / 3B activos | No disponible | Referencia BF16 (PPL 2,1541) | apache-2.0 | Safetensors en Hugging Face |
| Otras cuantizaciones i8/int8 del mismo MoE | 35B totales / 3B activos | No disponible | No disponible | apache-2.0 | No disponible |

## Limitaciones y advertencias

- El formato `.rad` solo se carga en radiance; no es compatible con GGUF ni safetensors, lo que bloquea el uso con la mayoría de runners de código abierto.
- Sin compatibilidad declarada con CUDA; la verificación se limita a una única tarjeta AMD gfx1151.
- La tabla PLE de n-gramas domina el uso de disco y memoria (38,15 GiB en BF16); si se mantiene en disco, la latencia depende del almacenamiento.
- Solo se soporta inglés según el campo de idiomas; el rendimiento multilingüe no está documentado.
- Los expertos i8r se cuantizaron con RTN sin calibración, salvo los 2 expertos de la capa 0; existe riesgo de degradación en dominios alejados de la distribución medida (KL p99,9 de 2,7558 y máximo de 8,9342).
- No hay benchmarks estándar publicados (MMLU, HumanEval, GSM8K), por lo que la comparación de calidad frente a otros modelos no se puede verificar con datos de la ficha.
- Riesgo de alucinación inherente al modelo base; no se documentan mitigaciones.
- Uso comercial permitido por licencia Apache 2.0, pero conviene revisar la licencia del modelo base `inclusionAI/Agent-Venus-35BA3B` en su repositorio.
- La cuantización está pensada para tiering `expert_tiered`; configuraciones distintas pueden cambiar el rendimiento y la memoria de forma sustancial.

## Enlaces

- Hugging Face: https://huggingface.co/frank8465/Agent-Venus-35BA3B-radiance2-i8r-experts
- Modelo base: https://huggingface.co/inclusionAI/Agent-Venus-35BA3B
- Licencia del modelo base: https://huggingface.co/inclusionAI/Agent-Venus-35BA3B/blob/main/LICENSE
- Artefactos referenciados en la model card: `scripts/agent-venus-35ba3b-i8r-experts.recipe`, `artifacts/rad-info.txt`, `artifacts/sha256.txt`, `artifacts/kld-i8r-v2-10k.json`, `artifacts/bench-i8r-v2-256.json`
