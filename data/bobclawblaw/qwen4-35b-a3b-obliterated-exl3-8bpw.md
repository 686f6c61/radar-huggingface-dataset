# BobClawblaw/Qwen4-35B-A3B-OBLITERATED-EXL3-8bpw

## Resumen

Qwen4-35B-A3B-OBLITERATED-EXL3-8bpw es una cuantizacion EXL3 de 8 bits por peso (8,00 bpw, codebook `mul1`) del checkpoint OBLITERATUS/Qwen4-35B-A3B-OBLITERATED, a su vez derivado del modelo base Qwen/Qwen4-35B-A3B. Lo publica el usuario BobClawblaw y esta orientado a inferencia en Apple Silicon mediante Metal 4 NAX y memoria unificada. El modelo conserva la arquitectura MoE del original (40 capas, 256 expertos enrutados por capa, 30.720 matrices de expertos) y anade vision, tool calling estructurado y decodificacion especulativa DFlash2.

La relevancia practica es que reduce el peso en disco a 55,36 GiB (59,44 GB) frente a los aproximadamente 104 GiB del BF16 original, manteniendo la torre de vision, el backbone denso y la tabla PLE en precision alta o FP8, y cuantizando solo los expertos enrutados con EXL3. La calibracion Hessian se hizo con 65.536 tokens de activaciones reales del modelo BF16, y la evaluacion de fidelidad reporta una divergencia KL media de 0,0224 frente al BF16 de referencia.

El modelo es una variante "abliterated", es decir, con la direccion de rechazo eliminada del espacio de activaciones, lo que cambia el comportamiento de seguridad respecto al Qwen4 original. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe), 40 capas, 256 expertos enrutados por capa, con torre de vision de 27 capas y tabla PLE N-Gram |
| Parametros totales | 35B (segun el nombre del checkpoint; recuento no verificado en la model card) |
| Parametros activos | 3B (segun el nombre del checkpoint; no verificado) |
| Longitud de contexto | No disponible (la model card menciona evaluacion con 8K y 16K tokens, pero no declara la ventana maxima) |
| Tipos de cuantizacion | EXL3 8,00 bpw `mul1` en expertos enrutados; BF16/F32 sin perdida en backbone, denso y vision; FP8 E4M3 con escala por tensor en la tabla PLE; KV cache BF16 |
| Idiomas soportados | No disponible (la evaluacion incluye un dominio multilingue sin especificar idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (EXL3 para expertos, BF16/F32 y FP8 para el resto), mas tokenizer y chat template en la raiz |

## Arquitectura y entrenamiento

El modelo es una cuantizacion, no un entrenamiento nuevo. Parte de OBLITERATUS/Qwen4-35B-A3B-OBLITERATED, que a su vez deriva de Qwen/Qwen4-35B-A3B. La arquitectura subyacente es un transformer MoE con 40 capas y 256 expertos enrutados por capa, lo que da 30.720 matrices de expertos (40 x 256 x 3). El checkpoint cuantizado mantiene el backbone denso, la torre de vision de 27 capas y la tabla PLE N-Gram (128 shards) en precision alta o FP8, y aplica EXL3 unicamente a los expertos enrutados.

La cuantizacion EXL3 se calibro con 65.536 tokens (128 x 512) de estadisticas Hessian de activaciones MoE recogidas capa a capa del BF16 original, seguida de codificacion QTIP con rotacion Hadamard, realimentacion de error LDLQ y Viterbi de trellis. El SQNR de reconstruccion por capa es de 41,89 dB de media en `gate_up_proj` (rango 41,13-42,87 dB) y 37,13 dB de media en `down_proj` (rango 36,38-37,42 dB). El autor menciona ademas decodificacion especulativa DFlash2, salidas estructuradas y tool calling, y un fork de TensorFold con prefill Metal 4 NAX de 2048 filas, MoE EXL3 `p64` con BK=32, GDN-v3 y FlashAttention QSA dispersa con GQA-8.

## Capacidades

- Generacion de texto conversacional en formato multi-turno con chat template oficial de Qwen4.
- Razonamiento con modo thinking conmutable (etiquetas think incluidas en el template).
- Generacion y comprension de codigo (evaluado en dominios Python/Zig con PPL de 2,44 en el checkpoint cuantizado).
- Vision: pipeline image-text-to-text con torre de vision de 27 capas heredada del checkpoint OBLITERATUS.
- Tool calling y function calling con salidas estructuradas.
- Capacidades de agente y razonamiento multi-paso, segun el autor.
- Multilingue: la evaluacion incluye un dominio multilingue, aunque no se detallan los idiomas.
- Decodificacion especulativa DFlash2 para acelerar la generacion.

## Casos de uso

- Asistente conversacional local en Apple Silicon: el checkpoint cabe en memoria unificada de equipos Mac de gama alta (55,36 GiB de pesos) y usa Metal 4 NAX, por lo que permite inferencia privada sin GPU dedicada.
- Generacion de codigo asistida en IDE: el modelo mantiene PPL de 2,4382 en codigo con un 98,63% de coincidencia top-1 frente al BF16, lo que lo hace adecuado para autocompletado y refactorizacion con calidad casi identica al original.
- Agentes con tool calling: el chat template y el soporte de salidas estructuradas permiten integrarlo en flujos de agentes que invocan APIs y funciones externas.
- Analisis de imagenes y documentos: la torre de vision permite tareas image-text-to-text como descripcion de capturas, extraccion de datos de formularios o interpretacion de diagramas.
- Razonamiento multi-paso en entornos de investigacion: el modo thinking y la ventana de contexto (evaluada hasta 16K tokens en las pruebas de rendimiento) permiten cadenas de razonamiento largas.
- Despliegue en entornos con memoria limitada: al reducir el peso a 59,44 GB frente a los aproximadamente 104 GiB del BF16, permite servir el modelo en una sola maquina con memoria unificada en lugar de un cluster multi-GPU.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye recetas y recibos de evaluacion (recipe-harness) que sirven como referencia para medir el impacto de EXL3 8 bpw frente a 4 bpw y BF16.

## Benchmarks y rendimiento

La model card no publica benchmarks estandar (MMLU, HumanEval, GSM8K). Publica una evaluacion de fidelidad de cuantizacion sobre un corpus held-out de 4 dominios (2.048 tokens, 512 por dominio) frente al BF16 de referencia:

| Checkpoint | PPL global | Delta PPL | KL media | KL mediana | KL p95 | Top-1 | Top-5 |
|---|---:|---:|---:|---:|---:|---:|---:|
| OBLITERATED BF16 (referencia) | 5,5513 | 0,0000 | 0,000000 | 0,000000 | 0,000000 | 100,00% | 100,00% |
| EXL3 8,00 bpw (este repo) | 5,5100 | -0,0413 | 0,022393 | 0,004910 | 0,099206 | 94,72% | 99,85% |
| EXL3 4,00 bpw (referencia) | 5,5918 | +0,0405 | 0,046543 | 0,009746 | 0,207061 | 91,88% | 99,56% |
| Base BF16 vs OBLITERATED BF16 | 5,5057 | -0,0456 | 0,052857 | 0,013082 | 0,245279 | 91,10% | 99,76% |

Desglose por dominio del checkpoint EXL3 8,00 bpw frente al BF16:

| Dominio (511 tokens puntuados) | PPL BF16 | PPL 8bpw | KL media | KL mediana | Top-1 | Top-5 |
|---|---:|---:|---:|---:|---:|---:|
| Codigo | 2,4406 | 2,4382 | 0,004924 | 0,000504 | 98,63% | 100,00% |
| Tecnico | 9,5661 | 9,5942 | 0,020570 | 0,013964 | 93,15% | 100,00% |
| Wikipedia | 6,1493 | 6,0465 | 0,025467 | 0,006303 | 94,91% | 99,41% |
| Multilingue | 6,6149 | 6,5166 | 0,038610 | 0,005499 | 92,17% | 100,00% |

Rendimiento de inferencia reportado por el autor en Metal 4 NAX: 5.304 tok/s con contexto de 8K, 5.611 tok/s con 16K y 5.955 tok/s en regimen estable (7,64x de mejora) con 32/32 tokens greedy identicos.

## Requisitos de hardware

- VRAM/memoria unificada: 55,36 GiB de pesos en disco y en memoria (mas KV cache BF16 y overhead de runtime), por lo que se recomienda al menos 64 GB de memoria unificada en Apple Silicon.
- GPU recomendadas: Apple Silicon (M-series) con Metal 4 NAX y memoria unificada; no se documenta soporte para GPU NVIDIA o AMD en la model card.
- Cabe en GPU de consumo: si, en equipos Apple Silicon con 64 GB o mas de memoria unificada; no hay datos de ejecucion en RTX 4090 (24 GB) ni en GPU de consumo con memoria discreta.
- Opciones de despliegue: el autor publica un fork de TensorFold con soporte Metal 4 NAX y una receta de servicio para Apple Silicon; no se menciona vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: el autor reporta 5.304 tok/s (8K), 5.611 tok/s (16K) y 5.955 tok/s en regimen estable con Metal 4 NAX; no se detallan latencias por token ni condiciones de medicion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-OBLITERATED-EXL3-8bpw (este) | 35B totales / 3B activos (segun nombre) | No disponible | EXL3 8,00 bpw | Apache 2.0 | Hugging Face, 192 descargas |
| Qwen4-35B-A3B-OBLITERATED-EXL3-4bpw | 35B totales / 3B activos (segun nombre) | No disponible | EXL3 4,00 bpw | Apache 2.0 | Hugging Face (checkpoint hermano) |
| OBLITERATUS/Qwen4-35B-A3B-OBLITERATED | 35B totales / 3B activos (segun nombre) | No disponible | BF16 | Apache 2.0 | Hugging Face (modelo base) |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos (segun nombre) | No disponible | BF16 | Apache 2.0 | Hugging Face (modelo original) |

La comparativa se limita a la propia familia Qwen4-35B-A3B porque la model card no referencia otros modelos de la misma categoria.

## Limitaciones y advertencias

- El checkpoint es "abliterated": se ha eliminado la direccion de rechazo, por lo que el comportamiento de seguridad frente a contenido sensible difiere del Qwen4 original y requiere filtros externos en produccion.
- La cuantizacion introduce una divergencia KL media de 0,0224 frente al BF16, con un 94,72% de coincidencia top-1; en dominios tecnicos y multilingues la coincidencia baja al 93,15% y 92,17%.
- La evaluacion de fidelidad se hizo sobre solo 2.048 tokens, por lo que no sustituye a una evaluacion de benchmarks estandar, que no se han publicado.
- No hay datos sobre sesgos, idiomas soportados ni ventana de contexto maxima declarada.
- El soporte de despliegue documentado es exclusivamente Apple Silicon con Metal 4 NAX; no hay evidencia de funcionamiento en vLLM, llama.cpp, Ollama o TGI.
- El recuento de parametros (35B totales, 3B activos) proviene del nombre del checkpoint y no esta verificado en la model card.
- La licencia Apache 2.0 permite uso comercial, pero el modelo deriva de una variante abliterated cuyas obligaciones de atribucion y avisos deben respetarse.
- El repositorio pesa 59,4 GB y las descargas son bajas (192), por lo que el soporte de la comunidad es limitado.

## Enlaces

- Hugging Face: https://huggingface.co/BobClawblaw/Qwen4-35B-A3B-OBLITERATED-EXL3-8bpw
- Modelo base OBLITERATUS: https://huggingface.co/OBLITERATUS/Qwen4-35B-A3B-OBLITERATED
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint hermano 4 bpw: https://huggingface.co/BobClawblaw/Qwen4-35B-A3B-OBLITERATED-EXL3-4bpw
- Fork TensorFold (rama Metal 4 NAX): https://github.com/BobClawblaw/TensorFold/tree/feat/qwen4-metal4-unified
- Receta Apple Silicon: https://github.com/BobClawblaw/qwen4-35b-obliterated-exl3-8bpw-metal
- Recibos de evaluacion (recipe-harness): https://bobclawblaw.github.io/recipe-harness/target/qwen4-35b-obliterated-exl3-8bpw-m5/20261207-151337-logic/
- Logic Gate de 10 preguntas: https://bobclawblaw.github.io/recipe-harness/logic/qwen4-35b-obliterated-exl3-8bpw-m5/
- Ledger de estadisticas: https://github.com/BobClawblaw/recipe-harness/blob/main/stats/qwen4-35b-obliterated-exl3-8bpw-m5.md
- Mirror de recetas: https://recipes.c21r.com/
