# meetara-lab/meetara-embeddinggemma-2-gguf

## Resumen

meeTARA EmbeddingGemma 2 GGUF es un repositorio de cuantizaciones en formato GGUF del modelo de embeddings Google EmbeddingGemma 2, publicado por meeTARA Lab. No es un modelo de chat ni de generacion de texto: es un modelo de extraccion de caracteristicas (pipeline `feature-extraction`) disenado para mapear texto, imagenes, video y audio a un espacio vectorial compartido de 768 dimensiones para tareas de recuperacion (retrieval) y busqueda semantica.

El modelo base es Google EmbeddingGemma 2 (Apache-2.0, Google DeepMind), con 740 millones de parametros en su configuracion multimodal completa y una ventana de contexto de 8.000 tokens. Este repositorio ofrece tres artefactos: un backbone de texto cuantizado a Q4_K_M por meeTARA (173 MB, 271.002.648 parametros), un backbone Q8_0 reempaquetado sin cambios del oficial de ggml-org (310 MB) y un proyector multimodal Q8_0 (555 MB) que se empareja con el backbone Q8_0 para uso multimodal.

Su relevancia practica radica en que permite ejecutar un modelo de embeddings multilingue y multimodal de calidad en hardware modesto mediante llama.cpp, con un backbone de texto Q4_K_M de apenas 173 MB, lo que facilita el despliegue local de pipelines RAG sin GPU dedicada. No se ha realizado fine-tuning ni modificacion arquitectonica alguna sobre el modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo de embeddings; backbone de texto + proyector multimodal) |
| Parametros totales | 271.002.648 (backbone de texto en el repo); 740M en configuracion multimodal completa del modelo base |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.000 tokens (segun model card) |
| Tipos de cuantizacion | Q4_K_M (backbone de texto, cuantizado por meeTARA), Q8_0 (backbone de texto y proyector multimodal, reempaquetados del oficial) |
| Idiomas soportados | no disponible (la model card describe el modelo base como multilingue) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |
| Dimension del embedding | 768 |
| Tamano del repo | 1.0 GB |
| Libreria | llama.cpp |

## Arquitectura y entrenamiento

El modelo base, Google EmbeddingGemma 2, es un transformer de embeddings con 740M de parametros en su configuracion multimodal completa, que proyecta texto, imagenes, video y audio a un espacio de recuperacion compartido de 768 dimensiones. La arquitectura concreta (capas, cabezas de atencion, mecanismos de fusion multimodal) no se detalla en la informacion proporcionada; si se indica que el modelo base es de Google DeepMind y que el proyector multimodal se empareja con el backbone Q8_0 para uso multimodal.

Este repositorio no realiza entrenamiento ni fine-tuning: el archivo Q4_K_M se genero con `llama-quantize` a partir del GGUF BF16 oficial de ggml-org, y los archivos Q8_0 y el proyector son copias reempaquetadas sin recuantizacion del repo oficial `ggml-org/embeddinggemma-2-GGUF`. No se dispone de informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni si hubo RLHF/DPO en el modelo base.

## Capacidades

- Generacion de embeddings de texto en un espacio vectorial de 768 dimensiones para recuperacion y busqueda semantica.
- Capacidades multimodales (imagenes, video y audio) cuando se usa el backbone Q8_0 junto con el proyector `mmproj-meeTARA-embeddinggemma-2-Q8_0.gguf`.
- Modelo multilingue segun la model card del modelo base.
- Formateo asimetrico de tareas para retrieval: consulta como `task: search result | query: {query}` y documento como `title: {title} | text: {content}` (con `title: none` si no tiene titulo).
- Uso con llama.cpp y compatible con endpoints (tag `endpoints_compatible`).
- NO es un modelo de chat: no genera respuestas, no soporta tool calling, no hace razonamiento multi-paso ni agentes. La model card indica explicitamente que no incluye base de datos vectorial ni gestor de indices.

## Casos de uso

- RAG local en hardware modesto: el backbone Q4_K_M de 173 MB permite indexar documentos y conversaciones en un indice vectorial local y recuperar pasajes relevantes para pasarselos a un modelo de chat separado (por ejemplo, un modelo meeTARA), todo sin GPU dedicada.
- Busqueda semantica en corpus multilingues: el modelo base es multilingue y proyecta consultas y documentos al mismo espacio de 768 dimensiones, lo que permite recuperar documentos en un idioma a partir de consultas en otro.
- Recuperacion asimetrica de documentos: aplicando el formateo de tareas de la model card (consulta con `task: search result | query:` y documento con `title: ... | text: ...`), se puede construir un pipeline de retrieval de calidad sobre articulos, FAQ o documentacion tecnica.
- Memoria conversacional para asistentes: embeber turnos pasados de conversacion y recuperarlos por similitud coseno antes de llamar a un modelo de chat, aprovechando la ventana de 8.000 tokens del modelo para pasajes largos.
- Busqueda multimodal con el backbone Q8_0 y el proyector: indexar imagenes, video y audio junto a texto en un mismo espacio de recuperacion para escenarios como busqueda de capturas, clips o notas de voz.
- Deduplicacion y clustering de contenido: calcular embeddings de grandes lotes de textos o imagenes y agrupar por similitud coseno para detectar duplicados o clasificar contenido.
- Validacion de cuantizacion en dominio propio: comparar recall y similitud coseno del Q4_K_M frente a BF16/Q8_0 en un conjunto de pruebas propio antes de decidir el despliegue en produccion, tal como recomienda la model card.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni metricas de retrieval (MTEB u otras); unicamente recomienda validar el recall y la similitud coseno del Q4_K_M frente a BF16 o Q8_0 en un conjunto de pruebas especifico del dominio antes de usarlo en produccion.

## Requisitos de hardware

- VRAM estimada para inferencia: el backbone de texto Q4_K_M ocupa 173 MB en disco; el Q8_0 ocupa 310 MB y el proyector multimodal Q8_0 555 MB. El uso multimodal completo (Q8_0 + proyector) ronda 865 MB de pesos, mas el overhead de contexto (hasta 8.000 tokens) y el runtime de llama.cpp.
- GPU recomendadas: no disponible en la informacion proporcionada. Por tamano de pesos, cualquier GPU consumer moderna (por ejemplo, RTX 3060, RTX 4090) es sobradamente suficiente; el modelo cabe tambien en CPU.
- Cabe en consumer GPU: si, con amplio margen, en cualquier GPU con al menos 1-2 GB de VRAM libre para el modo texto y 2-3 GB para el modo multimodal.
- Opciones de despliegue: llama.cpp (libreria declarada del repo), y por el formato GGUF es compatible con el ecosistema habitual: Ollama, servidores compatibles con endpoints, etc. La descarga se realiza con `huggingface_hub` (`hf download`).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dimension embedding | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| meeTARA EmbeddingGemma 2 GGUF (este repo) | 271M (backbone de texto); 740M multimodal completo | 8.000 tokens | 768 | Apache-2.0 | GGUF (Q4_K_M, Q8_0) | Cuantizacion Q4_K_M propia + Q8_0 y proyector oficiales reempaquetados |
| google/embeddinggemma-2 | 740M (multimodal completo) | 8.000 tokens | 768 | Apache-2.0 | Pesos originales (BF16) | Modelo base de Google DeepMind |
| ggml-org/embeddinggemma-2-GGUF | no disponible | 8.000 tokens | 768 | Apache-2.0 | GGUF (BF16, Q8_0, proyector) | Conversion oficial de ggml-org; origen del Q4_K_M aqui publicado |

No se dispone de datos de rendimiento comparativo (benchmarks de retrieval) entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo: no responde preguntas ni produce texto; solo genera embeddings. Requiere un modelo de chat separado para construir un sistema RAG completo.
- No incluye base de datos vectorial ni gestor de indices; el usuario debe aportar el indice y el pipeline de recuperacion.
- La cuantizacion Q4_K_M puede degradar el recall y la similitud coseno frente a BF16 o Q8_0; la model card recomienda validarlo en un conjunto de pruebas de dominio propio antes de produccion.
- El proyector multimodal solo esta emparejado con el backbone Q8_0; para uso multimodal hay que descargar ambos archivos y no sirve con el Q4_K_M.
- Riesgo de sesgos y alucinacion: no disponible en la informacion proporcionada; al ser un modelo de embeddings, el riesgo de alucinacion se traslada al modelo de chat que consuma los pasajes recuperados.
- Idiomas soportados: no disponibles en los metadatos; la model card solo indica que el modelo base es multilingue.
- Licencia Apache-2.0: permite uso comercial, pero la model card enlaza tambien la licencia de Gemma (`gemma_4_license`) como referencia de atribucion; conviene revisar ambas antes de un despliegue comercial.
- La fecha de creacion del repositorio (2026-11-08) y el tag `gemma4` sugieren un modelo reciente; no hay historial de validacion independiente en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/meetara-lab/meetara-embeddinggemma-2-gguf
- Modelo base (Google): https://huggingface.co/google/embeddinggemma-2
- GGUF oficial de ggml-org: https://huggingface.co/ggml-org/embeddinggemma-2-GGUF
- Documentacion de Google: https://ai.google.dev/gemma/docs/embeddinggemma
- Busqueda de modelos Gemma: https://huggingface.co/models?search=embeddinggemma
- Aplicacion meeTARA: https://github.com/rbasina/meetara
- Space de meeTARA: https://huggingface.co/spaces/meetara-lab/meetara
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
