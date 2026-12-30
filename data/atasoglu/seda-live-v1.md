# atasoglu/seda-live-v1

## Resumen

seda-live-v1 es un modelo turco de conversacion hablada de extremo a extremo (audio a audio) desarrollado por el autor de Hugging Face atasoglu. Su propuesta es un esquema talker-reasoner: el sistema emite una primera frase corta de inmediato y, mientras la esta pronunciando, sigue razonando para producir la respuesta completa. La conversacion es half-duplex: los turnos se alternan y el modelo se detiene cuando el usuario lo interrumpe.

Un unico Gemma 4 E2B cuantizado a 4 bits desempena tres papeles mediante enrutado por peticion: un Talker con adaptador LoRA que dice una frase breve, un Reasoner que piensa mientras esa frase suena y un Chat que responde saludos y charla trivial sin razonamiento. El resto de la cadena (reconocimiento de voz, formateo de texto y sintesis de voz) son modelos pequenos que corren en CPU. El conjunto suma unos 5.000 millones de parametros, de los cuales 4.600 millones corresponden a Gemma.

Es relevante porque demuestra una arquitectura de baja latencia para voz en turco ejecutable tanto en llama.cpp como en navegador con WebGPU, con un repo de 4,3 GB y unos 2 GB de memoria grafica en la prueba publicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Talker-reasoner sobre Gemma 4 E2B cuantizado a 4 bits; looper/chat/router comparten un mismo Gemma; ASR, formateador y TTS como modelos pequenos en CPU; VAD Silero v6.3 |
| Parametros totales | Aproximadamente 5.000 millones en el conjunto (4.600 millones en Gemma); recuento del Hub sin verificar |
| Parametros activos | No disponible (no se declara que Gemma 4 E2B sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4 bits (Gemma 4 E2B Q4_K_M en GGUF; el Talker LoRA se distribuye en f16 GGUF); 4-bit en el modelo base |
| Idiomas soportados | Turco (tr) |
| Licencia | Mixta ("other", license_name: mixed); el Talker LoRA y el router bajo CC BY-SA 4.0; cada componente conserva su licencia (ver LICENSE y NOTICE) |
| Formato de pesos | GGUF (llama.cpp para gemma/ y talker/), ONNX; layouts GGUF propios de Seda Live para asr/, formatter/ y tts/ |

## Arquitectura y entrenamiento

El sistema integra ocho componentes desacoplados: Gemma 4 E2B a 4 bits (3.428 MB), un codificador de imagen opcional mmproj (227 MB), el adaptador LoRA del Talker (193 MB), ASR (99 MB), formateador de puntuacion y mayusculas (32 MB), TTS de una sola voz a 48 kHz (34 MB), router de charla trivial (19 KB) y VAD Silero v6.3 (1,3 MB). Cada pieza es un fichero independiente que puede omitirse o sustituirse; solo Gemma es obligatoria. El flujo es: Silero VAD detecta el fin del turno; el ASR (seda-v0.2) transcribe; el formateador anade puntuacion y mayusculas y convierte numeros en digitos; una lista corta de palabras captura saludos y agradecimientos; para el resto, el router decide entre Chat (charla trivial) y Talker+Reasoner, y el router se omite si hay una imagen en la conversacion.

El Talker se entreno con LoRA sobre atasoglu/gemma4-e2b-it-ConvFill-TR usando el dataset ConvFill-TR-10k (infill conversacional en turco); el router se entreno con frases sinteticas generadas por modelos abiertos. El modo LoRA se controla por peticion en llama-server (`scale: 1.0` para Talker, `scale: 0.0` para Reasoner y Chat). En la version de navegador el Talker arranca primero y el Reasoner le sigue tras la primera frase, como maximo 0,4 s despues; si la respuesta tarda, se intercala una frase fija ("Bir saniye daha lutfen.") para cubrir la pausa. La sintesis corre frase a frase. No se informa de numero de tokens de entrenamiento ni de uso de RLHF o DPO.

## Capacidades

- Conversacion hablada de extremo a extremo en turco con turnos half-duplex e interrupcion por parte del usuario.
- Generacion de una primera frase de relleno de forma inmediata mientras el Reasoner sigue deliberando.
- Razonamiento interno en modo "thinking" integrado en el flujo de voz (se menciona el modo con razonamiento en las pruebas).
- Cambio de rol por peticion (Talker / Reasoner / Chat) sobre un mismo peso cuantizado, con y sin adaptador LoRA.
- Entrada de imagen opcional mediante el codificador mmproj de Gemma 4 E2B; con imagen, el router se desactiva.
- Razonamiento de un solo paso en el Reasoner y ruteo interno de charla trivial en el Chat.
- No se documenta soporte de tool calling, function calling ni agentes multi-paso.

## Casos de uso

- Asistente de voz en turco en navegador: ejecutado con WebGPU (Chrome o Edge, GPU con al menos 4 GB) y la libreria sedalib, ofrece un chat hablado local sin enviar audio a la nube; la primera frase llega en unos 0,78 s de mediana tras terminar de hablar.
- Integracion en aplicaciones de escritorio o kioscos en Rust/C++/Python: los GGUF de gemma/ y talker/ corren en llama.cpp y el resto de piezas son modelos de 19 KB a 99 MB que caben en CPU, lo que permite despliegue sin GPU dedicada de gran memoria.
- Demostracion tecnica de arquitecturas talker-reasoner en investigacion: el diseno separa la voz de relleno del razonamiento y expone el punto de conmutacion de LoRA por peticion, util para medir latencia percibida frente a latencia de respuesta.
- Pruebas de interfaz de voz conversacional en turco: permite validar deteccion de fin de turno (VAD Silero), pausas configurables (0,5 s por defecto) e interrupciones antes de invertir en un servicio en la nube.
- Prototipos educativos o de accesibilidad en dispositivos locales: con cerca de 2 GB de VRAM y 2,7 GB de RAM, el sistema cabe en portatiles con GPU de 4 GB.
- Evaluacion comparativa de estrategias de razonamiento: el modelo reporta un 83 % de acierto en 100 preguntas turcas con razonamiento frente a un 38 % sin razonamiento, util como banco de pruebas para cuantificar el coste de latencia que anade el Reasoner.
- Prototipos de experimentacion multimodal puntual: con mmproj activado se puede acompanar la conversacion de voz de una imagen, aunque no se publican metricas de calidad para ese modo.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---:|
| Primer sonido tras terminar de hablar | 0,78 s (mediana de 18 preguntas) |
| Inicio de la respuesta real | 7,4 s (mediana de 16 preguntas; 2 siguieron pensando tras 25 s) |
| Memoria grafica | Aproximadamente 2 GB |
| Memoria principal | 2,7 GB |
| Acierto en 100 preguntas turcas con razonamiento | 83/100 |
| Acierto en 100 preguntas turcas sin razonamiento | 38/100 |

Las mediciones de latencia se tomaron en Chrome sobre Windows con una RTX 5070, con voz grabada en lugar de microfono en vivo. El test de 100 preguntas fue redactado en su mayoria por un asistente de IA y puntuado en parte por IA, sin revision humana.

## Requisitos de hardware

- VRAM: unos 2 GB en la prueba en navegador; se recomienda GPU con al menos 4 GB de memoria para la version WebGPU.
- RAM: 2,7 GB en la configuracion probada.
- GPU recomendadas: RTX 5070 (medida oficial); cualquier GPU con 4 GB o mas compatible con WebGPU en Chrome o Edge; prueban con `-ngl 99` en llama.cpp.
- Caben en GPU de consumo: si, con 4 GB o mas de memoria. No se proporcionan pruebas para GPU integradas ni para Apple Silicon.
- Opciones de despliegue: llama.cpp (llama-server para gemma/ y talker/), ONNX, sedalib (Python 3.11+ con NVIDIA GPU, `pip install "sedalib[live]"`), y navegador con WebGPU.
- Latencia y throughput: 0,78 s hasta el primer sonido; 7,4 s de mediana hasta el inicio de la respuesta real. No se informa de throughput en tokens/s.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos en la informacion disponible. Se puede apuntar como referencia al modelo base google/gemma-4-E2B-it (el Gemma del conjunto, sin LoRA de Talker ni cadena de voz) y a atasoglu/seda-v0.2 (el modulo ASR y formateador), pero no hay datos comparativos de rendimiento en la informacion proporcionada.

## Limitaciones y advertencias

- Puede dar respuestas incorrectas, especialmente en nombres, fechas y datos factuales; el autor desaconseja su uso para cuestiones medicas, legales, financieras o de emergencia.
- Puede transcribir mal nombres extranjeros, siglas y audio ruidoso o telefonico.
- Las pausas de medio segundo cierran el turno; el umbral se puede cambiar, pero el comportamiento puede sorprender a usuarios lentos.
- Solo habla y entiende turco.
- La conversacion es half-duplex: no hay escucha simultanea real ni solapamiento, a diferencia de los modelos full-duplex.
- La licencia es mixta: cada componente conserva la suya; el Talker LoRA y el router van bajo CC BY-SA 4.0, lo que exige compartir derivados con la misma licencia. Hay que revisar LICENSE y NOTICE antes de uso comercial.
- La voz es sintetica, disenada a partir de un texto descriptivo y no de una grabacion real; el autor pide avisar a los oyentes de que es generada.
- Los resultados de calidad (83/100 y 38/100) no fueron verificados por humanos y proceden de preguntas generadas por IA.
- El tiempo hasta el inicio de la respuesta real (7,4 s de mediana, y dos casos superando los 25 s) puede ser excesivo para dialogos que requieran contenido inmediato; el relleno fijo solo cubre la pausa.
- No hay datos publicados de longitud de contexto; no se puede asumir un contexto largo en conversaciones multi-turno.
- El recuento de parametros del Hub no esta verificado y no debe usarse para inferir VRAM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/atasoglu/seda-live-v1
- Modelo base Gemma 4 E2B: https://huggingface.co/google/gemma-4-E2B-it
- Modelo base seda-v0.2: https://huggingface.co/atasoglu/seda-v0.2
- LoRA de Talker: https://huggingface.co/atasoglu/gemma4-e2b-it-ConvFill-TR
- TTS base: https://huggingface.co/canberkkkkkk/ema-lightning
- Dataset: https://huggingface.co/datasets/atasoglu/convfill-dataset-tr-10k
- Silero VAD: https://github.com/snakers4/silero-vad
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Paquete sedalib: https://pypi.org/project/sedalib/
- Paper: arxiv:2511.07397
- Paper: arxiv:2607.02770
