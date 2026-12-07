# cetusian/crow-0.8b-countdown

## Resumen

corvex-0.8b es un adaptador LoRA entrenado mediante GRPO (Group Relative Policy Optimization) sobre el modelo base Qwen/Qwen3.5-0.8B, desarrollado por el usuario cetusian dentro de su colección "action fleet". El modelo está especializado en resolver puzles aritméticos del tipo Countdown: dados cuatro números y un objetivo, debe construir una expresión que use cada número exactamente una vez con operadores +, −, × y ÷ para alcanzar el objetivo. El problema que aborda es demostrar que el aprendizaje por refuerzo puede enseñar razonamiento aritmético a un modelo muy pequeño (0,8 mil millones de parámetros) en un único GPU y en poco más de una hora.

El resultado principal es un salto de precisión del 1,0 % al 69,5 % en 200 puzles held-out generados con semilla distinta, tras 80 pasos de GRPO sobre una NVIDIA L40S en 67 minutos. El adaptador usa LoRA con rango 16 y se distribuye como pesos PEFT en safetensors, lo que lo hace extremadamente ligero (el repositorio ocupa prácticamente 0 GB) y apto para despliegue en dispositivo.

La relevancia actual reside en su valor como demostración reproducible y de bajo coste del pipeline de RL para razonamiento: el kit completo (configuraciones, entorno, función de recompensa y walkthrough) está abierto bajo el motor surogate (Apache-2.0), lo que permite replicar el experimento o adaptarlo a otras tareas. No es un modelo de matemáticas general ni un asistente conversacional: es una unidad especializada y un banco de pruebas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido Qwen3.5 (DA-24): 24 capas en ritmo 3:1, 18 capas gated DeltaNet + 6 capas de atención completa, anchura 1024 |
| Parametros totales | 0,8 mil millones (modelo base); adaptador LoRA r16 sobre el base |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (respuestas de hasta 1536 tokens en entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos del adaptador en safetensors; el base admite las cuantizaciones habituales de Qwen3.5) |
| Idiomas soportados | inglés (declarado en la model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere el base Qwen/Qwen3.5-0.8B |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-0.8B emplea una arquitectura híbrida denominada DA-24 en la model card: 24 capas organizadas en un ritmo 3:1, con 18 capas de gated DeltaNet (memoria de ejecución rápida, tipo state-space lineal) y 6 capas de atención completa (la "mirada profunda hacia atrás"), con anchura de 1024. Sobre este base se aplica un adaptador LoRA de rango 16 entrenado con GRPO. El entrenamiento consistió en 80 pasos de GRPO en una única GPU NVIDIA L40S durante 67 minutos, con 16 puzles por paso y 8 rollouts por puzle, respuestas de hasta 1536 tokens y modo thinking desactivado.

La función de recompensa es binaria: vale 1 cuando la expresión dentro de `<answer>` usa exactamente los números dados y alcanza el objetivo, y 0 en caso contrario. Los datos no provienen de ningún dataset: los puzles se generan de forma sintética y son solubles por construcción. Una innovación destacable documentada por el autor es el hallazgo de que el presupuesto de tokens actúa como currículo: con un límite de 1024 tokens el modelo alcanzó el 61 % y luego cayó al 48,5 %, porque los intentos largos y cuidadosos se truncaban, puntuaban 0 y el modelo aprendía que pensar no compensa; con 1536 tokens siguió mejorando. El entrenamiento se realizó con el motor surogate, que coloca entrenador e inferencia en la misma tarjeta.

## Capacidades

- Resolución de puzles aritméticos Countdown: construir una expresión con cuatro números y un objetivo usando cada número exactamente una vez y los operadores +, −, × y ÷.
- Razonamiento aritmético explícito: escribe cada paso del cálculo, lo que permite seguir y auditar su procedimiento.
- Autoverificación: en los ejemplos de la model card comprueba el resultado antes de emitir la respuesta final.
- Generación de texto en inglés con modo thinking desactivado (todo el razonamiento es el que aprendió a escribir).
- No soporta tool calling ni function calling de forma declarada.
- No soporta agentes multi-paso ni razonamiento multi-turno más allá del puzle.
- Capacidades multilingües limitadas al inglés declarado.
- Termina el turno con `<|endoftext|>`; debe detenerse también en `<|im_end|>`.
- Sin capacidades de visión ni audio.

## Casos de uso

- Demostración didáctica de RL para razonamiento: reproducir el salto del 1 % al 69,5 % en una sola GPU en una hora permite mostrar de forma tangible cómo GRPO enseña a un modelo pequeño a razonar; es probablemente el ejemplo honesto más pequeño que existe.
- Oponente o tutor de puzles: como escribe cada paso, un estudiante puede seguir su procedimiento y detectar errores, lo que lo hace útil en entornos educativos de aritmética recreativa.
- Banco de pruebas para ideas propias de RL: cambiar la recompensa, el presupuesto de tokens o el schedule y observar qué se rompe; el propio autor documenta el "scar" del presupuesto de tokens descubierto así.
- Generación de datos sintéticos de razonamiento aritmético: sus trazas paso a paso pueden servir como datos de entrenamiento o evaluación para otros modelos pequeños.
- Evaluación de pipelines de RL end-to-end: el kit abierto de surogate permite validar infraestructura de entrenamiento (colocación de entrenador e inferencia, gestión de rollouts, truncado) con una tarea acotada y verificable.
- Prueba de despliegue en dispositivo: al ser un adaptador LoRA de 0,8B sobre un base pequeño, sirve para validar flujos de carga con `transformers` + `peft` y parada por tokens especiales en entornos de bajos recursos.
- Referencia de comparación en investigación sobre modelos pequeños: útil para contrastar si el RL mejora el razonamiento o solo la adherencia al formato de la recompensa.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados de forma independiente):

| Modelo / checkpoint | Countdown, 200 puzles held-out (accuracy) |
|---|---|
| Qwen3.5-0.8B base | 1,0 % |
| Paso 20 | 61,5 % |
| Paso 40 | 54,0 % |
| Paso 60 | 62,0 % |
| Paso 80 (corvex-0.8b) | 69,5 % |

Comprobación externa con `transformers` + `peft` sobre los primeros 24 puzles held-out: 0 % → 66,7 %. Decodificación greedy, mismo prompt y presupuesto que en entrenamiento, una sola ejecución. En la comprobación de 24 puzles, los de cuatro números resultan más difíciles (5 de 12 resueltos) que los de tres números (11 de 12). No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador LoRA es mínimo; el base de 0,8B en bfloat16 ocupa aproximadamente 1,6 GB de pesos, por lo que la inferencia completa cabe holgadamente en GPUs de consumo con 6-8 GB de VRAM.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060 12 GB, RTX 4060 Ti, RTX 4090) para inferencia; el entrenamiento original se realizó en una NVIDIA L40S.
- Cabe en GPU consumer: sí, con amplio margen; también es viable en CPU mediante cuantización del base.
- Opciones de despliegue: `transformers` + `peft` (documentado en la model card), servidor de surogate; el base Qwen3.5-0.8B admite los runners habituales (llama.cpp, Ollama, vLLM, TGI) una vez fusionado o cargado el adaptador.
- Latencia y throughput: no disponibles. El entrenamiento completo (80 pasos GRPO, 16 puzles × 8 rollouts) tardó 67 minutos en una L40S.
- Nota de despliegue: usar el system prompt del entorno `environments/countdown` de surogate con `enable_thinking=False` y detener la generación en `<|endoftext|>` y `<|im_end|>`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Resultado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| corvex-0.8b | 0,8B (LoRA r16) | no disponible | Countdown aritmético | 69,5 % (200 held-out) | Apache-2.0 | Hugging Face |
| mantix-0.8b (misma flota) | 0,8B | no disponible | Peticiones de teléfono → function calls | 85,3 % (desde 74,2 %) | Apache-2.0 | Hugging Face |
| sentrikat-0.8b (misma flota) | 0,8B | no disponible | Guard de política de contenido | 78,1 % (desde 54,4 %) | Apache-2.0 | Hugging Face |
| octorig-2b (misma flota) | 2B | no disponible | Agente sobre servidor MCP | 81,5 % (desde 48,4 %) | Apache-2.0 | Hugging Face |

No se dispone de comparativas con modelos de matemáticas generales de tamaño similar en la información proporcionada; las alternativas más cercanas son las otras unidades de la action fleet, que comparten base y metodología pero atacan tareas distintas.

## Limitaciones y advertencias

- Especialización estrecha: solo resuelve Countdown; no es un modelo de matemáticas general ni un asistente conversacional.
- Los puzles de cuatro números siguen siendo difíciles: 5 de 12 frente a 11 de 12 en los de tres números en la comprobación de 24 puzles.
- Un solo entrenamiento y una sola semilla: los resultados no están verificados de forma independiente y la variabilidad entre ejecuciones es desconocida.
- El presupuesto de tokens condiciona el comportamiento: truncar las respuestas largas degrada el rendimiento y puede enseñar al modelo a no razonar (documentado con el límite de 1024 tokens).
- Riesgo de alucinación aritmética fuera de distribución: el modelo puede producir expresiones que no usan los números dados o que no alcanzan el objetivo; la recompensa binaria no garantiza corrección fuera de los puzles de entrenamiento.
- Idiomas: solo inglés declarado; el system prompt y el formato de respuesta están en inglés.
- Licencia Apache-2.0: permite uso comercial, pero el modelo base Qwen3.5-0.8B tiene sus propios términos que deben respetarse.
- Requiere el base Qwen/Qwen3.5-0.8B y la librería PEFT; no es un checkpoint autónomo.
- El repositorio ocupa prácticamente 0 GB porque solo contiene el adaptador, no los pesos completos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cetusian/crow-0.8b-countdown
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Motor surogate (Apache-2.0): https://github.com/invergent-ai/surogate
- Entorno Countdown en surogate: https://github.com/invergent-ai/surogate/blob/main/environments/countdown/countdown.py
- Documentación del kit Countdown: https://docs.surogate.ai/engine/examples/kits/countdown/
- Perfil del autor: https://huggingface.co/cetusian
- Unidades relacionadas de la action fleet: https://huggingface.co/cetusian/pocket-atlas-0.8b, https://huggingface.co/cetusian/mantix-0.8b, https://huggingface.co/cetusian/sentrikat-0.8b, https://huggingface.co/cetusian/spinnex-0.8b, https://huggingface.co/cetusian/octorig-2b, https://huggingface.co/cetusian/sonorca-2b
