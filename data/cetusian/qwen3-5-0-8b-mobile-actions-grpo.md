# cetusian/qwen3.5-0.8b-mobile-actions-grpo

## Resumen

El modelo `cetusian/qwen3.5-0.8b-mobile-actions-grpo` es un adaptador LoRA entrenado mediante GRPO (Group Relative Policy Optimization) sobre el modelo base Qwen/Qwen3.5-0.8B. Lo desarrolla el usuario cetusian y resuelve un problema muy concreto: convertir peticiones en lenguaje natural sobre acciones de un telefono movil en llamadas a funciones estructuradas (tool calls) que el dispositivo pueda ejecutar. El dominio de entrenamiento es el dataset google/mobile-actions, con siete herramientas definidas (linterna, ajustes de Wi-Fi, eventos de calendario, mapas, correo, contactos, entre otras).

La relevancia del modelo es doble. Por un lado, demuestra que un modelo de tan solo 0,8 mil millones de parametros puede alcanzar un 85,3% de exact match en 961 peticiones retenidas tras solo 20 pasos de GRPO, partiendo de un 74,2% del modelo base. Por otro lado, es un ejemplo reproducible de entrenamiento por refuerzo con recompensa binaria sobre una GPU unica (L40S, aproximadamente 60 minutos), lo que lo convierte en una referencia practica para quienes quieran adaptar modelos pequenos a tareas de function calling con recursos limitados.

El adaptador se distribuye en formato PEFT/safetensors con licencia Apache-2.0, se usa junto al modelo base Qwen3.5-0.8B y esta pensado para inferencia con `transformers` + `peft` o con el motor Surogate. No es un modelo generalista: su utilidad esta acotada al conjunto de herramientas del dataset y a la formulacion de peticiones similar a la de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer decoder-only Qwen3.5-0.8B; entrenamiento GRPO |
| Parametros totales | No disponible (adaptador LoRA de rango 16 sobre un modelo base de 0,8B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen3.5-0.8B) |
| Tipos de cuantizacion | No disponible (el adaptador se publica en safetensors; el modelo base admite las cuantizaciones que soporte Qwen3.5-0.8B) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3.5-0.8B, un transformer decoder-only de la familia Qwen3.5. El entrenamiento utiliza GRPO con LoRA de rango 16, 32 peticiones por paso con 8 rollouts por peticion, respuestas de hasta 256 tokens y modo de pensamiento desactivado. La recompensa es binaria: 1 solo cuando la lista ordenada de nombres de funciones y la lista ordenada de argumentos coinciden exactamente con la respuesta de referencia, siguiendo la regla de exact match del cuaderno oficial de Google para el dataset. No hay recompensa parcial.

El dataset google/mobile-actions (CC-BY-4.0) contiene 8.693 peticiones de entrenamiento y 961 de evaluacion sobre siete herramientas. El entrenamiento se ejecuto con el motor Surogate (Apache-2.0) mediante el comando `surogate grpo-colocate` en una sola GPU L40S, alcanzando el paso 20 en aproximadamente 60 minutos. La evaluacion se realiza antes del paso 0 y en el paso 20. Un detalle relevante: entrenar hasta el paso 40 empeoro el resultado (83,8% frente a 85,3%), lo que sugiere sobreajuste o degradacion temprana con esta configuracion.

## Capacidades

- Generacion de tool calls estructuradas: transforma peticiones en lenguaje natural en llamadas a funciones con argumentos, para siete herramientas concretas (linterna, Wi-Fi, calendario, mapas, correo, contactos y otras del dataset).
- Resolucion de peticiones compuestas: maneja peticiones de dos acciones encadenadas, el principal punto de fallo del modelo base.
- Preservacion de detalles en argumentos: mantiene informacion contextual como ubicaciones o titulos que el modelo base tendia a abreviar.
- Function calling con esquema de herramientas: se le pasan las herramientas mediante `tools=` en `apply_chat_template`.
- Modo sin razonamiento explicito: se usa con `enable_thinking=False`; no se ha validado el comportamiento con el modo de pensamiento activado.
- Capacidades multilingues: no disponibles (no se documentan).
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Asistentes de voz en movil: el adaptador traduce ordenes habladas ("enciende la linterna y ponme el mapa de la biblioteca") en llamadas ejecutables por el sistema operativo, con una tasa de exact match del 85,3% en el conjunto de evaluacion, adecuada para un primer paso de parsing que luego puede confirmarse con el usuario.
- Automatizacion de tareas del dispositivo en apps de productividad: crear eventos de calendario con titulo y fecha/hora a partir de una frase, manteniendo el detalle completo que el usuario proporciona.
- Prototipado de agentes de funcion calling en entornos con recursos limitados: al ser un modelo de 0,8B con adaptador LoRA, cabe en GPUs de consumo y permite iterar rapidamente sobre el diseno de herramientas y prompts.
- Investigacion en RLHF/GRPO: sirve como caso reproducible de entrenamiento por refuerzo con recompensa binaria sobre una GPU unica, util para estudiar el efecto del numero de pasos y del tamano de lote en tareas de exact match.
- Enrutamiento de comandos en interfaces de domotica o automocion: mapear peticiones a un conjunto fijo de funciones del dispositivo con argumentos tipados.
- Generacion de datos sinteticos de tool calling: usar el adaptador como generador de ejemplos de llamadas correctas para aumentar datasets de entrenamiento de modelos mayores.
- Evaluacion comparativa de tecnicas de adaptacion: medir la ganancia de GRPO frente a fine-tuning supervisado en tareas de function calling de dominio cerrado.

## Benchmarks y rendimiento

Los unicos datos publicados son los del autor, medidos como exact match sobre las 961 peticiones retenidas y con decodificacion greedy:

| Modelo / configuracion | Exact match (961 peticiones) |
|---|---|
| Qwen3.5-0.8B base | 74,2% |
| Adaptador tras 20 pasos GRPO | 85,3% |
| Adaptador tras 40 pasos GRPO | 83,8% |

Comprobacion externa con `transformers` + `peft` sobre las primeras 48 peticiones retenidas:

| Modelo / configuracion | Exact match (48 peticiones) |
|---|---|
| Qwen3.5-0.8B base | 72,9% |
| Adaptador tras 20 pasos | 89,6% |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al tratarse de un adaptador LoRA sobre un modelo de 0,8B, la huella es la del modelo base mas el adaptador. En bfloat16 el modelo base ocupa del orden de 1,6 GB de pesos, por lo que la inferencia cabe holgadamente en GPUs de consumo.
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM para el modelo base en bfloat16 o cuantizado; el entrenamiento documentado se realizo en una L40S.
- Cabe en GPU de consumo: si, previsiblemente en tarjetas como RTX 3060, RTX 4060, RTX 4090 y similares, aunque el autor no publica cifras concretas.
- Opciones de despliegue: `transformers` + `peft`, y el motor Surogate (`surogate serve` con adaptadores en tiempo de ejecucion). No se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles. El autor solo indica que el entrenamiento de 20 pasos tarda unos 60 minutos en una L40S.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de alternativas en la informacion proporcionada, por lo que la comparacion cuantitativa no esta disponible. Cualitativamente:

| Modelo | Parametros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|
| cetusian/qwen3.5-0.8b-mobile-actions-grpo | 0,8B (base) + LoRA r16 | No disponible | Adaptador GRPO para tool calling en movil | Apache-2.0 |
| Qwen/Qwen3.5-0.8B (base) | 0,8B | No disponible | Modelo generalista | No disponible en la informacion |
| Alternativas de function calling de mayor tamano | No disponible | No disponible | No disponible | No disponible |

La unica comparacion con datos es frente al propio modelo base, que pasa de 74,2% a 85,3% de exact match.

## Limitaciones y advertencias

- Dominio cerrado: solo cubre las siete herramientas del dataset google/mobile-actions; anadir una herramienta nueva requiere nuevas filas de entrenamiento.
- Fechas relativas: las fechas se resuelven respecto a la fecha del system prompt del dataset, no a la fecha real de ejecucion.
- Exact match estricto: un argumento con una palabra de mas cuenta como incorrecto, lo que penaliza variaciones validas en produccion.
- Varianza entre ejecuciones: el autor advierte de uno o dos puntos de variacion entre semillas; el resultado proviene de una sola ejecucion y una sola semilla.
- Sobreajuste temprano: entrenar hasta el paso 40 reduce el rendimiento, lo que indica que la configuracion es sensible al numero de pasos.
- Riesgo de alucinacion: no se documenta una evaluacion especifica; al ser un modelo pequeno y especializado, es esperable que genere llamadas plausibles pero incorrectas fuera de distribucion.
- Sesgos: no documentados.
- Idiomas: no se especifican; el dataset esta en ingles, por lo que el rendimiento en castellano no esta validado.
- Uso comercial: la licencia Apache-2.0 del adaptador lo permite, pero conviene verificar la licencia del modelo base Qwen3.5-0.8B, que no se detalla en la informacion disponible.
- Modo de pensamiento: el adaptador se entreno y evaluo con el modo de pensamiento desactivado; su comportamiento con etiquetas think activadas no esta validado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cetusian/qwen3.5-0.8b-mobile-actions-grpo
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Dataset: https://huggingface.co/datasets/google/mobile-actions
- Motor Surogate: https://github.com/invergent-ai/surogate
- Configuraciones del ejemplo: https://github.com/invergent-ai/surogate/blob/main/examples/kits/phone
- Documentacion del ejemplo: https://docs.surogate.ai/engine/examples/kits/phone/
- Adaptadores en tiempo de ejecucion: https://github.com/invergent-ai/surogate/blob/main/docs/inference/serving-models.md
