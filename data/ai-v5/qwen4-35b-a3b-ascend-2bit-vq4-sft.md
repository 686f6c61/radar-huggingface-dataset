# ai-v5/Qwen4-35B-A3B-Ascend-2bit-VQ4-SFT

## Resumen

Qwen4-35B-A3B-Ascend-2bit-VQ4-SFT es un checkpoint de generacion de texto derivado de la familia Qwen4-35B-A3B, publicado por el usuario ai-v5. Se trata de un ajuste fino supervisado (SFT) de 64 pasos y parametros completos sobre el modelo cuantizado ai-v5/Qwen4-35B-A3B-Ascend-2bit-VQ4-W2A8, que a su vez parte del Qwen4-35B-A3B de Qwen. El modelo mantiene el formato de expertos enrutados cuantizado a 2,356 bits de media (VQ4) y un esquema de inferencia W2A8 con activaciones MXFP8 en la rama VQ4 W2 de los expertos enrutados.

El objetivo de este checkpoint es mejorar el rendimiento en tareas de razonamiento logico (concretamente la tarea SemEval-2026 Task 11, subtask 1, de validez silogistica en ingles) sin degradar de forma significativa el rendimiento general en MMLU-Pro. Segun la model card, el ajuste eleva la precision en SemEval del 78,53 % al 95,81 % (+17,28 puntos porcentuales) mientras que MMLU-Pro pasa del 52,78 % al 52,57 % (-0,22 pp, con intervalo de confianza pareado del 95 % de [-0,70, +0,27]).

Es relevante ahora porque documenta de forma transparente el compromiso entre especializacion mediante SFT y rendimiento general en un modelo cuantizado a muy baja precision (2,356 bits por peso en expertos enrutados), un regimen cada vez mas comun para despliegue en hardware Ascend y aceleradores con memoria limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), segun la nomenclatura 35B-A3B del modelo base; detalles internos no disponibles |
| Parametros totales | 35B (segun el identificador del modelo base Qwen4-35B-A3B) |
| Parametros activos | 3B (segun el identificador A3B) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | VQ4 (2,356 bits por peso en expertos enrutados); esquema W2A8 con activaciones MXFP8 en la rama VQ4 W2; BF16 en el resto de ramas de expertos |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer de tipo mezcla de expertos (MoE) con 35B parametros totales y 3B activos, heredado del Qwen4-35B-A3B. La particularidad de esta variante es la cuantizacion vectorial de 4 niveles (VQ4) aplicada a los expertos enrutados, con un promedio de 2,356 bits por peso. En la ruta de inferencia evaluada, la rama W2 de los expertos enrutados lee pesos VQ4 empaquetados y usa activaciones MXFP8 (esquema W2A8), mientras que el resto de ramas de expertos opera en BF16 para la multiplicacion de matrices.

El entrenamiento consiste en 64 pasos de ajuste fino supervisado (SFT) de parametros completos sobre el checkpoint VQ4-PTQ (ai-v5/Qwen4-35B-A3B-Ascend-2bit-VQ4-W2A8), con un calentamiento de 8 pasos y una tasa de aprendizaje de 3e-6 para los parametros no expertos. La model card no detalla la composicion del dataset de SFT, el numero de tokens de entrenamiento ni si se emplearon tecnicas de RLHF o DPO. El modelo conserva la capacidad de "thinking" (etiquetas think) del modelo base, segun se desprende de los protocolos de evaluacion descritos (modo de pensamiento alto por defecto y modo sin pensamiento).

## Capacidades

- Generacion de texto en ingles y chino.
- Razonamiento logico y silogistico: el ajuste SFT se orienta especificamente a la tarea SemEval-2026 Task 11 (validez silogistica en ingles), donde alcanza el 95,81 % de precision.
- Modo de razonamiento extendido (etiquetas think) con un limite combinado de 16.384 tokens para razonamiento y respuesta final en los protocolos de evaluacion.
- Modo sin pensamiento para respuestas cortas y restringidas (hasta 32 tokens en el protocolo de evaluacion).
- Razonamiento de conocimiento general medido en MMLU-Pro (52,57 % en el test completo de 12.032 items).
- Capacidades de tool calling, function calling y agentes: no disponibles en la informacion proporcionada.
- Capacidades multimodales (vision, audio): no disponibles; el checkpoint se describe como "text-only".
- Capacidades multilingues mas alla de en y zh: no disponibles.

## Casos de uso

- Evaluacion de razonamiento logico formal: el modelo puede utilizarse para resolver problemas de validez silogistica y deduccion en ingles, ambito en el que el SFT reporta una mejora de +17,28 pp frente al checkpoint cuantizado sin ajustar. Es adecuado por su especializacion demostrada en SemEval-2026 Task 11.
- Investigacion en cuantizacion de bajo bit: sirve como referencia para estudiar el impacto de VQ4 a 2,356 bits por peso en expertos enrutados y del esquema W2A8 con activaciones MXFP8, comparando contra el checkpoint PTQ y el modelo oficial FP8.
- Despliegue en hardware Ascend con memoria restringida: el formato de 2,356 bits en expertos enrutados reduce la huella de pesos respecto a BF16 o FP8, lo que lo hace adecuado para entornos con VRAM limitada donde el modelo base de 35B no cabria en precision completa.
- Generacion de texto bilingue en ingles y chino: para tareas de redaccion, resumen o respuesta a preguntas en esos dos idiomas, aprovechando el soporte declarado de en y zh.
- Razonamiento con presupuesto de tokens controlado: el modo sin pensamiento con limite de 32 tokens permite usarlo en escenarios de baja latencia donde se requiere una respuesta corta y restringida a opciones.
- Banco de pruebas para evaluacion reproducible: la model card documenta protocolos fijados (semilla 20261206, prompts y decodificacion greedy, dataset MMLU-Pro con SHA-256 fijado), lo que facilita reproducir comparativas entre checkpoints cuantizados.

## Benchmarks y rendimiento

Resultados publicados en la model card (test completo):

| Benchmark | VQ4-PTQ | Full SFT (este modelo) | Cambio |
|---|---:|---:|---:|
| SemEval-2026 Task 11, Subtask 1 | 78,53 % (150/191) | 95,81 % (183/191) | +17,28 pp |
| MMLU-Pro | 52,78 % (6.351/12.032) | 52,57 % (6.325/12.032) | -0,22 pp (IC 95 % pareado [-0,70, +0,27]) |

Repeticion de 150 preguntas de MMLU-Pro (mismos prompts, decodificacion greedy, semilla 20261206):

| Checkpoint | Respuestas largas con pensamiento por defecto | Respuestas cortas sin pensamiento | Respuestas largas truncadas | Respuestas largas no parseables | Peticiones largas fallidas |
|---|---:|---:|---:|---:|---:|
| 2bit-VQ4-W2A8-SFT | 76,67 % (115/150) | 58,00 % (87/150) | 15 | 15 | 0 |
| 2bit-VQ4-W2A8 | 74,00 % (111/150) | 51,33 % (77/150) | 17 | 17 | 0 |
| Qwen4 FP8 oficial | 85,33 % (128/150) | 49,33 % (74/150) | 2 | 2 | 0 |

Diferencias en la repeticion de 150 preguntas: -8,67 pp en respuestas largas frente al checkpoint FP8 oficial (IC 95 % pareado bootstrap [-14,67, -2,67]); +2,67 pp frente al checkpoint sin ajustar en el mismo formato (IC 95 % [-2,00, +7,33]), con 9 respuestas corregidas y 5 degradadas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El repositorio ocupa 56,1 GB en disco; con 35B parametros totales y expertos enrutados a 2,356 bits, la huella de pesos es sustancialmente menor que en BF16, pero no se proporciona una cifra de VRAM de inferencia.
- GPU recomendadas: no disponibles en la informacion proporcionada. El nombre del modelo indica soporte para Ascend ("Ascend-2bit-VQ4"), pero no se detallan modelos concretos de acelerador.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no disponibles. El esquema W2A8 con activaciones MXFP8 y pesos VQ4 empaquetados requiere soporte especifico de kernel que no se documenta en la informacion proporcionada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SemEval-2026 Task 11 | MMLU-Pro (150 preguntas, respuesta larga) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-Ascend-2bit-VQ4-SFT (este) | 35B totales / 3B activos | No disponible | 95,81 % | 76,67 % | apache-2.0 | Hugging Face |
| Qwen4-35B-A3B-Ascend-2bit-VQ4-W2A8 (base PTQ) | 35B totales / 3B activos | No disponible | 78,53 % | 74,00 % | apache-2.0 (segun el repo base, no verificado en la informacion) | Hugging Face |
| Qwen4 FP8 oficial | 35B totales / 3B activos | No disponible | No disponible | 85,33 % | No disponible | Hugging Face (Qwen/Qwen4-35B-A3B) |

La comparativa se limita a los tres checkpoints mencionados en la model card; no se dispone de datos de otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo es un artefacto de investigacion: la propia model card advierte de que las salidas pueden ser inexactas, incompletas o sesgadas y recomienda validar independientemente antes de confiar en ellas.
- Rendimiento general inferior al checkpoint FP8 oficial: en la repeticion de 150 preguntas de MMLU-Pro, las respuestas largas caen 8,67 pp respecto a Qwen4 FP8 (76,67 % frente a 85,33 %), con 15 respuestas truncadas y 15 no parseables frente a 2 en el FP8.
- Mayor tasa de truncamiento y respuestas no parseables en modo de pensamiento alto: 15 de 150 respuestas largas quedaron truncadas o no parseables, lo que puede afectar a aplicaciones en produccion que dependan de respuestas completas.
- Especializacion estrecha: la mejora de +17,28 pp se concentra en SemEval-2026 Task 11 (ingles); no hay evidencia en la model card de mejoras en otras tareas.
- Cobertura linguistica limitada a ingles y chino; no se declara soporte para espanol ni otros idiomas.
- La cuantizacion VQ4 a 2,356 bits y el esquema W2A8 con activaciones MXFP8 requieren kernels y rutas de inferencia especificas; el comportamiento fuera de la ruta evaluada (BF16 en el resto de ramas) no esta documentado.
- No se detalla la composicion del dataset de SFT ni el numero de tokens de entrenamiento, lo que limita el analisis de posibles sesgos introducidos por el ajuste.
- Licencia apache-2.0: permite uso comercial y redistribucion, pero la model card remite a "las licencias de modelo aplicables"; debe verificarse la licencia del modelo base y de los datos utilizados en el SFT.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta; se trata de un checkpoint poco validado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ai-v5/Qwen4-35B-A3B-Ascend-2bit-VQ4-SFT
- Modelo base (PTQ): https://huggingface.co/ai-v5/Qwen4-35B-A3B-Ascend-2bit-VQ4-W2A8
- Upstream Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- SemEval-2026 Task 11: https://github.com/neuro-symbolic-ai/semeval_2026_task_11
- Dataset MMLU-Pro: https://huggingface.co/datasets/TIGER-Lab/MMLU-Pro
- Dataset MMLU-Pro fijado (version con hash): https://huggingface.co/datasets/TIGER-Lab/MMLU-Pro/tree/b189ec765aa7ed75c8acfea42df31fdae71f97be
