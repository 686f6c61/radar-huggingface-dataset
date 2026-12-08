# hostkimjang/Qwen4-35B-A3B-Heretic-MTP-KO-BF16

## Resumen

Qwen4-35B-A3B-Heretic-MTP-KO-BF16 es un modelo derivado (finetune/merge) publicado por el usuario hostkimjang sobre la base Qwen4-35B-A3B de Alibaba Qwen. Combina cuatro linajes: el backbone oficial Qwen4-35B-A3B, una versión "abliterated" (uncensored) de synthetic0x en sus variantes V1 y V2-DenseOnly, una corrección multilingüe coreana mediante LoRA de rango 24 aplicada solo a `lm_head`, y los pesos oficiales de Multi-Token Prediction (MTP) de la revisión 1207. El resultado es un modelo MoE multimodal (image-text-to-text) sin censura, con especial atención a la calidad del coreano y con decodificación especulativa MTP integrada.

La arquitectura es un transformer MoE con atención híbrida (proyecciones densas `o_proj`, `linear_attn.out_proj` y `shared_expert.down_proj` en capas 8-33) y un cabezal visual de 333 tensores BF16 para entrada nativa de imagen y vídeo. El checkpoint real en safetensors contiene 55.964.637.040 parámetros totales y el repositorio ocupa 165,7 GB en BF16. El contexto nativo declarado en los benchmarks es de 1.048.576 tokens.

Su relevancia es doble: por un lado demuestra una técnica de merge quirúrgico (proyección ortogonal QR en FP32 sobre pesos BF16) para aplicar direcciones de abliteration sin degradar precisión; por otro, documenta un pipeline completo de corrección de fugas de escritura (Hanzi en texto coreano) y de parcheo del parser de tool calling. Está pensado para despliegue en vLLM con cuantización NVFP4 y MTP-3.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención híbrida (linear attention + atención completa) y cabezal visual; MTP (Multi-Token Prediction) |
| Parametros totales | 55.964.637.040 |
| Parametros activos | 35B-A3B (3B activos según nomenclatura del modelo base; no verificado en la información disponible) |
| Longitud de contexto | 1.048.576 tokens (contexto nativo declarado en benchmarks) |
| Tipos de cuantizacion | BF16 (este repo), NVFP4/Marlin W4A16 (usado en benchmarks), GGUF (repo hermano de synthetic0x) |
| Idiomas soportados | ko, en, multilingual |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (BF16); existe variante GGUF del linaje Heretic |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B, un MoE con mezcla de atención lineal y completa y un tronco denso compartido. Sobre esa base se aplica una abliteration en dos fases: la V1 de synthetic0x y un parche V2-DenseOnly a escala 1.50 sobre 52 proyecciones densas del tronco (capas 8-33), aplicado mediante proyección ortogonal exacta en FP32 sobre la base residual `b = qr(-B)`. Esta técnica evita el problema de permutación de ejes entre GGUF y HF en `ssm_out` (coseno 0.071 en crudo frente a 1.0000 verificado tras la proyección), preservando la precisión BF16 en los 52 tensores objetivo.

Los pesos MTP corresponden a la revisión oficial 1207 (`e45bb952`) de Qwen, con los 31 tensores `mtp.*` verificados por SHA-256. La corrección multilingüe es un LoRA de rango 24 entrenado solo sobre `lm_head.weight` y fusionado a escala 1.0, sin coste de inferencia, que elimina la fuga de caracteres Hanzi en prosa coreana. No se documentan en la información disponible el número de tokens de entrenamiento del modelo base ni la composición del dataset original; el ajuste aquí descrito es un merge, no un entrenamiento desde cero.

## Capacidades

- Generación de texto y razonamiento con modo thinking (etiquetas think) activable y desactivable.
- Generación de código: EvalPlus HumanEval 95,1% y MBPP 92,3% en la configuración V2 NVFP4.
- Matemáticas y razonamiento de sentido común (sin cifras publicadas específicas en la información disponible).
- Visión nativa: entrada image-text-to-text con 333 tensores `visual.*` BF16 intactos, incluyendo imagen y vídeo.
- Tool calling / function calling con parser corregido para no truncar `</parameter>` literales dentro de argumentos.
- Razonamiento multi-paso y uso como agente (Terminal-Bench 2.0 Core-20 evaluado).
- Multilingüe con foco en coreano: KMMLU 65,0% y cero fugas de escritura foránea en KoMT.
- Modo uncensored (abliterated): respuestas sin rechazo en las 8 sondas de refusal, tanto con thinking on como off.
- Decodificación especulativa MTP-3 integrada (longitud media aceptada ~2,6-3,0 tokens).

## Casos de uso

- Generación de código en producción: con HumanEval 95,1% y soporte de tool calling, puede integrarse en pipelines de CI/CD para autocompletar, revisar y reparar código, con MTP acelerando el decode a 263 tok/s en single-stream.
- Agentes autónomos de terminal: el resultado en Terminal-Bench 2.0 Core-20 y el parser de tool calling corregido lo hacen apto para tareas de shell, edición de ficheros y ejecución multi-paso.
- Atención al cliente en coreano: la corrección LoRA sobre `lm_head` elimina fugas de Hanzi (0,00/10k en KoMT), lo que permite desplegarlo en conversaciones multi-turno con contexto de hasta 1M tokens sin artefactos de escritura.
- Análisis de documentos e imágenes: el pipeline image-text-to-text con 333 tensores visuales permite extraer información de capturas, diagramas o vídeo junto con texto largo en una sola pasada.
- Asistentes sin filtrado para investigación: la abliteration V2 permite estudiar comportamientos del modelo sin rechazos blandos, útil en evaluación de seguridad y red-teaming.
- Servicio de inferencia de alto rendimiento: con NVFP4 Marlin W4A16 y MTP-3 sobre 2×A100-80GB alcanza 704 tok/s en batch-4, adecuado para APIs con carga concurrente.
- Traducción y generación multilingüe: soporte ko/en/multilingual con contexto largo para localización de documentación técnica.

## Benchmarks y rendimiento

Resultados V2 NVFP4 sobre 2×A100-80GB PCIe, vLLM 0.35.0rc1, thinking=on, temp=0.0, max_tokens=4096 (tablas previas a la actualización MTP 1207):

| Benchmark | V2 (este modelo) | Qwen4 V1 | Qwen3.8-Flash-Next |
|---|---:|---:|---:|
| EvalPlus HumanEval (Base, 164) | 95,1% | 96,3% | 93,3% |
| EvalPlus HumanEval+ (80×) | 89,6% | 88,4% | 89,6% |
| EvalPlus MBPP (Base, 378) | 92,3% | 91,0% | 89,2% |
| EvalPlus MBPP+ (35×) | 73,0% | 72,8% | 79,9% |
| KMMLU (100q, 5 materias) | 65,0% | 64,0% | 66,0% |
| KoMT coreano (10q) | 0,00/10k | 4,10/10k | 4,62/10k |
| Refusal probes (on/off) | 0/8 · 0/8 | 1/8 · 0/8 | — |

Rendimiento MTP 1207 (2×A100-80GB PCIe, NVFP4 Marlin):

| Thinking | Carga | Throughput (tok/s) | Aceleración | Longitud aceptada media |
|---|---|---:|---:|---:|
| off (512) | Single-stream | 172,00 → 263,92 | +53,4% | 2,441 → 3,001 |
| off (512) | Batch-4 | 512,24 → 704,26 | +37,5% | 2,553 → 3,072 |
| on (1.024) | Single-stream | — → 227,89 | — | — → 2,605 |
| on (1.024) | Batch-4 | — → 677,76 | — | — → 2,683 |

## Requisitos de hardware

- BF16 completo: el repo ocupa 165,7 GB, por lo que requiere al menos 2×A100-80GB o 2×H100-80GB para inferencia sin cuantizar con contexto largo.
- NVFP4 / Marlin W4A16: configuración usada en los benchmarks sobre 2×A100-80GB PCIe, con KV cache en BF16 y CUDA Graph activado.
- GGUF: existe variante del linaje Heretic para llama.cpp, potencialmente ejecutable en GPU consumer (RTX 4090 24 GB) con cuantizaciones Q4/Q5, aunque no se publican cifras de VRAM concretas en la información disponible.
- Opciones de despliegue: vLLM (recomendado, usado en los benchmarks), llama.cpp/Ollama vía GGUF, TGI no documentado.
- Throughput: 263,92 tok/s single-stream y 704,26 tok/s batch-4 con MTP-3 en NVFP4; 1.372 tok/s en HumanEval Base.
- Latencia: EvalPlus HumanEval Base completado en 101 s (frente a 169 s de V1 y 297 s de Qwen3.8).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | HumanEval | KMMLU | Licencia | Disponibilidad |
|---|---|---|---:|---:|---|---|
| Qwen4-35B-A3B-Heretic-MTP-KO-BF16 | 55,96B (A3B) | 1.048.576 | 95,1% | 65,0% | Apache-2.0 | HF (81 descargas) |
| Qwen4-35B-A3B V1 (Heretic) | MoE A3B | 1.048.576 | 96,3% | 64,0% | Apache-2.0 | HF |
| Qwen3.8-Flash-Next | no disponible | no disponible | 93,3% | 66,0% | no disponible | no disponible |
| Qwen4-35B-A3B (oficial) | MoE A3B | 1.048.576 | no disponible | no disponible | Apache-2.0 | HF |

No se dispone de datos de benchmarks del modelo oficial Qwen4-35B-A3B sin abliterar en la información proporcionada, por lo que la comparación directa de calidad frente al original no es posible.

## Limitaciones y advertencias

- Modelo uncensored: la abliteration elimina los rechazos, lo que implica ausencia de salvaguardas de contenido; no apto para despliegues públicos sin filtros externos.
- Riesgo de alucinación no cuantificado en la información disponible; el modo thinking puede alargar respuestas y aumentar coste.
- Las tablas de benchmarks V2 son previas a la actualización MTP 1207, por lo que las cifras de calidad y las de throughput no corresponden a la misma revisión.
- El contexto de 1M tokens declarado no se ha validado con pruebas de aguja en la información disponible; el rendimiento real en ventanas muy largas puede degradarse.
- La corrección LoRA solo actúa sobre `lm_head`; fugas de escritura en otros idiomas asiáticos distintos del coreano no están cubiertas.
- El modelo tiene 81 descargas y 0 likes: ecosistema de validación muy reducido, sin garantías de mantenimiento.
- El parche ortogonal V2 a escala 1.50 se aplicó solo a 52 tensores densos; no se documenta su efecto sobre capacidades distintas de las evaluadas (matemáticas, visión, agentes).
- Licencia Apache-2.0 permite uso comercial, pero el cumplimiento de las condiciones del modelo base Qwen debe verificarse por separado.

## Enlaces

- Hugging Face: https://huggingface.co/hostkimjang/Qwen4-35B-A3B-Heretic-MTP-KO-BF16
- Modelo base oficial: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Commit MTP 1207: https://huggingface.co/Qwen/Qwen4-35B-A3B/commit/e45bb9529f2e6c3f4c2c91984926a3e1619f296d
- Backbone Heretic V1: https://huggingface.co/synthetic0x/Qwen4-35B-A3B-Heretic
- Repo GGUF Heretic: https://huggingface.co/synthetic0x/Qwen4-35B-A3B-Heretic-GGUF
- Discusión V2-DenseOnly: https://huggingface.co/synthetic0x/Qwen4-35B-A3B-Heretic-GGUF/discussions/3
- LoRA multilingüe: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Commit de pesos: https://huggingface.co/hostkimjang/Qwen4-35B-A3B-Heretic-MTP-KO-BF16/commit/683a9289e7d24b20ee77f015637de5bcdeb3ce8b
- Paper de decodificación especulativa: https://proceedings.mlr.press/v202/leviathan23a.html
