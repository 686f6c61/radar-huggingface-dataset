# alphaedge-ai/whisper-large-v3-turbo-urd-32768

## Resumen

`whisper-large-v3-turbo-urd-32768` es una version podada (trimmed) del modelo de reconocimiento automatico del habla `openai/whisper-large-v3-turbo`, publicada por alphaedge-ai y optimizada especificamente para el idioma urdu. La poda se ha realizado mediante reduccion del vocabulario del tokenizador, pasando de 51.865 a 32.768 tokens (una reduccion del 36,82%), lo que reduce el numero total de parametros del modelo en un 3,02% y disminuye su huella de memoria.

El modelo conserva la arquitectura encoder-decoder transformer de Whisper y el pipeline `automatic-speech-recognition` de la libreria `transformers`. Su utilidad principal es ofrecer una alternativa mas ligera para transcripcion de audio en urdu, manteniendo un rendimiento esperado similar al modelo original en ese idioma, a costa de perder cobertura en otros idiomas cuyos tokens fueron eliminados del vocabulario.

Es relevante porque demuestra una tecnica de compresion sencilla y reproducible (trimming de vocabulario) aplicada a un modelo multimodal de voz, reduciendo el tamano del checkpoint de 808,9 M a 784,4 M de parametros sin reentrenar la red, lo que facilita el despliegue en entornos con recursos limitados para un idioma de bajos recursos como el urdu.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (encoder-decoder transformer) |
| Parametros totales | 784.432.640 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s propia de Whisper) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ur (urdu) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de `openai/whisper-large-v3-turbo`, un transformer encoder-decoder disenado para reconocimiento automatico del habla, con un encoder que procesa espectrogramas log-mel de 30 segundos y un decoder autoregresivo que genera tokens de texto. La innovacion respecto al original es la aplicacion de la tecnica de trimming: se redujo el vocabulario del tokenizador de 51.865 a 32.768 tokens eliminando los tokens poco frecuentes o irrelevantes para el urdu, lo que reduce el tamano de la matriz de embeddings y de la capa de salida del decoder.

La seleccion de tokens se realizo mediante mineria sobre 119.354 textos del dataset `lbourdois/fineweb-2-trimming`. No se ha realizado reentrenamiento adicional del modelo base; la poda es estructural sobre el vocabulario y los pesos asociados. No se dispone de informacion sobre el numero de tokens de entrenamiento original de Whisper large-v3-turbo ni sobre el uso de RLHF o DPO en el modelo base en la informacion proporcionada.

## Capacidades

- Transcripcion de audio a texto (automatic speech recognition) en urdu.
- Procesamiento de audio muestreado a 16 kHz, con ventana de 30 segundos por segmento (caracteristica estandar de Whisper).
- Generacion de texto autoregresiva condicionada por el audio de entrada.
- Compatible con el pipeline `automatic-speech-recognition` de `transformers` y con endpoints compatibles segun los tags del Hub.
- No se documentan capacidades de traduccion, tool calling, agentes, vision ni audio adicionales en la informacion disponible.
- El soporte multilingue esta limitado al urdu por construccion, ya que los tokens de otros idiomas fueron eliminados del vocabulario.

## Casos de uso

- Transcripcion de reuniones y llamadas en urdu: el modelo convierte audio de 16 kHz en texto para actas o subtitulos, aprovechando la ventana de 30 s de Whisper y su menor huella de memoria frente al original.
- Subtitulado automatico de contenido audiovisual en urdu: integrable en pipelines de postproduccion para generar subtitulos en formato SRT a partir de pistas de audio.
- Atencion al cliente en centros de contacto de habla urdu: transcripcion de llamadas para analitica, control de calidad y busqueda en grabaciones.
- Sistemas de accesibilidad para personas con discapacidad auditiva: conversion en tiempo casi real de discursos o clases en urdu a texto en pantalla.
- Archivo y digitalizacion de grabaciones historicas en urdu: transcripcion por lotes de material radiofonico o entrevistas almacenadas.
- Investigacion en procesamiento del habla para idiomas de bajos recursos: uso como punto de partida ligero para experimentos de ASR en urdu con menor coste de memoria.
- Integracion en aplicaciones moviles o edge: al reducir el vocabulario y los parametros, el modelo es mas facil de cuantizar y desplegar en dispositivos con recursos limitados para dictado en urdu.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta estadisticas de tamano (vocabulario 32.768 frente a 51.865 tokens; 784.432.640 frente a 808.878.080 parametros) y afirma que el modelo podado "deberia rendir de forma similar al original" en urdu, sin cifras de WER u otras metricas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 784,4 M de parametros en fp32 el checkpoint ronda los 3,1 GB, y en fp16/bf16 aproximadamente 1,6 GB (coincide con el tamano del repo de 1,6 GB).
- GPU recomendadas: no especificadas en la informacion; por tamano, cabe en GPUs consumer de gama media-alta (por ejemplo, RTX 3060 12 GB o superiores) y en GPUs de datacenter como A100 o H100.
- Cabe en GPU consumer: si, previsiblemente en cualquier GPU con 4 GB o mas de VRAM en fp16, aunque no se aportan mediciones.
- Opciones de despliegue: `transformers` (pipeline `automatic-speech-recognition`), endpoints compatibles segun tags del Hub; no se documentan vLLM, llama.cpp, Ollama ni TGI para este modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Contexto audio | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| whisper-large-v3-turbo-urd-32768 | 784.432.640 | 32.768 tokens | 30 s | ur | apache-2.0 | Hugging Face (alphaedge-ai) |
| openai/whisper-large-v3-turbo | 808.878.080 | 51.865 tokens | 30 s | multilingue | apache-2.0 | Hugging Face (openai) |
| whisper-large-v3 | no disponible en la informacion | no disponible | 30 s | multilingue | apache-2.0 | Hugging Face (openai) |

El modelo podado reduce un 3,02% los parametros y un 36,82% el vocabulario respecto a `openai/whisper-large-v3-turbo`, a cambio de restringir su uso al urdu. No se dispone de datos de rendimiento comparativo (WER) en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta especializado exclusivamente en urdu; la model card advierte de que puede no funcionar bien en otros idiomas porque los tokens no usados en urdu fueron eliminados del vocabulario.
- No hay resultados de benchmarks publicados que confirmen el rendimiento real frente al modelo original; la afirmacion de rendimiento similar es una expectativa del autor.
- Riesgo de alucinacion y errores de transcripcion propio de los modelos Whisper, especialmente en audio ruidoso o con acentos no representados.
- La licencia apache-2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base `openai/whisper-large-v3-turbo` y del dataset de mineria.
- El proceso de trimming no reentrena el modelo; los pesos de las filas eliminadas del vocabulario se descartan, lo que puede degradar ligeramente la calidad en casos limite.
- No se documentan tipos de cuantizacion ni formatos alternativos (GGUF) en la informacion disponible, lo que limita opciones de despliegue en herramientas como llama.cpp u Ollama.
- El modelo tiene muy pocas descargas (21) y 0 likes en el momento de la consulta, por lo que su validacion comunitaria es limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/whisper-large-v3-turbo-urd-32768
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Dataset de mineria: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Paper de Whisper: https://arxiv.org/abs/2212.04356
