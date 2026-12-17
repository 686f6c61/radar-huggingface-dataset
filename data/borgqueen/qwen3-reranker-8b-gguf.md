# BorgQueen/Qwen3-Reranker-8B-GGUF

## Resumen

Qwen3-Reranker-8B-GGUF es una cuantización comunitaria en formato GGUF Q8_0 del modelo Qwen/Qwen3-Reranker-8B, publicado por el usuario BorgQueen. Se trata de un modelo de reranking de texto (pipeline `text-ranking`) que puntúa pares consulta-documento para ordenar candidatos por relevancia descendente, pensado para integrarse en pipelines de recuperación (RAG) donde una primera fase de búsqueda vectorial o léxica devuelve un conjunto amplio de documentos y se necesita una segunda fase de reordenación más precisa.

El modelo base tiene 7.567.320.064 parámetros (aproximadamente 7,57 mil millones) y una arquitectura derivada de Qwen3, con una cabeza clasificadora de dos filas (`yes`/`no`) que permite calcular la relevancia como `sigmoid(logit_yes - logit_no)`. La conversión a Q8_0 reduce el peso a unos 8,05 GB (8.047.130.112 bytes), lo que facilita su despliegue en entornos con memoria limitada frente al checkpoint BF16 original.

Su relevancia actual radica en que ofrece una alternativa cuantizada de un reranker de 8B con licencia Apache 2.0, orientada a desarrolladores que quieren ejecutar reranking de calidad en infraestructura propia sin depender de APIs externas. No obstante, se trata de una cuantización de comunidad sin fine-tuning adicional y con validación limitada, por lo que debe evaluarse con cautela antes de usarla en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3 con cabeza clasificadora de dos filas (reranker) |
| Parametros totales | 7.567.320.064 (aproximadamente 7,57B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0 (bloques de 32 con escala FP16 compartida); 254 matrices Q8_0 y 145 vectores FP32 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo Qwen3-Reranker-8B-Borg-Q8_0.gguf, 8.047.130.112 bytes) |

## Arquitectura y entrenamiento

El modelo es una cuantización directa del checkpoint BF16 de Qwen/Qwen3-Reranker-8B, sin fine-tuning adicional ni cambios en los pesos entrenados. La arquitectura subyacente corresponde a la familia Qwen3, un transformer decoder-only adaptado para tareas de ranking mediante una cabeza clasificadora de dos filas que puntúa la probabilidad de que un documento sea relevante para una consulta dada.

La conversión a GGUF Q8_0 cuantiza las matrices de pesos en bloques de 32 con una escala FP16 compartida, conservando 254 matrices Q8_0 y 145 vectores FP32. Un detalle técnico importante es que la conversión retiene únicamente las dos filas de la cabeza del modelo de lenguaje usadas para el ranking (`yes`, token ID 9693; `no`, token ID 2152) y omite el resto de filas del vocabulario. El tensor clasificador se denomina `cls.output.weight`. La relevancia se calcula como `sigmoid(logit_yes - logit_no)`, equivalente a la probabilidad de `yes` bajo un softmax de dos clases.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base empleó RLHF o DPO; esos datos corresponden al modelo original de Qwen y no se detallan en la información proporcionada.

## Capacidades

- Reranking de texto: puntúa pares consulta-documento y devuelve una puntuación de relevancia para ordenar candidatos.
- Clasificación binaria de relevancia mediante la cabeza de dos filas (`yes`/`no`).
- Integración en pipelines de recuperación de información (RAG) como segunda fase de ordenación.
- Compatible con endpoints (`endpoints_compatible` según los tags del repositorio).
- Capacidad conversacional declarada en los tags del Hub (`conversational`).
- No se documentan capacidades de generación de texto libre, código, matemáticas, visión, audio, tool calling ni agentes; el modelo está especializado en ranking.

## Casos de uso

- Reranking en pipelines RAG: tras una búsqueda vectorial o léxica que devuelve decenas de fragmentos, el modelo puntúa cada par consulta-fragmento y reordena los resultados para que los más relevantes pasen al generador de respuestas. Es adecuado porque su cabeza clasificadora está entrenada específicamente para estimar relevancia consulta-documento.
- Búsqueda empresarial sobre documentación interna: se usa como etapa de reordenación sobre los resultados de un motor de búsqueda para mejorar la precisión de los primeros puestos, reduciendo el ruido antes de mostrar resultados al usuario.
- Filtrado de candidatos en sistemas de recomendación de contenido textual: dado un interés expresado como consulta, el modelo puntúa artículos, noticias o fichas y permite seleccionar los más afines.
- Evaluación de calidad de conjuntos de datos de recuperación: el modelo puede puntuar pares consulta-documento anotados para estimar la coherencia de un corpus o detectar ejemplos mal etiquetados.
- Despliegue en entornos con memoria limitada: al estar cuantizado en Q8_0 (unos 8 GB), puede ejecutarse en infraestructura propia con GPUs de gama media-alta, evitando el coste de APIs externas de reranking.
- Prototipado de sistemas de preguntas y respuestas sobre bases documentales: combinado con un retriever ligero, permite construir un pipeline completo de QA extractivo o generativo en local.
- Clasificación de relevancia en moderación o curación de contenidos: el score de relevancia puede usarse como señal auxiliar para priorizar revisiones humanas sobre documentos candidatos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La única validación reportada por el autor es una comprobación local con un cargador personalizado de vLLM en Windows, en la que el modelo ordenó primero el documento pretendido para ocho consultas de ejemplo con cuatro candidatos cada una. El propio autor advierte que esta prueba no establece paridad de benchmarks con el modelo BF16 original. Para evaluaciones formales debe consultarse la model card del modelo base Qwen/Qwen3-Reranker-8B.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo GGUF Q8_0 ocupa 8.047.130.112 bytes (aproximadamente 8,05 GB), por lo que se necesita algo más de 8 GB de VRAM o memoria unificada para cargar los pesos, más overhead de contexto y activaciones.
- GPU recomendadas: no hay recomendaciones oficiales en la información disponible; por tamaño, GPUs con 16 GB o más (RTX 4080, RTX 4090, A10, L4) permiten cargar el modelo con margen para el contexto. GPUs de 8 GB pueden ser insuficientes o muy ajustadas.
- Cabe en consumer GPU: sí, en GPUs de gama alta con 16 GB o más (por ejemplo RTX 4080/4090); en GPUs de 8 GB el margen es mínimo o inexistente.
- Opciones de despliegue: el autor menciona un cargador personalizado de vLLM para Windows; al ser GGUF, es compatible con runtimes que soporten Qwen3 reranking con clasificador GGUF de dos filas (por ejemplo llama.cpp). No se documentan otras opciones como Ollama o TGI para este archivo concreto.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3-Reranker-8B-GGUF (Q8_0, BorgQueen) | 7,57B | No disponible | GGUF Q8_0 (~8,05 GB) | Apache 2.0 | Cuantización comunitaria sin fine-tuning; validación limitada |
| Qwen/Qwen3-Reranker-8B (BF16 original) | 7,57B | No disponible | Safetensors BF16 | Apache 2.0 | Modelo base oficial de Qwen; evaluación publicada por los autores |
| Otros rerankers de la familia Qwen3 (tamaños menores) | No disponible | No disponible | No disponible | Apache 2.0 (según familia) | Alternativas de menor tamaño para entornos más restrictivos |

No se dispone de datos suficientes en la información proporcionada para comparar rendimiento numérico con alternativas concretas como BGE-Reranker o Cohere Rerank.

## Limitaciones y advertencias

- Es una cuantización comunitaria (BorgQueen), no oficial de Qwen; la calidad puede diferir del checkpoint BF16 original.
- La validación reportada es muy limitada (8 consultas con 4 candidatos) y el propio autor indica que no establece paridad de benchmarks con BF16.
- La conversión omite las filas del vocabulario no usadas para ranking y retiene solo las filas `yes`/`no`; un cargador de generación estándar que espere un `output.weight` completo necesitará un adaptador de reranking.
- Riesgo de alucinación no aplica directamente al ser un modelo de ranking, pero las puntuaciones de relevancia pueden ser poco calibradas si el runtime no aplica correctamente la fórmula `sigmoid(logit_yes - logit_no)`.
- No se documentan sesgos conocidos ni idiomas soportados en la información disponible; debe verificarse el comportamiento multilingüe con el modelo base.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar los términos del modelo base Qwen/Qwen3-Reranker-8B por si hubiera condiciones adicionales.
- Al ser un repositorio con 0 descargas y 0 likes en el momento de la consulta, no hay evidencia comunitaria de robustez en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/BorgQueen/Qwen3-Reranker-8B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-Reranker-8B
- Checkpoint BF16 de referencia: https://huggingface.co/Qwen/Qwen3-Reranker-8B/tree/77d193c791ed757ca307ee72715aa132723da912
- Instrucciones de uso del reranking original: https://huggingface.co/Qwen/Qwen3-Reranker-8B#usage
