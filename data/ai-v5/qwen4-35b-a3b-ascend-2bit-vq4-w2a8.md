# ai-v5/Qwen4-35B-A3B-Ascend-2bit-VQ4-W2A8

## Resumen

Qwen4-35B-A3B-Ascend-2bit-VQ4-W2A8 es un checkpoint de Qwen4-35B-A3B-FP8 (modelo MoE de 35.000 millones de parametros totales y 3.000 millones activos) sometido a cuantizacion post-entrenamiento (PTQ) en formato VQ4 de 2 bits, publicado por el usuario ai-v5. El objetivo es reducir el peso de los expertos enrutados hasta una media de 2,356 bits por peso (incluyendo metadatos) mediante codebooks VQ4 compartidos, grupos de 32 pesos y codificacion delta de escalas de 3 bits, lo que permite desplegar el modelo en hardware Ascend con un repo de 56,1 GB.

La relevancia de esta ficha radica en que documenta un compromiso agresivo de compresion: en la evaluacion publicada, el checkpoint pierde 11,33 puntos porcentuales en MMLU-Pro con razonamiento largo respecto al FP8 oficial, mientras que en respuestas cortas con el modo de pensamiento desactivado mejora ligeramente (51,33 % frente a 49,33 %). Es, por tanto, la linea base en el mismo formato para el modelo VQ4-SFT que el autor publica como companero.

El checkpoint es solo texto, esta en ingles y chino, se distribuye bajo licencia Apache 2.0 y se presenta como artefacto de investigacion, no como modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) derivada de Qwen4-35B-A3B |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | VQ4 post-entrenamiento (2 bits) con codebooks compartidos, grupos de 32 pesos y codificacion delta de escala de 3 bits; W2A8 en la rama W2 de los expertos enrutados con activaciones MXFP8; resto de ramas en BF16 |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B-FP8, un transformer de tipo mixture of experts con 35.000 millones de parametros totales de los que se activan 3.000 millones por token. La cuantizacion se aplica unicamente a los expertos enrutados: cada grupo de 32 pesos comparte codebooks VQ4 y las escalas se codifican como deltas de 3 bits. El payload mixto de los expertos enrutados promedia 2,356 bits por peso, metadatos incluidos.

En la ruta de inferencia evaluada, la rama W2 de los expertos enrutados opera en W2A8 (pesos VQ4 empaquetados con activaciones MXFP8), mientras que las demas ramas de los expertos se ejecutan en multiplicacion de matrices BF16. No se documentan en la informacion disponible los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO), ni innovaciones adicionales como decodificacion especulativa o atencion lineal. El checkpoint corresponde al estado posterior a la cuantizacion y previo al ajuste supervisado (SFT).

## Capacidades

- Generacion de texto en ingles y chino.
- Razonamiento con modo de pensamiento configurable: el autor evalua tanto "default high thinking" como "thinking off", con un limite combinado de 16.384 tokens para razonamiento y respuesta final.
- Razonamiento simbolico: obtiene 78,53 % (150/191) en el subtask 1 de SemEval-2026 Task 11, una prueba de validez silogistica en ingles.
- Conocimiento general y razonamiento academico: 52,78 % (6.351/12.032) en MMLU-Pro en el protocolo historico.
- Capacidad de seguir restricciones de formato: en la evaluacion de respuestas cortas se limita la salida a las opciones de respuesta disponibles.
- No se documentan capacidades de vision, audio, tool calling ni uso de agentes en la informacion disponible.

## Casos de uso

- Linea base de investigacion en cuantizacion extrema: sirve para medir la degradacion de un MoE de 35B al comprimir los expertos a 2,356 bits por peso, comparando con el FP8 oficial bajo prompts y decodificacion fijos.
- Evaluacion de razonamiento simbolico: el resultado en SemEval-2026 Task 11 (78,53 %) permite usar el modelo como referencia en tareas de silogistica y logica formal en ingles.
- Despliegue con restricciones de memoria en aceleradores Ascend: el formato VQ4 reduce el repo a 56,1 GB, lo que facilita cargar el modelo en entornos donde el FP8 no cabe.
- Clasificacion por puntuacion de siguiente token: el protocolo de MMLU-Pro usado (mayor score de siguiente token entre las opciones) es replicable para tareas de eleccion multiple con opciones cerradas.
- Generacion en modo sin pensamiento para respuestas cortas: con el modo thinking off y un limite de 32 tokens, el modelo mantiene un 51,33 % en MMLU-Pro, adecuado para consultas rapidas de baja latencia.
- Punto de partida para SFT: el autor lo publica como base en el mismo formato que el modelo VQ4-SFT companero, por lo que es el checkpoint de referencia para reproducir ese ajuste.
- Investigacion sobre codebooks VQ4 compartidos: la configuracion de grupos de 32 pesos y escalas delta de 3 bits es un caso practico para estudiar el impacto de la compresion en expertos enrutados.

## Benchmarks y rendimiento

Resultados publicados por el autor:

| Benchmark | PTQ checkpoint |
|---|---:|
| SemEval-2026 Task 11, Subtask 1 | 78,53 % (150/191) |
| MMLU-Pro (protocolo historico, 12.032 items) | 52,78 % (6.351/12.032) |

Repeticion de 150 preguntas de MMLU-Pro (mismas preguntas, prompts, decodificacion greedy y semilla 20261206; intervalos con 10.000 remuestras bootstrap pareadas):

| Checkpoint | Respuestas largas con pensamiento por defecto | Respuestas cortas sin pensamiento | Respuestas largas truncadas | Respuestas largas no parseables | Peticiones largas fallidas |
|---|---:|---:|---:|---:|---:|
| 2bit-VQ4-W2A8 | 74,00 % (111/150) | 51,33 % (77/150) | 17 | 17 | 0 |
| Qwen4 FP8 oficial | 85,33 % (128/150) | 49,33 % (74/150) | 2 | 2 | 0 |

La diferencia en respuestas largas respecto al FP8 oficial es de -11,33 puntos porcentuales, con intervalo de confianza al 95 % de [-17,33, -5,33]. El aumento de truncamientos (17 frente a 2) y de respuestas no parseables (17 frente a 2) explica buena parte de la perdida.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repo ocupa 56,1 GB en disco, lo que da una cota inferior del espacio de pesos en memoria.
- GPU recomendadas: no disponible. El nombre del checkpoint indica orientacion a hardware Ascend, pero no se detallan modelos concretos.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no disponible. El formato VQ4 empaquetado con codebooks y escalas delta no es estandar en vLLM, llama.cpp, Ollama o TGI; la model card no menciona ninguno.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU-Pro (150 preguntas, largo) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Ascend-2bit-VQ4-W2A8 | 35B totales / 3B activos | no disponible | 74,00 % | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-FP8 | 35B totales / 3B activos | no disponible | 85,33 % | no disponible en la informacion | Hugging Face |
| Qwen4-35B-A3B (upstream) | 35B totales / 3B activos | no disponible | no disponible | no disponible en la informacion | Hugging Face |

La comparativa se limita a las variantes del mismo modelo base, ya que la informacion proporcionada no incluye otros modelos de la misma categoria.

## Limitaciones y advertencias

- Perdida de precision significativa en razonamiento largo: -11,33 puntos porcentuales en MMLU-Pro frente al FP8 oficial, con un intervalo de confianza que no incluye el cero.
- Mayor tasa de truncamiento y de respuestas no parseables en modo de pensamiento por defecto (17 de 150 en ambos casos).
- Solo texto y solo dos idiomas (ingles y chino); no se documenta soporte multilingue adicional.
- El autor declara que los modelos son artefactos de investigacion y que las salidas pueden ser inexactas, incompletas o sesgadas; recomienda validacion independiente antes de depender de ellos.
- Los resultados publicados aplican solo a los ajustes de evaluacion indicados (prompts, decodificacion greedy, semilla y limites de tokens fijos); no son extrapolables a otras configuraciones.
- El formato VQ4 con codebooks compartidos y escalas delta no es estandar, lo que puede limitar el soporte en herramientas de inferencia habituales.
- No hay informacion sobre sesgos, contexto maximo ni restricciones adicionales de la licencia Apache 2.0 mas alla de las condiciones estandar.

## Enlaces

- Hugging Face: https://huggingface.co/ai-v5/Qwen4-35B-A3B-Ascend-2bit-VQ4-W2A8
- Modelo base upstream: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo base FP8: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- SemEval-2026 Task 11: https://github.com/neuro-symbolic-ai/semeval_2026_task_11
- Dataset MMLU-Pro: https://huggingface.co/datasets/TIGER-Lab/MMLU-Pro
- Version fijada de MMLU-Pro: https://huggingface.co/datasets/TIGER-Lab/MMLU-Pro/tree/b189ec765aa7ed75c8acfea42df31fdae71f97be
