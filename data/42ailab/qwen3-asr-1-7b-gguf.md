# 42ailab/Qwen3-ASR-1.7B-GGUF

## Resumen

Qwen3-ASR-1.7B es un modelo de reconocimiento automatico del habla (ASR) desarrollado por el equipo Qwen de Alibaba y publicado bajo licencia Apache-2.0. Convierte grabaciones de audio en texto y se distribuye en este repositorio en formato GGUF, lo que permite su ejecucion en entornos locales mediante la pila ggml/llama.cpp. El repositorio `42ailab/Qwen3-ASR-1.7B-GGUF` no contiene pesos originales ni modificaciones: los ficheros son copias byte a byte de la conversion publicada por ggml-org, con digests sha256 fijados para garantizar reproducibilidad.

El modelo cuenta con 2.031.739.904 parametros totales (aproximadamente 2,03 mil millones, comercializado como "1.7B") y se distribuye en cuantizacion Q8_0, con un fichero de pesos de 2,02 GiB y un proyector de audio (`mmproj`) de 339,2 MiB. Esta estructura de dos ficheros es tipica de los modelos multimodales en GGUF: el `mmproj` codifica el audio en embeddings que el modelo de lenguaje consume para generar la transcripcion.

Su relevancia practica radica en que ofrece una via de despliegue local y sin dependencia de API para transcripcion de voz, con licencia permisiva para uso comercial. El repositorio esta orientado a la aplicacion de escritorio 42model, que lo descarga por defecto desde aqui, pero los ficheros son utilizables en cualquier runtime compatible con GGUF multimodal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo ASR multimodal con proyector de audio y backbone de lenguaje; detalles no publicados en la informacion disponible) |
| Parametros totales | 2.031.739.904 (aprox. 2,03 mil millones) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (unica publicada en este repositorio) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (`Qwen3-ASR-1.7B-Q8_0.gguf` + `mmproj-Qwen3-ASR-1.7B-Q8_0.gguf`) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna en la documentacion proporcionada. Por la estructura de ficheros (pesos principales mas un `mmproj` separado) y la etiqueta `automatic-speech-recognition`, se trata de un modelo multimodal que combina un codificador de audio con un backbone de lenguaje, siguiendo el patron habitual de los modelos ASR basados en LLM. El proyector de audio se distribuye cuantizado en Q8_0 con 339,2 MiB, y los pesos principales en Q8_0 con 2,02 GiB.

Tampoco se detallan el volumen de datos de entrenamiento, la composicion del corpus, ni si hubo etapas de RLHF o DPO. La model card solo indica autoria (equipo Qwen de Alibaba), licencia Apache-2.0 y que la conversion a GGUF fue realizada por ggml-org. Cualquier afirmacion sobre innovaciones tecnicas concretas (atencion lineal, decodificacion especulativa, etc.) careceria de respaldo documental en la informacion disponible.

## Capacidades

- Reconocimiento automatico del habla: transcripcion de audio a texto, tarea principal del modelo segun la etiqueta de pipeline `automatic-speech-recognition`.
- Procesamiento multimodal audio-texto mediante el proyector `mmproj`, que permite alimentar el modelo con representaciones de audio.
- Ejecucion local en runtimes compatibles con GGUF multimodal (pila ggml/llama.cpp).
- Integracion con la aplicacion 42model mediante descarga directa o el comando `42model download qwen3-asr:1.7b-q8_0`.
- Soporte multilingue: no disponible en la informacion proporcionada.
- Tool calling, function calling, modo thinking, vision o audio bidireccional: no disponible en la informacion proporcionada.

## Casos de uso

- Transcripcion de reuniones y notas de voz: el modelo convierte grabaciones en texto ejecutandose en local con los ficheros GGUF, lo que evita enviar audio confidencial a servicios en la nube y encaja en flujos de trabajo de productividad personal.
- Subtitulado de contenido audiovisual: puede generar transcripciones base para posterior sincronizacion y edicion de subtitulos en pipelines de postproduccion, con la ventaja de que la licencia Apache-2.0 permite uso comercial.
- Archivado y busqueda de grabaciones: transcripcion por lotes de un repositorio de audio para indexar el texto resultante en un motor de busqueda o base de datos documental.
- Asistentes de voz en aplicaciones de escritorio: integrado en la app 42model, sirve como capa de dictado o entrada por voz para herramientas locales de escritorio.
- Accesibilidad: generacion de transcripciones para personas con discapacidad auditiva en entornos donde no se desea depender de APIs externas.
- Prototipado e investigacion en ASR: al estar en GGUF y con licencia permisiva, es util para experimentar con cuantizacion, latencia y calidad en hardware de consumo antes de escalar a soluciones mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en Q8_0 ocupan 2,02 GiB y el proyector de audio 339,2 MiB, por lo que el modelo completo ronda los 2,4 GiB en disco y una huella de memoria similar en RAM/VRAM, mas el overhead del runtime y del buffer de audio.
- GPU recomendadas: no disponible en la informacion proporcionada; por tamano, cualquier GPU consumer con 4 GB o mas de VRAM deberia poder alojarlo, aunque no se confirma en la documentacion.
- Cabe en GPU consumer: probablemente si, dado el tamano de los ficheros, aunque la informacion disponible no lo certifica.
- Opciones de despliegue: pila ggml/llama.cpp (formato GGUF con `mmproj`), aplicacion 42model y el comando `42model download qwen3-asr:1.7b-q8_0`. Otros runtimes (vLLM, TGI, Ollama) no estan confirmados en la informacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni especificaciones de modelos alternativos que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- Solo se publica cuantizacion Q8_0; no hay variantes Q4, Q5 ni de menor precision en este repositorio, lo que limita el ajuste fino de memoria.
- No se documentan los idiomas soportados, por lo que no puede asumirse cobertura multilingue sin verificacion empirica.
- No se dispone de datos de benchmarks, tasas de error (WER) ni evaluaciones de calidad; el rendimiento real en produccion debe medirse por el usuario.
- Riesgo de alucinacion y errores de transcripcion en audio con ruido, acentos o solapamiento de hablantes: no cuantificado en la informacion disponible.
- Sesgos conocidos: no disponible.
- La licencia Apache-2.0 permite uso comercial, pero el credito de los pesos corresponde a Qwen/Alibaba y la conversion a ggml-org; este repositorio es solo una redistribucion con digests fijados.
- Los ficheros estan anclados a digests sha256 concretos; si el repositorio original cambia, esta copia no se actualizara automaticamente.
- No se especifica la longitud de contexto ni el limite de duracion de audio por inferencia; conviene trocear grabaciones largas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/42ailab/Qwen3-ASR-1.7B-GGUF
- Repositorio original de la conversion GGUF (ggml-org): https://www.modelscope.cn/models/ggml-org/Qwen3-ASR-1.7B-GGUF
- Espejo en ModelScope: https://modelscope.cn/models/42ailab/Qwen3-ASR-1.7B-GGUF
- Sitio de 42ailab: https://42ailab.com
- Aplicacion 42model: https://42model.com
- Repositorio oficial de Qwen (referenciado en la model card): QwenLM/Qwen3-ASR en GitHub
