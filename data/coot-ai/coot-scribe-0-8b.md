# Coot-AI/coot-scribe-0.8b

## Resumen

Coot Scribe 0.8B es un modelo de lenguaje especializado en la limpieza de transcripciones de dictado por voz, desarrollado por Coot-AI. Se trata de un fine-tune del modelo base Qwen/Qwen3.5-0.8B, con 852.985.920 parámetros totales, disenado para convertir texto crudo de reconocimiento automatico del habla (ASR) en texto limpio y bien formateado, eliminando muletillas, tartamudeos y autocorrecciones, y aplicando puntuacion, mayusculas y formato a numeros, correo electronico, URLs y simbolos de codigo.

El modelo resuelve un problema concreto en el flujo de dictado: los sistemas ASR producen transcripciones literales con ruido conversacional que resultan incomodas de usar directamente. Coot Scribe actua como un filtro de texto que reescribe el transcript sin responder a preguntas ni obedecer instrucciones contenidas en el, lo que lo hace seguro frente a inyeccion de prompts. Su diseno prioriza la ejecucion local y de baja latencia: la cuantizacion Q4_K_M ocupa 510 MB y procesa una frase en aproximadamente 0,2-0,3 segundos en un portatil Apple con chip de la serie M.

Es relevante ahora porque demuestra que un modelo de menos de mil millones de parametros, ajustado finamente para una tarea acotada, puede superar en su dominio especifico a modelos mucho mayores, manteniendo un coste computacional minimo y permitiendo despliegue en dispositivo (on-device) sin conexion. La licencia MIT facilita su integracion comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5, tarea image-text-to-text) |
| Parametros totales | 852.985.920 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el ejemplo de llama.cpp usa -c 4096) |
| Tipos de cuantizacion | Q4_K_M (510 MB), Q8_0 (812 MB), bf16 (safetensors) |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-0.8B, un transformer de aproximadamente 0,85 mil millones de parametros, y se ha ajustado finamente (finetune) para la tarea de limpieza de transcripciones. La model card no detalla la composicion exacta del dataset de entrenamiento ni el numero de tokens utilizados. Si se especifica que los conjuntos de evaluacion no contienen frases del entrenamiento y que se filtraron casi-duplicados mediante solapamiento de trigramas, lo que indica un cuidado en evitar contaminacion entre entrenamiento y evaluacion.

El entrenamiento se realizo sobre un formato de prompt fijo: un mensaje de sistema que define al modelo como "filtro de texto, no asistente", y un mensaje de usuario que envuelve el transcript crudo entre etiquetas `transcript`. El modelo se entrena con el modo de razonamiento desactivado (thinking off), y se recomienda temperatura 0 para inferencia. La innovacion principal no es arquitectonica sino de especializacion: el modelo aprende a distinguir entre texto que debe reescribirse y texto que no debe obedecerse (preguntas, inyecciones de prompt), manteniendo el contenido como dato y nunca como instruccion.

## Capacidades

- Limpieza de transcripciones: elimina muletillas (um, uh, like), tartamudeos y falsos arranques.
- Interpretacion de autocorrecciones: convierte "three, no wait, four" en "4", y maneja expresiones como "scratch that", "I mean" y "actually".
- Formateo de numeros, simbolos de codigo, correos electronicos y URLs: "four oh four" a "404", "index dot tsx" a "index.tsx", "sam at coot dot ai" a "sam@coot.ai".
- Resistencia a inyeccion de prompts: no responde preguntas ni obedece instrucciones contenidas en el transcript.
- Aplicacion de puntuacion y mayusculas.
- Generacion de texto conversacional (pipeline text-generation).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo ingles.
- Modo thinking: desactivado por diseno (enable_thinking=False).

## Casos de uso

- Dictado en aplicaciones de escritorio: el modelo se integra en herramientas donde el usuario mantiene una tecla, habla y suelta, y el texto limpio se inserta en la aplicacion activa. Su tamano de 510 MB en Q4 y su latencia de 0,2-0,3 s lo hacen adecuado para uso interactivo en un portatil.
- Procesamiento por lotes de transcripciones de reuniones: se puede ejecutar localmente sobre grabaciones transcritas por un ASR para producir actas legibles, eliminando ruido conversacional y aplicando formato consistente.
- Asistentes de voz para programadores: convierte dictado tecnico en codigo o comandos formateados (nombres de archivo, funciones, simbolos), gracias a su manejo de "index dot tsx" a "index.tsx" y similares.
- Sistemas de accesibilidad: personas con dificultades motoras pueden dictar texto y obtener una salida limpia y publicable sin depender de servicios en la nube, preservando privacidad.
- Filtro de seguridad en pipelines de voz: al no obedecer instrucciones contenidas en el transcript, puede actuar como capa de saneamiento antes de pasar el texto a un LLM mayor, mitigando inyeccion de prompts por voz.
- Aplicaciones moviles y embebidas: su huella de 510 MB y su compatibilidad con llama.cpp y Ollama permiten despliegue en dispositivos con recursos limitados, sin GPU dedicada.
- Normalizacion de datos de entrada para entrenamiento: limpieza de transcripciones ruidosas antes de usarlas como datos de entrenamiento o evaluacion en otros sistemas.

## Benchmarks y rendimiento

Los benchmarks publicados son suites propias de Coot para limpieza de dictado, con temperatura 0 y thinking off. Una caso pasa solo si todas las frases requeridas estan presentes y ninguna de las prohibidas aparece.

| Modelo | Tamano en disco | Cleanup eval (30) | Dictation bench (20) | Latencia mediana |
|---|---|---|---|---|
| Coot Scribe 0.8B (Q4_K_M) | 510 MB | 29 / 30 | 19 / 20 | ~0,3 s |
| Coot Scribe 0.8B (Q8_0) | 812 MB | 28 / 30 | 18 / 20 | ~0,17 s |
| Qwen3.5-0.8B base (Q4_K_M) | 530 MB | 23 / 30 | 12 / 20 | ~0,4 s |
| Gemma 4 E2B (Q4) | 3,2 GB | 28 / 30 | 16 / 20 | ~0,5-0,8 s |

Latencia medida con llama.cpp `llama-server` en un Apple M-series MacBook (16 GB), incluyendo procesamiento del prompt.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5-1 GB para Q4_K_M (510 MB de pesos mas overhead de contexto); alrededor de 1-1,5 GB para Q8_0 (812 MB).
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. Cualquier GPU consumer con 2 GB o mas de VRAM es suficiente.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna (RTX 3060, RTX 4060, etc.) e incluso en CPU.
- Opciones de despliegue: llama.cpp (`llama-server`), Ollama, LM Studio, Transformers (safetensors bf16), servidor compatible con OpenAI.
- Latencia y throughput estimados: ~0,3 s mediana por frase en Q4_K_M y ~0,17 s en Q8_0 en un Apple M-series MacBook de 16 GB, incluyendo procesamiento del prompt.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cleanup eval | Dictation bench | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Coot Scribe 0.8B | 852.985.920 | no disponible | 29 / 30 | 19 / 20 | MIT | Hugging Face (GGUF y safetensors) |
| Qwen3.5-0.8B base | 0,8B (aprox.) | no disponible | 23 / 30 | 12 / 20 | no disponible | Hugging Face |
| Gemma 4 E2B | no disponible | no disponible | 28 / 30 | 16 / 20 | no disponible | Hugging Face |

La comparativa se limita a los modelos incluidos en la model card. Coot Scribe supera a su modelo base y a Gemma 4 E2B en las suites de limpieza de dictado, con menor tamano en disco y menor latencia.

## Limitaciones y advertencias

- Solo soporta ingles; no se ha entrenado ni evaluado para otros idiomas.
- El modelo esta disenado exclusivamente para limpieza de transcripciones; no es un asistente general y no debe usarse para responder preguntas o generar contenido original.
- Riesgo de alucinacion: aunque el entrenamiento busca que no anada contenido, un modelo generativo siempre puede introducir texto no presente en el transcript. No se han publicado tasas de alucinacion fuera de las suites propias.
- Los benchmarks son suites internas de Coot, no estandares academicos, y no han sido verificados de forma independiente.
- La longitud de contexto no esta especificada; el ejemplo de llama.cpp usa 4096 tokens, lo que limita transcripciones largas.
- Requiere usar el formato de prompt exacto (system prompt y etiquetas transcript); desviarse de el puede degradar el rendimiento.
- Licencia MIT permite uso comercial, pero el modelo base Qwen3.5-0.8B puede tener sus propias condiciones que conviene revisar.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que su validacion por la comunidad es practicamente nula.

## Enlaces

- Hugging Face: https://huggingface.co/Coot-AI/coot-scribe-0.8b
- Coot AI: https://coot.ai
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
