# beat-player/beat-voice-models

## Resumen

`beat-player/beat-voice-models` es un paquete de dos modelos cuantizados para el reproductor de música beat, destinados a ejecutarse en CPU mediante sherpa-onnx. Por un lado incluye un encoder de reconocimiento automático del habla (ASR) en inglés derivado del modelo streaming Zipformer de csukuangfj, reducido a 39 MB; por otro, un modelo de síntesis de voz (TTS) en inglés derivado de Kitten TTS nano 0.8, reducido a 15 MB. Ambos archivos se usan en el plugin de control por voz del reproductor.

Los modelos son únicamente cuantizaciones de los originales: no han sido reentrenados ni ajustados, por lo que conservan el comportamiento de sus modelos base. La cuantización permite ejecutar el pipeline completo de voz (escucha y respuesta hablada) en un entorno ligero como CPU o WebAssembly, con un tamaño total de descarga de unos 54 MB frente a los cientos de megabytes de las versiones en punto flotante.

El ASR mantiene el 3,21 % de palabras erróneas del encoder en 8 bits (71 MB) con solo 39 MB, según mediciones sobre LibriSpeech dev-clean-2; el TTS mantiene tiempos de respuesta de 0,24 s por frase con 4 hilos de CPU, comparable al modelo de 32 bits de 57 MB. Todo el repositorio ocupa 0,1 GB y está publicado bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zipformer streaming para ASR (chunk 16, left 128) y Kitten TTS nano 0.8 para sintesis de voz |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica en el sentido de LLM; el ASR usa ventanas streaming de chunk 16 y left 128 |
| Tipos de cuantizacion | ASR: pesos de las multiplicaciones matriciales en int4 en bloques de 128, resto en int8. TTS: int8 convertido a fp32 en carga |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`.onnx`), disenado para sherpa-onnx |
| Tamano de los archivos | ASR encoder: 39 MB; TTS: 15 MB |
| Libreria | sherpa-onnx |
| Modelos base | csukuangfj/sherpa-onnx-streaming-zipformer-en-2023-06-26; KittenML/kitten-tts-nano-0.8-fp32 |

## Arquitectura y entrenamiento

No hay entrenamiento propio: el autor indica explicitamente que los modelos solo estan cuantizados, no reentrenados. El componente ASR es el encoder del Zipformer streaming `csukuangfj/sherpa-onnx-streaming-zipformer-en-2023-06-26` (configuracion chunk 16, left 128), uno de los modelos de la familia k2-fsa/icefall exportados a ONNX por csukuangfj. La cuantizacion aplica 4 bits en bloques de 128 a los pesos de las multiplicaciones matriciales y 8 bits al resto de pesos grandes; el encoder se usa junto con el decoder, el joiner y el `tokens.txt` del modelo original.

El componente TTS es Kitten TTS nano 0.8 (KittenML), convertido a sherpa-onnx por csukuangfj. Sus pesos se almacenan con 8 bits y se convierten de vuelta a 32 bits al cargar el modelo; requiere `voices.bin`, `tokens.txt` y `espeak-ng-data` del repositorio `csukuangfj2/kitten-nano-en-v0_8-fp32`. El autor incluye el script `shrink.py`, que genera ambos archivos a partir de los originales ejecutando `python shrink.py encoder-epoch-99-avg-1-chunk-16-left-128.onnx model.fp32.onnx out`.

## Capacidades

- Reconocimiento automático del habla en ingles en streaming (Zipformer con chunk 16), pensado para dictado y comandos de voz.
- Sintesis de voz en ingles (Kitten TTS nano 0.8) con varias voces. Los TTS de esta familia usan espeak-ng para la fonemizacion; no hay audio real de entrada, solo texto.
- Ejecucion en CPU con sherpa-onnx, libreria disenada para inferencia en dispositivos sin GPU.
- Control por voz del reproductor de musica beat: el plugin escucha el comando (ASR) y responde con voz sintetizada.
- Compatible con WebAssembly, aunque el encoder int4 es unas 5 veces mas lento que el int8 en ese entorno segun el autor.
- No dispone de tool calling, capacidades de agentes, vision ni razonamiento multilingue; son modelos de audio, no LLM.

## Casos de uso

- Control por voz de un reproductor de musica local: el plugin beat usa el ASR Zipformer para reconocer comandos en ingles ("next track", "pause") y el TTS para confirmar la accion en voz alta, todo en CPU y sin GPU.
- Aplicaciones de escritorio con asistente vocal offline: el par ASR+TTS permite un bucle conversacional basico en una app nativa que no puede depender de servicios en la nube.
- Dictado en aplicaciones ligeras: el encoder streaming permite transcripcion incremental de voz en ingles con un peso de 39 MB, adecuado para herramientas de notas o formularios.
- Lectura de notificaciones o mensajes: el TTS de 15 MB sintetiza avisos (0,24 s por frase con 4 hilos) en sistemas con recursos limitados, sustituyendo a TTS en la nube.
- Aplicaciones web en WebAssembly: ambos modelos caben en una descarga pequena (54 MB) y pueden ejecutarse en el navegador, aunque el autor advierte que el encoder int4 es unas 5 veces mas lento que el int8 en ese entorno.
- Investigacion y pruebas de pipelines de voz en sherpa-onnx: sirven de versiones compactas de los modelos base para validar integraciones sin descargar los pesos completos.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card (no se ha publicado informacion de terceros):

ASR: encoder Zipformer para streaming en ingles, medido con 300 grabaciones (35 minutos, 5788 palabras) de LibriSpeech dev-clean-2. El autor advierte que el modelo original tambien aprendio con LibriSpeech, por lo que en habla cotidiana deben esperarse mas errores.

| Encoder | Tamano | Palabras erroneas |
|---|---|---|
| int8, 71 MB | 71 MB | 3,21 % |
| Este modelo (int4+int8), 39 MB | 39 MB | 3,21 % |

TTS: Kitten TTS nano 0.8, medido con 40 frases (347 palabras) y 4 hilos en una CPU de escritorio. La columna "Misheard by a speech model" indica el porcentaje de texto detectado incorrectamente por un modelo de reconocimiento de voz al escuchar la salida sintetizada.

| Modelo | Tamano | Tiempo por frase | Porcentaje mal oido por un modelo de voz |
|---|---|---|---|
| 32-bit | 57 MB | 0,25 s | 2,3 % |
| 8-bit | 24 MB | 0,71 s | 2,0 % |
| Este modelo | 15 MB | 0,24 s | 2,6 % |

## Requisitos de hardware

- El autor indica que ambos modelos estan disenados para ejecutarse en CPU con sherpa-onnx; no se identifica una GPU como requisito.
- Memoria: el TTS int8 se convierte a fp32 al cargar, por lo que necesita la misma memoria que el modelo de 32 bits (57 MB de pesos); el ASR neesita la memoria de un encoder de tamano reducido (39 MB de pesos) mas los componentes decoder y joiner del modelo base.
- Encajan en cualquier equipos moderno con CPU; no se ha publicado un minimo oficial de RAM ni una estimacion de memoria en ejecucion.
- Opciones de despliegue: sherpa-onnx (libreria oficial, con bindings para varias plataformas) y WebAssembly (con rendimiento penalizado para el int4).
- Rendimiento publicado: un ASR equivalente en precision al encoder de 71 MB; el TTS sintetiza una frase de unas 9 palabras en 0,24 s con 4 hilos en CPU de escritorio. No se publican datos de VRAM ni de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Componente | Tamano | Precision / metrica | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| beat-player/beat-voice-models | ASR encoder int4+int8 | 39 MB | 3,21 % WER en LibriSpeech dev-clean-2 | Apache 2.0 | Hugging Face |
| csukuangfj/sherpa-onnx-streaming-zipformer-en-2023-06-26 (encoder int8) | ASR encoder | 71 MB | 3,21 % WER en la misma prueba | Apache 2.0 | Hugging Face |
| beat-player/beat-voice-models | TTS int8 | 15 MB | 0,24 s por frase; 2,6 % mal oido | Apache 2.0 | Hugging Face |
| KittenML/kitten-tts-nano-0.8-fp32 | TTS fp32 | 57 MB | 0,25 s por frase; 2,3 % mal oido | Apache 2.0 | Hugging Face |
| Kitten TTS nano 0.8 en int8 (referencia del autor) | TTS int8 | 24 MB | 0,71 s por frase; 2,0 % mal oido | Apache 2.0 | Hugging Face / sherpa-onnx |

## Limitaciones y advertencias

- Solo ingles: el ASR y el TTS estan entrenados y probados en ingles; no se garantiza su funcionamiento en castellano ni en otros idiomas.
- Son cuantizaciones de modelos existentes y no han sido reentrenados: heredan los sesgos y errores de sus modelos base.
- ASR: el modelo base se entreno tambien con LibriSpeech, por lo que el 3,21 % de WER publicado puede no reflejar el rendimiento con habla cotidiana. Con sonido muy bajo el int4 rinde peor que el int8; el autor recomienda amplificar el audio (funciona bien con audio demasiado alto).
- ASR en WebAssembly: aproximadamente 5 veces mas lento que el int8.
- TTS: la precision de la salida sintetizada baja ligeramente respecto al int8 (2,6 % frente a 2,0 % mal oido por un modelo de voz); necesita `voices.bin`, `tokens.txt` y `espeak-ng-data` externos.
- Licencia Apache 2.0, permisiva y apta para uso comercial; debe conservarse el aviso de atribucion al proyecto k2-fsa/icefall y a KittenML.
- Repositorio con 0 descargas y creado el 2026-12-30: no hay evidencia de uso en produccion ni de soporte del autor mas alla del codigo presente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/beat-player/beat-voice-models
- Modelo base ASR: https://huggingface.co/csukuangfj/sherpa-onnx-streaming-zipformer-en-2023-06-26
- Modelo base TTS: https://huggingface.co/KittenML/kitten-tts-nano-0.8-fp32
- Version sherpa-onnx del TTS (voices.bin, tokens.txt, espeak-ng-data): https://huggingface.co/csukuangfj2/kitten-nano-en-v0_8-fp32
- Proyecto sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
- Proyecto icefall: https://github.com/k2-fsa/icefall
- Zipformer original (Zengwei Yao): https://huggingface.co/Zengwei/icefall-asr-librispeech-streaming-zipformer-2023-05-17
- Kitten TTS (KittenML): https://github.com/KittenML/KittenTTS
