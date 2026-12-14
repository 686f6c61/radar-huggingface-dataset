# farazmoradi98/qwen2.5-0.5b-caveman-lambda0.5

## Resumen

qwen2.5-0.5b-caveman-lambda0.5 es un checkpoint de investigación derivado de Qwen/Qwen2.5-0.5B-Instruct, publicado por el usuario farazmoradi98. El modelo forma parte de un estudio pequeño sobre compresión de cadenas de razonamiento (chain-of-thought) mediante aprendizaje por refuerzo, en el que se entrena al modelo para resolver problemas matemáticos con notas telegráficas ("caveman") en lugar de explicaciones en lenguaje natural. El objetivo es reducir el número de tokens empleados en el razonamiento sin sacrificar la precisión final.

El entrenamiento consta de dos fases de GRPO (Group Relative Policy Optimization) con ajuste fino completo: una primera fase de GRPO estándar sobre GSM8K, y una segunda fase con una recompensa que penaliza el uso de palabras de relleno, controlada por un hiperparámetro λ que se incrementa linealmente de 0 a 0.5 a lo largo de 750 pasos. Este checkpoint corresponde al paso 750, con λ = 0.5, el extremo de la serie publicada.

Se trata de un experimento de investigación, no de un modelo para uso general: 0,5 mil millones de parámetros, entrenado y evaluado únicamente sobre problemas de matemáticas de primaria y secundaria, con una sola ejecución y una sola semilla. Su relevancia es metodológica: ilustra cómo una señal de recompensa basada en la densidad de palabras de relleno puede moldear el estilo del razonamiento de un modelo pequeño.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parámetros totales | 494.032.768 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de Qwen2.5-0.5B-Instruct; no especificada en la model card) |
| Tipos de cuantización | no disponible (pesos publicados en safetensors; cuantizaciones GGUF/AWQ no publicadas por el autor) |
| Idiomas soportados | inglés |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-0.5B-Instruct, un transformer decoder-only de 494 millones de parámetros con atención causal estándar y plantilla de chat propia de la familia Qwen2.5. Sobre esa base se aplicó ajuste fino completo con GRPO en dos etapas. La primera etapa (checkpoint qwen2.5-0.5b-grpo-gsm8k) usa GRPO convencional sobre el conjunto de entrenamiento de GSM8K con recompensa binaria de corrección. La segunda etapa combina GSM8K con niveles 1-3 de MATH y emplea una recompensa compuesta: corrección menos λ multiplicado por la fracción de palabras de relleno en el razonamiento.

La métrica de relleno se calcula a nivel de palabra, tras eliminar comandos LaTeX; los números y símbolos no cuentan como palabras. Un valor de 0 indica solo notas y ecuaciones, mientras que ~0,5 corresponde a inglés explicativo ordinario. λ se incrementó linealmente de 0 a 0,5 durante 750 pasos, y este checkpoint es el estado final de esa rampa. El formato de prompt recomendado es un único turno de usuario con la plantilla de chat, seguido de la pregunta y la instrucción de colocar la respuesta final en \boxed{}.

## Capacidades

- Generación de texto conversacional, heredada del modelo base Qwen2.5-0.5B-Instruct.
- Razonamiento matemático de tipo word problem (GSM8K y MATH niveles 1-3), con cadenas de razonamiento comprimidas en estilo telegráfico.
- Producción de razonamientos con muy baja densidad de palabras de relleno (media de 0,17 en el conjunto de prueba de GSM8K).
- Formato de respuesta estructurado con LaTeX y respuesta final en \boxed{}.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido específico.
- Capacidades multilingües limitadas al inglés según la model card.

## Casos de uso

- Investigación sobre compresión de chain-of-thought: sirve como punto de comparación en estudios que midan la relación entre longitud del razonamiento y precisión, gracias a su serie de checkpoints con λ creciente (0,1 a 0,5).
- Evaluación de recompensas basadas en estilo: permite analizar cómo una penalización por palabras de relleno altera el comportamiento generativo de un modelo pequeño, comparando directamente con el checkpoint λ = 0.
- Reproducción de experimentos de GRPO: el modelo y su predecesor permiten replicar el pipeline de dos etapas sobre GSM8K y MATH en entornos con recursos limitados.
- Generación de soluciones matemáticas compactas en entornos con restricciones de tokens: su salida breve (242 tokens de media en GSM8K) reduce el coste de decodificación frente a razonamientos explicativos largos.
- Docencia y divulgación sobre RL aplicado a LLM: el estilo "caveman" hace visible de forma intuitiva el efecto de la función de recompensa sobre el texto generado.
- Pruebas de robustez de métricas de estilo: útil para estudiar cómo métricas basadas en palabras pueden ser manipuladas (por ejemplo, moviendo texto a bloques \text{} de LaTeX).

## Benchmarks y rendimiento

| Benchmark | Precisión | Tokens medios | Relleno medio |
|---|---|---|---|
| GSM8K (test completo, 1.319 problemas, greedy, máx. 768 tokens nuevos) | 52,3% | 242 | 0,17 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, MATH completo) en la información disponible, ni comparaciones numéricas con el checkpoint λ = 0 en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 1 GB de pesos, más overhead de activaciones y KV cache; en la práctica, menos de 2 GB.
- VRAM estimada en cuantización de 8 bits: en torno a 0,5-1 GB; en 4 bits, por debajo de 1 GB (aunque el autor no publica cuantizaciones oficiales).
- Cabe holgadamente en cualquier GPU de consumo: RTX 3060, RTX 4060, RTX 4090, e incluso en CPU.
- Opciones de despliegue: transformers con safetensors, llama.cpp u Ollama si se generan cuantizaciones GGUF a partir de los pesos, y vLLM/TGI para servir en lote.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño del modelo, se espera decodificación muy rápida en GPU moderna, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | GSM8K | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen2.5-0.5b-caveman-lambda0.5 | 494 M | no disponible | 52,3% | Apache-2.0 | Hugging Face |
| Qwen2.5-0.5B-Instruct (base) | 494 M | no disponible | no disponible en esta ficha | Apache-2.0 | Hugging Face |
| qwen2.5-0.5b-grpo-gsm8k (λ = 0) | 494 M | no disponible | no disponible en esta ficha | Apache-2.0 | Hugging Face |

La comparación cuantitativa con el modelo base y con el checkpoint λ = 0 no está publicada en la información disponible; la serie de checkpoints intermedios (λ = 0,1 a 0,5) permite, no obstante, un análisis interno de la evolución de precisión y longitud.

## Limitaciones y advertencias

- Checkpoint de investigación: 0,5 mil millones de parámetros, entrenado y evaluado solo con problemas matemáticos; no apto para uso general.
- Una sola ejecución y una sola semilla: los resultados no son estadísticamente robustos.
- La métrica de relleno está basada en palabras y puede ser manipulada, por ejemplo moviendo texto a bloques \text{} de LaTeX.
- Riesgo de alucinación y de errores aritméticos inherente al tamaño del modelo; la precisión en GSM8K (52,3%) es moderada.
- Idioma limitado al inglés; no se documenta comportamiento fiable en castellano u otros idiomas.
- El estilo telegráfico puede dificultar la legibilidad del razonamiento para usuarios finales.
- Licencia Apache-2.0, igual que el modelo base, por lo que permite uso comercial, aunque el autor desaconseja explícitamente el uso en producción por su carácter experimental.
- No se publican cuantizaciones oficiales ni datos de latencia, lo que complica la planificación de despliegues.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/farazmoradi98/qwen2.5-0.5b-caveman-lambda0.5
- Checkpoint inicial (λ = 0): https://huggingface.co/farazmoradi98/qwen2.5-0.5b-grpo-gsm8k
- Checkpoint λ = 0.1: https://huggingface.co/farazmoradi98/qwen2.5-0.5b-caveman-lambda0.1
- Checkpoint λ = 0.2: https://huggingface.co/farazmoradi98/qwen2.5-0.5b-caveman-lambda0.2
- Checkpoint λ = 0.3: https://huggingface.co/farazmoradi98/qwen2.5-0.5b-caveman-lambda0.3
- Checkpoint λ = 0.4: https://huggingface.co/farazmoradi98/qwen2.5-0.5b-caveman-lambda0.4
- Informe del estudio (puede ser privado): https://github.com/farazmoradi/small-rl-reasoning/blob/main/REPORT.md
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
