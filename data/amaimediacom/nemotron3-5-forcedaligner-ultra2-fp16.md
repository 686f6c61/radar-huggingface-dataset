# AMAImediacom/Nemotron3.5-ForcedAligner-Ultra2-fp16

## Resumen

Nemotron3.5-ForcedAligner-Ultra2-fp16 es una conversion a FP16 en formato MLX del modelo de alineacion forzada (forced alignment) Nemotron 3.5 ForcedAligner Ultra V2, publicada por AMAImediacom como parte de su plataforma NOESIS de automatizacion de doblaje multilingue. El modelo resuelve el problema de asignar marcas temporales precisas a transcripciones de audio (inicio y fin de cada palabra o segmento), una tarea critica en pipelines de subtitulado, doblaje y sincronizacion de voz.

La arquitectura declarada es `Nemotron3_5TranscribeForConditionalGeneration`, una variante hibrida de tipo speech-language model con cabeceras locales de inicio y fin, un modulo de frontera densa y fusion adaptativa. El checkpoint contiene 784.514.789 parametros (aproximadamente 785 millones) almacenados en FP16, con un tamano de repositorio de 1,6 GB.

Su relevancia practica es que permite ejecutar alineacion forzada de audio localmente en Apple Silicon (M1 Max y otras series M) mediante MLX y Metal, sin GPU dedicada y con una huella de memoria reducida. Se trata de una conversion independiente, no de una publicacion oficial de los autores originales del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `Nemotron3_5TranscribeForConditionalGeneration` (hibrida speech-language model con cabeceras locales, frontera densa y fusion adaptativa) |
| Parametros totales | 784.514.789 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP16 (pesos almacenados en `F16`); la model card menciona tambien una variante FP16 4-bit MLX, sin detalle de disponibilidad |
| Idiomas soportados | no disponible |
| Licencia | no disponible (se remite al archivo `LICENSE` incluido y a la model card upstream; los autores originales retienen todos los derechos) |
| Formato de pesos | safetensors (5 shards: `model.safetensors`, `adaptive_fusion_fp16.safetensors`, `dense_boundary_fp16.safetensors`, `start_local_head.safetensors`, `end_local_head.safetensors`); runtime MLX |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura hibrida de transcripcion y alineacion forzada: un backbone de tipo speech-language model combinado con cabeceras locales de prediccion de inicio y fin, un modulo de frontera densa y un bloque de fusion adaptativa. Esta combinacion, segun la descripcion del autor, cubre percepcion, marcas temporales CTC, cabeceras locales, frontera densa y fusion adaptativa. El checkpoint se distribuye en cinco shards de safetensors, con la practica totalidad de los tensores en FP16 (`F16`=973) y dos tensores de metadatos sin cuantizar (`I64`=1, `U8`=1).

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF, DPO u otro ajuste por preferencias. La model card advierte de que `config.json` declara `dtype: bfloat16` y `torch_dtype: bfloat16` como metadatos heredados del modelo upstream, mientras que el almacenamiento real de los tensores es FP16, dato verificado en las cabeceras de los safetensors. La conversion a MLX esta pensada para ejecucion en macOS sobre Apple Silicon mediante MLX y Metal.

## Capacidades

- Alineacion forzada de audio y transcripcion: asignacion de marcas temporales de inicio y fin a palabras o segmentos a partir de audio y su texto correspondiente.
- Prediccion de fronteras: cabeceras locales de inicio y fin mas un modulo de frontera densa para refinar los limites temporales.
- Fusion adaptativa de las distintas salidas del modelo para consolidar las marcas temporales.
- Soporte de marcas temporales de tipo CTC, segun la descripcion del autor.
- Integracion en pipelines de doblaje y subtitulado dentro de la plataforma NOESIS.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling, function calling y uso como agente: no disponible.
- Modo de razonamiento o vision: no disponible.

## Casos de uso

- Sincronizacion de doblaje: dado un audio locutado y su transcripcion, el modelo genera las marcas de inicio y fin de cada palabra para ajustar el ritmo del doblaje a la duracion original del plano.
- Generacion de subtitulos SRT/VTT: alineacion forzada de la transcripcion con el audio para producir subtitulos con tiempos precisos por segmento.
- Control de calidad de locucion: comparar las marcas temporales predichas con las de referencia para detectar palabras omitidas, anadidas o mal pronunciadas en una grabacion.
- Edicion de audio basada en texto: localizar en la pista de audio el instante exacto de una palabra concreta para cortes, sustituciones o inserciones.
- Segmentacion de corpus para entrenamiento ASR: generar etiquetas temporales de alta precision sobre audios largos para construir datasets de reconocimiento de voz.
- Postproduccion en macOS local: ejecutar el pipeline completo de alineacion en un Mac con Apple Silicon (M1 Max y superiores) sin depender de GPU dedicada ni de servicios en la nube, gracias al runtime MLX y Metal.
- Analisis de entrevistas y podcasts: indexar contenido hablado con marcas temporales por palabra para busqueda y navegacion dentro del audio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/unified memory estimada: con 784,5 millones de parametros en FP16, los pesos ocupan aproximadamente 1,57 GB; sumando activaciones y buffers de inferencia, el consumo realista se situa en torno a 2-3 GB de memoria unificada.
- GPU recomendadas: Apple Silicon (M1 Max y otras series M) mediante MLX y Metal, que es el objetivo declarado de esta conversion.
- Compatibilidad con GPU consumer: si, en equipos Apple Silicon con al menos 8 GB de memoria unificada; no esta pensada para GPU NVIDIA en este formato (seria necesario el checkpoint upstream o una conversion a otro runtime).
- Opciones de despliegue: `mlx_lm`, `mlx_audio` o el loader MLX local correspondiente a arquitecturas de speech/TTS/aligner. No se requiere GGUF ni una segunda copia del modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nemotron3.5-ForcedAligner-Ultra2-fp16 (este) | 784,5 M | no disponible | Alineacion forzada de audio | no disponible | Hugging Face, formato MLX FP16 |
| Nemotron-3.5-ForcedAligner-Ultra-V2 (upstream) | no disponible | no disponible | Alineacion forzada de audio | no disponible | Hugging Face |
| Otros alineadores forzados (p. ej. basados en CTC o en modelos acusticos) | no disponible | no disponible | Alineacion forzada de audio | no disponible | no disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Conversion no oficial: es una conversion independiente de AMAImediacom, no una publicacion de los autores originales; los derechos sobre los pesos y la arquitectura originales pertenecen a los autores upstream.
- Licencia no disponible: no se especifica una licencia concreta en la informacion proporcionada, por lo que el uso comercial requiere revisar el archivo `LICENSE` incluido y la model card upstream.
- Metadatos incoherentes: `config.json` declara `bfloat16` mientras que los tensores estan en FP16; conviene verificar la carga en el runtime antes de desplegar.
- Alcance limitado a la tarea: el modelo esta disenado para alineacion forzada y transcripcion con marcas temporales; no se documentan capacidades de generacion libre, razonamiento, codigo ni tool calling.
- Idiomas y contexto: no se documentan idiomas soportados ni longitud de contexto, lo que impide garantizar su comportamiento en audios largos o en idiomas distintos de los usados en el entrenamiento original.
- Riesgo de alucinacion y precision temporal: no hay benchmarks publicados que cuantifiquen el error de alineacion (por ejemplo, desviacion media en milisegundos), por lo que en produccion conviene validar con un conjunto propio.
- Dependencia de plataforma: el formato MLX limita su ejecucion a macOS con Apple Silicon; para otros entornos es necesario recurrir al checkpoint upstream o a otra conversion.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia publica de uso ni de validacion por parte de la comunidad.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/AMAImediacom/Nemotron3.5-ForcedAligner-Ultra2-fp16
- Repositorio upstream: https://huggingface.co/17slever17/Nemotron-3.5-ForcedAligner-Ultra-V2
- Organizacion: https://www.amaimedia.com
- X (Twitter): https://x.com/AMAImediacom
- LinkedIn: https://www.linkedin.com/in/ilia-bolotnikov
- Telegram: https://t.me/AMAImediacom
