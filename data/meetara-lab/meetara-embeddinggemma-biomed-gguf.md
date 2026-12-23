# meetara-lab/meetara-embeddinggemma-biomed-gguf

## Resumen

meeTARA EmbeddingGemma for Biomedicine GGUF es una redistribución cuantizada del modelo de embeddings biomédicos de Google DeepMind, `google/embeddinggemma-biomed`, orientado a tareas de recuperación de información (retrieval) en el ámbito clínico, registros electrónicos de salud (EHR), literatura biomédica, imágenes médicas y datos de célula única serializados. El repositorio, publicado por meeTARA Lab, no introduce cambios de arquitectura ni fine-tuning: empaqueta una versión Q4_K_M generada con llama.cpp a partir del GGUF BF16 oficial de ggml-org, junto con el backbone Q8_0 y el proyector multimodal oficiales sin recuantizar.

El modelo base se construye sobre EmbeddingGemma 2 y expone un pipeline de `feature-extraction`: su función es producir representaciones vectoriales (embeddings) para búsqueda semántica y recuperación aumentada por generación (RAG), no generar texto. Con 271.002.648 parámetros en los pesos completos y un repositorio de 1,0 GB, la variante Q4_K_M reduce el backbone de texto a 173 MB, lo que permite ejecutar embeddings biomédicos en hardware modesto mediante llama.cpp.

Su relevancia actual radica en que facilita el despliegue local y de bajo coste de recuperación semántica especializada en salud, un caso de uso con requisitos estrictos de privacidad y gobernanza. La licencia no es abierta en sentido laxo: se rige por los Health AI Developer Foundations Terms of Use de Google, con restricciones de uso y política de usos prohibidos que deben respetarse en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de embeddings (EmbeddingGemma 2), pipeline `feature-extraction`; no disponible el detalle interno de capas |
| Parametros totales | 271.002.648 (metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (backbone de texto, generado por meeTARA) y Q8_0 (backbone de texto y proyector multimodal, reempaquetados del oficial) |
| Idiomas soportados | No disponible |
| Licencia | `health-ai-developer-foundations` (Health AI Developer Foundations Terms of Use; no es Apache-2.0) |
| Formato de pesos | GGUF (llama.cpp) |
| Dimension de embedding | No disponible |
| Tamano de los ficheros | Q4_K_M: 173 MB; Q8_0: 310 MB; proyector multimodal Q8_0: 555 MB |
| Modelo base | `google/embeddinggemma-biomed` |
| Libreria | llama.cpp |

## Arquitectura y entrenamiento

El artefacto es una derivación cuantizada del modelo `google/embeddinggemma-biomed` de Google DeepMind, que a su vez se apoya en EmbeddingGemma 2. La model card no documenta el número de capas, la dimensión de los embeddings, la longitud máxima de secuencia ni los detalles del dataset de entrenamiento o del proceso de adaptación biomédica; únicamente indica que el modelo está orientado a recuperación sobre texto clínico, EHR, literatura biomédica, imagen médica y datos de célula única serializados.

El proceso de producción de este repositorio es explícito y verificable: el backbone de texto Q4_K_M se obtuvo ejecutando `llama-quantize` sobre el GGUF BF16 oficial de `ggml-org/embeddinggemma-biomed-GGUF` con el método Q4_K_M, sin fine-tuning ni modificación de arquitectura. El backbone Q8_0 y el proyector multimodal `mmproj` son reempaquetados exactos de los artefactos oficiales, sin recuantización. El repositorio incluye `SHA256SUMS.txt` y `provenance.json` para verificación de integridad y trazabilidad. No se mencionan técnicas como decodificación especulativa, atención lineal ni procesos de RLHF/DPO, que en cualquier caso no aplican a un modelo de embeddings.

## Capacidades

- Generación de embeddings de texto para búsqueda semántica y recuperación de información (pipeline `feature-extraction`).
- Recuperación especializada en dominios biomédicos: texto clínico, registros electrónicos de salud, literatura científica y datos de célula única serializados.
- Capacidad multimodal (texto e imagen médica) cuando se combina el backbone Q8_0 con el proyector `mmproj` Q8_0; el backbone Q4_K_M es solo texto.
- Integración con llama.cpp y ecosistemas compatibles con GGUF para inferencia local.
- No es un modelo generativo: no produce texto, no soporta tool calling ni function calling, y no dispone de modo de razonamiento ni etiquetas think.
- Soporte multilingüe: no disponible en la información proporcionada.

## Casos de uso

- Búsqueda semántica en literatura biomédica: indexar artículos y guías clínicas con el backbone Q4_K_M (173 MB) y recuperar fragmentos relevantes por similitud coseno en un servidor modesto, sin depender de APIs externas.
- RAG sobre registros electrónicos de salud: generar embeddings de notas clínicas para alimentar un sistema de recuperación aumentada que asista a profesionales, manteniendo los datos dentro de la infraestructura hospitalaria gracias al despliegue local con llama.cpp.
- Recuperación multimodal en imagen médica: emparejar el backbone Q8_0 con el proyector `mmproj` Q8_0 para construir un índice conjunto de informes radiológicos e imágenes, permitiendo búsquedas cruzadas texto-imagen.
- Búsqueda de datos de célula única: vectorizar descripciones y metadatos serializados de experimentos de single-cell para localizar conjuntos de datos comparables en repositorios internos.
- Sistemas de preguntas y respuestas clínicas: usar los embeddings como capa de recuperación previa a un LLM generador, reduciendo alucinaciones al fundamentar las respuestas en documentos recuperados.
- Deduplicación y agrupación de documentos clínicos: calcular similitudes entre informes o protocolos para detectar duplicados y clusterizar contenido por temática en pipelines de curación de datos.
- Despliegue en entornos con recursos limitados: la variante Q4_K_M de 173 MB permite ejecutar recuperación semántica en CPU o en GPUs de gama baja, útil para prototipos y entornos de investigación con presupuesto reducido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el backbone Q4_K_M ocupa 173 MB en disco y el Q8_0 310 MB; la memoria en tiempo de ejecución es del orden de unos cientos de megabytes, aunque no se proporcionan cifras oficiales de VRAM.
- GPU recomendadas: no disponible en la información proporcionada; por tamaño, el modelo es apto para GPUs consumer de gama baja y para ejecución en CPU.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con al menos 1 GB de memoria libre, dado el tamaño de los ficheros; no se especifican modelos concretos.
- Opciones de despliegue: llama.cpp (librería declarada), con los ficheros GGUF; el repositorio está marcado como `endpoints_compatible`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| meeTARA EmbeddingGemma Biomed GGUF (este) | 271.002.648 | No disponible | GGUF (Q4_K_M, Q8_0) | HAI-DEF Terms of Use | Cuantización Q4_K_M de terceros; incluye proyector multimodal Q8_0 reempaquetado |
| google/embeddinggemma-biomed | No disponible | No disponible | Pesos originales de Google | HAI-DEF Terms of Use | Modelo base oficial; referencia para validar recall y similitud coseno |
| ggml-org/embeddinggemma-biomed-GGUF | No disponible | No disponible | GGUF (BF16, Q8_0) | HAI-DEF Terms of Use | Conversión oficial; origen del Q4_K_M de este repositorio |

La diferencia principal frente a los dos anteriores es la disponibilidad de una variante Q4_K_M de 173 MB generada por un tercero, útil cuando el espacio o el ancho de banda son limitados. La model card recomienda validar recall de recuperación, similitud coseno, calibración, equidad y seguridad clínica frente a las variantes BF16 y Q8_0 oficiales antes de usar la cuantización en producción.

## Limitaciones y advertencias

- Licencia restrictiva: se rige por los Health AI Developer Foundations Terms of Use, no por Apache-2.0; el uso y la distribución están sujetos a las HAI-DEF Use Restrictions y a la Prohibited Use Policy, y el aviso y los términos deben acompañar cualquier redistribución.
- La cuantización Q4_K_M es una derivación de terceros no validada oficialmente por Google; puede degradar la calidad de los embeddings respecto al BF16 y al Q8_0.
- La model card exige validar recall de recuperación, similitud coseno, calibración, equidad y seguridad clínica antes de su uso; no debe asumirse equivalencia con el modelo original.
- Riesgo de sesgo y de errores en contextos clínicos: al ser un modelo biomédico aplicado a salud, los fallos de recuperación pueden tener consecuencias graves; se recomienda supervisión humana.
- No es un modelo generativo: no debe usarse para producir texto, responder preguntas directamente ni ejecutar herramientas.
- El backbone Q4_K_M no soporta multimodalidad; para imagen médica es necesario el Q8_0 con el proyector `mmproj`.
- Longitud de contexto, idiomas soportados y dimensión de embedding no están documentados en la información disponible.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que carece de validación comunitaria visible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/meetara-lab/meetara-embeddinggemma-biomed-gguf
- Modelo base de Google: https://huggingface.co/google/embeddinggemma-biomed
- GGUF oficial: https://huggingface.co/ggml-org/embeddinggemma-biomed-GGUF
- Documentación de Google: https://developers.google.com/health-ai-developer-foundations/embeddinggemma-biomed
- Términos HAI-DEF: https://developers.google.com/health-ai-developer-foundations/terms
- Aplicación meeTARA: https://github.com/rbasina/meetara
- Space de meeTARA: https://huggingface.co/spaces/meetara-lab/meetara
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Búsqueda de modelos Gemma: https://huggingface.co/models?search=embeddinggemma
