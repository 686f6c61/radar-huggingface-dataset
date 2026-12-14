# alphaedge-ai/whisper-tiny-bul-32768

## Resumen

whisper-tiny-bul-32768 es una variante "trimmed" (recortada) de openai/whisper-tiny, el modelo de reconocimiento automatico del habla (ASR) de OpenAI publicado en 2022. Lo desarrolla el usuario alphaedge-ai y esta especializado en bulgaro (codigo ISO `bg`, aunque el identificador del repositorio use "bul"). El modelo no introduce arquitectura nueva: parte de los pesos de Whisper tiny y reduce el vocabulario del tokenizer de 51.865 a 32.768 tokens, eliminando los tokens poco frecuentes en bulgaro segun un minado sobre 200.000 textos del dataset lbourdois/fineweb-2-trimming.

La consecuencia practica es un modelo un 19,42% mas pequeno en parametros (de 37.760.640 a 30.427.392) y con un vocabulario un 36,82% menor, lo que reduce el uso de memoria y el tamano del repositorio (0,1 GB) manteniendo, segun el autor, un rendimiento similar al original en bulgaro. Es relevante para despliegues de transcripcion en entornos con recursos limitados o para servir ASR en borde (edge) donde el modelo original resulta innecesariamente grande.

La arquitectura subyacente es el encoder-decoder transformer de Whisper tiny, con 4 capas de encoder y 4 de decoder, 384 dimensiones ocultas y 6 cabezas de atencion. La licencia es Apache 2.0, lo que permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper tiny), con vocabulario reducido |
| Parametros totales | 30.427.392 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (Whisper procesa ventanas de audio de 30 s; el contexto textual depende del decoder) |
| Tipos de cuantizacion | no disponible en la model card; al ser safetensors puede cuantizarse a int8/fp16 con herramientas estandar |
| Idiomas soportados | bulgaro (bg) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Whisper tiny: un encoder transformer que procesa espectrogramas mel de 80 canales en ventanas de 30 segundos y un decoder autorregresivo que genera tokens de texto. Whisper se entreno originalmente con supervision debil a gran escala (680.000 horas de audio segun el paper de Radford et al., 2022) y no emplea RLHF ni DPO; es un modelo puramente supervisado con decodificacion por beam search o greedy.

La innovacion de esta variante es el "trimming": en lugar de reentrenar, se recorta la matriz de embeddings del tokenizer y las proyecciones de salida para conservar unicamente los 32.768 tokens mas relevantes para bulgaro, seleccionados mediante minado sobre 200.000 textos de fineweb-2. Esto reduce el numero de parametros en 7.333.248 y el vocabulario en 19.097 tokens. El modelo resultante conserva los pesos del resto de la red sin cambios, por lo que el comportamiento en bulgaro deberia aproximarse al original, pero el rendimiento en otros idiomas se degrada porque los tokens especificos de esos idiomas ya no existen en el vocabulario.

## Capacidades

- Transcripcion de voz a texto en bulgaro con marcas de tiempo opcionales (el pipeline de transformers las soporta via `return_timestamps`).
- Reconocimiento de habla en audio de hasta 30 segundos por ventana; para audios mas largos se requiere chunking manual o el pipeline con `chunk_length_s`.
- Traduccion de voz a texto al ingles (tarea `translate` de Whisper), aunque degradada porque el vocabulario recortado elimina tokens ingleses poco frecuentes.
- Deteccion de idioma limitada: el tokenizer recortado solo conserva tokens de bulgaro, por lo que la identificacion multilingue no es fiable.
- No soporta tool calling, function calling ni razonamiento multi-paso: es un modelo puramente ASR.
- No tiene vision ni audio mas alla del ASR; no hay modo "thinking".
- Capacidad multilingue practicamente nula: solo bulgaro de forma fiable.

## Casos de uso

- Transcripcion de reuniones y entrevistas en bulgaro: el modelo procesa ventanas de 30 s y puede encadenarse con chunking para audio largo; su tamano reducido permite ejecutarlo en CPU o GPUs de gama baja.
- Subtitulado automatico de videos en bulgaro: combinado con el pipeline de transformers y `return_timestamps=True` se obtienen marcas temporales para generar ficheros SRT.
- Asistentes de voz en dispositivos embebidos: con 30,4 M de parametros y 0,1 GB de pesos, cabe en Raspberry Pi o moviles con cuantizacion int8.
- Servicio de transcripcion en produccion con vLLM o TGI: el modelo es compatible con endpoints de Hugging Face (`endpoints_compatible`) y puede desplegarse como API REST de bajo coste.
- Preprocesado de datos para pipelines de NLP en bulgaro: transcribir corpus de audio a texto antes de alimentar modelos de lenguaje o buscadores.
- Accesibilidad: generacion de transcripciones en tiempo real para personas con discapacidad auditiva en contextos bulgaroparlantes, con latencia baja gracias al tamano del modelo.
- Investigacion sobre trimming: sirve como caso de estudio para evaluar la perdida de rendimiento al recortar vocabularios en modelos ASR multilingues.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye WER (word error rate) ni comparaciones numericas con el modelo original; solo afirma que "deberia rendir de forma similar" en bulgaro.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en fp32 (30,4 M de parametros x 4 bytes ≈ 122 MB de pesos, mas activaciones y cache); en fp16 ≈ 61 MB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona en T4, RTX 3060, RTX 4090, A100 y H100 sin problema.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna e incluso en CPU (inferencia en CPU viable para audio corto).
- Opciones de despliegue: transformers (pipeline `automatic-speech-recognition`), endpoints de Hugging Face, TGI, y potencialmente llama.cpp/whisper.cpp si se convierte a GGUF (no incluido en el repo).
- Latencia y throughput: no disponible; por el tamano del modelo se espera decodificacion en tiempo real o mas rapida en CPU moderna, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Idiomas | Licencia | Contexto audio |
|---|---|---|---|---|---|
| alphaedge-ai/whisper-tiny-bul-32768 | 30,4 M | 32.768 | bulgaro | Apache 2.0 | 30 s |
| openai/whisper-tiny | 37,8 M | 51.865 | multilingue (99 idiomas) | Apache 2.0 | 30 s |
| openai/whisper-base | 74,0 M | 51.865 | multilingue | Apache 2.0 | 30 s |
| openai/whisper-small | 244 M | 51.865 | multilingue | Apache 2.0 | 30 s |

Frente a whisper-tiny, esta variante es un 19,4% mas pequena y esta especializada en bulgaro, pero pierde cobertura multilingue. Frente a whisper-base y whisper-small, es mucho mas ligera pero con menor precision esperada (no hay WER publicado para comparar). La ventaja principal es el menor footprint de memoria y el menor tamano de repo (0,1 GB frente a ~0,15 GB de tiny original).

## Limitaciones y advertencias

- Solo soporta bulgaro de forma fiable; el resto de idiomas se degrada porque los tokens especificos fueron eliminados del vocabulario.
- La deteccion automatica de idioma no es fiable con el vocabulario recortado.
- Riesgo de alucinacion: como todos los modelos Whisper, puede inventar texto en silencios o audio ruidoso; se recomienda usar `condition_on_prev_tokens=False` y umbrales de no-speech.
- Sesgos conocidos: Whisper se entreno con datos web y puede reproducir sesgos de genero, acento o dialecto; no hay evaluacion especifica para bulgaro en la model card.
- Limitacion de contexto: ventanas de 30 s; audios mas largos requieren chunking, lo que puede introducir errores en las fronteras.
- No hay garantia de rendimiento: el autor afirma "deberia rendir similar" pero no publica WER; conviene validar en el dominio objetivo antes de produccion.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Whisper tiene su propia licencia (MIT para el codigo, Apache 2.0 para los pesos); verificar compatibilidad en despliegues derivados.
- El repositorio tiene muy pocas descargas (27) y 0 likes; no hay validacion comunitaria del rendimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/whisper-tiny-bul-32768
- Modelo base: https://huggingface.co/openai/whisper-tiny
- Paper de Whisper: https://arxiv.org/abs/2212.04356
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
