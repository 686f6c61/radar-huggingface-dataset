# dukedinh-io/riffle-voice-v5

## Resumen

Riffle Voice v5.1 es un conjunto de tres voces neuronales de texto a voz (TTS) desarrolladas por dukedinh-io para su uso offline en la aplicacion Riffle: Tactile Book Reader. Las voces, denominadas Linh y Minh (vietnamitas) y Clara (inglesa), estan implementadas como modelos Piper VITS exportados a ONNX con una cuantizacion selectiva QUInt8 en codificador, flujo y duracion, mientras que el decodificador HiFi-GAN mantiene precision FP32 para evitar artefactos de alta frecuencia. Cada voz ocupa entre 21,6 y 22,3 MB, lo que las hace viables para inferencia en dispositivo con un factor de tiempo real inferior a 0,03 en dos hilos de CPU.

El modelo resuelve el problema de sintetizar voz de calidad literaria en entornos sin conexion y sin dependencias GPLv3, eliminando por completo el uso de eSpeak-NG mediante un sistema de grafema a fonema (G2P) basado en reglas para vietnamita y un lexico fonetico derivado de CMUdict para ingles. La licencia combinada (CC BY 4.0, FPT Public License, BSD-2-Clause, MIT y dominio publico) permite uso comercial siempre que se respeten las atribuciones indicadas.

La relevancia actual radica en su enfoque de empaquetado ligero y licencia permisiva para lectores de libros tactiles y aplicaciones de accesibilidad, un nicho donde los motores TTS habituales presentan requisitos de licencia o dependencias de runtime mas pesadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Piper VITS (codificador, flujo y duracion en QUInt8; decodificador HiFi-GAN en FP32) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no aplica a TTS) |
| Tipos de cuantizacion | QUInt8 selectiva en codificador, flujo y duracion; FP32 en decodificador HiFi-GAN |
| Idiomas soportados | vietnamita (vi), ingles (en) |
| Licencia | CC BY 4.0 + FPT Public License + BSD-2-Clause + MIT + dominio publico |
| Formato de pesos | ONNX (con archivo de configuracion JSON) |
| Frecuencia de muestreo | 22,05 kHz |
| Voces incluidas | Linh (vietnamita, dialecto norte), Minh (vietnamita, dialecto sur), Clara (ingles) |
| Tamano por voz | 21,6 MB (Linh), 22,3 MB (Minh), 22,3 MB (Clara) |
| Tasa de tiempo real (RTF) | < 0,03 en 2 hilos de CPU |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Piper VITS, un modelo generativo de texto a voz de extremo a extremo que combina un codificador de texto, un flujo normalizador y un decodificador HiFi-GAN. La innovacion principal de esta version es la cuantizacion selectiva: las capas del codificador, flujo y predictor de duracion se cuantizan a QUInt8, mientras que el decodificador HiFi-GAN permanece en FP32, lo que elimina el siseo metalico de alta frecuencia observado en versiones anteriores (reduccion de -8,2 dB en Linh y -17,0 dB en Minh) con un coste de solo +2,9 MB por voz.

El entrenamiento de Minh v5.1 parte del checkpoint `vi_VN/vais1000/medium` de rhasspy/piper-checkpoints y se reentrena con 922 utterances limpias del cluster 0 (voz masculina FOSD, relacion senal-ruido de ~60 dB, remuestreo `soxr_vhq` a 22,05 kHz, normalizacion RMS a -20 dBFS, eliminacion de 32 rafagas huerfanas finales) durante 80+12 epocas, con un mejor valor de perdida val_mel de 0,4196. No se emplea RLHF ni DPO; el entrenamiento es puramente supervisado sobre datos de audio transcritos. El sistema G2P vietnamita v5.1 es completamente basado en reglas (0% eSpeak-NG, 0 IDs de fonemas muertos) y se ejecuta en Kotlin/Swift sin ficheros de lexico externos, con encoders dialectales duales (`vais_north` para Linh y `minh_south` para Minh).

## Capacidades

- Sintesis de voz neuronal offline a 22,05 kHz con calidad literaria para vietnamita (dialectos norte y sur) e ingles.
- Ejecucion en dispositivo sin conexion a red y sin dependencias de runtime GPLv3 (sin binarios ni datos de eSpeak-NG).
- G2P vietnamita basado en reglas con 0% de eSpeak-NG y 0 IDs de fonemas muertos, ejecutable en Kotlin/Swift.
- Lexico fonetico ingles derivado de CMUdict (BSD-2-Clause).
- Inferencia en tiempo real con RTF < 0,03 en 2 hilos de CPU.
- Empaquetado en ONNX con archivo de configuracion JSON por voz.
- No soporta tool calling, agentes, vision, audio de entrada ni razonamiento multi-paso (es un modelo TTS puro).
- Capacidades multilingues limitadas a vietnamita e ingles.

## Casos de uso

- Lectura de libros tactiles y accesibilidad: las tres voces estan empaquetadas specifically para la aplicacion Riffle: Tactile Book Reader, permitiendo narrar contenido textual en dispositivo sin conexion con una huella de memoria inferior a 25 MB por voz.
- Aplicaciones moviles de lectura por voz: el formato ONNX y el RTF < 0,03 en 2 hilos de CPU permiten integrar la sintesis en apps Android o iOS sin depender de servicios en la nube, reduciendo costes y latencia.
- Narracion de contenidos en vietnamita con dialectos diferenciados: Linh (norte) y Minh (sur) permiten seleccionar el acento adecuado para audiolibros, noticias o contenidos educativos dirigidos a distintas regiones de Vietnam.
- Asistentes de voz embebidos en dispositivos con recursos limitados: el tamano de ~22 MB por voz y la ausencia de dependencias GPLv3 facilitan la integracion en firmware o aplicaciones de escritorio con licencia comercial.
- Generacion de audiolibros en ingles con voz literaria: Clara, derivada de LibriVox en dominio publico, permite narrar contenido en ingles con licencia permisiva (dominio publico + MIT) para uso comercial.
- Sistemas de anuncios o avisos en transporte publico y comercio: la inferencia offline y el bajo consumo de CPU permiten generar avisos hablados en tiempo real en terminales sin conexion a red.
- Prototipado rapido de interfaces de voz: el formato ONNX y la configuracion JSON permiten cargar las voces en frameworks de inferencia estandar sin reentrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los unicos datos de rendimiento proporcionados son el RTF < 0,03 en 2 hilos de CPU y el valor de perdida val_mel = 0,4196 para Minh v5.1, ademas de las reducciones de ruido de alta frecuencia (-8,2 dB en Linh, -17,0 dB en Minh).

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el sentido tradicional; cada voz ocupa entre 21,6 y 22,3 MB en disco y se ejecuta en CPU.
- GPU recomendadas: no se requieren GPU; el modelo esta disenado para ejecucion en CPU.
- Cabe en GPU consumer: si, aunque no es su objetivo principal; cualquier GPU consumer puede ejecutarlo.
- Opciones de despliegue: inferencia ONNX en runtime (Kotlin/Swift para G2P vietnamita), compatible con frameworks ONNX Runtime; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a TTS).
- Latencia y throughput estimados: RTF < 0,03 en 2 hilos de CPU, lo que implica sintesis mas rapida que el tiempo real.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Riffle Voice v5.1 | no disponible (~22 MB por voz) | no aplica (TTS) | RTF < 0,03 en 2 hilos CPU; val_mel 0,4196 (Minh) | CC BY 4.0 + FPT + BSD-2 + MIT + dominio publico | ONNX en Hugging Face |
| Piper VITS (rhasspy/piper-voices) | no disponible | no aplica (TTS) | no disponible | MIT | Disponible en Hugging Face |
| VietTTS / VAIS-1000 | no disponible | no aplica (TTS) | no disponible | CC BY 4.0 | Checkpoints y datos en OpenSLR |
| eSpeak-NG | no aplica | no aplica | no disponible | GPLv3 | Disponible como binario |

Riffle Voice v5.1 se diferencia de Piper VITS original por la cuantizacion selectiva con decodificador FP32 y por la eliminacion de eSpeak-NG, lo que reduce dependencias y mejora la licencia para uso comercial. Frente a eSpeak-NG, evita la licencia GPLv3 y ofrece sintesis neuronal en lugar de sintesis por concatenacion/formantes.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos; las voces estan entrenadas sobre un hablante masculino (Minh, FOSD) y datos de VAIS-1000 y LibriVox, por lo que la diversidad de hablantes es limitada.
- Riesgo de alucinacion: en TTS el riesgo se manifiesta como pronunciacion incorrecta o prosodia atipica en palabras fuera del lexico o en texto no cubierto por las reglas G2P.
- Limitaciones de contexto o idioma: solo vietnamita e ingles; el G2P vietnamita es basado en reglas y puede fallar en neologismos, nombres propios o prestamos; el lexico ingles depende de CMUdict (BSD-2-Clause).
- Restricciones de licencia para uso comercial: la licencia combinada permite uso comercial, pero exige atribuciones y notificacion de modificaciones (VAIS-1000 CC BY 4.0, FOSD FPT Public License + CC BY 4.0, CMUdict BSD-2-Clause, Piper VITS MIT). El uso de la voz FOSD no implica patrocinio ni respaldo de FPT Corporation.
- Caveats para produccion: la licencia es "other" con nombre compuesto, lo que requiere revision legal del archivo LICENSE; no se redistribuye el audio crudo del dataset FOSD; el modelo es TTS puro y no soporta otras modalidades.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica una adopcion nula y ausencia de validacion comunitaria.

## Enlaces

- [Hugging Face: dukedinh-io/riffle-voice-v5](https://huggingface.co/dukedinh-io/riffle-voice-v5)
- [VAIS-1000 (DOI 10.21227/H2B887)](https://doi.org/10.21227/H2B887)
- [FOSD Male Speech Dataset (DOI 10.17632/3zz6txz35t.7)](https://doi.org/10.17632/3zz6txz35t.7)
- [Data in Brief 105775 (DOI 10.1016/j.dib.2020.105775)](https://doi.org/10.1016/j.dib.2020.105775)
- [rhasspy/piper-voices](https://huggingface.co/rhasspy/piper-voices)
- [rhasspy/piper-checkpoints](https://huggingface.co/rhasspy/piper-checkpoints)
- [OpenSLR 109 (NVIDIA Hi-Fi TTS)](https://www.openslr.org/109/)
- [CMU Pronouncing Dictionary](http://www.speech.cs.cmu.edu/cgi-bin/cmudict)
