# BurnyCoder/occam-rl-chain-accuracy-seed43

## Resumen

occam-rl-chain-accuracy-seed43 es un adaptador LoRA de tipo PEFT entrenado mediante aprendizaje por refuerzo sobre el modelo base Qwen/Qwen3.5-0.8B. Lo publica el usuario BurnyCoder bajo licencia Apache 2.0 y forma parte de una serie de experimentos exploratorios del proyecto occams-razor-reinforcement-learning-llm-as-a-judge, orientado a estudiar el entrenamiento con RL y evaluacion mediante LLM-as-a-judge en tareas de aritmetica encadenada ("chain sum").

El adaptador resuelve un problema concreto de investigacion: verificar si el refuerzo por recompensa de correccion en sumas de varios terminos produce mejoras medibles en la precision final tras un numero reducido de actualizaciones. Segun la model card, la semilla 43 completo 64 actualizaciones en 4,9 minutos de entrenamiento, con un pico de memoria GPU libre minima muestreada de 5613 MiB.

Su relevancia es metodologica mas que de producto: documenta de forma transparente metricas de entrenamiento (245/256 respuestas correctas, 255/256 de precision estricta en sumas de cuatro terminos), el numero de tensores modificados (192) y fenomenos como respuestas con numeros etiquetados erroneos junto a uno correcto en 6 de 8 grupos ambiguos. El repositorio pesa 0,1 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen/Qwen3.5-0.8B |
| Parametros totales | no disponible (modelo base de 0,8B; adaptador LoRA, cuantia no especificada) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (heredada del modelo base, no especificada en la ficha) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT); libreria peft |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA (Low-Rank Adaptation) aplicado sobre Qwen/Qwen3.5-0.8B, un transformer autoregresivo denso de aproximadamente 800 millones de parametros. El entrenamiento se realizo con aprendizaje por refuerzo en 64 actualizaciones durante 4,9 minutos, sin que se registre ningun juicio de muestras por LLM-as-a-judge ("no samples were judged"). La recompensa se baso en la correccion de la respuesta final en tareas de suma encadenada.

La model card reporta 252/256 respuestas con envio valido, 248/256 con el ultimo entero correcto bajo un diagnostico laxo, 245/256 correctas y una precision estricta de 255/256 en sumas de cuatro terminos. En 8 de los 64 grupos hubo variacion en la recompensa, pero la prima ("bonus paid") no se pago en ninguna ocasion (0/256). De 8 grupos con exito y fallo estricto simultaneos, 6 incluian un entero etiquetado erroneo junto a uno correcto, lo que senala inconsistencias entre el razonamiento desplegado en el texto y la etiqueta de respuesta. Se modificaron 192 tensores.

El ejemplo retenido ("first held-out example") muestra el formato esperado: descomposicion paso a paso en lineas encerradas en dolares y respuesta final encapsulada en la etiqueta answer seguida de un token de fin de turno.

## Capacidades

- Generacion de texto con razonamiento aritmetico paso a paso en sumas encadenadas de varios terminos.
- Produccion de respuestas con una etiqueta estructurada de respuesta final (etiqueta answer) que facilita la evaluacion automatica.
- Resolucion de sumas con enteros con signo (restas y sumas combinadas).
- El adaptador no incorpora capacidades nuevas apreciables mas alla de las del modelo base Qwen/Qwen3.5-0.8B.
- Soporte de tool calling / function calling: no disponible (heredado del modelo base, no documentado aqui).
- Capacidades de agente y razonamiento multi-paso: no disponibles documentadas.
- Capacidades multilingues: no disponibles; la model card esta en ingles.

## Casos de uso

- Evaluacion experimental de RL: sirve como punto de comparacion reproducible (semilla 43) dentro del proyecto occams-razor-reinforcement-learning-llm-as-a-judge frente a otros adaptadores.
- Verificacion de cadenas aritmeticas: procesar sumas de varios terminos con descomposicion intermedia, permitiendo comprobar cada paso y la etiqueta final.
- Investigacion sobre fidelidad del razonamiento: analizar los casos donde el texto contiene un intego erroneo junto a uno correcto (6 de 8 grupos reportados) para estudiar disparidades entre trazado y respuesta.
- Generacion de datos sinteticos de razonamiento aritmetico con soluciones estructuradas para entrenar o validar otros modelos.
- Base para estudios de memoria y coste computacional: el registro de 5613 MiB minimos de memoria GPU libre sirve para dimensionar experimentos similares.
- Prototipado de evaluadores por reglas: el formato con etiqueta answer permite construir validadores automaticos sencillos sin juez LLM.

## Benchmarks y rendimiento

| Metrica | Correctness 43 |
|---|---|
| Respuestas correctas | 245/256 |
| Respuestas con envio valido | 252/256 |
| Ultimo entero correcto (diagnostico laxo) | 248/256 |
| Precision estricta, sumas de cuatro terminos | 255/256 |
| Grupos con recompensa variable | 8/64 |
| Prima pagada | 0/256 |
| Grupos con prima variable | 0/64 |
| Entre correctas, gradiente > 0 | 64/64 |
| Tensores modificados | 192 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Los datos anteriores son metricas internas del procedimiento RL, no comparables con benchmarks publicos.

## Requisitos de hardware

- Memoria GPU durante el entrenamiento reportado: 5613 MiB minimos de memoria libre muestreada, lo que implica que el adaptador se entrena en tarjetas consumer con 8 GB o mas (por ejemplo, RTX 3060 Ti, RTX 3070, RTX 4060 Ti o superiores).
- Inferencia: al tratarse de un adaptador LoRA sobre un modelo de 0,8B, las necesidades son modestas; no se documentan cuantizaciones ni VRAM exacta de inferencia. Admitiria cuantizacion 16 bits en tarjetas con ~2 GB de VRAM (rango no verificado en la ficha).
- GPU recomendadas para el entrenamiento: cualquiera con al menos 6 GB de VRAM libre segun el registro; no se documentan A100/H100 ni rendimiento en ellas.
- Opciones de despliegue: se requiere peft y transformers para cargar el adaptador junto con Qwen/Qwen3.5-0.8B. No se documenta soporte de vLLM, Ollama, llama.cpp ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros base | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| occam-rl-chain-accuracy-seed43 | Qwen3.5-0.8B (LoRA) | no disponible | apache-2.0 | Hugging Face, 0 descargas | Adaptador RL en aritmetica encadenada |
| Qwen/Qwen3.5-0.8B | 0,8B | no disponible | no disponible aqui | Hugging Face | Modelo base sobre el que se aplica el adaptador |
| Otros adaptadores de la serie occam-rl | Qwen3.5-0.8B | no disponible | apache-2.0 | Repositorios de BurnyCoder | Comparativas recogidas en el informe del experimento |

No se dispone de datos de rendimiento de alternativas verificados en la informacion proporcionada, por lo que la comparativa de rendimiento queda como "no disponible".

## Limitaciones y advertencias

- No ha habido evaluacion mediante LLM-as-a-judge ("no samples were judged"); las metricas son heuristica de cadena.
- En 6 de 8 grupos con exito y fallo estricto se detecto un entero etiquetado erroneo junto a uno correcto, lo que indica riesgo de incoherencia entre el razonamiento de texto y la etiqueta de respuesta.
- La prima de recompensa no se pago nunca (0/256), asi que el efecto del componente de prima no esta validado.
- Se trata de una semilla exploratoria (seed 43) con 64 actualizaciones y 4,9 minutos de entrenamiento, sin garantia de robustez ni repetibilidad.
- No se documenta soporte multilingue; el idioma de los ejemplos es ingles y el dominio se limita a sumas encadenadas.
- Licencia Apache 2.0 heredada del modelo base; conviene revisar los terminos de Qwen/Qwen3.5-0.8B para uso comercial en el despliegue final.
- El repositorio registra 0 descargas y 0 likes y se creo el mismo dia del registro; no hay evidencia de uso en produccion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/BurnyCoder/occam-rl-chain-accuracy-seed43
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Protocolo del experimento (amendment 005): https://github.com/BurnyCoder/occams-razor-reinforcement-learning-llm-as-a-judge/blob/main/reports/amendment-005-chain-sum.md
- Comparativas del experimento: https://github.com/BurnyCoder/occams-razor-reinforcement-learning-llm-as-a-judge/blob/main/reports/experiments/chain/experiment.md
