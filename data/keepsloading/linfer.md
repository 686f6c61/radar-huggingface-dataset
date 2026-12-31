# keepsloading/Linfer

## Resumen

Linfer es una familia de checkpoints en formato GGUF publicada por el usuario `keepsloading` en Hugging Face, con licencia Apache 2.0 y etiquetada para uso conversacional y como endpoint compatible. El repositorio principal, `keepsloading/Linfer`, actúa en la práctica como un índice de la colección: el autor ha trasladado cada variante a repositorios separados (Linfer-1B, Linfer-4B y Linfer-9B) para que cada uno muestre su tamaño exacto y sus metadatos de arquitectura en el Hub. La model card no describe el modelo en sí, sino que enlaza a esos tres repositorios y a la colección `keepsloading/linfer-6b368e8fa32f935748f3f808`.

El repo original declara 1.080.632.832 parámetros en los metadatos del Hub y un tamaño de 3,5 GB, lo que es coherente con el checkpoint de 1B en cuantización Q4_K_M (fichero `linfer-1b-v3.Q4_K_M.gguf`) documentado en Linfer-1B. Las otras dos variantes se construyen sobre modelos base de terceros: Linfer-4B parte de `Qwen/Qwen3.5-4B` y Linfer-9B de `Qwen/Qwen3.5-9B`, ambas con soporte de visión mediante el fichero `mmproj-F16.gguf` del proyecto original. Linfer-1B parte de `openbmb/MiniCPM5-1B` y es solo texto.

Es relevante ahora por dos motivos: primero, porque agrupa en un mismo formato (GGUF) y una misma licencia permisiva (Apache 2.0) tres escalas de modelo que cubren desde inferencia en CPU o GPU de consumo hasta despliegues con capacidades multimodales; segundo, porque el estado del repo matriz ha cambiado y cualquier integración que apunte a `keepsloading/Linfer` debe migrarse a los repositorios individuales. La información pública disponible sobre entrenamiento, datos y benchmarks es muy escasa: la model card no incluye ninguno de esos detalles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (se infiere transformer decoder-only por los modelos base citados: MiniCPM5-1B y Qwen3.5) |
| Parámetros totales | 1.080.632.832 en el repo matriz; las variantes 4B y 9B no detallan su conteo exacto en la información disponible |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | GGUF Q4_K_M (Linfer-1B y Linfer-4B), IQ4_XS (Linfer-9B); `mmproj-F16.gguf` para el proyector de visión en 4B y 9B |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura de Linfer ni un proceso de entrenamiento propio. Lo único documentado es que cada variante se apoya en un modelo base identificado en la model card: `openbmb/MiniCPM5-1B` para Linfer-1B (solo texto) y `Qwen/Qwen3.5-4B` y `Qwen/Qwen3.5-9B` para Linfer-4B y Linfer-9B, respectivamente. En las variantes 4B y 9B la capacidad de visión se añade mediante el proyector `mmproj-F16.gguf` del proyecto upstream.

No se publican datos sobre número de tokens de entrenamiento, composición del dataset, uso de RLHF o DPO, ni innovaciones técnicas como decodificación especulativa o atención lineal. Tampoco se aclara si Linfer consiste en ajuste fino, destilación, cuantización o simplemente reempaquetado de los modelos base; la denominación de los ficheros (`linfer-1b-v3`, `linfer-4b-v1`, `linfer-9b-v4`) sugiere iteraciones sucesivas, pero el contenido de cada iteración no está documentado.

## Capacidades

- Generación de texto conversacional, según la etiqueta `conversational` del repositorio.
- Razonamiento y matemáticas: no disponible (la model card no lo detalla).
- Generación de código: no disponible (la model card no lo detalla).
- Visión: disponible en Linfer-4B y Linfer-9B mediante el proyector `mmproj-F16.gguf`; Linfer-1B es explícitamente solo texto.
- Tool calling / function calling: no disponible.
- Agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (el campo de idiomas está vacío en los metadatos del Hub).
- Modo de razonamiento explícito o etiquetas think: no disponible.
- Compatibilidad con endpoints: sí, según la etiqueta `endpoints_compatible` del Hub.

## Casos de uso

- Inferencia local en portátiles o equipos sin GPU dedicada: Linfer-1B en Q4_K_M ocupa del orden de 1 GB, por lo que se puede ejecutar con llama.cpp u Ollama en CPU con latencias interactivas para tareas de chat simple.
- Asistentes conversacionales integrados en aplicaciones de escritorio: el formato GGUF y la licencia Apache 2.0 permiten distribuir el modelo embebido en el binario de una aplicación sin restricciones de redistribución.
- Clasificación y resumen de documentos en el borde: con Linfer-1B se pueden procesar textos cortos en local para etiquetado, extracción de entidades o resúmenes, evitando enviar datos a la nube.
- Descripción de imágenes en entornos con GPU de consumo: Linfer-4B con `mmproj-F16.gguf` permite análisis de capturas, extracción de texto de imágenes o generación de descripciones para accesibilidad en una RTX 3060 o superior.
- Razonamiento multimodal de mayor calidad: Linfer-9B en IQ4_XS está pensado para casos que requieren más capacidad, como preguntas sobre diagramas técnicos o comparación de imágenes, siempre que se disponga de GPU con 6-8 GB de VRAM.
- Servidores compatibles con la API de OpenAI: la etiqueta `endpoints_compatible` indica que los repositorios se pueden exponer detrás de endpoints tipo OpenAI, útil para prototipar un backend de chat o de visión sin cambiar el código cliente.
- Evaluación comparativa de cuantizaciones: al ofrecer Q4_K_M e IQ4_XS sobre modelos base distintos, la colección sirve para medir el impacto de la cuantización en calidad y rendimiento antes de fijar una configuración de producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (orientativa, calculada a partir del tamaño de los ficheros y de la cuantización, no publicada por el autor):
  - Linfer-1B Q4_K_M: aproximadamente 0,8-1,2 GB de VRAM o RAM.
  - Linfer-4B Q4_K_M: aproximadamente 2,5-3,5 GB de VRAM, más el proyector de visión si se usa.
  - Linfer-9B IQ4_XS: aproximadamente 5-6 GB de VRAM, más el proyector de visión si se usa.
- GPU recomendadas: no disponibles en la documentación. Por tamaño de fichero, Linfer-1B y Linfer-4B caben en GPU de consumo (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090); Linfer-9B en IQ4_XS cabe en GPU de 8 GB o superiores. No se indica ningún requisito para A100 o H100.
- Cabe en GPU de consumo: sí, las tres variantes, en las cuantizaciones indicadas.
- Opciones de despliegue: el formato GGUF es compatible con llama.cpp, Ollama y servidores derivados; la etiqueta `endpoints_compatible` apunta a despliegue como endpoint. No se menciona vLLM ni TGI en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Origen | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Linfer-1B | keepsloading (base MiniCPM5-1B) | 1.080.632.832 | no disponible | Apache 2.0 | GGUF | Solo texto |
| Linfer-4B | keepsloading (base Qwen3.5-4B) | no disponible | no disponible | Apache 2.0 | GGUF | Visión con mmproj-F16 |
| Linfer-9B | keepsloading (base Qwen3.5-9B) | no disponible | no disponible | Apache 2.0 | GGUF | Visión con mmproj-F16 |
| Modelos base upstream (MiniCPM5-1B, Qwen3.5-4B, Qwen3.5-9B) | openbmb / Qwen | según upstream | según upstream | según upstream | safetensors y GGUF | No se detallan en la información proporcionada |

No se dispone de datos de rendimiento que permitan una comparativa cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- El repositorio `keepsloading/Linfer` ha sido reemplazado por repositorios separados; las integraciones que apunten al ID original deben migrarse a `Linfer-1B`, `Linfer-4B` o `Linfer-9B` para obtener los metadatos y ficheros correctos.
- La model card no documenta datos de entrenamiento, composición del dataset ni proceso de alineación, por lo que no es posible evaluar sesgos conocidos ni el riesgo de alucinación más allá de lo esperable en modelos de este tamaño.
- No se especifica la longitud de contexto soportada, lo que impide planificar tareas de contexto largo.
- No se listan idiomas soportados; no hay garantía de calidad en castellano ni en otras lenguas distintas del inglés.
- Las cuantizaciones Q4_K_M e IQ4_XS introducen pérdida de precisión respecto a los pesos originales, especialmente en tareas de razonamiento y matemáticas; no se han publicado mediciones de esa pérdida.
- La licencia Apache 2.0 cubre el repositorio, pero las condiciones de los modelos base (MiniCPM5 y Qwen3.5) deben verificarse por separado antes de un uso comercial.
- El modelo tiene 0 descargas y 1 like en el momento de la consulta, sin señales de validación por parte de la comunidad ni de terceros.
- No hay información sobre soporte de tool calling ni de agentes, por lo que no debe asumirse su funcionamiento en pipelines que dependan de esas capacidades.

## Enlaces

- Repositorio principal: https://huggingface.co/keepsloading/Linfer
- Repositorio Linfer-1B: https://huggingface.co/keepsloading/Linfer-1B
- Repositorio Linfer-4B: https://huggingface.co/keepsloading/Linfer-4B
- Repositorio Linfer-9B: https://huggingface.co/keepsloading/Linfer-9B
- Colección Linfer: https://huggingface.co/collections/keepsloading/linfer-6b368e8fa32f935748f3f808
- Modelo base de Linfer-1B: https://huggingface.co/openbmb/MiniCPM5-1B
- Modelo base de Linfer-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Modelo base de Linfer-9B: https://huggingface.co/Qwen/Qwen3.5-9B
