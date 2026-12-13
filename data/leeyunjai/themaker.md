# leeyunjai/themaker

## Resumen

themaker es un paquete de modelos empaquetados para un robot educativo de sobremesa (denominado "파이보"/"파이브레인" en la model card) que funciona de forma totalmente offline sobre una Raspberry Pi con 2 GB de RAM. El repositorio, publicado por el usuario leeyunjai, no contiene un unico modelo entrenado desde cero, sino una coleccion de artefactos en formato GGUF y ONNX organizados en carpetas (`.model/llm`, `tts`, `stt`, `object`, `face`, `hand`, `mask`) que cubren conversacion, sintesis y reconocimiento de voz, vision y deteccion de gestos.

El componente central es un ajuste fino de Qwen3.5-0.8B (licencia Apache 2.0) especializado en conversacion educativa en coreano e ingles, con variantes `themaker-ko`, `themaker-en` y `themaker-emotion` (clasificacion de emociones infantiles en JSON). Ademas se incluye `general.gguf`, que es Gemma 3 1B IT sin modificar, y una variante mayor `themaker-4b.gguf` derivada de Qwen3.5-4B para navegador con WebGPU.

El dato de parametros reportado por safetensors (3.674.182.656, es decir, unos 3,67 mil millones) no coincide con ninguno de los modelos descritos en la model card (0,8B y 4B), por lo que debe tratarse con cautela. La relevancia del proyecto es practica: demuestra un stack completo de IA de borde para robotica educativa con requisitos de memoria extremadamente bajos y verificacion de integridad por sha256.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3.5-0.8B y Qwen3.5-4B); Gemma 3 1B IT en el modelo general |
| Parametros totales | 0,8B (themaker-ko/en/emotion), 1B (general.gguf), 4B (themaker-4b.gguf); safetensors reporta 3.674.182.656 (no coincide con la model card) |
| Parametros activos | no disponible |
| Longitud de contexto | 2048 tokens en el servidor llama.cpp del robot (`--ctx-size 2048`) |
| Tipos de cuantizacion | Q4_K_M (GGUF); int8 en TTS/STT; FP16 en modelos de vision OpenVINO; FP32 solo en el vocoder |
| Idiomas soportados | Coreano e ingles (seleccion de idioma mediante system prompt) |
| Licencia | "other"; componentes bajo Gemma Terms of Use, Apache-2.0, OpenRAIL-M, FunASR y MIT segun la carpeta |
| Formato de pesos | GGUF (llm), ONNX (tts, stt, object, face, hand, mask), task de MediaPipe |

## Arquitectura y entrenamiento

Los modelos conversacionales son ajustes finos de Qwen3.5-0.8B (Apache 2.0, Copyright Alibaba Cloud) sobre datos propios de "Circularus" para el robot educativo, en versiones coreana e inglesa, mas una variante de clasificacion emocional que devuelve JSON con 9 emociones (incluida "necesita ayuda") y la palabra objetivo del enunciado infantil. La variante de 4B parte de Qwen3.5-4B y se entrena con los datos bilingues de la version v3.1. No se detallan en la model card el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

La innovacion principal no es arquitectonica sino de ingenieria de despliegue: el paquete esta disenado para ejecutarse con `llama-server` (llama.cpp build b11889) con contexto de 2048 tokens, y todos los artefactos incluyen hash sha256 en `.model/VERSION` para verificacion. La version v3.1 introduce mejoras de comportamiento medidas con pruebas propias: reduccion de llamadas erroneas a herramientas (de 18/20 a 20/20 en coreano y de 19/20 a 20/20 en ingles en la categoria de "no invocar"), memoria conversacional entre turnos y respuestas mas cortas (de 42 a 36 caracteres de media en coreano, de 88 a 70 en ingles).

## Capacidades

- Generacion de texto conversacional multi-turno en coreano e ingles, con memoria de turnos anteriores (por ejemplo, retomar el tema de un dedo cortado tras un cambio de tema).
- Tool calling / function calling orientado a acciones fisicas del robot (luces, movimiento), con una tasa de no invocacion del 100% en las 20 frases de prueba que no deben activar herramientas.
- Clasificacion de emociones infantiles en JSON (9 categorias, incluida "necesita ayuda") con deteccion del idioma por presencia de caracteres hangul.
- Sintesis de voz (TTS) con Supertonic 3 int8 y 10 voces (F1-F5, M1-M5).
- Reconocimiento de voz (STT) con SenseVoiceSmall int8 y deteccion de actividad de voz Silero.
- Vision: deteccion de objetos COCO de 80 clases (easydetect ed-s), deteccion de rostro, estimacion de edad y genero, reconocimiento de emociones faciales, reidentificacion facial, landmarks de MediaPipe, reconocimiento de gestos y de piedra-papel-tijera, y clasificacion de mascarilla.
- Variante de 4B para navegador con WebGPU con mejoras declaradas: 88% de acierto en coreano y 82% en ingles en pruebas de conversacion y herramientas (frente a 61% y 63% del 0.8B).

## Casos de uso

- Robot educativo de sobremesa offline: el paquete se copia integro en `/home/pi/.model` y se ejecuta con llama.cpp en una Raspberry Pi de 2 GB, sin conexion a internet, lo que permite desplegar tutoria conversacional en aulas sin infraestructura de red.
- Moderacion y respuesta emocional infantil: `themaker-emotion.gguf` clasifica el enunciado del nino en 9 emociones y devuelve JSON; la aplicacion decide el mensaje, la luz y el movimiento en funcion del resultado, lo que separa la percepcion del modelo de la logica de actuacion.
- Control por voz de un robot: la cadena STT (SenseVoiceSmall + VAD) transcribe la orden, el LLM decide si invoca una herramienta y el TTS responde con una de las 10 voces incluidas.
- Reconocimiento visual en el aula: los modelos ONNX de deteccion de objetos, rostro, edad, genero, emociones y mascarilla permiten estadisticas de atencion o presencia sin enviar imagenes a la nube.
- Juegos interactivos: el reconocimiento de gestos y de piedra-papel-tijera habilita dinamicas ludicas con respuesta conversacional del modelo.
- Prototipado de asistentes bilingues de bajo coste: la variante de 4B en GGUF puede ejecutarse en el navegador de un portatil con WebGPU para demostraciones o para validar prompts antes de desplegar en el dispositivo.
- Verificacion de integridad en produccion: el flujo documentado con `hf download` y `sha256sum -c` permite validar cada artefacto antes de arrancar el robot, util en flotas de dispositivos.

## Benchmarks y rendimiento

Los unicos datos disponibles son pruebas internas del autor con correccion por reglas, no comparables con benchmarks academicos. Se reproducen tal cual:

| Modelo | Global general | Seguimiento en prueba general | Seguimiento en prueba especifica | Herramientas correctas | No invoca cuando no debe | Longitud media (caracteres) |
|---|---|---|---|---|---|---|
| gemma-3-1b-it (coreano) | 46 | 54% | - | 0% | 100% | 99 |
| themaker-ko v2 | 88 | 75% | 42% | 80% | 90% | 42 |
| themaker-ko v3.1 | 91 | 71% | 87% | 85% | 100% | 36 |
| gemma-3-1b-it (ingles) | 59 | 54% | - | 0% | 100% | 182 |
| themaker-en v2 | 90 | 71% | 60% | 80% | 95% | 88 |
| themaker-en v3.1 | 90 | 64% | 75% | 80% | 100% | 70 |

El autor advierte de que la prueba de seguimiento y los datos de entrenamiento de v3.1 se generaron de la misma forma, lo que puede favorecer a v3.1, y que en la prueba general v2 supera ligeramente a v3.1 (diferencia de 1-2 preguntas sobre unas 30). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el paquete esta pensado para una Raspberry Pi con 2 GB de RAM; los modelos de 0,8B en Q4_K_M ocupan del orden de 0,5 GB y el de 4B en Q4_K_M pesa 2,1 GiB, por lo que este ultimo no cabe en el dispositivo.
- GPU recomendadas: no se especifican; el modelo de 4B esta pensado para navegador con WebGPU (GPU integrada o dedicada de portatil). Para servidor no hay datos de referencia.
- Cabe en GPU de consumo: si, los modelos de 0,8B en Q4_K_M caben en cualquier GPU con 2 GB o mas; el de 4B en Q4_K_M requiere unos 3 GB y cabe en GPUs de 8 GB.
- Opciones de despliegue: llama.cpp (`llama-server`, build b11889) para los GGUF; sherpa-onnx para STT; ONNX Runtime y OpenVINO para vision; MediaPipe Tasks para gestos y landmarks.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| themaker (Qwen3.5-0.8B fine-tune) | 0,8B | 2048 tokens en despliegue | other (base Apache-2.0) | Robotica educativa offline, bilingue ko/en, tool calling fisico |
| Gemma 3 1B IT | 1B | no disponible en la informacion | Gemma Terms of Use | Asistente general; en las pruebas del autor obtiene 46/59 en global y 0% en herramientas |
| Qwen3.5-0.8B base | 0,8B | no disponible | Apache-2.0 | Modelo generalista sin ajuste educativo ni formato de herramientas |
| themaker-4b (Qwen3.5-4B fine-tune) | 4B | no disponible | other (base Apache-2.0) | Version grande para navegador con WebGPU |

La comparativa se limita a los modelos citados en la propia model card; no se dispone de datos de otros modelos de robotica educativa para contrastar.

## Limitaciones y advertencias

- El autor reconoce que el modelo se preocupa en exceso (aconseja descansar ante heridas leves) y que al mezclar turnos previos puede producir frases poco naturales o afirmar hechos incorrectos.
- Los colores expresados con nombres de objetos ("color mandarina", "color cesped") se fallan con frecuencia.
- El contexto de despliegue es de solo 2048 tokens, insuficiente para conversaciones largas o documentos extensos.
- Solo se soportan coreano e ingles; no hay soporte declarado de castellano.
- La licencia es "other" y el paquete mezcla componentes con licencias distintas (Gemma Terms of Use, Apache-2.0, OpenRAIL-M, FunASR, MIT); el uso comercial exige revisar cada carpeta y, en particular, los terminos de Gemma para `general.gguf` y OpenRAIL-M para el TTS.
- El dato de parametros de safetensors (3,67B) no cuadra con la model card; conviene verificar los artefactos antes de dimensionar el hardware.
- Los benchmarks son pruebas internas con correccion por reglas, no comparables con evaluaciones academicas, y pueden estar sesgados hacia v3.1.
- El modelo esta disenado para un robot concreto con un formato de herramientas especifico; reutilizarlo fuera de ese contexto requiere adaptar el system prompt.
- Riesgo de alucinacion inherente a modelos de 0,8B, especialmente en conocimiento factual.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/leeyunjai/themaker
- Terminos de uso de Gemma 3: https://ai.google.dev/gemma/terms
- Repositorio de llama.cpp (build b11889 citado): no disponible en la informacion
- Paper o blog del autor: no disponible en la informacion
- Demo o Space: mencionado en la model card ("체험 Space") pero sin URL en la informacion disponible
