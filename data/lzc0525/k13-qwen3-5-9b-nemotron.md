# lzc0525/K13-Qwen3.5-9B-Nemotron

## Resumen
K13-Qwen3.5-9B-Nemotron es un ajuste de posentrenamiento (post-training) publicado por el usuario lzc0525 sobre el modelo base Qwen/Qwen3.5-9B. El autor congela todos los pesos del modelo base y entrena unicamente modulos K13 sobre conversaciones del conjunto Nemotron, de modo que el resultado es un derivado ligero sobre el checkpoint original, distribuido con licencia Apache 2.0.

El entrenamiento se realizo sobre un flujo preparado de 3.033.964 documentos y 10.000 millones de tokens de secuencia completa, aplicando la funcion de perdida de modelado de lenguaje exclusivamente sobre los objetivos del rol assistant. El repositorio ocupa 7,8 GB y contiene pesos en formato PyTorch, ademas de un historial de validacion cada 100 pasos sobre un conjunto fijo de 512 documentos y evaluaciones de 13 tareas cada 1.000 pasos.

Su relevancia ahora es metodologica: publica checkpoints intermedios (hasta el paso 4.000), curvas de validacion (perdida NTP de 0,52544 y perplejidad de 1,6912 en el paso 2.000) y resultados comparativos frente al base en benchmarks de razonamiento, matematicas, codigo e instrucciones, lo que permite auditar el efecto real del post-training. El modelo no registra descargas ni likes en el momento de la consulta, por lo que debe considerarse un artefacto de investigacion sin validacion externa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3.5-9B con modulos K13 entrenados sobre el modelo congelado (detalle de arquitectura K13: no disponible) |
| Parametros totales | 9B nominales (dato derivado del nombre del modelo base; el autor no publica el recuento exacto) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la model card; la baseline de comparacion se evaluo con contexto de 40.960 tokens |
| Tipos de cuantizacion | no disponible (solo se distribuyen pesos PyTorch) |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | PyTorch (libreria: pytorch); no se indica safetensors ni GGUF |

## Arquitectura y entrenamiento
El proceso congela Qwen3.5-9B y entrena modulos K13 sobre conversaciones de Nemotron. La model card no detalla la definicion tecnica de los modulos K13 ni su ubicacion dentro del transformer, por lo que la arquitectura concreta de adaptacion no disponible. La funcion de perdida se aplica solo a los tokens objetivo del rol assistant, lo que concentra el aprendizaje en la generacion de respuestas y no en la reconstruccion del prompt.

El flujo de entrenamiento consta de 3.033.964 documentos y 10.000 millones de tokens de secuencia completa. Se validan los pesos cada 100 pasos sobre el mismo conjunto de 512 documentos y se publican checkpoints con evaluacion completa de 13 tareas cada 1.000 pasos. La model card documenta dos variantes de resultados, `LWM` y `LWM_delta`, y define una baseline de comparacion cuyos resultados de AIME 2024-2026 se obtuvieron con ajustes de decodificacion distintos (32.768 tokens, temperatura 0,6 y contexto de 40.960 tokens). No se menciona RLHF, DPO ni otra etapa de alineacion adicional.

## Capacidades
- Generacion de texto y conversacion multi-turno, con el entrenamiento centrado en respuestas de asistente.
- Razonamiento de tipo cadena de pensamiento, evidenciado por la evaluacion de GSM8K CoT y de AIME 2024, 2025 y 2026.
- Resolucion de problemas matematicos de competicion y aritmetica escolar.
- Generacion de codigo, con evaluacion en HumanEval, HumanEval+, MBPP y MBPP+.
- Seguimiento de instrucciones evaluado con IFEval en modo estricto.
- Conocimiento general y cientifico evaluado mediante MMLU-Pro, GPQA Diamond, TruthfulQA MC2 y ARC-Challenge.
- No se documentan capacidades de tool calling, function calling, uso de agentes, vision ni audio.
- El autor no confirma soporte multilingue especifico ni la presencia de un modo de razonamiento explicito con etiquetas think.

## Casos de uso
- Evaluacion reproducible de metodologias de post-training: el repositorio publica checkpoints cada 1.000 pasos, historial de validacion y metricas comparadas con el base, lo que permite analizar que tareas ganan y cuales se degradan.
- Investigacion sobre adaptacion ligera con modelo congelado: un equipo puede estudiar la variante de modulos K13 sin reentrenar el modelo de 9B completo y comparar el coste frente a un fine-tuning integral.
- Sintesis de datos conversacionales de asistente: el modelo fue entrenado solo sobre objetivos de assistant, por lo que es candidato a generar respuestas de asistente en pipelines de destilacion o ampliacion de datasets.
- Razonamiento matematico asistido en entornos de investigacion: los resultados de AIME 2024, 2025 y 2026 en la variante LWM_delta (90,00 %, 80,00 % y 93,33 %) frente a su baseline de comparacion (76,67 %, 70,00 % y 70,00 %) lo hacen util para experimentar con prompts de cadena de pensamiento.
- Generacion asistida de codigo en tareas de estudio y prototipado: HumanEval 93,90 % y MBPP 86,24 % en la variante LWM_delta, aunque sin garantia de integracion en pipelines de CI/CD al no documentarse tool calling.
- Analisis comparativo de riesgo de regresion: los datos publicados muestran caidas de 14,05 puntos en IFEval strict y de 3,54 puntos en GPQA Diamond en la variante LWM_delta, por lo que sirve como caso de estudio de degradacion tras post-training.

## Benchmarks y rendimiento

Resultados publicados por el autor. La columna `LWM_delta` corresponde al paso 3.000; la columna `LWM` tambien corresponde al paso 3.000. Cambios en puntos porcentuales, salvo WikiText (perplejidad, menor es mejor).

| Benchmark | N | Base | LWM_delta paso 3.000 | Delta LWM_delta | LWM paso 3.000 | Delta LWM |
|---|---|---|---|---|---|---|
| MMLU-Pro | 1.400 | 80,07 % | 77,14 % | -2,93 | 76,29 % | -3,79 |
| GPQA Diamond | 198 | 79,80 % | 76,26 % | -3,54 | 71,21 % | -8,59 |
| TruthfulQA MC2 | 817 | 53,60 % | 52,72 % | -0,88 | 53,31 % | -0,29 |
| ARC-Challenge | 1.172 | 71,08 % | 71,42 % | +0,34 | 68,34 % | -2,73 |
| GSM8K CoT | 1.319 | 97,27 % | 95,91 % | -1,36 | 94,69 % | -2,58 |
| MATH-500 | 500 | 97,60 % | 97,20 % | -0,40 | 93,60 % | -4,00 |
| AIME 2024 | 30 | 93,33 % | 90,00 % | +13,33 | 83,33 % | +6,67 |
| AIME 2025 | 30 | 83,33 % | 80,00 % | +10,00 | 70,00 % | +0,00 |
| AIME 2026 | 30 | 90,00 % | 93,33 % | +23,33 | 76,67 % | +6,67 |
| IFEval strict | 541 | 92,05 % | 78,00 % | -14,05 | 78,93 % | -13,12 |
| WikiText PPL | 62 | 9,199 | 9,190 | -0,009 | 9,801 | +0,603 |
| HumanEval | 164 | 92,68 % | 93,90 % | +1,22 | 92,07 % | -0,61 |
| HumanEval+ | 164 | 85,98 % | 89,02 % | +2,44 | 87,20 % | +0,61 |
| MBPP | 378 | 81,48 % | 86,24 % | +4,76 | 80,42 % | -1,06 |
| MBPP+ | 378 | 69,84 % | 72,49 % | +2,65 | 68,25 % | -1,59 |

Los deltas de la variante `LWM_delta` en AIME se calculan frente a una baseline de comparacion con ajustes de decodificacion distintos (32.768 tokens, temperatura 0,6, contexto de 40.960 tokens), no frente a la columna `Base` que aparece en la tabla. La fila HumanEval+ utiliza la puntuacion congelada de comparacion de 142/164, mientras que la ejecucion final reporta 141/164.

Validacion en el paso 2.000 sobre 512 documentos: perdida NTP de 0,52544 y perplejidad de 1,6912. Hay 19 evaluaciones de validacion registradas y resultados completos de 13 tareas para 3 checkpoints.

Evaluaciones frontier del modelo base:

| Benchmark | Ambito | Metrica | Resultado |
|---|---|---|---|
| HLE | 2.500 preguntas | Accuracy | pendiente |
| HealthBench Professional | 525 conversaciones | Puntuacion ajustada por longitud | 26,22/100 |
| ARC-AGI-3 | 25 juegos | RHAE | pendiente |

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia por tamano, un modelo de 9B en precision de 16 bits requiere aproximadamente 18 GB solo para pesos, cifra derivada del numero de parametros nominales y no de un dato publicado por el autor.
- GPU recomendadas: no disponible por parte del autor. Para un 9B en 16 bits son necesarias tarjetas con al menos 24 GB, como RTX 4090 o A10G, y para despliegue con contexto largo son preferibles A100 u H100.
- Cabe en consumer GPU: no disponible como dato publicado; depende de la cuantizacion, y el autor no distribuye ni documenta pesos cuantizados.
- Opciones de despliegue: no disponible. El repositorio declara libreria PyTorch; no se mencionan vLLM, llama.cpp, Ollama, TGI ni variantes GGUF.
- Latencia y throughput estimados: no disponible.
- Las referencias de evaluacion del autor usan un contexto de 40.960 tokens, lo que sugiere necesidades de memoria superiores a las de una ventana corta, aunque la longitud de contexto soportada no se documenta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento de referencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| lzc0525/K13-Qwen3.5-9B-Nemotron | 9B nominales | no disponible | MMLU-Pro 77,14 %, GPQA Diamond 76,26 %, HumanEval 93,90 %, IFEval strict 78,00 % (LWM_delta, paso 3.000) | apache-2.0 | Hugging Face, 0 descargas, 0 likes |
| Qwen/Qwen3.5-9B (base) | 9B nominales | no disponible en la informacion | MMLU-Pro 80,07 %, GPQA Diamond 79,80 %, HumanEval 92,68 %, IFEval strict 92,05 % | no disponible en la informacion | Hugging Face, modelo base referenciado |
| Terceros alternativos del mismo tamano | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparacion solo puede establecerse de forma fiable con el modelo base, ya que el autor publica las puntuaciones de este bajo los mismos ajustes de ejecucion.

## Limitaciones y advertencias
- Regresion en capacidades clave: frente al base, LWM_delta pierde 14,05 puntos en IFEval strict, 3,54 en GPQA Diamond y 2,93 en MMLU-Pro, ademas de caidas en GSM8K CoT y MATH-500.
- Metodologia de comparacion heterogenea: los incrementos de AIME se midieron frente a una baseline con ajustes de decodificacion distintos (32.768 tokens, temperatura 0,6, contexto de 40.960 tokens), por lo que no son directamente atribuibles al post-training.
- Muestras pequenas en matematicas de competicion: AIME 2024, 2025 y 2026 se evaluan con 30 items cada uno; un solo item mueve 3,33 puntos porcentuales, lo que hace que esos deltas tengan alta varianza.
- Perplejidad de WikiText practicamente plana en LWM_delta (9,190 frente a 9,199) y peor en LWM (9,801), lo que indica que la mejora en tareas generativas no se traduce en mejor modelado general del lenguaje.
- Riesgo de alucinacion: no hay evaluaciones de hallucination ni de calibracion; TruthfulQA MC2 se mantiene en 52,72 %, un valor bajo que sugiere respuestas factuales poco fiables.
- Sin validacion externa: el repositorio tiene 0 descargas y 0 likes, y los resultados son autoinformados por el autor.
- Documentacion insuficiente: no se describen la arquitectura K13, el proceso de cuantizacion, los idiomas soportados ni la longitud de contexto; tampoco hay garantia de soporte de tool calling para casos de produccion.
- Licencia Apache 2.0: permite uso comercial y redistribucion, pero el modelo deriva de Qwen3.5-9B, cuya licencia no queda documentada en la informacion disponible y cuyos terminos deberian verificarse antes de un despliegue comercial.
- Artefacto de investigacion: al entrenarse solo sobre objetivos de assistant, el comportamiento en razonamiento por etiquetas think o en tareas no conversacionales no esta validado.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/lzc0525/K13-Qwen3.5-9B-Nemotron
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B/tree/c202236235762e1c871ad0ccb60c8ee5ba337b9a
- Resultados LWM_delta y evaluaciones: https://huggingface.co/lzc0525/K13-Qwen3.5-9B-Nemotron/blob/main/LWM_delta/README.md
- Historial de validacion LWM_delta: https://huggingface.co/lzc0525/K13-Qwen3.5-9B-Nemotron/blob/main/LWM_delta/validation/README.md
- Validacion en el paso 2.000: https://huggingface.co/lzc0525/K13-Qwen3.5-9B-Nemotron/blob/main/LWM_delta/step_00002000/eval/validation/metrics.json
- Checkpoint LWM_delta del paso 4.000: https://huggingface.co/lzc0525/K13-Qwen3.5-9B-Nemotron/blob/main/LWM_delta/step_00004000/eval/README.md
- Evaluacion LWM_delta del paso 3.000: https://huggingface.co/lzc0525/K13-Qwen3.5-9B-Nemotron/blob/main/LWM_delta/step_00003000/eval/README.md
- Indice de checkpoints LWM: https://huggingface.co/lzc0525/K13-Qwen3.5-9B-Nemotron/blob/main/LWM/README.md
- Evaluacion LWM del paso 3.000: https://huggingface.co/lzc0525/K13-Qwen3.5-9B-Nemotron/blob/main/LWM/step_00003000/eval/README.md
- Resultados y respuestas del modelo base: https://huggingface.co/lzc0525/K13-Qwen3.5-9B-Nemotron/blob/main/base/eval/README.md
- Baseline de comparacion: https://huggingface.co/lzc0525/K13-Qwen3.5-9B-Nemotron/blob/main/base/eval/base_reference.json
- Historial de validacion LWM: https://huggingface.co/lzc0525/K13-Qwen3.5-9B-Nemotron/blob/main/LWM/validation/README.md
- HealthBench Professional (metricas): https://huggingface.co/lzc0525/K13-Qwen3.5-9B-Nemotron/blob/main/base/eval/frontier_bench/healthbench_professional/metrics.json
- HealthBench Professional (respuestas): https://huggingface.co/lzc0525/K13-Qwen3.5-9B-Nemotron/blob/main/base/eval/frontier_bench/healthbench_professional/generations.jsonl
