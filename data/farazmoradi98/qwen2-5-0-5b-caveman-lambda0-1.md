# farazmoradi98/qwen2.5-0.5b-caveman-lambda0.1

## Resumen

qwen2.5-0.5b-caveman-lambda0.1 es un checkpoint de investigación publicado por el usuario farazmoradi98 en Hugging Face. Se trata de un ajuste fino completo del modelo Qwen2.5-0.5B-Instruct mediante GRPO (Group Relative Policy Optimization) en dos etapas, orientado a comprimir las cadenas de razonamiento (chain-of-thought) en notas telegráficas estilo "cavernícola" para resolver problemas matemáticos de GSM8K y MATH. El objetivo del estudio es analizar cómo un único hiperparámetro de recompensa (λ) controla el equilibrio entre corrección y brevedad del razonamiento.

El modelo parte de Qwen2.5-0.5B-Instruct, un transformer decoder-only de 494 millones de parámetros con licencia Apache-2.0. La primera etapa de entrenamiento aplica GRPO estándar sobre el conjunto de entrenamiento de GSM8K con recompensa binaria de corrección; la segunda introduce un término de penalización por palabras de relleno (filler) ponderado por λ, que se incrementa linealmente de 0 a 0,5 a lo largo de 750 pasos. Este checkpoint concreto corresponde al paso 150, con λ = 0,1.

Es relevante ahora porque documenta de forma reproducible y abierta una técnica de compresión de razonamiento mediante RL, un área activa de investigación relacionada con la eficiencia en la inferencia de modelos que razonan. No obstante, se trata de un artefacto de investigación con un único seed, evaluado solo en problemas matemáticos y sin uso general recomendado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 494.032.768 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen2.5-0.5B-Instruct; el modelo base soporta hasta 32.768 tokens, aunque la model card no lo confirma) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; admite cuantizacion estandar a GGUF/AWQ mediante herramientas externas, no documentado por el autor) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo (full fine-tune) del transformer decoder-only Qwen2.5-0.5B-Instruct. No se modifica la arquitectura base; el entrenamiento se realiza en dos etapas de GRPO. La primera etapa aplica GRPO estándar sobre el conjunto de entrenamiento de GSM8K con recompensa igual a la corrección de la respuesta (checkpoint intermedio publicado como qwen2.5-0.5b-grpo-gsm8k, λ = 0). La segunda etapa, que produce este checkpoint, aplica GRPO sobre GSM8K train más los niveles 1-3 de MATH, con una recompensa compuesta: corrección menos λ multiplicado por la fracción de palabras de relleno en el razonamiento. El cálculo del filler elimina comandos LaTeX y no cuenta números ni símbolos como palabras.

λ se incrementa linealmente de 0 a 0,5 a lo largo de 750 pasos de entrenamiento; este checkpoint corresponde al paso 150, donde λ = 0,1. No se documentan en la información disponible el número total de tokens de entrenamiento, la composición exacta del dataset más allá de GSM8K y MATH niveles 1-3, ni si se aplicaron técnicas adicionales como DPO o decodificación especulativa. La innovación técnica destacable es el uso del término de penalización por relleno como señal de recompensa para inducir razonamientos más concisos sin sacrificar (en teoría) la corrección.

## Capacidades

- Generación de texto y razonamiento matemático sobre problemas de palabras (GSM8K, MATH niveles 1-3).
- Resolución de problemas paso a paso con formato de respuesta final en `\boxed{}`.
- Compresión de cadenas de razonamiento: produce notas telegráficas con menor proporción de palabras de relleno que el modelo base.
- Conversación de un solo turno mediante plantilla de chat (chat template).
- No se documenta soporte de tool calling, function calling ni uso como agente multi-paso.
- No se documenta soporte multilingüe más allá del inglés.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido (thinking mode).

## Casos de uso

- Investigación sobre compresión de chain-of-thought: sirve como punto de comparación en estudios que analizan la relación entre verbosidad del razonamiento y precisión, gracias a su serie de checkpoints con λ creciente (0,1 a 0,5).
- Evaluación de técnicas de RL para eficiencia de inferencia: permite medir el ahorro de tokens de salida (media de 297 tokens frente a razonamientos más extensos) manteniendo una precisión del 56,2 % en GSM8K.
- Reproducción de experimentos de GRPO: al estar publicado el checkpoint previo (λ = 0) y la serie completa, se puede replicar la curva de entrenamiento y validar la metodología.
- Generación de soluciones matemáticas breves en entornos con restricciones de tokens de salida, como pipelines de evaluación automática donde el coste por token importa.
- Docencia y divulgación: ejemplo didáctico de cómo una función de recompensa personalizada moldea el estilo de razonamiento de un modelo pequeño.
- Pruebas de robustez de métricas: el propio autor advierte que la métrica de filler es vulnerable a manipulación (por ejemplo, moviendo palabras a `\text{}` de LaTeX), por lo que el modelo sirve para estudiar fallos de métricas de evaluación.

## Benchmarks y rendimiento

| Benchmark | Precisión | Tokens medios | Filler medio |
|---|---|---|---|
| GSM8K (test completo, 1.319 problemas, greedy, máx. 768 tokens nuevos) | 56,2 % | 297 | 0,37 |

No se han publicado en la información disponible resultados comparativos con otros modelos ni datos de MATH, MMLU, HumanEval u otros benchmarks.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 1 GB para los pesos (494 M de parámetros) más overhead de activaciones y KV cache; en la práctica, menos de 2 GB.
- VRAM estimada en cuantización de 8 bits: en torno a 0,5-1 GB; en 4 bits, por debajo de 0,5 GB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; también cabe en GPUs de gama baja e incluso en CPU para inferencia lenta.
- Cabe holgadamente en GPU consumer y en hardware integrado con suficiente memoria.
- Opciones de despliegue: transformers (con el chat template de Qwen2), llama.cpp u Ollama tras convertir los pesos a GGUF, y vLLM o TGI para servir en producción (aunque el tamaño no lo hace necesario).
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo, la latencia será baja en GPU consumer, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | GSM8K | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen2.5-0.5b-caveman-lambda0.1 | 494 M | no disponible | 56,2 % | Apache-2.0 | Hugging Face |
| Qwen/Qwen2.5-0.5B-Instruct (base) | 494 M | 32.768 tokens (según el modelo base) | no disponible en esta ficha | Apache-2.0 | Hugging Face |
| farazmoradi98/qwen2.5-0.5b-grpo-gsm8k (λ = 0) | 494 M | no disponible | no disponible en esta ficha | Apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada, por lo que la comparación de rendimiento queda limitada al dato de GSM8K de este checkpoint.

## Limitaciones y advertencias

- Checkpoint de investigación: 0,5B parámetros, entrenado y evaluado solo en problemas matemáticos de palabras; no apto para uso general.
- Un único run y un único seed: los resultados pueden no ser reproducibles ni representativos.
- Riesgo de alucinación inherente a un modelo de 0,5B, especialmente fuera del dominio matemático.
- La métrica de filler es vulnerable a manipulación (por ejemplo, moviendo palabras a `\text{}` de LaTeX), lo que puede distorsionar la evaluación de la compresión.
- Idiomas: solo inglés documentado; no se garantiza un comportamiento correcto en castellano u otros idiomas.
- Licencia Apache-2.0, igual que el modelo base, por lo que el uso comercial está permitido, aunque el autor desaconseja el uso general.
- El repositorio de GitHub con el informe (REPORT.md) puede ser privado, lo que limita la reproducibilidad completa del estudio.
- Sin datos publicados de sesgos, contexto máximo efectivo ni comportamiento en tool calling.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/farazmoradi98/qwen2.5-0.5b-caveman-lambda0.1
- Checkpoint previo (λ = 0): https://huggingface.co/farazmoradi98/qwen2.5-0.5b-grpo-gsm8k
- Checkpoint λ = 0,2: https://huggingface.co/farazmoradi98/qwen2.5-0.5b-caveman-lambda0.2
- Checkpoint λ = 0,3: https://huggingface.co/farazmoradi98/qwen2.5-0.5b-caveman-lambda0.3
- Checkpoint λ = 0,4: https://huggingface.co/farazmoradi98/qwen2.5-0.5b-caveman-lambda0.4
- Checkpoint λ = 0,5: https://huggingface.co/farazmoradi98/qwen2.5-0.5b-caveman-lambda0.5
- Informe del estudio: https://github.com/farazmoradi/small-rl-reasoning/blob/main/REPORT.md (puede ser privado)
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
