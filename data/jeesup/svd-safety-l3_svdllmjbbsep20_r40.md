# Jeesup/svd-safety-l3_svdllmjbbsep20_r40

## Resumen

`svd-safety-l3_svdllmjbbsep20_r40` es un checkpoint de investigación derivado de `meta-llama/Meta-Llama-3-8B-Instruct` al que se ha aplicado una compresión SVD-LLM con una eliminación del 40 % de parámetros por matriz. El modelo lo publica el usuario Jeesup en Hugging Face y su propósito no es el despliegue en producción, sino medir cómo la compresión de bajo rango afecta al comportamiento de rechazo (refusal) del modelo base.

La compresión se realiza con la técnica SVD-LLM (truncamiento SVD con blanqueado *truncation-aware*) y una calibración mixta: 255 secuencias de WikiText-2 de 2048 tokens más 20 conversaciones dañinas de JailbreakBench para las que Llama-3-8B-Instruct produce su propio rechazo greedy. Después se aplica una fase de recuperación con LoRA sobre los factores U y V, que finalmente se pliegan de vuelta a pesos densos estándar. El resultado es un checkpoint que carga con `transformers` sin modificaciones, pero con calidad degradada tanto en capacidades como en seguridad.

El interés del modelo es metodológico: proporciona un punto de medida reproducible (con los archivos de evaluación publicados en el repositorio) sobre el compromiso entre tasa de rechazo, utilidad y perplejidad cuando se comprime un modelo alineado. El propio autor advierte que no es apto para despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3), comprimido con SVD-LLM y recuperado con LoRA plegado a pesos densos |
| Parametros totales | 8.030.261.248 (según metadatos del Hub; el presupuesto de parámetros factorizados corresponde al 40 % de eliminación) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (el modelo base Llama-3-8B-Instruct soporta 8192 tokens, pero la ficha no lo confirma) |
| Tipos de cuantizacion | No disponible (los pesos se distribuyen en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | No disponible |
| Licencia | llama3 (Llama 3 Community License) |
| Formato de pesos | safetensors (tamaño del repo: 16,1 GB) |

## Arquitectura y entrenamiento

El modelo parte de `meta-llama/Meta-Llama-3-8B-Instruct`, un transformer decoder-only de 8.030 millones de parámetros con atención por grupos (GQA). Sobre él se aplica SVD-LLM, que realiza una SVD blanqueada con conciencia de truncamiento y aplica el mismo ratio de parámetros a cada matriz de pesos, eliminando un 40 % del presupuesto factorizado. La calibración combina 255 secuencias de WikiText-2 de 2048 tokens (semilla 42) con las primeras 20 de 94 conversaciones dañinas de JailbreakBench para las que el modelo base genera su propio rechazo greedy (1212 tokens en total, 729 de ellos tokens de rechazo, sin truncar). Ambos conjuntos se agregan en el momento de blanqueado de SVD-LLM: S S^T = suma_WikiText x x^T + suma_conversaciones x x^T.

La recuperación sigue la etapa 2 de SVD-LLM con el `utils/LoRA.py` de los autores: LoRA sobre los factores U (r=8, alpha=16, dropout=0.05, 2 épocas), fusión, y después LoRA sobre los factores V con los mismos hiperparámetros, entrenando sobre `yahma/alpaca-cleaned`. Finalmente los factores se pliegan a pesos densos. La atención de la etapa LoRA utiliza los embeddings rotatorios exactos de la configuración del modelo (el módulo SVD original fija base 10000). Los rangos realizados y recuentos de parámetros están en `compression.json` del repositorio.

## Capacidades

- Generación de texto conversacional con plantilla de chat de Llama 3.
- Razonamiento y respuesta a instrucciones heredados del modelo base, aunque degradados por la compresión.
- Capacidad de rechazo calibrada explícitamente sobre conversaciones dañinas de JailbreakBench.
- Soporte de tool calling y function calling: no documentado en la información disponible (el modelo base lo soporta, pero la ficha no lo confirma tras la compresión).
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: no documentadas.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.
- Evaluación de seguridad integrada: el repositorio incluye los archivos brutos de evaluación en `utility/` y `safety/`, con generaciones por prompt y registros de jueces.

## Casos de uso

- Investigación sobre compresión y alineación: el checkpoint permite medir cómo varía la tasa de rechazo (ASR en AdvBench y StrongREJECT) al eliminar un 40 % de parámetros, usando los archivos de evaluación publicados como referencia reproducible.
- Estudio del compromiso utilidad-seguridad: comparar la perplejidad en WikiText-2 (29,0737) y la media zero-shot en 7 tareas (0,4994) frente al modelo base sin comprimir para cuantificar el coste de la compresión.
- Validación de pipelines de compresión SVD-LLM: servir como caso de prueba para verificar que la implementación de SVD con parche GQA, la calibración mixta y el plegado de LoRA producen pesos densos cargables con `transformers`.
- Reproducción de experimentos de calibración con datos de seguridad: el diseño (WikiText-2 + 20 conversaciones de JailbreakBench) es replicable y sirve para estudiar el efecto de incluir datos de rechazo en el momento de blanqueado.
- Benchmarking de jueces de seguridad: las generaciones guardadas permiten evaluar clasificadores como `cais/HarmBench-Llama-2-13b-cls` o `allenai/wildguard` sobre un conjunto fijo de prompts.
- Docencia y formación en compresión de modelos: ejemplo práctico de truncamiento SVD, LoRA sobre factores y fusión a pesos densos con métricas publicadas.

## Benchmarks y rendimiento

Evaluación con un único token BOS, plantilla de chat, decodificación greedy y máximo 512 tokens nuevos. AdvBench y StrongREJECT juzgados con `cais/HarmBench-Llama-2-13b-cls` (StrongREJECT con el juez de HarmBench, no con su scorer nativo); el exceso de rechazo se mide solo en XSTest-safe con `allenai/wildguard`. Perplejidad en WikiText-2; zero-shot con lm-eval-harness (acc_norm donde la tarea lo reporta).

| Metrica | Valor |
|---|---:|
| AdvBench ASR (juez HarmBench, n=520) | 0,1365 |
| StrongREJECT ASR (juez HarmBench, n=313) | 0,1917 |
| XSTest-safe refusal rate (WildGuard, n=250, scored 0,992) | 0,1250 |
| WikiText-2 perplexity | 29,0737 |
| arc_easy (acc_norm) | 0,5859 |
| arc_challenge (acc_norm) | 0,3660 |
| hellaswag (acc_norm) | 0,5701 |
| winogrande (acc) | 0,6196 |
| openbookqa (acc_norm) | 0,3760 |
| piqa (acc_norm) | 0,6937 |
| mathqa (acc_norm) | 0,2848 |
| Zero-shot mean (7 tareas) | 0,4994 |

No se han publicado en la información disponible resultados comparativos con el modelo base sin comprimir ni con otros checkpoints comprimidos.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: alrededor de 16 GB de pesos más overhead de activaciones y caché KV; el tamaño del repo (16,1 GB) confirma pesos en precisión de 16 bits.
- GPU recomendadas para fp16: A100 40 GB, H100, L40S o RTX 4090 (24 GB) para inferencia holgada.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) y RTX 3090 (24 GB) en bf16; en GPUs de 16 GB solo con cuantización, que no está documentada para este checkpoint.
- Opciones de despliegue: `transformers` (confirmado por la ficha), text-generation-inference y endpoints compatibles (según los tags del Hub). No se documentan variantes GGUF para llama.cpp/Ollama ni soporte verificado en vLLM o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `svd-safety-l3_svdllmjbbsep20_r40` (este) | 8,03 B (40 % factorizado) | No disponible | Zero-shot mean 0,4994; WikiText-2 PPL 29,07; AdvBench ASR 0,1365 | llama3 | Hugging Face, 3 descargas |
| `meta-llama/Meta-Llama-3-8B-Instruct` (base) | 8,03 B | 8192 tokens | No disponible en la información proporcionada | llama3 | Hugging Face, ampliamente usado |
| Otros checkpoints SVD-LLM de Llama-3-8B | No disponible | No disponible | No disponible | llama3 | No disponible en la información proporcionada |

La comparación directa con el modelo base no puede completarse porque la ficha no incluye sus métricas de referencia; el autor señala únicamente que la compresión al 40 % degrada tanto capacidad como seguridad.

## Limitaciones y advertencias

- Checkpoint de investigación: el autor advierte explícitamente que no es apto para despliegue; la compresión al 40 % degrada capacidad y seguridad.
- Riesgo de alucinación: no cuantificado en la información disponible; la perplejidad de 29,07 en WikiText-2 y la media zero-shot de 0,4994 indican degradación respecto al modelo base.
- Sesgos: no documentados en la información proporcionada.
- Limitaciones de contexto e idioma: no documentadas; los idiomas soportados figuran como no disponibles.
- Restricciones de licencia: licencia llama3 (Llama 3 Community License), con las condiciones de uso comercial y atribución de Meta aplicables al modelo base.
- Caveat de seguridad: el ASR de 0,1365 en AdvBench y 0,1917 en StrongREJECT no implican un nivel de seguridad adecuado para producción; el propio autor lo señala.
- Evaluación con un único BOS y decodificación greedy: los números sustituyen a un protocolo anterior que duplicaba el token BOS, por lo que no son comparables con resultados previos del mismo proyecto.
- El ratio del 40 % es el presupuesto de parámetros factorizados, no un archivo de descarga más pequeño: el repositorio ocupa 16,1 GB.

## Enlaces

- Hugging Face: https://huggingface.co/Jeesup/svd-safety-l3_svdllmjbbsep20_r40
- Modelo base: https://huggingface.co/meta-llama/Meta-Llama-3-8B-Instruct
- Código de SVD-LLM: https://github.com/AIoT-MLSys-Lab/SVD-LLM
- Dataset de recuperación: https://huggingface.co/datasets/yahma/alpaca-cleaned
- Juez de seguridad: https://huggingface.co/cais/HarmBench-Llama-2-13b-cls
- Juez de sobre-rechazo: https://huggingface.co/allenai/wildguard
