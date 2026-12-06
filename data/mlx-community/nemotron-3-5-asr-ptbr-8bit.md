# mlx-community/nemotron-3.5-asr-ptbr-8bit

## Resumen

`mlx-community/nemotron-3.5-asr-ptbr-8bit` es una conversión a MLX y cuantización a 8 bits del modelo de reconocimiento automático del habla `ottema/nemotron-3.5-asr-ptbr`, un fine-tune sobre el modelo multilingüe de NVIDIA `nemotron-3.5-asr-streaming-0.6b`. Está pensado para transcribir audio en portugués de Brasil de forma local en equipos con Apple Silicon, sin depender de servicios en la nube. Lo publica la comunidad mlx-community, que mantiene conversiones optimizadas de modelos populares para el framework MLX de Apple.

El modelo original de NVIDIA es un ASR multilingüe de arquitectura FastConformer con decodificador RNNT (transducer), orientado a streaming y con unos 638 millones de parámetros. El problema que resuelve esta variante es el sesgo hacia portugués genérico (europeo) que presentan los modelos multilingües: el fine-tune de ottema se entrenó sobre unas 264 horas de habla brasileña real (CORAA, MLS PT y Common Voice 9 PT), lo que reduce notablemente el error en habla espontánea.

La relevancia de esta conversión concreta es doble: por un lado, permite ejecutar el modelo en Macs con chip M-series mediante MLX; por otro, la cuantización a 8 bits mantiene prácticamente la precisión del bf16 (8,09 % WER frente a 8,07 %) multiplicando por más de dos la velocidad de inferencia (47x frente a 20x en el benchmark del autor). El resultado es un ASR de portugués de Brasil ligero (0,8 GB de repo) y rápido para uso local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer con decodificador RNNT (transducer), orientada a streaming |
| Parametros totales | 637.991.968 (~638 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit affine (group size 64) en capas lineales y embeddings; convoluciones y normalizaciones en bf16 |
| Idiomas soportados | Portugues de Brasil (pt-BR) |
| Licencia | OpenMDW 1.1 (pesos del fine-tune); modelo base bajo NVIDIA Open Model License |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

La arquitectura subyacente es FastConformer, una variante de Conformer con atención submuestreada que reduce la longitud de secuencia, combinada con un decodificador RNNT (transducer) que permite transcripción en streaming y alineación temporal a nivel de token. El modelo base de NVIDIA es multilingüe y está diseñado para reconocimiento continuo de baja latencia. La conversión a MLX reimplementa esta arquitectura en el framework de Apple y aplica cuantización affine de 8 bits con tamaño de grupo 64 a las capas lineales y de embedding, manteniendo convoluciones y normalizaciones en bfloat16.

El fine-tune de ottema se realizó sobre aproximadamente 264 horas de audio en portugués de Brasil procedente de CORAA (habla espontánea, licencia CC BY-SA 4.0), MLS PT (CC BY 4.0) y Common Voice 9 PT (CC0). No se documenta en la información disponible el uso de RLHF, DPO ni otras técnicas de alineación, algo esperable en un modelo ASR. Una particularidad relevante es que el fine-tune se entrenó para producir salida en minúsculas y sin puntuación, comportamiento que se conserva en la conversión y que no debe interpretarse como un defecto.

## Capacidades

- Reconocimiento automático del habla (speech-to-text) en portugués de Brasil.
- Transcripción en streaming gracias al decodificador RNNT.
- Generación de marcas temporales a nivel de token (timestamps aproximados por palabra) accesibles desde la API de `mlx-audio`.
- Inferencia local en Apple Silicon mediante MLX, sin conexión a red.
- Manejo de habla espontánea y conversacional brasileña, además de habla leída limpia.
- Salida en minúsculas y sin puntuación (característica del entrenamiento).
- No soporta tool calling, function calling, agentes, visión ni audio de entrada más allá de la transcripción; no es un modelo generativo de texto general.

## Casos de uso

- Transcripción de reuniones y llamadas en portugués de Brasil: el modelo procesa audio conversacional con una tasa de error notablemente menor que el modelo base en habla espontánea (20,96 % WER en CORAA frente a 31,87 %), lo que lo hace adecuado para actas automáticas de reuniones internas de equipos brasileños.
- Subtitulado y generación de transcripciones para vídeo y pódcast: la velocidad de 47x permite procesar una hora de audio en poco más de un minuto en un M5 Pro, viable para pipelines de postproducción local.
- Asistentes de voz y dictado en aplicaciones de escritorio para macOS: al ejecutarse con MLX sobre Apple Silicon, se integra en apps nativas sin enviar audio a servidores externos, lo que ayuda con requisitos de privacidad.
- Análisis de atención al cliente: transcripción por lotes de grabaciones de call centers brasileños para extraer métricas, búsqueda de texto y control de calidad, aprovechando el bajo coste de inferencia local.
- Investigación lingüística y sociolingüística: generación de corpus transcritos de habla espontánea brasileña con marcas temporales por token, útil para estudios fonéticos y de variación dialectal.
- Prototipado y evaluación de sistemas ASR: al ser una conversión ligera (0,8 GB), sirve como referencia rápida para comparar fine-tunes de portugués antes de desplegar en producción.
- Accesibilidad: transcripción en tiempo real de conversaciones presenciales o contenido audiovisual para personas con discapacidad auditiva en entornos de habla portuguesa de Brasil.

## Benchmarks y rendimiento

Resultados publicados por el autor de la conversión sobre los primeros 300 clips del split de test de FLEURS `pt_br` (unos 62 minutos de audio), decodificación greedy y offline en un M5 Pro, con WER/CER normalizados (minúsculas, sin puntuación). La velocidad se expresa como segundos de audio procesados por segundo de reloj.

| Pesos | WER | CER | Velocidad |
|---|---:|---:|---:|
| bf16 | 8,07 % | 3,89 % | 20x |
| 8-bit (este modelo) | 8,09 % | 3,96 % | 47x |
| 4-bit | 11,08 % | 4,79 % | 49x |

Comparativa en habla espontánea (split de test de CORAA), según la model card del fine-tune original:

| Modelo | WER en CORAA |
|---|---:|
| ottema/nemotron-3.5-asr-ptbr (fine-tune) | 20,96 % |
| nemotron-3.5-asr-streaming-0.6b (base) | 31,87 % |
| Whisper Large v3 | 25,15 % |

En FLEURS (habla leída limpia), el modelo base ya obtiene 7,37 % WER con la conversión a 8 bits de `mlx-community/nemotron-3.5-asr-streaming-0.6b-8bit`, por lo que la ventaja del fine-tune se concentra en audio conversacional real.

## Requisitos de hardware

- VRAM/unified memory estimada: el repo ocupa 0,8 GB, por lo que la inferencia a 8 bits requiere del orden de 1 GB de memoria unificada, más el margen del runtime de MLX.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4, M5 y variantes Pro/Max/Ultra). El benchmark del autor se ejecutó en un M5 Pro.
- Cabe holgadamente en cualquier Mac con Apple Silicon; no está pensado para GPU NVIDIA ni CUDA.
- Opciones de despliegue: `mlx-audio` 0.6.7 o superior, tanto por API de Python (`mlx_audio.stt.load`) como por CLI (`python -m mlx_audio.stt.generate`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 47x de velocidad en 8 bits (unos 62 minutos de audio procesados en torno a 80 segundos en un M5 Pro, según los datos del autor). La decodificación es greedy y offline en el benchmark.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER CORAA | WER FLEURS pt_br | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| mlx-community/nemotron-3.5-asr-ptbr-8bit | ~638 M | no disponible | 20,96 % (fine-tune base) | 8,09 % | OpenMDW 1.1 | MLX (Apple Silicon) |
| ottema/nemotron-3.5-asr-ptbr | ~638 M | no disponible | 20,96 % | no disponible | OpenMDW 1.1 | NeMo / Hugging Face |
| nemotron-3.5-asr-streaming-0.6b (base) | ~638 M | no disponible | 31,87 % | 7,37 % (8-bit MLX) | NVIDIA Open Model License | NeMo, MLX |
| Whisper Large v3 | ~1.550 M | 30 s de audio por ventana | 25,15 % | no disponible en esta ficha | MIT | Amplia (whisper.cpp, transformers, etc.) |

La comparativa se limita a los datos aportados en la model card; no se dispone de cifras de otros modelos ASR de portugués de Brasil para ampliarla.

## Limitaciones y advertencias

- Salida en minúsculas y sin puntuación: es una característica del fine-tune, no un fallo; si se necesita texto con mayúsculas y puntuación hay que postprocesar.
- Riesgo de alucinación y errores en audio con ruido, acentos muy marcados, solapamiento de hablantes o vocabulario técnico no visto en entrenamiento.
- El modelo está especializado en portugués de Brasil; el rendimiento en portugués europeo u otros idiomas no está garantizado y probablemente sea peor que el del modelo base multilingüe.
- Solo funciona en Apple Silicon mediante MLX; no hay soporte documentado para CUDA, ROCm ni CPU genérica en esta conversión.
- La licencia OpenMDW 1.1 de los pesos del fine-tune convive con la NVIDIA Open Model License del modelo base; conviene revisar ambas antes de un uso comercial y verificar las obligaciones de atribución.
- Los datos de entrenamiento incluyen CORAA (CC BY-SA 4.0), MLS (CC BY 4.0) y Common Voice (CC0); las condiciones de esas licencias pueden afectar a la redistribución de derivados.
- El benchmark del autor se hizo sobre 300 clips de FLEURS y una única GPU (M5 Pro); los números pueden variar en otros equipos y con otro audio.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta: es una conversión reciente y poco validada por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mlx-community/nemotron-3.5-asr-ptbr-8bit
- Modelo base del fine-tune: https://huggingface.co/ottema/nemotron-3.5-asr-ptbr
- Modelo original de NVIDIA: https://huggingface.co/nvidia/nemotron-3.5-asr-streaming-0.6b
- Conversión MLX del modelo base: https://huggingface.co/mlx-community/nemotron-3.5-asr-streaming-0.6b-8bit
- Repositorio mlx-audio: https://github.com/Blaizzy/mlx-audio
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
