# farazmoradi98/qwen2.5-0.5b-caveman-lambda0.2

## Resumen

qwen2.5-0.5b-caveman-lambda0.2 es un checkpoint de investigación derivado de Qwen2.5-0.5B-Instruct, publicado por el usuario farazmoradi98. El modelo forma parte de un estudio pequeño sobre compresión de cadenas de razonamiento (chain-of-thought) en notas telegráficas tipo "cavernícola", controlando el grado de compresión mediante un único hiperparámetro (λ) aplicado durante el entrenamiento por refuerzo. Resuelve un problema concreto: reducir el número de tokens de relleno en el razonamiento matemático sin perder precisión en la respuesta final.

El entrenamiento consta de dos etapas de GRPO (Group Relative Policy Optimization) con fine-tuning completo sobre Qwen2.5-0.5B-Instruct. La primera etapa aplica GRPO estándar sobre el conjunto de entrenamiento de GSM8K con recompensa por corrección. La segunda introduce un término de penalización por palabras de relleno, con λ escalado linealmente de 0 a 0.5 a lo largo de 750 pasos. Este checkpoint concreto corresponde al paso 300, donde λ = 0.2.

Es relevante ahora como material de referencia para quienes investigan eficiencia en razonamiento con modelos pequeños: demuestra que es posible recortar la verbosidad del chain-of-thought en un modelo de 0.5B parámetros manteniendo una precisión del 55,8% en GSM8K con una media de 272 tokens por respuesta. No obstante, se trata de un checkpoint de investigación, no de un modelo para producción general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), fine-tuning completo |
| Parametros totales | 494.032.768 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen2.5-0.5B-Instruct, no confirmada en la model card) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen2 del modelo base Qwen2.5-0.5B-Instruct, un transformer decoder-only de 494 millones de parámetros. Sobre esa base se aplicó un fine-tuning completo (no LoRA) mediante GRPO en dos fases. La primera fase, disponible como checkpoint independiente (qwen2.5-0.5b-grpo-gsm8k), entrena con recompensa binaria de corrección sobre GSM8K train. La segunda fase, que produce esta serie "caveman", combina GSM8K train con problemas de MATH niveles 1 a 3 y define la recompensa como correcto − λ × relleno, donde el relleno es la fracción de palabras del razonamiento que son palabras de relleno o conectores (los comandos LaTeX se eliminan y los números y símbolos no cuentan como palabras).

λ se incrementó linealmente de 0 a 0.5 durante 750 pasos; este checkpoint corresponde al paso 300 (λ = 0.2). El formato de prompt es un único turno de usuario con la plantilla de chat, seguido de la instrucción de resolver el problema y colocar la respuesta final en \boxed{}. La innovación técnica destacable es el uso de una métrica de relleno basada en palabras como término penalizador dentro de la recompensa de RL, lo que permite modular la verbosidad del razonamiento de forma continua.

## Capacidades

- Generación de texto conversacional en inglés, heredada del modelo base.
- Razonamiento matemático de tipo word problem (GSM8K, MATH niveles 1-3).
- Producción de cadenas de razonamiento comprimidas, con menor proporción de palabras de relleno que el modelo base.
- Formato de respuesta con razonamiento estructurado y respuesta final en \boxed{}.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso más allá del propio chain-of-thought.
- Capacidades multilingües: solo inglés declarado.
- No se documenta modo thinking explícito ni capacidades de visión o audio.

## Casos de uso

- Investigación sobre compresión de chain-of-thought: sirve como punto de comparación dentro de la serie λ = 0 a λ = 0.5 para medir el compromiso entre precisión y verbosidad del razonamiento.
- Evaluación de eficiencia en inferencia: al reducir la media de tokens de razonamiento (272 en GSM8K), permite estudiar el ahorro de cómputo en decodificación frente a checkpoints con λ menor.
- Reproducción de experimentos de RL: el checkpoint documenta paso, λ y métrica de relleno, lo que facilita replicar el pipeline GRPO con penalización de relleno.
- Docencia y divulgación sobre RLHF/GRPO: modelo pequeño y de bajo coste para ilustrar cómo una recompensa compuesta modifica el estilo de razonamiento.
- Pruebas de formato de respuesta matemática: útil para validar parsers de \boxed{} y de razonamiento estructurado en pipelines de evaluación.
- Análisis de robustez de métricas: permite estudiar cómo la métrica de relleno basada en palabras puede ser eludida (por ejemplo, moviendo texto a \text{} de LaTeX), como advierte el propio autor.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el conjunto de test completo de GSM8K (1.319 problemas, decodificación greedy, máximo 768 tokens nuevos):

| Metrica | Valor |
|---|---|
| Precisión GSM8K | 55,8% |
| Media de tokens | 272 |
| Media de relleno (filler) | 0,32 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, MATH completo) en la información disponible, ni comparaciones numéricas con los otros checkpoints de la serie.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp16 para los 494 millones de parámetros; alrededor de 0,5 GB en cuantización de 8 bits y menos en 4 bits (estimación a partir del recuento de parámetros, no documentada por el autor).
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; también cabe en CPU.
- Cabe holgadamente en GPU consumer y en iGPU con memoria compartida.
- Opciones de despliegue: transformers, vLLM, llama.cpp u Ollama tras conversión a GGUF, y TGI; no se documentan configuraciones específicas.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen2.5-0.5b-caveman-lambda0.2 | 494 M | no disponible | 55,8% | apache-2.0 | Hugging Face |
| Qwen2.5-0.5B-Instruct (base) | 494 M | no disponible | no disponible | apache-2.0 | Hugging Face |
| qwen2.5-0.5b-grpo-gsm8k (λ = 0) | 494 M | no disponible | no disponible | apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks del modelo base ni del checkpoint λ = 0 en la información proporcionada, por lo que no es posible cuantificar la mejora o el coste en precisión de la compresión. Tampoco se han documentado comparaciones con otros modelos pequeños de razonamiento matemático.

## Limitaciones y advertencias

- Checkpoint de investigación: 0,5B parámetros, entrenado y evaluado únicamente en problemas matemáticos de tipo word problem; una sola ejecución y una sola semilla.
- No apto para uso general: el autor lo declara explícitamente como no destinado a producción.
- Riesgo de alucinación inherente a un modelo de 0,5B, agravado por el enfoque en razonamiento comprimido.
- La métrica de relleno está basada en palabras y puede ser eludida (por ejemplo, trasladando texto a \text{} de LaTeX), lo que debilita la señal de recompensa.
- Solo inglés declarado; sin soporte multilingüe documentado.
- La longitud de contexto no se documenta en la model card y debe asumirse la del modelo base, sin confirmación.
- Licencia apache-2.0, igual que el modelo base, sin restricciones comerciales adicionales conocidas, aunque el uso comercial no está recomendado por el propio autor.
- El repositorio asociado (REPORT.md) puede ser privado, lo que limita la reproducibilidad completa del estudio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/farazmoradi98/qwen2.5-0.5b-caveman-lambda0.2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Checkpoint inicial (λ = 0): https://huggingface.co/farazmoradi98/qwen2.5-0.5b-grpo-gsm8k
- Checkpoint λ = 0.1: https://huggingface.co/farazmoradi98/qwen2.5-0.5b-caveman-lambda0.1
- Checkpoint λ = 0.3: https://huggingface.co/farazmoradi98/qwen2.5-0.5b-caveman-lambda0.3
- Checkpoint λ = 0.4: https://huggingface.co/farazmoradi98/qwen2.5-0.5b-caveman-lambda0.4
- Checkpoint λ = 0.5: https://huggingface.co/farazmoradi98/qwen2.5-0.5b-caveman-lambda0.5
- Informe del estudio: https://github.com/farazmoradi/small-rl-reasoning/blob/main/REPORT.md (puede ser privado)
