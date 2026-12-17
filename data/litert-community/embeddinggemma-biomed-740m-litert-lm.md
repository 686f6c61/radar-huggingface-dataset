# litert-community/embeddinggemma-biomed-740m-litert-lm

## Resumen

EmbeddingGemma-Biomed 740M en formato LiteRT-LM es la conversión para dispositivos del modelo de embeddings `google/embeddinggemma-biomed`, publicada por la comunidad `litert-community`. Se trata de un modelo de extracción de características (feature-extraction) especializado en dominio biomédico y sanitario, derivado de la familia EmbeddingGemma de Google y cuantizado para ejecutarse en el runtime LiteRT-LM (antes TensorFlow Lite) en hardware de consumo, móvil o embebido.

El modelo resuelve el problema de generar representaciones vectoriales densas de textos clínicos y biomédicos (informes, historiales, literatura científica, notas de paciente) directamente en el dispositivo, sin depender de APIs en la nube. Esto es relevante para aplicaciones sanitarias con requisitos de privacidad y cumplimiento normativo, donde enviar datos de pacientes a servidores externos no es viable.

Con 740 millones de parámetros y una ventana de contexto que no se detalla en la información disponible, el modelo se distribuye bajo la licencia `health-ai-developer-foundations` con acceso restringido (gated), lo que exige aceptar condiciones específicas antes de la descarga. Su tamaño de repositorio es de 1,5 GB, coherente con pesos cuantizados para inferencia en dispositivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (encoder) para generación de embeddings; detalles internos no disponibles |
| Parametros totales | 740M (según el nombre del modelo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (formato LiteRT-LM cuantizado; nivel exacto no especificado) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | `health-ai-developer-foundations` (acceso restringido / gated) |
| Formato de pesos | LiteRT-LM (`.litertlm`), derivado de `google/embeddinggemma-biomed` |

## Arquitectura y entrenamiento

El modelo es una conversión a LiteRT-LM de `google/embeddinggemma-biomed`, un modelo de embeddings de la familia EmbeddingGemma orientado a dominio biomédico. La arquitectura subyacente es de tipo encoder transformer, diseñada para producir representaciones vectoriales de frases o documentos, no para generación autoregresiva. La información proporcionada no detalla el número de capas, dimensiones de embedding, cabezas de atención ni la longitud máxima de secuencia.

No se dispone de datos sobre el corpus de entrenamiento (número de tokens, composición del dataset biomédico, proporción de literatura científica frente a notas clínicas) ni sobre si se aplicaron técnicas de ajuste como contrastive learning, RLHF o DPO. Tampoco se documentan innovaciones técnicas específicas de la conversión LiteRT-LM, más allá de la propia cuantización orientada a inferencia en dispositivo. Los tags indican soporte multimodal en el modelo base, pero la información disponible no especifica qué modalidades adicionales al texto se conservan en esta conversión.

## Capacidades

- Generación de embeddings densos para textos biomédicos y clínicos en inglés.
- Extracción de características (pipeline `feature-extraction`), apta para búsqueda semántica y recuperación.
- Ejecución en dispositivo mediante el runtime LiteRT-LM, sin necesidad de conexión a red.
- Soporte declarado de multimodalidad en los tags del modelo base (detalles no disponibles).
- Capacidad multilingüe limitada al inglés según el campo `language`.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso, al no ser un modelo generativo conversacional.

## Casos de uso

- Búsqueda semántica en literatura biomédica: indexar artículos y guías clínicas como vectores y recuperar los fragmentos más relevantes para una consulta en lenguaje natural, ejecutando el modelo localmente en el dispositivo del investigador.
- Recuperación aumentada en aplicaciones clínicas: usar los embeddings para alimentar un sistema RAG sobre protocolos hospitalarios sin exponer datos de pacientes a servicios externos.
- Agrupación y deduplicación de notas clínicas: calcular embeddings de registros y aplicar clustering para detectar duplicados o agrupar casos similares en estudios retrospectivos.
- Clasificación de documentos sanitarios: entrenar un clasificador ligero sobre los vectores generados para categorizar informes, recetas o resultados de laboratorio.
- Asistente de triaje en aplicaciones móviles: comparar la descripción de síntomas del usuario con una base vectorial de condiciones y recomendaciones, todo en el dispositivo.
- Búsqueda en historiales electrónicos: permitir consultas semánticas sobre registros médicos locales respetando requisitos de privacidad y residencia de datos.
- Filtrado de literatura para revisiones sistemáticas: ordenar por similitud semántica miles de resúmenes para priorizar la lectura manual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el repositorio ocupa 1,5 GB, por lo que se espera un consumo de memoria en el entorno de 1-2 GB para inferencia cuantizada en LiteRT-LM.
- GPU recomendadas: no disponible; el formato LiteRT-LM está orientado a aceleradores móviles (GPU/NPU de Android) y CPU, no a GPUs de datacenter.
- Compatibilidad con GPU de consumo: no confirmada en la información disponible; el despliegue típico es en dispositivos móviles o embebidos.
- Opciones de despliegue: runtime LiteRT-LM (Android, Linux, macOS según soporte del runtime); no se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| embeddinggemma-biomed-740m-litert-lm (este) | 740M | No disponible | health-ai-developer-foundations (gated) | LiteRT-LM, acceso restringido |
| google/embeddinggemma-biomed | No disponible | No disponible | health-ai-developer-foundations | Modelo base en Hugging Face |
| EmbeddingGemma (generalista) | No disponible | No disponible | No disponible | Hugging Face |

La comparativa se limita al modelo base y a la familia EmbeddingGemma; no se dispone de datos de rendimiento ni de contexto para establecer comparaciones cuantitativas con alternativas como E5, BGE o MedCPT.

## Limitaciones y advertencias

- Acceso restringido: requiere aceptar las condiciones de la licencia `health-ai-developer-foundations` en Hugging Face antes de la descarga.
- Licencia específica de dominio sanitario: las condiciones de uso comercial y clínico deben revisarse; no es una licencia permisiva estándar (Apache/MIT).
- Solo inglés: no se declara soporte de castellano ni de otros idiomas.
- Riesgo de alucinación no aplica directamente al ser un modelo de embeddings, pero los vectores pueden reflejar sesgos del corpus biomédico de entrenamiento.
- Al ser una conversión cuantizada a LiteRT-LM, puede haber pérdida de precisión frente al modelo base `google/embeddinggemma-biomed`; no se documenta la magnitud de esa degradación.
- No se especifica la longitud máxima de secuencia, lo que limita planificar su uso con documentos largos.
- Uso clínico: no debe emplearse como herramienta diagnóstica sin validación regulatoria adicional.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/litert-community/embeddinggemma-biomed-740m-litert-lm
- Modelo base: https://huggingface.co/google/embeddinggemma-biomed
- LiteRT-LM (runtime): no disponible en la información proporcionada
- Paper / blog: no disponible en la información proporcionada
