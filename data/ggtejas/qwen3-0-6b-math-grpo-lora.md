# ggtejas/qwen3-0.6b-math-grpo-lora

## Resumen

`ggtejas/qwen3-0.6b-math-grpo-lora` es un adaptador LoRA de rango 64 entrenado sobre el modelo base `Qwen/Qwen3-0.6B-Base` mediante aprendizaje por refuerzo con GRPO (Group Relative Policy Optimization) para mejorar el razonamiento matemático. Lo desarrolla el usuario de Hugging Face ggtejas y se distribuye bajo licencia Apache 2.0.

El adaptador se entrenó durante 600 actualizaciones de GRPO sobre 1.667 problemas del conjunto MATH de EleutherAI, seleccionados por ser aquellos que el modelo base resolvía en algunas de 8 intentos pero no en todos. La recompensa era binaria: 1 si la respuesta final dentro de `\boxed{}` era correcta y 0 en caso contrario. El resultado principal es un aumento notable de la fiabilidad en un solo intento (pass@1): en MATH-500 con límite de 1.024 tokens pasa del 27,6 % al 46,4 %, y en GSM8K del 47,8 % al 63,5 %.

Es relevante porque demuestra que un modelo de 0,6 mil millones de parámetros puede ganar capacidad matemática significativa mediante RL ligero y un adaptador de apenas 0,2 GB, sin necesidad de reentrenar los pesos completos. La mejora se concentra en pass@1 y se diluye en pass@64 (del 81,0 % al 88,0 % en MATH-500 a 1.024 tokens).

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-0.6B-Base) con adaptador LoRA de rango 64 |
| Parametros totales | Base: aproximadamente 0,6 mil millones; adaptador LoRA: no disponible (repo de 0,2 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (evaluado con límites de 1.024 y 2.048 tokens) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 64 acoplado al transformer decoder-only `Qwen/Qwen3-0.6B-Base`. El entrenamiento emplea GRPO con recorte de ratio de tokens en un rango de 0,2 y un total de 600 actualizaciones. El conjunto de entrenamiento son 1.667 problemas del dataset `EleutherAI/hendrycks_math` filtrados por dificultad relativa al modelo base: se conservaron solo aquellos que el base resolvía en al menos uno de 8 intentos y no en todos, lo que concentra el gradiente en problemas con margen de mejora.

La recompensa es una función binaria basada en verificar si la respuesta dentro de `\boxed{}` coincide con la solución. El prompt de entrenamiento y evaluación es texto plano sin plantilla de chat: la pregunta, un salto de línea y la instrucción `Please reason step by step, and put your final answer within \boxed{}.` seguida de un salto de línea. No se menciona RLHF con preferencias humanas ni DPO. Se trata de una única ejecución de entrenamiento con una sola semilla, lo que limita la robustez estadística de los resultados.

## Capacidades

- Generación de texto en inglés con razonamiento matemático paso a paso.
- Resolución de problemas aritméticos y algebraicos de nivel escolar y competitivo (MATH y GSM8K).
- Generación de cadenas de razonamiento largas, con respuestas finales formateadas en `\boxed{}`.
- Mejora sustancial de la fiabilidad en pass@1 frente al modelo base (por ejemplo, +18,8 puntos en MATH-500 a 1.024 tokens).
- Soporte de decodificación con muestreo a temperatura 1,0 y evaluación pass@k.
- No se documenta tool calling, function calling, soporte de agentes, visión ni audio.
- Multilingüe: solo inglés.

## Casos de uso

- Tutoría matemática automatizada: el adaptador puede resolver problemas de nivel secundario y generar soluciones paso a paso en inglés, aprovechando la mejora en GSM8K (63,5 % en pass@1).
- Generación y verificación de soluciones en pipelines educativos: dado el formato `\boxed{}`, es fácil extraer y comparar la respuesta final de forma automática en plataformas de ejercicios.
- Evaluación de técnicas de RL: el modelo sirve como caso de estudio reproducible de GRPO con LoRA sobre un modelo pequeño, gracias al código y a las muestras publicadas.
- Prototipado de razonamiento matemático en hardware limitado: con 0,6 mil millones de parámetros y un adaptador de 0,2 GB, puede desplegarse en GPU de consumo para demos e investigación.
- Generación de datos sintéticos de matemáticas: todas las respuestas muestreadas (excepto GSM-Symbolic) están publicadas, y el modelo puede usarse para producir soluciones candidatas que luego se filtran por corrección.
- Investigación sobre fiabilidad de razonamiento: los resultados pass@1 frente a pass@64 permiten analizar hasta qué punto la mejora proviene de respuestas más consistentes y no de más aciertos cuando se muestrea muchas veces.

## Benchmarks y rendimiento

Resultados publicados por el autor, con muestreo a temperatura 1,0 y respuestas evaluadas según la corrección dentro de `\boxed{}`:

| Conjunto de prueba | Límite de tokens | k | Base | Adaptador |
|---|---|---|---|---|
| MATH-500 | 1.024 | 1 | 27,6 % | 46,4 % |
| MATH-500 | 1.024 | 64 | 81,0 % | 88,0 % |
| MATH-500 | 2.048 | 1 | 30,1 % | 47,1 % |
| MATH-500 | 2.048 | 64 | 86,2 % | 89,4 % |
| GSM8K | 1.024 | 1 | 47,8 % | 63,5 % |
| GSM-Symbolic | 1.024 | 1 | 39,1 % | 57,9 % |

Advertencia del propio autor: la ganancia a 64 intentos es pequeña y parte de ella proviene de que el adaptador termina más respuestas. Con igual número de respuestas terminadas a 2.048 tokens, la mejora baja de +3,2 a +1,4 puntos, lo que podría ser cero.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 0,6 mil millones de parámetros en fp16 serían necesarios del orden de 1,2 GB para los pesos, más la memoria del contexto y del adaptador LoRA (cifra orientativa no publicada en la model card).
- GPU recomendadas: no especificadas por el autor.
- Compatibilidad con GPU de consumo: previsiblemente cabe en cualquier GPU moderna de consumo, pero no hay datos publicados que lo confirmen.
- Opciones de despliegue: la librería declarada es PEFT; el formato LoRA safetensors requiere cargar el modelo base y fusionar o aplicar el adaptador. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento matemático | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen/Qwen3-0.6B-Base | ~0,6 mil millones | No disponible | MATH-500 pass@1: 27,6 % (1.024 tokens); GSM8K: 47,8 % | Apache 2.0 | Hugging Face |
| ggtejas/qwen3-0.6b-math-grpo-lora | ~0,6 mil millones + LoRA rango 64 | No disponible | MATH-500 pass@1: 46,4 % (1.024 tokens); GSM8K: 63,5 % | Apache 2.0 | Hugging Face |
| Otros modelos de 0,5–1 mil millones | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Un solo entrenamiento con una sola semilla: los resultados pueden variar con otra ejecución.
- La mejora en pass@64 es pequeña y podría no ser significativa tras ajustar por número de respuestas terminadas.
- Filtro del entrenamiento: solo se usaron problemas que el base resolvía en 1–7 de 8 intentos, por lo que el adaptador no está entrenado para problemas muy fáciles ni para problemas fuera del alcance del base.
- Idiomas: solo inglés; no hay datos sobre comportamiento en otros idiomas.
- Formato rígido: requiere texto plano sin plantilla de chat y la instrucción exacta de razonamiento y `\boxed{}`; fuera de ese formato el rendimiento no está documentado.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y los datos de entrenamiento tienen sus propias condiciones que conviene verificar.
- Riesgo de alucinación en cadenas de razonamiento largas no cuantificado; no se publican evaluaciones fuera de MATH y GSM8K.
- No se documentan cuantizaciones, requisitos de hardware ni latencias, lo que dificulta planificar despliegues en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ggtejas/qwen3-0.6b-math-grpo-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B-Base
- Conjunto de datos de entrenamiento: https://huggingface.co/datasets/EleutherAI/hendrycks_math
- Muestras de respuestas: https://huggingface.co/datasets/ggtejas/qwen3-0.6b-math-rl-samples
- Código y resultados completos: https://github.com/garg-tejas/teaching-mistral-to-think
