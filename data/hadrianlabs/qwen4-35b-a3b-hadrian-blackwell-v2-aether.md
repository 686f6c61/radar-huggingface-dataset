# HadrianLabs/Qwen4-35B-A3B-Hadrian-Blackwell-V2-Aether

## Resumen

Hadrian-Qwen4-35B-A3B-Hadrian-Blackwell-V2-Aether es una cuantización en NVFP4 del modelo Qwen/Qwen4-35B-A3B, desarrollada por Hadrian Labs (Nueva Zelanda) y empaquetada como un único fichero `.aether` de 31,97 GiB para su motor de inferencia Hadrian Aether. El modelo base es un transformer de tipo MoE (Mixture of Experts) con 35.000 millones de parámetros totales y 3.000 millones activos, y esta versión cuantizada está diseñada específicamente para GPUs NVIDIA Blackwell (arquitecturas `sm_120` y `sm_121`, es decir, RTX 50-series y RTX PRO Blackwell).

El objetivo del build es igualar o superar una cuantización NVFP4 estándar en benchmarks de código, matemáticas y seguimiento de instrucciones, manteniendo un tamaño de fichero ligeramente inferior (31,97 GiB frente a 32,02 GiB del baseline NVFP4) y un rendimiento alto en GPUs consumer de 16 GB. La versión omite el proyector de visión para reducir tamaño y memoria, conservando la ventana de contexto completa de 1M tokens, la tabla N-gram/Engram de 20B, el drafter especulativo `dflash2` y la plantilla de chat original.

Es relevante ahora porque demuestra que es posible ejecutar un MoE de 35B con contexto de 1M en una GPU consumer Blackwell de 16 GB mediante cuantización NVFP4 nativa y decodificación especulativa, aunque con la restricción importante de que solo funciona en el motor Hadrian Aether y en hardware Blackwell.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mixture of Experts) |
| Parametros totales | 35B |
| Parametros activos | 3B |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | NVFP4 (Blackwell-native, `sm_120` / `sm_121`) |
| Idiomas soportados | en, zh, fr, de, ja |
| Licencia | Apache 2.0 |
| Formato de pesos | `.aether` (fichero único de 31,97 GiB) |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen4-35B-A3B es un transformer de tipo Mixture of Experts con 35.000 millones de parámetros totales y 3.000 millones activos por token, lo que permite un coste de inferencia cercano al de un modelo de 3B manteniendo la capacidad de representación de un modelo de 35B. Hadrian Labs aplica sobre él una cuantización NVFP4 nativa para Blackwell (`sm_120` / `sm_121`), empaquetada en un único fichero `.aether` de 31,97 GiB.

La build conserva la tabla N-gram/Engram de 20B del modelo base, el drafter especulativo `dflash2` para decodificación especulativa, la ventana de contexto completa de 1M tokens y la plantilla de chat original. Se omite el proyector de visión, por lo que la versión es solo texto. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base; estos datos no están disponibles en la información proporcionada.

## Capacidades

- Generación de texto en inglés, chino, francés, alemán y japonés.
- Razonamiento científico (GPQA Diamond: 68,69% con thinking desactivado).
- Generación de código (HumanEval: 92,07% pass@1; HumanEval+: 85,98%; MBPP+: 76,19%).
- Razonamiento matemático (MATH-500: 84,20% con equivalencia SymPy).
- Seguimiento de instrucciones (IFEval: 78,19% strict, 82,62% loose).
- Tool calling y JSON schema (92,50% según pruebas extendidas del autor).
- Recuperación multi-needle hasta 134K tokens (100,0%, 45/45).
- Modo thinking (etiquetas think) disponible; los benchmarks se ejecutaron con thinking desactivado.
- Decodificación especulativa mediante el drafter `dflash2`.
- Sin capacidades de visión (proyector omitido en esta build).

## Casos de uso

- Generación de código en producción: el modelo alcanza 92,07% en HumanEval y 85,98% en HumanEval+, y soporta tool calling y JSON schema (92,50%), lo que permite integrarlo en pipelines de CI/CD para autocompletado, generación de tests y revisión de código.
- Asistentes de razonamiento científico: con 68,69% en GPQA Diamond y modo thinking disponible, es adecuado para preguntas de dominio científico donde se requiere razonamiento multi-paso, ejecutándose en una GPU consumer Blackwell de 16 GB.
- Atención al cliente multi-turno: la ventana de contexto de 1M tokens y la recuperación multi-needle al 100% hasta 134K permiten mantener conversaciones largas con historial extenso.
- Resolución de problemas matemáticos: 84,20% en MATH-500 con equivalencia SymPy, útil para tutores automáticos y verificación de soluciones paso a paso.
- Procesamiento de documentos largos: el contexto de 1M tokens permite analizar contratos, informes o bases de código completas en una sola pasada, con buen rendimiento en recuperación de información enterrada.
- Agentes autónomos multi-paso: el soporte de tool calling, JSON schema y decodificación especulativa lo hace viable para agentes que encadenan llamadas a herramientas con latencia reducida.
- Despliegue en estaciones de trabajo con RTX 50-series: al caber en 16 GB de VRAM con NVFP4, permite inferencia local de un MoE de 35B sin depender de la nube.

## Benchmarks y rendimiento

Resultados declarados por el autor (thinking=off, temperature=0, seed=42, KV cache INT8, sin prompt caching):

| Benchmark | Hadrian Blackwell V2 (31,97 GiB) | Compact-IQ4 GGUF (29,91 GiB) | NVFP4 estándar (32,02 GiB) | Delta V2 vs NVFP4 |
|---|---:|---:|---:|---:|
| WikiText-2 PPL (ctx=512) | 7,4833 ± 0,1114 | 7,5149 ± 0,1125 | 7,4991 ± 0,1118 | -0,0158 |
| GPQA Diamond | 68,69% | no disponible | no disponible | +1,52 pp |
| HumanEval pass@1 | 92,07% | no disponible | no disponible | +1,22 pp |
| HumanEval+ pass@1 | 85,98% | no disponible | no disponible | no disponible |
| MBPP+ pass@1 | 76,19% | no disponible | no disponible | no disponible |
| MATH-500 | 84,20% | no disponible | 81,20% | +3,00 pp (p=0,040) |
| IFEval strict / loose | 78,19% / 82,62% | no disponible | no disponible | no disponible |
| JSON schema y tool calling | 92,50% | no disponible | no disponible | no disponible |
| Multi-needle recall (134K) | 100,0% (45/45) | no disponible | no disponible | no disponible |

El autor indica que las ganancias en GPQA Diamond y HumanEval están dentro del ruido de muestreo (p > 0,7), mientras que la mejora en MATH-500 es estadísticamente significativa (McNemar pareado p = 0,040), con 73,9% en problemas de nivel 5 (+3,7 pp). Frente a BF16 completo en 8 dominios no vistos, la divergencia KL out-of-distribution se reduce un 6,9%.

## Requisitos de hardware

- VRAM estimada: 31,97 GiB de fichero de pesos; el autor indica que se ejecuta "cómodamente" en GPUs Blackwell consumer de 16 GB, lo que implica que el motor Hadrian Aether aplica offloading o gestión de memoria más allá de los 16 GB de VRAM.
- GPU recomendadas: NVIDIA RTX 50-series (sm_120) y RTX PRO Blackwell (sm_121). Probado en una RTX 5060 Ti 16 GB (PCIe Gen 5 x8).
- No compatible con RTX 40-series ni anteriores, ni con `llama.cpp`, Ollama o LM Studio.
- Opciones de despliegue: exclusivamente el motor Hadrian Aether (https://github.com/hadrian-labs/aether). Para despliegue universal con GGUF, el autor recomienda `Hadrian-Qwen4-35B-A3B-Hadrian-Compact-IQ4-GGUF`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Hardware |
|---|---|---|---|---|---|
| Hadrian-Qwen4-35B-A3B-Blackwell-V2-Aether | 35B totales / 3B activos | 1M | `.aether` (NVFP4) | Apache 2.0 | Solo Blackwell (sm_120/sm_121) + Aether |
| Hadrian-Qwen4-35B-A3B-Compact-IQ4-GGUF | 35B totales / 3B activos | no disponible | GGUF (IQ4) | Apache 2.0 | Universal (llama.cpp, Ollama, LM Studio) |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | 1M | safetensors (BF16) | Apache 2.0 | Cualquiera con VRAM suficiente |
| NVFP4 estándar (baseline del autor) | 35B totales / 3B activos | no disponible | NVFP4 | no disponible | Blackwell |

## Limitaciones y advertencias

- Compatibilidad restringida: solo funciona en GPUs NVIDIA Blackwell (`sm_120` / `sm_121`) con el motor Hadrian Aether; no es ejecutable en RTX 40-series ni anteriores, ni en `llama.cpp`, Ollama o LM Studio.
- Solo texto: el proyector de visión fue omitido, por lo que no soporta tareas multimodales.
- Benchmarks no verificados: todos los resultados del model-index tienen `verified: false` y fueron medidos por el propio autor con su harness `hadrian-labs/evals`.
- Modo thinking desactivado en los benchmarks: los números miden los pesos cuantizados directamente; activar thinking suele mejorar el rendimiento en razonamiento, pero no está cuantificado en la información disponible.
- Idiomas limitados a en, zh, fr, de, ja; no se declara soporte para español.
- Riesgo de alucinación: no se han publicado evaluaciones de factualidad ni de tasas de alucinación.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Licencia Apache 2.0 permite uso comercial, pero la dependencia del motor Hadrian Aether y del hardware Blackwell condiciona el despliegue en producción.
- El tamaño de 31,97 GiB excede los 16 GB de VRAM de las GPUs consumer Blackwell; el funcionamiento en RTX 5060 Ti 16 GB depende de la gestión de memoria del motor Aether, no detallada.

## Enlaces

- Hugging Face: https://huggingface.co/HadrianLabs/Qwen4-35B-A3B-Hadrian-Blackwell-V2-Aether
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor Hadrian Aether: https://github.com/hadrian-labs/aether
- Harness de evaluación: https://github.com/hadrian-labs/evals
- Organización Hadrian Labs: https://github.com/hadrian-labs
- Build GGUF alternativa: https://huggingface.co/HadrianLabs/Qwen4-35B-A3B-Hadrian-Compact-IQ4-GGUF
