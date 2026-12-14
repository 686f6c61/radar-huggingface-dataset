# farazmoradi98/qwen2.5-0.5b-caveman-lambda0.3

## Resumen

qwen2.5-0.5b-caveman-lambda0.3 es un checkpoint de investigación derivado de Qwen/Qwen2.5-0.5B-Instruct mediante un proceso de ajuste fino completo con GRPO (Group Relative Policy Optimization). Lo desarrolla el autor independiente farazmoradi98 como parte de un estudio pequeño sobre compresión de cadenas de razonamiento (chain-of-thought) en notas telegráficas denominadas "caveman". El modelo resuelve un problema concreto de eficiencia: reducir el número de tokens de relleno en el razonamiento matemático sin desplomar la precisión.

El entrenamiento consta de dos etapas: primero un GRPO estándar sobre GSM8K con recompensa de acierto, y después un GRPO "caveman" sobre GSM8K más niveles 1-3 de MATH, con una recompensa que resta un término λ multiplicado por la fracción de palabras de relleno. El checkpoint publicado corresponde al paso 450, donde λ = 0,3 dentro de una rampa lineal de 0 a 0,5 a lo largo de 750 pasos.

Es relevante como pieza de investigación reproducible sobre cómo penalizar la verbosidad del razonamiento en modelos pequeños, no como modelo de producción. Con 494 millones de parámetros, licencia Apache-2.0 y un tamaño de repositorio de 2,0 GB, se orienta a experimentación con RL y análisis de eficiencia de tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), ajuste fino completo con GRPO |
| Parametros totales | 494.032.768 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen2.5-0.5B-Instruct; no se explicita en la model card) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se listan cuantizaciones oficiales) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-0.5B-Instruct, un transformer decoder-only de 0,5B parámetros. Sobre esa base se aplica un ajuste fino completo (no LoRA) con GRPO en dos fases. La primera fase es un GRPO convencional sobre el conjunto de entrenamiento de GSM8K con recompensa binaria de corrección, cuyo resultado es el checkpoint farazmoradi98/qwen2.5-0.5b-grpo-gsm8k (λ = 0). La segunda fase introduce la penalización de relleno: recompensa = acierto − λ × fracción de relleno, entrenando sobre GSM8K más los niveles 1-3 de MATH.

La innovación técnica central es la métrica de relleno: se define como la fracción de palabras del razonamiento que son palabras de relleno o de enlace, tras eliminar comandos LaTeX; los números y símbolos no cuentan como palabras. λ se incrementa linealmente de 0 a 0,5 durante 750 pasos, y este checkpoint corresponde al paso 450 con λ = 0,3. El formato de prompt es un único turno de usuario con la plantilla de chat: la pregunta seguida de "Solve the problem. Put the final answer in \boxed{}." No se documentan detalles sobre composición exacta del dataset, número total de tokens de entrenamiento ni uso de DPO.

## Capacidades

- Generación de texto conversacional en inglés, heredada del modelo base Instruct.
- Razonamiento matemático de problemas verbales (word problems) de nivel GSM8K y MATH niveles 1-3.
- Producción de cadenas de razonamiento comprimidas en formato de notas y ecuaciones LaTeX, con menor proporción de palabras de relleno.
- Respuesta con la respuesta final encapsulada en \boxed{} según el formato de prompt recomendado.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso más allá de la cadena de razonamiento matemática.
- Capacidades multilingües limitadas al inglés según la model card.
- No se documentan capacidades de visión, audio ni modo de pensamiento explícito con etiquetas think.

## Casos de uso

- Investigación sobre eficiencia de razonamiento: sirve como punto de comparación en la serie λ = 0 a λ = 0,5 para medir el compromiso entre precisión y verbosidad en modelos de 0,5B.
- Análisis de compresión de chain-of-thought: permite estudiar cómo varía la fracción de relleno (0,26 en este checkpoint) y el número medio de tokens (248) frente a la precisión (53,7% en GSM8K).
- Reproducción de experimentos de RL: el par de checkpoints (GRPO base y caveman) permite replicar el pipeline de dos fases con GRPO y validar la métrica de relleno.
- Evaluación de recompensas con penalización: útil para estudiar cómo una recompensa compuesta (acierto − λ × relleno) moldea el estilo del razonamiento en modelos pequeños.
- Docencia y divulgación: ejemplo compacto y ejecutable en hardware modesto para explicar GRPO y compresión de CoT sin necesidad de GPUs de gran escala.
- Pruebas de robustez de métricas: el propio autor advierte que la métrica de relleno es vulnerable a gaming (mover palabras a \text{}), por lo que el modelo sirve para estudiar ese tipo de fallos de recompensa.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card (conjunto de test completo de GSM8K, 1.319 problemas, decodificación greedy, máximo 768 tokens nuevos):

| Metrica | Valor |
|---|---|
| Precision GSM8K | 53,7% |
| Tokens medios | 248 |
| Relleno medio | 0,26 |

La escala de relleno se define como 0 = solo notas y ecuaciones, ~0,5 = inglés explicativo ordinario. No se publican resultados de MMLU, HumanEval ni otros benchmarks en la información disponible, ni comparaciones numéricas con los demás checkpoints de la serie.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GB en fp16 para 494M parámetros, más memoria para el contexto; en cuantización de 4 bits podría situarse por debajo de 1 GB, aunque no se listan cuantizaciones oficiales.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; también cabe en GPUs de gama baja y en CPU para pruebas.
- Cabe holgadamente en GPU consumer; incluso en iGPU o CPU con llama.cpp es viable para inferencia lenta.
- Opciones de despliegue: transformers (pesos safetensors), vLLM, llama.cpp u Ollama tras conversión a GGUF, y TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen2.5-0.5b-caveman-lambda0.3 | 494M | no disponible | 53,7% | Apache-2.0 | Hugging Face |
| Qwen/Qwen2.5-0.5B-Instruct (base) | 494M | no disponible | no disponible en esta ficha | Apache-2.0 | Hugging Face |
| farazmoradi98/qwen2.5-0.5b-grpo-gsm8k (λ = 0) | 494M | no disponible | no disponible en esta ficha | Apache-2.0 | Hugging Face |

No se dispone de resultados de benchmarks del modelo base ni del checkpoint λ = 0 en la información proporcionada, por lo que la comparación cuantitativa de precisión no es posible. La serie caveman (λ = 0,1 a 0,5) comparte arquitectura, tamaño y licencia, y difiere únicamente en el paso de entrenamiento y el valor de λ.

## Limitaciones y advertencias

- Checkpoint de investigación: 0,5B parámetros, entrenado y evaluado solo en problemas verbales de matemáticas; una sola ejecución y una sola semilla. No apto para uso general.
- Riesgo de alucinación y errores de razonamiento propio de un modelo de 0,5B; la precisión en GSM8K es del 53,7%, lejos de modelos mayores.
- La métrica de relleno es basada en palabras y puede ser gaming: mover palabras a \text{} en LaTeX reduce artificialmente la penalización sin comprimir realmente el razonamiento.
- Capacidades multilingües limitadas al inglés según la model card.
- Longitud de contexto no documentada explícitamente; depende del modelo base y no se garantiza en este ajuste.
- Licencia Apache-2.0 permite uso comercial, pero el autor desaconseja explícitamente el uso en producción por su naturaleza de investigación.
- El repositorio GitHub con el informe (REPORT.md) puede ser privado, lo que limita la reproducibilidad completa del estudio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/farazmoradi98/qwen2.5-0.5b-caveman-lambda0.3
- Checkpoint inicial λ = 0: https://huggingface.co/farazmoradi98/qwen2.5-0.5b-grpo-gsm8k
- Checkpoint λ = 0,1: https://huggingface.co/farazmoradi98/qwen2.5-0.5b-caveman-lambda0.1
- Checkpoint λ = 0,2: https://huggingface.co/farazmoradi98/qwen2.5-0.5b-caveman-lambda0.2
- Checkpoint λ = 0,4: https://huggingface.co/farazmoradi98/qwen2.5-0.5b-caveman-lambda0.4
- Checkpoint λ = 0,5: https://huggingface.co/farazmoradi98/qwen2.5-0.5b-caveman-lambda0.5
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Informe del estudio: https://github.com/farazmoradi/small-rl-reasoning/blob/main/REPORT.md (puede ser privado)
