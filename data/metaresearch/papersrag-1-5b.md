# metaresearch/PapersRAG-1.5B

## Resumen

PapersRAG-1.5B es un sistema de generacion aumentada por recuperacion (RAG) orientado a literatura cientifica, publicado por metaresearch y construido sobre el modelo base Qwen/Qwen2.5-1.5B. El modelo combina un pipeline de recuperacion sobre resumenes de articulos de arXiv (categoria cs.CL) con un modelo generativo de 1.543.714.304 parametros afinado para responder preguntas usando exclusivamente el contexto recuperado.

El sistema resuelve el problema de la exploracion y consulta de literatura cientifica: dado un tema o tecnica, localiza articulos relevantes en su indice y genera respuestas fundamentadas en los resumenes recuperados. Su relevancia actual es limitada, ya que el repositorio esta archivado y el pipeline de actualizacion automatica fue retirado, con una instantanea final fechada el 31 de julio de 2026.

La arquitectura subyacente es Qwen2 (transformer denso) con 1.500 millones de parametros, licencia Apache 2.0 y soporte unicamente para ingles. El repositorio ocupa 80,8 GB, lo que sugiere que incluye artefactos adicionales del pipeline de recuperacion (embeddings, indices) mas alla de los pesos del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2) |
| Parametros totales | 1.543.714.304 (~1.5B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; el modelo base Qwen2.5-1.5B admite cuantizacion GGUF/AWQ/GPTQ en el ecosistema) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen2.5-1.5B |
| Tamano del repositorio | 80,8 GB |
| Pipeline | text-generation |
| Estado | Archivado (instantanea final: 31 de julio de 2026) |

## Arquitectura y entrenamiento

El modelo se construye como un fine-tuning de Qwen2.5-1.5B, un transformer denso de tipo decoder-only con atencion estandar y 1.500 millones de parametros. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset de ajuste ni si se emplearon tecnicas de RLHF o DPO en el proceso de alineamiento.

La innovacion principal no reside en la arquitectura del modelo generativo, sino en el pipeline de RAG que lo acompana, estructurado en cinco etapas: indexacion de resumenes de articulos troceados en fragmentos solapados y convertidos a embeddings densos; recuperacion de candidatos mediante un bi-encoder; reordenacion con un cross-encoder; generacion con Qwen2.5-1.5B usando el contexto seleccionado; y gestion de la respuesta mediante un umbral de confianza para evitar respuestas sin respaldo. El pipeline original estaba disenado para recuperar aproximadamente 100 articulos recientes por ejecucion diaria desde arXiv (cs.CL), proceso que ya no esta activo.

## Capacidades

- Generacion de texto y respuesta a preguntas sobre literatura cientifica indexada.
- Recuperacion aumentada sobre un indice de resumenes de arXiv (cs.CL) con reordenacion mediante cross-encoder.
- Respuestas fundamentadas en fuentes recuperadas, con umbral de confianza para abstenerse cuando no hay evidencia suficiente.
- Consulta de articulos por tecnica, tema o hallazgo descrito en el resumen.
- Soporte de conversacion multi-turno (tag "conversational").
- Capacidad multilingue limitada al ingles.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Revision de literatura tecnica: un investigador pregunta que articulos abordan una tecnica concreta de NLP y el sistema recupera los resumenes relevantes y sintetiza una respuesta con las referencias del indice.
- Exploracion de temas de investigacion: dado un area como RAG o evaluacion de modelos, el pipeline devuelve los articulos mas relacionados y describe los enfoques encontrados en sus resumenes.
- Asistente de documentacion interna para equipos de I+D: integrado en un chat interno, permite consultar rapidamente el estado del arte archivado sin salir del entorno de trabajo.
- Filtrado y triaje de articulos: el modelo puede resumir y clasificar resumenes recuperados para priorizar lecturas antes de una revision manual.
- Busqueda semantica sobre corpus cientifico propio: el pipeline (bi-encoder + cross-encoder + generacion) puede reutilizarse como plantilla para indexar y consultar otros corpus de resumenes en ingles.
- Prototipado de sistemas RAG: por su tamano reducido (1.5B) y licencia Apache 2.0, sirve como base para experimentar con arquitecturas de recuperacion y reordenacion en entornos con recursos limitados.
- Soporte a la escritura de revisiones: el modelo puede generar borradores de secciones relacionadas citando los articulos recuperados del indice archivado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 3-3,5 GB para los pesos del modelo (1,54 mil millones de parametros), mas overhead de contexto y KV cache.
- Cuantizacion en 8 bits: aproximadamente 1,7-2 GB de VRAM; en 4 bits: aproximadamente 1-1,5 GB.
- GPU recomendadas: cualquier GPU consumer con 6 GB o mas (RTX 3060, RTX 4060, RTX 4070, RTX 4090) es suficiente para el modelo generativo; para el pipeline completo de recuperacion (bi-encoder, cross-encoder e indice) se recomienda al menos 8-12 GB.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna con 6 GB o mas.
- Opciones de despliegue: vLLM, llama.cpp, Ollama, TGI y transformers. El pipeline RAG requiere ademas un almacen de vectores y los componentes de recuperacion del repositorio.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PapersRAG-1.5B | 1,5B | No disponible | RAG sobre arXiv (cs.CL), archivado | Apache 2.0 | Hugging Face (538 descargas, 9 likes) |
| Qwen2.5-1.5B (base) | 1,5B | 32.768 tokens (segun especificaciones del modelo base) | LLM generalista | Apache 2.0 | Hugging Face |
| Qwen2.5-1.5B-Instruct | 1,5B | 32.768 tokens | LLM generalista con instrucciones | Apache 2.0 | Hugging Face |

La comparativa se limita al modelo base y su variante instruct, ya que no se dispone de informacion sobre otros sistemas RAG especializados en literatura cientifica de tamano comparable. PapersRAG-1.5B anade el pipeline de recuperacion y el ajuste para preguntas sobre resumenes de arXiv, pero pierde la actualizacion continua y no documenta mejoras de rendimiento frente al base.

## Limitaciones y advertencias

- El repositorio esta archivado: el pipeline de indexacion y actualizacion automatica fue retirado y la instantanea final es del 31 de julio de 2026, por lo que no incorpora articulos posteriores.
- El sistema trabaja exclusivamente con resumenes indexados de arXiv (cs.CL), no con el contenido completo de los articulos; las respuestas estan limitadas a lo que aparece en esos resumenes.
- Solo soporta ingles, lo que restringe su uso en consultas o corpus en castellano.
- Riesgo de alucinacion: aunque el pipeline usa un umbral de confianza para abstenerse, el modelo generativo puede producir afirmaciones no respaldadas por el contexto recuperado.
- No se han publicado benchmarks que permitan verificar la calidad de las respuestas frente al modelo base.
- No se documentan sesgos especificos, pero al estar entrenado sobre arXiv cs.CL hereda los sesgos de la literatura cientifica publicada en esa categoria.
- La licencia Apache 2.0 permite uso comercial, pero el estado archivado y la ausencia de mantenimiento suponen un riesgo para despliegues en produccion.
- El tamano del repositorio (80,8 GB) es desproporcionado respecto a los pesos del modelo, lo que implica requisitos de almacenamiento considerables para el pipeline completo.

## Enlaces

- Hugging Face: https://huggingface.co/metaresearch/PapersRAG-1.5B
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B
- Fuente de datos: arXiv (categoria cs.CL)
