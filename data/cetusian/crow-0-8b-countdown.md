# cetusian/crow-0.8b-countdown

## Resumen

crow-0.8b-countdown es un adaptador LoRA entrenado mediante GRPO (Group Relative Policy Optimization) sobre el modelo base Qwen/Qwen3.5-0.8B. Lo desarrolla el usuario cetusian y resuelve una tarea muy concreta: el juego Countdown, en el que hay que alcanzar un numero objetivo combinando una serie de numeros dados, usando cada uno exactamente una vez y solo con las operaciones suma, resta, multiplicacion y division. El modelo base, con el modo de razonamiento desactivado, resuelve apenas el 1 % de los puzles; tras 80 pasos de RL, alcanza el 69,5 % sobre 200 puzles reservados.

La relevancia de esta ficha no esta en el rendimiento bruto, sino en el experimento: demuestra que el aprendizaje por refuerzo puede ensenar a un modelo de menos de mil millones de parametros a razonar paso a paso en texto plano antes de responder, sin dataset externo (los puzles se generan en el entorno y son solubles por construccion). El adaptador es pequeno (repo de 0,0 GB), se aplica sobre el modelo base con PEFT y se distribuye con licencia Apache-2.0.

El entrenamiento se hizo con el Surogate Engine en una sola GPU L40S, con 16 puzles por paso, 8 rollouts por puzle, respuestas de hasta 1.536 tokens, thinking desactivado y rango LoRA 16. La model card es explicita sobre las limitaciones: es un modelo de una sola tarea, entrenado en una unica ejecucion y con una sola semilla.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer decoder-only Qwen3.5-0.8B |
| Parametros totales | no disponible (modelo base de 0,8B; el adaptador LoRA es de rango 16) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (presupuesto de generacion de 1.536 tokens por respuesta) |
| Tipos de cuantizacion | no disponible (pesos del adaptador en safetensors; el base admite las cuantizaciones habituales de Qwen3.5-0.8B) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 16 sobre Qwen3.5-0.8B, un transformer decoder-only de la familia Qwen3.5. El entrenamiento usa GRPO con un reward binario: 1 si la expresion dentro de las etiquetas answer usa exactamente los numeros dados y equivale al objetivo, 0 en caso contrario. Los puzles se generan en el entorno (3 o 4 numeros, objetivo entero entre 1 y 999), de modo que todos son solubles por construccion; entrenamiento y evaluacion usan semillas distintas.

La innovacion tecnica mas destacable es el hallazgo sobre el presupuesto de tokens: una primera ejecucion limitada a 1.024 tokens alcanzo el 61 % y luego cayo al 48,5 %, porque los intentos largos se truncaban antes de la respuesta, puntuaban 0 y el modelo aprendia que razonar no compensa. Con 1.536 tokens el rendimiento siguio mejorando hasta el final. El entrenamiento completo son 80 pasos en una L40S (67 minutos), con 16 puzles x 8 rollouts por paso y thinking desactivado.

## Capacidades

- Generacion de texto con razonamiento paso a paso en texto plano antes de emitir la respuesta final.
- Resolucion del juego Countdown: combinar 3 o 4 numeros con suma, resta, multiplicacion y division para alcanzar un objetivo entero.
- Descomposicion explicita del calculo (lista de operaciones intermedias) seguida de la expresion final dentro de etiquetas answer.
- Funcionamiento con thinking desactivado (enable_thinking=False) y prompt de sistema especifico del entorno.
- No soporta tool calling, agentes, vision, audio ni capacidades multilingues declaradas; es un adaptador de tarea unica.

## Casos de uso

- Investigacion sobre RL para razonamiento: banco de pruebas controlado para estudiar como GRPO induce cadenas de razonamiento en modelos pequenos, con reward verificable y sin dataset externo.
- Validacion de infraestructura de entrenamiento: el ejemplo sirve para probar el motor Surogate (grpo-colocate) en una sola GPU antes de escalar a modelos mayores.
- Generacion de datos sinteticos de razonamiento: usar las trazas correctas del modelo como ejemplos de cadena de pensamiento para destilar en otros modelos.
- Evaluacion de tecnicas de decodificacion y presupuesto de tokens: replicar el experimento de truncado (1.024 frente a 1.536 tokens) para medir el impacto en el aprendizaje.
- Educacion y demostracion: ilustrar en un taller o articulo como un modelo de 0,8B pasa del 1 % al 69,5 % en una tarea aritmetica concreta.
- Pruebas de integracion PEFT/transformers: el adaptador es un caso minimo para verificar la carga con PeftModel y la configuracion de tokens de parada (im_end y endoftext).

## Benchmarks y rendimiento

| Modelo / checkpoint | Puzles resueltos (200 reservados) |
|---|---|
| Qwen3.5-0.8B base | 1,0 % |
| crow-0.8b-countdown, 20 pasos | 61,5 % |
| crow-0.8b-countdown, 40 pasos | 54,0 % |
| crow-0.8b-countdown, 60 pasos | 62,0 % |
| crow-0.8b-countdown, 80 pasos | 69,5 % |

Comprobacion externa con transformers + peft sobre los primeros 24 puzles reservados: 0 % antes, 66,7 % despues. Desglose en esa muestra: 11 de 12 puzles de tres numeros resueltos y 5 de 12 de cuatro numeros. Decodificacion greedy, mismo prompt y presupuesto que en entrenamiento, una sola ejecucion. No se han publicado resultados en benchmarks estandar (MMLU, GSM8K, HumanEval) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el modelo base de 0,8B en bfloat16 ocupa aproximadamente 1,6 GB; con el adaptador LoRA el incremento es minimo. Cabe holgadamente en cualquier GPU consumer con 8 GB o mas.
- GPU recomendadas: cualquier RTX 3060/4060 o superior para inferencia; el entrenamiento documentado se hizo en una NVIDIA L40S.
- Despliegue: transformers + peft (ejemplo oficial de la model card), servidor Surogate; compatible con vLLM, TGI o llama.cpp tras fusionar el adaptador con el modelo base y convertir a GGUF.
- Latencia y throughput: no disponibles. Como referencia de coste de entrenamiento, 80 pasos en 67 minutos en una L40S con 16 puzles x 8 rollouts por paso.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| crow-0.8b-countdown | 0,8B + LoRA r16 | no disponible | Countdown (69,5 %) | Apache-2.0 | Hugging Face, 15 descargas |
| Qwen3.5-0.8B base | 0,8B | no disponible | Generica (1 % en Countdown) | Apache-2.0 | Hugging Face |
| DeepSeek-R1-Distill-Qwen-1.5B | 1,5B | no disponible | Razonamiento general | MIT | Hugging Face |

No se dispone de datos de benchmarks comparables entre estos modelos en la informacion proporcionada; la comparacion se limita a parametros, licencia y disponibilidad.

## Limitaciones y advertencias

- Solo resuelve Countdown; no es un modelo de matematicas general ni un asistente conversacional.
- Aproximadamente el 30 % de los puzles siguen siendo incorrectos, concentrados en los de cuatro numeros (5 de 12 en la comprobacion externa).
- Entrenado en una unica ejecucion y con una sola semilla; no hay evidencia de robustez estadistica.
- El rendimiento depende del presupuesto de tokens: por debajo de 1.536 tokens el modelo puede truncar el razonamiento y degradarse.
- Requiere el prompt de sistema del entorno Countdown y thinking desactivado; fuera de esa configuracion el comportamiento no esta garantizado.
- El adaptador termina el turno con el token endoftext, por lo que hay que configurar ambos tokens de parada (im_end y endoftext) en la generacion.
- Riesgo de alucinacion aritmetica: el modelo puede escribir una expresion cuyo valor no coincide con el objetivo.
- Licencia Apache-2.0 permite uso comercial, pero el valor practico fuera de investigacion es muy limitado.

## Enlaces

- Hugging Face: https://huggingface.co/cetusian/crow-0.8b-countdown
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Repositorio Surogate Engine: https://github.com/invergent-ai/surogate
- Entorno Countdown: https://github.com/invergent-ai/surogate/blob/main/environments/countdown/countdown.py
- Configuraciones del kit: https://github.com/invergent-ai/surogate/blob/main/examples/kits/countdown
- Documentacion paso a paso: https://docs.surogate.ai/engine/examples/kits/countdown/
