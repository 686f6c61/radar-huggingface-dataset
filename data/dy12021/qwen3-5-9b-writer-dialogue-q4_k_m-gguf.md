# dy12021/Qwen3.5-9B-Writer-Dialogue-Q4_K_M-GGUF

## Resumen

Qwen3.5-9B-Writer-Dialogue-Q4_K_M-GGUF es un ajuste fino del modelo base Qwen/Qwen3.5-9B-Base, desarrollado por el usuario dy12021, orientado de forma especifica a la generacion de lineas de dialogo en chino para personajes de videojuegos, ficcion audiovisual o interlocutores conversacionales. El modelo se presenta como un checkpoint derivado de un proceso de QLoRA por segmentos seguido de un paso de optimizacion de politica en linea (PPO) con un discriminador independiente que puntua candidatos bajo restricciones de tarea, y se distribuye unicamente en formato GGUF cuantizado Q4_K_M.

El artefacto publicado ocupa 5.681.010.560 bytes (aproximadamente 5,68 GB) y esta pensado para inferencia local con llama.cpp, con soporte de plantilla jinja y la posibilidad de desactivar el modo de razonamiento mediante `enable_thinking`. Su nicho es muy concreto: continuar un turno de conversacion indicando que personaje habla y a que linea previa responde, sin anadir narracion, acciones ni analisis. La licencia es Apache 2.0, lo que facilita su integracion en proyectos comerciales siempre que se respeten las notas de modificacion del autor.

La relevancia actual del modelo radica en que cubre un caso de uso poco atendido por los modelos generalistas: la generacion de dialogo corto, controlado y atribuido a un personaje dentro de una escena multi-interlocutor, con un formato de entrada numerado que permite referenciar explicitamente el turno al que se responde.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen/Qwen3.5-9B-Base); detalles internos no disponibles |
| Parametros totales | No disponible (el autor indica que el recuento de parametros no esta verificado y no debe inferirse del tamano de pesos) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible en la model card; el ejemplo de despliegue usa `-c 4096` |
| Tipos de cuantizacion | Q4_K_M (unica publicada en este repositorio) |
| Idiomas soportados | Chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B-Base y se ha ajustado mediante QLoRA por segmentos, con fusion posterior de los adaptadores y cuantizacion final a Q4_K_M. El checkpoint publicado corresponde a la etiqueta `scene-ppo-d1979`. Segun la model card, el entrenamiento incluye optimizacion de politica en linea (PPO) en la que un discriminador independiente, junto con restricciones de tarea, puntua candidatos generados para un mismo enunciado.

La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni la arquitectura interna del modelo base mas alla de su identificador. Tampoco se especifican innovaciones tecnicas adicionales como decodificacion especulativa o mecanismos de atencion lineal. El autor advierte que las cifras de entrenamiento publicadas en su repositorio de resultados corresponden al proyecto en su conjunto, no exclusivamente a este checkpoint, y que el servicio experimental empleado durante el entrenamiento incluia procesamiento adicional que no esta presente al cargar el GGUF directamente.

## Capacidades

- Generacion de texto en chino orientada a dialogo de personajes.
- Continuacion de una linea de conversacion indicando el personaje que responde y el numero de turno al que se replica.
- Soporte de escenas con multiples interlocutores mediante numeracion cronologica de las lineas.
- Modo de razonamiento desactivable mediante `enable_thinking: false` en la plantilla de chat.
- Compatibilidad con el endpoint `/v1/chat/completions` de llama-server (interfaz compatible con OpenAI).
- No se documentan capacidades de vision, audio, tool calling ni uso agentico en la informacion disponible.

## Casos de uso

- Generacion de dialogos para videojuegos: el modelo recibe una lista numerada de intervenciones previas y el identificador del personaje que debe hablar, y devuelve una unica linea de dialogo sin narracion ni acotaciones, lo que encaja con sistemas de dialogo ramificado donde cada nodo necesita una respuesta corta y atribuida.
- Escritura asistida de guiones: guionistas pueden introducir un intercambio previo entre personajes y pedir una replica para un personaje concreto, usando la numeracion para fijar a que turno se responde y mantener coherencia conversacional.
- Prototipado de NPC conversacionales en local: al distribuirse en GGUF Q4_K_M de 5,68 GB, puede ejecutarse en equipos de desarrollo sin GPU dedicada (con `-ngl 0`) o con GPU de consumo, lo que facilita iterar sobre personalidades de personaje antes de integrar un modelo mayor.
- Generacion de respuestas de chat con persona fija: el formato de system prompt permite fijar el tono y las restricciones de estilo (solo dialogo, sin analisis), util para asistentes con voz de personaje en aplicaciones de entretenimiento.
- Evaluacion de coherencia conversacional: investigadores pueden emplear el modelo como generador de candidatos de respuesta y comparar variantes con `temperature: 0`, ya que la model card documenta un ejemplo de decodificacion greedy reproducible.
- Filtrado y seleccion de lineas en pipelines de escritura: combinado con un discriminador externo, el modelo puede generar varias candidatas por turno y dejar que otro componente puntue cual encaja mejor con la escena, replicando el esquema PPO descrito en el entrenamiento.
- Creacion de datasets sinteticos de dialogo en chino: la numeracion de turnos y la restriccion de salida a una sola linea facilitan la generacion masiva de pares contexto-respuesta etiquetados por personaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye un ejemplo cualitativo de decodificacion greedy (`temperature: 0`, `max_tokens: 64`) en el que el modelo responde «我等你啊。» a la linea «我不是说不用等了吗？»; el propio autor advierte que se trata de una muestra unica y que no permite estimar tasas de exito.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo de pesos ocupa 5,68 GB; la model card indica que la inferencia requiere memoria adicional, aunque no cuantifica el total.
- GPU recomendadas: no disponibles en la informacion proporcionada. El ejemplo de despliegue usa `-ngl 99`, lo que descarga todas las capas a GPU si hay memoria suficiente.
- Cabe en GPU de consumo: si, siempre que se disponga de al menos el espacio de los pesos mas el margen de contexto y cache KV; el autor sugiere reducir `-ngl` cuando falte VRAM y usar `-ngl 0` para ejecucion integra en CPU.
- Opciones de despliegue: llama.cpp (version de prueba b13141 citada por el autor) mediante `llama-server`, con soporte de `--jinja` y endpoint compatible con `/v1/chat/completions`. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-9B-Writer-Dialogue-Q4_K_M-GGUF | No disponible | No disponible | Dialogo de personajes en chino (QLoRA + PPO) | Apache 2.0 | GGUF en Hugging Face |
| Qwen/Qwen3.5-9B-Base | No disponible | No disponible | Modelo base generalista en el que se basa este ajuste | No disponible en la informacion proporcionada | Hugging Face |
| Alternativas de ajuste fino para dialogo en chino | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes para comparar rendimiento con alternativas de la misma categoria; la unica referencia solida es el modelo base declarado por el autor.

## Limitaciones y advertencias

- El modelo solo declara soporte de chino; no hay evidencia de calidad en castellano ni en otros idiomas.
- Es un ajuste fino muy especializado en continuacion de dialogo: fuera de ese formato (por ejemplo, preguntas abiertas o tareas de codigo) su comportamiento no esta documentado y previsiblemente sera inferior al del modelo base.
- La model card reconoce que en el ejemplo publicado el modelo repite la idea del turno anterior, lo que puede percibirse como falta de avance en la conversacion.
- El recuento de parametros no esta verificado por el autor y no debe inferirse del tamano del archivo de pesos.
- El servicio experimental usado durante el entrenamiento incluia procesamiento adicional y exponia un endpoint `/v1/express` que no esta disponible al cargar el GGUF directamente; el comportamiento en produccion puede diferir del observado en entrenamiento.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible, pero aplicables por herencia del modelo base.
- Licencia Apache 2.0: permite uso comercial, pero deben conservarse el LICENSE y el NOTICE con las modificaciones indicadas por el autor.
- La cuantizacion Q4_K_M introduce perdida de precision respecto al checkpoint fusionado en precision completa, que no se publica en este repositorio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/dy12021/Qwen3.5-9B-Writer-Dialogue-Q4_K_M-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B-Base
- Repositorio del proyecto y registro de entrenamiento: https://github.com/dy12021/chinese-writer-skill
- Resultados y comparativa de escenas: https://github.com/dy12021/chinese-writer-skill/blob/main/RESULTS.md
- llama.cpp (releases, version de prueba b13141): https://github.com/ggml-org/llama.cpp/releases
