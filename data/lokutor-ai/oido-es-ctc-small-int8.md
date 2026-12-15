# lokutor-ai/oido-es-ctc-small-int8

## Resumen

Oído es-ctc-small-int8 es un modelo de reconocimiento automático del habla (ASR) en castellano desarrollado por lokutor-ai, diseñado para ejecutarse íntegramente en un microcontrolador ESP32-S3 sin acelerador neuronal. Se trata de un fine-tuning del modelo NVIDIA `stt_en_conformer_ctc_small` (13 millones de parámetros, arquitectura Conformer con cabeza CTC) al que se le ha sustituido el vocabulario por uno español y se ha entrenado sobre 2.492 horas de audio en castellano procedente de Common Voice 17, VoxPopuli, Multilingual LibriSpeech y FLEURS, con aumentación de ruido, música, babble y reverberación.

El modelo se distribuye cuantizado a int8 (14,0 MB) y se acompaña de un modelo de lenguaje español de 1,3 millones de parámetros pensado para búsqueda por haz (beam search) en el propio chip. Soporta tanto modo streaming por fragmentos como modo de contexto completo (utterance) en un único fichero. Su relevancia radica en que demuestra reconocimiento de voz de vocabulario abierto en hardware de 5 dólares, sin nube y sin lista de comandos, con una tasa de error de palabras (WER) competitiva frente a Whisper tiny en dominios de habla española.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Conformer con cabeza CTC (base: NVIDIA stt_en_conformer_ctc_small) |
| Parámetros totales | 13 millones (modelo acústico) + 1,3 millones (modelo de lenguaje) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio; streaming por fragmentos de 32 frames) |
| Tipos de cuantización | int8 |
| Idiomas soportados | español (es) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | no disponible (repo de 0,0 GB; el firmware usa un fichero propio `oido_es.tlm` para el LM) |

## Arquitectura y entrenamiento

El modelo parte de `nvidia/stt_en_conformer_ctc_small`, un Conformer de 13 millones de parámetros con salida CTC. Sobre esa base se ha realizado un fine-tuning al español con un vocabulario nuevo, empleando 2.492 horas de audio de los splits de entrenamiento de Common Voice 17 (es), VoxPopuli (es), Multilingual LibriSpeech (spanish) y FLEURS (es_419). El entrenamiento incorpora aumentación con ruido, música, babble y reverberación para mejorar la robustez en condiciones reales.

La inferencia se realiza con aritmética int8 en el propio microcontrolador. El sistema combina el modelo acústico con un modelo de lenguaje español de 1,3 millones de parámetros (pesos 0,5 / 1,5 almacenados en `oido_es.tlm`) para búsqueda por haz en chip; los pesos del LM se eligieron mediante una rejilla pequeña sobre subconjuntos de los conjuntos de test, en un óptimo plano. El modelo escribe los números como palabras. El mismo fichero soporta modo streaming (fragmentos de 32 frames) y modo de contexto completo.

## Capacidades

- Reconocimiento de voz de vocabulario abierto en español, sin lista de comandos predefinida.
- Modo streaming de baja latencia por fragmentos de 32 frames y modo de contexto completo (utterance) en un único fichero.
- Búsqueda por haz en chip con modelo de lenguaje español integrado (mejora notable del WER frente a decodificación greedy).
- Ejecución íntegra on-device en ESP32-S3 (240 MHz dual core, 8 MB PSRAM, 16 MB flash), sin nube ni acelerador neuronal.
- Aritmética int8 nativa en el microcontrolador.
- No soporta tool calling, agentes, visión ni audio más allá del ASR.

## Casos de uso

- Asistentes de voz embebidos en dispositivos de bajo coste: el modelo cabe en un ESP32-S3 de 5 dólares y permite dictado o control por voz en español sin conexión a internet, con 14,0 MB de pesos más 1,3 MB de LM.
- Domótica y electrónica de consumo: integración en altavoces, electrodomésticos o mandos con reconocimiento de frases libres en castellano, usando el modo streaming para respuesta de baja latencia.
- Subtitulado y transcripción offline en campo: grabadoras o dispositivos portátiles que transcriben entrevistas o notas de voz en español sin enviar audio a la nube, con WER de 13,3 % en Common Voice y 10,6 % en MLS usando el LM.
- Prototipado TinyML e investigación en edge AI: base reproducible (código y firmware en GPLv3) para estudiar ASR cuantizado a int8 en microcontroladores sin acelerador neuronal.
- Kioscos y terminales industriales: reconocimiento de voz local en entornos con conectividad limitada o requisitos de privacidad, donde el audio no puede salir del dispositivo.
- Educación y accesibilidad: dispositivos de bajo coste para dictado o apoyo a personas con movilidad reducida, aprovechando el modo de contexto completo para frases largas.
- Evaluación comparativa de ASR en español: referencia abierta (CC-BY-4.0) con resultados publicados en Common Voice, MLS, VoxPopuli y FLEURS para comparar sistemas en hardware restringido.

## Benchmarks y rendimiento

Resultados declarados por el autor (model-index, no verificados). WER (%) en los conjuntos de test completos (60 horas), aritmética int8 en chip:

| Dataset | WER greedy | WER con LM |
|---|---|---|
| Common Voice 17 (es) | 19,99 | 13,75 |
| Multilingual LibriSpeech (es) | 14,53 | 10,90 |
| VoxPopuli (es) | 20,25 | 15,68 |
| FLEURS (es_419) | 16,62 | 11,32 |

Comparativa en 400 utterances equiespaciadas por test set (333 en FLEURS tras descartar referencias con dígitos), misma normalización:

| Sistema | Ejecuta en | Common Voice | MLS | VoxPopuli | FLEURS |
|---|---|---|---|---|---|
| Este modelo + LM | ESP32-S3 | 13,3 | 10,6 | 15,5 | 11,3 |
| Este modelo, greedy | ESP32-S3 | 20,3 | 14,2 | 20,0 | 16,9 |
| Este modelo, streaming (32 frames) + LM | ESP32-S3 | 15,2 | 12,1 | 16,3 | 12,8 |
| Whisper tiny (multilingual), fp32 | portátil | 33,0 | 21,5 | 28,7 | 17,1 |

Nota del autor: el fine-tuning se realizó sobre los splits de entrenamiento de estos corpus y Whisper tiny es zero-shot, por lo que la comparación favorece a Oído en estos dominios; se espera mayor error en llamadas telefónicas, acentos regionales fuertes y vocabulario especializado. No existe benchmark de ruido en español.

## Requisitos de hardware

- VRAM/RAM: 14,0 MB de pesos int8 más 1,3 MB de modelo de lenguaje; el firmware requiere un ESP32-S3 con 8 MB de PSRAM y 16 MB de flash.
- Hardware objetivo: ESP32-S3 (240 MHz dual core, sin acelerador neuronal); placa de referencia ESP32-S3-WROOM-1-N16R8.
- Cabe en microcontrolador; también se ejecuta en host (build de escritorio con el mismo código C y aritmética int8).
- Despliegue: firmware propio de lokutor-ai (github.com/lokutor-ai/oido); no se indican opciones como vLLM, llama.cpp, Ollama o TGI (no aplicables a este modelo).
- Rendimiento en placa: 2,06× tiempo real (rango 1,98–2,13 en 12 clips de FLEURS; streaming 1,97×), es decir, todavía no es tiempo real. En esos 12 clips la placa obtiene 9,3 % WER frente a 7,3 % del build de host (205 palabras, diferencia de cuatro palabras).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | WER (referencia) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Oído es-ctc-small-int8 | 13 M + 1,3 M LM | no disponible | 13,3 CV / 10,6 MLS / 15,5 VP / 11,3 FLEURS (con LM) | CC-BY-4.0 | Hugging Face + firmware GPLv3 |
| Whisper tiny (multilingual), fp32 | no disponible | no disponible | 33,0 CV / 21,5 MLS / 28,7 VP / 17,1 FLEURS | no disponible | no disponible |
| NVIDIA stt_en_conformer_ctc_small (base) | 13 M | no disponible | no disponible (inglés) | no disponible | Hugging Face |

Los modelos comparables de la misma familia Oído (inglés) son `oido-ctc-small-int8` (14,0 MB + 1,3 MB LM, CC-BY-4.0), `oido-ctc-small-int4` (8,3 MB, CC-BY-SA-4.0) y `oido-ctc-small-stream-int8` (14,0 MB, CC-BY-SA-4.0).

## Limitaciones y advertencias

- El modelo se ha fine-tuneado sobre los splits de entrenamiento de los corpus de evaluación, por lo que los WER publicados están sesgados a favor del modelo en esos dominios; se espera mayor error en llamadas telefónicas, acentos regionales fuertes y vocabulario especializado.
- No existe benchmark de ruido en español; el rendimiento en condiciones acústicas adversas no está medido de forma independiente.
- En ESP32-S3 el modelo corre a 2,06× tiempo real, por lo que no es apto para aplicaciones en tiempo real sin optimizaciones adicionales.
- En la placa, los transcripts difieren del build de host en 3 de 12 clips (una palabra incierta por diferencias en la librería matemática), con 9,3 % frente a 7,3 % de WER.
- El modelo escribe los números como palabras, lo que puede requerir postprocesado.
- Solo soporta español; no hay capacidades multilingües.
- Licencia CC-BY-4.0 para los pesos; el código y firmware son GPLv3 (con licencias comerciales disponibles según el autor), lo que condiciona la integración en productos propietarios.
- Los pesos del LM se eligieron en una rejilla pequeña sobre subconjuntos de test, en un óptimo plano; puede haber margen de mejora con una búsqueda más amplia.
- Los resultados de benchmarks están marcados como no verificados por el autor.
- El repo de Hugging Face figura con 0,0 GB y 0 descargas, lo que sugiere que los artefactos pueden no estar completos o que el modelo es muy reciente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lokutor-ai/oido-es-ctc-small-int8
- Paper: https://huggingface.co/papers/2610.13447
- Código, firmware y herramientas: https://github.com/lokutor-ai/oido
- Modelo base: https://huggingface.co/nvidia/stt_en_conformer_ctc_small
- Oído inglés int8: https://huggingface.co/lokutor-ai/oido-ctc-small-int8
- Oído inglés streaming: https://huggingface.co/lokutor-ai/oido-ctc-small-stream-int8
