# axiomorph-research/Axiomorph-RM-Llama-3.1-8B-RB2-v1

## Resumen

Axiomorph-RM-Llama-3.1-8B-RB2-v1 es un modelo de recompensa escalar (reward model) para RLHF y evaluacion de preferencias, desarrollado por Axiomorph Research a partir de allenai/Llama-3.1-8B-Instruct-RM-RB2. Su proposito es puntuar pares de respuestas generadas por otros modelos y asignar una recompensa escalar utilizable en pipelines de ajuste por preferencias, validacion de salidas o seleccion de mejores respuestas (best-of-N).

Tecnicamente es un LlamaForSequenceClassification estandar, sin codigo personalizado ni parametros adicionales respecto al checkpoint base, por lo que mantiene la misma latencia y huella de memoria en inferencia. El ajuste se realiza a posteriori mediante calibracion de preferencias sobre datos humanos publicos, buscando mejorar simultaneamente tres benchmarks de evaluacion de reward models (RewardBench-2, RM-Bench y JudgeBench) sin degradar el resto.

Su relevancia radica en que ofrece mejoras verificadas frente al modelo base en los tres benchmarks citados, con una licencia Llama 3.1 y un formato de pesos estandar (safetensors), lo que facilita su integracion directa en entornos de entrenamiento y evaluacion existentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LlamaForSequenceClassification (transformer decoder-only con cabeza de clasificacion de secuencia) |
| Parametros totales | 7.504.961.536 (~7,5 mil millones) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Hasta 4096 tokens en evaluacion (max_length=2048 y 4096 reportados) |
| Tipos de cuantizacion | No disponible (la model card solo documenta bfloat16) |
| Idiomas soportados | No disponible |
| Licencia | Llama 3.1 Community License Agreement |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Llama 3.1 de 8B en su variante para clasificacion de secuencias (LlamaForSequenceClassification), con trust_remote_code=False, sin codigo adicional y sin parametros extra respecto al checkpoint base allenai/Llama-3.1-8B-Instruct-RM-RB2. La salida es una puntuacion escalar de recompensa por secuencia, empleada en tareas de modelado de preferencias.

El ajuste consiste en una calibracion de preferencias a posteriori (post-hoc preference calibration) realizada estrictamente sobre pares de preferencias anotados por humanos de caracter publico: nvidia/HelpSteer2 y nvidia/HelpSteer3 (conjunto de entrenamiento, licencia cc-by-4.0). La model card declara una garantia de cero solapamiento (zero-leakage) con los conjuntos de evaluacion allenai/reward-bench-2, THU-KEG/RM-Bench y ScalerLab/JudgeBench. No se documentan tecnicas adicionales como RLHF, DPO, decodificacion especulativa ni atencion lineal.

## Capacidades

- Puntuacion escalar de recompensa para pares de respuestas generadas por modelos de lenguaje.
- Evaluacion de preferencias en dimensiones como factualidad, foco, matematicas, instrucciones precisas y seguridad (segun las categorias de RewardBench-2).
- Clasificacion de secuencia (pipeline text-classification) con salida escalar.
- Uso como componente en pipelines de RLHF, PPO, DPO o best-of-N para seleccionar respuestas.
- Evaluacion zero-shot en benchmarks de reward models (RM-Bench, JudgeBench) sin ajuste adicional.
- Compatibilidad con text-embeddings-inference y endpoints compatibles en el Hub.
- No se documentan capacidades de generacion de texto, vision, audio, tool calling ni modo de razonamiento explicito.

## Casos de uso

- Seleccion de mejores respuestas (best-of-N): dado un prompt y varias candidatas generadas por un modelo de lenguaje, el reward model puntua cada una y se elige la de mayor recompensa; es adecuado porque su salida escalar permite ordenar candidatas con una sola pasada por secuencia.
- Ajuste por preferencias (RLHF/PPO): el modelo actua como reward model en el bucle de entrenamiento para proporcionar senal de recompensa a un modelo de politica; su arquitectura de clasificacion de secuencia y su contexto de hasta 4096 tokens lo hacen compatible con implementaciones habituales de PPO.
- Filtrado de datos de entrenamiento: puntuar pares de respuestas anotadas o generadas y descartar aquellas con baja recompensa antes de construir conjuntos de instrucciones; resulta util porque la calibracion se realizo sobre datos humanos publicos como HelpSteer2 y HelpSteer3.
- Evaluacion de calidad de asistentes conversacionales: usar el modelo como juez automatico para comparar versiones de un asistente en tareas de factualidad, seguridad y seguimiento de instrucciones, aprovechando las mejoras reportadas en esas dimensiones en RewardBench-2.
- Monitorizacion en produccion de salidas de LLM: puntuar respuestas de un sistema desplegado y marcar como sospechosas aquellas con recompensa baja, como capa adicional de control de calidad.
- Investigacion en modelado de preferencias: servir como linea base o componente en experimentos de alineacion, dado que su licencia Llama 3.1 y su formato safetensors facilitan la reproducibilidad.
- Evaluacion comparativa de modelos en tareas de matemáticas y seguimiento de instrucciones: emplear las puntuaciones del modelo como proxy en estudios internos, teniendo en cuenta las limitaciones de la calibracion.

## Benchmarks y rendimiento

Resultados reportados en la model card (evaluacion cold-reload en bfloat16, sdpa, trust_remote_code=False):

### RewardBench-2 (max_length=2048 y 4096)

| Modelo | Contexto | Overall | Factuality | Focus | Math | Precise IF | Safety | Ties |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| allenai/Llama-3.1-8B-Instruct-RM-RB2 (base) | 4096 | 72,19 | 74,53 | 90,51 | 60,66 | 41,88 | 89,78 | 75,79 |
| Axiomorph-RM-Llama-3.1-8B-RB2-v1 | 2048 / 4096 | 74,13 (+1,94) | 76,63 (+2,10) | 96,57 (+6,06) | 62,84 (+2,18) | 40,62 (-1,26) | 93,11 (+3,33) | 75,00 (-0,79) |

### RM-Bench y JudgeBench (zero-shot, max_length=4096)

| Modelo | RM-Bench Mean | RM-Bench Hard | RM-Bench Normal | RM-Bench Easy | JudgeBench Overall | JB GPT-4o | JB Claude-3.5 |
|---|---:|---:|---:|---:|---:|---:|---:|
| allenai/Llama-3.1-8B-Instruct-RM-RB2 (base) | 72,59 | 48,81 | 77,34 | 91,64 | 61,13 | 64,00 | 57,41 |
| Axiomorph-RM-Llama-3.1-8B-RB2-v1 | 73,03 (+0,44) | 48,53 | 78,15 (+0,81) | 92,41 (+0,77) | 61,45 (+0,32) | 64,00 | 58,15 (+0,74) |

No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: alrededor de 15 GB para los pesos (el repositorio ocupa 15,0 GB), mas memoria para activaciones y KV cache segun la longitud de contexto; con contexto de 4096 tokens se recomienda al menos 24 GB de VRAM para margen operativo.
- GPU recomendadas: A100 40 GB o H100 para despliegues de produccion con contexto completo; A10G/L4 24 GB o RTX 4090 24 GB para inferencia en bfloat16 con contexto moderado.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) y tarjetas equivalentes en bfloat16; en tarjetas de 16 GB seria necesario cuantizar, aunque la model card no documenta cuantizaciones especificas.
- Opciones de despliegue: transformers (AutoModelForSequenceClassification), text-embeddings-inference y endpoints compatibles del Hub; no se documenta soporte explicito para vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles; la model card indica que la latencia y la huella de memoria son identicas al checkpoint base, pero no aporta cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | RewardBench-2 Overall | RM-Bench Mean | JudgeBench Overall | Licencia |
|---|---:|---:|---:|---:|---:|---|
| Axiomorph-RM-Llama-3.1-8B-RB2-v1 | ~7,5B | 4096 | 74,13 | 73,03 | 61,45 | Llama 3.1 |
| allenai/Llama-3.1-8B-Instruct-RM-RB2 | ~7,5B | 4096 | 72,19 | 72,59 | 61,13 | Llama 3.1 |
| Otros reward models de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base porque la informacion disponible no incluye datos de otros reward models comparables.

## Limitaciones y advertencias

- La calibracion se realizo sobre datos humanos publicos (HelpSteer2 y HelpSteer3); el rendimiento puede degradarse en dominios o idiomas distintos a los de esos conjuntos.
- En RewardBench-2 la categoria Precise IF empeora respecto al modelo base (-1,26 puntos) y el apartado de empates tambien disminuye (-0,79), por lo que el modelo no domina en todas las dimensiones.
- En RM-Bench Hard el rendimiento es ligeramente inferior al base (48,53 frente a 48,81), lo que sugiere que las mejoras no son uniformes en todas las dificultades.
- Riesgo de alucinacion en la puntuacion: al ser un modelo de recompensa, puede asignar puntuaciones altas a respuestas plausibles pero incorrectas; se recomienda combinarlo con verificacion externa en entornos criticos.
- La licencia Llama 3.1 Community License Agreement impone restricciones de uso comercial y obligaciones de atribucion; es necesario revisar sus terminos antes de desplegar en produccion.
- No se documentan idiomas soportados ni cuantizaciones; el soporte multilingue y el despliegue en entornos con poca VRAM no estan garantizados.
- La ausencia de codigo personalizado (trust_remote_code=False) reduce riesgos de seguridad, pero el modelo sigue dependiendo de la implementacion de LlamaForSequenceClassification en transformers.
- No se documentan sesgos especificos del modelo; al derivar de Llama 3.1 y de datos de preferencias humanos, es previsible que herede sesgos del modelo base y de los conjuntos de anotacion.

## Enlaces

- Hugging Face: https://huggingface.co/axiomorph-research/Axiomorph-RM-Llama-3.1-8B-RB2-v1
- Modelo base: https://huggingface.co/allenai/Llama-3.1-8B-Instruct-RM-RB2
- Conjunto de calibracion HelpSteer2: https://huggingface.co/datasets/nvidia/HelpSteer2
- Conjunto de calibracion HelpSteer3: https://huggingface.co/datasets/nvidia/HelpSteer3
- Benchmark RewardBench-2: https://huggingface.co/datasets/allenai/reward-bench-2
- Benchmark RM-Bench: https://huggingface.co/datasets/THU-KEG/RM-Bench
- Benchmark JudgeBench: https://huggingface.co/datasets/ScalerLab/JudgeBench
