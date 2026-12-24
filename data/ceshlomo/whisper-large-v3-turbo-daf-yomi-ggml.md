# Ceshlomo/whisper-large-v3-turbo-daf-yomi-ggml

## Resumen

`Ceshlomo/whisper-large-v3-turbo-daf-yomi-ggml` es una conversión al formato GGML del modelo `portal-daf-yomi/whisper-large-v3-turbo`, un fine-tuning de Whisper large-v3-turbo desarrollado por Shai Engel y Portal HaDaf HaYomi para transcribir lecciones de Guemara en hebreo. El autor de este repositorio, Ceshlomo, no ha entrenado ningún modelo: únicamente ha empaquetado el checkpoint original como un único archivo `.bin` compatible con whisper.cpp y KolScribe, redondeando los pesos a la cuantización `q5_0` para reducir tamaño y latencia.

La relevancia del artefacto es de despliegue: permite ejecutar un modelo de reconocimiento automático de habla especializado en hebreo rabínico y discursivo sin depender de Python ni de un servidor de inferencia, gracias al formato GGML de whisper.cpp v1.9.2. El archivo ocupa 574 041 195 bytes (aproximadamente 0,6 GB), lo que lo hace viable en CPU, portátiles y máquinas con GPU modesta.

Es un modelo de nicho, con 0 descargas y 0 likes en el momento de redactar esta ficha, orientado a un caso de uso muy concreto: transcripción de audio en hebreo con marcas temporales obligatorias. La licencia es CC-BY-4.0, heredada del modelo original.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Whisper large-v3-turbo (encoder-decoder transformer con atención; Tunstall et al., OpenAI), convertido a GGML |
| Parámetros totales | No disponible en la información proporcionada (el archivo GGML cuantizado pesa 574 041 195 bytes) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (ventana de audio típica de Whisper large-v3-turbo; no especificada en la model card) |
| Tipos de cuantización | `q5_0` (redondeo de los pesos en la conversión) |
| Idiomas soportados | Hebreo (`he`); la model card recomienda fijar el idioma a hebreo |
| Licencia | CC-BY-4.0 |
| Formato de pesos | GGML (`.bin` para whisper.cpp); archivo `ggml-whisper-large-v3-turbo-daf-yomi-q5_0.bin` |

## Arquitectura y entrenamiento

El trabajo de conversión no introduce cambios arquitectónicos: parte de `portal-daf-yomi/whisper-large-v3-turbo`, que a su vez procede de `ivrit-ai/whisper-large-v3-turbo`, fine-tuning en hebreo del checkpoint `openai/whisper-large-v3-turbo`. La cadena de linaje declarada es `openai/whisper-large-v3-turbo` → `ivrit-ai/whisper-large-v3-turbo` → `portal-daf-yomi/whisper-large-v3-turbo`. La model card indica explícitamente que «no se entrenó nada: solo se cambió el formato del archivo y los números se redondearon a `q5_0`».

La conversión se realizó con `tools/whisper-ggml` de KolScribe y whisper.cpp v1.9.2. Una característica técnica destacable del modelo original es que está entrenado para emitir siempre marcas temporales y no ha aprendido a funcionar sin ellas: la model card advierte de que no debe usarse `--no-timestamps` y de que hay que fijar el idioma a hebreo. La etiqueta `timestamps-only` del repositorio refleja este comportamiento. No se dispone de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO del modelo original.

## Capacidades

- Reconocimiento automático de habla en hebreo, orientado a lecciones de Guemara y discurso rabínico.
- Producción obligatoria de marcas temporales por segmento; no está entrenado para transcribir sin timestamps.
- Segmentación temporal precisa del audio transcrito, apta para alinear la transcripción con el audio.
- Ejecución local mediante whisper.cpp v1.9.2 y KolScribe, sin servicios externos de inferencia.
- Análisis en CPU o GPU con el binario de whisper.cpp; no requiere Python en tiempo de ejecución.
- Configuración de idioma explícita (`he`); no se documenta soporte multilingüe en este fine-tuning.
- No se documentan capacidades de tool calling, agentes, visión, razonamiento multi-paso ni modo de pensamiento (etiquetas think); son modelos de ASR.

## Casos de uso

- Archivado de shiurim de Guemara: transcripción por lotes de grabaciones de audio en hebreo con timestamps por segmento, integrando la salida en una base de datos indexada para búsqueda posterior.
- Alineación audio-texto para edición: emplear las marcas temporales obligatorias para construir un editor de subtítulos o una vista sincronizada de la lección.
- Generación de subtítulos accesibles: uso en herramientas tipo KolScribe, que controla automáticamente la opción de timestamps, para publicar clases en vídeo con subtítulos hebreos.
- Despliegue en archivo comunitario sin GPU dedicada: el archivo `q5_0` de 0,6 GB se puede ejecutar en equipos modestos con whisper.cpp, lo que permite procesar el archivo completo de una yeshivá en local sin servicios en la nube.
- Anotación de corpus de investigación: transcripción de entrevistas o grabaciones en hebreo rabínico para estudios lingüísticos o de patrimonio oral, con marcas temporales para revisión manual.
- Integración en un pipeline de búsqueda de texto completo: transcribir todos los audios de un fondo y alimentar un índice (por ejemplo, Meilisearch o SOLR) para recuperar el minuto exacto en el que se menciona un término.
- Prototipado de herramientas de estudio personal: resúmenes o fichas generadas a partir de transcripciones que conservan la marca temporal para saltar al punto del audio relevante.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite a la página de los autores originales (`portal-daf-yomi/whisper-large-v3-turbo`) para las cifras de precisión y advierte de que, al haber sido medidas sobre los archivos originales, este archivo más pequeño puede ser algo menos preciso.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada; el archivo GGML `q5_0` pesa 574 041 195 bytes (aproximadamente 0,6 GB), por lo que el requisito de memoria es del orden de menos de 1 GB adicional de contexto y buffers de whisper.cpp.
- GPU recomendadas: no especificadas; por tamaño, cualquier GPU consumer reciente (RTX 3060, RTX 4060, RTX 4090) puede alojar el archivo, y es ejecutable en CPU con instrucciones AVX2 o ARM NEON.
- Cabe en GPU consumer: sí, el archivo es de 0,6 GB.
- Opciones de despliegue: whisper.cpp v1.9.2 (binario de referencia) y KolScribe, que usa la misma conversión; se debe fijar `--language he` y evitar `--no-timestamps`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Ceshlomo/whisper-large-v3-turbo-daf-yomi-ggml` | No disponible; archivo `q5_0` de 574 MB | No disponible | No publicado; remite a la página de los autores originales | CC-BY-4.0 | GGML para whisper.cpp y KolScribe |
| `portal-daf-yomi/whisper-large-v3-turbo` | No disponible en la información proporcionada | No disponible | Cifras de precisión publicadas por los autores originales | CC-BY-4.0 | Pesos Python (transformers), según linaje declarado |
| `openai/whisper-large-v3-turbo` | No disponible en la información proporcionada | No disponible | No disponible en esta ficha | No disponible | No disponible en esta ficha |
| `ivrit-ai/whisper-large-v3-turbo` | No disponible en la información proporcionada | No disponible | No disponible en esta ficha | No disponible | No disponible en esta ficha |

La comparación es limitada: no se dispone de cifras de rendimiento comparativas para el fine-tuning de Portal HaDaf HaYomi ni para los modelos de la cadena de linaje en la información proporcionada. La diferencia práctica entre esta versión y el modelo original es el formato de distribución (GGML `q5_0` frente a pesos transformador) y una posible pérdida menor de precisión por la cuantización.

## Limitaciones y advertencias

- Sesgos: no documentados por el autor; al ser un fine-tuning sobre audio de lecciones de Guemara en hebreo, la distribución de entrenamiento no representa otros dominios del hebreo ni de otras lenguas.
- Riesgo de alucinación: no evaluado en la model card; la obligatoriedad de las marcas temporales es una restricción de formato aprendida que puede producir segmentos incorrectos si se usan opciones no previstas.
- Restricción de configuración: la model card advierte de que no debe usarse `--no-timestamps` y de que hay que fijar el idioma a hebreo (`he`); usar otras opciones puede degradar la salida.
- Precisión: el archivo GGML está redondeado a `q5_0`, por lo que puede ser algo menos precisos que el modelo original.
- Licencia: CC-BY-4.0, heredada del modelo original; exige atribución. Los autores originales no participaron en esta conversión y no la avalan (la model card lo indica expresamente).
- Poca validación de la conversión: 0 descargas y 0 likes en el momento de redactar esta ficha; no se ha verificado la calidad de la cuantización `q5_0` en este repositorio.
- Reproducibilidad: la integridad del archivo se puede verificar con el SHA-256 `4a260828621a1d326bdcc546e1c4fa77ca92a979c86171a922010d3f1eb29cee`.
- Sin evidencia de rendimiento: no hay benchmarks propios para esta conversión; cualquier uso en producción debe medir precisión (WER) sobre audio representativo del caso de uso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ceshlomo/whisper-large-v3-turbo-daf-yomi-ggml
- Modelo base: https://huggingface.co/portal-daf-yomi/whisper-large-v3-turbo/tree/56d79eeb459ca5754644994e5efeffe5b13bc2e9
- whisper.cpp: https://github.com/ggml-org/whisper.cpp
- Licencia CC-BY-4.0: https://creativecommons.org/licenses/by/4.0/
- Otros enlaces (paper de Whisper, versión `ivrit-ai/whisper-large-v3-turbo`, repositorio de KolScribe): no disponibles en la información proporcionada.
