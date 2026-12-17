# litert-community/embeddinggemma-biomed-text-270m-litert-lm

## Resumen

`litert-community/embeddinggemma-biomed-text-270m-litert-lm` es una conversión al formato LiteRT-LM del modelo de embeddings `google/embeddinggemma-biomed`, una variante de 270 millones de parámetros de EmbeddingGemma especializada en texto biomédico y sanitario. El modelo original lo desarrolla Google, mientras que esta conversión la mantiene la comunidad `litert-community` para su ejecución on-device mediante el runtime LiteRT-LM de Google.

El modelo resuelve el problema de generar representaciones vectoriales (embeddings) densas de textos clínicos y biomédicos en dispositivos con recursos limitados, sin necesidad de enviar datos sensibles a servidores externos. Es relevante ahora porque permite desplegar búsqueda semántica, deduplicación de registros clínicos o clasificación de notas médicas en local, algo crítico en un dominio con requisitos estrictos de privacidad como el sanitario.

La ficha se basa únicamente en la información pública disponible en Hugging Face; no se han publicado detalles adicionales sobre arquitectura interna, datos de entrenamiento ni benchmarks en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de embeddings basado en transformer, segun el modelo base EmbeddingGemma) |
| Parametros totales | 270M (indicado en el nombre del modelo) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (formato LiteRT-LM; el modelo base aparece como cuantizado en los tags) |
| Idiomas soportados | ingles (en) |
| Licencia | health-ai-developer-foundations (etiquetada como "other" en Hugging Face) |
| Formato de pesos | LiteRT-LM (libreria `litert-lm`; tamano del repo 0,5 GB) |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna en la documentación proporcionada. Por el nombre y el pipeline (`feature-extraction`), se trata de un modelo encoder de embeddings de 270 millones de parámetros derivado de `google/embeddinggemma-biomed`, que a su vez parte de la familia EmbeddingGemma de Google. El tag `hai-def` sugiere que el modelo base se ha ajustado o adaptado bajo el marco Health AI Developer Foundations de Google.

Esta versión concreta es una conversión de formato: el modelo original se ha transformado a LiteRT-LM para permitir inferencia on-device con el runtime LiteRT de Google. No se han publicado en la información disponible datos sobre número de tokens de entrenamiento, composición del dataset, uso de RLHF/DPO ni innovaciones técnicas específicas de esta conversión.

## Capacidades

- Generación de embeddings de texto para tareas de `feature-extraction` (representaciones vectoriales densas).
- Especialización en dominio biomédico y sanitario (tags `medical`, `biomedical`, `healthcare`).
- Ejecución on-device mediante LiteRT-LM, pensada para dispositivos con recursos limitados.
- Soporte de idioma inglés únicamente.
- No se ha documentado soporte de tool calling, agentes, visión, audio ni modo de razonamiento en la información disponible.
- No es un modelo generativo de texto: su salida son vectores, no tokens.

## Casos de uso

- Búsqueda semántica en historiales clínicos: indexar notas médicas en inglés y recuperar documentos relevantes por similitud vectorial, ejecutando la inferencia en local para no exponer datos de pacientes.
- Deduplicación de registros sanitarios: generar embeddings de informes o fichas de pacientes y detectar duplicados o near-duplicates mediante similitud coseno, útil en procesos de integración de bases de datos hospitalarias.
- Clasificación y enrutado de consultas médicas: usar los embeddings como entrada de un clasificador ligero que asigne tickets o consultas a especialidades o niveles de urgencia.
- Búsqueda en literatura biomédica: construir un índice vectorial de resúmenes o artículos en inglés para recuperación semántica en herramientas de revisión bibliográfica.
- Sistemas de recomendación de contenido sanitario: calcular similitud entre descripciones de síntomas, tratamientos o guías clínicas para sugerir recursos relacionados.
- Filtrado y moderación en plataformas de salud: detectar mensajes semánticamente cercanos a contenido no deseado o a temas sensibles mediante comparación con embeddings de referencia.
- Integración en aplicaciones móviles de salud: al ejecutarse con LiteRT-LM, el modelo puede embeberse en apps Android o dispositivos edge que necesiten búsqueda semántica sin conexión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Con 270M de parámetros, la inferencia en fp16 requeriría del orden de 0,5-0,6 GB de memoria; en formatos cuantizados de LiteRT-LM el consumo sería menor, pero no se han publicado cifras concretas.
- GPU recomendadas: no disponible. El objetivo declarado del formato LiteRT-LM es la ejecución on-device (CPU, NPU o GPU integrada en móviles y dispositivos edge), no GPU de centro de datos.
- Cabe en GPU consumer: previsiblemente sí, dado el tamaño del modelo, aunque no se han publicado requisitos oficiales.
- Opciones de despliegue: runtime LiteRT-LM (librería indicada en Hugging Face). No se ha documentado soporte para vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `litert-community/embeddinggemma-biomed-text-270m-litert-lm` | 270M | no disponible | Biomédico (ingles) | health-ai-developer-foundations | Gated en Hugging Face |
| `google/embeddinggemma-biomed` (modelo base) | no disponible | no disponible | Biomédico | no disponible en esta ficha | Hugging Face (modelo base) |
| EmbeddingGemma (familia general de Google) | no disponible | no disponible | General | no disponible en esta ficha | Hugging Face |

No se dispone de datos suficientes en la información proporcionada para comparar rendimiento numérico con alternativas como E5, BGE o MedCPT.

## Limitaciones y advertencias

- Solo soporta inglés; no se ha documentado rendimiento en castellano ni en otros idiomas.
- Es un modelo de embeddings, no un generador: no debe usarse para responder preguntas ni para tareas generativas.
- Acceso restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargar los pesos.
- Licencia `health-ai-developer-foundations`: es una licencia específica para IA sanitaria; conviene revisar sus términos antes de cualquier uso comercial o clínico.
- Riesgo de sesgos y de alucinación no evaluado en la información disponible; en dominio sanitario, los embeddings pueden reflejar sesgos de los datos clínicos de entrenamiento.
- No se han publicado benchmarks ni evaluaciones de rendimiento, por lo que no se puede validar su calidad frente a alternativas.
- Al ser una conversión comunitaria (`litert-community`), no está respaldada oficialmente por Google más allá del modelo base.
- No se ha documentado la longitud máxima de secuencia soportada, lo que limita planificar su uso con documentos clínicos largos.

## Enlaces

- Hugging Face: https://huggingface.co/litert-community/embeddinggemma-biomed-text-270m-litert-lm
- Modelo base: https://huggingface.co/google/embeddinggemma-biomed
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
