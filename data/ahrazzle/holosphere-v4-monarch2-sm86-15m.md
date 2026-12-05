# ahrazzle/holosphere-v4-monarch2-sm86-15m

## Resumen

HoloSphere-V4 Monarch-2 15M es un modelo de lenguaje causal a nivel de byte desarrollado por Moissanite Labs / Foundation-0 (autor `ahrazzle` en Hugging Face). Se trata de una arquitectura experimental de investigación centrada en eliminar por completo las tablas de vocabulario almacenadas en memoria HBM, tanto de entrada como de salida, sustituyéndolas por proyecciones analíticas y una cabeza Monarch-2 de 8.448 parámetros que reside en memoria compartida (SMEM) de la GPU. El modelo tiene 15.110.144 parámetros totales y opera sobre un vocabulario de 256 bytes, sin tokens subword.

El interés del modelo es fundamentalmente de sistemas e investigación en eficiencia de memoria: demuestra que es posible construir un LM de byte con cero bytes de vocabulario en HBM, pesos de backbone cuantizados a 4,5 bits por peso (bloques A_16 Block-H4 con código Hamming extendido `[16, 11, 4]`) y una huella de artefacto inferior a 9 MB. Incluye verificación criptográfica de pesos en `from_pretrained` y recuperación de fallos SEC/DED a nivel de hardware en GPUs `sm_86`.

No es un modelo de propósito general competitivo en calidad: con 15M de parámetros y solo 19,66M de tokens de entrenamiento, su utilidad es como banco de pruebas reproducible de arquitecturas geométricas y kernels CUDA de bajo nivel, no como asistente o generador de código en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | HoloSphereV4ForCausalLM (transformer causal a nivel de byte, D=512, H=16, L=6, d_ff=800, vocab_size=256) |
| Parametros totales | 15.110.144 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (evaluado hasta T=8192 en benchmarks) |
| Tipos de cuantizacion | Backbone a 4,5 bpw (A_16 Block-H4); cabeza Monarch-2 en FP16 |
| Idiomas soportados | en, code |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (model.safetensors, 8.904.848 B) |

## Arquitectura y entrenamiento

El modelo es un transformer causal de 6 capas con dimensión oculta 512 y 16 cabezas de atención, operando directamente sobre bytes (vocabulario de 256 símbolos). La innovación principal está en la eliminación de las matrices de embedding: la inyección de entrada se realiza de forma analítica mediante una transformación `H_256 x bent4` escalada por `1/sqrt(32)` (con `M M^T = 8I`), seguida de una convolución depthwise causal de 2.048 parámetros con kernel 4. La cabeza de salida sustituye la matriz densa `D x V` de logits por una proyección Monarch de dos etapas de 16x16 en FP16 (8.448 parámetros, 16.896 B), con matriz unitario-ortonormal `H_256`, sesgo de unigramas de bytes de 512 B y una transformada FWHT_256 sin matrices mediante warp shuffles.

El backbone está cuantizado a 4,5 bits por peso usando bloques A_16 con código Hamming extendido `[16, 11, 4]` (54 capas lineales, 936.960 bloques, cero errores de síndrome según el autor). El entrenamiento se realizó durante 600 pasos sobre 19.660.800 tokens UTF-8 (semilla 2026) con un corpus multdominio de licencia abierta: wikitext-2-raw-v1, stdlib de Python, SymPy/SciPy/NumPy y código de sistemas con licencias Apache-2.0/MIT. No se documenta RLHF ni DPO. El autor reporta verificación SHA-256 de los artefactos en `from_pretrained`, recuperación de 16/16 fallos SEC y 1/1 DED en hardware `sm_86`, y ejecución de la cabeza sin spills (27 registros, 20.480 B de SMEM).

## Capacidades

- Generación de texto a nivel de byte en inglés y código fuente (Python, código de sistemas).
- Modelado de secuencias largas hasta al menos 8.192 tokens en evaluación (BPB en tail1024).
- Inferencia de bajo consumo de memoria: 24,81 MiB de VRAM pico reportados en RTX 3080 Laptop.
- Decodificación rápida para su tamaño: 1.863 tok/s en bruto y 2.145 tok/s con CUDA Graph en `sm_86`.
- Verificación de integridad de pesos mediante SHA-256 en tiempo de carga.
- Recuperación de fallos de hardware SEC/DED con rollback de 16 B.
- No dispone de tool calling, function calling, capacidades de agente, visión, audio ni modo de razonamiento explícito (no documentado).
- Multilingüismo limitado a inglés y código; sin soporte declarado de castellano.

## Casos de uso

- Investigación en arquitecturas sin vocabulario: sirve como referencia reproducible para estudiar la eliminación de embeddings en HBM y comparar BPB frente a baselines con RoPE/nGPT, gracias a sus recibos de verificación y scripts de evaluación.
- Desarrollo y validación de kernels CUDA de bajo nivel: el modelo incluye kernels `sm_86` con cero spills y recuperación SEC/DED, útil para probar técnicas de empaquetado de pesos a 4,5 bpw y cabezas en SMEM.
- Benchmarking de eficiencia energética: con 0,02029 J/token y 49,30 tok/J medidos, es un banco de pruebas para metodologías de perfilado de potencia en GPUs de consumo.
- Modelado de código a nivel de byte: puede emplearse en tareas de compresión o modelado de probabilidad de secuencias de código fuente (BPB 2,74 a T=8192), por ejemplo para detección de anomalías en código o estimación de perplejidad.
- Educación y divulgación: ejemplo didáctico de transformer causal mínimo (15M parámetros, menos de 9 MB de pesos) que cabe en cualquier GPU consumer y se carga con `torch` y `safetensors`.
- Pruebas de robustez ante fallos de memoria: el mecanismo de rollback de 16 B y los recibos de fallos permiten validar flujos de tolerancia a errores en entornos de inferencia críticos.
- Prototipado de tokenizadores alternativos: al operar sobre bytes puros, sirve para experimentar con esquemas de inyección analítica sin vocabulario subword.

## Benchmarks y rendimiento

Evaluación del autor sobre 600 pasos de entrenamiento (19,66M tokens, semilla 2026), en BPB (menor es mejor):

| Modelo (15M, 19,66M tokens) | BPB T=512 | BPB T=2048 (tail512) | BPB T=8192 (tail1024) |
|---|---:|---:|---:|
| Row0_RoPE_nGPT (baseline FlashAttn) | 3,7362 | 3,6543 | 3,5933 |
| HoloSphere-V3 (cabeza A_16 densa) | 2,9011 | 2,9422 | 2,5832 |
| HoloSphere-V4 (Monarch-2 + Bias + FWHT) | 3,0208 | 3,0772 | 2,7412 |

Rendimiento medido en RTX 3080 Laptop (GA104M, `sm_86`):

| Metrica | Valor |
|---|---|
| Throughput bruto | 1.863,17 tok/s |
| Throughput con CUDA Graph | 2.141,86 tok/s (2.145,83 tok/s en otra medición) |
| Potencia media / pico | 43,43 W / 46,70 W |
| Energia por token | 0,02029 J/tok |
| Eficiencia | 49,30 tok/J |
| VRAM pico | 24,81 MiB |
| Precisión de exportación | 64/64 (2,861e-6) y `sm_86` (1,907e-6) |

El autor indica que las lecturas energéticas no son garantizadamente consistentes por variables térmicas y de límite de potencia dinámico.

## Requisitos de hardware

- VRAM estimada: unos 25 MiB en inferencia (24,81 MiB pico reportados), gracias a la ausencia de tablas de vocabulario en HBM.
- GPU recomendadas: cualquier GPU `sm_86` (RTX 30xx); el autor valida en RTX 3080 Laptop. Para kernels `sm_86` específicos se requiere arquitectura Ampere o superior; en otras arquitecturas no está documentado.
- Cabe holgadamente en cualquier GPU consumer, incluida RTX 3060 o inferior; también en iGPU con suficiente memoria unificada, aunque sin validación del autor.
- Opciones de despliegue: `torch` + `safetensors` con `from_pretrained` (requiere Python >= 3.10); no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, y la arquitectura custom probablemente no es compatible con ellos sin portar el código.
- Latencia y throughput: 1.863 tok/s bruto y 2.145 tok/s con CUDA Graph en RTX 3080 Laptop; 0,02029 J/token.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | BPB T=8192 | Vocab en HBM (in/out) | Licencia |
|---|---:|---|---:|---|---|
| HoloSphere-V4 Monarch-2 15M | 15,1M | no disponible (evaluado a 8192) | 2,7412 | 0 B / 0 B | Apache 2.0 |
| HoloSphere-V3 | ~15M (no confirmado) | no disponible | 2,5832 | 0 B / 74.880 B | no disponible |
| Row0_RoPE_nGPT (baseline) | ~15M | no disponible | 3,5933 | 266.240 B / 266.240 B | no disponible |

Frente a modelos de propósito general de tamaño similar (por ejemplo, GPT-2 small de 124M o SmolLM de 135M), HoloSphere-V4 es un orden de magnitud menor en parámetros y no es directamente comparable en calidad; su comparativa relevante es interna, contra los baselines del propio autor. No se dispone de datos de benchmarks estándar (MMLU, HumanEval, GSM8K) para este modelo.

## Limitaciones y advertencias

- Calidad limitada: 15M de parámetros y solo 19,66M tokens de entrenamiento; no es apto para generación de texto o código de calidad en producción.
- BPB superior al de HoloSphere-V3 en todas las ventanas evaluadas (3,0208 frente a 2,9011 a T=512), por lo que la mejora en memoria tiene coste en modelado.
- Idiomas: solo inglés y código; sin soporte declarado de castellano ni otras lenguas.
- Riesgo alto de alucinación y salidas incoherentes por el tamaño y el entrenamiento corto.
- Arquitectura custom (`HoloSphereV4ForCausalLM`) con kernels `sm_86`: requiere el código del repositorio GitHub; no es plug-and-play con stacks estándar de inferencia.
- Sesgos: no documentados por el autor; el corpus (wikitext, stdlib, código de sistemas) puede introducir sesgos de dominio técnico.
- Licencia Apache 2.0 permite uso comercial, pero el modelo no ofrece garantías de calidad para producción.
- Las métricas energéticas y de recuperación de fallos provienen de una única máquina y el propio autor advierte de variabilidad térmica y de límites de potencia.
- No se documenta longitud de contexto oficial ni soporte de tool calling, agentes o multimodalidad.

## Enlaces

- Hugging Face: https://huggingface.co/ahrazzle/holosphere-v4-monarch2-sm86-15m
- Colección Aletheia Frontier Architectures: https://huggingface.co/collections/ahrazzle/aletheia-frontier-architectures-geometric-models-6b0780934b8ce0469f85e9b2
- GitHub HoloSphere: https://github.com/Moissanite-Labs/holosphere
- GitHub Silikernels (kernels): https://github.com/Moissanite-Labs/silikernels
