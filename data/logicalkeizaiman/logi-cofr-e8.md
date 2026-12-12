# LogicalKeizaiMan/Logi-CoFr-E8

## Resumen

Logi-CoFr-E8 es una compresión personalizada de tipo ultra-low-bit del modelo Qwen/Qwen4-35B-A3B, un Mixture-of-Experts (MoE) de 35B parámetros totales. Lo desarrolla el usuario LogicalKeizaiMan y se publica como Technical Preview V8 bajo licencia Apache-2.0. El objetivo es reducir drásticamente el peso en disco y la VRAM del modelo original mediante cuantización vectorial avanzada, manteniendo la calidad del modelo base.

La propuesta técnica combina rotación Hadamard, un Trellis de Viterbi de 16 estados (2,92 bpw) o cuantización vectorial en retícula E8 de 8 dimensiones (1,94-2,17 bpw en las capas MoE enrutadas), y un adaptador residual de fracción continua de profundidad 4 (CoFr) aplicado a las 40 capas MoE. A esto se suma un núcleo protegido W8A16 residente en GPU y una tabla N-gram PLE INT4 residente en CPU.

Es relevante porque demuestra una vía para llevar un MoE de 35B a un footprint de disco de entre 20 y 24 GiB, con un pico de VRAM medido de 13,6-17,5 GiB en A100, y porque publica el runtime de referencia CUDA C++ (`cofr_v8_engine_r36.py`) junto con los pesos en `.safetensors`. No obstante, es un preview técnico: el autor retiene explícitamente las tablas de benchmarks internas hasta que sean reproducibles al 100% desde el runtime publicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) derivada de Qwen4; runtime CUDA C++ fusionado propio (`cofr_v8_engine_r36.py`) |
| Parametros totales | 35B (modelo base Qwen4-35B-A3B); 32,21B en parámetros MoE enrutados |
| Parametros activos | No disponible (modelo base A3B, activación tipo A3B; cifra exacta no publicada en la card) |
| Longitud de contexto | No disponible; el autor indica que la paridad completa con Qwen Sparse Attention (QSA) para contextos >2.048 tokens queda pendiente para V8.1 |
| Tipos de cuantizacion | Trellis 16 estados (2,92 bpw); E8 Lattice VQ con `m=512` (2,17 bpw) y `m=448` (1,94 bpw efectivo, 12,5% pruning); núcleo protegido W8A16 INT8; tabla N-gram PLE INT4 |
| Idiomas soportados | en, ja, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | `.safetensors` (packs de pesos verificables) + runtime Python/CUDA C++ |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B (revisión upstream fijada `c93e56b88723044caa5fb44d752795e41f7a0cc8`). La compresión se aplica en tres ejes: (1) rotación Hadamard sobre los pesos MoE; (2) cuantización vectorial, bien con Trellis de Viterbi de 16 estados a 2,92 bpw, bien con retícula E8 de 8 dimensiones a 1,94-2,17 bpw; y (3) un adaptador residual Depth-4 Continued-Fraction (CoFr) en las 40 capas MoE. El núcleo compartido INT8 (3,01 GiB en disco, ~2,26 GiB en buffers W8A16 vivos más 0,75 GiB en BF16 para normas y routers) se extrae directamente de los pesos oficiales sin abliteración ni modificaciones de filtros de seguridad.

No hay información sobre el volumen de tokens de entrenamiento ni sobre composición del dataset, porque no se trata de un modelo entrenado desde cero sino de una compresión post-hoc del modelo base. El adaptador CoFr sí parece haberse ajustado: la card reporta una ablación sobre datos reales (WikiText-2, HumanEval y GSM8K) comparando `cofr_gain_scale=1.0` frente a `0.0`, con una mejora de perplejidad geomean del ~0,7% atribuible al adaptador. La mayor parte de la calidad la aportan la rotación Hadamard, la cuantización vectorial y el núcleo INT8. El runtime usa kernels CUDA C++ fusionados con JIT vía `nvcc` + `ninja` en el primer arranque, y requiere GPU NVIDIA Ampere (`sm_80`) o superior; no soporta Turing, Volta, Pascal ni backends no CUDA.

## Capacidades

- Generación de texto y razonamiento heredados del modelo base Qwen4-35B-A3B (capacidades completas del base, sujetas a la degradación por cuantización).
- Generación de código y matemáticas: la card reporta perplejidad sobre HumanEval y GSM8K, lo que indica que el modelo conserva competencia en estas tareas, aunque no se publican métricas de precisión downstream.
- Capacidades multilingües limitadas a inglés, japonés y chino según los metadatos del repo.
- Soporte de etiquetas think: no se menciona explícitamente en la card; no disponible.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Despliegue de un MoE de 35B en una sola GPU de 16-24 GiB: con el Plan 3B Compact el pico de VRAM medido es de 13,63 GiB en A100 con 512 tokens, lo que permite servir el modelo en GPUs de gama profesional o consumer de 24 GiB (RTX 4090, A10, L4) reservando RAM de sistema para la tabla N-gram.
- Investigación en cuantización extrema: el repo publica los packs `.safetensors` y el runtime de referencia, lo que permite reproducir la ablación CoFr y comparar Trellis frente a E8 Lattice VQ sobre el mismo modelo base.
- Evaluación de perplejidad controlada: el runtime permite ejecutar teacher-forced PPL sobre WikiText-2, HumanEval y GSM8K con y sin adaptador CoFr, útil para estudiar el impacto de la compresión en distintos dominios.
- Prototipado de asistentes en inglés, japonés o chino: al conservar el modelo base, puede usarse para generación de texto multi-turno en esos tres idiomas, siempre que el contexto se mantenga por debajo de 2.048 tokens hasta que llegue la paridad QSA.
- Generación de código en entornos con VRAM limitada: la perplejidad sobre HumanEval (1,2650 en Plan 1) sugiere que el modelo mantiene coherencia en código, lo que permite usarlo como asistente de autocompletado en pipelines de CI/CD con GPUs modestas.
- Benchmarking de runtimes CUDA personalizados: el motor fusionado sirve como banco de pruebas para comparar velocidad de decodificación frente a vLLM o llama.cpp en modelos MoE cuantizados a muy bajos bits.

## Benchmarks y rendimiento

El autor retiene explícitamente las tablas de benchmarks internas y las cifras de throughput de fast-decode hasta que sean reproducibles desde el runtime publicado. Solo se publican datos de perplejidad teacher-forced y velocidad de referencia.

| Plan | Dataset | Tokens | PPL CoFr ON | PPL CoFr OFF | Degradación sin CoFr |
|---|---|---|---|---|---|
| Plan 3B Compact | WikiText-2 | 16.352 | 9,8108 | 10,0000 | +1,928% |
| Plan 3B Compact | HumanEval (primeros 20) | 2.929 | 1,3093 | 1,3094 | +0,008% |
| Plan 3B Compact | GSM8K (primeros 30) | 5.659 | 1,9713 | 1,9767 | +0,274% |
| Plan 3B Compact | Geomean | -- | 2,9365 | 2,9581 | +0,736% |
| Plan 1 Flagship | WikiText-2 | 16.352 | 8,1211 | 8,1661 | +0,554% |
| Plan 1 Flagship | HumanEval (primeros 20) | 2.929 | 1,2650 | 1,2674 | +0,190% |
| Plan 1 Flagship | GSM8K (primeros 30) | 5.659 | 1,7806 | 1,8034 | +1,280% |
| Plan 1 Flagship | Geomean | -- | 2,6348 | 2,6526 | +0,676% |

Velocidad de referencia: `~5,2-5,3 tok/s` en A100-SXM4-80GB con `model.generate()` estándar y sin `causal_conv1d` ni `flash-linear-attention`. No se publican resultados de MMLU, HumanEval pass@1 ni GSM8K accuracy.

## Requisitos de hardware

- VRAM estimada (estática, MoE + núcleo): 13,96 GiB en Plan 1 Flagship, 11,14 GiB en Plan 3A Balanced, 10,27 GiB en Plan 3B Compact.
- Pico de VRAM medido (PyTorch allocated, A100, evaluación de 512 tokens): 17,50 GiB en Plan 1, 13,63 GiB en Plan 3B. El Plan 3A no está perfilado.
- RAM de sistema: al menos 16 GiB libres para la tabla N-gram PLE INT4 (9,84 GiB, 160M filas, residente en CPU por defecto con `lazy_alloc` zero-copy).
- Disco total (plan + núcleo + N-gram): 23,79 GiB en Plan 1, 20,98 GiB en Plan 3A, 20,10 GiB en Plan 3B.
- GPU recomendadas: A100-SXM4-80GB (validada), H100, y GPUs Ampere o superior con 24 GiB (RTX 4090, A10, L4). El autor advierte que los picos medidos no constituyen una garantía para GPUs consumer de 16 GiB en secuencias arbitrarias; la validación dedicada está prevista para V8.1.
- GPU no soportadas: Turing, Volta, Pascal y cualquier backend no CUDA.
- Software: Linux x86_64, `nvcc` alineado con la versión de CUDA de PyTorch, `ninja` para JIT, `torch>=2.6.0` para Ampere.
- Opciones de despliegue: runtime propio `cofr_v8_engine_r36.py` (referencia); no se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Throughput: ~5,2-5,3 tok/s en A100 sin kernels de decodificación rápida; CUDA-Graph fast-decode previsto para V8.1.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Logi-CoFr-E8 (Plan 3B) | 35B totales (32,21B MoE enrutados) | No disponible (>2.048 pendiente) | 1,94 bpw efectivo + INT8 core | Apache-2.0 | Hugging Face, preview |
| Qwen4-35B-A3B (base) | 35B totales | No disponible | BF16 original | Apache-2.0 | Hugging Face |
| Alternativas de cuantización estándar (GPTQ/AWQ INT4) | Depende del base | Depende del base | 4 bpw típico | Depende del base | Amplia |

No se dispone de datos de rendimiento comparables publicados para modelos de la misma categoría en la información proporcionada; la comparación cuantitativa con GPTQ, AWQ o GGUF del mismo base no está disponible.

## Limitaciones y advertencias

- Technical Preview: las tablas de benchmarks internas y las cifras de fast-decode están retenidas por el autor hasta ser 100% reproducibles; no deben citarse como resultados definitivos.
- Sin paridad Qwen Sparse Attention para contextos superiores a 2.048 tokens; el uso con ventanas largas puede degradar la calidad hasta V8.1.
- Solo inglés, japonés y chino; sin soporte declarado de castellano.
- Requiere GPU NVIDIA Ampere o superior y compilación JIT con `nvcc` + `ninja`; no funciona en CPU ni en GPUs antiguas.
- El pico de VRAM medido (13,63-17,50 GiB) no garantiza funcionamiento en GPUs consumer de 16 GiB con secuencias arbitrarias.
- Necesita al menos 16 GiB de RAM de sistema libres para la tabla N-gram INT4.
- Riesgo de alucinación inherente al modelo base; la cuantización a 1,94-2,92 bpw puede amplificarlo en dominios no evaluados.
- El adaptador CoFr aporta una mejora de perplejidad modesta (~0,7% geomean); el delta de precisión downstream no se ha ablacionado de forma independiente.
- Sin abliteración ni modificaciones de filtros de seguridad, pero tampoco se documentan evaluaciones de sesgo o seguridad del checkpoint comprimido.
- Licencia Apache-2.0 permite uso comercial, pero al ser un preview sin validación completa conviene tratar los resultados como experimentales en producción.

## Enlaces

- Hugging Face: https://huggingface.co/LogicalKeizaiMan/Logi-CoFr-E8
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Revisión upstream fijada: `c93e56b88723044caa5fb44d752795e41f7a0cc8`
- Runtime de referencia: `cofr_v8_engine_r36.py` (incluido en el repositorio)
- Papers, blogs o demos adicionales: no disponibles en la información proporcionada.
