# ai-forever/SMITH-Exp

## Resumen

SMITH-Exp es un modelo experimental de tipo agente de búsqueda ("search agent") desarrollado por ai-forever, el equipo detrás de GigaChat. Está especializado en tareas de QA multi-salto (MultiHopQA) y DeepResearchQA, donde el modelo debe recuperar información de múltiples fuentes antes de responder. Se publicó el 17 de septiembre de 2026 con motivo del R&D Day de ai-forever y forma parte de la familia SMITH-v1, de la que constituye una variante exploratoria previa.

El modelo se construye mediante fine-tuning sobre GigaChat 3.1 Lightning (`ai-sage/GigaChat3.1-10B-A1.8B-bf16`), un modelo de mezcla de expertos (MoE) con 10.000 millones de parámetros totales y 1.800 millones activos. La configuración de servicio en BF16 reserva 31,2 GiB de memoria GPU para una longitud de contexto máxima de 262.144 tokens, incluyendo la caché KV. El modelo está orientado a idiomas ruso e inglés y se distribuye bajo licencia Apache 2.0.

Su relevancia radica en que puede usarse como agente autónomo o como subagente al que un agente principal delega consultas de recuperación complejas, liberando capacidad para otras peticiones. El rendimiento está condicionado al uso del harness nativo de SMITH, y el propio autor advierte de que no se garantiza un comportamiento equivalente con otros harnesses.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), familia DeepSeek V3 (tag `deepseek_v3`) |
| Parametros totales | 10.000 millones (10B) |
| Parametros activos | 1.800 millones (1.8B) |
| Longitud de contexto | 262.144 tokens (máximo en configuración BF16) |
| Tipos de cuantizacion | BF16 (único formato publicado en el repo) |
| Idiomas soportados | Ruso (ru), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (librería transformers) |
| Modelo base | ai-sage/GigaChat3.1-10B-A1.8B-bf16 |
| Tamano del repositorio | 42,7 GB |
| Memoria GPU en servicio | 31,2 GiB (incluye caché KV a contexto máximo) |
| Descargas | 1.505 |
| Likes | 7 |

## Arquitectura y entrenamiento

SMITH-Exp hereda la arquitectura MoE de GigaChat 3.1 Lightning, con 10B parámetros totales y 1,8B activos por token. Esta relación de activación (18 %) permite servir el modelo con un coste computacional cercano al de un modelo denso de 2B, manteniendo la capacidad representacional de un modelo de 10B. El tag `deepseek_v3` indica que la implementación sigue la arquitectura de atención y MoE introducida por DeepSeek V3, aunque la model card no detalla los hiperparámetros concretos (número de expertos, dimensión de cabeza, etc.).

El modelo se obtiene por fine-tuning del checkpoint base `ai-sage/GigaChat3.1-10B-A1.8B-bf16`, que aporta un preentrenamiento a gran escala en ruso e inglés. No se especifican en la información disponible el número de tokens de entrenamiento del fine-tuning, la composición del dataset de instrucciones ni si se aplicaron técnicas de RLHF o DPO. La especialización está orientada a un bucle de tool calling con dos herramientas: `search_index`, que el modelo invoca repetidamente para recuperar documentos, y `answer`, que invoca al final con la lista `supporting_corpus_ids` de documentos que sustentan la respuesta. El harness nativo expone al modelo su presupuesto de búsqueda restante en cada turno, y la configuración recomendada es `HarnessConfig(final_response_strategy="custom_tool_strategy_corpus_ids_only")`.

## Capacidades

- Generación de texto conversacional en ruso e inglés.
- Razonamiento multi-salto (MultiHopQA): encadena varias búsquedas para responder preguntas cuya respuesta requiere combinar información de varios documentos.
- Recuperación iterativa mediante tool calling: invoca `search_index` de forma repetida y cierra con `answer` indicando los identificadores de corpus que sustentan la respuesta.
- Uso como agente autónomo o como subagente delegado por un agente principal (por ejemplo, con enrutado mediante FRIDA-Decisions).
- Contexto largo de hasta 262.144 tokens, adecuado para acumular documentos recuperados durante una sesión de búsqueda.
- Buen rendimiento en benchmarks de QA multi-salto en ruso (TRuST, RUMBA) gracias al preentrenamiento en ruso del modelo base.
- Capacidad de gestión de presupuesto de búsqueda: el modelo ve en cada turno cuántas búsquedas le quedan.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido ("thinking") en la información disponible.

## Casos de uso

- Investigación profunda automatizada (DeepResearch): el modelo encadena búsquedas sobre un índice documental y devuelve una respuesta con los documentos de soporte identificados por `supporting_corpus_ids`, lo que permite auditar las fuentes de cada afirmación.
- Subagente de recuperación en un sistema multiagente: un agente principal (por ejemplo, DeepSeek V4.1 Flash) delega en SMITH-Exp las preguntas de recuperación complejas; según los datos del autor, el enrutado con FRIDA-Decisions reduce la carga del agente principal manteniendo la calidad media (68,6 frente a 68,1 en Recall@10 medio).
- QA sobre corpus rusos: preguntas sobre información de la web rusa (benchmark TRuST) y memoria conversacional en ruso (RUMBA), donde el preentrenamiento en ruso del modelo base marca la diferencia frente a embedders multilingües genéricos.
- Asistentes de búsqueda documental interna: sobre un índice propio (por ejemplo, documentación técnica o base de conocimiento corporativa) el modelo itera búsquedas hasta reunir evidencia suficiente, con un presupuesto de búsquedas configurable.
- Sistemas de preguntas y respuestas con trazabilidad: al devolver identificadores de corpus en lugar de texto libre, encaja en pipelines que exigen citar fuentes verificables.
- Despliegue compartido con el embedder: con 31,2 GiB de memoria para el modelo y su caché KV a contexto máximo, puede convivir en una sola GPU de 80 GB con un embedder (por ejemplo, Qwen3-Embedding-4B) y el router, reduciendo el número de GPUs del sistema.
- Evaluación comparativa de estrategias de recuperación: al estar disponible bajo Apache 2.0, sirve como referencia reproducible para comparar recuperación iterativa con tool calling frente a recuperación single-shot con modelos de embedding.

## Benchmarks y rendimiento

Los datos publicados corresponden a Recall@10 (%) en seis benchmarks de recuperación. La tabla siguiente reproduce los resultados de la model card:

| Modelo | Media | BrowseComp-Plus (830) | TRuST (324) | MuSiQue (300) | DRAGON (100) | Bench interno | RUMBA (157) |
|---|---:|---:|---:|---:|---:|---:|---:|
| DeepSeek V4.1 Flash | 68,1 | 65,4 | 46,3 | 77,1 | 61,5 | 67,3 | 90,8 |
| DeepSeek V4.1 Flash + FRIDA-Decisions + SMITH-v1 | 68,6 (44,2 %) | 61,2 (18,1 %) | 44,3 (17,6 %) | 78,8 (21,3 %) | 65,7 (82,0 %) | 71,4 (81,0 %) | 90,5 (100 %) |
| SMITH-v1 | 62,5 | 41,3 | 27,7 | 79,5 | 63,2 | 72,7 | 90,5 |
| SMITH-Exp | 58,1 | 27,6 | 19,9 | 79,7 | 64,5 | 67,8 | 89,2 |
| Embedder single-shot | 42,5 | 20,7 | 13,1 | 54,6 | 32,0 | 58,1 | 76,4 |

Notas de la model card: el baseline de embedders usa Qwen3-Embedding-8B para BrowseComp-Plus y TRuST, Qwen3-Embedding-4B para MuSiQue, DRAGON y el benchmark interno, y ai-forever/FRIDA para RUMBA. En la fila de enrutado, los porcentajes entre paréntesis indican la proporción de preguntas enviadas a SMITH-v1; en la columna Media, Recall@10 pondera los seis datasets por igual, mientras que la proporción de enrutado cuenta las 2.383 preguntas por igual (1.054 enrutadas a SMITH-v1).

Lectura de los datos: SMITH-Exp supera al baseline single-shot en todos los benchmarks (58,1 frente a 42,5 de media) y obtiene sus mejores resultados en MuSiQue (79,7), DRAGON (64,5) y RUMBA (89,2), donde iguala o supera a SMITH-v1. En cambio, queda claramente por detrás de SMITH-v1 en BrowseComp-Plus (27,6 frente a 41,3) y TRuST (19,9 frente a 27,7), lo que explica su carácter experimental. No se han publicado resultados de benchmarks de generación (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Memoria GPU en servicio: 31,2 GiB en BF16 con contexto máximo de 262.144 tokens, incluyendo la caché KV (dato del autor).
- GPU recomendada: H100 de 80 GB. El ejemplo de despliegue del autor usa ocho H100 para el agente principal y una novena H100 de 80 GB que aloja el embedder Qwen3-Embedding-4B, SMITH y el router.
- Cabe en GPU de consumo: no disponible. Con 31,2 GiB de memoria en BF16 a contexto máximo, no entra en GPUs de consumo de 24 GB sin cuantización; no se publican pesos cuantizados en el repositorio.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (tag `text-generation-inference`) y endpoints compatibles (tag `endpoints_compatible`). El harness nativo de SMITH (repositorio `ai-forever/SMITH`) es el entorno recomendado; no se garantiza el rendimiento con otros harnesses.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Recall@10 medio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SMITH-Exp | 10B totales / 1,8B activos (MoE) | 262.144 tokens | 58,1 | Apache 2.0 | Hugging Face (ai-forever/SMITH-Exp) |
| SMITH-v1 | 10B totales / 1,8B activos (MoE) | 262.144 tokens | 62,5 | Apache 2.0 | Hugging Face (ai-forever/SMITH-v1) |
| DeepSeek V4.1 Flash | no disponible | no disponible | 68,1 | no disponible | no disponible en la información proporcionada |
| Embedder single-shot (Qwen3-Embedding-8B / 4B / FRIDA) | 8B / 4B / no disponible | no disponible | 42,5 | no disponible | Hugging Face |

La comparación relevante es con SMITH-v1, la versión estable de la misma familia: comparten arquitectura, modelo base y licencia, pero SMITH-v1 obtiene 4,4 puntos más de media y una ventaja de 13,7 puntos en BrowseComp-Plus. Frente a la recuperación single-shot con modelos de embedding, SMITH-Exp mejora 15,6 puntos de media, lo que justifica el coste de un bucle iterativo de tool calling. DeepSeek V4.1 Flash, como agente principal, sigue siendo superior en media (68,1), pero el enrutado combinado con SMITH-v1 alcanza 68,6, lo que sugiere que el valor de la familia SMITH está en el enrutado selectivo más que en el reemplazo del agente principal.

## Limitaciones y advertencias

- Modelo experimental: la propia nomenclatura (`SMITH-Exp`) y su publicación en R&D Day indican que es una variante de exploración, no una versión estable. Para producción se recomienda SMITH-v1.
- Dependencia del harness: el autor advierte explícitamente de que el rendimiento no está garantizado con harnesses distintos del nativo de SMITH. Cambios en prompts, herramientas, parseo o lógica de parada pueden alterar los resultados.
- Rendimiento débil en recuperación web general: 27,6 en BrowseComp-Plus y 19,9 en TRuST, muy por debajo de SMITH-v1 y del agente principal. No es adecuado como agente de búsqueda autónomo en esos escenarios.
- Dependencia del enrutado: el autor recomienda usar FRIDA-Decisions para decidir cuándo delegar en SMITH, porque el modelo rinde mejor cuando la pregunta nombra explícitamente la entidad a buscar y peor cuando la entidad debe inferirse de pistas.
- Idiomas limitados: solo ruso e inglés. No hay datos de rendimiento en castellano.
- Riesgo de alucinación: no se documentan tasas de alucinación en la información disponible. El mecanismo de `supporting_corpus_ids` está pensado para mitigarlo, pero depende de que el agente principal use esos identificadores para redactar la respuesta.
- Sin cuantizaciones publicadas: el repositorio solo contiene pesos BF16 (42,7 GB), lo que limita el despliegue en hardware de menor memoria.
- Licencia Apache 2.0: permite uso comercial sin restricciones adicionales conocidas, pero el modelo base (`ai-sage/GigaChat3.1-10B-A1.8B-bf16`) debe verificarse por separado por si tuviera condiciones propias.
- Sesgos: no se documentan sesgos conocidos en la información disponible; al heredar el preentrenamiento de GigaChat 3.1, es razonable esperar los sesgos típicos de un modelo entrenado mayoritariamente en ruso e inglés.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ai-forever/SMITH-Exp
- Modelo base: https://huggingface.co/ai-sage/GigaChat3.1-10B-A1.8B-bf16
- Versión estable SMITH-v1: https://huggingface.co/ai-forever/SMITH-v1/tree/v1
- Harness SMITH (rama exp): https://github.com/ai-forever/SMITH/tree/exp
- Harness SMITH (rama v1): https://github.com/ai-forever/SMITH/tree/v1
- README del repositorio SMITH v1 (métricas): https://github.com/ai-forever/SMITH/blob/v1/README.md#metrics
- Documentación del harness (AGENTS.md): https://github.com/ai-forever/SMITH/blob/v1/AGENTS.md#agent-model
- Router FRIDA-Decisions: https://huggingface.co/ai-forever/FRIDA-Decisions
- Embedder FRIDA: https://huggingface.co/ai-forever/FRIDA
- Embedder Qwen3-Embedding-8B: https://huggingface.co/Qwen/Qwen3-Embedding-8B
- Embedder Qwen3-Embedding-4B: https://huggingface.co/Qwen/Qwen3-Embedding-4B
- Dataset BrowseComp-Plus: https://huggingface.co/datasets/Tevatron/browsecomp-plus
- Dataset TRuST: https://huggingface.co/datasets/t-tech/TRuST
- Dataset MuSiQue: https://github.com/StonyBrookNLP/musique
- Dataset DRAGON: https://huggingface.co/datasets/ai-forever/hist-rag-bench-private-qa/tree/1.15.0
- Dataset RUMBA: https://huggingface.co/datasets/ai-forever/RUMBA
- Paper de FRIDA: https://arxiv.org/html/2607.21447v1#S4.SS1
