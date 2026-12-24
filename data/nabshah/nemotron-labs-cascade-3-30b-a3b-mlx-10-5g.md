# nabshah/Nemotron-Labs-Cascade-3-30B-A3B-MLX-10.5G

## Resumen

Nemotron-Labs-Cascade-3-30B-A3B es un modelo de lenguaje de NVIDIA con arquitectura híbrida Mamba-2 + MoE (Mixture of Experts) y atención GQA. Cuenta con 31.580 millones de parámetros totales y 3.500 millones activos por token, lo que lo sitúa en la categoría de modelos MoE eficientes orientados a razonamiento, programación agéntica y tool calling.

La ficha corresponde a la variante cuantizada MLX-10.5G publicada por el usuario nabshah, una conversión mixta en precisión para Apple Silicon que reduce los pesos a 10,68 GiB (2,68 bits por peso efectivos), lo que permite ejecutar el modelo íntegramente en memoria unificada de un Mac de 16 GB. La cuantización preserva las 23 capas Mamba-2, las 6 capas de atención GQA, los expertos compartidos, los routers MoE, los embeddings y el `lm_head` en 4–6 bits o BF16, mientras que los expertos MoE se cuantizan a 2–3 bits con formato afín `g64`.

Es relevante porque demuestra que un modelo MoE de 31,6B puede caber en un portátil Apple con 16 GB sin forks personalizados de `mlx-lm`, manteniendo rendimiento competitivo en HumanEval (91,46%) y LiveCodeBench v6 (80%).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida Mamba-2 (23 capas SSM) + MoE de 128 expertos + 6 capas GQA Attention |
| Parametros totales | 31,58B |
| Parametros activos | 3,5B |
| Longitud de contexto | Verificada hasta 256K con KV cache de 4 bits; 32K en FP16 |
| Tipos de cuantizacion | MLX `g64` affine mixta (2-bit / 3-bit expertos MoE, 4–6 bit / BF16 backbone), 2,68 bpw efectivos; también 4-bit KV cache |
| Idiomas soportados | No disponible |
| Licencia | openmdw-1.1 |
| Formato de pesos | safetensors (nativo MLX, librería `mlx-lm`) |

## Arquitectura y entrenamiento

El modelo base `nvidia/Nemotron-Labs-Cascade-3-30B-A3B` combina 23 capas de espacio de estados Mamba-2 (de coste O(1) en la fase de decodificación) con 6 capas de atención GQA y un MoE de 128 expertos con 3,5B parámetros activos por token. Las dimensiones internas son `d_model = 2688` y `moe_intermediate = 1856`, ambas divisibles por 64 pero no por 256, lo que impide el uso de cuantizaciones K-quant e I-quant de bloque 256 sobre el 93,3% de los parámetros.

La cuantización de este repositorio se realiza directamente desde los pesos BF16 oficiales de NVIDIA a formato afín `g64` de MLX con precisión mixta sensible al calibrado: los expertos MoE se asignan a 2 o 3 bits según sensibilidad por capa, y el backbone (capas Mamba-2, atención GQA, expertos compartidos, routers, embeddings, `lm_head`) se mantiene en 4–6 bits o BF16. El objetivo declarado es evitar la amplificación cuadrática del sesgo de cuantización a través de la activación ReLU² (`W_down · relu(W_up · x)²`), que degrada los modelos `nemotron_h_moe` en formatos Q2_0 simétricos.

No se dispone de información sobre el número de tokens de entrenamiento, composición del dataset, ni si hubo etapas de RLHF o DPO del modelo base.

## Capacidades

- Generación de texto y razonamiento de tipo "thinking" (etiquetas think internas), con modo de razonamiento acotado por `--reasoning-budget`.
- Programación y depuración de código (lenguajes como Python, C, Rust, entre otros inferidos por los benchmarks).
- Matemáticas de nivel competitivo (AIME, MATH-500) y STEM (MMLU-Pro STEM).
- Tool calling y function calling, con soporte para flujos de razonamiento en varios pasos.
- Coding agéntico: resolución de tareas en terminal y contenedores Docker (Terminal-Bench 2.0 y 2.1).
- Contexto largo funcional: recuperación exacta de Passkey documentada a 16K y 32K, con decodificación verificada hasta 256K usando KV cache de 4 bits.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Programación asistida en local para desarrolladores con Mac de 16 GB: permite completar código, depurar y refactorizar sin GPU dedicada, manteniendo 91,46% en HumanEval en el mismo portátil.
- Agentes de terminal y automatización de tareas en contenedores: los benchmarks de Harbor Terminal-Bench 2.0 y 2.1 muestran una tasa de resolución del 25% emparejada frente a un GGUF IQ4_XS de 16,96 GiB, lo que lo hace viable como agente `fix-git` o recuperación de repositorios.
- Razonamiento matemático en local para investigación o docencia: AIME 2024 al 53,33% y GSM8K-50 al 92%, útil para talleres y validación con privacidad total de los datos.
- Asistente de preguntas y respuestas sobre repositorios largos: la decodificación verificada hasta 256K con KV cache de 4 bits permite cargar documentación, logs o bases de código extensas en memoria unificada.
- Análisis STEM reproducible con datos sensibles: el despliegue 100% local en Apple Silicon evita exponer consultas a la nube, adecuado para equipos con restricciones regulatorias.
- Prototipado de tool calling y agentes multi-paso en entornos de desarrollo: el soporte MoE con 3,5B activos y `--reasoning-budget` acotado permite controlar latencia y coste en bucles de planificación.
- Inferencia en borde para MacBooks de gama base: 10,68 GiB de pesos y 11,82 GiB de pico Metal encajan en memoria unificada de 16 GB sin ajustes del sistema operativo.

## Benchmarks y rendimiento

Resultados publicados por el autor en Apple M1 Pro de 16 GB con `mlx-lm 0.32.2`:

| Benchmark / Prueba | Protocolo | Resultado | Velocidad | RAM Metal pico |
|---|---|---:|---:|---:|
| Throughput estándar | `pp512` / `tg128` | — | 129,44 pp / 56,26 tg tok/s | 11,82 GiB |
| HumanEval (completo, n=164) | Sin límite, temp=1,0, top_p=0,95 | 150/164 (91,46%) | — | — |
| LiveCodeBench v6 (n=30) | Estratificado | 24/30 (80,00%) | — | — |
| MATH-500 (n=50) | Estratificado L1–L5 | 38/50 (76,00%) | — | — |
| MMLU-Pro STEM (n=60) | Estratificado | 43/60 (71,67%) | — | — |
| AIME 2024 (completo, n=30) | — | 16/30 (53,33%) | — | — |
| GSM8K-50 | `test[0:50]`, max_tokens=8192 | 46/50 (92,0%) | 54,32 tok/s mediana | 11,38 GiB |
| Passkey @ 16K | FP16 KV | PASS (100% exacto) | 126,2 pp / 53,7 tg tok/s | 11,10 GiB |
| Passkey @ 32K | FP16 KV | PASS (100% exacto) | 125,7 pp / 52,2 tg tok/s | 11,19 GiB |
| Decode @ 256K | KV 4 bits | Verificado | 14,26 tok/s | 11,38 GiB |
| Terminal-Bench 2.0 + 2.1 | `--reasoning-budget 1536` | 5/20 (25,0%) emparejado con IQ4_XS | — | — |
| WikiText-2 PPL (60×2048) | — | 9,3976 ± 0,100 | — | — |

Comparativas internas mencionadas por el autor:

| Modelo / formato | Tamaño | HumanEval | LiveCodeBench v6 | WikiText-2 PPL |
|---|---:|---:|---:|---:|
| BF16 oficial (NVIDIA) | 5,9× mayor | — | 84,2% | — |
| GGUF IQ4_XS | 16,96 GiB | — | — | — |
| GGUF Q8_0 | 31,28 GiB | 87,8% | — | — |
| ShimQuant (fork) | 10,45 GiB | 81,7% | — | — |
| WarpBit-T2.5 | 10,72 GiB | — | — | 12,0153 |
| MLX-10.5G (este repo) | 10,68 GiB | 91,46% | 80,00% | 9,3976 |

## Requisitos de hardware

- VRAM / memoria unificada: 10,68 GiB de pesos en disco, 11,82 GiB de pico en Metal ejecutando en FP16 KV. Verificado en Apple M1 Pro de 16 GB con tope por defecto de Metal de 11,84 GiB.
- GPU recomendadas: Apple Silicon M1 Pro con 16 GB o superior. No hay datos de ejecución en GPU NVIDIA u otras plataformas porque el formato es MLX.
- Compatibilidad con GPU de consumo: sí en Mac con 16 GB de memoria unificada; no está documentado para RTX 4090, A100 o H100.
- Opciones de despliegue: `mlx-lm` estándar (sin forks); no aplica a vLLM, llama.cpp, Ollama o TGI para este formato.
- Latencia y throughput: 56,26 tok/s de decodificación (`tg128`), 129,44 tok/s de prefill (`pp512`), carga en frío en 4,14 s; a 256K con KV de 4 bits baja a 14,26 tok/s.
- Memoria adicional: el KV cache FP16 a 32K cabe dentro de los 11,19 GiB de pico; a 64K o más el autor usa KV cache de 4 bits.

## Comparativa con modelos similares

| Modelo / formato | Parámetros | Tamaño en disco | Contexto | HumanEval | Licencia | Plataforma |
|---|---|---:|---|---:|---|---|
| Nemotron-Labs-Cascade-3-30B-A3B (BF16) | 31,58B / 3,5B activos | 5,9× mayor | 256K | — | openmdw-1.1 | Genérica |
| Nemotron-Labs-Cascade-3-30B-A3B (GGUF IQ4_XS) | 31,58B / 3,5B activos | 16,96 GiB | — | — | openmdw-1.1 | llama.cpp |
| Nemotron-Labs-Cascade-3-30B-A3B (GGUF Q8_0) | 31,58B / 3,5B activos | 31,28 GiB | — | 87,8% | openmdw-1.1 | llama.cpp |
| Nemotron-Labs-Cascade-3-30B-A3B (ShimQuant, fork) | 31,58B / 3,5B activos | 10,45 GiB | — | 81,7% | openmdw-1.1 | Fork MLX |
| **MLX-10.5G (este repo)** | 31,58B / 3,5B activos | 10,68 GiB | 256K (KV 4 bits) | 91,46% | openmdw-1.1 | Apple Silicon |

## Limitaciones y advertencias

- La evaluación procede del propio autor de la cuantización y se ha ejecutado en un único M1 Pro de 16 GB; los resultados no son una validación independiente.
- El modelo base es un MoE con ReLU² y alineamiento 64; formatos alternativos como Q2_0 simétrico degradan la perplejidad de WikiText-2 de 8,24 a 30,13 por la amplificación cuadrática del sesgo, por lo que no se recomienda sustituir este repositorio por un GGUF 2-bit estándar.
- El razonamiento del modelo depende de presupuestos de tokens largos: con `--reasoning-budget` acotado a 1536 las métricas STEM y de código caen significativamente.
- A 256K de contexto la velocidad de decodificación baja a 14 tok/s y requiere KV cache de 4 bits; el KV FP16 solo está verificado hasta 32K en 16 GB.
- Licencia openmdw-1.1 de NVIDIA: es necesario revisar los términos para uso comercial y redistribución heredados del modelo base.
- Idiomas soportados no documentados en el repo: el comportamiento multilingüe no está garantizado ni verificado más allá del inglés en los benchmarks.
- Riesgo de alucinación propio de modelos de razonamiento con modo thinking largo: sin validación humana, las trazas pueden contener pasos plausibles pero incorrectos, especialmente en código agéntico (Terminal-Bench al 25%).
- Es un formato exclusivo MLX: no se puede cargar en vLLM, llama.cpp, Ollama ni TGI, lo que limita su portabilidad fuera del ecosistema Apple Silicon.

## Enlaces

- Modelo cuantizado: https://huggingface.co/nabshah/Nemotron-Labs-Cascade-3-30B-A3B-MLX-10.5G
- Modelo base: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Licencia openmdw-1.1: https://openmdw.ai/license/1-1/
