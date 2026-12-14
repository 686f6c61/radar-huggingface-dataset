# alphaedge-ai/whisper-base-heb-16384

## Resumen

`alphaedge-ai/whisper-base-heb-16384` es una version podada (trimmed) de `openai/whisper-base`, el modelo de reconocimiento automatico del habla (ASR) de OpenAI, especializada en hebreo mediante reduccion del vocabulario. El autor, alphaedge-ai, aplica la tecnica de trimming descrita por Hugging Face para recortar el vocabulario del tokenizador de 51.865 a 16.384 tokens, eliminando los tokens poco relevantes para el hebreo. El resultado es un modelo un 25,02% mas pequeno en parametros (54,4 millones frente a 72,6 millones) y con una huella de memoria considerablemente menor.

El modelo conserva la arquitectura encoder-decoder transformer de Whisper base, con una ventana de contexto de audio fija de 30 segundos y una frecuencia de muestreo de 16 kHz. Su relevancia practica radica en que permite desplegar ASR en hebreo en entornos con recursos limitados (CPU, dispositivos edge, microservicios con poca VRAM) manteniendo un rendimiento cercano al modelo original, a costa de perder cobertura en otros idiomas.

La ficha se basa en los metadatos del Hub y en la model card del autor. No se han publicado resultados de benchmarks propios en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (encoder-decoder transformer, seq2seq de audio a texto) |
| Parametros totales | 54.427.648 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio fija de 30 s en Whisper) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el modelo base admite cuantizacion estandar) |
| Idiomas soportados | he (hebreo); el autor advierte que otros idiomas pueden degradarse |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `openai/whisper-base`, un transformer encoder-decoder entrenado por OpenAI con supervision debil a gran escala para transcripcion y traduccion de voz (paper arXiv:2212.04356). Whisper procesa audio a 16 kHz en ventanas de 30 segundos y genera texto token a token mediante decodificacion autoregresiva.

La innovacion de esta variante es el trimming del vocabulario: se usaron 200.000 textos del dataset `lbourdois/fineweb-2-trimming` para identificar los tokens relevantes para el hebreo y recortar el vocabulario de 51.865 a 16.384 tokens (reduccion del 68,41%). Esto reduce los parametros del modelo en un 25,02% y la huella de memoria asociada a la capa de embeddings y a la cabeza de salida. No se indica en la informacion disponible si hubo reentrenamiento adicional tras el recorte ni si se aplico RLHF o DPO.

## Capacidades

- Reconocimiento automatico del habla (ASR) en hebreo, con transcripcion de audio a texto.
- Salida de texto con puntuacion y mayusculas segun el comportamiento estandar de Whisper.
- Soporte de la tarea `transcribe` (y potencialmente `translate`, aunque no se documenta explicitamente para esta variante).
- Integracion directa con la libreria `transformers` mediante `AutoModelForSpeechSeq2Seq`, `AutoProcessor` y `pipeline`.
- Compatible con endpoints de Hugging Face (`endpoints_compatible` en los tags).
- No se documentan capacidades de tool calling, agentes, vision, audio generativo ni modo de razonamiento extendido.

## Casos de uso

- Transcripcion de reuniones y llamadas en hebreo: el modelo puede procesar audio en ventanas de 30 segundos y generar transcripciones, adecuado para entornos donde no se dispone de GPU de gran capacidad gracias a sus 54,4 millones de parametros.
- Subtitulado automatico de contenido audiovisual en hebreo: integrable en pipelines de postproduccion para generar subtitulos a partir de pistas de audio a 16 kHz.
- Atencion al cliente por voz en hebreo: transcripcion de grabaciones o llamadas para su posterior analisis o indexacion, con una huella de memoria reducida que facilita el despliegue en microservicios.
- Procesamiento en dispositivos edge o CPU: al ser un 25% mas pequeno que whisper-base, es viable en entornos con poca RAM o sin GPU dedicada para tareas de transcripcion por lotes.
- Indexacion y busqueda de archivos de audio en hebreo: transcripcion previa para alimentar motores de busqueda o sistemas de gestion documental.
- Prototipado rapido de aplicaciones ASR en hebreo: su compatibilidad con `transformers` y con endpoints de Hugging Face permite integrarlo en demos y pruebas de concepto con poco codigo.
- Pipelines de investigacion sobre ASR en hebreo: util como punto de partida para experimentos de poda de vocabulario o comparativas de eficiencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica que el modelo "deberia comportarse de forma similar al original" con 16.384 tokens, sin aportar cifras de WER u otras metricas.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 54,4 millones de parametros, la inferencia en precision completa (fp32) requiere aproximadamente 220 MB de pesos; en fp16 alrededor de 110 MB. La memoria total depende del tamano del lote y de la duracion del audio.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es mas que suficiente; tambien funciona en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 1 GB de VRAM, y en CPU con RAM suficiente.
- Opciones de despliegue: `transformers` (pipeline de `automatic-speech-recognition`), endpoints de Hugging Face; no se documentan integraciones especificas con vLLM, llama.cpp, Ollama o TGI, que no son el formato natural para Whisper.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| `alphaedge-ai/whisper-base-heb-16384` | 54,4 M | 16.384 | he | apache-2.0 | Version podada de whisper-base para hebreo |
| `openai/whisper-base` | 72,6 M | 51.865 | multilingue | apache-2.0 | Modelo original sin podar |
| `openai/whisper-small` | 244 M | 51.865 | multilingue | apache-2.0 | Mayor tamano y precision, mas recursos |

No se dispone de datos de rendimiento comparativo (WER) en la informacion proporcionada para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- El recorte de vocabulario elimina tokens poco frecuentes en hebreo; el autor advierte explicitamente que el modelo puede rendir mal en otros idiomas.
- No hay benchmarks publicados que confirmen el rendimiento real en hebreo frente al modelo original; la afirmacion de rendimiento similar es una expectativa del autor, no un dato medido.
- Riesgo de alucinacion y errores de transcripcion inherente a los modelos Whisper, especialmente con audio ruidoso o acentos no representados.
- La ventana de audio de Whisper es de 30 segundos; audios mas largos requieren segmentacion previa.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin restricciones copyleft, pero conviene revisar las condiciones del modelo base y del dataset de mineria.
- El modelo tiene muy pocas descargas (28) y ningun like en el momento de la consulta, lo que sugiere poca validacion por parte de la comunidad.
- No se documentan sesgos especificos, pero hereda los sesgos del modelo base de OpenAI.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/whisper-base-heb-16384
- Modelo base: https://huggingface.co/openai/whisper-base
- Dataset de mineria: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper de Whisper: https://arxiv.org/abs/2212.04356
