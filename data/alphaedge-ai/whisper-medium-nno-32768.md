# alphaedge-ai/whisper-medium-nno-32768

## Resumen

`alphaedge-ai/whisper-medium-nno-32768` es una version podada (trimmed) del modelo de reconocimiento automatico del habla `openai/whisper-medium`, especializada en noruego nynorsk (`nn`). El autor, alphaedge-ai, aplica la tecnica de trimming de vocabulario para reducir el tokenizador de 51.865 a 32.768 tokens, lo que recorta un 36,82% del vocabulario y un 2,56% del total de parametros (de 763.857.920 a 744.302.592). El resultado es un checkpoint mas ligero en memoria con un rendimiento que el autor declara equivalente al original para el idioma objetivo.

El modelo conserva la arquitectura encoder-decoder transformer de Whisper (modelo base `openai/whisper-medium`) y se distribuye en formato safetensors bajo licencia Apache 2.0, con pipeline `automatic-speech-recognition` y compatibilidad con la libreria `transformers`. La reduccion de vocabulario se calculo a partir de 200.000 textos del dataset `lbourdois/fineweb-2-trimming`.

Es relevante para despliegues de ASR en noruego nynorsk con restricciones de memoria, ya que permite servir un modelo de tamano medio con una huella menor y sin cambiar la interfaz de inferencia de Whisper. La contrapartida es una degradacion esperada en el resto de idiomas, al haberse eliminado tokens poco frecuentes en nynorsk.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder transformer (Whisper) |
| Parametros totales | 744.302.592 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (Whisper opera sobre ventanas de audio de 30 s) |
| Tipos de cuantizacion | no disponible (checkpoint en safetensors; compatible con cuantizacion posterior via transformers) |
| Idiomas soportados | noruego nynorsk (`nn`); el autor advierte de que puede no funcionar bien en otros idiomas |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de `openai/whisper-medium`: un transformer encoder-decoder con encoder de audio y decoder autoregresivo, disenado para transcripcion y traduccion de voz. No se ha reentrenado desde cero: la modificacion consiste en una reduccion de vocabulario mediante la tecnica de trimming, que elimina del tokenizador los tokens poco relevantes para el idioma objetivo. El vocabulario pasa de 51.865 a 32.768 tokens, lo que reduce el tamano del embedding y de la proyeccion de salida del decoder.

La seleccion de tokens se realizo minando 200.000 textos del dataset `lbourdois/fineweb-2-trimming`. No se dispone de informacion sobre datos de audio adicionales, fases de ajuste fino, RLHF/DPO ni innovaciones tecnicas adicionales mas alla del propio trimming. El checkpoint base es el modelo quantized de `openai/whisper-medium` segun los metadatos del Hub.

## Capacidades

- Reconocimiento automatico del habla (ASR) en noruego nynorsk, con tarea `transcribe`.
- Transcripcion de audio muestreado a 16 kHz, tal como exige el feature extractor de Whisper.
- Soporte de la tarea `translate` heredada de Whisper (no validada especificamente para este checkpoint podado).
- Integracion con el pipeline `automatic-speech-recognition` de `transformers` mediante `AutoModelForSpeechSeq2Seq` y `AutoProcessor`.
- Compatible con endpoints de inferencia (`endpoints_compatible` en los tags del Hub).
- No se documentan capacidades de tool calling, agentes, vision ni audio mas alla de la transcripcion estandar de Whisper.
- No se documenta modo de razonamiento ni etiquetas think.

## Casos de uso

- Transcripcion de reuniones y actas en noruego nynorsk: el modelo puede procesar audio de 30 s por ventana con el pipeline estandar de Whisper, adecuado para generar transcripciones de reuniones administrativas o institucionales donde se usa nynorsk.
- Subtitulado de contenido audiovisual en nynorsk: integrable en un pipeline de postproduccion que alimente audio a 16 kHz y genere subtitulos con marcas temporales mediante `return_timestamps`.
- Servicio de ASR en produccion con memoria limitada: al reducir el vocabulario un 36,82% y los parametros un 2,56%, el checkpoint ocupa menos memoria que `openai/whisper-medium` original, lo que facilita su despliegue en infraestructura con GPU de gama media.
- Atencion ciudadana o servicios publicos en Noruega: transcripcion de llamadas o mensajes de voz en nynorsk para su posterior indexacion o busqueda, aprovechando la compatibilidad con endpoints de inferencia.
- Generacion de corpus textual a partir de archivos de audio en nynorsk: util para proyectos de investigacion linguistica o para construir datasets de texto a partir de grabaciones.
- Pipeline de accesibilidad: conversion de audio a texto para personas con discapacidad auditiva en contenidos especificamente en nynorsk, donde los modelos multilingues genericos pueden tener un rendimiento inferior en esta variante.
- Prototipado rapido con `transformers`: el ejemplo de la model card permite cargar el modelo con `AutoProcessor` y `pipeline` en pocas lineas, adecuado para validar casos de uso antes de escalar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 3 GB para los 744 millones de parametros, mas overhead de activaciones y feature extractor.
- VRAM estimada en fp16/bf16: aproximadamente 1,5 GB de pesos, con margen para activaciones.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp16; A100, H100 o RTX 4090 son sobradas para este tamano. Cabe en GPUs consumer como RTX 3060, RTX 4060 o superiores.
- Despliegue: compatible con `transformers` (pipeline `automatic-speech-recognition`), y por herencia de Whisper con `faster-whisper` o `whisper.cpp` si se convierte a los formatos correspondientes (no verificado para este checkpoint podado). No se documenta soporte nativo en vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `alphaedge-ai/whisper-medium-nno-32768` | 744.302.592 | 32.768 | `nn` | apache-2.0 | Hugging Face |
| `openai/whisper-medium` | 763.857.920 | 51.865 | multilingue | apache-2.0 | Hugging Face |
| `openai/whisper-small` | no disponible en la informacion | no disponible | multilingue | apache-2.0 | Hugging Face |

Frente a `openai/whisper-medium`, este checkpoint reduce parametros un 2,56% y vocabulario un 36,82%, a cambio de perder cobertura multilingue. Frente a `openai/whisper-small`, el modelo podado mantiene la capacidad del tamano medium para nynorsk, aunque no hay benchmarks publicados que lo confirmen.

## Limitaciones y advertencias

- El autor advierte explicitamente de que el modelo puede no funcionar bien en otros idiomas distintos del noruego nynorsk, al haberse eliminado tokens del vocabulario.
- No hay benchmarks publicados que validen el rendimiento en nynorsk frente al modelo original; la afirmacion de rendimiento similar es del autor.
- Riesgo de alucinacion inherente a Whisper en segmentos de silencio o audio de baja calidad, no mitigado especificamente en este checkpoint.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base `openai/whisper-medium`.
- El checkpoint se basa en la version quantized del modelo base segun los metadatos del Hub, lo que puede introducir diferencias respecto al original en fp32.
- El repo tiene 26 descargas y 0 likes en el momento de la consulta, por lo que la validacion comunitaria es practicamente inexistente.
- No se documenta soporte para audio distinto de 16 kHz ni para tareas distintas de transcripcion y traduccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/whisper-medium-nno-32768
- Modelo base: https://huggingface.co/openai/whisper-medium
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper de Whisper: https://arxiv.org/abs/2212.04356
