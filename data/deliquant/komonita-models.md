# DELIQuant/komonita-models

## Resumen

`DELIQuant/komonita-models` es un repositorio de archivos de runtime (no un modelo único entrenado desde cero) publicado por DELIQuant para su aplicación Android Komonita (`com.komonita.ai`). Contiene dos paquetes tar que la app descarga y extrae en el dispositivo: por un lado, un runtime multimodal basado en Gemma 4 E2B con decodificador de texto de 35 capas con KV compartida, codificador de visión BF16 de 16 capas y codificador de audio nativo USM Conformer de 12 capas; por otro, un pack de búsqueda web en dos etapas formado por Qwen3-Embedding-0.6B y Qwen3-Reranker-0.6B.

El interés del repositorio es que empaqueta modelos multimodales (texto, visión y audio) para inferencia on-device en Android, con identificadores de pack versionados que permiten a la app verificar y extraer los archivos en el dispositivo. El repositorio ocupa 8,4 GB y se distribuye bajo licencia Apache 2.0. No hay información pública sobre parámetros totales, longitud de contexto, cuantizaciones ni resultados de benchmarks en la model card.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Decodificador de texto transformer de 35 capas con KV compartida + codificador de visión de 16 capas en BF16 + codificador de audio USM Conformer de 12 capas; pack de búsqueda con Qwen3-Embedding-0.6B y Qwen3-Reranker-0.6B |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (el codificador de visión se indica en BF16; el resto no se detalla) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | archivos tar de runtime (`komonita_gemma4_e2b_v1.tar`, `komonita_qwen3_search_v2.tar`) |

## Arquitectura y entrenamiento

El pack principal, `komonita_gemma4_e2b_v1.tar`, corresponde a un runtime multimodal Gemma 4 E2B con tres componentes: un decodificador de texto de 35 capas que comparte las claves y valores (KV-shared) entre capas, un codificador de visión de 16 capas en BF16 y un codificador de audio nativo USM Conformer de 12 capas. El identificador de pack (`pack_id=komonita-gemma4-e2b-v1:1980293888:337190912:315075520:4697620544`) sugiere un control de versiones y verificación por tamaño o hash de los componentes.

El segundo pack, `komonita_qwen3_search_v2.tar`, integra Qwen3-Embedding-0.6B y Qwen3-Reranker-0.6B para una recuperación web en dos etapas: generación de embeddings y reranking de candidatos, todo ejecutado en el dispositivo. No se proporcionan datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo ajuste con RLHF o DPO; tampoco se detalla si los modelos han sido modificados respecto a los originales de Gemma 4 y Qwen3.

## Capacidades

- Generación de texto mediante el decodificador Gemma 4 E2B.
- Comprensión de imágenes mediante el codificador de visión de 16 capas en BF16.
- Procesamiento de audio nativo mediante el codificador USM Conformer de 12 capas.
- Recuperación web on-device en dos etapas: embeddings con Qwen3-Embedding-0.6B y reranking con Qwen3-Reranker-0.6B.
- Ejecución on-device en Android dentro de la aplicación Komonita.
- Capacidades multilingües: no disponible.
- Soporte de tool calling, agentes y razonamiento multi-paso: no disponible en la información proporcionada.

## Casos de uso

- Asistentes móviles multimodales: la app puede combinar entrada de texto, imagen y audio en un único runtime, lo que permite consultas como describir una foto o transcribir y responder a una nota de voz sin salir del dispositivo.
- Búsqueda web privada en el móvil: el pack Qwen3-Embedding-0.6B + Qwen3-Reranker-0.6B permite indexar y recuperar resultados localmente, reduciendo la exposición de consultas a servicios externos.
- Accesibilidad en Android: el codificador de audio nativo facilita funciones de dictado, lectura de contenido o asistencia por voz para usuarios con discapacidad visual.
- Análisis de documentos y capturas en el dispositivo: el codificador de visión BF16 puede procesar capturas de pantalla o fotos de documentos para extraer información sin enviar datos a la nube.
- Clasificación y filtrado de contenido local: el modelo de embeddings puede usarse para agrupar o filtrar notas, mensajes o imágenes en el dispositivo.
- Prototipado de aplicaciones Android con IA local: el formato de packs tar versionados simplifica la distribución y actualización de modelos dentro de una app, útil para desarrolladores que quieran empaquetar modelos on-device.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: no disponible; el repositorio ocupa 8,4 GB en disco y está pensado para ejecución on-device en Android, por lo que el requisito real depende del pack descargado y de la cuantización interna no detallada.
- GPU recomendadas: no disponible; el destino declarado es Android on-device, no servidores con A100, H100 o RTX 4090.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: la aplicación Android Komonita (`com.komonita.ai`) como runtime principal; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible: la información proporcionada no incluye comparativas con otros modelos ni datos de rendimiento que permitan establecer una comparación rigurosa.

## Limitaciones y advertencias

- El repositorio contiene archivos de runtime empaquetados en tar, no pesos estándar en safetensors o GGUF; no es directamente utilizable fuera de la app Komonita sin desempaquetar y adaptar el formato.
- No se detallan parámetros totales, contexto, cuantizaciones ni idiomas, lo que impide evaluar su idoneidad para casos de uso concretos sin probarlo.
- La licencia Apache 2.0 permite uso comercial, pero los componentes subyacentes (Gemma 4 y Qwen3) pueden tener sus propias condiciones; conviene verificar la licencia de cada modelo original antes de redistribuir.
- Al ser un runtime on-device, el rendimiento dependerá fuertemente del hardware del dispositivo Android y de la gestión de memoria de la app.
- Riesgo de alucinación y sesgos: no disponible en la información proporcionada.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia pública de uso ni validación por parte de la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/DELIQuant/komonita-models
- Aplicación Komonita en Android: paquete `com.komonita.ai` (no se proporciona enlace directo en la información disponible)
