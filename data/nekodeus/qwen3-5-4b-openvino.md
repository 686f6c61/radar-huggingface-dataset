# Nekodeus/qwen3.5-4b-openvino

## Resumen

Qwen3.5-4B OpenVINO es una conversión al formato OpenVINO IR del modelo multimodal Qwen/Qwen3.5-4B, publicada por el usuario Nekodeus. Se trata de un modelo de lenguaje y visión (image-text-to-text) de 4.000 millones de parámetros, cuantizado en INT8 mediante NNCF y exportado con `optimum-intel` en un entorno sin GPU. El resultado es un artefacto de aproximadamente 5 GB que puede ejecutarse en hardware de consumo con 8 GB de VRAM o incluso en CPU.

La relevancia de esta ficha radica en que empaqueta un VLM de la familia Qwen3.5 en un formato optimizado para inferencia en hardware modesto mediante OpenVINO, lo que facilita su despliegue en entornos de borde, portátiles y servidores sin aceleradores dedicados. La conversión incluye submodelos separados para lenguaje, MTP (multi-token prediction), embeddings de texto y de visión, además de tokenizador y detokenizador.

No obstante, la información publicada por el autor es muy limitada: no se detallan datos de entrenamiento, benchmarks, idiomas soportados ni la longitud de contexto. Esta ficha refleja únicamente lo que consta en la model card y en los metadatos del repositorio, marcando como "no disponible" todo aquello que no se ha publicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3_5ForConditionalGeneration), con submodelo de lenguaje, MTP, embeddings de texto y de visión; convertido a OpenVINO IR |
| Parametros totales | 4B |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 weight-only (NNCF); activaciones tal como se trazan |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | OpenVINO IR (submodelos: language, MTP, text embeddings, vision embeddings +pos +merger, tokenizer, detokenizer) |
| Tamano del repositorio | ~1,1 GB (metadatos del repo); ~5,0 GB segun la model card para el conjunto de artefactos |
| Tarea | image-text-to-text (vision-language) |
| Libreria | openvino / optimum-intel |
| Versiones de conversion | optimum-intel 2.4.0, openvino 2026.5.1, transformers 5.15.1 |

## Arquitectura y entrenamiento

La model card identifica el modelo base como `Qwen/Qwen3.5-4B`, con clase `Qwen3_5ForConditionalGeneration`, lo que corresponde a un modelo multimodal de la familia Qwen3.5 que combina un submodelo de lenguaje con un codificador de visión y un módulo de fusión (merger). La conversión a OpenVINO separa explícitamente los componentes en submodelos: lenguaje, MTP (multi-token prediction), embeddings de texto, embeddings de visión (con posición y merger), tokenizador y detokenizador. Esta separación es típica de las exportaciones multimodales de `optimum-intel` y permite ejecutar cada etapa del pipeline de forma independiente en el runtime de OpenVINO.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni sobre si el modelo base empleó RLHF, DPO u otras técnicas de alineación. Tampoco se documentan innovaciones técnicas específicas más allá de la presencia del submodelo MTP, que sugiere soporte de predicción multi-token en el modelo base. La cuantización aplicada es weight-only INT8 mediante NNCF, manteniendo las activaciones en el tipo con el que fueron trazadas, lo que reduce el peso del modelo sin alterar el grafo de activaciones.

## Capacidades

- Generación de texto y razonamiento conversacional, heredadas del modelo base Qwen3.5-4B.
- Comprensión de imágenes y respuesta en texto (image-text-to-text): descripción de imágenes, respuesta a preguntas visuales y diálogo multimodal.
- Procesamiento de conversaciones multi-turno mediante plantilla de chat (`chat_template.jinja` incluida).
- Soporte de tool calling / function calling: no documentado en la model card; no disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado; no disponible.
- Capacidades multilingües: no documentadas; no disponible.
- Modo thinking u otras capacidades especiales: no documentadas; no disponible.

## Casos de uso

- Descripción automática de imágenes en catálogos o archivos: el modelo recibe una imagen y genera una descripción textual; su tamaño de 4B y su formato INT8 permiten ejecutarlo en un portátil o en un servidor sin GPU para procesar lotes de imágenes.
- Asistencia visual en aplicaciones de escritorio: integración mediante OpenVINO GenAI (`VLMPipeline`) en herramientas locales que necesitan responder preguntas sobre capturas de pantalla o documentos escaneados sin enviar datos a la nube.
- Accesibilidad: generación de descripciones de imágenes para lectores de pantalla en tiempo real, aprovechando la inferencia en CPU o en GPU de consumo con 8 GB de VRAM.
- Moderación y etiquetado de contenido visual: clasificación y anotación de imágenes en pipelines internos, con la ventaja de que el modelo se ejecuta en hardware modesto y la licencia Apache 2.0 permite uso comercial.
- Prototipado de asistentes multimodales: uso del ejemplo de `optimum-intel` con `OVModelForImageTextToText` para validar rápidamente flujos de chat con imagen y texto antes de escalar a modelos mayores.
- Despliegue en entornos de borde o sin conectividad: al caber en 8 GB de VRAM y poder ejecutarse en CPU con OpenVINO, es adecuado para dispositivos con recursos limitados donde no se dispone de aceleradores dedicados.
- Investigación y evaluación de cuantización: sirve como referencia para comparar el comportamiento del modelo base frente a su versión INT8 en tareas de visión-lenguaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 5 GB para el conjunto de artefactos en INT8, según la model card; cabe en GPUs de 8 GB.
- GPU recomendadas: no especificadas por el autor; por tamaño, es viable en GPUs de consumo con 8 GB o más (por ejemplo, RTX 3060 Ti, RTX 4060 Ti, RTX 4070) y en GPUs de datacenter (A100, H100) sin problema de memoria.
- CPU: la conversión se realizó en un kernel de Kaggle solo con CPU, y la model card menciona ejecución con `VLMPipeline` en "CPU", por lo que la inferencia en CPU es un escenario soportado.
- Opciones de despliegue: `optimum-intel` (`OVModelForImageTextToText`), OpenVINO GenAI (`ov::genai::VLMPipeline`). No se documentan vLLM, llama.cpp, Ollama ni TGI para este artefacto.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3.5-4B OpenVINO (este) | 4B | no disponible | OpenVINO IR INT8 | Apache 2.0 | Conversion optimizada para CPU/GPU modesta |
| Qwen/Qwen3.5-4B (base) | 4B | no disponible | safetensors (presumible) | no disponible en esta ficha | Modelo original sin cuantizar |
| Otros VLM de ~4B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone de información suficiente para establecer una comparativa cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos del modelo base ni del proceso de cuantización.
- Riesgo de alucinación inherente a los modelos generativos; no se han publicado evaluaciones específicas para esta conversión.
- Longitud de contexto e idiomas soportados no documentados; no se debe asumir un contexto largo ni cobertura multilingüe sin verificación.
- La cuantización INT8 weight-only puede degradar ligeramente la calidad respecto al modelo base; no se han publicado comparativas de calidad.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el mismo día (2026-12-13), por lo que no hay validación comunitaria ni historial de uso.
- El tamaño del repositorio en metadatos (~1,1 GB) no coincide con el tamaño indicado en la model card (~5,0 GB); conviene verificar los artefactos antes de desplegar.
- Aunque la licencia es Apache 2.0, se recomienda revisar la licencia del modelo base Qwen3.5-4B para confirmar compatibilidad en uso comercial.
- No se documenta soporte de tool calling, agentes ni modo thinking; no asumir estas capacidades en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Nekodeus/qwen3.5-4b-openvino
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Documentación de optimum-intel: no disponible en la informacion proporcionada
- Documentación de OpenVINO GenAI: no disponible en la informacion proporcionada
- Paper o blog del modelo base: no disponible en la informacion proporcionada
