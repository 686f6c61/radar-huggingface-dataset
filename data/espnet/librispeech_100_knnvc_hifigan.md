# espnet/librispeech_100_knnvc_hifigan

## Resumen
El modelo `espnet/librispeech_100_knnvc_hifigan` es un vocoder HiFi-GAN para conversion de voz (voice conversion) basado en el metodo kNN-VC, empaquetado dentro del ecosistema ESPnet3. Lo desarrolla el contribuidor Masao-Someki para el repositorio ESPnet, a partir de la receta `egs3/librispeech_100/knnvc`. El modelo implementa la tecnica descrita en el articulo "Voice Conversion With Just Nearest Neighbors" (Baas, van Niekerk y Kamper, Interspeech 2023): se extraen caracteristicas de WavLM-Large congelado, se aplica una busqueda de vecinos mas cercanos (kNN) contra las referencias del hablante objetivo y un vocoder HiFi-GAN entrenado reconstruye la onda a partir de esas caracteristicas emparejadas.

El problema que resuelve es la conversion de voz zero-shot: dado un audio fuente y uno o varios audios de referencia del hablante objetivo, devuelve la misma locucion con la identidad vocal del objetivo, sin necesidad de entrenar por hablante. Solo el vocoder tiene parametros entrenables (87.258.097, todos aprendibles); el encoder WavLM-Large permanece congelado y el convertidor kNN no tiene parametros. Es relevante porque ofrece una implementacion reproducible y empaquetada dentro de ESPnet3, con un contrato de inferencia claro y un bundle listo para usar.

El modelo se distribuye como un paquete de inferencia de ESPnet3 (repo de 0,1 GB) entrenado sobre `train-clean-100` de LibriSpeech y validado sobre `dev-clean`. La salida es audio a 16 kHz. No se incluyen metricas de evaluacion en el bundle.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | HiFi-GAN (vocoder generativo) sobre caracteristicas WavLM-Large congeladas + convertidor kNN sin parametros |
| Parametros totales | 87.258.097 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio; segmentos de 22 frames en entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos en float32) |
| Idiomas soportados | no disponible (entrenado sobre LibriSpeech, corpus en ingles) |
| Licencia | no disponible en la ficha de Hugging Face; el metodo original es MIT |
| Formato de pesos | bundle `model_pack` de ESPnet3 (checkpoint PyTorch, float32) |

## Arquitectura y entrenamiento
El sistema combina tres piezas. Primero, un encoder WavLM-Large congelado del que se extraen caracteristicas de la capa 6 (1024 dimensiones de entrada al vocoder). Segundo, un convertidor kNN que, para cada frame de la fuente, busca sus vecinos mas cercanos (top-k = 4) entre las caracteristicas de las referencias del hablante objetivo y promedia sus caracteristicas correspondientes; este modulo no tiene parametros entrenables. Tercero, un vocoder HiFi-GAN entrenado para reconstruir la onda a partir de esas caracteristicas prematchadas.

El vocoder es un generador HiFi-GAN con `projection_channels` 512, `channels` 512, kernel 7, escalas de upsampling [10, 8, 2, 2] con kernels [20, 16, 4, 4], bloques residuales con kernels [3, 7, 11] y dilataciones [1, 3, 5], activacion LeakyReLU (pendiente 0,1), weight norm y bias. La configuracion mel es fs 16000, n_fft 1024, hop 320, win 1024, 80 mels, fmin 0, fmax 8000. El entrenamiento usa AdamW (lr 2e-4, betas 0,8/0,99) para generador y discriminador, con ExponentialLR (gamma 0,999) por epoch, perdidas con pesos lambda_adv 1,0, lambda_feat_match 2,0 y lambda_mel 45,0, y seleccion del mejor modelo por `valid/mel_loss`. Los datos de entrenamiento son `train-clean-100` de LibriSpeech con segmentos de 22 frames; la validacion usa `dev-clean`. No se indica el numero total de tokens ni horas exactas procesadas.

## Capacidades
- Conversion de voz zero-shot: transforma la identidad vocal de una locucion fuente hacia un hablante objetivo usando solo audios de referencia.
- Entrada flexible: acepta rutas, arrays a 16 kHz, objetos `Audio` o pares `(rate, samples)`; re-muestrea otras frecuencias y rechaza estereo.
- Multiples referencias: `reference_speech` admite una lista no vacia de audios del objetivo para mejorar la estimacion de la identidad.
- Cache de referencias: la clave opcional `target_speaker` permite cachear las caracteristicas codificadas de las referencias y evitar re-codificarlas en cada llamada.
- Salida de audio: devuelve un objeto `Audio` de ESPnet3 con `.array` y `.rate` (16 kHz).
- No soporta tool calling, function calling, agentes, vision ni audio de entrada distinto de voz; es un modelo puramente de conversion de voz.
- Capacidad multilingue no documentada; el corpus de entrenamiento es LibriSpeech (ingles).

## Casos de uso
- Anonimizacion de voz en produccion: convertir grabaciones de un hablante real hacia una identidad sintetica de referencia antes de publicar datasets o atender llamadas, preservando prosodia y contenido mediante el mapeo kNN.
- Doblaje y localizacion de contenido: sustituir la voz de un actor por la de un actor de doblaje usando unos pocos audios de referencia del objetivo, sin reentrenar el modelo por proyecto.
- Prototipado de sistemas de voice conversion: al estar empaquetado en ESPnet3 con un contrato de inferencia claro, sirve como linea base reproducible para comparar con otros metodos de conversion.
- Investigacion en identidad vocal: permite generar pares fuente/objetivo controlados para estudiar reconocimiento de hablante o metricas de similitud, dado que el encoder WavLM y el kNN son deterministas.
- Correccion de identidad en TTS: usar el vocoder para re-sintetizar audio de un pipeline TTS con la identidad de un hablante de referencia, manteniendo la salida a 16 kHz.
- Preprocesado de datasets de voz: normalizar la identidad de hablantes en corpus multihablante para reducir variabilidad antes de entrenar modelos de ASR o diarizacion.
- Demos interactivas: integrar el bundle en una interfaz web que reciba una locucion y una referencia y devuelva el audio convertido, aprovechando la cache por `target_speaker`.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que las metricas no se incluyeron en el bundle y que habria que ejecutar la etapa `measure` antes de `pack_model` para incorporar resultados de evaluacion.

## Requisitos de hardware
- VRAM estimada para inferencia: el vocoder ocupa unos 349 MB en float32; sumando el encoder WavLM-Large congelado (que se descarga en el primer uso) el consumo total ronda varios GB, aunque no se especifica una cifra exacta.
- GPU recomendadas: cualquier GPU con suficiente memoria para WavLM-Large; una RTX 3090 o RTX 4090 es suficiente para inferencia interactiva. Para lotes grandes, A100 o H100.
- Cabe en GPU de consumo: si, en tarjetas con al menos 8-12 GB de VRAM para alojar WavLM-Large y el vocoder.
- Opciones de despliegue: el bundle esta pensado para `espnet3.publication.InferenceModel`; no se documentan exportaciones a vLLM, llama.cpp, Ollama o TGI (no aplican a un modelo de audio de este tipo).
- Latencia y throughput: no disponibles. El coste dominante es la codificacion WavLM de la fuente y las referencias, mitigable con la cache de `target_speaker`.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| espnet/librispeech_100_knnvc_hifigan | 87,3 M (solo vocoder) | no aplica | kNN-VC + HiFi-GAN | no disponible (metodo original MIT) | Hugging Face (ESPnet3) |
| kNN-VC original (bshall/knn-vc) | vocoder HiFi-GAN + WavLM congelado | no aplica | kNN-VC | MIT | GitHub |
| Modelos de voice conversion supervisados (p. ej. So-VITS-SVC, RVC) | decenas de millones | no aplica | entrenamiento por hablante | variables | repos comunitarios |

La comparativa con alternativas comerciales o de mayor tamano no esta disponible en la informacion proporcionada. Frente al kNN-VC original, este bundle se diferencia por estar empaquetado en ESPnet3 con un contrato de inferencia y cache de referencias, pero comparte el mismo metodo y vocoder.

## Limitaciones y advertencias
- Solo se entrena el vocoder; la calidad depende fuertemente del encoder WavLM-Large congelado y de la calidad y cantidad de las referencias del hablante objetivo.
- Entrenado exclusivamente sobre LibriSpeech (`train-clean-100`, ingles); el rendimiento en otros idiomas o dominios acusticos no esta documentado.
- Riesgo de artefactos y de perdida de prosodia o detalle fino en la voz convertida; no se aportan metricas objetivas (UTMOS, similitud de hablante) en el bundle.
- Rechaza audio estereo y re-muestrea a 16 kHz; entradas de baja calidad o con ruido degradan el resultado.
- La licencia del bundle no esta declarada en Hugging Face; antes de uso comercial hay que verificar la licencia del metodo original (MIT) y del checkpoint WavLM-Large descargado.
- El checkpoint WavLM-Large se descarga desde GitHub en el primer uso; en entornos sin red hay que fijar `wavlm_checkpoint` a una copia local.
- No es un modelo de lenguaje: no soporta texto, codigo, tool calling ni agentes; cualquier uso fuera de conversion de voz no esta soportado.
- Riesgo de uso indebido para suplantacion de identidad; conviene aplicar consentimiento y marcas de agua en produccion.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/espnet/librispeech_100_knnvc_hifigan
- Paper kNN-VC (Interspeech 2023): https://arxiv.org/abs/2305.18975
- Codigo original kNN-VC: https://github.com/bshall/knn-vc
- Checkpoint WavLM-Large usado: https://github.com/bshall/knn-vc/releases/download/v0.1/WavLM-Large.pt
- Repositorio ESPnet: https://github.com/espnet/espnet
