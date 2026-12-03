# mradermacher/OCC-RAG-2B-GGUF

## Resumen

OCC-RAG-2B-GGUF es la versión cuantizada en formato GGUF del modelo occ-ai/OCC-RAG-2B, un modelo de lenguaje de aproximadamente 1.880 millones de parámetros (1.881.825.088 según los pesos en safetensors) especializado en tareas de generación aumentada por recuperación (RAG) y question answering fundamentado (grounded QA). La cuantización la ha realizado mradermacher, un perfil conocido en Hugging Face por publicar versiones GGUF de modelos open source para su uso con llama.cpp y herramientas compatibles. El modelo base está publicado bajo licencia Apache 2.0 y declara soporte para inglés y ruso.

El modelo se distribuye con etiquetas que indican su orientación a RAG, grounded-qa y salida estructurada (structured-output), lo que sugiere que está diseñado para responder preguntas apoyándose en contexto recuperado y para generar respuestas en formatos estructurados. El repositorio incluye tanto cuantizaciones estándar (Q2_K a Q8_0, además de f16) como suplementos multimodales (mmproj), lo que apunta a capacidades de procesamiento de visión en el modelo base, aunque la información disponible no detalla la arquitectura interna ni los datos de entrenamiento.

La relevancia de esta ficha radica en que ofrece una vía práctica para desplegar un modelo pequeño y especializado en RAG en hardware de consumo, con cuantizaciones desde 1,1 GB hasta 2,1 GB, lo que lo hace accesible para entornos con recursos limitados. No obstante, la información pública disponible es escasa: no se han publicado detalles sobre arquitectura, contexto, datos de entrenamiento ni benchmarks en la documentación proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: occ-ai/OCC-RAG-2B; etiquetas indican transformers) |
| Parametros totales | 1.881.825.088 (~1,88 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, IQ4_XS, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16; además mmproj-Q8_0 y mmproj-f16 (suplementos multimodales) |
| Idiomas soportados | inglés (en), ruso (ru) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo base occ-ai/OCC-RAG-2B en la documentación proporcionada. Las etiquetas del repositorio indican que se trata de un modelo basado en transformers, con aproximadamente 1,88 mil millones de parámetros, y que está orientado a tareas de RAG, grounded QA y salida estructurada. No se especifica si emplea atención lineal, decodificación especulativa u otras innovaciones técnicas.

Tampoco se han publicado datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO u otras fases de alineación. La presencia de archivos mmproj (suplementos multimodales) sugiere que el modelo base incorpora capacidades de visión, pero no se detalla cómo se integraron ni qué datos multimodales se utilizaron. La cuantización realizada por mradermacher es de tipo estático (quantize_version: 2, output_tensor_quantised: 1) y se ofrece también una variante con cuantización ponderada/imatrix en el repositorio mradermacher/OCC-RAG-2B-i1-GGUF.

## Capacidades

- Generación de texto y respuesta a preguntas fundamentadas en contexto recuperado (grounded QA), según las etiquetas del modelo.
- Soporte de salida estructurada (structured-output), útil para generar respuestas en formatos como JSON u otros esquemas.
- Capacidades multimodales: el repositorio incluye archivos mmproj, lo que indica soporte de entrada de imágenes en el modelo base, aunque no se detalla su alcance.
- Soporte multilingüe limitado a inglés y ruso según la model card.
- No se documenta soporte explícito de tool calling, function calling ni razonamiento multi-paso en la información disponible.
- No se documenta un modo de razonamiento (thinking mode) ni capacidades de audio.

## Casos de uso

- Sistemas de pregunta-respuesta sobre documentación corporativa: el modelo puede recibir fragmentos recuperados de una base de conocimiento y generar respuestas fundamentadas, aprovechando su especialización en grounded QA y su pequeño tamaño para despliegues en entornos con recursos limitados.
- Generación de respuestas estructuradas en pipelines de extracción de datos: gracias a su soporte de salida estructurada, puede emplearse para transformar texto no estructurado en JSON u otros formatos consumibles por sistemas posteriores.
- Asistentes de atención al cliente con base de conocimiento: al estar orientado a RAG, puede integrarse en un flujo donde se recuperan artículos de ayuda y el modelo redacta la respuesta, con la ventaja de que las cuantizaciones Q4_K_M (1,4 GB) caben en GPUs de consumo.
- Procesamiento de documentos con imágenes: la presencia de suplementos mmproj permite abordar tareas de comprensión de documentos escaneados o capturas, combinando texto e imagen en un mismo pipeline.
- Despliegue en edge o entornos con poca VRAM: las cuantizaciones Q2_K y Q3_K_S (1,1 GB) permiten ejecutar el modelo en dispositivos con memoria muy limitada, como mini-PC o GPUs integradas, para tareas de RAG ligero.
- Prototipado rápido de aplicaciones RAG en local: con llama.cpp u Ollama, un desarrollador puede probar flujos de recuperación y generación sin depender de APIs externas, usando la cuantización Q8_0 (2,1 GB) para mayor calidad.
- Soporte bilingüe inglés-ruso en herramientas internas: para organizaciones que operan en ambos idiomas, el modelo puede emplearse en tareas de resumen o QA sobre corpus en esas lenguas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,1 GB para Q2_K/Q3_K_S, 1,3-1,4 GB para Q4_K_S/IQ4_XS/Q4_K_M, 1,5 GB para Q5_K_S/Q5_K_M, 1,7 GB para Q6_K, 2,1 GB para Q8_0 y 3,9 GB para f16. Añadir ~0,5-0,8 GB si se usa el suplemento multimodal mmproj.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM para cuantizaciones bajas; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son válidas, aunque para un modelo de este tamaño las GPUs de consumo son suficientes.
- Cabe en GPU de consumo: sí, en la mayoría de GPUs modernas con 4 GB o más de VRAM; las cuantizaciones Q2_K a Q4_K_M caben incluso en GPUs integradas con memoria compartida.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; el modelo base es compatible con transformers y endpoints_compatible según las etiquetas.
- Latencia y throughput estimados: no disponibles en la información proporcionada; al ser un modelo de ~1,9B parámetros, se espera una latencia baja en GPUs de consumo, pero no se aportan cifras concretas.

## Comparativa con modelos similares

No se dispone de información suficiente para establecer una comparativa rigurosa con modelos de la misma categoría (RAG/grounded QA de ~2B parámetros). Se indica "no disponible" para los campos que requerirían datos de benchmarks o especificaciones del modelo base que no se han publicado en la documentación proporcionada.

| Modelo | Parámetros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| OCC-RAG-2B-GGUF | ~1,88B | no disponible | Apache 2.0 | GGUF |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La información pública sobre el modelo base es muy escasa: no se detallan arquitectura, contexto, datos de entrenamiento ni benchmarks, lo que dificulta evaluar su calidad real.
- Riesgo de alucinación inherente a los modelos de lenguaje; aunque está orientado a grounded QA, no se documentan mecanismos específicos de mitigación.
- Cobertura lingüística limitada a inglés y ruso; no se garantiza un rendimiento adecuado en castellano u otros idiomas.
- Las cuantizaciones de baja precisión (Q2_K, Q3_K_S) pueden degradar la calidad de forma notable; se recomienda Q4_K_M o superior para producción.
- La licencia Apache 2.0 permite uso comercial, pero se debe verificar la licencia del modelo base y de los datos de entrenamiento originales, no detallados en la información disponible.
- El repositorio tiene un tamaño de 19,2 GB debido a la multiplicidad de cuantizaciones; conviene descargar solo el archivo necesario.
- No se documenta soporte de tool calling ni de agentes, por lo que no debe asumirse para pipelines que requieran estas capacidades.
- Los archivos mmproj indican capacidades multimodales, pero no se especifica su alcance ni calidad; su uso en producción requeriría validación adicional.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/OCC-RAG-2B-GGUF
- Modelo base: https://huggingface.co/occ-ai/OCC-RAG-2B
- Licencia del modelo base: https://huggingface.co/occ-ai/OCC-RAG-2B/blob/main/LICENSE
- Cuantizaciones ponderadas/imatrix: https://huggingface.co/mradermacher/OCC-RAG-2B-i1-GGUF
- Página de descargas del autor: https://hf.tst.eu/model#OCC-RAG-2B-GGUF
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de modelos del autor: https://huggingface.co/mradermacher/model_requests
- Gráfico comparativo de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
