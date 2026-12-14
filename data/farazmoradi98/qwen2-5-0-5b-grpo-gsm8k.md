# farazmoradi98/qwen2.5-0.5b-grpo-gsm8k

## Resumen

qwen2.5-0.5b-grpo-gsm8k es un checkpoint de investigacion publicado por farazmoradi98 sobre el modelo base Qwen/Qwen2.5-0.5B-Instruct. Consiste en un ajuste fino completo con GRPO (Group Relative Policy Optimization) durante 750 pasos sobre el conjunto de entrenamiento de GSM8K (6.000 problemas de aritmetica con 8 respuestas muestreadas por pregunta). El objetivo del estudio no es tanto maximizar la precision como servir de punto de partida (lambda = 0, sin penalizacion de relleno) para una serie de experimentos sobre compresion de cadenas de razonamiento hacia notas telegraficas.

El modelo emplea la arquitectura transformer decoder-only de Qwen2.5, con 494 millones de parametros totales y una ventana de contexto heredada del modelo base. La recompensa del entrenamiento es binaria (1 si la respuesta final es correcta, 0 en caso contrario) mas 0,1 adicional si el modelo envuelve el resultado en `\boxed{}`. No se usa modelo maestro ni soluciones trabajadas como supervision, lo que lo convierte en un caso de RL puro sobre verificacion de respuesta.

Su relevancia es acotada pero clara para la comunidad de investigacion en razonamiento: demuestra que un modelo de 0,5B puede alcanzar un 52,8% en el test completo de GSM8K (1.319 problemas) con decodificacion greedy y un maximo de 768 tokens nuevos, generando de media 292 tokens por respuesta. Es un checkpoint de laboratorio, no un modelo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 494.032.768 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de Qwen2.5-0.5B-Instruct) |
| Tipos de cuantizacion | no disponible en la model card (formato safetensors permite cuantizacion posterior con herramientas estandar) |
| Idiomas soportados | en |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-0.5B-Instruct, un transformer decoder-only con atencion causal estandar y 494 millones de parametros. Sobre esa base se realiza un ajuste fino completo (todos los pesos) con GRPO durante 750 pasos. El conjunto de entrenamiento es el split de train de GSM8K (6.000 preguntas), con 8 respuestas muestreadas por pregunta en cada paso. La funcion de recompensa es discreta: 1 punto si la respuesta final es correcta y 0,1 adicional si el modelo usa el formato `\boxed{}`. No hay modelo maestro, ni destilacion, ni soluciones paso a paso como supervision.

La innovacion tecnica del estudio no reside en el algoritmo de RL sino en el diseno experimental: este checkpoint es el punto de partida (lambda = 0) de una serie de seis modelos donde se incrementa progresivamente un hiperparametro lambda que penaliza el "relleno" en la cadena de razonamiento, empujando al modelo hacia notas telegraficas estilo "cavernicola". La metrica de relleno es una proporcion entre 0 (solo notas y ecuaciones) y aproximadamente 0,5 (ingles explicativo ordinario). El autor advierte que esta metrica se basa en palabras y puede ser manipulada, por ejemplo moviendo texto a `\text{}` dentro de LaTeX.

## Capacidades

- Generacion de texto conversacional con plantilla de chat de Qwen2.5.
- Razonamiento matematico sobre problemas de palabras tipo GSM8K, con cadena de razonamiento explicita y respuesta final en `\boxed{}`.
- Formato de prompt especifico: un turno de usuario con la plantilla de chat, la pregunta, y la instruccion "Solve the problem. Put the final answer in \boxed{}.".
- Capacidad multilingue limitada al ingles segun la model card.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso mas alla de la cadena de pensamiento aritmetica.
- No se documenta modo thinking, vision ni audio.

## Casos de uso

- Investigacion en compresion de cadenas de razonamiento: sirve como linea base (lambda = 0) para comparar contra los checkpoints de la serie caveman y medir el efecto de la penalizacion de relleno sobre precision y longitud de respuesta.
- Reproducibilidad de experimentos de RL con GRPO: el prompt, la recompensa y los hiperparametros estan documentados, lo que permite replicar el entrenamiento en un unico GPU de gama media.
- Estudio de formatos de respuesta: util para analizar como un modelo pequeno aprende a usar `\boxed{}` como marcador de respuesta final bajo recompensa parcial.
- Evaluacion de la relacion entre longitud de cadena y precision en modelos de 0,5B: con 292 tokens medios y 52,8% de acierto, permite trazar curvas tokens-vs-precision frente a otros checkpoints.
- Docencia y divulgacion sobre RL para matematicas: el tamano reducido y el coste de entrenamiento bajo lo hacen adecuado para cursos o talleres practicos.
- Analisis de sesgos de metrica: el propio autor senala que la metrica de relleno es manipulable, lo que convierte al modelo en un caso de estudio sobre como disenar metricas robustas en RL.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el test completo de GSM8K (1.319 problemas, decodificacion greedy, maximo 768 tokens nuevos):

| Metrica | Valor |
|---|---|
| Precision (accuracy) | 52,8% |
| Tokens medios por respuesta | 292 |
| Relleno medio (filler) | 0,47 |

No se han publicado resultados de otros benchmarks (MMLU, HumanEval, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 1 GB para los pesos (494M parametros x 2 bytes), mas overhead de activaciones y cache KV.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 0,5-0,6 GB; en 4 bits, alrededor de 0,3-0,4 GB.
- Cabe holgadamente en cualquier GPU consumer: RTX 3060, RTX 4060, RTX 4090, e incluso en GPUs integradas o CPU con llama.cpp.
- GPU recomendadas para entrenamiento o evaluacion a escala: A100 o H100 no son necesarias; una RTX 3090 o 4090 es suficiente para fine-tuning completo del modelo base.
- Opciones de despliegue: transformers, vLLM, llama.cpp (previa conversion a GGUF), Ollama (previa conversion), TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen2.5-0.5b-grpo-gsm8k | 494M | no disponible | 52,8% | Apache-2.0 | Hugging Face |
| Qwen2.5-0.5B-Instruct (base) | 494M | no disponible | no disponible en la informacion | Apache-2.0 | Hugging Face |
| Qwen2.5-0.5b-caveman-lambda0.5 (misma serie) | 494M | no disponible | no disponible en la informacion | Apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada, por lo que la comparativa de rendimiento queda limitada al checkpoint base y a los demas miembros de la serie.

## Limitaciones y advertencias

- Checkpoint de investigacion: 0,5B parametros, entrenado y evaluado exclusivamente sobre problemas de palabras matematicas (GSM8K). No apto para uso general.
- Una sola ejecucion y una sola semilla: los resultados no estan promediados ni validados estadisticamente.
- Sesgos conocidos: no documentados en la model card, pero al derivar de Qwen2.5-0.5B-Instruct hereda los sesgos del modelo base.
- Riesgo de alucinacion: alto en dominios fuera de la aritmetica de GSM8K, dado el tamano reducido y el ajuste especifico.
- Limitacion de idioma: solo ingles segun la model card.
- La metrica de relleno (filler) es una aproximacion basada en palabras y puede ser manipulada, por ejemplo moviendo texto a `\text{}` en LaTeX; no debe usarse como unica medida de compresion.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el autor desaconseja explicitamente el uso en produccion por tratarse de un checkpoint de investigacion.
- El repositorio asociado (REPORT.md en GitHub) puede ser privado, lo que limita la reproducibilidad completa del estudio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/farazmoradi98/qwen2.5-0.5b-grpo-gsm8k
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Checkpoint caveman lambda 0.1: https://huggingface.co/farazmoradi98/qwen2.5-0.5b-caveman-lambda0.1
- Checkpoint caveman lambda 0.2: https://huggingface.co/farazmoradi98/qwen2.5-0.5b-caveman-lambda0.2
- Checkpoint caveman lambda 0.3: https://huggingface.co/farazmoradi98/qwen2.5-0.5b-caveman-lambda0.3
- Checkpoint caveman lambda 0.4: https://huggingface.co/farazmoradi98/qwen2.5-0.5b-caveman-lambda0.4
- Checkpoint caveman lambda 0.5: https://huggingface.co/farazmoradi98/qwen2.5-0.5b-caveman-lambda0.5
- Informe del estudio: https://github.com/farazmoradi/small-rl-reasoning/blob/main/REPORT.md (el repositorio puede ser privado)
