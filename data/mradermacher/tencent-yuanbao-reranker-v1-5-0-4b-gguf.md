# mradermacher/Tencent-Yuanbao-Reranker-v1.5-0.4B-GGUF

## Resumen

Tencent-Yuanbao-Reranker-v1.5-0.4B es un modelo de reordenamiento (reranker) basado en arquitectura cross-encoder, desarrollado por Tencent y distribuido en formato GGUF por el usuario mradermacher. Su funcion es puntuar pares de consulta y documento para reordenar resultados de recuperacion, una pieza clave en pipelines RAG (Retrieval-Augmented Generation) y sistemas de busqueda semantica. A diferencia de un modelo generativo, el cross-encoder procesa conjuntamente la consulta y cada candidato para producir una puntuacion de relevancia mas precisa que la similitud vectorial pura.

El modelo cuenta con aproximadamente 410 millones de parametros (0,4B) y esta etiquetado como multilingue, con soporte declarado para ingles, chino y otros idiomas. Su relevancia actual radica en que ofrece una alternativa ligera y cuantizable (desde 0,3 GB en Q2_K hasta 0,9 GB en f16) para la etapa de reranking, que puede ejecutarse en hardware modesto sin renunciar a la precision de un cross-encoder.

La ficha describe la version GGUF publicada por mradermacher, que incluye 12 variantes de cuantizacion estaticas (Q2_K a f16) generadas a partir del modelo base `tencent/Tencent-Yuanbao-Reranker-v1.5-0.4B`. La licencia es una licencia propia de Tencent (`tencent-yuanbao-reranker-license`), no una licencia open source estandar, lo que condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cross-encoder (transformer) para text-ranking |
| Parametros totales | 410.155.520 (~0,4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | Ingles, chino, multilingue (segun tags de la model card) |
| Licencia | tencent-yuanbao-reranker-license (licencia propia de Tencent) |
| Formato de pesos | GGUF (cuantizaciones estaticas); modelo base en transformers |

## Arquitectura y entrenamiento

El modelo es un cross-encoder, es decir, un transformer que recibe conjuntamente la consulta y el documento candidato y produce una puntuacion de relevancia. Los tags de la model card indican que se emplearon tecnicas de poda estructurada (structured-pruning) y destilacion de conocimiento (knowledge-distillation) para reducir el modelo base hasta los ~410 millones de parametros. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La model card no detalla innovaciones tecnicas adicionales como atencion lineal o decodificacion especulativa. Al tratarse de un reranker y no de un modelo generativo, no aplica la decodificacion autoregresiva ni el modo de razonamiento extendido. La informacion disponible sobre el proceso de entrenamiento es limitada y se reduce a las tecnicas de compresion mencionadas en los tags.

## Capacidades

- Reordenamiento de documentos: puntua pares consulta-documento para reordenar resultados de recuperacion.
- Clasificacion de relevancia: asigna una puntuacion de relevancia a cada candidato.
- Soporte multilingue: etiquetado para ingles, chino y multilingue.
- Integracion en pipelines de busqueda y RAG: pensado para la etapa de reranking tras una recuperacion inicial.
- No es un modelo generativo: no produce texto, codigo ni respuestas conversacionales.
- Soporte de tool calling / function calling: no disponible (no aplica a un reranker).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades especiales (vision, audio, thinking mode): no disponibles.

## Casos de uso

- Reranking en pipelines RAG: tras recuperar los N candidatos mas relevantes con un buscador vectorial o BM25, el cross-encoder puntua cada par consulta-documento y reordena los resultados para mejorar la precision del contexto entregado al LLM generador. Su tamano de 0,4B permite ejecutarlo en CPU o GPU modesta.
- Busqueda empresarial y atencion al cliente: en un sistema de busqueda sobre documentacion interna o base de conocimiento, el modelo reordena los resultados recuperados para que las respuestas mostradas al usuario sean mas relevantes.
- Filtrado de contexto para agentes: antes de inyectar documentos en el contexto de un agente, el reranker descarta los candidatos poco relevantes y reduce el consumo de tokens y el ruido en el prompt.
- Sistemas de recomendacion de contenido textual: puntuar la afinidad entre una consulta o perfil de usuario y un conjunto de articulos o documentos para ordenar la presentacion.
- Evaluacion de calidad de recuperacion: usar las puntuaciones del cross-encoder como metrica auxiliar para comparar configuraciones de indexado o de modelos de embedding.
- Despliegue en entornos con recursos limitados: las cuantizaciones Q4_K_S y Q4_K_M (0,4 GB) permiten ejecutar el reranker en portatiles o servidores sin GPU dedicada, integrandolo en servicios de bajo coste.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 0,3 GB (Q2_K) y 0,9 GB (f16) solo para los pesos; el consumo adicional depende de la longitud de las secuencias procesadas.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es mas que suficiente; tambien puede ejecutarse en CPU gracias al formato GGUF.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 1-2 GB de VRAM libre, e incluso en CPU.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; el modelo base puede ejecutarse con transformers.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Tencent-Yuanbao-Reranker-v1.5-0.4B (GGUF) | ~0,4B | No disponible | tencent-yuanbao-reranker-license | GGUF | Cross-encoder multilingue, cuantizable |
| bge-reranker-base | ~0,28B | No disponible | MIT (segun disponibilidad publica) | safetensors, GGUF | Reranker cross-encoder popular en RAG |
| bge-reranker-large | ~0,56B | No disponible | MIT (segun disponibilidad publica) | safetensors, GGUF | Version mayor del anterior |
| jina-reranker-v2-base-multilingual | ~0,28B | No disponible | Licencia propia de Jina | safetensors | Reranker multilingue |

Nota: los datos de los modelos comparables se basan en conocimiento general y no en la informacion proporcionada en esta busqueda; se recomienda verificarlos en sus respectivas model cards.

## Limitaciones y advertencias

- Licencia restrictiva: la licencia `tencent-yuanbao-reranker-license` es una licencia propia de Tencent, no una licencia open source estandar; es necesario revisar sus terminos antes de cualquier uso comercial.
- Riesgo de alucinacion: al ser un cross-encoder de puntuacion, no genera texto, pero puede asignar puntuaciones erroneas a documentos ambiguos o fuera de dominio.
- Limitaciones de contexto: la longitud maxima de contexto no esta documentada en la informacion disponible, lo que dificulta planificar el truncado de documentos largos.
- Cobertura idiomatica: aunque se declara multilingue, solo se mencionan explicitamente ingles y chino; el rendimiento en castellano no esta verificado.
- Cuantizaciones de baja calidad: las variantes Q2_K y Q3_K pueden degradar la precision del ranking; se recomienda Q4_K_M o superior para produccion.
- Sin benchmarks publicados: no hay resultados de evaluacion en la informacion disponible, por lo que la calidad relativa frente a alternativas no puede confirmarse con datos.
- Modelo derivado: esta ficha corresponde a una cuantizacion de terceros (mradermacher); la responsabilidad sobre el comportamiento del modelo base recae en Tencent.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Tencent-Yuanbao-Reranker-v1.5-0.4B-GGUF
- Modelo base: https://huggingface.co/tencent/Tencent-Yuanbao-Reranker-v1.5-0.4B
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Tencent-Yuanbao-Reranker-v1.5-0.4B-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafica de comparacion de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
