# hasnain90/pocket-voice

## Resumen

pocket-voice es un paquete de agente de voz autoalojado publicado por el usuario hasnain90 en Hugging Face. No es una red neuronal única ni un modelo afinado, sino un conjunto versionado de cinco modelos pequeños más un manifiesto (`config.json`) que los orquesta: detección de actividad de voz (Silero VAD), detección de fin de turno (Smart Turn v3.2), reconocimiento de voz (Moonshine base en inglés), generación de respuestas (Qwen3-1.7B en GGUF Q4_K_M) y síntesis de voz (Kokoro-82M en ONNX con 54 voces). El paquete completo ocupa unos 1,6 GB y el repositorio 2,8 GB.

El problema que resuelve es el de montar un agente conversacional de voz completo sin depender de APIs externas: escucha, decide cuándo has terminado de hablar, transcribe, responde y habla, con streaming en cada etapa y soporte de interrupciones (barge-in). La innovación práctica está en la lógica de turno: tras 0,4 s de silencio, Smart Turn juzga a partir de los últimos 8 s de audio si la frase está completa y espera hasta 1,2 s si no lo está, y los ruidos de asentimiento ("uh-huh", "okay") ya no cortan al agente salvo que contengan una palabra de parada.

Es relevante para desarrolladores que quieran un agente de voz local, inspeccionable y con licencias permisivas (Apache-2.0, MIT, BSD-2-Clause según el componente), ejecutable en hardware de consumo. La configuración está pensada solo para inglés. El recuento de parámetros reportado en safetensors (1.720.574.976) corresponde al componente lingüístico Qwen3-1.7B; el resto de etapas son modelos mucho más pequeños en ONNX y GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de cinco etapas: Silero VAD (ONNX), Smart Turn v3.2 (ONNX), Moonshine base encoder-decoder (ASR), Qwen3-1.7B transformer denso (LLM, GGUF), Kokoro-82M (TTS, ONNX) |
| Parametros totales | 1.720.574.976 (componente LLM Qwen3-1.7B, dato real en safetensors); el resto de etapas no reporta recuento en la informacion disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el LLM es Qwen3-1.7B; la model card no declara la ventana configurada) |
| Tipos de cuantizacion | Q4_K_M para el LLM (GGUF); ONNX para VAD, turn detection y TTS; no se listan otras cuantizaciones |
| Idiomas soportados | Ingles (reconocedor, ajustes de turno y prompt); el pack de voces Kokoro cubre otros idiomas pero no se usan en esta configuracion |
| Licencia | Apache-2.0 (proyecto y LLM); componentes con MIT (Silero VAD, Moonshine, export Kokoro) y BSD-2-Clause (Smart Turn v3.2) |
| Formato de pesos | ONNX (VAD, turn detection, TTS), GGUF (LLM), encoder/decoder/tokenizer de Moonshine, `voices-v1.0.bin` para voces |

## Arquitectura y entrenamiento

pocket-voice no entrena ni fusiona nada: empaqueta copias sin modificar de releases upstream y las une mediante `config.json`, que fija temporizacion de fin de turno, umbrales de interrupcion, system prompt, voz y parametros de muestreo. Cada etapa es un tipo de red distinto y se ejecuta por separado: Silero VAD detecta voz, Smart Turn v3.2 clasifica fin de turno sobre los ultimos 8 s de audio, Moonshine base transcribe en ingles, Qwen3-1.7B genera la respuesta y Kokoro-82M la sintetiza a 24 kHz. El repositorio incluye `SHA256SUMS` con los bytes exactos probados y los textos de licencia de cada componente en `LICENSES/`.

El detalle de datos de entrenamiento de cada componente no se recoge en la informacion proporcionada; corresponde a las model cards de Silero VAD, Smart Turn v3.2, Moonshine, Qwen3-1.7B y Kokoro-82M. La innovacion tecnica del paquete esta en la capa de orquestacion: decision de fin de turno basada en audio (no en un silencio fijo de 0,6 s como en 0.1.0), filtrado de ruidos de asentimiento mediante palabras de parada, soporte de interrupcion real con cancelacion de eco en el cliente, y un harness de evaluacion con llamadas de farmacia guionizadas. La version 0.2.0 requiere desactivar el modo thinking de Qwen3 en la plantilla de chat.

## Capacidades

- Reconocimiento de voz en ingles con Moonshine base y correccion de vocabulario propio mediante fichero de terminos.
- Deteccion de actividad de voz y de fin de turno con juicio sobre audio, no solo silencio.
- Generacion de respuestas conversacionales multi-turno con Qwen3-1.7B.
- Sintesis de voz con 54 voces del pack Kokoro v1.0.
- Streaming en cada etapa: transcripcion, texto de respuesta y audio de salida.
- Interrupciones (barge-in): el usuario puede hablar encima del agente y este se detiene.
- Distincion entre ruidos de asentimiento ("uh-huh", "okay") y ordenes de parada ("wait", "no", "sorry").
- Inyeccion de conocimiento de negocio (`--knowledge facts.md`), vocabulario (`--vocabulary words.txt`) y guardarrailes (`--guardrails rules.txt`).
- API Python (`VoiceModel`, `conversation().stream()`) y servidor HTTP con pagina de prueba en navegador.
- No se documenta soporte de tool calling, vision, audio de entrada distinto de voz ni razonamiento multi-paso mas alla del dialogo.

## Casos de uso

- Atencion telefonica de farmacia: el ejemplo incluido en `evals/pharmacy/` usa fichero de hechos, vocabulario y guardarrailes para responder consultas y derivar preguntas de seguridad de medicamentos al farmaceutico; en la evaluacion se enviaron 3/3 preguntas de seguridad frente a 0/1 en la version anterior.
- Recepcion de llamadas de negocio: cargando `facts.md` con horarios, direcciones y precios, el agente responde preguntas frecuentes y evita inventar datos que no estan en el fichero.
- Agente de voz embebido en aplicaciones de escritorio o web: el servidor local (`pocket-voice serve`) y la pagina de navegador permiten probar el flujo completo con cancelacion de eco nativa del navegador.
- Transcripcion con vocabulario de dominio: el fichero de vocabulario corrige terminos tecnicos o nombres propios; en la evaluacion los errores de palabras pasaron del 2,6 % a 0 % tras la correccion.
- Sistemas de voz con interrupcion natural: util en asistentes donde el usuario necesita cortar al agente; la interrupcion real detuvo al agente en 0,61-0,65 s en la prueba sobre Apple M4 Pro.
- Prototipado e investigacion de turn-taking: el harness de evaluacion y los ajustes de temporizacion en `config.json` permiten experimentar con umbrales de silencio y decision de fin de turno.
- Despliegue autoalojado con requisitos de privacidad: al ejecutarse en local con modelos de pesos abiertos, el audio no sale del equipo.

## Benchmarks y rendimiento

Resultados de la evaluacion propia del autor: llamadas de farmacia guionizadas con voces sinteticas, en tiempo real, sobre Apple M4 Pro con el LLM en Metal.

| Metrica | 0.1.0 | 0.2.0 con facts, vocabulary y guardrails |
|---|---|---|
| Respuestas correctas | 5/15 | 14/15 |
| Llamante cortado a mitad de frase | 2 | 1 |
| "Uh-huh" u "okay" detuvieron al agente | 2/2 | 0/2 |
| Interrupcion real detuvo al agente | 1/1, 0,67 s | 1/1, 0,61-0,65 s |
| Ultima palabra del llamante a primer audio de respuesta (mediana) | 1,94 s | 1,47 s |
| Palabras mal oidas | 2,6 % | 0 % tras correccion de vocabulario |
| Pregunta de seguridad de medicamentos derivada al farmaceutico | 0/1 | 3/3 |

Ademas, `pocket-voice bench` mide una mediana de 0,62 s desde el fin de turno hasta el primer audio de respuesta en la misma maquina. En la comparacion entre LLM, Qwen3-1.7B respondio 45/45 preguntas guionizadas frente a 41/45 de Qwen2.5-1.5B con los mismos hechos. No hay benchmarks publicados de MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el paquete completo son 1,6 GB de pesos, y el LLM en Q4_K_M es el componente mas pesado.
- GPU recomendadas: no se listan en la model card; la evaluacion se hizo en Apple M4 Pro con el LLM en Metal.
- Cabe en GPU de consumo: si, por el tamano del paquete (1,6 GB) y el uso de GGUF Q4_K_M y ONNX, aunque no se confirma con cifras de VRAM.
- Opciones de despliegue: servidor propio `pocket-voice serve` (Python, `uv`), API Python `VoiceModel`, llama.cpp para el LLM (tag `llama-cpp`), ONNX Runtime para VAD, turn detection y TTS, e imagenes Docker publicadas en el repositorio de GitHub.
- Latencia: mediana de 0,62 s del fin de turno al primer audio de respuesta y 1,47 s de la ultima palabra del llamante al primer audio en la evaluacion. Throughput no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pocket-voice | Paquete de agente de voz (5 etapas) | 1,72 B en el LLM; paquete de 1,6 GB | No disponible | Apache-2.0 (con componentes MIT y BSD-2-Clause) | Hugging Face, GitHub, Docker |
| Qwen3-1.7B | LLM denso | 1,7 B | No disponible en esta ficha | Apache-2.0 | Hugging Face |
| Silero VAD | Detector de actividad de voz | No disponible | No aplica | MIT | GitHub |
| Kokoro-82M | TTS | 82 M | No aplica | Apache-2.0 (modelo), MIT (export) | Hugging Face |

No se dispone de comparativas con otros paquetes de agente de voz completos en la informacion proporcionada.

## Limitaciones y advertencias

- El ajuste de turn-taking se hizo con un llamante sintetico; el autor recomienda validarlo con grabaciones de llamadas reales antes de fiarse de las cifras.
- Un modelo de 1,7 B inventa hechos cuando no los tiene y no sigue de forma fiable instrucciones del tipo "nunca respondas X"; hay que darle un fichero de hechos y poner lo prohibido en guardarrailes.
- La interrupcion requiere cancelacion de eco en el cliente (los navegadores la aportan); sin ella el agente puede oirse a si mismo y detenerse.
- Solo ingles en esta configuracion: el reconocedor, los ajustes de turno y el prompt estan en ingles, aunque el pack de voces cubra otros idiomas.
- La licencia del proyecto es Apache-2.0, pero cada componente conserva la suya (MIT, BSD-2-Clause); conviene revisar `LICENSES/` antes de uso comercial.
- Riesgo de alucinacion en respuestas de negocio si no se aporta el fichero de conocimiento; el propio autor lo senala como limitacion.
- No se documentan sesgos especificos del paquete; los sesgos heredados dependen de los modelos upstream (Qwen3, Moonshine, Kokoro).

## Enlaces

- Hugging Face: https://huggingface.co/hasnain90/pocket-voice
- Repositorio GitHub (codigo, servidor, pagina de prueba, evaluacion, Docker): https://github.com/Hasnaincodeunzip1/pocket-voice
- Silero VAD: https://github.com/snakers4/silero-vad
- Smart Turn v3.2: https://huggingface.co/pipecat-ai/smart-turn-v3
- Moonshine base: https://huggingface.co/UsefulSensors/moonshine
- Qwen3-1.7B: https://huggingface.co/Qwen/Qwen3-1.7B
- Qwen3-1.7B GGUF (Unsloth): https://huggingface.co/unsloth/Qwen3-1.7B-GGUF
- Kokoro-82M: https://huggingface.co/hexgrad/Kokoro-82M
- kokoro-onnx: https://github.com/thewh1teagle/kokoro-onnx
