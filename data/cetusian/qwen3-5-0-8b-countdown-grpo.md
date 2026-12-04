# cetusian/qwen3.5-0.8b-countdown-grpo

## Resumen

El modelo `cetusian/qwen3.5-0.8b-countdown-grpo` es un adaptador LoRA entrenado mediante GRPO (Group Relative Policy Optimization) sobre el modelo base Qwen/Qwen3.5-0.8B. Lo desarrolla el usuario cetusian y su proposito es demostrar que el aprendizaje por refuerzo puede ensenar a un modelo pequeno a razonar paso a paso en una tarea acotada: el juego Countdown, que consiste en alcanzar un numero objetivo combinando una lista de numeros con sumas, restas, multiplicaciones y divisiones, usando cada numero exactamente una vez.

El modelo resuelve un problema concreto de razonamiento: el modelo base, con el modo de pensamiento desactivado, apenas acierta el 1% de 200 puzles reservados. Tras 80 pasos de GRPO en una sola GPU, el adaptador alcanza el 69,5% de acierto, aprendiendo a plantear combinaciones intermedias, calcularlas y verificarlas antes de emitir la respuesta final. Es relevante porque muestra, con un modelo de 0,8 mil millones de parametros y un presupuesto de computo modesto (67 minutos en una L40S), que el RL puede inducir conductas de razonamiento en texto plano sin necesidad de un modelo grande.

Se distribuye como adaptador PEFT (LoRA de rango 16) bajo licencia Apache-2.0, requiere cargar el modelo base por separado y esta pensado como banco de pruebas del motor Surogate, no como un modelo de matematicas de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Qwen3.5-0.8B) con adaptador LoRA |
| Parametros totales | no disponible (modelo base de 0,8 B; el adaptador LoRA es de rango 16) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (presupuesto de generacion de 1.536 tokens en entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos del adaptador en safetensors; el base admite las cuantizaciones habituales de Qwen) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3.5-0.8B, un transformer decoder-only de 0,8 mil millones de parametros. El entrenamiento usa GRPO con LoRA de rango 16, sin modo de pensamiento (thinking off), con 16 puzles y 8 rollouts por paso, respuestas de hasta 1.536 tokens y decodificacion greedy en evaluacion. La recompensa es binaria: 1 si la expresion dentro de las etiquetas answer usa exactamente los numeros dados y equivale al objetivo, 0 en caso contrario.

Los puzles se generan en el propio entorno, de modo que no hay dataset externo ni licencia de datos que considerar, y cada puzle es resoluble por construccion (3 o 4 numeros, objetivo entero entre 1 y 999). Entrenamiento y evaluacion usan semillas distintas. El entrenamiento completo son 80 pasos en una sola GPU L40S, con un coste de 67 minutos. Una innovacion destacable del experimento es el hallazgo sobre el presupuesto de tokens: con un limite de 1.024 tokens el modelo alcanzaba el 61% y caia al 48,5%, porque los intentos largos se truncaban antes de la respuesta y recibian recompensa 0; con 1.536 tokens siguio mejorando hasta el final.

## Capacidades

- Razonamiento aritmetico acotado: resuelve puzles Countdown combinando numeros con suma, resta, multiplicacion y division.
- Razonamiento en texto plano: descompone el problema en pasos intermedios antes de dar la respuesta final.
- Autoverificacion: calcula combinaciones parciales y comprueba el resultado antes de emitir la expresion final.
- Generacion de texto: tarea principal del pipeline (text-generation).
- No soporta tool calling ni function calling de forma documentada.
- No soporta agentes ni razonamiento multi-paso general fuera del dominio Countdown.
- Capacidades multilingues: no documentadas.
- Modo de pensamiento: se usa con thinking desactivado; no se documenta un modo thinking nativo en el adaptador.

## Casos de uso

- Investigacion sobre RL para razonamiento: sirve como caso reproducible para estudiar como GRPO induce cadenas de razonamiento en modelos pequenos, con configuracion y entorno publicados en el repositorio de Surogate.
- Banco de pruebas de infraestructura de entrenamiento: util para validar pipelines de GRPO con LoRA en una sola GPU y comparar curvas de recompensa entre pasos.
- Evaluacion de tecnicas de decodificacion y presupuesto de tokens: permite reproducir el efecto del truncado en la calidad del razonamiento y ajustar limites de generacion.
- Docencia y divulgacion: ejemplo didactico de como un modelo base falla en una tarea aritmetica y como el RL corrige la conducta sin cambiar el modelo base.
- Experimentos de destilacion o comparacion de adaptadores: al ser un adaptador PEFT ligero, se puede cargar y descargar rapidamente sobre el base para comparar variantes.
- Pruebas de integracion con `transformers` y `peft`: el propio autor verifica el adaptador fuera del motor de entrenamiento con estas librerias, lo que lo hace util como caso de prueba de despliegue.

## Benchmarks y rendimiento

| Modelo / paso | Puzles resueltos (200 reservados) |
|---|---|
| Qwen3.5-0.8B base | 1,0% |
| Tras 20 pasos GRPO | 61,5% |
| Tras 40 pasos GRPO | 54,0% |
| Tras 60 pasos GRPO | 62,0% |
| Tras 80 pasos GRPO | 69,5% |

Comprobacion externa con `transformers` + `peft` sobre los primeros 24 puzles reservados: 0% antes, 66,7% despues. En esa misma comprobacion, 11 de 12 puzles de tres numeros se resolvieron y 5 de 12 de cuatro numeros. La caida en el paso 40 es real segun el autor y se recupero despues.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al tratarse de un modelo base de 0,8 B con adaptador LoRA, cabe holgadamente en GPUs de consumo.
- GPU de entrenamiento documentada: una sola NVIDIA L40S (67 minutos para 80 pasos).
- GPU recomendadas para inferencia: cualquier GPU consumer reciente (por ejemplo, RTX 4090 o superiores) es suficiente por el tamano del base; no se documentan requisitos minimos.
- Cabe en GPU consumer: si, dado el tamano del modelo base.
- Opciones de despliegue: `transformers` + `peft` (documentado por el autor), servidor de Surogate (que gestiona los tokens de parada); no se documentan vLLM, llama.cpp, Ollama ni TGI para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen3.5-0.8b-countdown-grpo | 0,8 B (base) + LoRA r16 | no disponible | Adaptador GRPO para Countdown | Apache-2.0 | Hugging Face |
| Qwen3.5-0.8B (base) | 0,8 B | no disponible | Modelo generalista | no disponible en la informacion | Hugging Face |
| Alternativas de razonamiento matematico de 0,8 B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de modelos comparables en la informacion proporcionada, por lo que la comparativa se limita al modelo base y al adaptador.

## Limitaciones y advertencias

- Dominio restringido: solo resuelve puzles Countdown; no es un modelo de matematicas general.
- Tasa de error elevada: alrededor del 30% de los puzles siguen siendo incorrectos, concentrados en los de cuatro numeros.
- Un solo entrenamiento y una sola semilla: los resultados no estan replicados.
- Requiere cargar el modelo base Qwen3.5-0.8B por separado, con la licencia y condiciones que este imponga.
- Necesita el system prompt del entorno Countdown y `enable_thinking=False`; fuera de ese contexto el comportamiento no esta garantizado.
- El adaptador termina el turno con el token de fin de texto, por lo que hay que configurar la parada en ambos tokens (`<|im_end|>` y `<|endoftext|>`); el servidor de Surogate ya lo hace.
- Riesgo de alucinacion aritmetica: el modelo puede emitir expresiones cuyo valor no coincide con el objetivo, especialmente en problemas de cuatro numeros.
- Sesgos conocidos: no documentados.
- Restricciones de licencia: Apache-2.0 permite uso comercial del adaptador, pero el uso del modelo base queda sujeto a su propia licencia.

## Enlaces

- Hugging Face: https://huggingface.co/cetusian/qwen3.5-0.8b-countdown-grpo
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Repositorio del motor Surogate: https://github.com/invergent-ai/surogate
- Entorno Countdown: https://github.com/invergent-ai/surogate/blob/main/environments/countdown/countdown.py
- Configuraciones del kit Countdown: https://github.com/invergent-ai/surogate/blob/main/examples/kits/countdown
- Documentacion del ejemplo: https://docs.surogate.ai/engine/examples/kits/countdown/
