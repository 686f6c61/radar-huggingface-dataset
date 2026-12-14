# alphaedge-ai/whisper-medium-por-16384

## Resumen

`whisper-medium-por-16384` es una variante podada del modelo de reconocimiento automatico del habla `openai/whisper-medium`, publicada por el usuario `alphaedge-ai`. Se ha obtenido mediante la tecnica de *trimming* de vocabulario, que reduce el tokenizador de 51.865 a 16.384 tokens (una reduccion del 68,41%) conservando solo los tokens relevantes para el portugues. El resultado es un modelo un 4,76% mas pequeno (727.525.376 parametros frente a 763.857.920) pero con una huella de memoria notablemente inferior, especialmente en la capa de embeddings y en la matriz de proyeccion de salida.

El modelo mantiene la arquitectura encoder-decoder Transformer de Whisper original y esta pensado para transcripcion de audio en portugues. Es relevante porque demuestra una via practica de compresion de modelos ASR sin reentrenamiento completo: el vocabulario se mina a partir de 200.000 textos del dataset `lbourdois/fineweb-2-trimming` y se descartan los tokens poco frecuentes en el idioma objetivo. El precio a pagar es que el modelo deja de ser multilingue y solo es fiable en portugues.

La ficha se basa exclusivamente en los metadatos y la model card publicados en Hugging Face; no se han encontrado resultados de benchmarks ni datos de entrenamiento adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (encoder-decoder Transformer) |
| Parametros totales | 727.525.376 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s en Whisper) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el modelo base esta marcado como `base_model:quantized`) |
| Idiomas soportados | portugues (`pt`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 1,5 GB |
| Vocabulario | 16.384 tokens (original: 51.865) |
| Modelo base | openai/whisper-medium |
| Pipeline | automatic-speech-recognition |
| Biblioteca | transformers |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Whisper: un encoder que procesa espectrogramas log-Mel de 80 canales en ventanas de 30 segundos y un decoder autoregresivo que genera tokens de texto. El cambio respecto al original es exclusivamente en el vocabulario: se ha aplicado la tecnica de *trimming* descrita en el blog de Hugging Face "Introduction to Trimming", que consiste en identificar los tokens mas frecuentes del idioma objetivo a partir de un corpus de mineria (200.000 textos del dataset `lbourdois/fineweb-2-trimming`) y eliminar del tokenizador y de las matrices de embeddings y de proyeccion de salida todos los demas.

No se ha realizado ningun reentrenamiento adicional documentado: el modelo es una poda estructural de los pesos de `openai/whisper-medium`. La reduccion de parametros (4,76%) es modesta en terminos relativos porque la mayor parte de los parametros de Whisper medium reside en las capas del encoder y del decoder, no en el vocabulario; sin embargo, la reduccion del vocabulario si alivia la memoria asociada al tokenizador y a la matriz de salida.

No se dispone de informacion sobre datos de entrenamiento originales de Whisper (el paper de Radford et al., 2022, describe 680.000 horas de audio debilmente supervisado), ni sobre procesos de RLHF o DPO, que Whisper no utiliza.

## Capacidades

- Reconocimiento automatico del habla (ASR) en portugues, con transcripcion de audio a texto.
- Traduccion de audio en portugues a texto en portugues (tarea `transcribe`); la tarea `translate` a ingles puede degradarse por la poda del vocabulario.
- Procesamiento de audio en ventanas de 30 segundos con resampleo obligatorio a 16 kHz.
- No soporta tool calling, function calling ni razonamiento multi-paso (es un modelo ASR, no un LLM generativo).
- No soporta vision, audio understanding ni modo de razonamiento explicito.
- Capacidad multilingue limitada al portugues: el autor advierte explicitamente de que el modelo puede no funcionar bien en otros idiomas porque se eliminaron tokens no frecuentes en el idioma seleccionado.

## Casos de uso

- Transcripcion de reuniones y llamadas en portugues: el modelo puede procesar audio de 30 segundos por ventana y encadenarse para grabaciones largas; su menor huella de memoria permite desplegarlo en servidores modestos.
- Subtitulado automatico de video en portugues: integrado en un pipeline que extrae audio, resamplea a 16 kHz y pasa las ventanas por el modelo para generar subtitulos con marcas temporales.
- Atencion al cliente por voz en portugues: transcripcion en tiempo casi real de llamadas entrantes para alimentar un sistema de analisis o de enrutamiento, aprovechando que el modelo solo necesita cargar el vocabulario portugues.
- Actas y notas de voz en aplicaciones moviles o de escritorio: el modelo cabe en GPUs de consumo y puede ejecutarse en local para transcribir notas de voz sin enviar audio a la nube.
- Archivado y busqueda de contenido audiovisual en portugues: transcripcion masiva de un archivo de audio para indexar y hacer busqueda por texto, con un coste de memoria inferior al de Whisper medium completo.
- Accesibilidad para personas con discapacidad auditiva: generacion de subtitulos en directo en portugues para eventos o clases, con despliegue en una unica GPU.
- Evaluacion de calidad de audio o de locucion en portugues: transcripcion de muestras para comparar con transcripciones de referencia en procesos de control de calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de WER (word error rate) ni comparaciones cuantitativas con el modelo original o con otras variantes.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 2,9 GB solo para pesos (727,5 M parametros x 4 bytes), mas activaciones y buffers de audio; en la practica, entre 3 y 4 GB.
- VRAM estimada en fp16/bf16: aproximadamente 1,5 GB para pesos, mas activaciones; en torno a 2 GB en total.
- VRAM estimada en int8: aproximadamente 0,7-0,8 GB para pesos; en torno a 1-1,5 GB en total.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp32, como RTX 3060, RTX 4060 o superiores; A100, H100 o L40S para despliegues de alto throughput.
- Cabe en GPU de consumo: si, en RTX 3060, RTX 4060, RTX 4070, RTX 4090 y GPUs integradas con al menos 4 GB de memoria compartida.
- Opciones de despliegue: transformers (pipeline `automatic-speech-recognition`), vLLM no aplica (no es un LLM), llama.cpp no aplica (no es un modelo GGUF), TGI no aplica; se puede servir con FastAPI o con el pipeline de transformers en un contenedor.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Idiomas | Licencia | Contexto de audio |
|---|---|---|---|---|---|
| alphaedge-ai/whisper-medium-por-16384 | 727,5 M | 16.384 | Portugues | Apache 2.0 | 30 s |
| openai/whisper-medium | 763,9 M | 51.865 | Multilingue (99 idiomas) | Apache 2.0 | 30 s |
| openai/whisper-small | 244 M | 51.865 | Multilingue (99 idiomas) | Apache 2.0 | 30 s |
| openai/whisper-large-v3 | 1.550 M | 51.865 | Multilingue (99 idiomas) | Apache 2.0 | 30 s |

La ventaja de la variante podada frente a `whisper-medium` es una menor huella de memoria y un vocabulario especifico para portugues; la desventaja es la perdida de capacidad multilingue. Frente a `whisper-small`, la variante podada tiene mas parametros pero un vocabulario mucho mas reducido, lo que puede traducirse en menor memoria de embeddings. No se dispone de datos de rendimiento (WER) para comparar objetivamente.

## Limitaciones y advertencias

- El modelo esta especializado en portugues; el autor advierte de que puede degradarse en otros idiomas porque se eliminaron tokens no frecuentes.
- La poda del vocabulario puede afectar a la tarea de traduccion (`translate`) a ingles, ya que algunos tokens de salida en ingles pueden haber sido eliminados.
- No se han publicado benchmarks de WER ni comparaciones con el modelo original, por lo que el impacto real de la poda en la precision no esta cuantificado.
- Riesgo de alucinacion: como cualquier modelo Whisper, puede generar transcripciones plausibles pero incorrectas en audio ruidoso o con acentos no vistos durante el entrenamiento.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base `openai/whisper-medium` tambien es Apache 2.0, por lo que no hay restricciones adicionales conocidas.
- El modelo tiene muy pocas descargas (23) y 0 likes en el momento de la consulta, lo que sugiere que no ha sido ampliamente validado por la comunidad.
- El campo `base_model_relation: quantized` en los metadatos sugiere que la poda se considera una forma de cuantizacion estructural, pero no se detalla el metodo exacto de reindexado de pesos.
- No se dispone de informacion sobre sesgos especificos del modelo podado; los sesgos heredados de Whisper (por ejemplo, en funcion de acentos o variedades del portugues) no estan documentados.

## Enlaces

- Hugging Face: https://huggingface.co/alphaedge-ai/whisper-medium-por-16384
- Modelo base: https://huggingface.co/openai/whisper-medium
- Dataset de mineria: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog "Introduction to Trimming": https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper de Whisper: https://arxiv.org/abs/2212.04356
