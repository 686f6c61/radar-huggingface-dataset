# alphaedge-ai/whisper-large-v3-turbo-haw-16384

## Resumen

`whisper-large-v3-turbo-haw-16384` es una version recortada (trimmed) del modelo de reconocimiento automatico del habla `openai/whisper-large-v3-turbo`, publicada por `alphaedge-ai` y optimizada especificamente para el idioma hawaiano (`haw`). El recorte se ha realizado mediante la tecnica de trimming descrita por Hugging Face, que reduce el vocabulario del tokenizador de 51.865 a 16.384 tokens, eliminando aquellos poco relevantes para el idioma objetivo.

El resultado es un modelo un 5,61% mas pequeno en numero de parametros (763.461.120 frente a 808.878.080 del original) y con una huella de memoria notablemente inferior, manteniendo la misma arquitectura encoder-decoder de Whisper. El modelo se distribuye en formato safetensors bajo licencia Apache 2.0 y es compatible con la libreria `transformers` y con endpoints de inferencia.

Su relevancia radica en que permite desplegar ASR en hawaiano con menos recursos computacionales que el modelo completo, a costa de perder capacidad de transcripcion en otros idiomas cuyos tokens fueron eliminados del vocabulario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (transformer encoder-decoder) |
| Parametros totales | 763.461.120 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s propia de Whisper) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | hawaiano (`haw`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Whisper large-v3-turbo: un encoder-decoder transformer disenado para transcripcion de audio a texto, con entrada de audio muestreada a 16 kHz y ventanas de 30 segundos. No se ha reentrenado desde cero; el proceso de trimming consiste en reducir el vocabulario del tokenizador y eliminar las filas y columnas correspondientes de las matrices de embeddings y de la capa de salida, lo que reduce el numero de parametros sin alterar el resto de la red.

La seleccion del vocabulario se realizo mediante mineria sobre 71.087 textos del dataset `lbourdois/fineweb-2-trimming`, orientados al hawaiano. El vocabulario final de 16.384 tokens representa una reduccion del 68,41% respecto a los 51.865 tokens originales. No se dispone de informacion sobre el proceso de ajuste fino posterior ni sobre datos de entrenamiento adicionales especificos para hawaiano.

## Capacidades

- Reconocimiento automatico del habla (ASR) en hawaiano, con tarea de transcripcion.
- Compatible con el pipeline `automatic-speech-recognition` de `transformers`.
- Soporte de tarea de traduccion (`task: translate`) heredado de Whisper, aunque no validado para este recorte.
- Procesamiento de audio a 16 kHz con ventanas de hasta 30 segundos.
- No dispone de tool calling, capacidades de agente ni modo de razonamiento, al ser un modelo de ASR.
- Capacidad multilingue muy limitada: el recorte del vocabulario degrada el rendimiento en idiomas distintos del hawaiano.

## Casos de uso

- Transcripcion de audio en hawaiano para archivos y patrimonio cultural: el modelo permite convertir grabaciones historicas o entrevistas en hawaiano a texto con un modelo de menor huella de memoria que el original.
- Subtitulado de contenido audiovisual en hawaiano: integrable en pipelines de procesamiento de video para generar subtitulos automaticos en este idioma.
- Sistemas de accesibilidad para hablantes de hawaiano: transcripcion en tiempo casi real de conversaciones o clases en entornos con recursos limitados.
- Investigacion linguistica: generacion de corpus transcritos en hawaiano a partir de material oral para estudios de la lengua.
- Despliegue en entornos con GPU de gama media: al reducir el tamano del vocabulario y de los parametros, el modelo cabe en GPUs consumer con menor VRAM que el Whisper large-v3-turbo completo.
- Servicios de atencion al publico en comunidades hawaianas: transcripcion de llamadas o mensajes de voz en hawaiano en aplicaciones locales.
- Integracion en endpoints de inferencia: el tag `endpoints_compatible` facilita su despliegue en infraestructura gestionada de Hugging Face.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,5 a 2 GB en precision fp16 (el repo ocupa 1,5 GB en safetensors); el modelo completo original ronda los 1,6 GB en pesos, por lo que el recorte ahorra una cantidad moderada de memoria.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM, incluidas RTX 3060, RTX 4060 o superiores; tambien A100, H100 o L4 para despliegues en produccion.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna con 4 GB o mas de VRAM.
- Opciones de despliegue: `transformers` (pipeline `automatic-speech-recognition`), endpoints de Hugging Face; no se documenta soporte explicito para llama.cpp, Ollama ni vLLM en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto audio | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| whisper-large-v3-turbo-haw-16384 | 763.461.120 | 30 s | hawaiano | Apache 2.0 | Hugging Face |
| openai/whisper-large-v3-turbo | 808.878.080 | 30 s | multilingue | Apache 2.0 | Hugging Face |
| whisper-large-v3 | no disponible en esta ficha | 30 s | multilingue | Apache 2.0 | Hugging Face |

El modelo recortado ofrece un 5,61% menos de parametros y un vocabulario un 68,41% menor que `whisper-large-v3-turbo`, a cambio de perder cobertura multilingue. Frente a `whisper-large-v3` (modelo no turbo), el recorte no se ha comparado en benchmarks en la informacion disponible.

## Limitaciones y advertencias

- El recorte del vocabulario elimina tokens de otros idiomas, por lo que el rendimiento en idiomas distintos del hawaiano sera previsiblemente pobre o nulo.
- No se han publicado metricas de evaluacion (WER u otras) para validar la calidad de transcripcion en hawaiano.
- Riesgo de alucinacion propio de los modelos Whisper en segmentos de audio con ruido o silencios.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y la tecnica de trimming deben atribuirse segun lo indicado en la model card.
- El modelo tiene solo 4 descargas y 0 likes en el momento de la consulta, lo que indica un uso muy limitado y poca validacion comunitaria.
- No se documentan sesgos especificos ni limitaciones de contexto de audio mas alla de la ventana estandar de 30 segundos de Whisper.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/whisper-large-v3-turbo-haw-16384
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
- Dataset de mineria: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper de Whisper: https://arxiv.org/abs/2212.04356
