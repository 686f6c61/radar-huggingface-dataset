# atasoglu/seda-live-v1

## Resumen

seda-live-v1 es un modelo turco de voz a voz (speech-to-speech) para conversacion en directo, desarrollado por el usuario atasoglu. Responde en voz normalmente en menos de un segundo y, mientras ya esta hablando, sigue razonando la respuesta. La conversacion es half-duplex: los turnos se alternan y el modelo se detiene si el usuario le interrumpe.

Tecnicamente es un sistema modular que reutiliza un unico Gemma 4 E2B cuantizado a 4 bits en tres roles: Talker (con un adaptador LoRA que emite una frase corta inmediata), Reasoner (piensa mientras esa frase se reproduce) y Chat (responde directamente saludos y charla trivial). A esto se suman modelos pequenos en CPU para reconocimiento de voz, formateo de texto, sintesis de voz (48 kHz) y deteccion de actividad vocal. En conjunto, todas las piezas suman unos 5.000 millones de parametros, 4.600 millones de ellos en Gemma; el repositorio ocupa 4,0 GB.

Es relevante ahora porque demuestra un patron de "talker-reasoner" con relleno conversacional (conversational infill) que reduce la latencia percibida sin renunciar al razonamiento, ejecutable en navegador con WebGPU sobre una GPU de 4 GB o mas, y con compatibilidad con llama.cpp y GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sistema modular sobre Gemma 4 E2B (4 bits) con tres roles (Talker con LoRA, Reasoner, Chat); ASR, formateador, TTS y VAD como modelos auxiliares |
| Parametros totales | ~5.000 millones en el conjunto del sistema; ~4.600 millones en Gemma (segun la model card; el Hub solo cuenta uno de los archivos) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M para Gemma; LoRA en f16 (GGUF); cuantizaciones GGUF de los modulos auxiliares; ONNX y WebGPU en el despliegue de navegador |
| Idiomas soportados | Turco (tr) unicamente |
| Licencia | Mixta por carpetas: cada componente conserva su licencia; Talker LoRA y router bajo CC BY-SA 4.0 |
| Formato de pesos | GGUF (gemma, talker, asr, formatter, tts), ONNX/WebGPU en el runtime de navegador |

## Arquitectura y entrenamiento

La arquitectura combina un LLM compartido por roles con un pipeline de voz separado. Un VAD Silero v6.3 detecta cuando el usuario deja de hablar mientras seda-v0.2 ya transcribe; el formateador anade puntuacion y mayusculas y unas reglas convierten numeros escritos en cifras. Un router (19 KB) decide el flujo: saludos y agradecimientos van a Chat, el resto al Talker y al Reasoner. En la version de navegador, el Talker arranca primero y el Reasoner se activa tras la primera frase (como maximo 0,4 s despues); si la respuesta tarda, una frase fija ("Bir saniye daha lutfen.") cubre la pausa. El TTS EMA Lightning sintetiza la respuesta frase a frase. El encoder de imagen (`mmproj`, 227 MB) es opcional, y cuando hay una imagen en la conversacion el router se omite.

El Talker se entrena sobre el dataset ConvFill-TR-10k (atasoglu/convfill-dataset-tr-10k); el router, sobre frases sinteticas generadas por modelos abiertos. La model card no detalla numero de tokens de entrenamiento del LLM base ni uso de RLHF/DPO. Los modulos gemma y talker se ejecutan en llama.cpp con `llama-server`, seleccionando rol por peticion con la escala de LoRA (`1.0` para el Talker, `0.0` para Reasoner y Chat).

## Capacidades

- Generacion de voz a voz en turco para conversacion en directo, con relleno conversacional que disimula la latencia de razonamiento.
- Modo "talker-reasoner": emite una frase corta inmediata y sigue pensando mientras se reproduce.
- Router interno que distingue charla trivial de consultas que requieren razonamiento.
- Reconocimiento automatico de voz y formateo de la transcripcion (puntuacion, mayusculas, conversion de numeros).
- Sintesis de voz a 48 kHz con una voz sintetica disenada a partir de una descripcion textual.
- Interrupcion por voz: el modelo deja de hablar si el usuario interrumpe.
- Entrada de imagen opcional mediante el encoder `mmproj` de Gemma.
- Ejecucion on-device en navegador con WebGPU y despliegue en llama.cpp vía GGUF.

## Casos de uso

- Asistente de voz en navegador: se despliega con WebGPU en Chrome o Edge sobre una GPU de 4 GB o mas, sin servidor y con la voz integrada, util para demos y prototipos en turco.
- Terminal de atencion al cliente en turco: el router responde saludos al instante y delega en el Reasoner las consultas complejas, con interrupcion natural por parte del usuario.
- Formacion de idiomas: simulaciones de dialogo hablado en turco con respuesta hablada y soporte opcional de imagenes para escenarios visuales.
- Evaluacion de pipelines talker-reasoner: sirve como referencia reproducible para medir la latencia percibida en sistemas de voz con razonamiento diferido.
- Accesibilidad: dictado y respuesta hablada en dispositivos modestos con GPU de 4 GB, orientado a usuarios con dificultades de lectura o escritura.
- Prototipos de agentes de voz con contexto visual: al activarse el encoder de imagen, el modelo puede comentar una imagen mientras conversa por voz en turco.

## Benchmarks y rendimiento

Datos medidos por el autor en Chrome sobre Windows con una RTX 5070, con voz grabada en lugar de microfono en directo:

| Metrica | Valor |
|---|---|
| Primer sonido tras dejar de hablar | 0,78 s (mediana de 18 preguntas) |
| Inicio de la respuesta real | 7,4 s (mediana de 16 preguntas; 2 seguian pensando tras 25 s) |
| Memoria de graficos | ~2 GB |
| Memoria principal | 2,7 GB |
| Preguntas turcas correctas | 83/100 con razonamiento; 38/100 sin el |

La evaluacion la redacto en su mayor parte un asistente de IA y la puntuo parcialmente otro, sin revision humana. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: unos 2 GB de memoria de graficos en la prueba de referencia (Gemma 4 E2B 4-bit + LoRA + auxiliares), con 2,7 GB de memoria principal.
- Requisito minimo del autor: Chrome o Edge en un ordenador con WebGPU y GPU de al menos 4 GB de memoria.
- GPU probada: RTX 5070. No se han publicado resultados con otras GPU.
- Cabe en GPU de consumo: si, en tarjetas con 4 GB o mas (según el requisito del autor).
- Despliegue: llama-server de llama.cpp para `gemma/` y `talker/` con `-ngl 99 -np 2`; runtime propio de Seda Live para asr, formatter y tts; WebGPU en navegador. Los tags del repositorio incluyen ONNX y GGUF.
- Latencia: 0,78 s hasta el primer sonido y 7,4 s hasta el inicio de la respuesta real (medianas). No se publica throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| seda-live-v1 | ~5.000 M totales (~4.600 M en Gemma) | no disponible | 0,78 s primer sonido; 7,4 s respuesta; 83/100 preguntas en turco | Mixta por carpetas (LoRA y router CC BY-SA 4.0) | Hugging Face, GGUF/ONNX/WebGPU |
| google/gemma-4-E2B-it | 4.600 M (repositorio base) | no disponible | no disponible | No disponible en la informacion | Hugging Face |
| atasoglu/seda-v0.2 | ASR y formateador (99 MB y 32 MB) | no disponible | no disponible | no disponible | Hugging Face |
| canberkkkkkk/ema-lightning | TTS, 34 MB, 48 kHz | no aplica | no disponible | no disponible | Hugging Face |

No hay datos de benchmarks ni de contexto para establecer comparativas de rendimiento entre los modelos anteriores; las tres alternativas son componentes del propio sistema.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible.
- Riesgo de alucinacion: el autor advierte de respuestas erroneas sobre nombres, fechas y datos; no debe usarse para cuestiones medicas, legales, financieras o de emergencia.
- Reconocimiento de voz: pueden confundirse nombres extranjeros, abreviaturas y habla con ruido o de telefono.
- Gestion de turnos: una pausa de medio segundo cierra el turno del usuario (configurable).
- Idioma: solo entiende y habla turco.
- Licencia: el sistema es mixto; cada componente conserva su licencia y el Talker LoRA y el router son CC BY-SA 4.0, lo que impone obligaciones de atribucion y comparticion. Los datos del encabezado indican `license: other` / `license_name: mixed`.
- Voz sintetica: debe avisarse a los oyentes de que la voz es generada y no usarla para suplantar o enganar.
- Evaluacion sin supervision humana en la medicion de calidad, y fiabilidad no verificada con microfono en directo (solo con voz grabada).
- Dependencia del navegador y de WebGPU (Chrome o Edge) en el modo cliente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/atasoglu/seda-live-v1
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Modelo base (ASR/formateador): https://huggingface.co/atasoglu/seda-v0.2
- TTS: https://huggingface.co/canberkkkkkk/ema-lightning
- Talker LoRA: https://huggingface.co/atasoglu/gemma4-e2b-it-ConvFill-TR
- Dataset ConvFill-TR-10k: https://huggingface.co/datasets/atasoglu/convfill-dataset-tr-10k
- Silero VAD: https://github.com/snakers4/silero-vad
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Papers citados: arXiv:2511.07397, arXiv:2607.02770
- Licencia y atribuciones: archivos LICENSE y NOTICE del repositorio
