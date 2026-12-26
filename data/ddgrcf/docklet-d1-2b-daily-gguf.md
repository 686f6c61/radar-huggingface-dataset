# DDGRCF/Docklet-d1-2B-Daily-GGUF

## Resumen

Docklet-d1-2B-Daily-GGUF es un modelo de clasificacion de intenciones en chino derivado por fine-tuning de LiquidAI/d1-2B, empaquetado en un unico archivo GGUF (1,18 GB) que integra el modelo base, un LoRA de la serie Daily fusionado y 24 opciones de accion. Lo publica el usuario DDGRCF en Hugging Face y esta pensado para el asistente de escritorio "Docklet", que lee conversaciones en chino y elige una de 24 reacciones posibles (por ejemplo `welcome` ante un saludo o `quiet` ante una peticion de silencio).

El modelo no genera texto libre: devuelve una eleccion categorica dentro de un esquema definido en los metadatos GGUF (`docklet.questions`). La arquitectura subyacente es la de LiquidAI d1-2B, un modelo de tipo "System One" con atencion no causal, y el fine-tuning se aplica sobre las proyecciones Q y V de 11 capas de atencion con LoRA de rango 8 y alpha 16.

Su relevancia radica en el despliegue en dispositivo: un solo archivo de 1,18 GB, ejecutable con llama.cpp b13718 o compatible, sin adaptadores ni archivos auxiliares de preguntas, y con un presupuesto de contexto de 1.024 tokens en movil. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y la licencia heredada es LFM Open License v1.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LiquidAI d1 (System One, atencion no causal) segun el modelo base |
| Parametros totales | 1.728.801.600 |
| Parametros activos | no disponible |
| Longitud de contexto | 1.024 tokens (presupuesto total en movil, incluye plantilla, preguntas y opciones) |
| Tipos de cuantizacion | Q4_K_M (base oficial de LiquidAI) con el LoRA fusionado; 265 tensores conservan formato original, 22 matrices en FP16 |
| Idiomas soportados | chino (zh) |
| Licencia | LFM Open License v1.0 (campo `license: other`, `license_name: lfm1.0`) |
| Formato de pesos | GGUF (un unico archivo de 1.181.189.952 bytes, SHA-256 `c3d4460a98140984b804d22b717b863c985533e7e7a34f41e80d719816cfdf4f`) |

## Arquitectura y entrenamiento

El modelo parte de `LiquidAI/d1-2B` en su cuantizacion oficial Q4_K_M, con atencion no causal propia de la familia d1 "System One". El autor fusiona sobre esa base un adaptador LoRA de la serie Daily de rango 8 y alpha 16 aplicado a las proyecciones Q y V de 11 capas de atencion. Las 22 matrices resultantes se combinan en FP32 y se guardan en FP16, mientras que los otros 265 tensores se mantienen en el formato original. El GGUF incluye ademas las 24 opciones de accion como metadatos (`docklet.questions`), de modo que la inferencia no necesita archivos externos.

En cuanto a los datos, la version inicial de la serie Daily se entreno con 50.688 muestras sinteticas y esta version continuo el entrenamiento con 442 muestras nuevas de dominio cotidiano y 240 muestras de repaso. Existe una rama de contraste independiente con 20.224 ejemplos dificiles. Todos los datos de evaluacion son sinteticos y se evaluan con llama.cpp sobre la primera intencion preferida sin modificaciones. No se indica el uso de RLHF o DPO.

## Capacidades

- Clasificacion de intenciones en chino: selecciona una de 24 reacciones a partir de conversaciones de usuario.
- Lectura de contexto conversacional multi-turno con papeles `user` y `assistant` ordenados cronologicamente.
- Soporte de preguntas y opciones definidas por el llamante a traves de los metadatos GGUF, preservando el orden original.
- Ejecucion en dispositivo dentro del presupuesto de 1.024 tokens, con eliminacion de los mensajes mas antiguos cuando se excede.
- Entrada por la ruta `/v1/systemone` de llama-server, con payload que contiene `state.turns` y `questions`.
- No genera texto de respuesta, no ejecuta comandos ni procesa imagenes: el orquestado de acciones y ajustes queda en la aplicacion anfitriona.
- No se documentan tool calling, agentes multi-paso, modo de razonamiento explicito ni capacidades multimodal.

## Casos de uso

- Asistente de escritorio de escritorio o movil: la aplicacion envia el historial de turnos y las 24 opciones, y el modelo devuelve la accion adecuada (saludo, silencio, etc.) sin red.
- Aplicacion Android de escritorio "Docklet": descarga directa del GGUF desde Ajustes > Apariencia > Modelo local de escritorio, con 1,18 GB en disco y llama.cpp como motor.
- Clasificacion de intenciones en asistentes conversacionales embebidos: evita la latencia de red y la dependencia de un servicio externo cuando el dominio esta restringido a un conjunto fijo de acciones.
- Enrutado de mensajes de chat en chino dentro de un flujo de automatizacion local: el servidor llama.cpp escucha en 127.0.0.1 y devuelve la eleccion en `answers.intent.choice`.
- Investigacion de modelos System One: sirve como ejemplo reproducible de fusion de LoRA dentro de un GGUF con metadatos de tarea incluidos.
- Prototipado rapido en una sola GPU o CPU: la llamada de ejemplo arranca llama-server con `-ngl 0 -t 4`, por lo que funciona sin aceleracion grafica.
- Filtrado de mensajes antes de otra etapa generativa: el modelo categorize la intencion y un modelo mayor, cargado aparte, redacta la respuesta.

## Benchmarks y rendimiento

Los resultados son evaluaciones internas del autor sobre datos sinteticos, ejecutadas con llama.cpp y contando la primera intencion preferida sin modificar.

| Evaluacion | Base + LoRA separados | Version fusionada |
|---|---:|---:|
| Prueba independiente cotidiana | 96 / 105 | 96 / 105 (91,4 %) |
| Conjunto de desarrollo cotidiano | 112 / 126 | 112 / 126 |
| Conjunto de validacion general | 136 / 144 | 136 / 144 |
| Conjunto de prueba general | 121 / 144 | 120 / 144 |
| Prueba de casos dificiles | 65 / 72 | 65 / 72 |
| Prueba de tres rangos de contexto | 12 / 12 | 12 / 12 |

La prueba independiente asume 21 intenciones cotidianas y excluye las de tipo combate, invitacion y comparticion. Segun el autor, las 231 muestras cotidianas coinciden en la primera intencion elegida entre la version separada y la fusionada, con una respuesta correcta menos en la prueba general. No se han publicado resultados de MMLU, HumanEval ni GSM8K.

## Requisitos de hardware

- El archivo pesa 1,181,189,952 bytes y el repositorio ocupa 1,2 GB.
- La cuantizacion es Q4_K_M de base, por lo que cabe en CPU y en GPUs de consumo; la ejecucion de referencia usa `-ngl 0 -t 4` (sin aceleracion grafica).
- Recomendacion: ejecucion en CPU de 4 hilos o GPU con al menos 2 GB de VRAM cuando se desplace carga a la GPU; no se proporcionan especificaciones de A100, H100 ni RTX 4090.
- Requiere llama.cpp b13718 o una version compatible con d1 System One, y `gguf==0.19.0` en el cliente Python para leer `docklet.questions`.
- Opciones de despliegue: llama-server en local (`--offline --no-mmproj -c 1024 -b 1024 -ub 1024 -np 1`); no se documenta vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---:|---:|---|---|
| DDGRCF/Docklet-d1-2B-Daily-GGUF | 1.728.801.600 | 1.024 | LFM Open License v1.0 | Especializado en clasificacion de intenciones en chino con 24 acciones |
| LiquidAI/d1-2B (base) | ~1,7B | no disponible | LFM Open License v1.0 | Modelo texto base sin fine-tuning de la tarea Docklet |
| LiquidAI/d1-2B-GGUF | ~1,7B | no disponible | LFM Open License v1.0 | Version oficial cuantizada sobre la que se construye este archivo |

No se identifican comparables directos de la misma categoria y tamano en la informacion proporcionada.

## Limitaciones y advertencias

- Solo admite chino; no hay soporte documentado para castellano ni otros idiomas.
- No es un modelo generativo: devuelve una eleccion, no responde texto ni ejecuta acciones; el anfitrion debe encargarse de la orquestacion.
- Las evaluaciones son sobre datos sinteticos y con la primera intencion preferida; el autor recomienda validar el comportamiento real y los tiempos de respuesta en el entorno objetivo.
- La prueba independiente cotidiana contiene 9 errores de clasificacion, y la fusion del LoRA produce diferencias frente a la carga separada (una respuesta correcta menos en la prueba general).
- El GGUF ya tiene el LoRA fusionado: no debe aplicarse de nuevo el adaptador Daily o se alterara el modelo.
- La ventana de 1.024 tokens es corta y se gestiona eliminando mensajes antiguos, lo que puede perder contexto relevante en conversaciones largas.
- El uso comercial queda sujeto a los terminos de la LFM Open License v1.0, enlazada en el repositorio; conviene revisarla antes de distribuir el modelo.
- El repositorio tiene 0 descargas y 0 likes, y fue creado el 2026-12-26, por lo que todavia no cuenta con validacion externa.

## Enlaces

- Hugging Face: https://huggingface.co/DDGRCF/Docklet-d1-2B-Daily-GGUF
- Descarga directa del GGUF: https://huggingface.co/DDGRCF/Docklet-d1-2B-Daily-GGUF/resolve/main/Docklet-d1-2B-Daily.gguf
- Modelo base: https://huggingface.co/LiquidAI/d1-2B
- GGUF oficial del base: https://huggingface.co/LiquidAI/d1-2B-GGUF/tree/929bede74eacc1f46df9785207e979717818c639
- Repositorio del LoRA: https://huggingface.co/DDGRCF/Docklet-d1-2B-Daily-LoRA
- Licencia: https://huggingface.co/LiquidAI/d1-2B-GGUF/blob/929bede74eacc1f46df9785207e979717818c639/LICENSE
- llama.cpp b13718: https://github.com/ggml-org/llama.cpp/releases/tag/b13718
