# kandinskylab/KVAE-Audio-Stereo

## Resumen

KVAE-Audio-Stereo es un autoencoder de audio continuo y de banda completa (48 kHz) desarrollado por Kandinsky Lab, el laboratorio de investigación de Sberbank. Comprime formas de onda de audio estéreo en latentes continuos compactos de 128 canales y las reconstruye con alta fidelidad tanto en voz como en música y sonido general. Los canales izquierdo y derecho se mantienen como canales de onda separados, lo que lo diferencia de la versión mono KVAE-Audio.

El modelo no está pensado únicamente como reconstructor, sino como espacio latente para modelos generativos. En el pipeline interno de texto-a-audio de sus autores, sustituir el autoencoder por KVAE-Audio-Stereo mejora la calidad de generación con un generador fijo. Con 167 millones de parámetros, es más pequeño que alternativas como SAME-L (852M) o el VAE de audio de LTX 2.5 (182M), pero obtiene mejores métricas objetivas en varios conjuntos de evaluación.

Es relevante ahora porque se integra de forma nativa en Hugging Face Diffusers desde la versión 0.42.0 como `AutoencoderKLKVAEAudio`, lo que facilita su uso en pipelines de generación de audio. Cuenta con licencia MIT, lo que permite uso comercial sin restricciones adicionales.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Autoencoder variacional (VAE) de audio continuo, integrado en Diffusers como `AutoencoderKLKVAEAudio` |
| Parametros totales | 167.265.476 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo audio-to-audio, no textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo agnóstico de idioma, procesa audio) |
| Licencia | MIT |
| Formato de pesos | safetensors (librería diffusers) |
| Frecuencia de muestreo | 48 kHz, banda completa |
| Canales de audio | estéreo (izquierdo y derecho separados) |
| Canales latentes | 128 |
| Tamaño del repo | 2.0 GB |

## Arquitectura y entrenamiento

KVAE-Audio-Stereo es un autoencoder variacional de audio que opera sobre formas de onda estéreo a 48 kHz. Comprime el audio en un espacio latente continuo de 128 canales y lo reconstruye, manteniendo los canales izquierdo y derecho como canales de onda independientes en lugar de mezclarlos. Esta decisión de diseño preserva la información espacial y de fase entre canales, que se evalúa explícitamente mediante la métrica de coherencia de fase entre canales (CCPC).

El modelo se presenta como espacio latente para modelos generativos de audio. Los autores lo evalúan con un generador fijo: un diffusion transformer de 0,6B de parámetros adaptado para audio y entrenado desde cero durante 60.000 pasos sobre un dataset interno de audio general. La model card no detalla el número de tokens de entrenamiento ni la composición exacta del dataset, aunque sí indica que la evaluación de reconstrucción usa un conjunto de prueba de unas 13 horas de música, voz y efectos de sonido procedentes de datasets abiertos, filtrado para incluir solo archivos estéreo a su frecuencia de muestreo real y disjunto del entrenamiento.

## Capacidades

- Compresión y reconstrucción de audio estéreo a 48 kHz en banda completa, con alta fidelidad en voz, música y sonido general.
- Codificación en latentes continuos de 128 canales aptos para modelos generativos (difusión, flow matching, etc.).
- Preservación de la información estéreo: canales izquierdo y derecho independientes y coherencia de fase entre canales.
- Uso como componente de VAEs en pipelines de texto-a-audio: sustituye al autoencoder y mejora la calidad de generación bajo un generador fijo.
- Integración nativa en Hugging Face Diffusers (`AutoencoderKLKVAEAudio`) y en la librería propia `kvae` (`KVAEAudio`).
- No soporta tool calling, agentes ni razonamiento multi-paso: es un modelo de audio, no un modelo de lenguaje.
- Capacidades multilingües: no aplica, procesa audio con independencia del idioma.

## Casos de uso

- Generación de audio con modelos de difusión: KVAE-Audio-Stereo actúa como VAE en pipelines de texto-a-audio, codificando el audio de entrenamiento en latentes y decodificando las muestras generadas. Sus autores reportan mejoras de calidad frente a SAME-L y LTX 2.5 en pruebas de escucha.
- Compresión de audio para almacenamiento o transmisión: al comprimir formas de onda estéreo de 48 kHz en latentes de 128 canales, reduce el tamaño de los datos manteniendo alta fidelidad de reconstrucción, útil en pipelines de procesamiento por lotes.
- Preprocesamiento para modelos generativos de música: el espacio latente continuo permite entrenar generadores de música estéreo con un decodificador ligero de 167M de parámetros, más económico que alternativas de mayor tamaño.
- Reconstrucción y mejora de audio: el modelo puede emplearse como autoencoder para tareas de denoising o reconstrucción de audio degradado, evaluando la fidelidad con métricas como SI-SDR, SNR y PESQ.
- Investigación en espacios latentes de audio: sirve como banco de pruebas para estudiar qué propiedades del latente (dimensionalidad, tasa de frames, canales) favorecen la generación, comparando con SAME-L o LTX 2.5.
- Integración en pipelines de Diffusers: al estar disponible como `AutoencoderKLKVAEAudio` desde Diffusers 0.42.0, se puede incorporar en flujos existentes de generación de audio con pocas líneas de código.
- Evaluación de coherencia estéreo: la métrica CCPC y el diseño de canales separados lo hacen adecuado para aplicaciones donde la imagen estéreo importa, como producción musical o postproducción.

## Benchmarks y rendimiento

Evaluación del espacio latente para generación. CLAP es LAION CLAP.

AudioCaps test set:

| Modelo | # Params | Latent dim | CLAP↑ | CE↑ | PQ↑ | FD (OPEN-L3)↓ | FAD (VGG)↓ |
|---|---|---|---|---|---|---|---|
| SAME-L | 852M | 256 | 0,25 | 3,60 | 5,84 | 232,87 | 6,02 |
| LTX 2.5 | 182M | 128 | 0,27 | 4,04 | 6,36 | 227,02 | 5,13 |
| KVAE-Audio-Stereo | 167M | 128 | 0,29 | 4,33 | 6,52 | 218,34 | 4,27 |

Song Describer:

| Modelo | # Params | Latent dim | CLAP↑ | CE↑ | PQ↑ | FD (OPEN-L3)↓ | FAD (VGG)↓ |
|---|---|---|---|---|---|---|---|
| SAME-L | 852M | 256 | 0,30 | 7,41 | 7,77 | 127,87 | 2,11 |
| LTX 2.5 | 182M | 128 | 0,29 | 7,56 | 8,10 | 117,61 | 2,04 |
| KVAE-Audio-Stereo | 167M | 128 | 0,26 | 7,57 | 8,14 | 114,36 | 2,20 |

Seed-TTS Eval:

| Modelo | # Params | Latent dim | CLAP↑ | CE↑ | PQ↑ | FD (OPEN-L3)↓ | FAD (VGG)↓ | WER (%)↓ |
|---|---|---|---|---|---|---|---|---|
| SAME-L | 852M | 256 | 0,17 | 4,20 | 4,80 | 145,90 | 7,19 | 58,97 |
| LTX 2.5 | 182M | 128 | 0,15 | 5,42 | 6,32 | 119,39 | 5,80 | 29,62 |
| KVAE-Audio-Stereo | 167M | 128 | 0,17 | 5,93 | 7,25 | 123,29 | 4,51 | 25,93 |

Pruebas de escucha: con un conjunto fijo de 148 prompts (sonidos, voz y música), KVAE-Audio-Stereo gana frente a SAME-L el 55/68/64% de las comparaciones de seguimiento de prompt y el 71/98/93% de las de calidad de audio. Frente al VAE de audio de LTX 2.5 gana el 74/60/67% y el 82/78/94%, respectivamente. En calidad de audio supera el 70% de las comparaciones contra ambos modelos en todas las categorías. Los resultados objetivos concuerdan con las pruebas de escucha en AudioCaps y Seed-TTS Eval; en Song Describer, SAME-L y LTX 2.5 obtienen mejor CLAP y FAD (VGG).

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 167M de parámetros y el repo pesa 2,0 GB. En fp32 ocupa aproximadamente 0,67 GB de pesos; en fp16, unos 0,33 GB. La VRAM total depende de la longitud del audio procesado y del tamaño de lote, no disponible en la información proporcionada.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM libre debería poder ejecutar la inferencia en fp16 o fp32 para audios de duración moderada. No se especifican requisitos oficiales.
- Cabe en GPU de consumo: sí, por su tamaño reducido es apto para tarjetas como RTX 3060, RTX 4060, RTX 4090 y similares.
- Opciones de despliegue: Hugging Face Diffusers (`AutoencoderKLKVAEAudio`) y la librería `kvae` (`KVAEAudio`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Params | Latent dim | Frecuencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KVAE-Audio-Stereo | 167M | 128 | 48 kHz | MIT | Hugging Face, Diffusers |
| SAME-L | 852M | 256 | 44,1 kHz | no disponible | no disponible |
| LTX 2.5 audio VAE | 182M | 128 | 48 kHz | no disponible | no disponible |

KVAE-Audio-Stereo es el más pequeño de los tres y obtiene los mejores resultados en CLAP, CE, PQ, FD y FAD en AudioCaps, y en CE, PQ y FD en Song Describer y Seed-TTS Eval, con la excepción de CLAP y FAD (VGG) en Song Describer, donde SAME-L y LTX 2.5 son mejores. Su licencia MIT es la más permisiva de las tres, aunque no se dispone de datos de licencia de los modelos comparados.

## Limitaciones y advertencias

- Es un autoencoder de audio, no un modelo generativo ni de lenguaje: no genera audio por sí mismo ni responde a prompts; requiere un generador externo.
- No se detalla la composición del dataset de entrenamiento, por lo que no se pueden evaluar sesgos de dominio (idiomas, géneros musicales, tipos de voz).
- Riesgo de alucinación no aplica en el sentido textual, pero la reconstrucción puede introducir artefactos o pérdida de fidelidad en señales fuera de distribución.
- El rendimiento en audio mono o en frecuencias de muestreo distintas de 48 kHz no está documentado.
- En Song Describer, sus métricas CLAP y FAD (VGG) son inferiores a las de SAME-L y LTX 2.5, lo que sugiere menor calidad en la descripción semántica de música.
- La licencia MIT permite uso comercial, pero conviene revisar las licencias de los datasets de entrenamiento, no especificadas.
- No se publican requisitos de hardware oficiales ni latencias; las estimaciones de VRAM son orientativas.

## Enlaces

- Hugging Face: https://huggingface.co/kandinskylab/KVAE-Audio-Stereo
- KVAE-Audio (versión mono): https://huggingface.co/kandinskylab/KVAE-Audio
- Documentación de Diffusers: https://huggingface.co/docs/diffusers/main/en/api/models/autoencoder_kl_kvae_audio
- Repositorio GitHub KVAE-Audio: https://github.com/kandinskylab/kvae-audio
- Repositorio GitHub KVAE: https://github.com/kandinskylab/kvae
- Artículo en Habr: https://habr.com/ru/companies/sberbank/articles/1053410/
- Página del proyecto: https://kandinskylab.ai/models/kvae/
- Informe técnico: https://huggingface.co/papers/2611.36545
- Paper SAME-L: https://arxiv.org/abs/2605.18613
