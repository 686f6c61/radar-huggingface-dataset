# mradermacher/gemma-4-12B-it-heretic-NSFW-ja-chat-GGUF

## Resumen

El modelo `gemma-4-12B-it-heretic-NSFW-ja-chat-GGUF` es una cuantización estática en formato GGUF, publicada por mradermacher, del modelo original `yukiworks/gemma-4-12B-it-heretic-NSFW-ja-chat`. Se trata de un derivado de la familia Gemma 4 de Google, afinado con SFT y modificado mediante técnicas de "abliteration" (eliminación de rechazos) que el autor etiqueta como heretic, uncensored, decensored y abliterated. El modelo conserva la arquitectura transformer de Gemma 4 con aproximadamente 11.907 millones de parámetros totales, lo que lo sitúa en la gama de 12B.

La relevancia de esta ficha radica en que ofrece una vía práctica para ejecutar un modelo de 12B en hardware de consumo mediante cuantizaciones GGUF (desde Q2_K hasta Q8_0), incluyendo un componente multimodal mmproj que sugiere capacidades de visión. El modelo está orientado a conversación, con soporte declarado para inglés y japonés, y está publicado bajo licencia Apache 2.0 según los metadatos del repositorio, aunque la model card enlaza a la licencia específica de Gemma 4 de Google, lo que introduce una ambigüedad relevante para uso comercial.

El interés actual reside en su naturaleza "decensored": el modelo ha sido modificado para reducir los rechazos de contenido, lo que lo hace atractivo para investigadores que estudian alineación, seguridad y comportamiento de modelos abliterated, así como para aplicaciones de rol conversacional sin filtros. No obstante, esta misma característica implica riesgos importantes de contenido NSFW y requiere evaluación cuidadosa antes de cualquier despliegue en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4), derivado multimodal con componente mmproj |
| Parametros totales | 11.907.350.576 (~11,9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, mmproj-f16, mmproj-Q8_0 |
| Idiomas soportados | en, ja (segun etiquetas de la model card) |
| Licencia | apache-2.0 (metadatos); la model card enlaza a la licencia de Gemma 4 de Google |
| Formato de pesos | GGUF (cuantizaciones estaticas); safetensors en el modelo base |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde a la familia Gemma 4 de Google, un transformer denso con aproximadamente 11,9 mil millones de parámetros. El modelo base `yukiworks/gemma-4-12B-it-heretic-NSFW-ja-chat` parte de un checkpoint instruct de Gemma 4, sobre el que se aplicó un ajuste supervisado (SFT) y posteriormente técnicas de abliteration para eliminar direcciones de rechazo en el espacio de activaciones. La presencia de archivos `mmproj` (proyección multimodal) en el repositorio indica que el modelo conserva capacidades de visión heredadas del checkpoint original, aunque la model card no detalla la composición del dataset de entrenamiento ni el número de tokens utilizados.

No se dispone de información sobre el volumen de datos de entrenamiento, la composición del corpus, ni si se emplearon técnicas de RLHF o DPO más allá del SFT declarado. La innovación técnica destacable es precisamente el proceso de abliteration, que modifica los pesos para suprimir la tendencia a rechazar peticiones, un enfoque habitual en la comunidad para estudiar alineación y comportamiento de modelos. El autor de la cuantización, mradermacher, emplea cuantizaciones estáticas (no imatrix) en este repositorio, y ofrece cuantizaciones con imatrix en un repositorio separado (`-i1-GGUF`).

## Capacidades

- Generación de texto conversacional multi-turno, con orientación a rol y diálogo.
- Capacidades multimodales (visión) heredadas del modelo base, evidenciadas por los archivos mmproj incluidos.
- Comportamiento "decensored": menor tasa de rechazos ante peticiones que un modelo instruct estándar rechazaría.
- Soporte de inglés y japonés según las etiquetas de la model card.
- Razonamiento y generación de código: no confirmado explícitamente en la información disponible; se asume herencia de Gemma 4 pero no está documentado.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades especiales (thinking mode, audio): no disponible.

## Casos de uso

- Investigación sobre alineación y abliteration: el modelo permite estudiar cómo la eliminación de direcciones de rechazo afecta al comportamiento conversacional, comparando respuestas con el checkpoint original de Gemma 4.
- Rol conversacional sin filtros: adecuado para aplicaciones de entretenimiento o narrativa interactiva donde se requiere un modelo que no rechace temáticas adultas, con las advertencias legales correspondientes.
- Despliegue en hardware de consumo: las cuantizaciones Q4_K_M (7,5 GB) permiten ejecutar el modelo en GPUs de 8-12 GB de VRAM mediante llama.cpp u Ollama, algo inviable con los pesos en fp16.
- Procesamiento de documentos con imágenes: el componente mmproj habilita tareas de descripción de imágenes o extracción de información visual en inglés y japonés.
- Evaluación comparativa de cuantizaciones: el repositorio ofrece un rango completo de cuantizaciones (Q2_K a Q8_0) que permite medir la degradación de calidad frente a tamaño, útil para calibrar pipelines de inferencia.
- Experimentación con modelos japoneses: para investigadores que necesitan un modelo conversacional en japonés con capacidades multimodales y sin restricciones de contenido.
- Prototipado de asistentes locales: integrable en aplicaciones de escritorio o servidores domésticos mediante llama.cpp, sin dependencia de APIs externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia según cuantización: Q2_K ~4,9 GB; Q3_K_M ~6,2 GB; Q4_K_S ~7,1 GB; Q4_K_M ~7,5 GB; Q5_K_M ~8,6 GB; Q6_K ~9,9 GB; Q8_0 ~12,8 GB. Añadir ~0,2-0,3 GB si se usa el componente mmproj multimodal.
- GPU recomendadas: RTX 3060 12 GB o RTX 4060 Ti 16 GB para cuantizaciones Q4-Q5; RTX 4090 24 GB para Q8_0 con contexto amplio; A100/H100 para despliegues con concurrencia o fp16.
- Cabe en GPU de consumo: sí, desde Q2_K en GPUs de 6-8 GB, y Q4_K_M de forma cómoda en 8-12 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui; vLLM y TGI no soportan GGUF de forma nativa (requerirían los safetensors del modelo base).
- Latencia y throughput estimados: no disponibles en la información proporcionada; dependerán de la GPU y del backend.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| gemma-4-12B-it-heretic-NSFW-ja-chat-GGUF (este) | ~11,9B | no disponible | apache-2.0 / Gemma 4 | GGUF | Decensored, multimodal, en/ja |
| yukiworks/gemma-4-12B-it-heretic-NSFW-ja-chat (base) | ~11,9B | no disponible | apache-2.0 / Gemma 4 | safetensors | Checkpoint original sin cuantizar |
| Gemma 4 12B instruct (oficial) | ~12B | no disponible | Gemma 4 license | safetensors, GGUF | Modelo alineado estándar, con rechazos |
| mradermacher/gemma-4-12B-it-heretic-NSFW-ja-chat-i1-GGUF | ~11,9B | no disponible | apache-2.0 / Gemma 4 | GGUF (imatrix) | Cuantizaciones ponderadas del mismo modelo |

## Limitaciones y advertencias

- El modelo ha sido sometido a abliteration, lo que elimina los mecanismos de rechazo y puede generar contenido NSFW, ofensivo o ilegal según la jurisdicción; no apto para menores ni para aplicaciones públicas sin moderación externa.
- Riesgo elevado de alucinación y de respuestas factualmente incorrectas, agravado por la eliminación de rechazos que en modelos alineados actúa como barrera ante peticiones dudosas.
- La licencia presenta ambigüedad: los metadatos indican apache-2.0, pero la model card enlaza a la licencia de Gemma 4 de Google, que impone restricciones de uso comercial y de redistribución; verificar antes de cualquier despliegue en producción.
- Idiomas documentados limitados a inglés y japonés; el rendimiento en castellano no está verificado y probablemente sea inferior.
- Longitud de contexto no documentada; no asumir ventanas largas sin pruebas empíricas.
- Las cuantizaciones de baja precisión (Q2_K, Q3_K_S) degradan notablemente la calidad; para producción se recomienda Q4_K_M o superior.
- El componente multimodal mmproj requiere backend compatible (llama.cpp con soporte de visión) y no está garantizado que funcione con todas las herramientas.
- Sin datos de benchmarks ni de evaluación de sesgos; no hay evidencia publicada sobre su comportamiento en tareas de razonamiento o código.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/gemma-4-12B-it-heretic-NSFW-ja-chat-GGUF
- Modelo base: https://huggingface.co/yukiworks/gemma-4-12B-it-heretic-NSFW-ja-chat
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/gemma-4-12B-it-heretic-NSFW-ja-chat-i1-GGUF
- Página de descargas del autor: https://hf.tst.eu/model#gemma-4-12B-it-heretic-NSFW-ja-chat-GGUF
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Análisis de cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
