# mmalicki/tinyasr-en500-split-kd

## Resumen

TinyASR EN500 split-kd es un conjunto de checkpoints experimentales de un codificador de voz en ingles entrenado mediante destilacion de conocimiento con perdida dividida (split-loss KD). Lo desarrolla el usuario mmalicki y se apoya en TinyASR, el runtime y la arquitectura del modelo TinyASR en-es-it-pt de TelegramMessenger. El modelo no es un sistema de reconocimiento de voz completo por si mismo: es un codificador (encoder) que debe combinarse con un predictor y un joiner RNN-T del proyecto TinyASR para producir transcripciones.

El estudiante parte de 2.109.504 parametros previamente destilados sobre el subconjunto limpio, con todos los pesos entrenables. La arquitectura es un encoder offline con dos capas Conv1d de stride 2, tres capas BiGRU de 192 unidades por direccion y una proyeccion lineal de 384 a 512 dimensiones que entrega salidas a 25 Hz. La entrada son 20 caracteristicas FARGAN nativas (18 BFCC, pitch y correlacion) a 100 Hz.

Su relevancia actual es acotada y experimental: el repositorio publica snapshots intermedios de entrenamiento (warm01, warm03, full4, full8), no un modelo final evaluado. Resulta interesante como referencia reproducible de destilacion con perdida dividida para ASR de bajo coste en ingles, con codigo de entrenamiento y checkpoints supervisados incluidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder convolucional + BiGRU (offline, no autoregresivo) |
| Parametros totales | 2.109.504 (estudiante de partida) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible (encoder offline sobre features de 100 Hz) |
| Tipos de cuantizacion | No disponible (checkpoints PyTorch `.pt` en precision de entrenamiento) |
| Idiomas soportados | Ingles (en) |
| Licencia | No disponible |
| Formato de pesos | PyTorch `.pt` (snapshots bajo `checkpoints/`) |

## Arquitectura y entrenamiento

La arquitectura del estudiante consta de dos capas Conv1d con stride 2, tres capas GRU bidireccionales de 192 unidades por direccion (384 en total) y una proyeccion lineal de 384 a 512 dimensiones que reduce la frecuencia de salida a 25 Hz. La entrada son 20 caracteristicas FARGAN nativas (18 BFCC, pitch y correlacion) a 100 Hz, con buffers de normalizacion guardados en el checkpoint. El indice de salida del encoder para el frame `t` del decodificador es `max(0, t - 7)`.

El profesor congelado es la rama inglesa de TinyASR en-es-it-pt, con predictor RNN-T sin estado y joiner. El entrenamiento utiliza el conjunto EN500 completo: 203.263 segmentos de entrenamiento (unas 480 horas) de LibriSpeech clean y other, AMI y VoxPopuli, con evaluacion del profesor sobre audio original alineado por ID de grabacion y offset de muestra. La perdida combina MSE normalizado sobre el encoder, entropia cruzada binaria sobre la emision de token frente a blank y una KL condicional separada sobre tokens no-blank a temperatura 1,5, ponderada por la probabilidad de emision del profesor con un suelo pequeno.

Los checkpoints publicados son intermedios: `warm*` indica entrenamiento progresivo con replay segun llegan las caracteristicas del profesor y `full*` marca una pasada completada sobre el split completo. Los ganadores de KD fueron full4 para BiGRU y full8 para BiParaGRU. Para transcripcion se necesita el decodificador TinyASR correspondiente. Existen checkpoints supervisados RNN-T (encoder, predictor y joiner ingleses) entrenados con 193.088 segmentos (444,36 horas).

## Capacidades

- Extraccion de representaciones de voz a 25 Hz para ASR en ingles mediante RNN-T junto al decodificador TinyASR.
- Destilacion de conocimiento desde un profesor RNN-T en-es-it-pt con perdida dividida (MSE de encoder, BCE de emision y KL condicional).
- Reanudacion de entrenamiento: los checkpoints incluyen pesos, buffers de normalizacion y metadatos, y admiten warm restart con optimizador nuevo.
- No incluye capacidades de generacion de texto, vision, tool calling, agentes ni razonamiento multilingue.
- No es un modelo multimodal ni incluye predictor/joiner en los snapshots de destilacion.

## Casos de uso

- Investigacion en destilacion para ASR de bajo coste: el repositorio reproduce la probe, warm start, split-loss KD, kernels Triton, parches de TinyASR y evaluacion RNN-T, util para comparar estrategias de destilacion.
- Integracion en pipelines ASR en ingles embebidos: el encoder de 2,1 M de parametros produce salidas a 25 Hz, adecuado para entornos con presupuesto de computo muy reducido junto al decodificador TinyASR.
- Transcripcion de audio en ingles con el checkpoint supervisado: los checkpoints RNN-T incluyen encoder, predictor y joiner entrenados sobre 444,36 horas de LibriSpeech, AMI y VoxPopuli.
- Experimentos de continuacion de entrenamiento: los snapshots `warm*` y `full*` permiten reanudar con optimizador nuevo e integrar caracteristicas del profesor de forma incremental.
- Linea base para comparar BiGRU frente a BiParaGRU: el repositorio incluye checkpoints de ambas variantes (full4 y full8), util para estudiar el impacto arquitectonico.
- Reproduccion de articulos sobre perdida dividida: el codigo y los metadatos permiten validar la combinacion de MSE, BCE y KL condicional a temperatura 1,5.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El autor indica explicitamente que la disponibilidad de un snapshot no implica la finalizacion del entrenamiento ni de la evaluacion.

## Requisitos de hardware

- VRAM estimada para inferencia: el encoder tiene 2.109.504 parametros, por lo que el modelo cabe holgadamente en GPU consumer (menos de 1 GB en precision completa para el encoder; el decodificador RNN-T dependera del checkpoint TinyASR elegido).
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es suficiente; tambien CPU, dado el reducido tamano.
- Opciones de despliegue: PyTorch con `torch.load(path, map_location="cpu", weights_only=True)` y lectura de `["model"]`; runtime TinyASR (github.com/dkaraush/tinyasr); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / salida | Licencia | Disponibilidad |
|---|---|---|---|---|
| TinyASR EN500 split-kd (este) | 2,1 M (encoder) | Salida a 25 Hz, offline | No disponible | Hugging Face, experimental |
| TinyASR en-es-it-pt (TelegramMessenger) | No disponible | No disponible | No disponible | Hugging Face, profesor base |
| StableToken students (mmalicki) | No disponible | No disponible | No disponible | Hugging Face, origen de estudiantes |

## Limitaciones y advertencias

- Modelo experimental: los snapshots son intermedios y no hay evaluacion publicada de calidad (WER u otras metricas).
- Solo ingles; no hay soporte multilingue en esta version.
- Requiere el decodificador TinyASR correspondiente; el encoder por si solo no transcribe.
- El indice de salida del encoder para el frame `t` es `max(0, t - 7)`: un desalineamiento en la integracion degrada la transcripcion.
- Las caracteristicas de entrada son FARGAN nativas a 100 Hz y deben respetarse; no se documenta soporte para espectrogramas Mel estandar.
- Licencia no disponible: no se puede confirmar el uso comercial sin consultar al autor.
- Checkpoint cargado via `torch.load` con `weights_only=True`: no se incluyen estados de optimizador, grabaciones fuente ni pesos del profesor, lo que limita la reproduccion exacta.
- Sesgos y riesgo de alucinacion en ASR: no documentados; al depender de un profesor entrenado sobre LibriSpeech, AMI y VoxPopuli, hereda las condiciones acusticas y dominios de esas fuentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mmalicki/tinyasr-en500-split-kd
- Guia de reproduccion: https://huggingface.co/mmalicki/tinyasr-en500-split-kd/blob/main/training/README.md
- Checkpoints BiParaGRU: https://huggingface.co/mmalicki/tinyasr-en500-split-kd/tree/main/biparagru/checkpoints
- Checkpoints supervisados RNN-T: https://huggingface.co/mmalicki/tinyasr-en500-split-kd/tree/main/supervised-rnnt
- Checkpoints de destilacion: https://huggingface.co/mmalicki/tinyasr-en500-split-kd/tree/main/checkpoints
- TinyASR en-es-it-pt (profesor): https://huggingface.co/TelegramMessenger/TinyASR
- Estudiantes StableToken: https://huggingface.co/mmalicki/stabletoken-students
- Runtime TinyASR: https://github.com/dkaraush/tinyasr
- Dataset EN500: https://huggingface.co/datasets/mmalicki/stabletoken-fargan-en500
