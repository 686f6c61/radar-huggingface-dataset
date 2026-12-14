# alphaedge-ai/whisper-tiny-bre-16384

## Resumen

Whisper-tiny-bre-16384 es una variante podada del modelo de reconocimiento automatico del habla openai/whisper-tiny, especializada en el idioma breton. Lo publica el usuario alphaedge-ai y se construye aplicando la tecnica de trimming (reduccion del vocabulario) descrita por Loick Bourdois y colaboradores en el blog de Hugging Face. El resultado es un modelo un 36,08 % mas pequeno que el original: pasa de 37.760.640 a 24.135.936 parametros, y de un vocabulario de 51.865 a 16.384 tokens (una reduccion del 68,41 %).

El modelo conserva la arquitectura encoder-decoder transformer de Whisper, entrenada originalmente por OpenAI sobre 680.000 horas de audio debilmente supervisado, pero con el vocabulario recortado a los tokens mas frecuentes del breton. Esto reduce el peso en disco y la memoria necesaria para inferencia, manteniendo un rendimiento esperado similar al original para ese idioma concreto, a costa de degradar el rendimiento en otras lenguas cuyos tokens se han eliminado.

Es relevante para quienes despliegan ASR en entornos con recursos limitados (CPU, dispositivos embebidos, microcontroladores) y necesitan transcripcion en breton sin cargar el vocabulario multilingue completo. La licencia Apache 2.0 permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper) |
| Parametros totales | 24.135.936 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 30 segundos de audio (ventana fija de Whisper) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; se puede cuantizar a int8/fp16 con herramientas estandar) |
| Idiomas soportados | Breton (br) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es la de Whisper-tiny: un encoder transformer que procesa espectrogramas Mel de 80 canales a 16 kHz y un decoder autorregresivo que genera tokens de texto. El modelo original se entreno con supervision debil sobre 680.000 horas de audio multilingue y multitarea (transcripcion, traduccion, deteccion de idioma, VAD). Esta variante no se reentrena: se poda el vocabulario del tokenizer y se recortan las matrices de embedding y de proyeccion de salida para conservar unicamente los 16.384 tokens mas relevantes para el breton.

La seleccion de tokens se hizo minando 54.409 textos del dataset lbourdois/fineweb-2-trimming, un corpus de texto en breton. El proceso de trimming elimina del vocabulario los tokens con baja frecuencia en ese corpus, reduciendo las matrices de embedding del decoder y la capa de salida. No hay informacion sobre fine-tuning adicional ni sobre RLHF/DPO en la model card; se trata de un podado puro del modelo base.

## Capacidades

- Reconocimiento automatico del habla (ASR) en breton, con salida de transcripcion en texto.
- Deteccion de actividad de voz y segmentacion implicita mediante el tokenizer de Whisper.
- Transcripcion de audio de hasta 30 segundos por ventana; para audios mas largos se requiere chunking con solapamiento.
- Soporte de `generate_kwargs` para forzar idioma (`language="breton"`) y tarea (`task="transcribe"`).
- No soporta traduccion a otros idiomas de forma fiable, ya que los tokens de otros idiomas se han eliminado del vocabulario.
- No soporta tool calling, function calling ni razonamiento multi-paso: es un modelo puramente ASR.
- Capacidades multilingues limitadas al breton; el rendimiento en otras lenguas se degrada por la poda del vocabulario.

## Casos de uso

- Transcripcion de archivos de audio en breton en aplicaciones de subtitulado: el modelo procesa ventanas de 30 segundos y genera texto alineado, adecuado para generar subtitulos SRT con un pipeline de chunking.
- Asistentes de voz para lenguas minoritarias: integracion en interfaces de voz para hablantes de breton donde no existen modelos ASR comerciales, aprovechando el bajo peso (24 M de parametros) para despliegue en CPU.
- Archivado y digitalizacion de patrimonio oral: transcripcion de grabaciones de entrevistas, radio o tradicion oral en breton para su indexacion y busqueda textual.
- Despliegue en dispositivos embebidos o edge: el modelo cabe en menos de 100 MB en fp32 y puede ejecutarse en Raspberry Pi o moviles mediante ONNX Runtime u optimizaciones similares.
- Preprocesamiento en pipelines de NLP para breton: convertir audio a texto antes de aplicar analisis de sentimiento, resumen o traduccion con otros modelos.
- Investigacion en ASR de bajos recursos: servir como baseline podado para comparar tecnicas de trimming frente a modelos completos en lenguas con pocos datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas WER, MMLU, HumanEval ni comparaciones cuantitativas con el modelo base; solo indica que el modelo podado "deberia rendir de forma similar al original" en breton.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 100 MB en fp32 (24 M de parametros x 4 bytes), aproximadamente 50 MB en fp16 e inferior a 30 MB en int8.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; funciona en GTX 1050, RTX 3050, RTX 4090, A100 o H100 sin aprovechar su capacidad.
- Cabe en GPU consumer y en CPU: es viable en Raspberry Pi 4/5, moviles y navegadores mediante transformers.js u ONNX.
- Opciones de despliegue: transformers (pipeline `automatic-speech-recognition`), vLLM no aplica (no es LLM generativo), llama.cpp no aplica, TGI no soporta ASR de forma nativa; alternativas: ONNX Runtime, CTranslate2 (faster-whisper), Whisper.cpp.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano, se espera inferencia en tiempo real o superior en CPU moderna.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto audio | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| whisper-tiny-bre-16384 | 24,1 M | 30 s | Breton | Apache 2.0 | Hugging Face |
| openai/whisper-tiny | 37,8 M | 30 s | Multilingue (99 idiomas) | Apache 2.0 | Hugging Face |
| openai/whisper-base | 74,4 M | 30 s | Multilingue | Apache 2.0 | Hugging Face |
| whisper-tiny-bre-32768 (mismo autor) | no disponible | 30 s | Breton | Apache 2.0 | Hugging Face |

Frente a whisper-tiny, esta variante reduce un 36 % los parametros y un 68 % el vocabulario, a cambio de perder cobertura multilingue. Frente a whisper-base, es menos preciso en general pero mucho mas ligero. La variante de 32.768 tokens del mismo autor ofrece un vocabulario mayor (posiblemente mejor cobertura) a costa de mas parametros.

## Limitaciones y advertencias

- Rendimiento degradado en idiomas distintos del breton: los tokens de otras lenguas se han eliminado del vocabulario, por lo que la transcripcion multilingue no es fiable.
- Riesgo de alucinacion: como todos los modelos Whisper, puede generar texto plausible en silencios o audio ruidoso; se recomienda aplicar deteccion de VAD y filtros de repeticion.
- Sesgos: hereda los sesgos del corpus de entrenamiento original de Whisper (680.000 horas de audio debilmente supervisado), incluyendo posibles sesgos de genero, acento y registro.
- Limitacion de contexto: ventana fija de 30 segundos; audios mas largos requieren segmentacion manual con solapamiento para evitar cortes.
- Licencia Apache 2.0: permite uso comercial, modificacion y redistribucion, pero se debe conservar el aviso de licencia y la atribucion a OpenAI y al autor del podado.
- El modelo no ha sido validado con benchmarks publicos en la informacion disponible; su calidad real en produccion debe medirse con un conjunto de evaluacion propio en breton.
- La model card incluye un ejemplo de codigo que referencia el modelo `whisper-tiny-bre-32768` en lugar de `whisper-tiny-bre-16384`; conviene corregir la ruta al usarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/whisper-tiny-bre-16384
- Modelo base: https://huggingface.co/openai/whisper-tiny
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper de Whisper: https://arxiv.org/abs/2212.04356
