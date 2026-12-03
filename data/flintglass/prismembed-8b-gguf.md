# flintglass/PrismEmbed-8B-GGUF

## Resumen

PrismEmbed-8B-GGUF es la distribucion en formato GGUF del modelo de embeddings PrismEmbed-8B, desarrollado por flintglass. Se trata de un modelo de recuperacion de informacion (retrieval) de 7.567 millones de parametros, disenado para generar representaciones vectoriales densas de textos con una ventana de contexto de 32K tokens y soporte nativo de Matryoshka Representation Learning (MRL), lo que permite truncar los embeddings a dimensiones menores sin reentrenar.

El modelo se presenta como la propuesta insignia de flintglass para tareas de RAG y busqueda semantica, con enfasis en el benchmark Zero-MS-MARCO y en documentos largos. La version GGUF esta pensada para su uso con llama.cpp y Ollama, con tres cuantizaciones disponibles (F16, Q8_0 y Q4_K_M) que cubren desde servidores de produccion hasta equipos de consumo con 6-8 GB de VRAM o RAM.

Su relevancia actual radica en la combinacion de contexto largo, embeddings Matryoshka y licencia Apache 2.0, lo que lo hace apto para uso comercial sin restricciones adicionales. El modelo base del que deriva es flintglass/PrismEmbed-8B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de embeddings tipo transformer, derivado de PrismEmbed-8B) |
| Parametros totales | 7.567.295.488 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 32K tokens (segun la model card) |
| Tipos de cuantizacion | F16, Q8_0, Q4_K_M |
| Idiomas soportados | en, multilingual |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna en la documentacion proporcionada. El modelo es un encoder de embeddings de 8B parametros con pooling de tipo "last" (segun el ejemplo de uso con llama-embedding) y soporte de Matryoshka Representation Learning, lo que implica que las representaciones pueden truncarse a dimensiones como 256 o 128 manteniendo calidad util. El contexto maximo indicado es de 32K tokens.

En cuanto al entrenamiento, la model card menciona que el modelo esta optimizado para el benchmark Zero-MS-MARCO y para documentos largos (LongDoc-8K), pero no se detallan el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se especifica la innovacion arquitectonica concreta mas alla del uso de MRL.

## Capacidades

- Generacion de embeddings de texto para recuperacion densa (dense retrieval) y busqueda semantica.
- Soporte de Matryoshka Representation Learning: truncamiento de embeddings a 256d y 128d con rendimiento reportado superior al modelo base completo en 4096d.
- Ventana de contexto de 32K tokens, adecuada para documentos largos y pasajes extensos.
- Capacidades multilingues (etiquetas en y multilingual), aunque el detalle de idiomas cubiertos no esta disponible.
- Compatible con llama.cpp y Ollama mediante el binario llama-embedding y pooling "last".
- Etiquetas de instruccion para consultas de busqueda web ("Instruct: Given a web search query...").
- No se documentan capacidades de tool calling, agentes, vision ni audio.

## Casos de uso

- RAG sobre documentacion corporativa: el modelo genera embeddings de pasajes de hasta 32K tokens, lo que permite indexar secciones completas sin fragmentacion agresiva y mejorar la coherencia en la recuperacion.
- Busqueda semantica en produccion: con la cuantizacion Q8_0 (~8.1 GB) se obtiene una calidad practicamente sin perdida, adecuada para servidores que atienden consultas de recuperacion a gran escala.
- Despliegue local en portatiles: la variante Q4_K_M (~4.4 GB) cabe en equipos con 6-8 GB de VRAM o RAM, permitiendo prototipos de RAG sin infraestructura GPU dedicada.
- Recuperacion multilingue: al declarar soporte multilingue, puede emplearse en indices que mezclan documentos en varios idiomas, aunque la cobertura exacta debe validarse.
- Reduccion de costes de almacenamiento vectorial: gracias a MRL, los embeddings pueden truncarse a 256d o 128d, reduciendo el tamano del indice en bases de datos vectoriales manteniendo un NDCG@10 reportado del 63.09% y 59.82% respectivamente.
- Busqueda en documentos largos: con LongDoc-8K reportado en 89.21%, es adecuado para casos donde los pasajes superan los limites tipicos de 512-1024 tokens de otros modelos de embeddings.
- Integracion en pipelines de CI/CD para evaluacion de retrieval: al ser compatible con llama.cpp, puede ejecutarse en entornos contenedorizados sin dependencias de frameworks pesados.

## Benchmarks y rendimiento

Los datos disponibles provienen de la model card y se refieren al modelo base PrismEmbed-8B, no a las cuantizaciones GGUF:

| Benchmark | Resultado | Comparativa |
|---|---|---|
| All-7 NDCG@10 | 66.13% | +3.33 pts vs Base, +9.23 pts vs bge-m3 |
| LongDoc-8K | 89.21% | +23.24 pts vs Base |
| MRL 256d | 63.09% | superior al Base completo en 4096d |
| MRL 128d | 59.82% | no disponible comparativa |

No se han publicado resultados especificos de las cuantizaciones GGUF en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~15 GB para F16, ~8.1 GB para Q8_0, ~4.4 GB para Q4_K_M.
- GPU recomendadas: A100 o H100 para despliegues de alta concurrencia con F16 o Q8_0; RTX 4090 (24 GB) para Q8_0 y F16 en cargas moderadas.
- Cabe en GPU de consumo: si, con Q4_K_M en tarjetas de 6-8 GB (por ejemplo RTX 3060, RTX 4060) y con Q8_0 en tarjetas de 8-12 GB.
- Opciones de despliegue: llama.cpp (binario llama-embedding), Ollama, y cualquier runtime compatible con GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | NDCG@10 (All-7) | Licencia | Formato |
|---|---|---|---|---|---|
| PrismEmbed-8B-GGUF | 7.567M | 32K | 66.13% | apache-2.0 | GGUF |
| bge-m3 | no disponible | no disponible | 56.90% (inferido de +9.23 pts) | no disponible | no disponible |
| PrismEmbed-8B (base) | 7.567M | 32K | 62.80% (inferido de +3.33 pts) | apache-2.0 | safetensors |

La comparativa con bge-m3 se basa en la diferencia reportada en la model card; no se dispone de las especificaciones completas de bge-m3 en la informacion proporcionada.

## Limitaciones y advertencias

- No se documentan sesgos conocidos ni evaluaciones de robustez en la informacion disponible.
- Riesgo de alucinacion no aplica directamente al ser un modelo de embeddings, pero la calidad de la recuperacion puede degradarse en dominios muy especializados.
- La cobertura exacta de idiomas multilingues no esta detallada; el etiquetado "multilingual" es generico.
- La licencia Apache 2.0 permite uso comercial sin restricciones adicionales, pero conviene verificar la procedencia del modelo base y de los datos de entrenamiento.
- Las cuantizaciones GGUF pueden introducir perdida de calidad respecto a F16; no se han publicado metricas especificas por cuantizacion.
- El modelo esta orientado exclusivamente a embeddings; no soporta generacion de texto, tool calling ni agentes.
- El pooling debe configurarse como "last" para reproducir el comportamiento esperado segun la model card.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/flintglass/PrismEmbed-8B-GGUF
- Modelo base: https://huggingface.co/flintglass/PrismEmbed-8B
