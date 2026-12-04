# kandinskylab/KVAE-Audio

## Resumen

KVAE-Audio es un autoencoder de audio continuo y de banda completa (48 kHz) desarrollado por Kandinsky Lab (Sberbank). Comprime formas de onda de audio en latentes continuos compactos de 64 dimensiones y las reconstruye con alta fidelidad en dominios de voz, música y sonido general. No es un modelo generativo en sí mismo, sino un componente de espacio latente disenado para alimentar modelos generativos de texto-a-audio: en el pipeline interno del autor, sustituir el autoencoder por KVAE-Audio mejora la calidad de generacion con un generador fijo.

El modelo tiene 166,9 millones de parametros y reduce la dimensionalidad del latente a 64 dimensiones, frente a las 128 de DACVAE (MovieGen) o las 256 de SAME-L (Stable Audio 3), lo que reduce el coste computacional de los modelos generativos que lo consumen. Esta disponible en Hugging Face Diffusers como `AutoencoderKLKVAEAudio` desde la version 0.42.0, con licencia MIT.

Su relevancia actual radica en que demuestra que un autoencoder mas pequeno (166,9M frente a 427,6M de MMAudio o 852,1M de SAME-L) puede superar a alternativas mayores en metricas objetivas de reconstruccion y calidad de espacio latente sobre AudioCaps, Song Describer, LibriSpeech, AudioSet y MUSDB18-HQ.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Autoencoder variacional (VAE) de audio continuo, integrado en Diffusers como `AutoencoderKLKVAEAudio` |
| Parametros totales | 166.871.218 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo audio-to-audio, no textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de audio, independiente de idioma) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Frecuencia de muestreo | 48 kHz (banda completa) |
| Dimension del latente | 64 |
| Tamano del repositorio | 2,7 GB |
| Libreria | diffusers |
| Pipeline | audio-to-audio |

## Arquitectura y entrenamiento

KVAE-Audio es un autoencoder variacional (VAE) de audio que opera sobre formas de onda crudas a 48 kHz. Comprime la senal en un espacio latente continuo de 64 dimensiones y la reconstruye con alta fidelidad. La model card no detalla la composicion interna de las capas ni el numero de tokens de entrenamiento; unicamente indica que se entrena sobre audio de voz, musica y sonido general, y que su evaluacion de reconstruccion se realiza sobre datasets abiertos (AudioSet, MUSDB18-HQ, LibriSpeech, AudioCaps, Song Describer).

La innovacion principal es el diseno del espacio latente orientado a generacion: el autor evalua la calidad del latente bajo un generador fijo (misma arquitectura DiT, mismos datos y mismos pasos), variando solo el autoencoder, y reporta mejoras objetivas y en comparacion humana ciega. El modelo se integra en Diffusers como `AutoencoderKLKVAEAudio` desde la version 0.42.0. No se dispone de informacion sobre el uso de RLHF, DPO ni sobre tecnicas de decodificacion especulativa o atencion lineal, ya que no es un modelo autoregresivo.

## Capacidades

- Compresion de audio a latentes continuos de 64 dimensiones y reconstruccion de alta fidelidad a 48 kHz.
- Reconstruccion de voz, musica y sonido general (full-band).
- Actua como espacio latente para modelos generativos de texto-a-audio (sustituible por otros VAEs en pipelines DiT).
- Soporte nativo en Hugging Face Diffusers (`AutoencoderKLKVAEAudio`, >= 0.42.0).
- Pipeline de audio-to-audio.
- No es un modelo de generacion de texto, razonamiento, codigo ni matematicas.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingues: no aplica (procesa audio, no texto).

## Casos de uso

- Compresion de audio para pipelines generativos: usar KVAE-Audio como autoencoder en un sistema texto-a-audio basado en DiT, aprovechando su latente de 64 dimensiones para reducir el coste computacional del generador frente a latentes de 128 o 256 dimensiones.
- Reconstruccion de alta fidelidad en produccion musical: codificar y decodificar pistas de MUSDB18-HQ con errores MEL y STFT bajos (0,519 y 1,762 respectivamente) para tareas de edicion o remezcla que requieran preservar la calidad de la senal.
- Preprocesado de datasets de audio para entrenamiento: convertir grandes corpus de voz, musica y sonido ambiental a latentes compactos que reduzcan el almacenamiento y aceleren el entrenamiento de modelos posteriores.
- Evaluacion comparativa de VAEs de audio: usar el modelo como referencia en benchmarks de reconstruccion (SI-SDR, SDR, SNR, FAD) sobre AudioSet o LibriSpeech.
- Transcripcion asistida por reconstruccion: en LibriSpeech test-clean obtiene WER de 0,244 y CER de 0,576, por lo que puede emplearse como paso de reconstruccion previo a un ASR en entornos con ruido controlado.
- Investigacion en espacios latentes: estudiar la calidad del latente para generacion bajo un generador fijo, tal como propone el autor, para comparar autoencoders de forma aislada.
- Integracion en Diffusers: desplegar el modelo con `AutoencoderKLKVAEAudio` en pipelines de audio-to-audio existentes sin cambios de infraestructura.

## Benchmarks y rendimiento

Resultados de calidad del espacio latente en AudioCaps (generador fijo):

| Modelo | Parametros | Dim. latente | CLAP↑ | CE↑ | PQ↑ | FAD (PANNs)↓ | FAD (PASST)↓ | FAD (VGGIsh)↓ |
|---|---|---|---|---|---|---|---|---|
| MMAudio 44.1kHz | 427,6M | 40 | 0,336 | 3,909 | 6,192 | 17,873 | 195,910 | 1,364 |
| DACVAE MovieGen | 107,7M | 128 | 0,313 | 3,772 | 6,167 | 20,558 | 234,312 | 1,700 |
| SAME-L | 852,1M | 256 | 0,322 | 3,588 | 5,756 | 18,446 | 240,635 | 1,325 |
| KVAE-Audio | 166,9M | 64 | 0,344 | 3,982 | 6,242 | 15,381 | 193,760 | 1,210 |

Reconstruccion en AudioSet eval:

| Modelo | Parametros | Dim. latente | MEL↓ | STFT↓ | Waveform↓ | SI-SDR↑ | SDR↑ | SNR↑ |
|---|---|---|---|---|---|---|---|---|
| MMAudio 44.1kHz | 427,6M | 40 | 0,636 | 1,938 | 0,106 | -32,080 | -2,682 | -2,686 |
| DACVAE MovieGen | 107,7M | 128 | 0,669 | 2,275 | 0,029 | 8,384 | 9,421 | 9,416 |
| SAME-L | 852,1M | 256 | 0,986 | 2,726 | 0,027 | 9,586 | 10,347 | 10,339 |
| KVAE-Audio | 166,9M | 64 | 0,537 | 1,770 | 0,027 | 9,065 | 9,920 | 9,933 |

Reconstruccion en MUSDB18-HQ:

| Modelo | Parametros | Dim. latente | MEL↓ | STFT↓ | Waveform↓ | SI-SDR↑ | SDR↑ | SNR↑ |
|---|---|---|---|---|---|---|---|---|
| MMAudio 44.1kHz | 427,6M | 40 | 0,681 | 1,865 | 0,114 | -40,204 | -3,274 | -3,273 |
| DACVAE MovieGen | 107,7M | 128 | 0,519 | 1,762 | 0,024 | 9,688 | 10,046 | 10,047 |
| SAME-L | 852,1M | 256 | 0,668 | 1,786 | 0,023 | 10,278 | 10,648 | 10,648 |
| KVAE-Audio | 166,9M | 64 | 0,519 | 1,762 | 0,024 | 9,688 | 10,046 | 10,047 |

Reconstruccion en LibriSpeech test-clean (incluye WER y CER):

| Modelo | Parametros | Dim. latente | CLAP↑ | CE↑ | PQ↑ | FAD (PANNs)↓ | FAD (PASST)↓ | FAD (VGGIsh)↓ | WER↓ | CER↓ |
|---|---|---|---|---|---|---|---|---|---|---|
| MMAudio 44.1kHz | 427,6M | 40 | 0,368 | 5,704 | 6,629 | 8,305 | 105,931 | 2,001 | 0,257 | 0,593 |
| DACVAE MovieGen | 107,7M | 128 | 0,413 | 5,482 | 7,052 | 5,008 | 210,478 | 1,501 | 0,911 | 1,048 |
| SAME-L | 852,1M | 256 | 0,379 | 4,617 | 5,024 | 10,257 | 301,508 | 2,721 | 0,349 | 0,629 |
| KVAE-Audio | 166,9M | 64 | 0,389 | 5,906 | 6,940 | 4,677 | 185,609 | 2,138 | 0,244 | 0,576 |

En Song Describer, KVAE-Audio lidera en CE (7,216) y PQ (7,929), queda segundo en CLAP (0,339) y en FAD (PANNs) (7,971), y tercero en FAD (PASST) (189,427) y FAD (VGGIsh) (0,599).

## Requisitos de hardware

- VRAM estimada para inferencia: con 166,9M de parametros, los pesos en FP32 ocupan aproximadamente 0,67 GB; en FP16, unos 0,33 GB. La VRAM total depende de la longitud de audio procesada y del tamano de las activaciones.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM libre; A100, H100, RTX 4090, RTX 3090 y GPUs consumer de gama media-alta son suficientes.
- Cabe en GPU consumer: si, incluidas RTX 3060, RTX 4060 y superiores.
- Opciones de despliegue: Hugging Face Diffusers (`AutoencoderKLKVAEAudio`, >= 0.42.0). No se ha confirmado soporte en vLLM, llama.cpp, Ollama ni TGI (no disponibles para este tipo de modelo).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Dim. latente | Frecuencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KVAE-Audio | 166,9M | 64 | 48 kHz | MIT | Hugging Face, Diffusers |
| MMAudio 44.1kHz | 427,6M | 40 | 44,1 kHz | no disponible | Hugging Face |
| DACVAE MovieGen | 107,7M | 128 | no disponible | no disponible | Hugging Face |
| SAME-L (Stable Audio 3) | 852,1M | 256 | no disponible | no disponible | Hugging Face |

KVAE-Audio ofrece el latente mas compacto (64) junto con una de las menores huellas de parametros (166,9M) y la unica licencia MIT confirmada del grupo, con mejor FAD (PANNs) en AudioCaps y AudioSet y mejor WER/CER en LibriSpeech test-clean.

## Limitaciones y advertencias

- No es un modelo generativo: no produce audio a partir de texto ni de otras modalidades; solo comprime y reconstruye.
- La model card no documenta sesgos conocidos; al entrenarse con audio abierto, puede heredar sesgos de los datasets de origen.
- Riesgo de artefactos de reconstruccion en senales fuera de distribucion (audio muy ruidoso, codificaciones extremas, frecuencias fuera de banda).
- No se especifican limitaciones de contexto ni de idioma porque el modelo opera sobre audio y no sobre texto.
- Licencia MIT: permite uso comercial, pero conviene revisar las condiciones de los datasets de evaluacion y de los pesos derivados.
- Para produccion, validar la fidelidad de reconstruccion en el dominio concreto de uso; los benchmarks publicados cubren voz, musica y sonido general, pero no todos los posibles casos.
- No hay datos publicados sobre latencia, throughput ni cuantizacion, por lo que el rendimiento en produccion debe medirse empiricamente.

## Enlaces

- Hugging Face: https://huggingface.co/kandinskylab/KVAE-Audio
- Documentacion Diffusers: https://huggingface.co/docs/diffusers/main/en/api/models/autoencoder_kl_kvae_audio
- GitHub: https://github.com/kandinskylab/kvae-audio
- Articulo en Habr: https://habr.com/ru/companies/sberbank/articles/1053410/
- Pagina del proyecto: https://kandinskylab.ai/
- Informe tecnico: https://huggingface.co/papers/2608.05798
- Paper MMAudio (2412.15322): https://arxiv.org/abs/2412.15322
- Paper DACVAE MovieGen (2410.13720): https://arxiv.org/abs/2410.13720
- Paper SAME-L (2605.18613): https://arxiv.org/abs/2605.18613
