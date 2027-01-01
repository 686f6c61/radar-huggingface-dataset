# bond005/gte-accepter

## Resumen
`gte-accepter` es un modelo de clasificación de texto desarrollado por el usuario de Hugging Face `bond005` (proyecto `itersum`) que actúa como juez pairwise de aceptabilidad gramatical en ruso e inglés. Se obtiene mediante ajuste fino del cross-encoder `Alibaba-NLP/gte-multilingual-reranker-base` (306M parámetros, contexto de 8192 tokens), y devuelve un único logit por par de textos: si es positivo, el segundo texto es gramaticalmente mejor que el primero.

El problema que resuelve es la selección de candidatos en pipelines comparativos (best-of-N, normalización de grupos en GRPO, elección entre resúmenes o respuestas de un pipeline RAG), donde interesa más decidir "cuál de dos textos es mejor" que asignar una puntuación absoluta. La formulación pairwise es invariante a escala, evita la calibración de dos profesores con escalas distintas y suaviza el ruido de los profesores mediante objetivos soft.

Es relevante ahora porque se publica con licencia Apache 2.0, sin código remoto (`trust_remote_code` innecesario con `transformers >= 5.23`) y con un formato nativo de par (query, passage) que permite integrarlo directamente en pipelines de evaluación de LLM pequeños.

## Especificaciones técnicas
| Parámetro | Valor |
|---|---|
| Arquitectura | Cross-encoder tipo transformer (base: `gte`, derivado de `Alibaba-NLP/gte-multilingual-reranker-base`) |
| Parámetros totales | 305.959.681 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens en el backbone; el ejemplo de uso trunca a 1024 tokens |
| Tipos de cuantización | no disponible (distribución en safetensors en precisión original) |
| Idiomas soportados | en, ru |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería `transformers`) |

## Arquitectura y entrenamiento
El modelo es un cross-encoder basado en el reranker multilingüe `gte-multilingual-reranker-base` de Alibaba-NLP. La entrada se organiza con el layout nativo de pares del tokenizador: la instrucción y el texto A ocupan el rol de query y el texto B el rol de passage. La instrucción está fijada y emparejada por idioma: `Какой из двух текстов грамматически лучше?` para ruso y `Which of the two texts is grammatically better?` para inglés. La salida es un único logit de comparación.

El entrenamiento se basa en objetivos de preferencia pairwise destilados de dos profesores de aceptabilidad gramatical: `agentlans/snowflake-arctic-xs-grammar-classifier` (EN) y `s-nlp/ruRoberta-large-RuCoLa-v1` (RU). Para cada par se calcula el objetivo soft `P(B≻A) = σ((p_B − p_A)/T)` con `T = 0.15`, donde `p_A` y `p_B` son las puntuaciones de los profesores. Los datos provienen del corpus `bond005/accept` (puntuación por oración, media como puntuación del resumen; en ruso con mapeo por cuantiles) y de las anotaciones humanas de `RuCoLA` emparejando oraciones aceptables con oraciones con errores, emparejadas por longitud cuando fue posible. Se entrenó con ambos órdenes de cada par para favorecer la antisimetría del logit.

## Capacidades
- Comparación pairwise de calidad gramatical de dos textos en ruso e inglés.
- Salida de un logit comparativo (positivo = el segundo texto es mejor).
- Selección best-of-N y normalización de grupos en GRPO.
- Evaluación de candidatos en pipelines RAG y en generación de resúmenes (origen: biblioteca `itersum`).
- Clasificación de texto (`pipeline_tag: text-classification`).
- No modela legibilidad, factualidad ni fidelidad; no devuelve probabilidades calibradas.
- No soporta tool calling, agentes ni razonamiento multi-paso (no disponible / fuera de su tarea).
- Soporte multilingüe limitado a en y ru.

## Casos de uso
- Selección best-of-N en generación de texto: con N candidatos, se evalúan pares y se elige el gramaticalmente superior antes de servir la respuesta, usando el logit como criterio de ordenación.
- Normalización de grupos en GRPO: comparar respuestas de un mismo prompt para asignar preferencias relativas dentro del grupo sin necesidad de un reward model absoluto.
- Elección de resúmenes en `itersum`: entre varios resúmenes candidatos de un documento, escoger el gramaticalmente mejor comparando pares sucesivos.
- Post-procesado de pipelines RAG: cuando se generan varias respuestas candidatas, descartar las que contienen errores gramaticales comparándolas con una versión de referencia.
- Filtrado de datos sintéticos: en la construcción de datasets en ruso/inglés, comparar la oración original con una reescritura generada y conservar la gramaticalmente mejor.
- Control de calidad en sistemas de traducción o paráfrasis: comparar A y B con el mismo contenido y quedarse con la variante sin errores gramaticales.
- Detección de pares aceptable/inaceptable en corpus RuCoLA: usar el signo del logit como etiqueta de dirección para construir conjuntos de evaluación.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada: 306M parámetros en fp16/bf16, aproximadamente 0,6-1,2 GB de pesos más overhead de activaciones para secuencias largas (hasta 1024 tokens en el ejemplo, 8192 de contexto máximo del backbone).
- GPU recomendadas: cualquier GPU con >= 4 GB de VRAM para inferencia (A100, H100, RTX 4090, RTX 3090, T4, L4).
- Cabe en GPU de consumo: sí, en RTX 3060/4060/4070 y superiores, así como en Apple Silicon con suficiente memoria unificada.
- Opciones de despliegue: `transformers >= 5.23` (probado con 5.27.1), sin `trust_remote_code`. No se han publicado instrucciones para vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares
| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `bond005/gte-accepter` | 305.959.681 | 8192 en backbone (uso truncado a 1024 en el ejemplo) | Comparación pairwise de gramaticalidad (en, ru) | apache-2.0 | Hugging Face (`bond005/gte-accepter`) |
| `Alibaba-NLP/gte-multilingual-reranker-base` | ~306M | 8192 | Reranking multilingüe de relevancia | no disponible | Hugging Face |
| `agentlans/snowflake-arctic-xs-grammar-classifier` | no disponible | no disponible | Clasificación de gramaticalidad (en, profesor) | no disponible | Hugging Face |
| `s-nlp/ruRoberta-large-RuCoLa-v1` | no disponible | no disponible | Clasificación de aceptabilidad (ru, profesor) | no disponible | Hugging Face |

## Limitaciones y advertencias
- Solo compara dirección relativa: no devuelve una puntuación absoluta de calidad ni probabilidades calibradas.
- No modela legibilidad, factualidad ni fidelidad; no sirve como juez general de calidad.
- Idiomas limitados a inglés y ruso; el resto no está soportado.
- El ejemplo de uso trunca a 1024 tokens; textos muy largos pueden perder información pese al contexto del backbone de 8192 tokens.
- Riesgo de alucinación del juicio en pares con calidad similar: los empates pueden caer cerca de 0 y producir decisiones inestables.
- Sesgos heredados de los profesores (`agentlans/snowflake-arctic-xs-grammar-classifier` y `s-nlp/ruRoberta-large-RuCoLa-v1`) y de los corpus `bond005/accept` y RuCoLA.
- Requiere `transformers >= 5.23`; versiones anteriores pueden fallar al cargar.
- Licencia Apache 2.0: uso comercial permitido, con atribución y sin restricciones adicionales declaradas.
- Uso en producción: el modelo no se ha publicado con benchmarks ni con datos de latencia, por lo que conviene validar en el dominio objetivo.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/bond005/gte-accepter
- Modelo base: https://huggingface.co/Alibaba-NLP/gte-multilingual-reranker-base
- Profesor EN: https://huggingface.co/agentlans/snowflake-arctic-xs-grammar-classifier
- Profesor RU: https://huggingface.co/s-nlp/ruRoberta-large-RuCoLa-v1
- Dataset: https://huggingface.co/datasets/bond005/accept
- Proyecto `itersum`: https://github.com/bond005/itersum
- Repositorio RuCoLA: https://github.com/RussianNLP/RuCoLA
