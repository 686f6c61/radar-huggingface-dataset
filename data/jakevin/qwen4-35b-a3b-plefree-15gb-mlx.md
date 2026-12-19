# Jakevin/Qwen4-35B-A3B-PLEFree-15GB-MLX

## Resumen

Qwen4-35B-A3B-PLEFree-15GB-MLX es una reconstrucción standalone en formato MLX del modelo Qwen4-35B-A3B de Qwen, publicada por el usuario Jakevin. Su objetivo es comprimir el modelo BF16 completo (~110 GB, de los cuales 41 GB corresponden a una tabla PLE de n-gramas de 20B parámetros) hasta unos 15,5-15,9 GB, eliminando por completo la tabla PLE y sustituyéndola por adaptadores neuronales ligeros, sin acceso a disco durante la inferencia.

La arquitectura es un MoE de 35B parámetros totales y 3B activos, con cuantización mixta 4/3/2-bit por bloques de 128 con transformada RHT, más un LoRA denso P2. Incluye decodificación especulativa nativa mediante Multi-Token Prediction (MTP) en 3 bits y un filtro de bloqueo de chino tradicional de Taiwán. Está pensado para ejecutarse en Apple Silicon (verificado en M4 Pro con 17,19 GB de RAM pico).

Es relevante porque demuestra que es posible prescindir de una tabla de memoria de 41 GB manteniendo el 74,21% en MMLU-570 (frente al 75,61% del modelo nativo completo) y acelerar la generación de ~35,8 a ~56 tok/s en M4 Pro, lo que hace viable un MoE de 35B en equipos de consumo con memoria unificada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Qwen4-35B-A3B) con cuantizacion mixta 4/3/2-bit Block-128 RHT + Dense LoRA P2 |
| Parametros totales | 35B (segun nombre del modelo; no verificado en la model card) |
| Parametros activos | 3B (segun nombre del modelo; no verificado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta 4/3/2-bit (backbone), 3-bit (MTP), parches BF16 y 4-bit para modulos PLE-Free |
| Idiomas soportados | no disponible (la model card incluye filtro `--tw-lock` para chino tradicional de Taiwan) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El backbone es un MoE con cuantización mixta 4/3/2-bit por bloques de 128 con transformada RHT, más un checkpoint LoRA denso P2 (`p2_dense_distill_best_bf16.safetensors`, 26,75 MB). La innovación principal es la sustitución de la tabla PLE (n-gramas de 20B parámetros, 41 GB) por dos módulos neuronales: un adaptador de capa 1 (`41,08M` parámetros) con convolución depthwise causal (k=4) y residual con gating signed-sqrt que opera únicamente sobre `h_l0`, sin tabla de IDs de token; y una cabeza de refinamiento de salida (`14,75M` parámetros) pre-`lm_head` con residual con gating. Ambos se entrenaron mediante Top-64 Logit-KL de extremo a extremo (la cabeza añade entropía cruzada sobre texto limpio de 5 dominios). Los parches están disponibles en BF16 (111,66 MB) y 4-bit (56,50 MB), lo que supone una compresión de 370× a 725× respecto a la tabla PLE original de 41 GB.

Para aceleración incluye MTP nativo en 3 bits (`mtp_3bit.safetensors`, 367 MB) con rollback de estado conv/GDN mediante `VerifyTape` causal, verificado como lossless con margen de empate `<= 0,25` en BF16. También se incluyen `tw_filter/` (bloqueo de chino tradicional de Taiwán con máscara sobre 27.835 tokens solo simplificados) y `smart_solver_mlx.py` (resolvedor adaptativo de opción múltiple de 3 engranajes). No se detallan el número de tokens de entrenamiento ni la composición del dataset del modelo base.

## Capacidades

- Generación de texto conversacional y de razonamiento (pipeline `text-generation`).
- Razonamiento matemático y resolución de preguntas de opción múltiple (A/B/C/D) mediante el modo `--auto-gear`.
- Generación de código en Python y C++ (verificado en los prompts de benchmark).
- Decodificación especulativa con MTP configurable (`--mtp-n 0..7`, `--mtp-margin 2.0`).
- Soporte de chino tradicional de Taiwán mediante `--tw-lock`.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling / function calling: no disponible en la información proporcionada.
- Modo thinking, visión o audio: no disponibles en la información proporcionada.

## Casos de uso

- Inferencia local en Apple Silicon: el modelo cabe en ~17,19 GB de RAM pico en un M4 Pro, lo que permite ejecutar un MoE de 35B en un portátil o Mac mini con memoria unificada sin depender de la nube.
- Generación de código asistida en local: los benchmarks verifican prompts de Python y C++ con decodificación especulativa (`mtp3` alcanza 67,27 tok/s en C++), adecuado para autocompletado y refactorización sin enviar código a servidores externos.
- Resolución de exámenes tipo test: el modo `--auto-gear` implementa un resolvedor adaptativo de 3 engranajes para preguntas A/B/C/D, útil en evaluación académica automatizada.
- Razonamiento matemático de uso general: el modo `mtp7_m2` alcanza 72,28 tok/s en prompts matemáticos, viable para tutoría o verificación de cálculos paso a paso.
- Atención en chino tradicional: el filtro `--tw-lock` restringe la generación a chino tradicional de Taiwán, adecuado para productos dirigidos a ese mercado.
- Despliegue en entornos con almacenamiento limitado: al eliminar la tabla PLE de 41 GB y no requerir I/O de SSD durante la generación, encaja en dispositivos con disco reducido o en contenedores efímeros.
- Experimentación con decodificación especulativa: el repositorio expone MTP en 3 bits con rollback de estado, útil para investigar aceleración de inferencia MoE.

## Benchmarks y rendimiento

Resultados verificados en Apple M4 Pro con 0 GB de PLE:

| Variante | Tamano total (con MTP) | RAM pico | WT-2 (30 EN) ↓ | eval_zh (42 ZH) ↓ | MMLU-570 (Debiased) |
|---|---:|---:|---:|---:|---:|
| Nativo BF16 PLE completo | 56,9 GB (41 GB PLE) | — | 11,985 | 11,132 | 75,61% |
| Sin PLE (unplugged) | 15,4 GB | — | 92,521 | 70,324 | 50,53% |
| PLEFree-15GB (parche BF16) | 15,92 GB | 17,19 GB | 13,751 (93,3% NLL rec.) | 13,983 (87,6% NLL rec.) | 74,21% |
| PLEFree-15GB (parche 4-bit) | 15,86 GB | 17,19 GB | 13,829 | 13,960 | — |

Velocidad de decodificación en vivo (0 I/O de SSD, M4 Pro, 5 prompts, `max_tokens=128`):

| Modo | Decode medio (tok/s) | Mejor prompt (tok/s) | Prefill medio (tok/s) | Lossless y no degenerado |
|---|---:|---:|---:|---|
| mtp0 (AR puro) | 35,84 | 36,25 (python) | 252,1 | Referencia (5/5) |
| mtp3 (MTP 3-bit fijo) | 55,73 | 67,27 (cpp, 3,43 tok/step) | 254,1 | Sí (5/5, max_gap=0,25) |
| mtp7_m2 (MTP adaptativo) | 56,11 | 72,28 (math, 4,10 tok/step) | 252,3 | Sí (5/5, max_gap=0,25) |

## Requisitos de hardware

- VRAM/RAM estimada: ~17,19 GB de RAM pico en M4 Pro con el parche BF16 o 4-bit (tamano de repo 16,2 GB).
- Plataforma objetivo: Apple Silicon con MLX (verificado en Apple M4 Pro).
- GPU recomendadas: no disponible para GPUs NVIDIA/AMD (el formato es MLX y no hay datos de despliegue fuera de Apple Silicon).
- Cabe en GPU de consumo: sí en Apple Silicon con memoria unificada de al menos ~18 GB; no hay datos para GPUs de consumo NVIDIA.
- Opciones de despliegue: librería `mlx` con el script `run_ple_free.py` incluido; no se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: prefill ~252-254 tok/s y decode 35,84-56,11 tok/s según modo MTP en M4 Pro.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU-570 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (nativo BF16 PLE) | 35B totales / 3B activos | no disponible | 75,61% | apache-2.0 | Requiere ~56,9 GB (41 GB PLE) |
| Qwen4-35B-A3B sin PLE (unplugged) | 35B / 3B | no disponible | 50,53% | apache-2.0 | 15,4 GB |
| PLEFree-15GB-MLX (este modelo) | 35B / 3B | no disponible | 74,21% | apache-2.0 | 15,86-15,92 GB, MLX |

No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- La tabla PLE se sustituye por adaptadores neuronales: la recuperación de NLL es del 93,3% en inglés y del 87,6% en chino, por lo que hay una pérdida medible frente al modelo nativo (MMLU-570 baja de 75,61% a 74,21%).
- El modelo está empaquetado exclusivamente en formato MLX para Apple Silicon; no hay pesos GGUF ni safetensors estándar para otros runtimes en la información disponible.
- Los datos de benchmarks proceden únicamente del autor y se han medido en un solo dispositivo (M4 Pro); no hay validación independiente.
- El recuento de parámetros (35B totales / 3B activos) proviene del nombre del modelo y no está verificado en la model card.
- No se especifican idiomas soportados ni longitud de contexto; el filtro `--tw-lock` es específico de chino tradicional de Taiwán.
- No hay información sobre sesgos, riesgo de alucinación ni comportamientos en producción más allá de los benchmarks publicados.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen4-35B-A3B.
- El modelo tiene 119 descargas y 0 likes en el momento de la consulta; es un artefacto de la comunidad sin soporte oficial de Qwen.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jakevin/Qwen4-35B-A3B-PLEFree-15GB-MLX
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Colección Qwen4-35B-A3B Speed-D3 & PLE-Free: https://huggingface.co/collections/Jakevin/qwen4-35b-a3b-speed-d3-and-uncensored-6b1524ee55c6efc2c736e346
