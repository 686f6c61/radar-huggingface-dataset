# leeyunjai/themaker

## Resumen

themaker es un paquete de modelos en formato GGUF y ONNX pensado para ejecutarse en local en los robots educativos Pibo y PiBrain de Circulus. El autor, leeyunjai, publica un conjunto de modelos derivados por ajuste fino de la familia Qwen3.5 (0.8B, 2B y 4B) mas un Gemma 3 1B IT sin modificar, orientados a conversacion infantil, deteccion de emociones, generacion de programas por bloques y juegos como las veinte preguntas. Todo el paquete esta disenado para funcionar sin conexion en el propio robot, con inferencia via llama.cpp a 2048 tokens de contexto.

El repo pesa 19,7 GB y los metadatos del Hub declaran 3.674.182.656 parametros totales, aunque esa cifra corresponde a la suma de pesos del conjunto y no a un unico modelo. La relevancia actual radica en que muestra un caso real de despliegue de LLM en hardware educativo de baja potencia, con cuantizacion GGUF, modelos especializados por tarea y una cadena completa de voz (TTS/STT) y vision (deteccion de objetos, caras, manos y mascarillas) integrada en el mismo paquete.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3.5 en los modelos ajustados; Gemma 3 1B IT en el modelo general) |
| Parametros totales | 3.674.182.656 en el conjunto del repo; por modelo: 0.8B, 2B y 4B segun variante |
| Parametros activos | No disponible (no se indica que sean modelos MoE) |
| Longitud de contexto | 2048 tokens (valor recomendado en la model card con `--ctx-size 2048`) |
| Tipos de cuantizacion | GGUF (cuantizacion con imatrix) y ONNX (int8 en TTS/STT y vision) |
| Idiomas soportados | Coreano y ingles |
| Licencia | Apache-2.0 en los modelos ajustados de Qwen3.5; Gemma Terms of Use en `general.gguf`; OpenRAIL-M en TTS; licencia FunASR/MIT en STT; Apache-2.0 en vision |
| Formato de pesos | GGUF (LLM), ONNX (vision y audio) |

## Arquitectura y entrenamiento

El paquete combina varios componentes. Los modelos de lenguaje son ajustes finos de Qwen3.5 en tres tamanos (0.8B, 2B y 4B) para tareas concretas: conversacion infantil con herramientas de luz, movimiento y vision; clasificacion de emociones en JSON; generacion de programas por bloques para Pibo/PiBrain; juego de veinte preguntas; y correccion de ingles infantil. El modelo `general.gguf` es Gemma 3 1B IT sin modificar. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO.

El resto del stack incluye Supertonic 3 (int8) para sintesis de voz, SenseVoiceSmall (int8) con Silero VAD para reconocimiento, y detectores ONNX de objetos, caras, manos y mascarillas basados en easydetect, OpenVINO OMZ y MediaPipe. La inferencia se realiza con llama.cpp mediante `llama-server` a 2048 tokens de contexto, y el paquete se distribuye como carpeta lista para copiar en `/home/pi/.model` del robot, con verificacion de integridad por sha256 en el fichero `VERSION`.

## Capacidades

- Generacion de texto conversacional en coreano e ingles, con respuestas breves y orientadas a publico infantil.
- Llamada a herramientas (tool calling) para acciones del robot: luz, movimiento y vision.
- Clasificacion de emociones en nueve categorias y extraccion del objeto o palabra objetivo en JSON.
- Generacion de programas por bloques (lista de bloques en JSON) para el entorno Blockly de Pibo/PiBrain.
- Juego de veinte preguntas con respuestas si/no a partir de una ficha de hechos de 100 objetos (animales, frutas, verduras y vehiculos).
- Correccion de frases en ingles infantil con devolucion de frase corregida en JSON.
- Capacidades de voz: sintesis (TTS) y reconocimiento (STT) con deteccion de actividad de voz.
- Capacidades de vision: deteccion de objetos, caras, manos y mascarillas.
- Ejecucion completamente offline en el dispositivo.

## Casos de uso

- Robot educativo conversacional: los modelos `themaker-ko` y `themaker-en` gestionan dialogos multi-turno con ninos y disparan acciones fisicas del robot mediante tool calling, con contexto de 2048 tokens suficiente para sesiones cortas de juego.
- Deteccion de emociones en aula infantil: `themaker-emotion` clasifica el estado emocional del nino y la palabra objetivo en JSON, lo que permite a la aplicacion adaptar la respuesta o activar protocolos de ayuda cuando se detectan senales de necesidad.
- Ensenanza de programacion por bloques: `themaker-code-4b` y `themaker-code-0.8b` traducen peticiones en lenguaje natural a listas de bloques JSON que el IDE Blockly convierte en Python, adecuado para estudiantes que aun no escriben codigo.
- Juego interactivo de veinte preguntas: `themaker-twentyq-2b` responde si/no sobre un secreto elegido por la aplicacion a partir de una ficha de hechos, con 90% de acierto en el conjunto de prueba del autor frente al 22% del Qwen3.5-0.8B base.
- Practica de ingles infantil: `themaker-english-2b` responde en ingles sencillo y devuelve la frase corregida cuando el nino comete errores, con 84% de correccion correcta y 0% de falsos positivos sobre frases ya correctas.
- Asistente general en el robot: `general.gguf` (Gemma 3 1B IT) cubre consultas fuera del dominio infantil especializado sin requerir conexion.
- Demo web y escritorio: los ficheros de `web/` permiten probar los modelos 4B y 2B en navegador o PC antes de desplegarlos en el robot.

## Benchmarks y rendimiento

Los datos publicados son pruebas propias del autor, no benchmarks publicos. Se incluyen a continuacion tal cual.

Conversacion y tool calling (30 conversaciones, 60 preguntas y 60 items de herramienta):

| Metrica | themaker-ko (0.8B) | themaker-4b (ko) | themaker-en (0.8B) | themaker-4b (en) |
|---|---|---|---|---|
| Contenido esperado en la respuesta | 61% | 88% | 63% | 82% |
| Continuidad multi-turno | 71% | 96% | 64% | 89% |
| Acierto de herramienta | 85% | 100% | 80% | 98% |
| No invocar herramienta cuando no toca | 100% | 95% | 100% | 100% |

Emotion bot (240 items en coreano, 300 en ingles):

| Metrica | Coreano | Ingles |
|---|---|---|
| Emocion clara | 99% (136/138) | 92% (127/138) |
| Palabra objetivo | 94% | 91% |
| Falsos negativos de "necesita ayuda" | 0/60 | 0/100 |
| Falsos positivos de "necesita ayuda" | 0/180 | 7/200 |

Coding helper 4B (coreano): 95% (38/40) en programas simples y 80% (24/30) en programas con varias tareas.

Veinte preguntas (coreano, 125 preguntas): 90% (113/125) de acierto frente al 22% (27/125) del Qwen3.5-0.8B base; 0 revelaciones del nombre secreto frente a 10 del base.

English buddy (120 frases: 100 incorrectas, 20 correctas): 84% de correccion correcta frente al 73% de Qwen3.5-4B base; 0% de correccion erronea sobre frases correctas; 100% de respuestas cortas en ingles.

## Requisitos de hardware

- VRAM estimada: los modelos de 0.8B en GGUF caben en menos de 1 GB con cuantizaciones habituales; los de 2B en torno a 1,5-2 GB; los de 4B en torno a 3-4 GB. No se especifica el nivel exacto de cuantizacion de cada fichero.
- GPU recomendadas: el despliegue objetivo es CPU en el propio robot (Raspberry Pi, segun la ruta `/home/pi`). En PC, cualquier GPU consumer reciente puede ejecutar los 4B con holgura.
- Cabe en GPU consumer: si, incluidos los 4B en tarjetas con 4 GB o mas de VRAM.
- Opciones de despliegue: llama.cpp (`llama-server` con `--ctx-size 2048`), compatible con endpoints de Hugging Face; los componentes de vision y audio usan ONNX Runtime.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|
| themaker (este paquete) | 0.8B / 2B / 4B | 2048 | Robotica educativa, voz y vision integradas | Apache-2.0 (mayoria) |
| Qwen3.5-0.8B base | 0.8B | No disponible | LLM generalista | Apache-2.0 |
| Gemma 3 1B IT | 1B | No disponible | LLM generalista | Gemma Terms of Use |
| Phi-3.5-mini | 3.8B | No disponible | LLM generalista | MIT |

La ventaja especifica de themaker frente a los modelos base es la especializacion por tarea con tool calling para acciones fisicas del robot y la integracion de voz y vision en el mismo paquete. Frente a un LLM generalista del mismo tamano, los modelos ajustados obtienen mejores resultados en sus tareas concretas (veinte preguntas, emociones, correccion de ingles), a costa de perder generalidad.

## Limitaciones y advertencias

- Los modelos de conversacion estan ajustados para hablar con ninos de forma breve y segura; pueden equivocarse en preguntas de conocimiento general.
- Los benchmarks publicados son pruebas internas del autor con reglas de evaluacion propias, no comparables con benchmarks publicos como MMLU o HumanEval.
- El contexto efectivo es de 2048 tokens, insuficiente para documentos largos o conversaciones extensas.
- Solo se soportan coreano e ingles; no hay soporte de castellano.
- Las licencias son heterogeneas: `general.gguf` usa Gemma Terms of Use, el TTS usa OpenRAIL-M y el STT tiene licencia FunASR/MIT. Cualquier uso comercial debe revisar cada componente por separado.
- El paquete esta pensado para el hardware concreto de Pibo/PiBrain; el despliegue fuera de ese entorno requiere adaptar las rutas y los scripts de verificacion.
- No se detalla la composicion del dataset de ajuste fino ni si hubo filtrado de sesgos, por lo que el comportamiento fuera de los dominios entrenados es incierto.

## Enlaces

- Hugging Face: https://huggingface.co/leeyunjai/themaker
- Demo: https://leeyunjai-themaker-llm-demo.static.hf.space/
