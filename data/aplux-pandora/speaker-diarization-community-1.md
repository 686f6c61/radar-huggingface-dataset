# APLUX-Pandora/speaker-diarization-community-1

## Resumen

Speaker Diarization Community-1 (APLUX-Pandora) es una adaptación del modelo pyannote/speaker-diarization-community-1 orientada a la diarización de hablantes en dispositivo (on-device). El modelo devuelve intervalos temporales etiquetados con hablantes anónimos a partir de una grabación de audio, lo que permite segmentar reuniones, entrevistas o llamadas en función de quién habla en cada momento.

El desarrollo corre a cargo de APLUX-Pandora y se distribuye en el formato AIDEM, cargado mediante un SDK propio incluido en el repositorio de demostración. Los pesos están compilados para aceleradores QNN de Qualcomm, con carpetas específicas para los SoC QCS8550, QCS9075, QCS8625 y QCS8275, lo que sitúa al modelo en el segmento de inferencia local sobre hardware embebido (Aidlux LMS) en lugar de GPU de servidor.

La relevancia actual reside en su enfoque: diarización de hablantes sin dependencia de la nube, con un tamaño de repositorio de 0,1 GB y una API Python mínima. La licencia es una adaptación propia (aplux-pandora-model-adaptations) sobre la base CC BY 4.0 del modelo original, lo que obliga a revisar con detalle las condiciones de uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de diarizacion de hablantes; pesos en formato AIDEM compilados para QNN) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (procesa audio; no se especifica duracion maxima por segmento) |
| Tipos de cuantizacion | no disponible (pesos compilados por target de SoC: qcs8550_qnn248, qcs9075_qnn248, qcs8625_qnn248, qcs8275_qnn248) |
| Idiomas soportados | no disponible (la diarizacion es independiente del idioma en la mayoria de implementaciones, pero no se declara) |
| Licencia | aplux-pandora-model-adaptations (base original CC BY 4.0) |
| Formato de pesos | AIDEM (cargado por el SDK pandora_speaker_diarization_community_1) |
| Tamano del repositorio | 0,1 GB |
| Modelo base | pyannote/speaker-diarization-community-1 |
| Pipeline | audio-to-audio |
| Hardware objetivo | SoC Qualcomm QCS8550, QCS9075, QCS8625, QCS8275 con Aidlux LMS |

## Arquitectura y entrenamiento

No se detalla en la informacion disponible la arquitectura interna del modelo (tipo de red, capas, mecanismo de atencion) ni los datos de entrenamiento empleados. El modelo es un fine-tune del pyannote/speaker-diarization-community-1, según declara la model card, y los pesos se distribuyen compilados en formato AIDEM para su ejecución sobre aceleradores QNN de Qualcomm.

La innovación técnica destacable no está en el diseño del modelo sino en el pipeline de despliegue: los pesos se empaquetan por target de SoC y se cargan con un SDK específico (pandora_speaker_diarization_community_1) que requiere Aidlux LMS en el dispositivo. No se documenta si hubo RLHF, DPO ni el volumen o composición del dataset de ajuste.

## Capacidades

- Diarización de hablantes: devuelve segmentos con inicio, fin y etiqueta de hablante anónimo a partir de un archivo de audio.
- Procesamiento on-device: pensado para ejecutarse localmente en SoC Qualcomm con Aidlux LMS, sin depender de servicios en la nube.
- API Python: clase DiarizationModel con método from_pretrained y diarize, que devuelve una lista de segmentos con start, end y speaker.
- Demo web: repositorio de demostración con interfaz web y ejemplos de audio.
- No se documentan capacidades de generación de texto, tool calling, agentes, visión ni audio generation.

## Casos de uso

- Actas de reuniones en local: el modelo segmenta una grabación de reunión en intervalos por hablante, lo que permite transcribir después con marcas de quién habla y generar actas sin enviar el audio a la nube. Adecuado por su ejecución on-device y su tamaño reducido (0,1 GB).
- Análisis de entrevistas de investigación: en estudios cualitativos, la diarización permite separar entrevistador y entrevistado en grabaciones largas para su codificación posterior, manteniendo los datos en el dispositivo por requisitos de privacidad.
- Cumplimiento y privacidad en entornos sanitarios: al ejecutarse sobre hardware local con Aidlux LMS, permite procesar consultas o llamadas sin transferir audio a servidores externos, lo que facilita el cumplimiento de normativas de protección de datos.
- Integración en dispositivos embebidos de sala: sobre SoC QCS8550 o QCS9075, el modelo puede desplegarse en equipos de videoconferencia o paneles de sala para etiquetar hablantes en tiempo real sin infraestructura de servidor.
- Preprocesado para transcripción con atribución: combinado con un ASR local, la diarización aporta las etiquetas de hablante que el transcriptor no genera, mejorando la legibilidad de transcripciones de llamadas o podcasts.
- Análisis de llamadas de atención al cliente en el borde: en equipos con QCS8625 o QCS8275, permite segmentar llamadas grabadas localmente para métricas de tiempo de habla por participante sin salir del dispositivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo no se distribuye para GPU convencional sino compilado para aceleradores QNN de Qualcomm.
- GPU recomendadas: no aplica; los targets documentados son SoC Qualcomm QCS8550, QCS9075, QCS8625 y QCS8275.
- Compatibilidad con GPU de consumo (RTX 4090, etc.): no disponible; el formato AIDEM y el SDK requieren Aidlux LMS y no se documenta ruta alternativa.
- Opciones de despliegue: SDK Python pandora_speaker_diarization_community_1 sobre Aidlux LMS (sudo lms check debe devolver true); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Descarga: hf download con exclusión de targets y selección posterior de la carpeta del SoC correspondiente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| APLUX-Pandora/speaker-diarization-community-1 | no disponible | no disponible | aplux-pandora-model-adaptations (base CC BY 4.0) | Hugging Face, formato AIDEM | On-device en SoC Qualcomm con Aidlux LMS |
| pyannote/speaker-diarization-community-1 | no disponible | no disponible | CC BY 4.0 (según model card del autor) | Hugging Face | Modelo base; ejecución convencional en Python |
| Otras alternativas de diarizacion (p. ej. pyannote 3.x) | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone de datos de rendimiento comparativo entre estas opciones en la informacion disponible.

## Limitaciones y advertencias

- No se documentan sesgos conocidos del modelo ni del dataset de ajuste.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí de errores de segmentación: puede fusionar o dividir hablantes incorrectamente en solapamientos o audio ruidoso; no se aportan métricas de error (DER) para cuantificarlo.
- No se declaran idiomas soportados; la diarización suele ser independiente del idioma, pero conviene validar con muestras propias.
- La licencia aplux-pandora-model-adaptations se aplica solo a las contribuciones que APLUX puede licenciar; la base original queda bajo CC BY 4.0. Es imprescindible revisar NOTICE y LICENSES antes de uso comercial.
- El despliegue está atado al ecosistema Aidlux LMS y a SoC Qualcomm concretos; no hay ruta documentada para GPU de servidor ni para CPU genérica.
- El formato AIDEM y el SDK propio limitan la portabilidad y la inspección de los pesos.
- El modelo tiene 57 descargas y 0 likes en el momento de la consulta, lo que indica una validación comunitaria muy limitada.

## Enlaces

- Hugging Face: https://huggingface.co/APLUX-Pandora/speaker-diarization-community-1
- Repositorio de demostración: https://github.com/APLUX-Pandora/speaker-diarization-community-1-demo
- API Python del SDK: https://github.com/APLUX-Pandora/speaker-diarization-community-1-demo/blob/main/sdk/PYTHON_API.md
- Ejemplos: https://github.com/APLUX-Pandora/speaker-diarization-community-1-demo/blob/main/examples/README.md
- Licencia Pandora Model SDK: https://huggingface.co/APLUX-Pandora/speaker-diarization-community-1/blob/main/LICENSES/Pandora-Model-SDK.en.txt
- Modelo base: https://huggingface.co/pyannote/speaker-diarization-community-1
- AMI Meeting Corpus: https://groups.inf.ed.ac.uk/ami/
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
