# GPUPooor/parakeet-tdt-0.6b-v2-mlx-q8-ffn6

## Resumen

`parakeet-tdt-0.6b-v2-mlx-q8-ffn6` es una cuantizacion de precision mixta para Apple Silicon del modelo de reconocimiento automatico del habla (ASR) `nvidia/parakeet-tdt-0.6b-v2`, publicada por el usuario GPUPooor. El modelo base, desarrollado por NVIDIA, es un sistema ASR en ingles basado en arquitectura FastConformer con decodificacion TDT (Token-and-Duration Transducer), disenado para transcripcion de audio de alta precision con puntuacion y mayusculas incluidas.

Esta version concreta aplica cuantizacion mixta de 8 bits, 6 bits y FP32 sobre los pesos convertidos previamente a MLX por mlx-community, con el objetivo de reducir el peso en disco a 556,6 MiB y el pico de RAM a 0,87 GB en un Apple M4 de 16 GB, manteniendo una tasa de error de palabra (WER) competitiva. Es relevante para desarrolladores que quieran ejecutar ASR de calidad cercana a la del modelo original en equipos Apple consumer sin depender de GPU dedicadas.

La ficha del autor reporta un rendimiento de 67,6x tiempo real en un Mac mini M4 y un WER del 3,91 % sobre un corpus de 30 podcasts (35,8 horas), lo que lo situa como una alternativa ligera y local para transcripcion en ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer + TDT (Token-and-Duration Transducer) |
| Parametros totales | 155.579.014 (segun safetensors del repo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo ASR; segmentacion por chunks de audio, 40 s en el runtime de referencia) |
| Tipos de cuantizacion | Mixta: 6 bits (capas feed-forward del encoder), 8 bits (self-attention, proyeccion pre-encode y convoluciones 1x1), FP32 (preprocesador, normas, convoluciones depthwise, red de prediccion LSTM y red Joint). Group size = 64, affine |
| Idiomas soportados | Ingles (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base es un sistema ASR end-to-end de NVIDIA basado en FastConformer como encoder y un decodificador TDT (Token-and-Duration Transducer), que predice conjuntamente tokens y duraciones para alinear audio y texto sin necesidad de un modelo de lenguaje externo. La red de prediccion es una LSTM y la red Joint combina las representaciones del encoder y del predictor. Esta variante mantiene esa arquitectura intacta y solo modifica la precision de los pesos.

La cuantizacion aplicada es de tipo mixto y selectiva: las capas lineales de feed-forward del encoder se cuantizan a 6 bits (312,0 MiB), las capas de self-attention, la proyeccion pre-encode y las convoluciones pointwise 1x1 a 8 bits (208,3 MiB), y los componentes sensibles a la precision (preprocesador, normas, convoluciones depthwise, LSTM y red Joint) se mantienen en FP32 (36,2 MiB). No se dispone de informacion sobre el dataset de entrenamiento original del modelo base ni sobre procesos de RLHF o ajuste fino posteriores en la informacion proporcionada.

## Capacidades

- Reconocimiento automatico del habla en ingles con salida de texto que incluye puntuacion y mayusculas.
- Transcripcion de audio de larga duracion mediante segmentacion por chunks (40 s en el runtime de referencia) y fusion por limites de palabra.
- Decodificacion TDT greedy, ejecutable en CPU durante la fase de decodificacion segun la configuracion reportada.
- Inferencia en Apple Silicon mediante MLX, con pesos en safetensors.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso (es un modelo exclusivamente ASR).
- Capacidad multilingue limitada al ingles.
- No se documentan capacidades de vision, audio generativo ni modo thinking.

## Casos de uso

- Transcripcion local de podcasts y reuniones en Mac: el modelo procesa audio en ingles a 67,6x tiempo real en un M4 y permite transcribir horas de audio en minutos sin enviar datos a la nube, gracias a su bajo consumo de RAM (0,87 GB de pico).
- Subtitulado automatizado de contenido audiovisual: la salida con puntuacion y mayusculas y la fusion por limites de palabra reducen la necesidad de postprocesado para generar subtitulos en ingles.
- Notas de voz y dictado en aplicaciones de escritorio para macOS: al caber en equipos Apple consumer y no requerir GPU dedicada, puede integrarse en apps nativas que transcriban en local.
- Archivado y busqueda de audio corporativo: transcripcion por lotes de grabaciones internas en ingles para indexacion y busqueda textual, aprovechando el throughput elevado y el bajo uso de memoria.
- Investigacion en ASR y evaluacion de cuantizacion: sirve como referencia para comparar WER y velocidad entre precisiones (FP32, 8 bits uniforme y mixta 8/6/FP32) sobre el mismo modelo base.
- Prototipado en entornos con recursos limitados: permite validar pipelines ASR en Macs de 16 GB antes de escalar a infraestructura con GPU, manteniendo una calidad cercana al modelo original.

## Benchmarks y rendimiento

Resultados reportados por el autor en un Apple M4 Mac mini de 16 GB:

| Checkpoint | Pesos | RAM pico (episodio de 41 min) | Velocidad (30 eps) | WER 30 podcasts (35,8 h) | WER 240 podcasts (317,5 h) | WER verificado por humanos (1.768 palabras) | Cues de palabra en costura rota (30 / 240 eps) |
|---|---|---|---|---|---|---|---|
| Base FP32 (mlx-community, 120 s) | 2.357,4 MiB | 6,57 GB | 53,4x tiempo real | 3,85 % | 4,72 % | 3,34 % | 639 / 5.742 |
| HF uniforme 8 bits (Q8 Linear + BF16, 120 s) | 700,5 MiB | 3,24 GB (2,29 GB a 40 s) | 69,4x tiempo real | 3,82 % | no disponible | 3,28 % | 615 / no disponible |
| Este repo: q8-ffn6 (40 s, runtime de baja RAM) | 556,6 MiB | 0,87 GB | 67,6x tiempo real | 3,91 % | 4,82 % | 3,56 % | 0 / 0 |

El WER de esta variante es ligeramente superior al del modelo FP32 (3,91 % frente a 3,85 % en 30 podcasts), pero el consumo de memoria cae de 6,57 GB a 0,87 GB y se eliminan los cues de palabra en costura rota (0 frente a 639) gracias a la configuracion de runtime descrita.

## Requisitos de hardware

- VRAM/RAM estimada: 0,87 GB de pico en el runtime de referencia; los pesos ocupan 556,6 MiB en disco.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4) mediante MLX; el benchmark se realizo en un M4 de 16 GB.
- Cabe en equipos consumer: si, en Macs con Apple Silicon y al menos 16 GB de RAM (el autor reporta funcionamiento con 0,87 GB de pico).
- Opciones de despliegue: MLX con la libreria `mlx-audio` (loader incluido en la model card); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 67,6x tiempo real en 30 episodios segun el autor; 53,4x para el modelo FP32 de referencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/segmentacion | WER (30 podcasts) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| parakeet-tdt-0.6b-v2-mlx-q8-ffn6 (este repo) | 155,6 M | chunks de 40 s | 3,91 % | CC-BY-4.0 | Hugging Face (MLX) |
| mlx-community/parakeet-tdt-0.6b-v2 (FP32) | 155,6 M | chunks de 120 s | 3,85 % | CC-BY-4.0 | Hugging Face (MLX) |
| Parakeet MLX uniforme 8 bits (Q8 + BF16) | 155,6 M | chunks de 120 s | 3,82 % | CC-BY-4.0 | Hugging Face (MLX) |
| nvidia/parakeet-tdt-0.6b-v2 (original) | 0,6 B (nominal) | no disponible | no disponible | CC-BY-4.0 | Hugging Face (NeMo) |

No se dispone de datos de benchmarks de otros modelos ASR comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles; no se documenta capacidad multilingue.
- El WER es ligeramente superior al del modelo FP32 (3,91 % frente a 3,85 % en 30 podcasts) y al de la cuantizacion uniforme de 8 bits (3,82 %).
- El rendimiento de 0,87 GB de RAM y 0 cues en costura depende de un runtime especifico (chunking de 40 s, cache Metal de 8 MiB, evaluacion por capas, decodificacion TDT greedy en CPU y fusion por limites de palabra); con el loader estandar de `mlx-audio` los resultados pueden diferir.
- Riesgo de alucinacion en audio con ruido, acentos no nativos o solapamiento de hablantes; no se documentan evaluaciones en estos escenarios.
- Restricciones de licencia: CC-BY-4.0 permite uso comercial con atribucion, pero conviene revisar los terminos del modelo base de NVIDIA y de la conversion de mlx-community.
- Modelo con 0 descargas y 0 likes en el momento de la consulta; no hay validacion comunitaria independiente de los resultados reportados.
- No apto para tareas de generacion de texto, razonamiento, codigo ni agentes: es exclusivamente un sistema ASR.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/GPUPooor/parakeet-tdt-0.6b-v2-mlx-q8-ffn6
- Modelo base: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v2
- Conversion MLX de referencia: https://huggingface.co/mlx-community/parakeet-tdt-0.6b-v2
