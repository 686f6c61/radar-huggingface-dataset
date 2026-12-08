# aws3712/Qwen4-35B-A3B-SQUISH-v2

## Resumen

S.Q.U.I.S.H. v2 (Sensitivity-calibrated Quantized Unitary Incoherence + Shared-subspace Hybrid) es un prototipo de investigación de compresión asimétrica y mixta de precisión aplicado sobre el modelo base `Qwen/Qwen4-35B-A3B`. Lo desarrolla el usuario independiente aws3712 (con repositorio asociado en GitHub bajo la cuenta mohamedhossammohamed) y no constituye un modelo nuevo entrenado desde cero, sino una receta de cuantización con codebooks no uniformes, rotación de Hadamard (FWHT) y compensación de error de bajo rango sobre los pesos del modelo original.

El problema que aborda es la compresión extrema de un modelo MoE de gran tamaño (unos 57B de pesos totales, con 35,04B en el backbone transformer y 20,48B en la tabla de embeddings PLE por capa) manteniendo la divergencia KL frente a los logits BF16 de referencia lo más baja posible. Para ello publica dos checkpoints cuantizados (`Ultra` a 18,537 GiB y `SweetSpot` a 20,412 GiB con Engram-Pack 3B) y una ablación sin Engram de 12,961 GiB, y los compara contra cinco cuantizaciones GGUF dinámicas de Unsloth.

Es relevante ahora porque cuantifica empíricamente el papel crítico de la tabla PLE n-gram de Qwen4: al eliminarla, la KLD global se degrada 6,6x y la KLD de código 49,9x. Además, el autor reconoce honestamente que en footprints de bytes comparables, Unsloth `UD-IQ1_S` (19,811 GiB, KLD 0,1148) supera a `SQUISH-v2 SweetSpot + Engram-3B` (20,412 GiB, KLD 0,1308), lo que sitúa el trabajo como estudio abierto de compresión más que como alternativa de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (modelo base Qwen4-35B-A3B) con cuantización FWHT + codebooks + EoRA; incluye tabla de embeddings PLE n-gram por capa |
| Parametros totales | ~57B pesos (35,04B backbone transformer + 20,48B tabla PLE Layer-1) |
| Parametros activos | no disponible (el nombre A3B sugiere ~3B activos, no confirmado en la información) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | q2_lm (2-bit Lloyd-Max), q25_pair (2,5 bpw grid 2D), q3_lm (3-bit Lloyd-Max), st34 (ternary sparse 3-of-4, 1,625 bpw); Engram-Pack a 3,125 bpw; EoRA en FP16/int8 |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (checkpoint con loader PyTorch de referencia `squish/qwen4_loader.py`) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de Qwen (Qwen4-35B-A3B) con una tabla de embeddings PLE n-gram de 20,48B parámetros en la capa 1. Sobre esa base, S.Q.U.I.S.H. v2 no reentrena el modelo: aplica una receta de cuantización post-entrenamiento con cinco componentes. Primero, una rotación de Hadamard por bloques (B=512) con semilla que precondiciona los pesos con outliers antes de la cuantización por codebook, sin overhead aprendido. Segundo, codebooks no uniformes: `q2_lm` (Lloyd-Max escalar de 2 bits), `q25_pair` (rejilla 2D pareada de 2,5 bpw, 5 bits por par, 32 niveles), `q3_lm` (Lloyd-Max de 3 bits) y `st34` (ternary sparse estructurado 3-de-4 a 1,625 bpw).

Tercero, un asignador de sensibilidad por capa (LP heterosináptico) que reparte bitwidths por experto ponderando frecuencia de routing medida y traza de Hessiano rotado. Cuarto, compensación EoRA con rank 16/32 que recupera error residual de activaciones en factores compactos FP16/int8. Quinto, el Engram-Pack 3B, que comprime la tabla PLE de 40,96 GB (BF16) a 7,451 GiB (3,125 bpw) y se sirve de forma perezosa mediante slices de filas con `safetensors.safe_open`, sin consumir VRAM de GPU. No se documentan datos de entrenamiento, tokens vistos ni etapas de RLHF/DPO, ya que no hay entrenamiento del backbone.

## Capacidades

- Generación de texto y razonamiento heredados del modelo base Qwen4-35B-A3B, sujetos a la degradación introducida por la cuantización (KLD 0,1308 en SweetSpot + Engram-3B).
- Generación de código: la KLD de código es especialmente sensible a la tabla PLE (0,0191 con Engram-3B frente a 0,9532 sin Engram).
- Modelado de lenguaje en prosa (WikiText-2): KLD 0,5343 en SweetSpot + Engram-3B.
- Capacidades MoE: routing por expertos con bitwidths asignados de forma heterogénea según sensibilidad.
- Tool calling, agentes, visión, audio, thinking mode o multilingüismo: no disponibles en la información proporcionada (dependen del modelo base y no se documentan en la model card).
- Carga reproducible mediante loader PyTorch de referencia (`load_squish_qwen4`).

## Casos de uso

- Investigación en cuantización extrema: el checkpoint sirve como banco de pruebas para medir KLD frente a logits BF16 y comparar recetas de compresión bajo footprints fijos en GiB, gracias a los scripts `stage3_kld_eval.py` y `stage3_gate2_paired.py`.
- Estudio de la criticidad de la tabla PLE n-gram: la ablación sin Engram (12,961 GiB, KLD 0,8669) permite cuantificar cuánto aporta la tabla PLE al rendimiento, útil para diseñar futuras arquitecturas MoE con embeddings desacoplados.
- Evaluación de codebooks no uniformes: los checkpoints permiten reproducir el efecto de `q2_lm`, `q25_pair`, `q3_lm` y `st34` sobre la calidad, comparándolos con GGUF dinámicos de Unsloth en igualdad de bytes.
- Reproducción de pipelines de calibración en hardware modesto: el loader de referencia funciona en una T4 a ~0,25 tok/s, adecuado para validar metodología, no para servicio.
- Benchmarking de compensación EoRA: comparar rank 16 frente a rank 32 y medir su impacto en KLD de prosa y código.
- Docencia y divulgación técnica: el repositorio incluye teoría, protocolo de sweep y página estática de resultados que sirven como material didáctico sobre compresión de modelos.
- Despliegue en producción: no recomendado con el loader actual (sin kernels CUDA fusionados ni `flash-linear-attention`), por lo que no se plantea como caso de uso realista.

## Benchmarks y rendimiento

Datos de la model card (KLD frente a logits BF16 top-64 de referencia; intervalos de confianza al 95%):

| Variante / Baseline | Tamano (GiB) | KLD global | Top-1 flip % | KLD prosa (WikiText-2) | KLD codigo |
|---|---:|---|---:|---:|---:|
| SQUISH-v2 SweetSpot (sin Engram) | 12,961 | 0,8669 [0,8313; 0,9029] | 19,01% | 2,9189 | 0,9532 |
| SQUISH-v2 Ultra + Engram-3B | 18,537 | 0,1587 [0,1490; 0,1690] | 7,05% | 0,6491 | 0,0302 |
| Unsloth UD-IQ1_S | 19,811 | 0,1148 [0,1078; 0,1224] | 6,23% | 0,4814 | 0,0202 |
| SQUISH-v2 SweetSpot + Engram-3B | 20,412 | 0,1308 [0,1223; 0,1395] | 6,46% | 0,5343 | 0,0191 |
| Unsloth UD-IQ2_XXS | 21,790 | 0,0835 [0,0780; 0,0889] | 5,15% | 0,3483 | 0,0121 |
| Unsloth UD-IQ2_M | 24,785 | 0,0489 [0,0456; 0,0524] | 3,74% | 0,2038 | 0,0074 |
| Unsloth UD-IQ3_XXS | 26,762 | 0,0387 [0,0362; 0,0414] | 3,12% | 0,1597 | 0,0061 |
| Unsloth UD-IQ4_XS | 29,836 | 0,0297 [0,0275; 0,0321] | 2,59% | 0,1213 | 0,0036 |

El autor reporta además que, a igualdad de bytes, Unsloth `UD-IQ1_S` supera a `SQUISH-v2 SweetSpot + Engram-3B` con `dKLD = +0,0160 [+0,0099; +0,0219]` en contra de SQUISH. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible; solo métricas de divergencia de distribución.

## Requisitos de hardware

- VRAM estimada para inferencia: los checkpoints pesan 18,537 GiB (Ultra + Engram-3B), 20,412 GiB (SweetSpot + Engram-3B) y 12,961 GiB (sin Engram); a ello hay que sumar la caché KV del contexto, no cuantificada en la información.
- La tabla Engram-Pack 3B (7,451 GiB) se sirve de forma perezosa desde disco con `safetensors.safe_open`, por lo que no ocupa VRAM de GPU, pero sí requiere acceso a disco rápido.
- GPU recomendadas: no disponibles de forma explícita; el loader de referencia se ha validado en una T4 (16 GB) a ~0,25 tok/s, lo que sugiere que los checkpoints de 18-20 GiB no caben completos en una T4 junto con caché y estado.
- Caben en GPU de consumo de 24 GB (RTX 3090/4090) solo los checkpoints de 12,961 GiB y, con ajustes, los de 18-20 GiB si se descarga la tabla Engram a disco; no hay cifras oficiales.
- Opciones de despliegue: el loader PyTorch de referencia (`squish/qwen4_loader.py`) es el único soportado; no se documenta integración con vLLM, llama.cpp, Ollama, TGI ni kernels fusionados. El runner KLD en C++ (`gguf_kld_runner.cpp`) es solo para evaluación.
- Latencia y throughput: ~0,25 tok/s en T4 con el loader de referencia sin kernels CUDA ni `flash-linear-attention`; no se reportan cifras en otras GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | KLD global | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SQUISH-v2 SweetSpot + Engram-3B | ~57B totales (35,04B backbone + 20,48B PLE) | no disponible | 0,1308 (20,412 GiB) | no disponible | Hugging Face (0 descargas) |
| Unsloth Qwen4-35B-A3B-GGUF UD-IQ1_S | mismo base | no disponible | 0,1148 (19,811 GiB) | no disponible | Hugging Face (Unsloth) |
| Unsloth Qwen4-35B-A3B-GGUF UD-IQ2_XXS | mismo base | no disponible | 0,0835 (21,790 GiB) | no disponible | Hugging Face (Unsloth) |
| Unsloth Qwen4-35B-A3B-GGUF UD-IQ4_XS | mismo base | no disponible | 0,0297 (29,836 GiB) | no disponible | Hugging Face (Unsloth) |

La comparativa se limita a variantes GGUF del mismo modelo base, ya que no se dispone de datos de modelos alternativos de otros autores en la información proporcionada.

## Limitaciones y advertencias

- El propio autor reconoce (Tier B) que en footprints de bytes iguales Unsloth `UD-IQ1_S` obtiene mejor KLD que `SQUISH-v2 SweetSpot + Engram-3B` (`dKLD = +0,0160`), por lo que la receta no supera al baseline en su punto de operación comparable.
- La ablación sin Engram degrada la KLD global 6,6x y la de código 49,9x: eliminar la tabla PLE no es viable si se necesita calidad en código.
- El loader de referencia es un PyTorch sin fusionar, a ~0,25 tok/s en T4; no hay kernels CUDA ni soporte de `flash-linear-attention`, lo que lo inhabilita para producción.
- No se documentan sesgos, riesgos de alucinación, idiomas soportados ni restricciones de licencia; la licencia aparece como "no disponible", por lo que el uso comercial es incierto y requiere contactar con el autor.
- Solo se reportan métricas de divergencia de distribución (KLD, top-1 flip) frente al modelo base; no hay evaluaciones de tareas (MMLU, HumanEval, GSM8K) que permitan estimar calidad real.
- El repositorio tiene 0 descargas y 0 likes, creado el 2026-12-08, sin validación comunitaria; es un prototipo de investigación, no un artefacto estable.
- La fecha de creación (diciembre de 2026) y el nombre del modelo base (Qwen4) no se pueden verificar con la información disponible; conviene tratar los datos como los publica el autor.
- El checkpoint `Ultra` (18,537 GiB) no tiene variante sin Engram publicada, por lo que no se puede aislar su contribución.

## Enlaces

- Hugging Face: https://huggingface.co/aws3712/Qwen4-35B-A3B-SQUISH-v2
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio GitHub: https://github.com/mohamedhossammohamed/squish-v2-qwen4
- Página de benchmarks y curva Pareto: https://mohamedhossammohamed.github.io/squish-v2-qwen4/
- Baselines GGUF de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
