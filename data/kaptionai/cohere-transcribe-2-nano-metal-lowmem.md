# kaptionai/cohere-transcribe-2-nano-metal-lowmem

## Resumen

Cohere Transcribe 2 Nano es un modelo de reconocimiento automatico del habla (ASR) desarrollado originalmente por Cohere y publicado bajo licencia Apache 2.0. Esta variante concreta, alojada por kaptionai, es una reempaquetado y cuantizacion del modelo base CohereLabs/cohere-transcribe-2.0-nano (revision 5c711e6) orientada a inferencia en dispositivo con memoria reducida sobre Apple Silicon, mediante un runtime Metal parcheado denominado cohere-metal. El objetivo es ejecutar transcripcion de voz en local dentro de la app de escritorio y la extension de navegador de Kaption, sin enviar audio a servidores externos.

El modelo cubre 14 idiomas (ingles, frances, aleman, italiano, espanol, portugues, neerlandes, polaco, griego, arabe, japones, chino, coreano y vietnamita) y esta pensado para mensajes de voz cortos, como notas de audio de WhatsApp, con audio de entrada de 16 kHz mono. La build emplea un encoder cuantizado a 6 bits (grupo 32) y un decoder empaquetado a int4 en tiempo de carga a partir de fuentes fp16, con ventana de 20 segundos y subsampler en mosaico. En un M4 Pro se midieron 538 MB de memoria residente, un RTF de aproximadamente 0,004 y un WER de 3,69 sobre 336 clips.

Es relevante ahora porque demuestra que un modelo ASR de calidad puede desplegarse en hardware de consumo Apple con huella de memoria inferior a 600 MB y latencia muy baja, lo que habilita transcripcion privada y offline en aplicaciones reales. Requiere macOS 26 o superior y Apple Silicon.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder para ASR (base Cohere Transcribe 2.0 Nano); runtime Metal parcheado cohere-metal |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | ventana de audio de 20 s por segmento |
| Tipos de cuantizacion | encoder 6 bits (grupo 32); decoder int4 empaquetado en carga desde fp16; builds alternativas con decoder a 5 bits o mas |
| Idiomas soportados | en, fr, de, it, es, pt, nl, pl, el, ar, ja, zh, ko, vi (14) |
| Licencia | Apache 2.0 |
| Formato de pesos | index.json, src.bin (fp16), weights.bin, vocab.json (formato propio del runtime cohere-metal, no safetensors/GGUF) |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde al modelo Cohere Transcribe 2.0 Nano, un sistema ASR de tipo encoder-decoder transformer. Esta build no reentrena el modelo: parte de la revision 5c711e6 del modelo base y aplica un pipeline de exportacion mediante cohere-metal tools/export.py, seguido de una cuantizacion del encoder a 6 bits con quant_encoder.py de Kaption. El decoder se mantiene en fp16 en origen (src.bin) y se empaqueta a int4 en tiempo de carga, liberando despues el fichero fp16. Se aplica un subsampler en mosaico y se elimina el embedding fp16.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en la informacion proporcionada. La innovacion tecnica destacable es el empaquetado de pesos orientado a memoria baja y la integracion con un runtime Metal nativo de macOS, que permite inferencia en Apple Silicon con un consumo residente medido de 538 MB y un RTF de aproximadamente 0,004 en un M4 Pro.

## Capacidades

- Transcripcion automatica de voz (ASR) en 14 idiomas, con audio de entrada de 16 kHz mono.
- Procesamiento de segmentos de audio de hasta 20 segundos por ventana.
- Deteccion y uso del idioma de la conversacion cuando la aplicacion lo proporciona.
- Inferencia en dispositivo (on-device) sin conexion a red, sobre Apple Silicon con macOS 26 o superior.
- Diseno orientado a mensajes de voz cortos, como notas de audio de mensajeria.
- Integracion en app de escritorio y extension de navegador de Kaption.
- No se documentan capacidades de tool calling, agentes, vision ni audio mas alla de la transcripcion.

## Casos de uso

- Transcripcion de notas de voz de mensajeria: el modelo procesa segmentos de hasta 20 segundos, adecuado para notas de audio de WhatsApp, con latencia muy baja (RTF ~0,004) y sin salir del dispositivo.
- Privacidad y cumplimiento: al ejecutarse en local sobre Apple Silicon, el audio no se envia a servidores externos, lo que facilita el cumplimiento de requisitos de proteccion de datos en entornos sensibles.
- Extension de navegador: transcripcion de mensajes de voz recibidos en el navegador directamente en el equipo del usuario, con una huella de memoria inferior a 600 MB.
- App de escritorio en macOS: integracion en la aplicacion de Kaption para transcribir audio en tiempo real o por lotes con el runtime cohere-metal.
- Subtitulado y actas de reuniones cortas: con ventanas de 20 segundos y baja latencia, puede encadenarse para transcripcion de fragmentos de audio en flujos de productividad.
- Prototipado de ASR multilingue en hardware de consumo: util para desarrolladores que quieran evaluar un pipeline ASR de 14 idiomas en un Mac sin GPU dedicada.
- Investigacion en cuantizacion: sirve como referencia de build de 6 bits en encoder y int4 en decoder para estudiar el impacto en WER y en estabilidad de salida.

## Benchmarks y rendimiento

| Metrica | Valor | Contexto |
|---|---|---|
| WER | 3,69 | 336 clips, M4 Pro |
| RTF | ~0,004 | M4 Pro |
| Memoria residente | 538 MB | M4 Pro |
| CER en chino (decoder 4 bits) | 168% | notas de voz reales en chino |
| CER en chino (decoder 8 bits) | 57% | notas de voz reales en chino |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que se trata de un modelo ASR y no de un modelo de lenguaje general.

## Requisitos de hardware

- VRAM/memoria: 538 MB residentes medidos en M4 Pro para esta build de memoria baja.
- Hardware: requiere Apple Silicon (M1 o posterior) y macOS 26 o superior; no es compatible con GPUs NVIDIA ni con CPU x86 segun la informacion disponible.
- GPU de consumo: si cabe en Apple Silicon de gama consumer (M4 Pro verificado); no se documenta soporte para RTX 4090, A100 ni H100.
- Despliegue: runtime cohere-metal parcheado (commit 4b6b50d, licencia MIT); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: RTF de aproximadamente 0,004 en M4 Pro, lo que implica procesar audio unas 250 veces mas rapido que tiempo real en ese hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Despliegue |
|---|---|---|---|---|---|
| Cohere Transcribe 2 Nano (esta build) | no disponible | ventana 20 s | 14 | Apache 2.0 | Apple Silicon / Metal |
| CohereLabs/cohere-transcribe-2.0-nano (base) | no disponible | no disponible | 14 | Apache 2.0 | multiplataforma segun runtime |
| Whisper (variantes pequenas) | no disponible en la informacion | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos con modelos alternativos en la informacion proporcionada, por lo que la comparativa de rendimiento queda como no disponible.

## Limitaciones y advertencias

- Solo cubre 14 idiomas; otros idiomas producen texto incorrecto.
- En chino, los decoders de 4 bits medidos entran en bucles sobre notas de voz reales (CER del 168% frente al 57% con 8 bits); los encoders de 3 bits pierden significado en chino y en notas muy cortas.
- Esta build mantiene el decoder a 5 bits o mas; el decoder int4 de la build Mac se empaqueta en carga desde fp16 y esta protegido por un limite de longitud de salida y un guardia de repeticion en la app. Aun asi, se esperan tasas de error en chino algo superiores a las del modelo a plena precision.
- Las aplicaciones deben limitar la longitud de salida por segundo de audio y cortar bucles de n-gramas repetidos; Kaption aplica ambas medidas.
- No apto para transcripcion en entornos criticos de seguridad, identificacion de hablantes ni usos excluidos por la model card del modelo base.
- Requiere macOS 26 o superior y Apple Silicon; no hay soporte documentado para otras plataformas.
- Riesgo de alucinacion y de bucles repetitivos en segmentos de audio ambiguos o de baja calidad, mitigado parcialmente por los guardias de la app.
- Kaption no esta afiliado a Cohere; los pesos se redistribuyen bajo Apache 2.0.

## Enlaces

- Hugging Face: https://huggingface.co/kaptionai/cohere-transcribe-2-nano-metal-lowmem
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Runtime cohere-metal: https://github.com/BradleyFarquharson/cohere-metal
