# alphaedge-ai/whisper-medium-oci-16384

## Resumen

`alphaedge-ai/whisper-medium-oci-16384` es una version recortada (trimmed) de `openai/whisper-medium` especializada en el idioma occitano. El modelo aplica la tecnica de trimming de vocabulario: reduce el tokenizador original de Whisper de 51.865 a 16.384 tokens (una reduccion del 68,41%), lo que se traduce en una bajada del 4,76% en el numero total de parametros (de 763.857.920 a 727.525.376). El resultado es un modelo de reconocimiento automatico del habla (ASR) mas ligero en memoria, pensado para desplegar transcripcion en occitano con una huella reducida.

La seleccion de tokens se realizo mediante mineria sobre 70.426 textos del dataset `lbourdois/fineweb-2-trimming`, conservando los tokens relevantes para el occitano y eliminando el resto. El modelo mantiene la arquitectura encoder-decoder transformer original de Whisper (con su encoder convolucional y decoder autorregresivo) y se distribuye en formato safetensors bajo licencia Apache 2.0, con soporte directo en la libreria `transformers`.

Su relevancia radica en que permite desplegar ASR en una lengua de bajos recursos como el occitano con un modelo mas pequeno que el original, manteniendo un rendimiento esperado similar en ese idioma, a costa de degradar el rendimiento en otros idiomas cuyos tokens fueron eliminados del vocabulario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (encoder-decoder transformer con encoder convolucional) |
| Parametros totales | 727.525.376 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (Whisper procesa ventanas de audio de 30 segundos) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; reduccion de vocabulario como "cuantizacion" estructural) |
| Idiomas soportados | occitano (oc) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `openai/whisper-medium`, un transformer encoder-decoder disenado para ASR con supervision debil a gran escala. La innovacion respecto al original no afecta al cuerpo de la red, sino al vocabulario del tokenizador: se reduce de 51.865 a 16.384 tokens mediante la tecnica de trimming documentada en el blog de Hugging Face. La seleccion de tokens se hizo minando 70.426 textos del dataset `lbourdois/fineweb-2-trimming` para identificar los tokens relevantes para el occitano.

Al reducir el vocabulario, se eliminan las filas correspondientes de la capa de embeddings y de la proyeccion de salida del decoder, lo que reduce el numero de parametros en 36.332.544 (4,76%). No se indica en la informacion disponible si hubo reentrenamiento adicional tras el recorte, ni datos sobre RLHF, DPO o composicion detallada del dataset de entrenamiento original. El modelo base Whisper fue entrenado con 680.000 horas de audio debilmente supervisado segun el paper de Radford et al. (2022), pero ese dato corresponde al modelo original, no a esta version recortada.

## Capacidades

- Reconocimiento automatico del habla (transcripcion) en occitano.
- Traduccion de audio a texto (task "translate") heredada de Whisper, aunque el rendimiento en otros idiomas puede degradarse por el recorte de vocabulario.
- Procesamiento de audio a 16 kHz en ventanas de 30 segundos (caracteristica estandar de Whisper).
- Integracion con el pipeline `automatic-speech-recognition` de `transformers`.
- Compatible con endpoints de inferencia (tag `endpoints_compatible`).
- Capacidades multilingues limitadas: el vocabulario recortado esta optimizado para occitano y puede no funcionar bien en otras lenguas.
- No se documentan capacidades de tool calling, agentes, vision ni audio generativo.

## Casos de uso

- Transcripcion de archivos de audio en occitano: el modelo convierte grabaciones a 16 kHz en texto mediante el pipeline de `transformers`, siendo adecuado para digitalizar contenido oral en esta lengua de bajos recursos.
- Subtitulado de videos en occitano: se puede integrar en un pipeline de post-procesado que genere subtitulos a partir de la pista de audio, aprovechando la ventana de 30 segundos de Whisper.
- Archivado y busqueda de contenido oral: transcripcion de entrevistas, programas de radio o documentos historicos en occitano para permitir busqueda textual posterior.
- Asistentes de voz para comunidades occitanoparlantes: el modelo sirve como componente ASR en aplicaciones de dictado o interfaces conversacionales en esta lengua.
- Investigacion linguistica y corpus: generacion de transcripciones para estudios de linguistica occitana o construccion de corpus textuales a partir de audio.
- Despliegue en entornos con memoria limitada: al tener un 4,76% menos de parametros que el Whisper medium original, es una opcion mas ligera para servir transcripcion en occitano en infraestructura modesta.
- Integracion en endpoints compatibles: el tag `endpoints_compatible` permite desplegarlo en servicios de inferencia gestionados de Hugging Face.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 727.525.376 parametros en precision completa (fp32) rondaria los 2,9 GB, y en fp16/bf16 aproximadamente 1,5 GB (estimacion basada en el numero de parametros, no en datos publicados).
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible; por tamano, un modelo de ~1,5 GB en fp16 podria caber en GPUs de consumo con suficiente VRAM, pero no se confirma en la documentacion.
- Opciones de despliegue: pipeline `automatic-speech-recognition` de `transformers`; el modelo es `endpoints_compatible`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| alphaedge-ai/whisper-medium-oci-16384 | 727.525.376 | ventanas de 30 s (Whisper) | occitano | Apache 2.0 | Version trimmed de whisper-medium, vocabulario de 16.384 tokens |
| openai/whisper-medium | 763.857.920 | ventanas de 30 s (Whisper) | multilingue | Apache 2.0 | Modelo base original, vocabulario de 51.865 tokens |
| openai/whisper-small | no disponible en la informacion | ventanas de 30 s (Whisper) | multilingue | Apache 2.0 | Alternativa mas pequena de la familia Whisper |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada, por lo que la comparativa se limita a parametros, licencia e idiomas.

## Limitaciones y advertencias

- El recorte de vocabulario puede degradar el rendimiento en idiomas distintos del occitano, ya que se eliminaron tokens no frecuentes en la lengua objetivo.
- Riesgo de alucinacion inherente a los modelos Whisper, especialmente en segmentos de audio con ruido o silencio.
- Sesgos conocidos del modelo base Whisper (por ejemplo, sesgos de genero o dialectales en la transcripcion) que no se han corregido en esta version.
- La ventana de audio de Whisper es de 30 segundos; audios mas largos requieren segmentacion.
- Licencia Apache 2.0: permite uso comercial con atribucion, pero el modelo base y el dataset de mineria tienen sus propias condiciones que conviene revisar.
- El modelo tiene muy pocas descargas (24) y 0 likes, lo que indica poca validacion comunitaria; conviene evaluar su calidad antes de usarlo en produccion.
- No se documentan evaluaciones formales de calidad (WER) para el occitano en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/whisper-medium-oci-16384
- Modelo base: https://huggingface.co/openai/whisper-medium
- Dataset de mineria: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper de Whisper: https://arxiv.org/abs/2212.04356
