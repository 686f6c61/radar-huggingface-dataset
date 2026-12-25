# litert-community/KLM-1.6-Chat

## Resumen

KLM-1.6-Chat en formato LiteRT-LM es una conversión del modelo de chat de 99 millones de parámetros de MinimaLabs, empaquetada en un único archivo `KLM-1.6-Chat_int8.litertlm` de 111 MB (111.163.776 bytes) para su ejecución en dispositivo con la librería litert-lm. El modelo original combina capas Gated DeltaNet-2 (un mecanismo de estado recurrente) con capas de atención clásicas, una arquitectura híbrida pensada para reducir el coste de inferencia en contextos largos.

La relevancia de esta ficha radica en que permite ejecutar un modelo conversacional completo en CPU de dispositivos móviles y portátiles sin GPU: el autor de la conversión lo probó con LiteRT-LM 0.20.1 sobre la CPU de un Pixel 8a y de un Mac M4 Max, obteniendo respuestas coherentes en preguntas cortas. Es un caso práctico de despliegue "on-device" con pesos en int8 y activaciones en float32, con un contexto recortado a 4.096 tokens frente a los 32.768 del modelo original.

No se trata de un lanzamiento de MinimaLabs, sino de una cuantización comunitaria publicada por litert-community bajo la misma licencia Apache 2.0 del modelo base. Su interés principal es la portabilidad: un solo archivo, una sola dependencia (`litert-lm`) y ejecución en CPU, a cambio de una ventana de contexto menor y de los caveats propios de una conversión int8.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: capas Gated DeltaNet-2 (estado recurrente) y capas de atención |
| Parametros totales | 99 M (modelo original); cuantizado a int8 en el archivo .litertlm |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens en este archivo (32.768 en el modelo original) |
| Tipos de cuantizacion | int8 en pesos, float32 en activaciones |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | litertlm (archivo único `KLM-1.6-Chat_int8.litertlm`, 111.163.776 bytes) |

## Arquitectura y entrenamiento

El modelo base, KLM-1.6-Chat de MinimaLabs, es un transformer híbrido de 99 millones de parámetros que intercala capas Gated DeltaNet-2 con capas de atención. Las capas Gated DeltaNet-2 mantienen un estado recurrente que comprime el historial de la conversación, lo que explica tanto la ventana de 32.768 tokens del modelo original como la necesidad de gestionar el estado entre conversaciones en LiteRT-LM. Al ser un modelo recurrente, el estado no se reconstruye solo a partir del prompt: hay que reinicializarlo explícitamente por conversación.

La versión publicada aquí es una cuantización int8 de pesos con activaciones float32, generada a partir de la revisión `8fb7672a` del modelo original y con una receta de conversión documentada en el repositorio `john-rocky/hf-to-litertlm` (sección "KLM-1.6-Chat"). La plantilla de chat es la original con dos modificaciones: una para que LiteRT-LM pueda renderizarla y otra para que, al escribir el historial en el prompt, elimine los bloques de razonamiento cerrados de cada mensaje del asistente (incluido el que aparece después del último mensaje del usuario, que el original conserva). No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO en la información proporcionada.

## Capacidades

- Generación de texto conversacional en inglés, con respuestas cortas y directas (por ejemplo, "The capital of France is Paris.").
- Modo de razonamiento por defecto: la respuesta empieza con el razonamiento del modelo, que termina con la etiqueta de cierre think, antes de la respuesta final; la etiqueta de apertura think la coloca la plantilla de chat al final del prompt. Se puede desactivar con `--thinking false`.
- Memoria conversacional multi-turno: en una prueba de tres turnos que empezaba con "My name is Sam and I like hiking." y terminaba con "What is my name?", tanto el archivo int8 en el Pixel 8a como el modelo original respondieron como si fueran Sam.
- Decodificación controlable: por defecto muestreo con top-p 0,9, temperatura 0,7 y top-k 50 (igual que `generate()` del original); con `--top-k 1` se obtiene decodificación greedy.
- Ejecución en CPU en dispositivos móviles y portátiles mediante LiteRT-LM, sin dependencia de GPU.
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni matemáticas avanzadas en la información disponible.

## Casos de uso

- Asistentes conversacionales en dispositivo móvil: el archivo pesa 111 MB y corre en la CPU de un Pixel 8a con LiteRT-LM 0.20.1, por lo que permite un chatbot local sin conexión para consultas de dominio acotado y respuestas cortas dentro de los 4.096 tokens de contexto.
- Aplicaciones de escritorio o portátiles sin GPU: en un Mac M4 Max el modelo respondió correctamente a preguntas factuales, lo que sirve para prototipos de chat offline en equipos de desarrollo.
- Chat multi-turno con memoria de sesión: las pruebas de tres turnos muestran que el modelo mantiene datos aportados por el usuario (nombre, aficiones), útil para formularios conversacionales y toma de datos guiada.
- Clasificación y extracción de texto corto: generación de respuestas breves en inglés como resúmenes de una frase o reformulaciones, con decodificación greedy (`--top-k 1`) para resultados deterministas.
- Banchs de pruebas de inferencia en CPU: el modelo sirve como referencia ligera para validar pipelines de LiteRT-LM, plantillas de chat y gestión de estado recurrente en integraciones propias.
- Evaluación de cuantización int8 frente a float32: el propio autor documenta una comparativa (6/8 aciertos en int8 frente a 5/8 del float32 original en 8 preguntas cortas), lo que lo convierte en un caso de estudio para medir el impacto de la cuantización en modelos pequeños.
- Educación y demos: la instalación se reduce a `pip install litert-lm==0.20.1` y un comando de ejecución, adecuado para talleres sobre despliegue en dispositivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de evaluación es una comprobación cualitativa del autor: en 8 preguntas cortas con decodificación greedy en CPU, el modelo int8 acertó 6 y el original float32 5; una compilación float32 del mismo grafo reprodujo character for character la respuesta final del original en las 8 preguntas, lo que atribuye las diferencias a la cuantización int8.

| Prueba | KLM-1.6-Chat int8 (litertlm) | KLM-1.6-Chat float32 (original) |
|---|---|---|
| 8 preguntas cortas, greedy, CPU | 6 aciertos | 5 aciertos |
| 3 turnos, retención del nombre | Correcta (Pixel 8a) | Correcta |
| MMLU, HumanEval, GSM8K | no disponible | no disponible |

## Requisitos de hardware

- Inferencia verificada en CPU: CPU de un Pixel 8a y CPU de un Mac M4 Max con LiteRT-LM 0.20.1 y Python 3.10 o superior.
- VRAM estimada: no aplica en el modo CPU documentado; el archivo ocupa 111 MB y los pesos son int8 con activaciones float32.
- GPU: en el Pixel 8a con LiteRT-LM 0.20.1 el backend GPU falló al crear el motor (`Failed to modify graph with delegate`); se debe usar `--backend cpu`. No hay datos sobre otros backends.
- Cabe holgadamente en cualquier dispositivo con 111 MB de almacenamiento libre, incluidos móviles de gama media.
- Despliegue: litert-lm 0.20.1 (`litert-lm run --from-huggingface-repo litert-community/KLM-1.6-Chat KLM-1.6-Chat_int8.litertlm --backend cpu`). No se documentan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles; únicamente se indica que las pruebas se hicieron en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Estado |
|---|---|---|---|---|---|---|
| KLM-1.6-Chat (litert-community, este archivo) | 99 M | 4.096 | en | Apache 2.0 | litertlm int8 | Disponible (273 descargas) |
| KLM-1.6-Chat (MinimaLabs, original) | 99 M | 32.768 | en | Apache 2.0 | no disponible | Disponible |
| Otros modelos de 100 M para on-device | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han encontrado en la información proporcionada otras alternativas comparables de la misma categoría y tamaño para establecer una comparativa más amplia.

## Limitaciones y advertencias

- Contexto recortado: la ventana es de 4.096 tokens, no los 32.768 del original; el prompt, los tokens que añade la plantilla de chat y la respuesta deben caber juntos.
- Solo inglés: el campo de idioma es `en`; no hay datos sobre competencia multilingüe.
- Cuantización int8: introduce diferencias numéricas respecto al modelo float32 (6 aciertos frente a 5 en la prueba del autor); no es una copia exacta del comportamiento del original.
- Estado recurrente entre conversaciones: LiteRT-LM 0.20.0 y 0.20.1 inician cada conversación sobre un motor con estado a cero (PR #4347); con versiones anteriores una conversación hereda el estado de la anterior si comparte motor. Volver a un punto anterior al inicio de la conversación (`Conversation.clone()`) no está cubierto por ese cambio (issue #3165).
- Banco GPU no funcional en el caso documentado: en el Pixel 8a con LiteRT-LM 0.20.1 el backend GPU falla; usar `--backend cpu`.
- Comportamiento de la CLI: cuando stdin no es una terminal, `litert-lm run` lo lee hasta el final como texto de prompt, por lo que un pipe abierto bloquea la ejecución sin salida; en scripts conviene añadir `< /dev/null`.
- Descargas truncadas sin error: el archivo incompleto permanece en `~/.litert-lm/cache/huggingface/litert-community/KLM-1.6-Chat/` y las ejecuciones posteriores lo reutilizan; litert-lm 0.20.1 no compara el tamaño descargado con el esperado. Si falla con bus error o `too large for file size`, borrar `KLM-1.6-Chat_int8.litertlm` de esa caché y repetir.
- Riesgo de alucinación: al ser un modelo de 99 M de parámetros sin datos de benchmarks, la fiabilidad factual en dominios abiertos debe validarse con evaluación propia.
- Licencia: Apache 2.0, igual que el original, sin restricciones adicionales documentadas para uso comercial; el archivo es trabajo derivado de litert-community y no un lanzamiento de MinimaLabs.
- No se documentan sesgos conocidos ni medidas de seguridad adicionales en la información disponible.

## Enlaces

- https://huggingface.co/litert-community/KLM-1.6-Chat
- https://huggingface.co/MinimaLabs/KLM-1.6-Chat
- https://huggingface.co/MinimaLabs/KLM-1.6-Chat/tree/8fb7672abf4334913d92627c1bd2b568e0c7e5c1
- https://huggingface.co/MinimaLabs/KLM-1.6-Chat/blob/main/LICENSE
- https://github.com/john-rocky/hf-to-litertlm/blob/main/REPRODUCE.md
- https://github.com/google-ai-edge/LiteRT-LM/pull/4347
- https://github.com/google-ai-edge/LiteRT-LM/issues/3165
