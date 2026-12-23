# getwavery/nemotron-3-diarization

## Resumen

`getwavery/nemotron-3-diarization` es una redistribución sin modificaciones del modelo de diarización de hablantes de NVIDIA, `nvidia/Nemotron-3-Diarization`, en formato GGUF y cuantizado a 8 bits (Q8_0) para su uso con la librería transcribe.cpp. Lo publica el usuario getwavery como artefacto consumido por su aplicación Wavery Studio. El modelo resuelve la tarea de *speaker diarization*: determinar qué persona habla en cada segmento de una grabación de audio, sin transcribir texto.

El archivo GGUF procede de una conversión previa de handy-computer (`handy-computer/Nemotron-3-Diarization-gguf`, commit `dfb4385`), realizada a partir del modelo original de NVIDIA en el commit `f667ed7`. El modelo maneja hasta 8 hablantes distintos y su pipeline declarado en el Hub es `voice-activity-detection`, lo que encaja con su función auxiliar de segmentación de voz y atribución de turnos.

Es relevante ahora porque permite ejecutar diarización de hablantes en local con un único archivo GGUF de unos 108 MB (99,26 millones de parámetros), sin depender de servicios en la nube ni de transcripción de texto, lo que facilita integrarlo en pipelines de audio en tiempo real o en entornos con restricciones de privacidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de diarizacion de hablantes de NVIDIA; arquitectura interna no detallada en la informacion disponible) |
| Parametros totales | 99.259.800 (99,26 M) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (8 bits), un unico archivo GGUF |
| Idiomas soportados | no disponible (modelo de audio, no de texto; no se especifican idiomas) |
| Licencia | OpenMDW License Agreement 1.1 (`openmdw-1.1`) |
| Formato de pesos | GGUF (`Nemotron-3-Diarization-Q8_0.gguf`, 108.664.384 bytes) |

## Arquitectura y entrenamiento

No se dispone de detalles de arquitectura en la información proporcionada. El modelo base es `nvidia/Nemotron-3-Diarization`, desarrollado por NVIDIA Corporation, y se distribuye aquí como una conversión a GGUF cuantizada a 8 bits realizada por el proyecto transcribe.cpp (handy-computer). La model card indica explícitamente que los pesos cuantizados no se reentrenaron y que pueden detectar hablantes de forma distinta a los pesos originales; las modificaciones quedan registradas en el archivo `NOTICE`.

Tampoco se especifican en la información disponible el número de tokens o horas de audio de entrenamiento, la composición del dataset ni si hubo etapas de ajuste fino o refuerzo. Se conoce únicamente que la tarea es diarización de hablantes con un máximo de 8 personas y que el modelo no genera texto, lo que sugiere un cabezal de clasificación/segmentación sobre representaciones de audio más que un modelo generativo.

## Capacidades

- Diarización de hablantes: identifica quién habla en cada tramo de una grabación de audio.
- Límite de 8 hablantes distintos por grabación.
- Detección de actividad de voz (VAD), coherente con el pipeline `voice-activity-detection` declarado.
- Segmentación temporal de turnos de habla.
- No produce transcripción de texto: solo atribución de hablante y segmentos.
- Ejecución local mediante transcribe.cpp en formato GGUF cuantizado Q8_0.
- Soporte de tool calling / function calling: no disponible.
- Capacidades de agentes o razonamiento multi-paso: no aplica / no disponible.
- Capacidades multilingües: no disponible (no se documentan idiomas).

## Casos de uso

- Transcripción de reuniones con etiquetado de hablante: se combina este modelo con un ASR para asignar cada frase transcrita a la persona que la pronunció, aprovechando el límite de 8 participantes típico de una reunión.
- Generación de actas y resúmenes por participante: tras la diarización, se agrupan los segmentos por hablante para producir resúmenes individualizados de lo que dijo cada asistente.
- Análisis de entrevistas y podcasts: separar las intervenciones del entrevistador y del entrevistado en grabaciones de dos o más voces para facilitar la edición y el etiquetado.
- Atención al cliente y grabaciones de call center: atribuir turnos entre agente y cliente en llamadas grabadas para auditar tiempos de habla, interrupciones y cumplimiento de guiones.
- Investigación cualitativa y ciencias sociales: procesar grabaciones de grupos focales de hasta 8 participantes y obtener métricas de participación por persona sin enviar audio a la nube.
- Pipelines de privacidad y cumplimiento: al ejecutarse en local con un GGUF de ~108 MB, permite diarizar audio sensible (sanitario, legal, RRHH) sin salida de datos a servicios externos.
- Preprocesado para sistemas de subtitulado: generar marcas de cambio de hablante que luego consume un motor de subtítulos para etiquetar diálogos en vídeo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo GGUF Q8_0 ocupa 108.664.384 bytes (~104 MiB); con overhead de runtime y buffers de audio, el consumo esperado es de unos pocos cientos de MiB, aunque no se documenta una cifra oficial.
- GPU recomendadas: no disponible; por el tamaño del modelo (99,26 M de parámetros) es plausible ejecutarlo en GPU consumer, pero la información proporcionada no especifica modelos concretos.
- Cabe en GPU consumer: sí, por tamaño de pesos (Q8_0 de ~0,1 GB), aunque no se confirma oficialmente.
- Opciones de despliegue: transcribe.cpp (librería declarada en el Hub); no se documentan otras opciones como vLLM, llama.cpp, Ollama o TGI para este artefacto.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas de alternativas en la información proporcionada, por lo que la comparación cuantitativa no está disponible. A modo de referencia estructural:

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| getwavery/nemotron-3-diarization | 99,26 M | no disponible | GGUF Q8_0 | OpenMDW 1.1 | Redistribucion de nvidia/Nemotron-3-Diarization |
| nvidia/Nemotron-3-Diarization | no disponible | no disponible | no disponible | OpenMDW 1.1 | Modelo base original de NVIDIA |
| handy-computer/Nemotron-3-Diarization-gguf | no disponible | no disponible | GGUF | OpenMDW 1.1 | Conversion GGUF de origen (commit dfb4385) |

## Limitaciones y advertencias

- Máximo de 8 hablantes: grabaciones con más voces distintas no se separarán correctamente.
- No transcribe texto: requiere un modelo ASR adicional si se necesita el contenido hablado.
- La cuantización Q8_0 no se reentrenó y puede producir detecciones de hablante distintas a los pesos originales de NVIDIA.
- Sesgos conocidos: no disponibles en la información proporcionada; al ser un modelo de audio, puede heredar sesgos de los datos de entrenamiento de NVIDIA no documentados aquí.
- Riesgo de alucinación: no aplica en el sentido generativo, pero puede haber errores de atribución de hablante o segmentación en audio con solapamiento, ruido o voces similares; no se documentan tasas de error.
- Idiomas soportados: no disponibles; no se especifica si el modelo es independiente del idioma.
- Licencia: OpenMDW 1.1; es necesario revisar el texto completo en el enlace de licencia para confirmar condiciones de uso comercial y obligaciones de atribución.
- Redistribución no oficial: Wavery no convirtió el modelo y ni NVIDIA ni handy-computer respaldan Wavery Studio; para producción conviene evaluar el modelo base o la conversión original.
- Sin datos de benchmarks ni de latencia: no es posible estimar precisión ni rendimiento en producción a partir de la información disponible.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/getwavery/nemotron-3-diarization
- Modelo base de NVIDIA: https://huggingface.co/nvidia/Nemotron-3-Diarization
- Conversión GGUF original: https://huggingface.co/handy-computer/Nemotron-3-Diarization-gguf
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
