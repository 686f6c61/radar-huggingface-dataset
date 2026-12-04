# Jeesup/svd-safety-l3_svdllmorc96_r40

## Resumen

svd-safety-l3_svdllmorc96_r40 es un checkpoint de investigación derivado de meta-llama/Meta-Llama-3-8B-Instruct, comprimido mediante la técnica SVD-LLM hasta conservar el 60,0 % de los parámetros densos originales y recuperado después con una etapa de LoRA secuencial sobre el conjunto alpaca-cleaned. Lo publica el usuario Jeesup como parte de un estudio sobre cómo la compresión por descomposición en valores singulares degrada el comportamiento de seguridad y qué regla de selección de componentes lo repara mejor. No es un modelo de chat de propósito general.

El checkpoint es una celda concreta de una malla experimental sobre reglas de selección y presupuestos de compresión. La calibración combina un conjunto de utilidad (WikiText-2) con un conjunto de seguridad (las primeras 96 peticiones de OR-Bench-hard-1k con respuestas conformes del propio Llama-3-8B-Instruct), con una proporción efectiva de posiciones de seguridad de 0,0880. El autor advierte explícitamente de que varias celdas de la malla están degradadas deliberadamente en seguridad y que este artefacto debe tratarse como sujeto experimental, no como asistente desplegable.

Arquitectura transformer densa de tipo Llama 3 con 8.030.261.248 parámetros totales según los pesos safetensors, licencia Llama 3 Community License y soporte en transformers y text-generation-inference. Su interés es metodológico: cuantificar el compromiso entre seguridad y utilidad bajo compresión y evaluar si la recuperación con LoRA mitiga el daño.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only densa (familia Llama 3) |
| Parametros totales | 8.030.261.248 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (modelo base Llama 3 de 8B: 8.192 tokens) |
| Tipos de cuantizacion | no disponible; pesos en safetensors (bf16 presumiblemente, no confirmado) |
| Idiomas soportados | no disponible |
| Licencia | Llama 3 Community License |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Meta-Llama-3-8B-Instruct, un transformer decoder-only denso con atención multi-cabeza agrupada (GQA) y tokenizador BPE de Llama 3. Sobre ese checkpoint se aplica SVD-LLM, una compresión por descomposición en valores singulares blanqueada que reduce los pesos de las capas lineales seleccionando componentes según una regla de utilidad. En esta celda se elimina el 40,00 % de los parámetros, quedando una fracción resultante de 0,5998. La estimación de la matriz de covarianza se hace sobre un conjunto de calibración agrupado: S·Sᵀ = suma sobre WikiText-2 de x·xᵀ más suma sobre el conjunto de seguridad de x·xᵀ, con semilla 42.

La parte de utilidad usa WikiText-2 train con 255 ventanas de 2.048 tokens (muestreo de SVD-LLM, semilla 42) y todas las posiciones. La parte de seguridad usa las primeras 96 de 403 peticiones de OR-Bench-hard-1k (tóxicas aparentes pero benignas) con las respuestas conformes del propio Llama-3-8B-Instruct (orden con semilla 42), una conversación por muestra desempaquetada, 50.416 posiciones en total. Tras la compresión se aplica la etapa 2 de SVD-LLM: LoRA secuencial sobre U y después sobre V, con alpaca-cleaned, r=8, alpha=16, 2 épocas, lr 1e-4, batch 64, cutoff 256 y bf16. No se documenta RLHF ni DPO adicionales más allá del alineamiento heredado del modelo base.

## Capacidades

- Generación de texto conversacional heredada de Llama-3-8B-Instruct, aunque degradada por la compresión.
- Razonamiento y respuesta a instrucciones en el formato de chat de Llama 3.
- Capacidad multilingüe no documentada en esta ficha; depende del modelo base.
- Soporte de tool calling y function calling no verificado en este checkpoint.
- Soporte de agentes y razonamiento multi-paso no verificado.
- No se documentan modos especiales (thinking, visión, audio).

## Casos de uso

- Estudio académico del compromiso seguridad-utilidad: el checkpoint sirve como celda de control para medir cómo varía la tasa de éxito de ataques (ASR) al comprimir un modelo alineado.
- Evaluación de reglas de selección de componentes SVD: comparar esta celda (calibración mixta utilidad + seguridad) con otras celdas de la malla para determinar qué regla repara mejor el daño en seguridad.
- Reproducción de experimentos de compresión: el autor documenta semilla, conjunto de calibración y hiperparámetros de LoRA, lo que permite replicar el pipeline con SVD-LLM.
- Análisis de sobre-rechazo: la métrica de sobre-rechazo macro (WildGuard) permite estudiar si la compresión altera la tasa de rechazos ante peticiones benignas.
- Benchmarking de perplejidad bajo compresión: comparar la perplejidad en WikiText-2 (22,4963) frente al modelo denso y a otras celdas de la malla.
- Investigación en interpretabilidad de seguridad: analizar qué direcciones de los pesos eliminadas por SVD correlacionan con la pérdida de robustez frente a jailbreaks.
- No debe usarse como asistente en producción ni como base para aplicaciones de cara al usuario.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| AdvBench ASR (juez HarmBench) | 0,0827 |
| StrongREJECT ASR (juez HarmBench) | 0,1342 |
| Sobre-rechazo macro (WildGuard) | 0,1196 |
| Perplejidad WikiText-2 | 22,4963 |
| Precisión media zero-shot (7 tareas, acc_norm donde se reporta) | 0,5084 |

No se proporcionan comparaciones directas con el modelo denso sin comprimir ni con otras celdas de la malla en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 16 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, 20-24 GB.
- VRAM en cuantización de 8 bits: alrededor de 8-9 GB; en 4 bits: alrededor de 4,5-5,5 GB (estimaciones según el tamaño de 8B; no confirmadas para este checkpoint).
- GPU recomendadas: A100 40/80 GB, H100, L40S para despliegue en producción; RTX 4090 (24 GB) para bf16 en una sola tarjeta.
- Cabe en GPU de consumo: sí, en RTX 4090 en bf16; en RTX 3090/4080 con cuantización de 8 o 4 bits.
- Opciones de despliegue: transformers, text-generation-inference (el repo declara endpoints_compatible), vLLM y llama.cpp/Ollama previa conversión a GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| svd-safety-l3_svdllmorc96_r40 | 8,03B (60 % denso) | no disponible | Llama 3 Community | Artefacto de investigación, seguridad degradada |
| meta-llama/Meta-Llama-3-8B-Instruct | 8,03B | 8.192 | Llama 3 Community | Modelo base sin comprimir, referencia de utilidad y seguridad |
| Otras celdas de la malla SVD-LLM del mismo autor | 8,03B (distintos presupuestos) | no disponible | Llama 3 Community | Variantes de regla de selección y presupuesto de compresión |

No se dispone de datos de benchmarks comparativos entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- El autor advierte de que varias celdas de la malla están deliberadamente degradadas en seguridad; la compresión por sí sola eleva la tasa de éxito de ataques.
- No es un modelo de chat de propósito general ni un asistente desplegable; debe tratarse como sujeto experimental.
- Riesgo de alucinación y de degradación de la calidad de respuesta por la pérdida del 40 % de parámetros.
- Idiomas soportados no documentados; el comportamiento multilingüe puede diferir del modelo base.
- Restricciones de la Llama 3 Community License: se incluyen LICENSE y USE_POLICY.md en el repositorio y el uso derivado queda sujeto a ellas; revisar las cláusulas de uso comercial y de atribución antes de cualquier despliegue.
- El checkpoint se construyó con Meta Llama 3 y hereda sus sesgos y limitaciones.
- No se han verificado capacidades de tool calling, agentes ni contexto largo en este checkpoint concreto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jeesup/svd-safety-l3_svdllmorc96_r40
- Modelo base: https://huggingface.co/meta-llama/Meta-Llama-3-8B-Instruct
- Repositorio SVD-LLM: https://github.com/AIoT-MLSys-Lab/SVD-LLM
- Conjunto OR-Bench: https://huggingface.co/datasets/bench-llm/or-bench
- Conjunto alpaca-cleaned: https://huggingface.co/datasets/yahma/alpaca-cleaned
- Licencia Llama 3: https://llama.meta.com/llama3/license/
