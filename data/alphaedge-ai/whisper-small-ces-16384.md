# alphaedge-ai/whisper-small-ces-16384

## Resumen

`whisper-small-ces-16384` es una version recortada (trimmed) de `openai/whisper-small`, desarrollada por alphaedge-ai, especializada en reconocimiento automatico del habla (ASR) en checo. El modelo reduce el vocabulario original de Whisper de 51.865 a 16.384 tokens mediante la tecnica de trimming, lo que elimina los tokens poco frecuentes en checo y reduce el numero total de parametros en un 11,27% (de 241,7 M a 214,5 M).

El objetivo es ofrecer una alternativa mas ligera en memoria y almacenamiento para transcripcion en checo, manteniendo un rendimiento similar al modelo original de OpenAI. El repositorio ocupa 0,4 GB en formato safetensors y esta pensado para integrarse en pipelines de `transformers` con la tarea `automatic-speech-recognition`.

Es relevante porque demuestra una via practica de optimizacion de modelos ASR para idiomas concretos sin reentrenar desde cero, reduciendo la huella de memoria en produccion. La contrapartida es que el modelo pierde capacidad multilingue: los tokens eliminados no estan disponibles para otros idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (encoder-decoder transformer para speech-to-text) |
| Parametros totales | 214.485.504 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible (Whisper procesa ventanas de audio de 30 segundos) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; el repo no documenta cuantizaciones) |
| Idiomas soportados | Checo (cs) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura encoder-decoder de Whisper, un transformer disenado para transcripcion de audio con ventanas de 30 segundos y muestreo a 16 kHz. No se ha reentrenado el modelo: la modificacion consiste en reducir el vocabulario del tokenizer y de las capas de embedding y proyeccion de salida, eliminando los tokens que no son relevantes para el checo.

El proceso de seleccion de tokens se realizo con 200.000 textos del dataset `lbourdois/fineweb-2-trimming`, que se usaron para identificar que tokens del vocabulario original de 51.865 entradas son prescindibles en checo. El resultado es un vocabulario de 16.384 tokens, una reduccion del 68,41%, y un modelo un 11,27% mas pequeno. No se documenta en la informacion disponible ningun proceso adicional de fine-tuning, RLHF ni DPO tras el recorte.

## Capacidades

- Transcripcion de voz a texto en checo (tarea `transcribe`).
- Traduccion de audio a texto en ingles mediante la tarea `translate` de Whisper (sujeta a la perdida de tokens no checos).
- Procesamiento de audio a 16 kHz en ventanas de hasta 30 segundos por segmento.
- Integracion directa con el pipeline `automatic-speech-recognition` de `transformers`.
- Compatible con endpoints de inferencia (tag `endpoints_compatible`).
- No soporta tool calling, agentes, vision ni audio generativo: es un modelo puramente ASR.
- Capacidad multilingue muy limitada: solo checo de forma fiable.

## Casos de uso

- Transcripcion de reuniones y llamadas en checo: el modelo convierte audio de 16 kHz en texto con un pipeline de `transformers`, adecuado para equipos que necesitan actas automaticas en checo sin depender de servicios en la nube.
- Subtitulado de contenido audiovisual en checo: se segmenta el audio en ventanas de 30 segundos y se transcribe cada una, con una huella de memoria reducida respecto a `whisper-small` completo.
- Atencion al cliente con voz en checo: integrado en un sistema de call center para generar transcripciones de las llamadas y alimentar analitica o busqueda sobre las conversaciones.
- Archivado y busqueda de grabaciones: transcripcion masiva de audio historico en checo para indexar contenido y permitir busqueda por texto.
- Accesibilidad: generacion de subtitulos en tiempo casi real para videos o streams en checo en entornos con recursos limitados.
- Pipelines de datos para entrenamiento: transcripcion de corpus de audio en checo para construir datasets de texto etiquetado, aprovechando el menor tamano del modelo para procesar volumenes grandes.
- Despliegue en edge o contenedores pequenos: el repo de 0,4 GB y los 214 M de parametros permiten ejecutar inferencia en instancias modestas o incluso en CPU con latencia aceptable para lotes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que el modelo recortado "deberia rendir de forma similar al original" en checo, pero no aporta cifras de WER, MMLU ni otros benchmarks.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,9 GB solo para pesos (214 M de parametros), mas overhead de activaciones y buffers de audio.
- VRAM estimada en fp16/bf16: aproximadamente 0,45 GB para pesos, con overhead adicional.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; RTX 3060, RTX 4090, A100 o H100 son mas que suficientes.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna; tambien es viable en CPU para transcripcion por lotes.
- Opciones de despliegue: `transformers` (pipeline `automatic-speech-recognition`), endpoints de Hugging Face (tag `endpoints_compatible`); no se documenta soporte explicito para vLLM, llama.cpp, Ollama ni TGI, ya que es un modelo de audio y no de texto generativo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| alphaedge-ai/whisper-small-ces-16384 | 214,5 M | 16.384 | Checo | Apache 2.0 | Version recortada de whisper-small |
| openai/whisper-small | 241,7 M | 51.865 | Multilingue | Apache 2.0 | Modelo base original |
| openai/whisper-base | 74 M | 51.865 | Multilingue | Apache 2.0 | Mas pequeno pero menos preciso |
| openai/whisper-medium | 769 M | 51.865 | Multilingue | Apache 2.0 | Mayor calidad, mayor coste |

La ventaja del modelo recortado frente a `whisper-small` es un 11,27% menos de parametros y un vocabulario un 68,41% menor, con la contrapartida de perder cobertura multilingue. Frente a `whisper-base` es mas preciso pero mas grande. No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo solo esta optimizado para checo; los tokens eliminados del vocabulario degradan el rendimiento en otros idiomas.
- No hay benchmarks publicados que confirmen la equivalencia de rendimiento con `whisper-small` en checo.
- Riesgo de alucinacion inherente a los modelos Whisper en segmentos de audio con ruido o silencio.
- La ventana de procesamiento de Whisper es de 30 segundos por segmento; audios mas largos requieren segmentacion manual.
- Requiere audio muestreado a 16 kHz; no se documenta preprocesado adicional.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin restricciones copyleft, pero conviene revisar las obligaciones de la licencia en produccion.
- El modelo tiene muy pocas descargas (25) y ningun like, por lo que no hay validacion comunitaria extensa.
- No se documentan cuantizaciones oficiales; el despliegue en entornos con poca memoria requiere cuantizar por cuenta propia.

## Enlaces

- Hugging Face: https://huggingface.co/alphaedge-ai/whisper-small-ces-16384
- Modelo base: https://huggingface.co/openai/whisper-small
- Dataset de mineria: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper de Whisper: https://arxiv.org/abs/2212.04356
