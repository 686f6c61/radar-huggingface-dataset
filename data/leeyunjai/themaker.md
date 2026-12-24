# leeyunjai/themaker

## Resumen

TheMaker es un paquete de modelos en el dispositivo (on-device) desarrollado por el autor de Hugging Face leeyunjai para los robots educativos Pibo y PiBrain de Circulus. No se trata de un unico modelo, sino de un bundle de ficheros GGUF y ONNX pensado para copiarse tal cual en `/home/pi/.model` de un robot Raspberry Pi que opera sin conexion. El paquete combina modelos de conversacion, deteccion de emociones, un asistente de programacion por bloques, un juego de veinte preguntas, un companero de ingles y modelos de vision, voz y correccion linguistica.

Tecnicamente, la mayoria de los LLM del bundle son ajustes finos (fine-tunes) de la familia Qwen3.5 en tamanos de 0,8B, 2B y 4B, con licencia Apache-2.0. El metadato del Hub indica 3.674.182.656 parametros en los pesos completos del repositorio, aunque el repositorio contiene varios modelos distintos y pesa 20,9 GB en total. El contexto de ejecucion recomendado por el autor es de 2048 tokens mediante `llama-server` de llama.cpp.

Su relevancia radica en que es un ejemplo real y completo de despliegue de IA generativa en robotica educativa de bajo coste: inferencia 100 % offline, cuantizacion GGUF con `imatrix`, etiquetas de tool calling para acciones fisicas (luz, movimiento, vision) y evaluaciones propias orientadas a la interaccion con ninos, no a benchmarks generalistas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer, familia Qwen3.5 (ajustes finos de 0,8B, 2B y 4B); incluye Gemma 3 1B IT sin modificar para conversacion general |
| Parametros totales | 3.674.182.656 segun metadatos del Hub; por fichero: Qwen3.5-0.8B, Qwen3.5-2B, Qwen3.5-4B y Gemma 3 1B IT |
| Parametros activos | no disponible (no se indica que sean MoE) |
| Longitud de contexto | 2048 tokens (valor de `--ctx-size` indicado por el autor en llama-server) |
| Tipos de cuantizacion | GGUF cuantizado (incluye `imatrix`); modelos de vision y voz en ONNX int8 |
| Idiomas soportados | Coreano (ko) e ingles (en) |
| Licencia | `other` a nivel de repo; componentes Apache-2.0, Gemma Terms of Use, OpenRAIL-M y MIT/FunASR |
| Formato de pesos | GGUF (LLM) y ONNX (vision, TTS, STT) |

## Arquitectura y entrenamiento

TheMaker es un bundle heterogeneo. Los modelos de conversacion, emociones, programacion por bloques, veinte preguntas, ingles y correccion son ajustes finos sobre Qwen3.5 en 0,8B, 2B y 4B. La conversacion general usa Google Gemma 3 1B IT sin modificar. A estos se suman modulos ONNX de vision (deteccion de objetos, rostro, manos y mascarilla con easydetect/OpenVINO OMZ, MediaPipe y mask.onnx) y de voz (Supertonic 3 int8 para TTS, SenseVoiceSmall int8 para STT y Silero VAD).

Los ajustes finos estan orientados a tareas muy acotadas y con salida estructurada en JSON: deteccion de 9 emociones y palabra objetivo, generacion de listas de bloques para el IDE Blockly, respuestas si/no en un juego de veinte preguntas y correccion de frases en ingles. El autor no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. Las cuantizaciones GGUF emplean `imatrix`. El requisito de funcionamiento es completamente offline en un Raspberry Pi con `llama-server`.

## Capacidades

- Generacion de texto conversacional en coreano e ingles, con respuestas cortas y seguras orientadas a publico infantil.
- Tool calling/function calling para acciones fisicas del robot: luz (light), movimiento (move) y vision (look).
- Razonamiento de varios pasos en conversaciones: el modelo de 4B alcanza un 96 % de acierto en el test propio de continuidad de la conversacion (frente al 71 % del 0,8B).
- Clasificacion de emociones en 9 categorias y extraccion de la palabra objetivo en JSON, con deteccion de casos de "necesita ayuda".
- Generacion de programas por bloques (JSON) a partir de peticiones en lenguaje natural de estudiantes, en coreano.
- Correccion de ingles para ninos: devuelve frase corregida y explicacion del error (en coreano o en ingles segun el modelo).
- Capacidades de vision: deteccion de objetos, rostro y manos mediante ONNX.
- Capacidades de voz: sintesis (TTS) y reconocimiento (STT) en el dispositivo.
- Modo "veinte preguntas": responde si/no sobre un secreto a partir de una ficha de hechos, en JSON.

## Casos de uso

- Atencion conversacional a ninos en un robot fisico: el modelo mantiene el dialogo en coreano o ingles con respuestas cortas, seguras y continuidad entre turnos (96 % en el test propio de continuidad con el 4B). Es adecuado porque esta afinado para no alucinar en exceso y para no disparar herramientas de mas.
- Control por voz de acciones fisicas: el tool calling de luz, movimiento y vision permite convertir una frase del nino en acciones del robot (100 % de acierto de deteccion de herramientas en el 4B coreano), sin necesidad de conexion a internet.
- Acompanamiento emocional: el modelo de emociones clasifica la frase del nino en 9 emociones y extrae la palabra objetivo en JSON con 99 % de acierto en coreano y 92 % en ingles, lo que permite adaptar la respuesta del robot o activar protocolos de "necesita ayuda".
- Ensenanza de programacion por bloques: el asistente de 4B convierte la peticion de un estudiante en una lista JSON de bloques de Pibo/PiBrain, con un 95 % de exito en programas simples y un 80 % en programas con varias tareas. Se integra con el IDE Blockly que traduce despues a Python.
- Juego de veinte preguntas en el aula: el modelo de 2B responde si/no sobre 100 animales, frutas, verduras y vehiculos a partir de una ficha de hechos, con un 90 % de acierto frente al 22 % del modelo base.
- Correccion de ingles para escolares: el modelo de 0,8B corrige frases escritas por ninos (92 % de acierto en las 100 frases de prueba del autor) y explica el error en coreano, con un 5 % de falsos positivos sobre frases correctas.
- Despliegue en PC y navegador: la carpeta `web/` contiene versiones GGUF de los modelos para probar o usar en escritorio, lo que permite validar antes de instalar en el robot.

## Benchmarks y rendimiento

El autor publica pruebas propias, no benchmarks abiertos. Los resultados son:

**TheMaker (conversacion)** — prueba de 30 conversaciones (60 preguntas) y 60 preguntas de herramientas:

| Metrica | TheMaker 0,8B KO | TheMaker 4B KO | TheMaker 0,8B EN | TheMaker 4B EN |
|---|---|---|---|---|
| Contenido de la respuesta | 61 % | 88 % | 63 % | 82 % |
| Continuidad del dialogo | 71 % | 96 % | 64 % | 89 % |
| Herramienta correcta | 85 % | 100 % | 80 % | 98 % |
| No llamar herramienta de mas | 100 % | 95 % | 100 % | 100 % |

**Emotion bot (KO/EN)** — 240 preguntas KO y 300 EN:

| Metrica | KO | EN |
|---|---|---|
| Emocion clara | 99 % (136/138) | 92 % (127/138) |
| Palabra objetivo | 94 % | 91 % |
| Necesita ayuda, no detectado | 0/60 | 0/100 |
| Falso positivo de "necesita ayuda" | 0/180 | 7/200 |

**Asistente de programacion (KO, 4B):** programas simples 95 % (38/40); programas multitarea 80 % (24/30).

**Veinte preguntas (2B):** 90 % (113/125) frente al 22 % (27/125) del Qwen3.5-0.8B base.

**English buddy (2B):** 85 % (94/110) de correccion frente al 71 % (78/110) del Qwen3.5-4B base.

**English correction (0,8B):** 92 % de correccion en false positives 5 % sobre 100 frases propias del autor.

## Requisitos de hardware

- VRAM estimada: los modelos de 0,8B cuantizados caben en menos de 1 GB; los de 2B y 4B en el rango de 1,5 a 3 GB; el bundle completo (20,9 GB de repo) requiere almacenamiento amplio pero el robot solo carga el fichero activo.
- GPU recomendadas: no se especifican; el diseno apunta a CPU ARM (Raspberry Pi) por el contexto robotico. En escritorio funciona en cualquier GPU con llama.cpp o en CPU.
- GPU de consumo: si, cabe en cualquier GPU de consumo moderna (RTX 3060 en adelante) para los 4B, y tambien en telefonos para los 0,8B segun el autor.
- Opciones de despliegue: `llama-server` de llama.cpp (contexto 2048), y el bundle de vision/voz en ONNX Runtime; no se mencionan vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles. Dependen del dispositivo (Pi frente a PC) y no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|
| TheMaker | 0,8B / 2B / 4B (ajustes Qwen3.5) + Gemma 3 1B | 2048 (recomendado) | KO, EN | Otros (componentes Apache-2.0, Gemma, OpenRAIL-M, MIT) | Robotica educativa offline |
| Qwen3.5-0.8B base | 0,8B | no disponible en la info | multilingue | Apache-2.0 | LLM generalista |
| Qwen3.5-4B base | 4B | no disponible en la info | multilingue | Apache-2.0 | LLM generalista |
| Gemma 3 1B IT | 1B | no disponible en la info | multilingue | Gemma Terms of Use | LLM generalista |

No se han publicado comparativas del bundle con otros paquetes de robotica educativa (AlphaMini, NAO, etc.) en la informacion disponible. Los tests propios indican mejoras claras de los fine-tunes frente a los modelos base de Qwen en las tareas concretas (veinte preguntas, correccion de ingles, continuidad de dialogo).

## Limitaciones y advertencias

- Los propios tests son "pruebas propias" del autor, no benchmarks estandarizados ni auditados por terceros; el tamano de muestra es pequeno (60 a 300 preguntas).
- Los modelos de conversacion estan afinados para respuestas cortas y seguras con ninos: el autor advierte explicitamente que las preguntas de conocimiento general pueden ser incorrectas.
- Idiomas limitados a coreano e ingles; no hay soporte declarado para castellano.
- Licencia del repo marcada como `other`: es necesario revisar la licencia de cada fichero (Apache-2.0 para los fine-tunes Qwen, Gemma Terms of Use para el general, OpenRAIL-M para el TTS, MIT/FunASR para el STT) antes de uso comercial o de redistribucion.
- El repositorio pesa 20,9 GB y contiene multiples variantes; conviene descargar solo lo necesario con `--include`.
- Contexto fijo recomendado de 2048 tokens: adecuado para dialogos cortos, insuficiente para tareas que requieran documentos largos.
- El modelo de emociones tiene un 7/200 de falsos positivos de "necesita ayuda" en ingles, lo que puede generar intervenciones innecesarias.
- En instalacion en robot se recomienda verificar los SHA-256 de los ficheros con el fichero `VERSION`; no hacerlo puede dejar un modelo corrupto.
- No hay datos sobre sesgos demograficos, culturales o de genero; el ajuste con publico infantil coreano puede introducir sesgos culturales no documentados.

## Enlaces

- Hugging Face: https://huggingface.co/leeyunjai/themaker
- Demo: https://leeyunjai-themaker-llm-demo.static.hf.space/
- Repositorio de modelos base mencionados: no se enlaza explicitamente en la model card, se citan Qwen3.5 y Gemma 3 1B IT.
- Papers, blogs o repos adicionales: no disponibles en la informacion proporcionada.
