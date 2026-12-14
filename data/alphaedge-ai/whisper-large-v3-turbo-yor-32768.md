# alphaedge-ai/whisper-large-v3-turbo-yor-32768

## Resumen

`whisper-large-v3-turbo-yor-32768` es una version podada (trimmed) del modelo de reconocimiento automatico del habla `openai/whisper-large-v3-turbo`, publicada por `alphaedge-ai` y optimizada para el idioma yoruba (`yo`). El proceso de trimming reduce el vocabulario del tokenizador de 51.865 a 32.768 tokens, lo que elimina los tokens poco frecuentes en yoruba y recorta el numero de parametros del modelo en un 3,02%, pasando de 808.878.080 a 784.432.640 parametros.

El modelo conserva la arquitectura encoder-decoder transformer de Whisper y la pipeline `automatic-speech-recognition`, por lo que se puede cargar directamente con `transformers` mediante `AutoModelForSpeechSeq2Seq` y `AutoProcessor`. Al mantener el vocabulario en 32.768 tokens, la huella de memoria es menor que la del modelo original, lo que facilita el despliegue en entornos con recursos limitados.

Es relevante porque ilustra una tecnica de compresion de modelos de voz especifica de idioma: en lugar de reentrenar, se poda el vocabulario usando un corpus de mineria de 67.447 textos del dataset `lbourdois/fineweb-2-trimming`. El resultado es un modelo mas ligero para transcripcion en yoruba, aunque con la contrapartida de que el rendimiento en otros idiomas puede degradarse al haberse eliminado tokens no usados en la lengua objetivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (encoder-decoder transformer) |
| Parametros totales | 784.432.640 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s en Whisper) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | yoruba (`yo`) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de `openai/whisper-large-v3-turbo`, un transformer encoder-decoder disenado para reconocimiento automatico del habla con ventanas de audio de 30 segundos. La modificacion respecto al original es exclusivamente de vocabulario: mediante la tecnica de trimming se reduce el tokenizador de 51.865 a 32.768 tokens, lo que supone una reduccion del 36,82% en el tamano del vocabulario y del 3,02% en el numero total de parametros.

El proceso de seleccion de tokens se realizo a partir de 67.447 textos del dataset `lbourdois/fineweb-2-trimming`, usados para minar la frecuencia de tokens en yoruba y conservar los mas relevantes para ese idioma. No se indica en la informacion disponible que se haya realizado un reentrenamiento completo ni ajuste fino adicional tras el trimming; el modelo base es `openai/whisper-large-v3-turbo` y la relacion declarada es `quantized`. No se detallan datos sobre RLHF, DPO ni composicion completa del dataset de entrenamiento original de Whisper.

## Capacidades

- Transcripcion de voz a texto en yoruba, con la tarea `transcribe`.
- Traduccion de voz a texto al ingles mediante la tarea `translate` de Whisper (soportada por la pipeline, aunque el modelo esta optimizado para yoruba).
- Entrada de audio a 16 kHz, tal como requiere la pipeline de Whisper.
- Integracion con `transformers` mediante `pipeline("automatic-speech-recognition")`.
- Compatible con endpoints (tag `endpoints_compatible`).
- No se documentan capacidades de tool calling, agentes, vision ni audio mas alla de la transcripcion.

## Casos de uso

- Transcripcion de contenido en yoruba para medios de comunicacion: el modelo puede convertir entrevistas, podcasts o boletines de audio en yoruba a texto con una huella de memoria un 3,02% menor que la del modelo original, lo que abarata el despliegue en servidores modestos.
- Subtitulado automatico de videos en yoruba: la pipeline de `automatic-speech-recognition` permite generar subtitulos a partir de pistas de audio a 16 kHz, usando `generate_kwargs={"language": "yoruba", "task": "transcribe"}`.
- Archivado y digitalizacion de grabaciones historicas en yoruba: el modelo puede transcribir material de archivo para su indexacion y busqueda textual, aprovechando que el vocabulario podado esta sesgado hacia tokens frecuentes en yoruba.
- Atencion al cliente en yoruba: transcripcion de llamadas o mensajes de voz para su posterior analisis o enrutamiento, con menor consumo de memoria que el modelo completo.
- Investigacion linguistica: generacion de transcripciones de corpus orales en yoruba para estudios foneticos o lexicos, con un modelo mas ligero de ejecutar en laboratorio.
- Prototipado de asistentes de voz en yoruba: el modelo sirve como componente ASR en un pipeline de voz a texto para aplicaciones de accesibilidad o educacion en yoruba, dado su formato safetensors y su carga directa con `transformers`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el modelo tiene 784.432.640 parametros y un repo de 1,6 GB en safetensors, por lo que en precision completa (fp32) rondaria los 3,1 GB de pesos y en fp16/bf16 aproximadamente 1,6 GB, sin contar activaciones.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabe en GPU de consumo: no disponible de forma explicita; por tamano de pesos en fp16 (aproximadamente 1,6 GB) seria viable en GPU de consumo con al menos 4 GB de VRAM, pero no se confirma en la documentacion.
- Opciones de despliegue: `transformers` con `pipeline("automatic-speech-recognition")`; el tag `endpoints_compatible` sugiere compatibilidad con endpoints gestionados. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Idiomas | Licencia | Contexto audio |
|---|---|---|---|---|---|
| `alphaedge-ai/whisper-large-v3-turbo-yor-32768` | 784.432.640 | 32.768 tokens | yoruba (`yo`) | apache-2.0 | 30 s (Whisper) |
| `openai/whisper-large-v3-turbo` | 808.878.080 | 51.865 tokens | multilingue | apache-2.0 | 30 s (Whisper) |
| `openai/whisper-large-v3` | no disponible en la informacion | no disponible | multilingue | apache-2.0 | 30 s (Whisper) |

La comparativa se limita al modelo base y a la version large-v3 de la familia Whisper, ya que no se proporcionan datos de otros modelos ajustados a yoruba. El modelo podado reduce parametros y vocabulario respecto a `openai/whisper-large-v3-turbo`, a costa de perder cobertura multilingue.

## Limitaciones y advertencias

- El modelo esta optimizado para yoruba; la model card advierte de que puede no funcionar bien en otros idiomas porque se eliminaron tokens no usados en la lengua seleccionada.
- Riesgo de alucinacion y errores de transcripcion inherente a los modelos Whisper, especialmente en audio ruidoso o con acentos no representados en los datos de mineria.
- La poda del vocabulario puede degradar el rendimiento en dominios con vocabulario especializado en yoruba (terminos tecnicos, nombres propios) si esos tokens fueron eliminados.
- No se han publicado benchmarks que validen el rendimiento del modelo podado frente al original en yoruba.
- Restricciones de licencia: apache-2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base `openai/whisper-large-v3-turbo` y del dataset `lbourdois/fineweb-2-trimming`.
- El modelo tiene pocas descargas (21) y 0 likes en el momento de la consulta, lo que indica un bajo nivel de validacion por parte de la comunidad.
- No se documentan opciones de cuantizacion ni formatos GGUF, lo que limita el despliegue en entornos que no usen `transformers`.

## Enlaces

- Hugging Face: https://huggingface.co/alphaedge-ai/whisper-large-v3-turbo-yor-32768
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
- Dataset de mineria: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper de Whisper: https://arxiv.org/abs/2212.04356
