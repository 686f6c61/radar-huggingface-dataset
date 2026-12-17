# basyauma-tech/Haas-ja-v1.0-mlx

## Resumen

Haas-ja-v1.0-mlx es una conversion no oficial del modelo de reconocimiento automatico del habla (ASR) en japones Haas-ja-v1.0, desarrollado originalmente por Third Intelligence, Inc., realizada por Basyauma Technologies LLC (basyauma-tech). El modelo esta pensado para transcribir audio en japones de forma completamente offline en equipos Mac con Apple Silicon, empleando el framework MLX de Apple. La conversion preserva los pesos bf16 originales: solo se reordena un eje y se elimina el tensor `num_batches_tracked`, sin recuantizar.

El modelo base emplea una arquitectura FastConformer con decodificacion TDT (Token-and-Duration Transducer) segun las etiquetas del repositorio, con 615.871.520 parametros. El repositorio ocupa 1,2 GB en disco y reporta un CER del 3,65 % en el subconjunto FLEURS (650 locuciones en japones) de asr-ja-bench v1.1. Es relevante para desarrolladores que necesitan transcripcion local en japones en macOS sin depender de servicios en la nube ni de GPUs NVIDIA, con un rendimiento medido de 263,4 RTFx en Apple M5 Max.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer con decodificador TDT (Token-and-Duration Transducer) |
| Parametros totales | 615.871.520 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (audio en segmentos de hasta 30 segundos, con particion automatica en silencios) |
| Tipos de cuantizacion | bf16 (este repositorio); existe variante 8bit del mismo autor |
| Idiomas soportados | japones (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX); existen variantes ONNX fp32 e int8 |
| Tarea | automatic-speech-recognition (ASR) |
| Tamano en disco | 1.232,12 MB (repo de 1,2 GB) |
| Libreria | mlx |
| Modelo base | third-intelligence/Haas-ja-v1.0 |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura FastConformer con decodificador TDT, segun las etiquetas de la model card. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; estos datos no estan disponibles en la informacion proporcionada. La conversion a MLX realizada por basyauma-tech no modifica los pesos numericos: solo reordena un eje y elimina el tensor `num_batches_tracked`, que es innecesario para la inferencia, por lo que el comportamiento numerico es equivalente al del modelo original en bf16.

La implementacion de referencia citada por el autor incluye NVIDIA NeMo, Haas-ASR de Third Intelligence, haas-mlx, Sanami/haas-ja-onnx y flash-linear-attention. La model card indica que la salida de la version MLX coincide con la implementacion de referencia en PyTorch float32 en 632 de las 650 locuciones de FLEURS; de las 18 restantes, 12 difieren solo en puntuacion.

## Capacidades

- Transcripcion de voz en japones a texto, offline, en Apple Silicon mediante MLX.
- Salida con marcas de tiempo a nivel de token, con resolucion de 80 milisegundos (opcion `--json --timestamps`).
- Decodificacion greedy (batch 1) segun la evaluacion publicada; el autor no indica soporte de decodificacion por haz en esta variante.
- Procesamiento de archivos de audio individuales, con conversion previa a 16 kHz mono y particion automatica de grabaciones de mas de 30 segundos en posiciones silenciosas.
- No soporta identificacion de hablante, reconocimiento en streaming ni vocabulario personalizado.
- No dispone de tool calling, capacidades de agente, vision ni audio generativo: es un modelo exclusivamente ASR.

## Casos de uso

- Transcripcion de reuniones y entrevistas en japones en local: el modelo procesa audio de 16 kHz mono y particiona automaticamente grabaciones largas en silencios, por lo que puede transcribir sesiones de decenas de minutos sin enviar datos a la nube.
- Subtitulado y actas con marcas de tiempo: la opcion `--json --timestamps` entrega tiempos por token (80 ms), suficiente para generar subtitulos sincronizados o actas con referencias temporales.
- Archivado y busqueda de contenido audiovisual en japones: transcripcion masiva por lotes en un Mac con Apple Silicon (263,4 RTFx en M5 Max) para indexar grabaciones y hacerlas buscables.
- Integracion en aplicaciones de escritorio para macOS: la libreria `haas-ja-local` permite cargar el modelo y transcribir desde Python, adecuada para apps locales de notas de voz o dictado.
- Prototipado de pipelines ASR sin GPU NVIDIA: al ejecutarse sobre Metal, sirve para desarrollar y validar flujos de transcripcion en japones antes de desplegar en infraestructura mayor.
- Evaluacion comparativa de formatos: el repositorio publica JSON de evaluacion por formato (MLX bf16, MLX 8bit, ONNX fp32, ONNX int8) con CER y rendimiento, util para elegir el formato segun precision y espacio en disco.
- Investigacion en ASR japones: el modelo y sus variantes sirven como linea base reproducible con el benchmark asr-ja-bench v1.1 (FLEURS y JVNV).

## Benchmarks y rendimiento

Evaluacion en asr-ja-bench v1.1, decodificacion greedy con batch 1, puntuado con jacer 1.2.0. CER estricto: sustituciones, eliminaciones e inserciones normalizadas divididas entre el total de caracteres de referencia.

| Formato | Dataset | Errores / caracteres de referencia | strict CER | flex CER | kana CER |
|---|---|---|---|---|---|
| MLX bf16 | FLEURS (650 locuciones) | 1.194 / 32.668 | 3,65 % | 2,98 % | 2,33 % |
| MLX bf16 | JVNV (1.375 locuciones) | 2.188 / 48.475 | 4,51 % | 3,06 % | 2,25 % |

Comparativa de formatos del mismo modelo (CER estricto):

| Formato | Tamano | FLEURS CER | JVNV CER |
|---|---|---|---|
| MLX bf16 | 1.232,12 MB | 3,6550 % | 4,5137 % |
| MLX 8bit | 728,17 MB | 3,6825 % | 4,4889 % |
| ONNX fp32 | 2.464,30 MB | 3,6886 % | 4,5199 % |
| ONNX int8 | 620,58 MB | 4,0529 % | 4,4332 % |

Rendimiento medido en Apple M5 Max (128 GB), macOS 27.2, Python 3.12.15, MLX 0.32.4, cache limitada a 1 GiB, sobre 647 locuciones de FLEURS (8.473,62 segundos de audio):

| Formato | RTFx total | RTFx mediano | RSS pico |
|---|---|---|---|
| MLX bf16 (Metal) | 263,4 | 260,1 | 1,57 GB |
| MLX 8bit (Metal) | 226,6 | 223,3 | 1,09 GB |

En una prueba con 150 locuciones de FLEURS, el CER estricto por locucion fue del 4,10 %; al concatenarlas en 33,8 minutos y aplicar particion automatica, subio al 6,44 %. No se han publicado resultados de benchmarks frente a otros modelos ASR en la informacion disponible.

## Requisitos de hardware

- Inferencia en Apple Silicon (MLX, backend Metal); no hay soporte documentado para CUDA en esta variante.
- Memoria: RSS pico medido de 1,57 GB en bf16 y 1,09 GB en la variante 8bit; el repositorio ocupa 1,2 GB en disco.
- Cabe en cualquier Mac con Apple Silicon con memoria unificada suficiente (el autor no publica un minimo oficial; las mediciones se hicieron en un M5 Max de 128 GB).
- Rendimiento: 263,4 RTFx (bf16) y 226,6 RTFx (8bit) en M5 Max, sin contar carga de modelo ni audio.
- Despliegue: libreria `haas-ja-local` (extra `[mlx]`) instalable via pip desde GitHub, con CLI `haas-ja-local transcribe` y API Python (`load_audio`, `load_model`, `transcribe`). El autor tambien publica variantes ONNX (fp32 e int8) para otros entornos.
- Requiere Python 3.12 y Git segun las instrucciones de la model card.
- Procesa un archivo cada vez; no hay soporte de streaming.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / segmento | CER FLEURS (ja) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Haas-ja-v1.0-mlx (este) | 615,9 M | segmentos de hasta 30 s con particion | 3,65 % strict | Apache 2.0 | Hugging Face (MLX, ONNX) |
| Haas-ja-v1.0 (original, Third Intelligence) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Haas-ja-v1.0-lite (basyauma-tech) | no disponible | no disponible | no disponible (evaluado con FLEURS WAV y haz 6, condiciones distintas) | no disponible | Hugging Face |
| Haas-ja-v1.0-mlx-8bit (basyauma-tech) | 615,9 M (cuantizado 8bit) | igual que este | 3,68 % strict | Apache 2.0 | Hugging Face |

No se dispone de datos de otros modelos ASR comparables (por ejemplo, Whisper o modelos japoneses de terceros) en la informacion proporcionada.

## Limitaciones y advertencias

- Solo reconoce japones; no hay soporte multilingue.
- Requiere audio a 16 kHz mono. Las grabaciones de mas de 30 segundos se parten en silencios, lo que puede degradar la precision si la particion cae en medio de una frase (CER del 6,44 % frente al 4,10 % por locucion en la prueba de concatenacion).
- Sensible a solapamiento de voces, ruido de fondo y nombres propios; puede omitir muletillas o emitir palabras cortas en silencios.
- No soporta identificacion de hablante, streaming ni vocabulario personalizado; procesa un archivo cada vez.
- Riesgo de alucinacion en el sentido de inserciones o palabras espurias en silencios, documentado por el autor.
- Es una conversion no oficial: no cuenta con el respaldo, aprobacion ni patrocinio de Third Intelligence, Inc. Los derechos del modelo original pertenecen a Third Intelligence, Inc.
- La licencia Apache 2.0 cubre los pesos y el codigo de inferencia de esta conversion; el uso comercial esta permitido con atribucion segun el archivo NOTICE.
- La evaluacion JVNV uso conversion con FFmpeg 9.0.2 en lugar de la 7.1 especificada por el benchmark, por lo que puede haber pequenas diferencias de onda.
- Los numeros de rendimiento (RTFx) se midieron en un Apple M5 Max; en chips inferiores seran menores.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/basyauma-tech/Haas-ja-v1.0-mlx
- Modelo base: https://huggingface.co/third-intelligence/Haas-ja-v1.0
- Variante MLX 8bit: https://huggingface.co/basyauma-tech/Haas-ja-v1.0-mlx-8bit
- Variante ONNX: https://huggingface.co/basyauma-tech/Haas-ja-v1.0-onnx
- Variante lite: https://huggingface.co/basyauma-tech/Haas-ja-v1.0-lite
- Dataset de evaluacion: https://huggingface.co/datasets/third-intelligence/asr-ja-bench
- Codigo de inferencia: https://github.com/basyauma-tech/haas-ja-local
- Verificacion de cuantizacion: https://github.com/basyauma-tech/haas-ja-local/blob/main/docs/verification/2026-11-08-mac-mlx-quant.md
- Verificacion MLX bf16: https://github.com/basyauma-tech/haas-ja-local/blob/main/docs/verification/2026-11-08-mac-mlx.md
- Verificacion numerica: https://github.com/basyauma-tech/haas-ja-local/blob/main/docs/verification/2026-11-08-mac-numerics.md
- NVIDIA NeMo: https://github.com/NVIDIA/NeMo
- Haas-ASR: https://github.com/third-intelligence/Haas-ASR
- haas-mlx: https://github.com/matsuurajun/haas-mlx
- Sanami/haas-ja-onnx: https://huggingface.co/Sanami/haas-ja-onnx
- flash-linear-attention: https://github.com/fla-org/flash-linear-attention
