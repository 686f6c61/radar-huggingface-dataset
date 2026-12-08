# espnet/urgent25_snoar_supervised_commercial_bsrnn

## Resumen

El modelo `espnet/urgent25_snoar_supervised_commercial_bsrnn` es un eliminador de ruido (denoiser) de voz monocanal a 16 kHz desarrollado por el equipo de ESPnet. Emplea una arquitectura BSRNN (Band-Split Recurrent Neural Network) con 64 canales y 6 capas, y produce dos salidas separadas (voz y ruido) con consistencia de mezcla por energia. Su proposito es eliminar ruido aditivo preservando la reverberacion natural de la grabacion, un comportamiento poco habitual en modelos de mejora de voz que suelen "secar" la senal.

La relevancia de este modelo reside en su estrategia de datos: se ha entrenado exclusivamente con el subconjunto del pool del reto URGENT 2025 cuyas licencias permiten uso comercial y obras derivadas sin share-alike. Esto lo convierte en una opcion viable para productos comerciales, a diferencia de la mayoria de modelos de mejora de voz entrenados con datos no comerciales. Ademas, sirve como semilla para el sistema SNOAR de auto-adaptacion de ESPnet3, que permite ajustarlo a grabaciones ruidosas propias sin necesidad de referencias limpias.

Con 5,77 millones de parametros (23,07 MB en float32), es un modelo muy ligero, adecuado para despliegue en CPU o GPUs de consumo. Su contexto de audio no es un contexto de texto: procesa grabaciones en trozos de 20 segundos con 50 % de solapamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BSRNN (Band-Split Recurrent Neural Network), 64 canales x 6 capas, 2 salidas (voz y ruido) con consistencia de mezcla por energia |
| Parametros totales | 5.766.548 (100 % entrenables) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; procesa audio en trozos de 20 s con 50 % de solapamiento |
| Tipos de cuantizacion | no disponible (pesos en float32; no se documentan variantes GGUF u otras) |
| Idiomas soportados | no disponible (el modelo opera sobre senal de voz, no sobre texto; los corpus de entrenamiento incluyen varias lenguas) |
| Licencia | CC BY 4.0 |
| Formato de pesos | checkpoint de ESPnet (PyTorch, float32); tamano del repo 0,0 GB segun Hugging Face |

## Arquitectura y entrenamiento

La arquitectura es una BSRNN de 64 canales y 6 capas con dos cabezas de salida (voz y ruido) y una restriccion de consistencia de mezcla basada en energia. El modelo opera a 16 kHz monocanal, remuestrea la entrada y procesa grabaciones largas en fragmentos de 20 s con 50 % de solapamiento. La clase de implementacion es `SNOARModel`, con 533 modulos (446 hojas) y un unico buffer de 8 bytes.

El entrenamiento utilizo 1,17 millones de ficheros de voz (unas 2020 h) y 32,6 mil ficheros de ruido (80,7 h), mezclados al vuelo con relaciones senal-ruido de -5 a 20 dB. La mitad de los recortes de entrenamiento se convolucionaron con una respuesta al impulso de sala (RIR), y su objetivo era la voz reverberante, de modo que el modelo aprende a eliminar ruido sin eliminar reverberacion. Se entrenaron 100 mil pasos con batch de 64 y recortes de 3 s. Los corpus de voz incluyen CommonVoice (CC0), DNS5 read speech de LibriVox, LibriTTS, MLS y VCTK (todos CC BY 4.0). Para ruido se usaron FSD50K, FMA, DNS5 Freesound, MUSAN y ruido de viento simulado de URGENT 2025, filtrando por licencia fichero a fichero. Se excluyeron EARS y WHAM! (CC BY-NC), los clips de AudioSet de DNS5 y cualquier ruido no comercial, sin derivadas, share-alike, Sampling+ o de licencia desconocida. Las RIR proceden de DNS5 (SLR26, SLR28, Apache 2.0).

## Capacidades

- Eliminacion de ruido aditivo en voz monocanal a 16 kHz.
- Preservacion de reverberacion: el modelo no "seca" la senal, a diferencia de los restauradores completos.
- Separacion en dos salidas (voz estimada y ruido estimado) con consistencia de mezcla por energia.
- Procesamiento de grabaciones largas mediante troceado de 20 s con 50 % de solapamiento.
- Auto-adaptacion a un directorio de grabaciones ruidosas sin etiquetas mediante `espnet snoar adapt`, partiendo de este modelo como semilla.
- Integracion en el ecosistema ESPnet3 mediante la clase `InferenceModel` y el sistema `snoar`.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multimodales de texto; es exclusivamente audio-a-audio.

## Casos de uso

- Preprocesado de voz para ASR en produccion: el modelo reduce ruido aditivo antes de pasar la senal a un reconocedor, mejorando la relacion senal-ruido percibida sin eliminar la reverberacion que el ASR puede modelar. Su tamano de 23 MB permite ejecutarlo en el mismo nodo que el ASR.
- Limpieza de grabaciones de call center: al preservar la reverberacion, las llamadas procesadas suenan naturales para revision humana, evitando el artefacto metalico tipico de denoisers agresivos.
- Adaptacion a dominio propio con SNOAR: un equipo puede partir de este modelo y ajustarlo con `espnet snoar adapt` sobre sus propias grabaciones ruidosas sin disponer de referencias limpias, como demuestra la receta de WHAM! en ESPnet3.
- Productos comerciales que requieren licencia permisiva: al estar entrenado solo con datos CC0, CC BY y dominio publico, el modelo es apto para redistribucion comercial con atribucion, a diferencia de alternativas entrenadas con datos NC.
- Mejora de audio para podcasts y grabaciones de campo: el troceado de 20 s con solapamiento permite procesar ficheros largos de forma estable en CPU.
- Generacion de datos de entrenamiento para otros modelos de voz: la salida de ruido separada puede reutilizarse como fuente de ruido realista para aumentacion de datos.
- Despliegue en dispositivos de borde: con 5,77 M de parametros y 23 MB en float32, cabe en moviles y sistemas embebidos con CPU.

## Benchmarks y rendimiento

Evaluacion sobre el dev set del track 1 de URGENT 2026 (2200 grabaciones remuestreadas a 16 kHz), que incluye reverberacion, limitacion de banda y otras distorsiones:

| Dataset | PESQ-WB | SI-SDR | STOI |
|---|---|---|---|
| dev | 1,638 | 8,681 | 0,819 |

Comparativa con otros modelos en el mismo dev set:

| Modelo | SI-SDR (dB) | PESQ-WB | STOI | UTMOS |
|---|---|---|---|---|
| Entrada ruidosa | 2,82 | 1,26 | 0,769 | 1,51 |
| BSRNN con datos comerciales (este modelo) | 8,68 | 1,64 | 0,819 | 2,00 |
| BSRNN con pool completo (datos no comerciales, no publicado) | 9,01 | 1,65 | 0,825 | 2,02 |
| TF-GridNet URGENT 2025 (restauracion completa) | 11,73 | 2,32 | 0,907 | 2,37 |

Resultados de auto-adaptacion SNOAR sobre el split `tt` de WHAM! (3000 enunciados, 16 kHz, sin seleccion de checkpoint por etiquetas):

| Modelo | SI-SDR (dB) | PESQ-WB | STOI |
|---|---|---|---|
| Este modelo | 9,85 | 1,62 | 0,875 |
| SNOAR a partir de el | 11,57 | 1,55 | 0,909 |

Semillas de referencia entrenadas con supervision sobre mezclas Fisher (no publicadas, datos LDC):

| Modelo | SI-SDR (dB) | PESQ-WB | STOI |
|---|---|---|---|
| TF-GridNet semilla Fisher | 6,87 | 1,49 | 0,847 |
| SNOAR a partir de ella | 12,61 | 1,95 | 0,931 |
| BSRNN semilla Fisher | 7,92 | 1,53 | 0,850 |
| SNOAR a partir de ella | 11,81 | 1,67 | 0,916 |

La restriccion de licencia comercial cuesta 0,3 dB de SI-SDR frente al modelo entrenado con el pool completo. La auto-adaptacion SNOAR mejora SI-SDR y STOI pero degrada PESQ-WB en 0,07.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en float32 para inferencia (5,77 M de parametros, 23 MB de pesos); el consumo real depende del tamano del buffer de audio y del backend.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona tambien en CPU sin problema por su tamano reducido.
- Cabe en cualquier GPU de consumo (GTX 1050, RTX 3060, RTX 4090), asi como en dispositivos embebidos y moviles.
- Opciones de despliegue: ESPnet3 (CLI `espnet snoar enhance`, clase `InferenceModel`) y el sistema `snoar` de ESPnet3. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplican a un modelo de audio de este tipo).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | SI-SDR (dev URGENT 2026) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BSRNN comercial (este modelo) | 5,77 M | Denoiser (preserva reverberacion) | 8,68 dB | CC BY 4.0 | Publico en Hugging Face |
| BSRNN pool completo | no disponible | Denoiser (preserva reverberacion) | 9,01 dB | no disponible (datos no comerciales) | No publicado |
| TF-GridNet URGENT 2025 (`kohei0209/tfgridnet_urgent25`) | no disponible | Restauracion completa | 11,73 dB | no disponible en la informacion | Publico en Hugging Face |

El TF-GridNet ofrece mejor rendimiento global al abordar tambien limitacion de banda y otras distorsiones, pero no preserva la reverberacion y su licencia no se detalla en la informacion. El modelo BSRNN con pool completo supera ligeramente a este en metricas pero no es utilizable comercialmente.

## Limitaciones y advertencias

- Solo elimina ruido aditivo; no corrige reverberacion, limitacion de banda ni otras distorsiones, por lo que en el dev set de URGENT 2026 (que las incluye) puntua por debajo de un restaurador completo.
- La evaluacion de licencias se realizo fichero a fichero a partir de metadatos publicos y de buena fe; el autor advierte explicitamente que no constituye asesoramiento legal.
- La atribucion CC BY de los ficheros de ruido debe conservarse al redistribuir el modelo (`data/noise_attribution.tsv`).
- La auto-adaptacion SNOAR mejora SI-SDR y STOI pero puede degradar PESQ-WB (0,07 en el caso documentado), por lo que conviene validar perceptualemente tras adaptar.
- El modelo esta pensado como semilla supervisada para SNOAR; su rendimiento en dominios muy alejados del entrenamiento (p. ej. ruido de WHAM!) mejora sustancialmente tras adaptacion (de 9,85 a 11,57 dB SI-SDR).
- No se documentan sesgos demograficos ni de idioma, pero los corpus de voz de entrenamiento (CommonVoice, LibriTTS, MLS, VCTK) no estan balanceados por lengua ni acento.
- No dispone de cuantizaciones publicadas ni formatos alternativos a los pesos PyTorch de ESPnet.
- Riesgo de artefactos en condiciones de SNR muy baja o ruidos no representados en el conjunto de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/espnet/urgent25_snoar_supervised_commercial_bsrnn
- Repositorio ESPnet: https://github.com/espnet/espnet
- Receta de entrenamiento: `egs3/urgent25/snoar` (config `conf/training.yaml` en el repositorio del modelo)
- Receta de auto-adaptacion SNOAR en WHAM!: `egs3/wham/snoar` (config `conf/training_supervised_urgent_commercial_bsrnn.yaml`)
- TF-GridNet URGENT 2025: https://huggingface.co/kohei0209/tfgridnet_urgent25
- Cita ESPnet (Interspeech 2018): Watanabe et al., "ESPnet: End-to-End Speech Processing Toolkit", pp. 2207-2211
