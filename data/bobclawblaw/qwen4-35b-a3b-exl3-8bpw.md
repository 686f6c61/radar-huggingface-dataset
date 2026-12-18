# BobClawblaw/Qwen4-35B-A3B-EXL3-8bpw

## Resumen

Qwen4-35B-A3B-EXL3-8bpw es una cuantización EXL3 de 8,00 bits por peso (bpw) del modelo oficial Qwen/Qwen4-35B-A3B, publicada por el usuario BobClawblaw. Se trata de un modelo de arquitectura Mixture of Experts (MoE) con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, orientado a tareas de imagen-texto-a-texto, conversación, razonamiento y generación de código. La cuantización emplea el formato EXL3 con codebook `mul1`, calibrado con 65.536 tokens de estadísticas de activación Hessian extraídas capa por capa del modelo BF16 original, y codificación mediante retícula QTIP con rotación Hadamard, realimentación de error LDLQ y decodificación Viterbi trellis.

El resultado ocupa 56,95 GiB en disco (61,15 GB) frente a los aproximadamente 105,9 GiB del BF16 original, manteniendo la columna vertebral, la torre de visión de 27 capas y la cabeza MTP en BF16/F32 sin pérdida, y comprimiendo los 30.720 expertos enrutados a 8,00 bpw. La fidelidad medida frente al BF16 de referencia es muy alta: perplejidad global de 5,5049 frente a 5,5057 (delta de -0,0008) y un KL medio de 0,0243 en un corpus de evaluación de cuatro dominios. Es relevante ahora porque permite ejecutar un modelo MoE de 35B con visión y contexto de 65.536 tokens en hardware Apple Silicon con memoria unificada, usando Metal 4 NAX y decodificación especulativa DFlash2/MTP.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts) con torre de vision y cabeza MTP embebida |
| Parametros totales | 35B (denominacion del modelo base; recuento no verificado) |
| Parametros activos | A3B, aproximadamente 3B por token (segun el nombre del modelo base) |
| Longitud de contexto | 65.536 tokens (verificado en la guia de despliegue del autor) |
| Tipos de cuantizacion | EXL3 8,00 bpw (`mul1` codebook) en expertos enrutados; FP8 E4M3 con escala por tensor en la tabla PLE N-Gram; BF16/F32 sin perdida en backbone, vision y MTP |
| Idiomas soportados | no disponible (la evaluacion incluye texto multilingue, pero no se enumeran idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (shards `experts-L00..L39.safetensors`, `backbone-bf16.safetensors`, `ple-fp8-01..05.safetensors`) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de tipo Mixture of Experts con 40 capas y 256 expertos por capa, lo que da lugar a 30.720 matrices de experto enrutadas (40 x 256 x 3). La cuantizacion EXL3 8bpw actua unicamente sobre esas matrices de experto, mientras que el backbone, las capas densas, la torre de vision de 27 capas y la cabeza MTP se conservan en BF16/F32 sin perdida (7,69 GiB). La tabla PLE N-Gram, de aproximadamente 38,1 GiB en BF16, se comprime a FP8 E4M3 con escala por tensor en 128 shards (19,07 GiB).

La calibracion se realizo con 65.536 tokens (128 x 512) de estadisticas Hessian de activaciones MoE recogidas directamente del modelo BF16 capa por capa, seguida de codificacion en retícula QTIP a 8,00 bpw con codebook `mul1`, rotacion Hadamard, realimentacion de error LDLQ y decodificacion Viterbi trellis. La relacion senal-ruido de reconstruccion (SQNR) por capa es de 41,89 dB de media para `gate_up_proj` (rango 41,14-42,87 dB) y 37,11 dB de media para `down_proj` (rango 36,38-37,38 dB). El autor no proporciona detalles sobre el entrenamiento del modelo base (numero de tokens, composicion del dataset ni si hubo RLHF o DPO).

## Capacidades

- Generacion de texto y conversacion multi-turno con plantilla de chat incluida (`chat_template.jinja`).
- Razonamiento y matemáticas mediante modo de pensamiento con etiquetas think (la model card menciona MTP y decodificacion especulativa).
- Generacion de codigo en Python, Zig y otros lenguajes, con evaluacion especifica en dominio de codigo (top-1 de 98,43% frente a BF16).
- Vision: soporte de entrada imagen-texto mediante torre de vision de 27 capas activable con `--vision`.
- Tool calling y salidas estructuradas (structured outputs).
- Razonamiento multi-paso y uso en agentes.
- Capacidades multilingues (evaluado en dominio multilingue, aunque no se enumeran idiomas).
- Decodificacion especulativa DFlash2 y MTP para acelerar la inferencia.
- Cache KV en BF16 sin perdida.

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con hasta 65.536 tokens de contexto, lo que permite mantener historiales largos y documentacion de soporte en la misma ventana sin truncar.
- Generacion de codigo en produccion: soporta tool calling y salidas estructuradas, por lo que puede integrarse en pipelines de CI/CD para generar parches, tests o revisiones de codigo con alta fidelidad al modelo BF16 (top-1 de 98,43% en dominio de codigo).
- Analisis de documentos con imagenes: la torre de vision de 27 capas permite procesar capturas, diagramas o PDF renderizados junto con texto en una unica llamada de imagen-texto-a-texto.
- Asistentes de investigacion con contexto largo: la ventana de 65.536 tokens permite cargar articulos completos o varios documentos tecnicos y hacer preguntas cruzadas sobre ellos.
- Despliegue local en Apple Silicon: con 56,95 GiB en disco y memoria unificada, es viable en equipos Mac con 64 GB o mas, usando el backend Metal 4 NAX del repositorio TensorFold.
- Razonamiento agentico multi-paso: la combinacion de tool calling, modo de pensamiento y decodificacion especulativa MTP lo hace adecuado para agentes que encadenan llamadas a herramientas con baja latencia.
- Evaluacion y experimentacion en investigacion: al ser una cuantizacion con metricas de fidelidad publicadas (KL, PPL, top-1/top-5), sirve como referencia reproducible para estudiar el impacto de la cuantizacion en modelos MoE.

## Benchmarks y rendimiento

Fidelidad frente al BF16 original en un corpus retenido de cuatro dominios (2.048 tokens, 512 por dominio):

| Checkpoint | PPL global | Delta PPL | KL medio | KL mediana | KL p95 | Top-1 | Top-5 |
|---|---:|---:|---:|---:|---:|---:|---:|
| BF16 de referencia | 5,5057 | 0,0000 | 0,000000 | 0,000000 | 0,000000 | 100,00% | 100,00% |
| EXL3 8,00 bpw (este repo) | 5,5049 | -0,0008 | 0,024309 | 0,005036 | 0,090383 | 94,28% | 99,80% |
| EXL3 4,00 bpw (referencia) | 5,4242 | -0,0815 | 0,048248 | 0,010496 | 0,193619 | 91,98% | 99,56% |

Desglose por dominio para EXL3 8,00 bpw frente a BF16 (511 tokens puntuados por dominio):

| Dominio | PPL BF16 | PPL 8bpw | KL medio | KL mediana | Top-1 | Top-5 |
|---|---:|---:|---:|---:|---:|---:|
| Codigo | 2,4520 | 2,4255 | 0,005604 | 0,000476 | 98,43% | 100,00% |
| Tecnico | 9,2478 | 9,3376 | 0,018367 | 0,012477 | 92,37% | 100,00% |
| Wikipedia | 6,2090 | 6,2104 | 0,027915 | 0,006123 | 93,74% | 99,41% |
| Multilingue | 6,5263 | 6,5291 | 0,045352 | 0,006990 | 92,56% | 99,80% |

Rendimiento verificado en Apple M5 Ultra con Metal 4 NAX y contexto de 65.536 tokens (backend TensorFold): 5.304 tok/s en prefill a 8K (6,80x), 5.611 tok/s a 16K y 5.955 tok/s en regimen estable (7,64x), con 32 de 32 tokens greedy identicos. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: 56,95 GiB de pesos en disco; en inferencia se suma la cache KV en BF16, por lo que se recomienda memoria unificada o VRAM de al menos 64 GB para contexto largo.
- GPU recomendadas: Apple Silicon con Metal 4 NAX y memoria unificada (M5 Ultra verificado por el autor); no se documentan GPUs NVIDIA en la informacion disponible.
- Cabe en consumer GPU: no en GPUs de consumo con 24 GB o menos; requiere equipos con 64 GB o mas de memoria unificada en Apple Silicon.
- Opciones de despliegue: backend TensorFold con Metal 4 NAX (rama `feat/qwen4-metal4-unified`), con soporte de `--vision`, salidas estructuradas, tool calling y decodificacion especulativa DFlash2/MTP. No se documentan vLLM, llama.cpp, Ollama ni TGI para este checkpoint.
- Latencia y throughput: 5.304 tok/s en prefill a 8K, 5.611 tok/s a 16K y 5.955 tok/s en regimen estable en Apple M5 Ultra; latencia de generacion no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Fidelidad vs BF16 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-EXL3-8bpw (este) | 35B totales / ~3B activos | 65.536 | PPL 5,5049, KL 0,0243 | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-EXL3-4bpw-v2 | 35B totales / ~3B activos | no disponible | PPL 5,4242, KL 0,0482 | Apache 2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B (BF16) | 35B totales / ~3B activos | no disponible | referencia (PPL 5,5057) | Apache 2.0 | Hugging Face |

El checkpoint de 8bpw duplica la fidelidad del de 4bpw (KL medio de 0,0482 a 0,0243, p95 de 0,1936 a 0,0904) a cambio de un mayor tamano en disco (56,95 GiB frente a la mitad aproximada del hermano de 4bpw, no confirmada). No se dispone de comparativas con modelos de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al derivar del modelo base Qwen4-35B-A3B, hereda los sesgos de este.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; la cuantizacion introduce una divergencia adicional respecto al BF16 (KL medio de 0,0243, top-1 de 94,28%), mayor en dominios tecnico y multilingue que en codigo.
- Limitaciones de contexto o idioma: el contexto maximo verificado es de 65.536 tokens; no se enumeran idiomas soportados y la evaluacion multilingue muestra el KL medio mas alto (0,0454).
- Restricciones de licencia: Apache 2.0, permite uso comercial con atribucion y sin restricciones de copyleft; no obstante, el modelo base y las dependencias del backend TensorFold deben verificarse por separado.
- Caveats para produccion: el checkpoint solo se ha verificado en Apple Silicon con Metal 4 NAX; no hay soporte documentado para NVIDIA, vLLM, llama.cpp ni Ollama. El recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el. La tabla PLE N-Gram en FP8 E4M3 con escala por tensor puede introducir error adicional no cuantificado en la evaluacion de fidelidad. El repo ocupa 61,2 GB en disco, lo que exige planificacion de almacenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/BobClawblaw/Qwen4-35B-A3B-EXL3-8bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Rama TensorFold Metal 4 NAX: https://github.com/BobClawblaw/TensorFold/tree/feat/qwen4-metal4-unified
- Mirror TensorFold: https://recipes.c21r.com/BobClawblaw/TensorFold/
- Guia de despliegue Apple Silicon: https://github.com/BobClawblaw/qwen4-35b-a3b-exl3-8bpw-metal
- Mirror de la guia: https://recipes.c21r.com/recipe/qwen4-35b-a3b-exl3-8bpw-metal/
- Hermano 4bpw v2: https://huggingface.co/BobClawblaw/Qwen4-35B-A3B-EXL3-4bpw-v2
- Hermano 4bpw v1: https://huggingface.co/BobClawblaw/Qwen4-35B-A3B-EXL3-4bpw
- Run de recipe-harness: https://bobclawblaw.github.io/recipe-harness/target/qwen4-35b-a3b-exl3-8bpw-m5/20261207-151124-logic/
- Mirror del run: https://recipes.c21r.com/target/qwen4-35b-a3b-exl3-8bpw-m5/20261207-151124-logic/
- Logic Gate: https://bobclawblaw.github.io/recipe-harness/logic/qwen4-35b-a3b-exl3-8bpw-m5/
- Mirror Logic Gate: https://recipes.c21r.com/logic/qwen4-35b-a3b-exl3-8bpw-m5/
- Ledger: https://github.com/BobClawblaw/recipe-harness/blob/main/stats/qwen4-35b-a3b-exl3-8bpw-m5.md
- Mirror del ledger: https://recipes.c21r.com/raw/recipe-harness/stats/qwen4-35b-a3b-exl3-8bpw-m5.md
