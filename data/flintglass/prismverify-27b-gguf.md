# flintglass/PrismVerify-27B-GGUF

## Resumen

PrismVerify-27B es un modelo de verificación de groundedness y detección de alucinaciones diseñado para su uso como juez en pipelines RAG. Lo desarrolla flintglass y parte de una base Qwen de 27B parámetros con licencia Apache-2.0 y una ventana de contexto de 262.144 tokens. Su función principal es evaluar si una respuesta generada está respaldada por el contexto recuperado, emitiendo un juicio estructurado que puede integrarse en sistemas de control de calidad de respuestas.

La versión aquí descrita es la cuantización GGUF del modelo original, publicada para su despliegue con llama.cpp y Ollama. Se ofrecen tres variantes (Q4_K_M, Q5_K_M y Q6_K) que cubren desde 16 GB hasta 21 GB en disco, lo que permite ejecutarlo en GPUs de consumo con 24 GB de VRAM o en equipos Apple Silicon con 32 GB de memoria unificada.

El modelo se entrena con GRPO on-policy sobre un corpus propio (PrismVerify-Corpus) y reporta métricas específicas en tareas de detección de alucinaciones: F1 de 0,8288 en RAGTruth, 0,9544 en LongRAG-8K y un macro F1 de 0,8011 en un conjunto de cinco benchmarks. Es relevante para equipos que necesitan un verificador local, sin dependencia de APIs externas, con contexto largo y licencia permisiva para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen3.8-27B, familia qwen3_5) |
| Parametros totales | 27.320.697.856 (27,3 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens (modelo base); el ejemplo de despliegue usa 32.768 |
| Tipos de cuantizacion | GGUF Q4_K_M (16 GB), Q5_K_M (19 GB), Q6_K (21 GB) |
| Idiomas soportados | Ingles y multilingue |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo se construye sobre Qwen3.8-27B, un transformer denso de 27,3 mil millones de parámetros con contexto nativo de 262.144 tokens. Sobre esa base, flintglass aplica un entrenamiento de refuerzo con GRPO (Group Relative Policy Optimization) en modalidad on-policy pura, orientado específicamente a la tarea de verificación de groundedness: dado un contexto recuperado y una respuesta, el modelo debe determinar si cada afirmación está respaldada por el contexto y señalar posibles alucinaciones.

El corpus de entrenamiento es flintglass/PrismVerify-Corpus, un dataset propio del autor. La model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo fases adicionales de SFT o DPO más allá del GRPO. El autor destaca que el entrenamiento mejora simultáneamente los cinco benchmarks evaluados, lo que sugiere un objetivo de optimización multi-tarea en lugar de un ajuste sobre una sola métrica.

## Capacidades

- Verificación de groundedness: evalúa si una respuesta está respaldada por el contexto proporcionado.
- Detección de alucinaciones: identifica afirmaciones no sustentadas por las fuentes.
- Juicio tipo LLM-as-a-judge: emite veredictos estructurados sobre pares contexto-respuesta.
- Razonamiento sobre contextos largos: soporta ventanas de hasta 262.144 tokens en el modelo base, útil para documentos extensos.
- Integración en pipelines RAG: pensado para validar la salida de un generador antes de entregarla al usuario.
- Soporte multilingüe: declarado en la model card, con inglés como idioma principal.
- Compatibilidad con tooling estándar: pesos GGUF ejecutables en llama.cpp y Ollama, con endpoint compatible con la API de OpenAI mediante `llama-server`.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido (thinking) en la información disponible.

## Casos de uso

- Control de calidad en pipelines RAG: colocar PrismVerify como paso posterior al generador para verificar que la respuesta se apoya en los fragmentos recuperados antes de mostrarla al usuario, reduciendo alucinaciones en producción.
- Atención al cliente automatizada: validar respuestas generadas contra la base de conocimiento interna, de modo que el sistema rechace o regenere contestaciones no sustentadas y escale a un humano cuando la confianza sea baja.
- Auditoría de respuestas en dominios regulados: usar el modelo como juez local para revisar respuestas de asistentes en sectores como seguros, banca o salud, manteniendo los datos dentro de la infraestructura propia gracias a su despliegue local.
- Evaluación de sistemas LLM en investigación: emplear PrismVerify como evaluador automático de groundedness en experimentos con distintos generadores o estrategias de recuperación, con contexto largo para documentos completos.
- Verificación de resúmenes de documentos extensos: procesar contratos, informes o expedientes de hasta decenas de miles de tokens y comprobar que el resumen no introduce afirmaciones ajenas al texto original.
- Filtrado de datos sintéticos: revisar pares pregunta-respuesta generados automáticamente y descartar los que no estén sustentados por la fuente, mejorando la calidad de datasets de entrenamiento.
- Moderación de contenido factual en foros o wikis internas: marcar contribuciones que contradigan las fuentes citadas, con despliegue en una GPU de 24 GB mediante la cuantización Q4_K_M.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado |
|---|---|---|
| RAGTruth | F1 | 0,8288 (+7,70 pts sobre la base) |
| RAGTruth | Macro F1 | 0,8695 |
| RAGTruth | Exactitud | 88,22 % |
| LongRAG-8K | F1 | 0,9544 |
| Conjunto de 5 benchmarks | Macro F1 | 0,8011 (+4,52 pts sobre la base) |

El autor indica que el modelo mejora los cinco benchmarks evaluados de forma simultánea respecto al modelo base. No se proporcionan en la información disponible los resultados desglosados por benchmark ni comparaciones con otros verificadores externos.

## Requisitos de hardware

- VRAM estimada: 16 GB para Q4_K_M, 19 GB para Q5_K_M y 21 GB para Q6_K, según los tamaños de fichero indicados por el autor.
- GPU recomendadas: cualquier GPU con 24 GB o más de VRAM (RTX 3090, RTX 4090, A10G, L4, A100, H100). El autor señala que Q4_K_M cabe "holgadamente" en 24 GB.
- GPU de consumo: sí, en tarjetas de 24 GB con la cuantización Q4_K_M; también en Apple Silicon con 32 GB de memoria unificada.
- Opciones de despliegue: llama.cpp (`llama-server` con `--jinja` y `--ctx-size 32768`), Ollama (`ollama run hf.co/flintglass/PrismVerify-27B-GGUF:Q4_K_M`) y cualquier runtime compatible con GGUF. El endpoint de `llama-server` es compatible con la API de OpenAI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PrismVerify-27B (GGUF) | 27,3 mil millones | 262.144 | Verificación de groundedness y detección de alucinaciones | Apache-2.0 | GGUF en Hugging Face |
| Qwen3.8-27B (base) | 27,3 mil millones | 262.144 | Modelo generativo general | Apache-2.0 | Pesos completos |
| Verificadores RAG especializados de menor tamaño | no disponible | no disponible | Detección de alucinaciones | variable | variable |

La información disponible no incluye comparaciones directas con otros verificadores de groundedness de la misma categoría. La referencia más cercana es el propio modelo base, sobre el que PrismVerify reporta una mejora de 4,52 puntos de macro F1 en el conjunto de cinco benchmarks.

## Limitaciones y advertencias

- El modelo está especializado en verificación; no debe usarse como generador de propósito general.
- El idioma principal es el inglés; el soporte multilingüe está declarado pero no se detalla su calidad por idioma.
- Riesgo de alucinación en el propio juicio: como todo LLM-as-a-judge, puede emitir veredictos incorrectos, especialmente en dominios fuera de su distribución de entrenamiento.
- El contexto largo de 262.144 tokens puede degradar la calidad en los extremos de la ventana; el ejemplo de despliegue del autor usa 32.768 tokens.
- Los benchmarks reportados (RAGTruth, LongRAG-8K y el conjunto de cinco) provienen del autor; no se dispone de validación independiente en la información proporcionada.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar las condiciones de los datos de entrenamiento del corpus propio, no detalladas.
- Las cuantizaciones GGUF introducen una pérdida de precisión respecto al modelo en safetensors; Q6_K es la opción más cercana al original.
- No se documentan sesgos específicos ni evaluaciones de seguridad en la model card.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/flintglass/PrismVerify-27B-GGUF
- Modelo base (safetensors): https://huggingface.co/flintglass/PrismVerify-27B
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismVerify-Corpus
- Modelo base original Qwen: https://huggingface.co/Qwen/Qwen3.8-27B
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Ollama: https://ollama.com
