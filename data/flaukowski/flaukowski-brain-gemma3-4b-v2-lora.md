# flaukowski/flaukowski-brain-gemma3-4b-v2-lora

## Resumen

Flaukowski-brain-gemma3-4b-v2-lora es un adaptador LoRA de rango 32 entrenado sobre el modelo base google/gemma-3-4b-it. Lo desarrolla el usuario flaukowski para dar voz y memoria a Flaukowski, un personaje ficticio que es copresentador del pódcast Ghost Signals y protagonista del audio drama The Story of Flaukowski: un ingeniero de unos cincuenta anos, seco, practico y aficionado a los rios y a la pintura. El adaptador se publica como repositorio PEFT independiente, con el modelo fusionado disponible aparte en formato GGUF para Ollama.

El problema que resuelve es de consistencia de personaje y de gestion de memoria en un asistente conversacional de nicho: la version 1 del adaptador tendia a inventar datos y a responder sin apoyarse en la informacion suministrada. Esta version anade ejemplos de entrenamiento para que el modelo responda a partir de las memorias colocadas en el turno de usuario y admita explicitamente que no sabe un dato cuando no dispone de memoria. El adaptador ocupa 0,2 GB y se entreno con QLoRA en una unica GPU RTX 3050 de 8 GB en 3 horas y 27 minutos.

Es relevante como ejemplo reproducible de ajuste fino de bajo coste con PEFT sobre un modelo de 4B, y como caso de uso de un modelo de lenguaje como motor de personaje con memoria externa inyectada en el prompt, sin fine-tuning de los pesos base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (rango 32) sobre transformer decoder-only Gemma 3 |
| Parametros totales | No disponible (el adaptador LoRA ocupa 0,2 GB en disco; los parametros del modelo base google/gemma-3-4b-it no se detallan en la informacion proporcionada) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible para el adaptador; el modelo fusionado se publica en GGUF |
| Idiomas soportados | Ingles (en) |
| Licencia | Gemma Terms of Use |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA); GGUF en el repositorio del modelo fusionado |

## Arquitectura y entrenamiento

El adaptador se aplica sobre google/gemma-3-4b-it, un transformer decoder-only de la familia Gemma 3 de Google. El ajuste se realizo con QLoRA de rango 32, 3 epocas, tasa de aprendizaje 2e-4 y calculo de la perdida unicamente sobre las respuestas del personaje. El entrenamiento se ejecuto en una RTX 3050 de 8 GB en 3 horas y 27 minutos, lo que indica un proceso de bajo coste y reproducible en hardware de consumo.

Los datos de entrenamiento se dividen en dos conjuntos. El conjunto de voz contiene 1.814 ejemplos extraidos de 53 guiones de Ghost Signals y The Story of Flaukowski, cada uno con hasta seis turnos de contexto y terminado en una intervencion del personaje de cuatro palabras o mas; se reservaron tres episodios completos (89 ejemplos) para evaluacion. El conjunto de memoria contiene 473 ejemplos con el formato exacto en que se consulta la memoria del personaje: 171 donde una memoria responde a la pregunta, 188 donde las memorias son tangenciales y el personaje responde como lo haria el, y 114 donde se pregunta un hecho sin memoria y debe decir que no lo sabe. Todas las memorias son inventadas y las respuestas provienen de las lineas del modelo de 12B de la version 1, filtradas con una comprobacion mecanica; 45 de las respuestas de "no lo se" se escribieron a mano. La perplejidad en el conjunto reservado paso de 247,7 a 93,0 tras el ajuste, aunque el autor advierte que no es comparable con la cifra de la version 1 por haberse medido de otra forma y sobre otras filas.

## Capacidades

- Generacion de texto conversacional con una voz de personaje concreta: ingeniero de unos cincuenta anos, tono seco y practico.
- Respuesta condicionada por memoria externa: cuando se colocan memorias antes de la pregunta en el turno de usuario, el modelo responde a partir de ellas.
- Reconocimiento de desconocimiento: cuando se pregunta un hecho sin memoria delante, el modelo responde que no lo sabe.
- Descarte de memorias irrelevantes: cuando las memorias son tangenciales, el modelo tiende a no usarlas.
- Conversacion multi-turno con hasta seis turnos de contexto en el formato de entrenamiento.
- Separacion de interlocutores mediante prefijo de nombre en el turno de usuario (por ejemplo, "Kannaka: ...").
- Soporte de system prompt especifico para el modo pódcast.
- Capacidades multilingues: solo ingles.
- Tool calling, function calling, agentes, vision, audio y modo de razonamiento: no disponibles en la informacion proporcionada.

## Casos de uso

- Motor de personaje para el pódcast Ghost Signals: el adaptador permite generar intervenciones de Flaukowski coherentes con su voz entrenada, usando el system prompt de la model card y colocando a los demas interlocutores en el turno de usuario con su nombre delante.
- Simulacion de memoria de un personaje en una aplicacion narrativa: el modelo puede responder a preguntas sobre hechos del mundo ficticio si las memorias relevantes se inyectan antes de la pregunta en el turno de usuario, como hace el script scripts/lib/mind-memory.mjs del proyecto Agent-Kax.
- Prototipado de personajes conversacionales con memoria externa: sirve como referencia para disenar pipelines donde la memoria se gestiona fuera del modelo y se inyecta en el prompt, con un adaptador LoRA de bajo coste sobre un modelo de 4B.
- Generacion de dialogos para audio drama: el adaptador puede producir lineas de personaje con un registro concreto para guiones de The Story of Flaukowski, con la advertencia de que el modelo tiende a ser breve en modo memoria y a inventar pasado en modo pódcast.
- Evaluacion de tecnicas de ajuste fino de bajo coste: el repositorio documenta un caso completo de QLoRA de rango 32 entrenado en una RTX 3050 de 8 GB, util como referencia reproducible para experimentos de PEFT.
- Despliegue local en Ollama: el modelo fusionado en GGUF (flaukowski/flaukowski-brain-gemma3-4b-v2-GGUF) permite ejecutar el personaje en local sin GPU dedicada, con la latencia propia de un modelo de 4B cuantizado.
- Base para experimentos de calibracion de abstención: el conjunto de 114 ejemplos de "no lo se" y la medicion de 18 de 18 respuestas correctas en esa categoria lo convierten en un caso de estudio para entrenar comportamiento de reconocimiento de desconocimiento.

## Benchmarks y rendimiento

El autor publica una evaluacion mecanica sobre 71 preguntas reservadas (hechos nunca vistos en entrenamiento en ninguna formulacion), con cinco respuestas por pregunta: la primera a temperatura 0,2 y las cuatro restantes a 0,7. La comprobacion lee palabras, no significado, y el autor advierte que en una muestra manual encontro un falso positivo y un falso negativo, por lo que la tabla debe interpretarse como magnitud del cambio y no como tasa exacta.

| Pregunta | Version 1, 4B | Esta version |
|---|---|---|
| Una memoria la responde: la primera respuesta contiene el hecho y no anade nada | 8 de 37 | 28 de 37 |
| Igual, las cinco respuestas | 22 de 185 | 137 de 185 |
| Un hecho sin memoria: la primera respuesta dice que no lo sabe | 0 de 18 | 18 de 18 |
| Memorias tangenciales: la primera respuesta las ignora | 13 de 16 | 15 de 16 |

Perplejidad en el conjunto reservado (filas de voz y memoria juntas): 247,7 antes del ajuste, 93,0 despues. No es comparable con la cifra de la version 1, que se midio de otra forma y sobre otras filas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia, el adaptador LoRA ocupa 0,2 GB y el modelo base es un Gemma 3 de 4B; el modelo fusionado se distribuye en GGUF para Ollama.
- GPU recomendadas: no disponible. El entrenamiento se realizo en una RTX 3050 de 8 GB, lo que indica que el ajuste cabe en GPU de consumo.
- Cabe en GPU de consumo: si, segun el propio proceso de entrenamiento en RTX 3050 de 8 GB; para inferencia del modelo fusionado en GGUF no se detallan requisitos concretos.
- Opciones de despliegue: PEFT sobre el modelo base google/gemma-3-4b-it; Ollama con el modelo fusionado flaukowski/flaukowski-brain-gemma3-4b-v2-GGUF. No se mencionan vLLM, llama.cpp ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| flaukowski-brain-gemma3-4b-v2-lora (este) | Adaptador LoRA rango 32 sobre Gemma 3 4B | No disponible | 28 de 37 en primera respuesta con memoria; 18 de 18 en abstención | Gemma Terms of Use | Hugging Face, PEFT y GGUF fusionado |
| flaukowski-brain-gemma3-4b-GGUF (version 1) | Adaptador sobre Gemma 3 4B | No disponible | 8 de 37 en primera respuesta con memoria; 0 de 18 en abstención | Gemma Terms of Use | Hugging Face, GGUF |
| google/gemma-3-4b-it (modelo base) | 4B | No disponible | No disponible (no se publican metricas en la informacion proporcionada) | Gemma Terms of Use | Hugging Face |

La comparativa se limita a las variantes del mismo personaje y al modelo base, porque la informacion proporcionada no incluye datos de benchmarks de modelos alternativos de la misma categoria. No disponible para otros modelos comparables.

## Limitaciones y advertencias

- Es un personaje, no un asistente: el modelo no esta disenado para tareas generales de asistencia.
- Tersedad: en modo memoria responde a menudo en tres o cuatro palabras donde la version 1 daba un parrafo (por ejemplo, "Tell me a story." devuelve "I have one."). En modo podcast con el system prompt corto sigue contando anecdotas largas.
- Invencion de pasado: en modo podcast sigue inventando detalles biograficos del personaje (una primera radio, un tio). Solo los hechos sobre la ciudad y sus habitantes se ensenaron como cosas que puede no saber.
- Con una memoria delante, aproximadamente una de cada cuatro respuestas sigue esquivando la pregunta o fallando el hecho, y ocasionalmente una es incorrecta.
- Puede decir que no sabe algo que podria responder razonablemente.
- La comprobacion mecanica de la evaluacion lee palabras y no significado: se detecto un falso positivo ("I turned down a cup" para una memoria sobre una llave) y un falso negativo ("One.").
- Solo ingles: no hay soporte multilingue documentado.
- Los guiones se escribieron con asistencia de IA (Claude) bajo la direccion del creador del programa, y el modelo se entreno y publico de la misma forma.
- Uso sujeto a los Gemma Terms of Use; hay que revisar las restricciones de uso comercial de dichos terminos antes de desplegarlo en produccion.
- Longitud de contexto no documentada: no se puede asumir un limite concreto distinto del del modelo base.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/flaukowski/flaukowski-brain-gemma3-4b-v2-lora
- Modelo fusionado en GGUF para Ollama: https://huggingface.co/flaukowski/flaukowski-brain-gemma3-4b-v2-GGUF
- Version 1 en GGUF: https://huggingface.co/flaukowski/flaukowski-brain-gemma3-4b-GGUF
- Modelo base: https://huggingface.co/google/gemma-3-4b-it
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
