# leeyunjai/themaker

## Resumen

themaker es un paquete de modelos en dispositivo (on-device) desarrollado por el usuario leeyunjai para los robots educativos Circulus Pibo y PiBrain. No es un modelo único, sino una colección de ficheros GGUF y ONNX que se despliegan en una carpeta concreta (`/home/pi/.model`) del robot, que funciona completamente sin conexión a internet. El paquete cubre conversación infantil, detección de emociones, generación de programas por bloques, juegos de preguntas, síntesis y reconocimiento de voz, y visión por computador.

La mayoría de los modelos de lenguaje son ajustes finos de la familia Qwen3.5 en tamaños de 0,8B, 2B y 4B, con licencia Apache-2.0, orientados a tareas muy concretas: diálogo breve y seguro con niños, extracción de emociones en JSON, traducción de peticiones en lenguaje natural a bloques de programación o respuestas de sí/no en un juego de 20 preguntas. El paquete incluye además Gemma 3 1B IT sin modificar para conversación general, y modelos de visión y audio de terceros.

El repositorio tiene un tamaño de 20,6 GB y suma 3.674.182.656 parámetros en los pesos publicados (metadatos del Hub). Su relevancia radica en ser un ejemplo completo de despliegue de IA generativa en hardware educativo de bajo coste, con modelos especializados por tarea, cuantización GGUF/ONNX y verificación de integridad por sha256.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (ajustes finos de Qwen3.5 en 0,8B, 2B y 4B; Gemma 3 1B IT sin modificar) |
| Parametros totales | 3.674.182.656 en el conjunto de pesos del repositorio (suma de todos los ficheros) |
| Parametros activos | no disponible |
| Longitud de contexto | 2048 tokens (según la instrucción de ejecución con `llama-server --ctx-size 2048`) |
| Tipos de cuantizacion | GGUF (cuantización no especificada) y ONNX (int8 en TTS/STT) |
| Idiomas soportados | coreano y inglés |
| Licencia | other (el paquete mezcla Apache-2.0, Gemma Terms of Use, OpenRAIL-M y licencias FunASR/MIT según el componente) |
| Formato de pesos | GGUF (LLM), ONNX (visión, TTS/STT), Silero VAD |

## Arquitectura y entrenamiento

El paquete combina varios modelos independientes. Los modelos de lenguaje son ajustes finos de Qwen3.5 en tres escalas (0,8B, 2B y 4B), todos ellos transformers densos con cuantización GGUF para inferencia con llama.cpp. Cada ajuste está especializado en una tarea: conversación infantil con herramientas de luz, movimiento y visión (`themaker-ko`, `themaker-en`, `themaker-4b`), clasificación de emociones y extracción del objeto emocional en JSON (`themaker-emotion`), generación de programas por bloques (`themaker-code-4b`, `themaker-code-0.8b`), respuestas de sí/no para el juego de 20 preguntas (`themaker-twentyq-2b`) y corrección de inglés infantil (`themaker-english-2b`). El paquete incluye también Gemma 3 1B IT sin modificar como modelo de conversación general.

No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. Los modelos de visión (detección de objetos, caras, manos y máscaras) proceden de easydetect, OpenVINO OMZ y MediaPipe; los de audio son Supertonic 3 (TTS, int8), SenseVoiceSmall (STT, int8) y Silero VAD. La model card menciona etiquetas think en el contexto de los modelos Qwen3.5, pero no se especifica cómo se gestionan en la inferencia.

## Capacidades

- Generación de texto conversacional en coreano e inglés, orientada a diálogo breve y seguro con niños.
- Llamada a herramientas (tool calling) para acciones del robot: luz, movimiento y visión, con instrucciones de cuándo llamar y cuándo no.
- Clasificación de emociones en 9 categorías y extracción del objeto o palabra objetivo de la frase del niño, en formato JSON.
- Generación de programas por bloques (lista de bloques en JSON) a partir de peticiones en lenguaje natural de estudiantes; el IDE Blockly convierte después a Python.
- Juego de 20 preguntas: respuestas de sí/no basadas en una ficha de hechos de un objeto secreto (100 animales, frutas, verduras y vehículos).
- Corrección de inglés infantil: respuesta breve y sencilla más frase corregida cuando hay error (JSON).
- Síntesis de voz (TTS) y reconocimiento de voz (STT) con detección de actividad de voz (VAD).
- Visión por computador: detección de objetos, caras, manos y máscaras.
- Conversación general sin ajuste adicional mediante Gemma 3 1B IT.

## Casos de uso

- Diálogo con niños en el robot educativo: los modelos `themaker-ko` y `themaker-en` gestionan conversaciones multi-turno con contexto de 2048 tokens y disparan herramientas de luz, movimiento y visión cuando procede, con una tasa de no llamada del 100 % en los casos que no requieren herramienta.
- Detección de emociones en tiempo real: `themaker-emotion` analiza cada frase del niño y devuelve en JSON la emoción y el objeto asociado, lo que permite al robot adaptar su respuesta o activar protocolos de ayuda cuando el niño lo necesita.
- Programación por bloques en el aula: `themaker-code-4b` traduce peticiones de estudiantes a listas de bloques JSON que el IDE Blockly compila a Python; en las pruebas internas alcanza un 95 % en programas simples y un 80 % en programas con varias tareas.
- Juego educativo de 20 preguntas: `themaker-twentyq-2b` responde a las preguntas de sí/no del niño a partir de la ficha de hechos del objeto secreto, con un 90 % de acierto frente al 22 % del Qwen3.5-0.8B base.
- Corrección de inglés para niños: `themaker-english-2b` devuelve una respuesta breve en inglés y, si detecta error, la frase corregida; corrige el 85 % de las frases erróneas y no modifica ninguna frase correcta en las pruebas internas.
- Asistente de voz integrado: Supertonic 3 (TTS) y SenseVoiceSmall (STT) con Silero VAD permiten entrada y salida de voz completamente offline en el robot.
- Percepción visual del entorno: los modelos ONNX de detección de objetos, caras, manos y máscaras habilitan interacciones del robot basadas en lo que ve.
- Despliegue de demostración en navegador y PC: los ficheros de `web/` (4B, 2B y 0,8B) permiten probar las mismas capacidades fuera del robot, incluido un modelo de 0,8B que funciona en teléfonos.

## Benchmarks y rendimiento

Los resultados publicados son pruebas internas creadas por el autor y puntuadas con reglas; no son benchmarks públicos. Se incluyen como comparación entre variantes del propio paquete.

**TheMaker (conversación y herramientas)**

| Prueba | 0,8B KO | 4B KO | 0,8B EN | 4B EN |
|---|---|---|---|---|
| Verificación (contenido esperado en la respuesta) | 61 % | 88 % | 63 % | 82 % |
| Seguimiento de conversación previa | 71 % | 96 % | 64 % | 89 % |
| Herramienta correcta | 85 % | 100 % | 80 % | 98 % |
| No llamar herramienta cuando no toca | 100 % | 95 % | 100 % | 100 % |

**Emotion bot (KO/EN)**

| Prueba | KO | EN |
|---|---|---|
| Emoción clara | 99 % (136/138) | 92 % (127/138) |
| Palabra objetivo (entre emociones acertadas) | 94 % | 91 % |
| Necesidad de ayuda no detectada | 0/60 | 0/100 |
| Falsa alarma de necesidad de ayuda | 0/180 | 7/200 |

**Coding helper 4B (KO)**

| Prueba | 4B |
|---|---|
| Programas simples (40 ítems) | 95 % (38/40) |
| Programas con varias tareas (30 ítems) | 80 % (24/30) |

**20 Questions (KO)**

| Prueba | Qwen3.5-0.8B base | themaker-twentyq-2b |
|---|---|---|
| Acierto de respuesta | 22 % (27/125) | 90 % (113/125) |
| Dice el nombre secreto antes de acertar | 10 | 0 |

**English buddy (EN)**

| Prueba | Qwen3.5-4B base | themaker-english-2b |
|---|---|---|
| Corrección de frases erróneas | 71 % (78/110) | 85 % (94/110) |
| Forma pronominal (me name, Me like…) | 5/10 | 10/10 |
| Frases correctas modificadas por error | 0 % | 0 % |
| Respuesta breve en inglés | 100 % | 100 % |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; los modelos de 0,8B, 2B y 4B en GGUF cuantizado caben en hardware de gama baja (el propio autor indica que el modelo de 0,8B funciona en teléfonos y que el paquete está pensado para una Raspberry Pi).
- GPU recomendadas: no se especifican; el despliegue objetivo es CPU en el robot (Raspberry Pi) y navegador/PC para los ficheros de `web/`.
- Cabe en GPU de consumo: sí, por el tamaño de los modelos (0,8B a 4B en GGUF), aunque no se publican cifras de VRAM por cuantización.
- Opciones de despliegue: llama.cpp mediante `llama-server` con `--ctx-size 2048`; ONNX Runtime para visión y audio; Silero VAD para detección de voz.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| themaker (paquete) | 0,8B / 2B / 4B por componente (3.674.182.656 en total) | 2048 tokens | Mixta (Apache-2.0, Gemma Terms, OpenRAIL-M, FunASR/MIT) | Hugging Face, GGUF y ONNX |
| Qwen3.5-0.8B base | 0,8B | no disponible en la información proporcionada | Apache-2.0 (según el ajuste derivado) | Hugging Face |
| Gemma 3 1B IT | 1B | no disponible en la información proporcionada | Gemma Terms of Use | Hugging Face |

La comparación cuantitativa directa con otros modelos de la misma categoría no está disponible en la información proporcionada. Las únicas comparaciones publicadas son internas: `themaker-twentyq-2b` frente a Qwen3.5-0.8B (90 % frente a 22 % en acierto) y `themaker-english-2b` frente a Qwen3.5-4B (85 % frente a 71 % en corrección de frases).

## Limitaciones y advertencias

- Los modelos de conversación están ajustados para hablar con niños de forma breve y segura; el propio autor advierte de que pueden equivocarse en preguntas de conocimiento.
- Las pruebas publicadas son internas, creadas por el autor y puntuadas con reglas; no son benchmarks públicos y no son comparables con MMLU, HumanEval u otros estándares.
- La licencia del repositorio es "other" y el paquete mezcla licencias distintas por componente (Apache-2.0, Gemma Terms of Use, OpenRAIL-M, FunASR/MIT); es necesario revisar cada componente antes de un uso comercial.
- El contexto de 2048 tokens limita las conversaciones largas y el procesamiento de documentos extensos.
- El idioma está restringido a coreano e inglés; no hay soporte declarado para español.
- Los modelos de 0,8B tienen un rendimiento notablemente inferior a los de 4B en verificación de contenido y seguimiento de conversación (61 % frente a 88 % en coreano).
- El paquete está diseñado para un robot concreto (Circulus Pibo/PiBrain) y una ruta de despliegue específica (`/home/pi/.model`); fuera de ese entorno requiere adaptación.
- No se dispone de información sobre sesgos, tasa de alucinación medida ni evaluación de seguridad independiente.

## Enlaces

- Hugging Face: https://huggingface.co/leeyunjai/themaker
- Demo: https://leeyunjai-themaker-llm-demo.static.hf.space/
- Descarga del paquete: `hf download leeyunjai/themaker --include ".model/*" --local-dir /home/pi`
