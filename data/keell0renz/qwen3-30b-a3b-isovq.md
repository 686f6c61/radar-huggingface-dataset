# keell0renz/Qwen3-30B-A3B-IsoVQ

## Resumen

Qwen3-30B-A3B-IsoVQ es una compresión cuantizada del modelo MoE Qwen/Qwen3-30B-A3B (30.500 millones de parámetros totales, 3.300 millones activos, 48 capas y 128 expertos por capa, es decir, 6.144 expertos) publicada por el usuario keell0renz en Hugging Face. La técnica empleada, IsoVQ-Opt (Isotropic Dual-Rotated 4D Vector Quantization + Differentiable Codebook/Scale KL Tuning), reduce los aproximadamente 57 GiB del modelo original en BF16 hasta 10,68 GiB (8,55 GiB en expertos empaquetados y 2,13 GiB en el tronco en BF16) sin podar ninguna neurona: se conservan los 768/768 neuronas por experto intactas.

El resultado es un modelo de 2,3125 bits por parámetro (bpp) medio que se carga en 2,7 s consumiendo 10,72 GiB de VRAM en una única GPU de consumo, recuperando según el autor el 96,6 % de la precisión MCQ del modelo BF16 de referencia (52,83 % frente a 54,67 %). Es relevante ahora porque permite ejecutar un modelo MoE de 30B en GPUs de 12 a 16 GB sin forks personalizados de transformers, y porque el método compite directamente contra esquemas de cuantización bidireccional de referencia como QuaRot + GPTQ-INT2, HIGGS o GPQ-class 8D VQ8.

La ficha describe el modelo cuantizado; las capacidades heredadas (idiomas, contexto, tool calling) provienen de la arquitectura Qwen3 correspondiente a la model card, mientras que muchos datos técnicos de la cuantización no figuran en la información disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE basada en transformer (Qwen3 MoE); cuantización vectorial IsoVQ-Opt con rotación ortogonal dual en 4D y codebook escalar diferenciable |
| Parámetros totales | 30.500 millones (30,5B) |
| Parámetros activos | 3.300 millones (3,3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | IsoVQ-Opt-Mix (2,3125 bpp medio, adaptativo por profundidad); variante IsoVQ-Opt-256 (2,0625 bpp); expertos empaquetados en ~2,3 bits, tronco en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors con script propio run_isovq_hf.py para Hugging Face; no se indica compatibilidad GGUF |
| Tamaño en disco | 11,5 GB de repositorio (10,68 GiB descomprimido: 8,55 GiB expertos + 2,13 GiB tronco) |
| Expertos | 48 capas × 128 expertos = 6.144 expertos; 768 neuronas por experto sin podar |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen3 MoE con 30,5B parámetros totales y 3,3B activos, distribuidos en 48 capas con 128 expertos por capa. Sobre esa base, el autor aplica IsoVQ-Opt: una rotación ortogonal dual (tipo Hadamard) isotrópica sobre bloques de 4 dimensiones, cuantización vectorial 4D con codebook, y un ajuste diferenciable conjunto del codebook y de las escalas mediante divergencia KL sobre un conjunto de calibración (canary). La variante publicada en este repositorio es IsoVQ-Opt-Mix, que asigna presupuestos de bits adaptados a la profundidad de la capa (más bits en capas críticas) para un promedio de 2,3125 bpp.

Según la tabla del autor, la cuantización no requiere bytes extra respecto a la comparación a igual presupuesto (0 extra bytes). Se reporta una precisión MCQ del 52,83 % frente al 54,67 % del BF16 de referencia, y una perplejidad en WikiText-2 de 13,12 frente a 11,51 del BF16, mejorando los baselines cuantizados: Two-Sided QuaRot + GPTQ-INT2 (PPL 16,89, MCQ 47,67 %), HIGGS 4D VQ (PPL 16,53, MCQ 50,17 %) y 8D VQ8 + GPTQ clase QuIP# (PPL 15,02, MCQ 50,00 %). No se detallan en la información disponible el número de tokens de calibración ni los detalles completos del ajuste KL.

## Capacidades

- Generación de texto, razonamiento y preguntas tipo MCQ heredados de Qwen3-30B-A3B (capacidades funcionales del modelo base, no verificadas específicamente tras cuantizar).
- Generación y comprensión de código y matemáticas: el modelo base Qwen3 cubre tareas de programación y algebra; el autor no publica benchmarks específicos de código.
- Soporte de tool calling / function calling: heredado del modelo base Qwen3; no se documenta en la model card si la cuantización degrada esta capacidad.
- Capacidades multilingües: no disponibles en la información proporcionada (no se listan idiomas en la tarjeta).
- Modo de pensamiento (etiquetas think): heredado del modelo base Qwen3; no se documenta su comportamiento tras la cuantización.
- Ejecución local en GPU de consumo de 12 a 16 GB con el script run_isovq_hf.py sin forks personalizados.

## Casos de uso

- Inferencia local en estaciones de trabajo con una RTX 4070 Ti / 4080 / 4090 de 12–16 GB: el modelo cargado ocupa 10,72 GiB de VRAM, por lo que cabe en GPUs de gama alta de consumo sirviendo como modelo MoE de 30B con 3,3B activos para razonamiento y chat.
- Servicios de atención al cliente autoalojados: al combinarse con una latencia de activación de solo 3,3B parámetros activos, permite conversaciones multi-turno en entornos con datos privados; la longitud de contexto utilizada queda limitada por la no disponibilidad de ese dato en la ficha.
- Asistencia de programación offline: uso como backend local de asistentes de código con tool calling heredado de Qwen3, evitando el envío de código a APIs externas, siempre que el contexto efectivo del modelo base sea suficiente para el repositorio.
- Investigación en cuantización: reproducción y comparación del método IsoVQ-Opt frente a QuaRot+GPTQ, HIGGS y VQ8 usando los scripts incluidos y los benchmarks del autor (WikiText-2 PPL, canary KL, MCQ).
- Evaluación de compresión vectorial en entornos académicos o de prototipado: el modelo sirve como caso de estudio de cuantización de expertos MoE sin poda, con todos los expertos íntegros.
- Despliegue en entornos de borde con cuantización VB de 2-3 bits: útil en aplicaciones donde el ancho de banda o la memoria son críticos y se puede aceptar una pérdida del ~3,4 % en MCQ.
- Generación de documentación o resúmenes offline en equipos sin GPU dedicada: si bien no se documenta soporte GGUF/CPU, el tamaño reducido del repositorio (11,5 GB) facilita su distribución portátil.

## Benchmarks y rendimiento

| Método (Qwen3-30B-A3B, 48 capas) | bpp medio | WikiText-2 PPL ↓ | Canary Top-64 KL ↓ | MCQ Avg ↑ |
|---|---|---|---|---|
| Stock BF16 | 16,00 | 11,51 | 0,000 | 54,67 % |
| QuaRot + GPTQ-INT2 (cold) | 2,0625 | 16,89 | 0,518 | 47,67 % |
| HIGGS 4D VQ (cold) | 2,0625 | 16,53 | 0,414 | 50,17 % |
| IsoVQ-256 (cold) | 2,0625 | 16,17 | 0,433 | 45,67 % |
| 8D VQ8 + GPTQ (clase QuIP#, cold) | 2,0625 | 15,02 | 0,406 | 50,00 % |
| IsoVQ-Opt-256 (0 bytes extra) | 2,0625 | 13,74 | 0,318 | 49,83 % |
| IsoVQ-Mix (cold) | 2,3125 | 15,00 | 0,326 | 50,67 % |
| **IsoVQ-Opt-Mix (este repo)** | **2,3125** | **13,12** | **0,253** | **52,83 %** |

No se reportan en la información proporcionada métricas tipo MMLU, HumanEval o GSM8K; solo la media MCQ agregada, WikiText-2 PPL y canary KL.

## Requisitos de hardware

- VRAM estimada para inferencia: 10,72 GiB según el autor (10,68 GiB de pesos: 8,55 GiB de expertos + 2,13 GiB de tronco BF16).
- GPU recomendadas: cualquier GPU con 12 GB o más de VRAM; el autor menciona explícitamente 12–16 GB (p. ej. RTX 4070 Ti/4080/4090, RTX 3060 12 GB, A10G, L4 o similares).
- ¿Cabe en GPU de consumo? Sí, en GPUs de 12 GB o superiores.
- Tiempo de carga: 2,7 s según el autor en su configuración de prueba.
- Opciones de despliegue: script incluido run_isovq_hf.py en el repositorio; no se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI; no se publica formato GGUF.
- Latencia y throughput: no disponibles (no se aportan tokens/s ni TTFT).
- Para el modelo base Qwen3-30B-A3B sin cuantizar se necesita bastante más VRAM (en FP16 ~60 GB), por lo que la cuantización habilita su ejecución en la franja de 12–16 GB.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (PPL WT2 / MCQ) | Licencia | Disponibilidad / hardware |
|---|---|---|---|---|---|
| Qwen3-30B-A3B-IsoVQ (este modelo) | 30,5B totales / 3,3B activos | no disponible | 13,12 / 52,83 % | Apache-2.0 | 11,5 GB, 12–16 GB VRAM |
| Qwen3-30B-A3B BF16 (base) | 30,5B / 3,3B activos | no disponible en esta ficha | 11,51 / 54,67 % | Apache-2.0 | ~57 GiB, ~60 GB VRAM |
| OLMoE-1B-7B-IsoVQ (keell0renz) | 7B totales / 1,3B activos aprox. | no disponible | no detallado | Apache-2.0 (según repositorio del autor) | 2,62 GiB, GPU 8 GB |
| Mistral-5-Flash-422B-IsoVQ (keell0renz) | ~422B MoE | no disponible | no detallado | no disponible | 129,4 GiB, SGLang upstream |

## Limitaciones y advertencias

- Pérdida de precisión: MCQ media cae de 54,67 % a 52,83 % (~3,4 % relativo) y WikiText-2 PPL sube de 11,51 a 13,12, por lo que no es equivalente al modelo BF16 en tareas sensibles a exactitud.
- Riesgo de alucinación: inherente a modelos de 3,3B activos; una cuantización de 2,3 bits puede amplificarlo, especialmente en lenguas poco representadas o en cálculo iterativo.
- La model card no documenta idiomas, contexto ni evaluación de tool calling tras cuantizar; hay que validar esas capacidades antes de producción.
- Autoría de terceros: el repositorio pertenece a un usuario individual (keell0renz), sin validación independiente ni proceso de release de Qwen; conviene verificar la reproducibilidad de los benchmarks.
- Licencia Apache-2.0 heredada del modelo base Qwen3: uso comercial permitido con atribución y sin garantías; no hay restricciones adicionales documentadas.
- Requiere script propio (run_isovq_hf.py) en lugar de carga estándar de transformers; no se garantiza compatibilidad con motores como vLLM, SGLang, llama.cpp o Ollama, ni exportación GGUF.
- El método de cuantización es una contribución experimental de un solo autor; sin revisión por pares ni comunidad amplia que lo valide.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/keell0renz/Qwen3-30B-A3B-IsoVQ
- Modelo base: https://huggingface.co/Qwen/Qwen3-30B-A3B
- Modelo acompañante 422B: https://huggingface.co/keell0renz/Mistral-5-Flash-422B-IsoVQ
- Modelo acompañante 7B MoE: https://huggingface.co/keell0renz/OLMoE-1B-7B-IsoVQ
