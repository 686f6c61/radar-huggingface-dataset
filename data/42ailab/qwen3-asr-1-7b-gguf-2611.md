# 42ailab/Qwen3-ASR-1.7B-GGUF-2611

## Resumen

Qwen3-ASR-1.7B es un modelo de reconocimiento automático del habla (ASR) desarrollado por el equipo Qwen de Alibaba y publicado bajo licencia Apache-2.0. Convierte grabaciones de audio en texto y se distribuye en este repositorio como una conversión a formato GGUF, pensada para su ejecución local en la aplicación de escritorio 42model. El repositorio lo mantiene 42ailab y los ficheros GGUF fueron convertidos originalmente por ggml-org; los bytes son idénticos a los de `ggml-org/Qwen3-ASR-1.7B-GGUF`.

El modelo cuenta con 2.031.739.904 parámetros totales (aproximadamente 1,7B, de ahí su denominación comercial "Plus") y se empaqueta en dos ficheros: los pesos del modelo en cuantización Q8_0 (2,02 GiB) y un proyector de audio o *mmproj* también en Q8_0 (339,2 MiB). Esta separación entre pesos y proyector de audio es la habitual en los modelos multimodales convertidos a GGUF, donde el proyector traduce las representaciones acústicas al espacio del modelo de lenguaje.

La relevancia de esta ficha radica en que se trata de la "2611 release": el 25 de noviembre de 2026 ggml-org reemplazó in situ los dos ficheros del repositorio original (mismos nombres, nuevos bytes). Este repositorio conserva los bytes nuevos con digests sha256 fijados, de modo que 42model puede descargar el modelo de forma reproducible aunque el repositorio original se renombre, se elimine o se modifique.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo ASR multimodal con proyector de audio; detalles de la arquitectura no publicados en la informacion disponible) |
| Parametros totales | 2.031.739.904 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (pesos y proyector de audio) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (`Qwen3-ASR-1.7B-Q8_0.gguf` + `mmproj-Qwen3-ASR-1.7B-Q8_0.gguf`) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo más allá de que se trata de un sistema de reconocimiento automático del habla que se distribuye en dos componentes: los pesos principales y un proyector de audio (`mmproj`). Este esquema es característico de los modelos que combinan un codificador acústico con un modelo de lenguaje, donde el proyector alinea las representaciones del audio con el espacio de embeddings del modelo de lenguaje. No se especifican en la información proporcionada el tipo de codificador, el número de capas ni la naturaleza exacta del decodificador.

Tampoco se han publicado en la información disponible datos sobre el volumen de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni innovaciones técnicas concretas (decodificación especulativa, atención lineal, etc.). Lo que sí consta es que los pesos proceden del modelo original de Qwen y que la conversión a GGUF la realizó ggml-org, sin modificaciones por parte de 42ailab.

## Capacidades

- Reconocimiento automático del habla: transcripción de grabaciones de audio a texto.
- Procesamiento de audio mediante un proyector dedicado (`mmproj`), lo que permite alimentar entradas acústicas al modelo.
- Ejecución local en formato GGUF, compatible con el ecosistema ggml/llama.cpp.
- Integración con la aplicación de escritorio 42model mediante descarga directa (`42model download qwen3-asr-plus:1.7b`).
- Etiquetado como "conversational" en los tags del repositorio, lo que sugiere uso en interacción conversacional, aunque no se detallan las condiciones.
- Soporte de *tool calling*, agentes o razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible (los idiomas no se especifican).

## Casos de uso

- Transcripción de reuniones y notas de voz: el modelo convierte grabaciones en texto editable, adecuado para actas automáticas y búsqueda posterior en el contenido hablado.
- Subtitulado de vídeo y audio: generación de pistas de subtítulos a partir de la pista de audio, con la ventaja de ejecutarse localmente sin enviar el contenido a servicios en la nube.
- Dictado por voz en aplicaciones de escritorio: integración en herramientas de productividad para convertir voz en texto en tiempo real o por lotes, aprovechando el formato GGUF y su bajo requisito de memoria.
- Atención al cliente basada en voz: transcripción de llamadas para su análisis, clasificación y registro en sistemas CRM, manteniendo los datos dentro de la infraestructura propia.
- Archivado y accesibilidad de contenido audiovisual: conversión de archivos de audio históricos o de podcasts en texto indexable, útil para bibliotecas y organismos públicos.
- Investigación en lingüística y análisis de corpus orales: transcripción masiva de grabaciones para estudios fonéticos o de análisis del discurso, con la reproducibilidad que aportan los digests sha256 fijados en este repositorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en Q8_0 ocupan 2,02 GiB y el proyector de audio 339,2 MiB, por lo que el modelo completo ronda los 2,4 GiB en disco; la VRAM necesaria para inferencia será algo superior por el contexto y los buffers de trabajo, aunque no se dispone de cifras oficiales.
- GPU recomendadas: no disponible en la información proporcionada. Por tamaño, el modelo es susceptible de ejecutarse en GPU de consumo, pero no se confirma en la documentación.
- ¿Cabe en GPU de consumo? Con 2,4 GiB de pesos en Q8_0, es plausible que quepa en GPU de consumo con suficiente VRAM, aunque no se detalla oficialmente.
- Opciones de despliegue: formato GGUF, compatible con el ecosistema ggml (llama.cpp y derivados); la aplicación 42model lo descarga y ejecuta de forma integrada. No se confirman otros motores como vLLM o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-ASR-1.7B (este repositorio) | 2.031.739.904 | no disponible | GGUF (Q8_0) | Apache-2.0 | Hugging Face, ModelScope, 42model |
| Qwen3-ASR-1.7B (original ggml-org) | 2.031.739.904 | no disponible | GGUF (Q8_0) | Apache-2.0 | Hugging Face, ModelScope |
| Qwen3-ASR-1.7B (bytes anteriores) | 2.031.739.904 | no disponible | GGUF (Q8_0) | Apache-2.0 | Hugging Face (`42ailab/Qwen3-ASR-1.7B-GGUF`) |

No se dispone en la información proporcionada de datos sobre otros modelos ASR comparables (Whisper, etc.) que permitan una comparación de rendimiento objetiva.

## Limitaciones y advertencias

- No se han publicado datos sobre sesgos del modelo ni sobre su comportamiento en dominios específicos (acentos, ruido de fondo, jerga técnica).
- Riesgo de alucinación: no evaluado en la información disponible; en modelos ASR es habitual que se produzcan sustituciones o invenciones de palabras en pasajes de audio ambiguo.
- Idiomas soportados: no se especifican, por lo que no puede garantizarse el rendimiento multilingüe.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar el texto completo del fichero `LICENSE` incluido en el repositorio, ya que el repositorio oficial de Qwen no incluye un fichero de licencia separado y su model card solo está etiquetada como apache-2.0.
- Este repositorio es una réplica de los ficheros de `ggml-org/Qwen3-ASR-1.7B-GGUF`; los pesos son idénticos byte a byte, pero la responsabilidad del mantenimiento recae en 42ailab.
- La "2611 release" sustituyó los ficheros originales el 25 de noviembre de 2026; si se necesita la versión anterior, debe descargarse de `42ailab/Qwen3-ASR-1.7B-GGUF`.
- No se dispone de información sobre el contexto máximo soportado, lo que limita la planificación de cargas de audio largas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/42ailab/Qwen3-ASR-1.7B-GGUF-2611
- Repositorio con los bytes anteriores: https://huggingface.co/42ailab/Qwen3-ASR-1.7B-GGUF
- Repositorio original de la conversión GGUF: https://www.modelscope.cn/models/ggml-org/Qwen3-ASR-1.7B-GGUF
- ModelScope del repositorio: https://modelscope.cn/models/42ailab/Qwen3-ASR-1.7B-GGUF-2611
- Sitio de 42ailab: https://42ailab.com
- Aplicación 42model: https://42model.com
- Repositorio oficial de Qwen: QwenLM/Qwen3-ASR (referenciado en la model card, sin URL directa en la información disponible)
