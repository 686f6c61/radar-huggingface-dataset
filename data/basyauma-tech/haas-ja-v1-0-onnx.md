# basyauma-tech/Haas-ja-v1.0-onnx

## Resumen

Haas-ja-v1.0-onnx es la version en formato ONNX del modelo de reconocimiento automatico del habla (ASR) en japones Haas-ja-v1.0, desarrollado originalmente por Third Intelligence y convertido de forma no oficial por la empresa japonesa合同会社馬車馬テクノロジーズ (basyauma-tech). El modelo resuelve la transcripcion de audio en japones de forma completamente offline sobre CPU, sin necesidad de GPU ni de conexion a servicios en la nube.

La arquitectura subyacente es un FastConformer con decodificador TDT (Token-and-Duration Transducer), una variante de transducer que predice simultaneamente tokens y su duracion, lo que permite transcripciones alineadas temporalmente de forma eficiente. Se distribuye en dos variantes: fp32 (2.464,30 MB) e int8 con cuantizacion dinamica (620,58 MB), con tasas de error de caracteres (CER) en FLEURS de 3,69% y 4,05% respectivamente.

Su relevancia actual radica en que ofrece ASR japones de alta precision (CER por debajo del 5%) ejecutable en CPU con un throughput de 66-84x tiempo real en Apple M5 Max, lo que lo hace viable para despliegues en edge, servidores sin GPU y aplicaciones de privacidad donde el audio no puede salir del dispositivo. La licencia Apache 2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer con decodificador TDT (Token-and-Duration Transducer) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio dependiente de la arquitectura FastConformer) |
| Tipos de cuantizacion | fp32 (bf16 original convertido a float32) e int8 con cuantizacion dinamica de ONNX Runtime |
| Idiomas soportados | japones (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (encoder.onnx + encoder.onnx.data, decoder_joint.onnx) |
| Tamano en disco | fp32: 2.464,30 MB; int8: 620,58 MB |
| Runtime | ONNX Runtime (CPU) |
| Libreria | onnx |
| Modelo base | third-intelligence/Haas-ja-v1.0 |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura FastConformer, un encoder de tipo Conformer con downsampling de secuencia que reduce la longitud temporal de la entrada de audio antes de procesarla. Sobre el encoder se acopla un decodificador TDT (Token-and-Duration Transducer), que en lugar de predecir solo el siguiente token, predice conjuntamente el token y la duracion del mismo, lo que permite emitir transcripciones con marcas temporales por token de forma nativa y sin necesidad de un modelo de alineamiento separado.

La version ONNX es una conversion de los pesos bf16 originales de Haas-ja-v1.0: la variante fp32 convierte esos pesos a float32, mientras que la variante int8 aplica cuantizacion dinamica de ONNX Runtime sobre encoder y decoder. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO, ya que la model card del modelo convertido no los detalla. La verificacion numerica reportada indica que la salida fp32 coincide con la implementacion de referencia en PyTorch float32 para las 650 emisiones de FLEURS, mientras que int8 se desvia aproximadamente 0,38 puntos porcentuales de CER respecto al rango publicado del modelo original (3,65-3,67%), superando el margen de tolerancia de 0,3 puntos.

## Capacidades

- Reconocimiento automatico del habla en japones de forma offline sobre CPU.
- Transcripcion con marcas temporales por token mediante la opcion `--json --timestamps`.
- Decodificacion greedy (batch 1) verificada; la model card menciona tambien decodificacion con beam width 6 en la variante Lite, no en esta.
- Ejecucion en ONNX Runtime 1.31.1 sobre CPU, sin dependencia de GPU.
- Soporte de dos variantes de precision (fp32 e int8) con distintos compromisos de tamano, precision y velocidad.
- Procesamiento por lotes secuencial (batch 1) con throughput medido en tiempo real.
- No dispone de capacidades de vision, audio generativo, tool calling ni agentes; es exclusivamente un modelo ASR.

## Casos de uso

- Transcripcion de reuniones y entrevistas en japones en entornos sin GPU: el modelo procesa audio a 66-84x tiempo real en CPU, por lo que una reunion de una hora se transcribe en menos de un minuto en un portatil Apple M5 Max con 4-12 hilos.
- Subtitulado y generacion de transcripciones con marcas temporales: la decodificacion TDT emite tiempos por token de forma nativa, lo que permite generar subtitulos SRT/VTT sin un alineador externo.
- Aplicaciones de privacidad y cumplimiento normativo: al ejecutarse 100% offline en CPU, el audio nunca abandona el dispositivo, lo que encaja en sectores con requisitos estrictos de confidencialidad (sanidad, legal, banca).
- Despliegue en servidores sin GPU o en contenedores ligeros: la variante int8 ocupa 620,58 MB y usa 1,40-1,41 GB de RSS pico, lo que permite empaquetarla en imagenes Docker pequenas y escalar horizontalmente por CPU.
- Integracion en pipelines de transcripcion por lotes: el throughput de 70-84x tiempo real en int8 permite procesar grandes volumenes de audio archivado (llamadas, podcasts, grabaciones) en servidores commodity.
- Transcripcion en dispositivos edge y sistemas embebidos con ONNX Runtime: al no requerir CUDA ni frameworks pesados, puede integrarse en dispositivos con CPU ARM o x86 y memoria limitada.
- Accesibilidad y busqueda de voz en japones: transcripcion de contenido audiovisual para indexacion, busqueda por texto y generacion de subtitulos automaticos en plataformas de video.

## Benchmarks y rendimiento

Evaluacion con asr-ja-bench v1.1 (FLEURS japones, 650 emisiones; JVNV, 1.375 emisiones), decodificacion greedy batch 1 y puntuacion con jacer 1.2.0:

| Formato | Dataset | Errores / caracteres ref. | strict CER | flex CER | kana CER |
|---|---|---:|---:|---:|---:|
| ONNX fp32 | FLEURS | 1.205 / 32.668 | 3,69% | 3,02% | 2,38% |
| ONNX fp32 | JVNV | 2.191 / 48.475 | 4,52% | 3,06% | 2,25% |
| ONNX int8 | FLEURS | 1.324 / 32.668 | 4,05% | 3,35% | 2,50% |
| ONNX int8 | JVNV | 2.149 / 48.475 | 4,43% | 3,16% | 2,33% |

Comparativa de formatos del mismo modelo (CER strict en FLEURS / JVNV y tamano en disco):

| Formato | Tamano | FLEURS CER | JVNV CER |
|---|---:|---:|---:|
| MLX bf16 | 1.232,12 MB | 3,6550% | 4,5137% |
| MLX 8bit | 728,17 MB | 3,6825% | 4,4889% |
| ONNX fp32 | 2.464,30 MB | 3,6886% | 4,5199% |
| ONNX int8 | 620,58 MB | 4,0529% | 4,4332% |

Rendimiento en Apple M5 Max (128 GB), macOS 27.2, Python 3.12.15, ONNX Runtime 1.31.1, FLEURS 647 emisiones (8.473,62 s de audio):

| Formato | Hilos | RTFx total | RTFx mediana | RSS pico |
|---|---:|---:|---:|---:|
| ONNX fp32 | 4 | 72,7 | 72,4 | 3,24 GB |
| ONNX fp32 | 12 | 66,4 | 66,7 | 3,24 GB |
| ONNX int8 | 4 | 69,8 | 70,0 | 1,41 GB |
| ONNX int8 | 12 | 84,3 | 84,3 | 1,40 GB |

## Requisitos de hardware

- VRAM: no aplica; el modelo esta disenado para ejecucion en CPU mediante ONNX Runtime. No se reportan requisitos de GPU.
- Memoria RAM pico: 3,24 GB para fp32 y 1,40-1,41 GB para int8 (medido en Apple M5 Max).
- Almacenamiento: 2.464,30 MB para fp32; 620,58 MB para int8.
- CPU recomendadas: cualquier CPU x86-64 o ARM64 compatible con ONNX Runtime 1.31.1; se ha medido en Apple M5 Max (Apple Silicon). El rendimiento de int8 depende del conjunto de instrucciones de la CPU (AVX2/AVX-512 en x86, NEON en ARM).
- Cabe en portatiles consumer y equipos de escritorio sin GPU dedicada; no requiere CUDA ni VRAM.
- Opciones de despliegue: ONNX Runtime (CPU), con el paquete `haas-ja-local[onnx]`; no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, ya que es un modelo ASR y no un LLM.
- Latencia y throughput: RTFx de 72,7 (fp32, 4 hilos), 66,4 (fp32, 12 hilos), 69,8 (int8, 4 hilos) y 84,3 (int8, 12 hilos) en Apple M5 Max; el throughput de int8 varia segun las instrucciones de la CPU.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Contexto / audio | CER FLEURS ja | Licencia | Disponibilidad |
|---|---|---:|---|---:|---|---|
| Haas-ja-v1.0-onnx (este) | FastConformer + TDT, ONNX | 620 MB (int8) / 2,46 GB (fp32) | no disponible | 3,69% fp32 / 4,05% int8 | Apache 2.0 | Hugging Face |
| Haas-ja-v1.0 (original) | FastConformer + TDT, PyTorch | no disponible | no disponible | 3,65-3,67% (publicado) | Apache 2.0 | Hugging Face |
| Haas-ja-v1.0-mlx (bf16) | Mismo modelo, formato MLX | 1.232,12 MB | no disponible | 3,6550% | Apache 2.0 | Hugging Face |
| Haas-ja-v1.0-lite | Variante reducida del mismo modelo | no disponible | no disponible | no disponible (distinto protocolo) | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks de modelos ASR japoneses de terceros (Whisper, Kotoba-Whisper, ReazonSpeech, etc.) en la informacion proporcionada, por lo que la comparativa se limita a las variantes del propio modelo.

## Limitaciones y advertencias

- Es un modelo exclusivamente en japones; no soporta otros idiomas.
- La variante int8 presenta un CER en FLEURS de 4,05%, aproximadamente 0,38 puntos porcentuales por encima del rango publicado del modelo original (3,65-3,67%), superando el margen de tolerancia de 0,3 puntos; para aplicaciones sensibles a la precision conviene usar fp32.
- La decodificacion verificada es greedy con batch 1; no se reportan resultados con beam search en esta variante.
- El rendimiento de int8 depende del conjunto de instrucciones de la CPU y puede variar entre plataformas.
- El modelo es una conversion no oficial realizada por basyauma-tech, no por Third Intelligence; la responsabilidad de la conversion recae en el autor de la conversio.
- La evaluacion en JVNV uso FFmpeg 9.0.2 para convertir a 16 kHz en lugar de FFmpeg 7.1 especificado en el benchmark, lo que puede introducir pequenas diferencias en las ondas y en las metricas.
- Riesgo de alucinacion y errores en audio con ruido, acentos marcados, habla solapada o vocabulario tecnico fuera del dominio de entrenamiento; no se dispone de informacion sobre sesgos especificos.
- No se dispone de informacion sobre la longitud maxima de audio soportada ni sobre el comportamiento en audios muy largos.
- Licencia Apache 2.0: permite uso comercial, modificacion y redistribucion con atribucion; incluye archivos LICENSE y NOTICE en el repositorio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/basyauma-tech/Haas-ja-v1.0-onnx
- Modelo base original: https://huggingface.co/third-intelligence/Haas-ja-v1.0
- Variante MLX bf16: https://huggingface.co/basyauma-tech/Haas-ja-v1.0-mlx
- Variante MLX 8bit: https://huggingface.co/basyauma-tech/Haas-ja-v1.0-mlx-8bit
- Variante Lite: https://huggingface.co/basyauma-tech/Haas-ja-v1.0-lite
- Dataset de evaluacion asr-ja-bench v1.1: https://huggingface.co/datasets/third-intelligence/asr-ja-bench
- Codigo de inferencia: https://github.com/basyauma-tech/haas-ja-local
- Condiciones de medicion y reproduccion: https://github.com/basyauma-tech/haas-ja-local/blob/main/docs/verification/2026-11-08-mac-onnx.md
- Verificacion numerica: https://github.com/basyauma-tech/haas-ja-local/blob/main/docs/verification/2026-11-08-mac-numerics.md
- Evaluacion ONNX fp32 (JSON): https://huggingface.co/basyauma-tech/Haas-ja-v1.0-onnx/blob/main/evaluation/onnx-fp32.json
- Evaluacion ONNX int8 (JSON): https://huggingface.co/basyauma-tech/Haas-ja-v1.0-onnx/blob/main/evaluation/onnx-int8.json
