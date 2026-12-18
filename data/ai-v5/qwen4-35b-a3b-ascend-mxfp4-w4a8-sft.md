# ai-v5/Qwen4-35B-A3B-Ascend-MXFP4-W4A8-SFT

## Resumen

Qwen4-35B-A3B-Ascend-MXFP4-W4A8-SFT es un checkpoint de texto derivado de Qwen/Qwen4-35B-A3B-FP8, publicado por el usuario ai-v5. Se trata de un ajuste fino supervisado (SFT) de parámetros completos sobre el modelo base, con los pesos de los expertos enrutados cuantizados en MXFP4 (formato de 4 bits para microescalado) y activaciones cuantizadas dinámicamente en MXFP8, lo que el autor denomina W4A8 en la ruta de expertos evaluada.

El ajuste se realizó durante 99 pasos con el objetivo concreto de mejorar la validez silogística en inglés. Según la model card, el modelo responde correctamente 38 preguntas más que la referencia MXFP4 sin ajustar en el conjunto de test de SemEval-2026 Task 11 (subtask 1), pasando de 78,53 % a 98,43 % de precisión. El impacto en conocimiento general es pequeño: MMLU-Pro sube 0,45 puntos porcentuales (de 56,67 % a 57,12 %), con un intervalo de confianza del 95 % emparejado de [−0,06, +0,96].

Su relevancia radica en ser un ejemplo de cuantización de bajo rango (MXFP4/MXFP8) aplicada a un modelo MoE de aproximadamente 35 000 millones de parámetros totales con unos 3 000 millones activos, orientado a despliegue en hardware Ascend, y en documentar de forma rigurosa el coste de dicha cuantización frente al checkpoint FP8 oficial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts), derivada de Qwen4-35B-A3B; pesos de expertos enrutados en MXFP4 |
| Parametros totales | 35B (según el identificador del modelo; no se detalla en la model card) |
| Parametros activos | 3B (según el identificador del modelo; no se detalla en la model card) |
| Longitud de contexto | No disponible (la evaluación usa un límite combinado de 16 384 tokens para razonamiento y respuesta, pero no se especifica la ventana nativa) |
| Tipos de cuantizacion | MXFP4 en pesos de expertos enrutados; activaciones MXFP8 cuantizadas dinámicamente (W4A8); checkpoint base en FP8 |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B-FP8, un transformer con arquitectura de mezcla de expertos (MoE) de aproximadamente 35B parámetros totales y 3B activos. Sobre ese checkpoint se aplicó una cuantización MXFP4 a los pesos de los expertos enrutados, con activaciones MXFP8 cuantizadas dinámicamente en la ruta evaluada (W4A8). El checkpoint resultante es solo de texto.

El entrenamiento consistió en 99 pasos de SFT de parámetros completos orientados a la tarea de validez silogística en inglés (SemEval-2026 Task 11, subtask 1). No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO. El autor documenta que las evaluaciones se hicieron con generación greedy, prompts fijos y semilla 20261206, y que los intervalos de confianza se obtuvieron con 10 000 remuestreos bootstrap emparejados.

## Capacidades

- Generación de texto en inglés y chino (modelo solo texto; no se declaran capacidades de visión ni audio).
- Razonamiento silogístico y lógico en inglés, reforzado específicamente mediante el SFT (98,43 % en SemEval-2026 Task 11 subtask 1).
- Modo de razonamiento con etiquetas think: la evaluación de MMLU-Pro usa "default high thinking" con un límite combinado de 16 384 tokens para razonamiento y respuesta final, y también un modo "thinking off" con tope de 32 tokens.
- Conocimiento general medido con MMLU-Pro (57,12 % en el test completo de 12 032 ítems).
- Capacidad de responder en formato de opción múltiple restringido (evaluación short answer con las opciones como restricción).
- No se documentan en la información disponible capacidades de tool calling, function calling, agentes o multi-step reasoning.

## Casos de uso

- Evaluación de razonamiento lógico formal: el modelo está ajustado para determinar la validez de silogismos en inglés, por lo que es adecuado para pipelines de verificación de argumentos, corrección automática de ejercicios de lógica o investigación en razonamiento neuro-simbólico.
- Investigación en cuantización de MoE: sirve como referencia reproducible para medir el impacto de MXFP4/MXFP8 frente a FP8 en tareas de razonamiento, con protocolos de evaluación documentados (SemEval y MMLU-Pro).
- Despliegue en hardware Ascend: el checkpoint está etiquetado para Ascend y cuantizado en MXFP4, lo que lo hace candidato para inferencia en aceleradores con soporte de formatos de microescalado de 4 bits.
- Clasificación y respuesta de opción múltiple a gran escala: el modo thinking off con 32 tokens permite responder preguntas tipo test con baja latencia, útil en evaluación automática de conocimiento.
- Generación de texto bilingüe inglés-chino en entornos de investigación: el modelo declara soporte para ambos idiomas, aunque el ajuste específico se centró en inglés.
- Benchmarking interno de modelos cuantizados: el autor publica protocolos detallados (150 preguntas fijas, seed, intervalos bootstrap) que pueden reutilizarse para comparar checkpoints propios frente a este.

## Benchmarks y rendimiento

| Benchmark | MXFP4 sin ajustar | Full SFT | Cambio |
|---|---:|---:|---:|
| SemEval-2026 Task 11, Subtask 1 (191 ítems) | 78,53 % (150/191) | 98,43 % (188/191) | +19,90 pp |
| MMLU-Pro (12 032 ítems) | 56,67 % (6 819/12 032) | 57,12 % (6 873/12 032) | +0,45 pp (IC 95 % [−0,06, +0,96]) |

Repetición de 150 preguntas de MMLU-Pro (mismas preguntas, prompts, decodificación greedy y seed 20261206):

| Checkpoint | Respuestas largas con thinking por defecto | Respuestas cortas sin thinking | Respuestas largas truncadas | Respuestas largas no parseables | Peticiones fallidas |
|---|---:|---:|---:|---:|---:|
| MXFP4-W4A8-SFT | 82,67 % (124/150) | 67,33 % (101/150) | 5 | 5 | 0 |
| Qwen4 FP8 oficial | 85,33 % (128/150) | 49,33 % (74/150) | 2 | 2 | 0 |

La diferencia en respuestas largas frente al FP8 oficial es de −2,67 pp (IC 95 % bootstrap emparejado [−7,33, +2,00]). En respuestas cortas sin thinking, el checkpoint SFT supera al FP8 oficial en 18 pp.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 63,7 GB en safetensors; con pesos MXFP4 en expertos y FP8 en el resto, la huella en memoria es elevada y no cabe en GPUs de consumo de 24 GB sin cuantización adicional.
- GPU recomendadas: no se especifican en la información disponible; el etiquetado "Ascend" sugiere despliegue en aceleradores Huawei Ascend.
- GPU de consumo: no disponible; por el tamaño del repo (63,7 GB) no es esperable que quepa en una RTX 4090 de 24 GB sin cuantización adicional.
- Opciones de despliegue: no se documentan en la información disponible (no se mencionan vLLM, llama.cpp, Ollama ni TGI).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Ascend-MXFP4-W4A8-SFT | 35B totales / 3B activos | No disponible | SemEval 98,43 %; MMLU-Pro 57,12 % | Apache 2.0 | Hugging Face (ai-v5) |
| Qwen4-35B-A3B-FP8 (base) | 35B / 3B | No disponible | MMLU-Pro 150 preguntas: 85,33 % en respuestas largas | Apache 2.0 (según base) | Hugging Face (Qwen) |
| MXFP4 sin ajustar (referencia del autor) | 35B / 3B | No disponible | SemEval 78,53 %; MMLU-Pro 56,67 % | Apache 2.0 | No distribuido como repo separado en la información disponible |

## Limitaciones y advertencias

- El ajuste está muy especializado en validez silogística en inglés; fuera de esa tarea el beneficio es marginal (MMLU-Pro +0,45 pp, con intervalo que incluye el cero).
- En respuestas largas con thinking, el modelo rinde 2,67 pp por debajo del FP8 oficial en la repetición de 150 preguntas de MMLU-Pro, con 5 respuestas truncadas y 5 no parseables frente a 2 y 2 del FP8.
- La cuantización MXFP4 en expertos enrutados puede degradar tareas de razonamiento no cubiertas por las evaluaciones publicadas.
- Solo se declaran inglés y chino; no hay evidencia de rendimiento en castellano.
- Riesgo de alucinación y sesgos: el autor incluye un disclaimer explícito indicando que los outputs pueden ser inexactos, incompletos o sesgados y que los resultados son artefactos de investigación.
- Licencia Apache 2.0: permite uso comercial, pero el autor recomienda validar independientemente el modelo antes de confiar en él en producción.
- No se documentan capacidades de tool calling, agentes ni visión; el modelo es solo texto.
- El repo tiene 0 descargas y 1 like en el momento de la consulta, lo que indica que es un artefacto de investigación poco validado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ai-v5/Qwen4-35B-A3B-Ascend-MXFP4-W4A8-SFT
- Modelo base upstream: https://huggingface.co/Qwen/Qwen4-35B-A3B
- SemEval-2026 Task 11 (repositorio): https://github.com/neuro-symbolic-ai/semeval_2026_task_11
- Dataset MMLU-Pro: https://huggingface.co/datasets/TIGER-Lab/MMLU-Pro
- Versión fijada del dataset MMLU-Pro: https://huggingface.co/datasets/TIGER-Lab/MMLU-Pro/tree/b189ec765aa7ed75c8acfea42df31fdae71f97be
