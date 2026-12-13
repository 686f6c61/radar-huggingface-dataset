# lokutor-ai/oido-ctc-small-stream-int8

## Resumen

Oído streaming es la variante de baja latencia del proyecto Oído, desarrollada por lokutor-ai. Se trata de un ajuste fino del modelo `nvidia/stt_en_conformer_ctc_small` (13 millones de parámetros, arquitectura Conformer con cabecera CTC) orientado a reconocimiento automático del habla en inglés directamente sobre un microcontrolador ESP32-S3, sin acelerador neuronal. El modelo procesa el audio a medida que llega en fragmentos de 1,28 s (32 frames) con 5 s de contexto izquierdo, de modo que el texto parcial aparece mientras el usuario habla y solo queda por computar el último fragmento al terminar.

La relevancia del modelo reside en su objetivo de despliegue: inferencia int8 sobre un chip de 240 MHz de doble núcleo con 8 MB de PSRAM y 16 MB de flash. En placa alcanza un factor de tiempo real de 1,96x en modo streaming (es decir, va por detrás del habla), con una espera de 4,1 a 11,1 s para el texto final en clips de 3,6 a 10,6 s. El autor reconoce que el modo de doble núcleo aún no funciona correctamente sobre silicio, lo que explica que el chip sea más lento que el tiempo real.

El modelo se distribuye como pesos cuantizados a int8 en formato `.tnm` para el firmware del proyecto, con licencia CC-BY-SA-4.0, y cuenta con un artículo asociado (arXiv 2610.13447) y un repositorio en GitHub con el código del firmware y las herramientas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer con cabecera CTC (derivada de nvidia/stt_en_conformer_ctc_small) |
| Parametros totales | 13 M (modelo base); tamano del artefacto 14,0 MB |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 5 s de contexto izquierdo en streaming; modo full-context disponible |
| Tipos de cuantizacion | int8 (aritmetica int8 en chip) |
| Idiomas soportados | en (ingles) |
| Licencia | cc-by-sa-4.0 |
| Formato de pesos | `.tnm` (formato propio del firmware Oído); no disponible en safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo parte de `nvidia/stt_en_conformer_ctc_small`, un Conformer de 13 M de parámetros con cabecera CTC entrenado por NVIDIA para ASR en inglés. El ajuste fino de lokutor-ai adapta el encoder para operar en modo streaming: procesa fragmentos de 1,28 s (32 frames) con 5 s de contexto izquierdo, de forma que la decodificación es incremental y el texto parcial se emite durante el habla. El mismo artefacto puede ejecutarse en modo full-context (utterance), con mayor precisión pero mayor latencia.

El entrenamiento utilizó los datasets LibriSpeech, Common Voice 17.0, Multilingual LibriSpeech y People's Speech, con aumentación de ruido, música, babble y reverberación para conservar la robustez del modelo original. La cuantización a int8 se realizó para que la aritmética se ejecute en el ESP32-S3 sin acelerador neuronal. No se detalla en la información disponible el número exacto de tokens de audio ni si se aplicaron técnicas de RLHF o DPO (no aplicables habitualmente a un modelo CTC).

## Capacidades

- Reconocimiento automático del habla en inglés con salida CTC.
- Modo streaming con emisión de texto parcial durante el habla (fragmentos de 32 frames).
- Modo full-context (utterance) para mayor precisión cuando la latencia no es crítica.
- Decodificación greedy y decodificación con modelo de lenguaje externo (1,3 MB adicionales) que reduce el WER.
- Robustez ante ruido, música, babble y reverberación gracias a la aumentación de entrenamiento.
- Ejecución on-device en ESP32-S3 sin conexión a red ni acelerador neuronal.
- No soporta tool calling, function calling, agentes, visión, audio de salida ni capacidades multimodales.

## Casos de uso

- Comandos de voz en dispositivos empotrados: el modelo permite reconocer órdenes cortas en un ESP32-S3 sin conexión, con un WER de 6,27 en LibriSpeech clean y texto parcial durante el habla, adecuado para interfaces de voz de bajo coste.
- Domótica y electrodomésticos: integración en placas de 8 MB de PSRAM para activar funciones por voz local, evitando enviar audio a la nube y reduciendo coste y latencia de red.
- Subtitulado en directo de baja latencia en hardware barato: el modo streaming emite texto parcial mientras se habla, útil para pantallas o displays conectados a microcontroladores.
- Transcripción de notas de voz en dispositivos portátiles: el modo full-context ofrece mayor precisión (WER 4,07 en clean) cuando el audio se procesa tras la grabación.
- Investigación en TinyML y ASR en el borde: sirve como referencia reproducible para estudiar cuantización int8 y decodificación CTC en microcontroladores, con paper, firmware y muestras de audio publicados.
- Prototipado de asistentes por voz de bajo consumo: el modelo corre en un único núcleo del ESP32-S3 y permite validar pipelines de captura, inferencia y decodificación con LM antes de migrar a la variante v2 en tiempo real.
- Educación y demos: el `live_demo.py` del repositorio permite probar el modelo en host con el mismo código C del firmware, facilitando la docencia sobre ASR empotrado.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente):

| Benchmark | Metrica | Resultado |
|---|---|---|
| LibriSpeech test-clean | WER streaming (32 frames), greedy | 6,27 % |
| LibriSpeech test-other | WER streaming (32 frames), greedy | 13,06 % |
| LibriSpeech test-clean | WER streaming + LM | 4,86 % |
| LibriSpeech test-other | WER streaming + LM | 11,03 % |
| LibriSpeech test-clean | WER full-context, greedy | 4,07 % |
| LibriSpeech test-other | WER full-context, greedy | 8,97 % |
| LibriSpeech test-clean | WER full-context + LM | 3,43 % |
| LibriSpeech test-other | WER full-context + LM | 7,78 % |
| 14 condiciones de ruido y reverberacion (300 frases) | WER medio con LM | 8,96 streaming / 6,22 full-context |

Comparativas citadas en la model card: Oído int8 en modo utterance obtiene 3,70 / 8,23; Espressif MultiNet7 en el mismo chip, 8,5 / 21,3; Whisper tiny.en en fp32 sobre portátil, 6,3 / 15,9 (subconjuntos de 500 utterances). En las 14 condiciones de ruido, Whisper tiny.en obtiene 12,1 de WER medio.

## Requisitos de hardware

- Inferencia objetivo: ESP32-S3 (240 MHz doble núcleo, 8 MB PSRAM, 16 MB flash, sin acelerador neuronal); placa de referencia ESP32-S3-WROOM-1-N16R8.
- Artefacto de 14,0 MB en int8; el modelo de lenguaje opcional añade 1,3 MB.
- VRAM estimada para inferencia en GPU: no disponible (el modelo está pensado para microcontrolador; no se publican requisitos de GPU).
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: no aplica; el destino es un microcontrolador.
- Opciones de despliegue: firmware propio del repositorio `lokutor-ai/oido` (carpeta `esp32/host`), `live_demo.py` en host y modo micrófono del firmware. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput medidos en placa (un núcleo): factor de tiempo real 1,96x en streaming y 2,04x en utterance; el texto final aparece 4,1–11,1 s tras la última muestra en clips de 3,6–10,6 s (unos 4 s para un comando de 3,7 s); el paso tras el último fragmento tarda 1,1 s de media (0,8–1,6 s) cuando el chip ha seguido el ritmo. Se suma una espera de 0,8 s de fin de habla.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER LibriSpeech clean/other | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| oido-ctc-small-stream-int8 | 13 M | 5 s contexto izq. (streaming) | 6,27 / 13,06 (streaming, greedy) | CC-BY-SA-4.0 | Hugging Face + firmware GPLv3 |
| oido-ctc-small-int8 | 13 M | full-context | 3,70 / 8,23 (utterance) | CC-BY-4.0 | Hugging Face |
| oido-ctc-small-int4 | 13 M | full-context | no disponible | CC-BY-SA-4.0 | Hugging Face |
| Espressif MultiNet7 | no disponible | no disponible | 8,5 / 21,3 | no disponible | ESP-SR |
| Whisper tiny.en | 39 M | 30 s | 6,3 / 15,9 (fp32, subconjuntos) | MIT | OpenAI / Hugging Face |

## Limitaciones y advertencias

- Solo inglés; no soporta otros idiomas (existe una variante separada en español con otra licencia).
- En placa, el modelo va más lento que el tiempo real (factor 1,96x), por lo que la cola de audio pendiente crece con la duración del habla y la latencia final puede superar los 10 s en clips largos.
- El modo de doble núcleo no funciona correctamente sobre silicio según el autor; los resultados en placa igualan al host en 12 de 12 clips en utterance y 10 de 12 en streaming.
- Los WER publicados proceden de la compilación host del motor del firmware (mismo código C y aritmética int8), no de mediciones verificadas de forma independiente.
- Riesgo de alucinación y errores de transcripción en condiciones de ruido, acentos no representados en el entrenamiento o vocabulario fuera de dominio; el WER sube a 13,06 en test-other sin LM.
- Licencia CC-BY-SA-4.0: obliga a compartir bajo la misma licencia las obras derivadas; el código del firmware es GPLv3 con licencias comerciales disponibles por separado. Revisar compatibilidad antes de uso comercial.
- El formato `.tnm` es propio del proyecto; no hay pesos en safetensors ni GGUF, lo que limita su uso fuera del ecosistema Oído.
- El modelo base original es de NVIDIA; conviene verificar las condiciones de la licencia del modelo base para usos derivados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lokutor-ai/oido-ctc-small-stream-int8
- Paper: https://huggingface.co/papers/2610.13447
- Repositorio de código y firmware: https://github.com/lokutor-ai/oido
- Muestras de audio: https://lokutor-ai.github.io/oido/
- Variante v2 en tiempo real: https://huggingface.co/lokutor-ai/oido-v2-realtime-int4
- Demo en navegador: https://huggingface.co/spaces/lokutor-ai/oido-demo
- Variante en español: https://huggingface.co/lokutor-ai/oido-es-ctc-small-int8
- Variante utterance int8: https://huggingface.co/lokutor-ai/oido-ctc-small-int8
- Variante int4: https://huggingface.co/lokutor-ai/oido-ctc-small-int4
- Modelo base: https://huggingface.co/nvidia/stt_en_conformer_ctc_small
- Detalles del modo streaming: https://github.com/lokutor-ai/oido#low-latency-streaming-mode
