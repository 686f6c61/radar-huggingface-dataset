# BobClawblaw/Qwen4-35B-A3B-EXL3-4bpw-v2

## Resumen

Qwen4-35B-A3B-EXL3-4bpw-v2 es una cuantización de 4 bits del modelo Qwen4-35B-A3B, un transformer de tipo mezcla de expertos (MoE) desarrollado originalmente por el equipo Qwen. La ficha corresponde al checkpoint publicado por el usuario BobClawblaw en Hugging Face, que aplica una receta propia de cuantización EXL3 a 4.00 bits por peso (bpw) orientada específicamente a la inferencia nativa en Apple Silicon mediante el runtime TensorFold sobre Metal 4.

El modelo base es un MoE con aproximadamente 32.740 millones de parámetros totales en los pesos safetensors del checkpoint, organizado en 40 capas con 256 expertos enrutados por capa, atención QSA con GQA-8 dispersa, capas Gated DeltaNet, hyper-connections y una torre de visión de 27 capas. El checkpoint declara compatibilidad con entradas image-text-to-text, tool calling, salidas estructuradas y decodificación especulativa mediante MTP.

La relevancia de esta versión radica en su estrategia de compresión: mantiene los expertos enrutados en EXL3 4bpw (15,16 GiB), pero conserva en BF16 verbatim el backbone, la visión, el MTP y la tabla PLE N-gram (38,15 GiB en host-RAM mmap), lo que reduce el peso en GPU a 19,47 GiB. Según la model card, esto permite servir el modelo en equipos Apple Silicon con 64 GB o más de memoria unificada y contextos KV de hasta 1.048.576 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con Gated DeltaNet, atención QSA (GQA-8 dispersa), hyper-connections y torre de visión de 27 capas |
| Parametros totales | 32.742.714.003 (según safetensors del checkpoint) |
| Parametros activos | no disponible (el nombre indica A3B, pero la model card no detalla el reparto activo) |
| Longitud de contexto | Hasta 1.048.576 tokens de contexto KV en BF16 (según model card, en TensorFold sobre Metal 4 NAX) |
| Tipos de cuantizacion | EXL3 4.00 bpw con codebook `mul1` en expertos enrutados; BF16/F32 en backbone, visión, MTP y PLE |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (con tokenizer.json, chat_template.jinja, tokenizer_config.json y tiktoken.model incluidos) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un MoE con 40 capas y 256 expertos enrutados por capa, con tres matrices por experto (`gate_up_proj` y `down_proj`), lo que suma 30.720 matrices de expertos. Incorpora capas Gated DeltaNet (GDN-v3 con chunkwise WY paralelo en la rama TensorFold), atención QSA con GQA-8 dispersa y FlashAttention, hyper-connections con fusión `down+inject`, y una torre de visión de 27 capas. Dispone además de una tabla PLE N-gram de 128 shards y un módulo MTP (multi-token prediction) para decodificación especulativa.

La cuantización de esta ficha no es un entrenamiento desde cero, sino un proceso de compresión y calibración sobre el modelo oficial. La versión v2 introduce calibración con Hessianos reducidos por Empirical Bayes (`lam_mean=0.70`, `lam_eye=0.20` en `H_down`; `lam_gu_eye=0.10` en `H_gu`), lo que según la model card eleva el SQNR de `down_proj` en +1,74 dB (20,87 a 22,61 dB) y el de `gate_up_proj` en +0,29 dB (22,18 a 22,47 dB) manteniendo 4,00 bpw. También aplica un "Sponge Healing" en BF16 sobre las capas L24..L39 (324,32 M de parámetros) contra la distribución Top-64 del profesor BF16, con anclaje L2 proximal de 2e-2, dejando congelados L00..L23, routers y `lm_head`. La tabla PLE y el MTP se mantienen en BF16 verbatim, con la PLE servida desde mmap de host sin ocupar VRAM de GPU.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla de chat incluida.
- Procesamiento image-text-to-text gracias a la torre de visión de 27 capas (pipeline declarado en Hugging Face).
- Soporte de tool calling y salidas estructuradas según la model card.
- Decodificación especulativa mediante DFlash2 y MTP BF16 integrado (`--drafter mtp`).
- Razonamiento de varios pasos y uso como agente, según los receipts de `recipe-harness` citados (logic gate de 10 preguntas).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Contexto largo de hasta 1.048.576 tokens KV en BF16 en el runtime TensorFold sobre Metal 4 NAX.
- Modo de pensamiento (thinking): la model card no lo detalla explícitamente para esta cuantización.

## Casos de uso

- Asistente conversacional local en Apple Silicon: el checkpoint está diseñado para servirse en macOS arm64 con 64 GB o más de memoria unificada mediante TensorFold, lo que permite desplegar un MoE de 32,7 mil millones de parámetros en un equipo de sobremesa o portátil de gama alta sin GPU dedicada.
- Procesamiento de documentos largos: con contexto KV de hasta 1.048.576 tokens en BF16, el modelo puede ingerir libros completos, expedientes o bases de código extensas en una sola pasada, manteniendo la PLE en host-RAM mmap para no consumir VRAM.
- Análisis de imágenes y texto combinados: la torre de visión de 27 capas y el pipeline image-text-to-text permiten tareas de descripción, extracción de información o respuesta a preguntas sobre capturas, diagramas o documentos escaneados.
- Automatización de agentes con tool calling: la combinación de salidas estructuradas y decodificación especulativa MTP permite construir pipelines de agentes que invocan APIs, consultan bases de datos o ejecutan comandos de forma iterativa con latencia reducida.
- Generación de código asistida en local: el checkpoint mantiene el backbone y `lm_head` en BF16 verbatim, lo que preserva la fidelidad del modelo original en tareas de código; los receipts incluyen una evaluación `code_1024` con KL de 0,01909 frente al BF16.
- Investigación en cuantización: la model card publica métricas de KL full-vocab (248.320 vías) sobre cuatro benchmarks held-out, lo que convierte este checkpoint en un caso de estudio reproducible para comparar recetas EXL3, calibración bayesiana y healing selectivo por capas.
- Despliegue de bajo consumo en portátiles: con 19,47 GiB de pesos en GPU y la PLE en host-RAM, el modelo cabe en configuraciones de memoria unificada de 64 GB, dejando margen para el contexto KV y el sistema operativo.

## Benchmarks y rendimiento

La model card no publica resultados en benchmarks estándar (MMLU, HumanEval, GSM8K) del modelo base. Sí incluye métricas de fidelidad de la cuantización frente al BF16 original, medidas con KL full-vocab en FP64 sobre cuatro conjuntos held-out (6.144 tokens, sin solapamiento de 16-gramas con los corpus de calibración):

| Checkpoint | Pesos GPU | Tamano disco | AvgKL | AvgTop1 | multi_2048 | wiki_2048 | code_1024 | gsm8k_1024 | dPPL vs BF16 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| EXL3 4bpw v2 healed + BF16 PLE (este repo) | 19,47 GiB | 61,03 GiB | 0,02933 | 95,04% | 0,04579 | 0,03879 | 0,01909 | 0,01367 | -0,0589 |
| EXL3 4bpw v2 shrunk + BF16 PLE (pre-heal) | 19,47 GiB | 61,03 GiB | 0,02956 | 95,07% | 0,04787 | 0,03936 | 0,01909 | 0,01191 | -0,0149 |
| EXL3 4bpw v1 + BF16 PLE | 19,47 GiB | 60,5 GiB | 0,03133 | 95,25% | 0,04798 | 0,04401 | 0,01725 | 0,01607 | +0,0184 |
| EXL3 4bpw v1 + FP8 PLE | 19,47 GiB | 41,91 GiB | 0,03302 | 94,67% | 0,05042 | 0,04755 | 0,01645 | 0,01764 | +0,0037 |
| EXL3 8bpw + FP8 PLE | 34,47 GiB | 56,95 GiB | 0,01772 | 96,13% | 0,02677 | 0,01950 | 0,00897 | 0,01566 | +0,0078 |

Según el autor, frente a v1 (4bpw + FP8 PLE) la v2 reduce el KL medio un 11,2% (0,03302 a 0,02933), el KL en WikiText-2 un 18,4% y el KL en GSM8K un 22,5%, superando en esta última métrica al checkpoint de 8bpw (0,01367 frente a 0,01566) con el mismo peso en GPU.

No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K accuracy) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 19,47 GiB de pesos de texto en GPU; la tabla PLE (38,15 GiB) se sirve desde mmap de host y no consume VRAM de GPU. El contexto KV en BF16 puede añadir memoria adicional según la longitud.
- Memoria del sistema: la model card indica macOS arm64 con 64 GB o más de memoria unificada como requisito recomendado.
- GPU recomendadas: Apple Silicon de la familia M5 (la model card cita "Apple M5 Ul..." y el objetivo Metal 4 NAX); no se documentan GPU NVIDIA ni AMD para este checkpoint.
- Cabe en GPU de consumo: no aplica en el sentido tradicional; el objetivo es Apple Silicon con memoria unificada. En GPUs dedicadas no se ha validado.
- Opciones de despliegue: runtime TensorFold (rama `feat/qwen4-metal4-unified`), con soporte de `--vision`, `--drafter mtp` y decodificación especulativa DFlash2. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato EXL3.
- Latencia y throughput: no disponibles de forma numérica; la model card cifra la velocidad de decodificación EXL3 `mul1` NAX como idéntica entre v1 y v2 (4,00 bpw), pero no publica tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-EXL3-4bpw-v2 (este repo) | 32,74 B totales | Hasta 1.048.576 tokens KV en BF16 (TensorFold) | EXL3 4,00 bpw + BF16 selectivo | apache-2.0 | Hugging Face, 63 descargas |
| Qwen4-35B-A3B-EXL3-4bpw (v1) | 32,74 B totales | no disponible | EXL3 4bpw + FP8 PLE | apache-2.0 | Hugging Face |
| Qwen4-35B-A3B-EXL3-8bpw | 32,74 B totales | no disponible | EXL3 8bpw + FP8 PLE | apache-2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B (base BF16) | 32,74 B totales (según checkpoint) | no disponible | BF16 | apache-2.0 | Hugging Face |

La comparativa se limita a los checkpoints de la misma familia publicados por el mismo autor, ya que la información proporcionada no incluye modelos de otros desarrolladores con los que contrastar.

## Limitaciones y advertencias

- La cuantización a 4bpw introduce pérdida de fidelidad respecto al BF16: el AvgKL medido es 0,02933 y el AvgTop1 del 95,04%, frente al 96,13% del checkpoint de 8bpw.
- El checkpoint está optimizado para el runtime TensorFold sobre Metal 4 NAX en Apple Silicon; no se garantiza su funcionamiento en vLLM, llama.cpp, Ollama, TGI ni en GPUs NVIDIA o AMD.
- El requisito de 64 GB o más de memoria unificada limita su despliegue a equipos de gama alta de Apple.
- La tabla PLE ocupa 38,15 GiB en host-RAM mmap; en sistemas con menos memoria disponible el rendimiento puede degradarse por paginación.
- No se han publicado evaluaciones de sesgo, toxicidad ni alucinación para esta cuantización.
- Los idiomas soportados no están documentados en la información disponible.
- La licencia apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen4-35B-A3B y de los componentes derivados.
- El número de descargas (63) y de likes (0) indica una adopción muy temprana; no hay validación independiente de los resultados reportados por el autor.
- Las métricas de calidad proceden de la propia model card y de los receipts del autor; no se han replicado de forma independiente en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/BobClawblaw/Qwen4-35B-A3B-EXL3-4bpw-v2
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint v1 (FP8 PLE): https://huggingface.co/BobClawblaw/Qwen4-35B-A3B-EXL3-4bpw
- Checkpoint 8bpw: https://huggingface.co/BobClawblaw/Qwen4-35B-A3B-EXL3-8bpw
- Receta Apple Silicon Metal 4 NAX: https://github.com/BobClawblaw/qwen4-35b-a3b-exl3-metal
- Receipts de recipe-harness (run logic): https://bobclawblaw.github.io/recipe-harness/target/qwen4-35b-a3b-exl3-m5/20261208-083844-logic/
- Logic gate de 10 preguntas: https://bobclawblaw.github.io/recipe-harness/logic/qwen4-35b-a3b-exl3-m5/
- Ledger de estadísticas: https://github.com/BobClawblaw/recipe-harness/blob/main/stats/qwen4-35b-a3b-exl3-m5.md
- Rama TensorFold Metal 4 NAX: https://github.com/BobClawblaw/TensorFold/tree/feat/qwen4-metal4-unified
