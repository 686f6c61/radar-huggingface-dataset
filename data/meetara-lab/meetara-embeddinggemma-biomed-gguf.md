# meetara-lab/meetara-embeddinggemma-biomed-gguf

## Resumen
meetara-embeddinggemma-biomed-gguf es una cuantización Q4_K_M del modelo de embeddings biomédicos google/embeddinggemma-biomed, realizada y empaquetada por meeTARA Lab. Incluye el backbone de texto cuantizado a Q4_K_M y Q8_0, y el proyector multimodal oficial. Su propósito es generar representaciones vectoriales para búsqueda y recuperación en dominios clínicos, historia clínica, literatura biomédica, imágenes médicas y datos de células únicas.

El modelo original, desarrollado por Google DeepMind, está construido sobre EmbeddingGemma 2 y tiene 271.002.648 parámetros. El repositorio de este derivado pesa aproximadamente 1.0 GB y está orientado a su uso con llama.cpp y Ollama o servidores compatibles. Es relevante ahora porque permite ejecutar en hardware más modesto un modelo de embeddings especializado en salud, aunque su licencia HAI-DEF impone restricciones de uso y redistribución.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Basada en EmbeddingGemma 2 (no se especifica el detalle arquitectónico concreto) |
| Parámetros totales | 271.002.648 |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q4_K_M y Q8_0 (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | health-ai-developer-foundations (HAI-DEF Terms of Use) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento
El modelo base es google/embeddinggemma-biomed, una adaptación biomédica de EmbeddingGemma 2 desarrollada por Google DeepMind. El derivado de meeTARA no modifica la arquitectura ni el entrenamiento: el backbone de texto Q4_K_M se obtiene mediante cuantización con llama.cpp a partir del GGUF BF16 oficial de ggml-org, mientras que el backbone Q8_0 y el proyector multimodal Q8_0 se reempaquetan sin recuantizar.

Al ser un modelo de extracción de características orientado a embeddings, no se detallan en la información disponible datos sobre volumen de entrenamiento, composición del conjunto de datos, RLHF o DPO. Tampoco se describen innovaciones técnicas específicas más allá de su adaptación al dominio biomédico y de la inclusión de un proyector multimodal para combinar texto e imagen.

## Capacidades
- Generación de embeddings de texto para recuperación biomédica y datos clínicos.
- Procesamiento multimodal de imágenes médicas mediante el proyector mmproj Q8_0.
- Extracción de características para búsqueda semántica y sistemas de recuperación.
- Soporte para flujos de trabajo con literatura biomédica, registros de salud electrónicos (EHR) y datos de células únicas serializados.
- Compatible con el ecosistema llama.cpp y ollama.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni thinking mode; este modelo está orientado a embeddings, no a generación de texto libre.

## Casos de uso
- Búsqueda semántica en literatura biomédica: generar embeddings de artículos y consultas para recuperar documentos relevantes con un modelo especializado en terminología médica.
- Búsqueda en registros de salud electrónicos: indexar notas clínicas y permitir consultas por similitud semántica en sistemas de información hospitalaria.
- Recuperación de imágenes médicas: usar el backbone Q8_0 junto con el proyector multimodal para construir índices vectoriales de imágenes y texto asociado.
- Análisis de datos de células únicas: serializar perfiles de expresión y recuperar muestras o grupos celulares similares mediante embeddings.
- Sistemas RAG para salud: suministrarragmentación y recuperación de contexto a un LLM generativo en pipelines de preguntas y respuestas clínicas, siempre con revisión profesional.
- Motor de búsqueda interna para equipos sanitarios: implementar búsqueda semántica sobre guías clínicas, protocolos y documentación interna con despliegue local mediante llama.cpp.
- Clasificación y agrupación de documentos clínicos: emplear los vectores obtenidos para clustering, deduplicación o etiquetado asistido de registros.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada para el backbone Q4_K_M: muy inferior a 1 GB para los pesos (173 MB en disco), con margen para activaciones y contexto; la etapa de embeddings requiere menos memoria que la generación autoregresiva.
- VRAM estimada para el backbone Q8_0: aproximadamente 310 MB en disco más overhead de ejecución.
- Proyector multimodal Q8_0: 555 MB en disco, necesario solo para casos multimodales.
- GPU recomendadas: cualquier GPU consumer reciente con al menos 4-8 GB de VRAM puede ejecutar el modelo sin problema; también funciona en CPU.
- Opciones de despliegue: llama.cpp, ollama, servidores de embeddings compatibles con llama.cpp y el ecosistema ggml.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| meetara-embeddinggemma-biomed-gguf | 271.002.648 | no disponible | HAI-DEF | GGUF | Hugging Face |
| google/embeddinggemma-biomed | 271.002.648 (según modelo base) | no disponible | HAI-DEF | no disponible | Hugging Face |
| ggml-org/embeddinggemma-biomed-GGUF | no disponible | no disponible | HAI-DEF | GGUF (BF16, Q8_0) | Hugging Face |

## Limitaciones y advertencias
- Este modelo es un sistema de embeddings, no un sistema de diagnóstico ni de respuesta médica; no debe utilizarse para tomar decisiones clínicas sin validación profesional.
- La cuantización Q4_K_M puede alterar la similitud coseno, el recall de recuperación y la calibración respecto al modelo BF16 y al Q8_0 oficial; el autor recomienda validar recall, calibración, equidad y seguridad clínica antes de usarlo.
- La licencia HAI-DEF impone restricciones de uso y redistribución; no es Apache-2.0 y la nota de licencia debe acompañar cualquier redistribución.
- No se dispone de información sobre idiomas soportados, longitud de contexto ni sesgos conocidos.
- El proyector multimodal solo debe emparejarse con el backbone Q8_0; no es necesario para embeddings de texto con Q4_K_M.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/meetara-lab/meetara-embeddinggemma-biomed-gguf
- Modelo base: https://huggingface.co/google/embeddinggemma-biomed
- GGUF oficial: https://huggingface.co/ggml-org/embeddinggemma-biomed-GGUF
- Documentación: https://developers.google.com/health-ai-developer-foundations/embeddinggemma-biomed
- Términos HAI-DEF: https://developers.google.com/health-ai-developer-foundations/terms
- Aplicación meeTARA: https://github.com/rbasina/meetara
- Space meeTARA: https://huggingface.co/spaces/meetara-lab/meetara
- llama.cpp: https://github.com/ggml-org/llama.cpp
