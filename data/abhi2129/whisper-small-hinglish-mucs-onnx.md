# Abhi2129/whisper-small-hinglish-mucs-onnx

## Resumen

Whisper-small-hinglish-mucs-onnx es una version ONNX cuantizada a 8 bits de un ajuste fino de `openai/whisper-small` especializado en reconocimiento automatico del habla (ASR) con cambio de codigo hindi-ingles (hinglish). Lo desarrolla el usuario de Hugging Face Abhi2129 y esta pensado para ejecutarse directamente en el navegador mediante transformers.js, lo que lo convierte en una opcion practica para transcripcion en cliente sin servidor.

El modelo parte de Whisper-small (arquitectura encoder-decoder transformer de OpenAI, unos 244 millones de parametros) y se ha ajustado sobre la subtarea hindi-ingles del corpus MUCS 2021. El autor reporta un S-WER de 37,25 y un T-WER de 31,00 sobre el conjunto de test de 3.136 segmentos antes de la cuantizacion. La exportacion se realizo con Optimum y se cuantizo dinamicamente a 8 bits, generando un encoder de 92 MB y un decoder fusionado de 194 MB.

Su relevancia actual radica en que cubre un nicho poco atendido: ASR para habla code-switched hindi-ingles con despliegue ligero en web. El repo ocupa 0,3 GB, lo que facilita su integracion en aplicaciones frontend, aunque el entrenamiento sobre tutoriales tecnicos limita su precision en habla conversacional o con ruido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (encoder-decoder transformer) |
| Parametros totales | ~244 millones (heredados de whisper-small) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s propia de Whisper) |
| Tipos de cuantizacion | ONNX dinamico 8 bits (q8) |
| Idiomas soportados | hindi (hi), ingles (en); entrenado para hinglish |
| Licencia | mucs-2021-data-terms |
| Formato de pesos | ONNX (encoder_model_quantized.onnx, decoder_model_merged_quantized.onnx) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura estandar de Whisper-small: un encoder y un decoder transformer con atencion completa, disenados para transcripcion de audio de hasta 30 segundos por ventana. Sobre esa base, el autor realizo un ajuste fino completo sobre la subtarea hindi-ingles del corpus MUCS 2021, orientada a habla con alternancia de codigos entre hindi e ingles.

No se dispone de informacion detallada sobre el numero de tokens de audio de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO. El autor indica que el entrenamiento se realizo sobre tutoriales tecnicos hablados. La exportacion a ONNX se hizo con Optimum, seguida de una cuantizacion dinamica a 8 bits que reduce el encoder a 92 MB y el decoder fusionado a 194 MB, habilitando su ejecucion en transformers.js.

## Capacidades

- Transcripcion de voz (speech-to-text) en hindi, ingles y habla code-switched hinglish.
- Ejecucion en navegador mediante transformers.js con el pipeline `automatic-speech-recognition`.
- Soporte de tareas de transcripcion con parametro de idioma (`language: "hindi"`, `task: "transcribe"`).
- Procesamiento de audio en formato 16 kHz mono.
- Manejo de audio largo mediante troceado manual en segmentos de hasta 20 segundos (el modelo no gestiona automaticamente audios largos).
- No dispone de tool calling, capacidades de agente, vision ni audio generativo.

## Casos de uso

- Transcripcion en navegador de notas de voz en hinglish: el modelo se integra con transformers.js y procesa audio 16 kHz mono directamente en el cliente, evitando enviar datos a un servidor y aprovechando su cuantizacion a 8 bits para reducir el peso descargado.
- Subtitulado de tutoriales tecnicos en hindi-ingles: al haberse entrenado sobre tutoriales tecnicos hablados, es adecuado para generar subtitulos de contenido formativo en ese dominio, troceando el audio en segmentos de hasta 20 segundos.
- Aplicaciones web de accesibilidad para hablantes bilingues: permite transcribir dictado por voz en interfaces web con soporte hindi-ingles sin infraestructura backend.
- Prototipado rapido de ASR code-switched: su formato ONNX y 0,3 GB de repo facilitan experimentar con transcripcion hinglish en entornos de desarrollo ligeros.
- Procesamiento de audio en dispositivos con recursos limitados: la cuantizacion q8 (92 MB encoder + 194 MB decoder) permite ejecucion en equipos sin GPU dedicada.
- Investigacion sobre code-switching: sirve como punto de partida o linea base para estudiar ASR en habla con alternancia hindi-ingles, dado que el autor publica los WER de referencia.

## Benchmarks y rendimiento

El autor reporta los siguientes resultados sobre el conjunto de test de 3.136 segmentos de MUCS 2021 (subtarea hindi-ingles), medidos antes de la cuantizacion:

| Metrica | Valor |
|---|---|
| S-WER | 37,25 |
| T-WER | 31,00 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ni comparaciones con modelos alternativos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; los pesos cuantizados suman aproximadamente 286 MB (92 MB encoder + 194 MB decoder), por lo que el consumo es bajo.
- GPU recomendadas: no disponible; el modelo esta disenado para ejecucion en navegador, por lo que no requiere GPU dedicada.
- Cabe en GPU consumer: si, previsiblemente en cualquier GPU consumer e incluso en CPU, dado el tamano reducido de los pesos q8.
- Opciones de despliegue: transformers.js (libreria principal), ejecucion en navegador via ONNX Runtime Web. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto audio | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| whisper-small-hinglish-mucs-onnx | ~244 M | 30 s por ventana | hi, en (hinglish) | mucs-2021-data-terms | ONNX q8 |
| openai/whisper-small | ~244 M | 30 s por ventana | multilingue | MIT (OpenAI) | safetensors, ONNX |
| Abhi2129/whisper-small-hinglish-mucs-ct2 | ~244 M | 30 s por ventana | hi, en | mucs-2021-data-terms | CTranslate2 |

El modelo se diferencia de `openai/whisper-small` por su ajuste especifico a hinglish y su cuantizacion ONNX para navegador; frente a la version CTranslate2 del mismo autor, esta variante esta orientada a transformers.js en lugar de servidores CTranslate2. No se dispone de datos de rendimiento de los modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Precisión reducida en habla conversacional o con ruido: el autor advierte que el entrenamiento se baso en tutoriales tecnicos hablados, por lo que la exactitud cae fuera de ese dominio.
- Riesgo de alucinacion y errores de transcripcion: los WER reportados (S-WER 37,25 / T-WER 31,00) indican una tasa de error considerable, incluso antes de la cuantizacion.
- Limitacion de audio largo: requiere troceado manual en segmentos de hasta 20 segundos; no gestiona automaticamente audios largos.
- Incompatibilidad con ciertos parametros de decodificacion: el autor indica evitar `repetition_penalty` y `no_repeat_ngram_size`, que provocan el cierre prematuro de segmentos.
- Restricciones de licencia: el uso esta sujeto a los terminos de datos de MUCS 2021 (mucs-2021-data-terms), que deben revisarse antes de cualquier uso comercial.
- Cobertura limitada de idiomas: solo hindi e ingles; no soporta otros idiomas.
- Sesgos conocidos: no disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Abhi2129/whisper-small-hinglish-mucs-onnx
- Version CTranslate2: https://huggingface.co/Abhi2129/whisper-small-hinglish-mucs-ct2
- Demo en navegador: https://abhinav73888.github.io/clear-hinglish-code-mixed-asr/
- Codigo de la demo: https://github.com/Abhinav73888/clear-hinglish-code-mixed-asr
- Terminos de licencia MUCS 2021: https://navana-tech.github.io/MUCS2021/
- Modelo base: https://huggingface.co/openai/whisper-small
