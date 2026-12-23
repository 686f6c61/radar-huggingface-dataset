# lna-ecir2026/ettin-reranker-68m-v1.lna-trecragtime25-collections

## Resumen

`ettin-reranker-68m-v1.lna-trecragtime25-collections` es un conjunto de clasificadores de nuggets (unidades atomicas de informacion) publicado por el usuario `lna-ecir2026` para la evaluacion de sistemas RAG en la pista TREC RAGTIME 2025 (`ragtime-na`). Parte del cross-encoder `cross-encoder/ettin-reranker-68m-v1` (68 millones de parametros) y lo ajusta en dos niveles jerarquicos: un modelo por tema (DT, 33 temas) y una cabeza especifica por nugget (DTN, 529 nuggets).

El modelo recibe un par (nugget, frase de respuesta) y devuelve la probabilidad de que la frase respalde el nugget, mediante `sigmoid` sobre la representacion `[CLS]`. Es una herramienta de evaluacion mas que un generador: sirve para medir cobertura de nuggets en respuestas generadas por sistemas RAG.

Su relevancia es metodologica: ofrece un pipeline reproducible de evaluacion a nivel de nugget (topic-level y nugget-level) sobre un benchmark concreto (TREC RAGTIME 2025), con licencia Apache 2.0 y pesos en safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cross-encoder basado en transformer (backbone Ettin, 68M parametros) con cabeza de clasificacion `[CLS]` (Dense sin bias + GELU + LayerNorm + Dense(1)) |
| Parametros totales | 68 millones (backbone); cabezas adicionales por tema y por nugget |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens (solo se trunca el campo `answer`) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (backbone) y `.pt` (cabezas `reranker_head.pt`); tokenizer en JSON |

## Arquitectura y entrenamiento

El backbone es `cross-encoder/ettin-reranker-68m-v1`, un transformer tipo cross-encoder de 68M parametros. Sobre la representacion del token `[CLS]` se aplica una cabeza MLP: `Dense(hidden_size, bias=False) -> GELU -> LayerNorm -> Dense(1)`, y la salida se pasa por `sigmoid` para obtener una probabilidad.

El entrenamiento es jerarquico en tres etapas: (D) fine-tune completo sobre todo el dataset TREC RAGTIME 2025; (DT) fine-tune adicional sobre un tema concreto (33 temas); (DTN) anadir una cabeza especifica por nugget (529 nuggets). La entrada sigue el formato `[CLS] {nugget} [SEP] {answer} [SEP]`, con la variante `ragtime` que anade `(Reference answers: ...)` al lado del nugget. La model card no detalla numero de tokens, composicion del dataset ni si se uso RLHF/DPO.

## Capacidades

- Clasificacion binaria de soporte: dada una frase de respuesta y un nugget, devuelve la probabilidad de que la frase respalde el nugget.
- Evaluacion a nivel de tema (DT) y a nivel de nugget (DTN) para sistemas RAG.
- Soporte de respuestas de referencia en el prompt de entrada (modo `ragtime`).
- Procesamiento por lotes con truncado solo en la respuesta (`truncation="only_second"`).
- No es un modelo generativo: no produce texto, codigo ni razonamiento libre.
- No dispone de tool calling, agentes ni capacidades multimodales.

## Casos de uso

- Evaluacion de sistemas RAG en TREC RAGTIME 2025: puntuar cada frase de una respuesta generada frente a los nuggets del tema y calcular cobertura a nivel de nugget usando los modelos DTN.
- Analisis de atribucion de cobertura: identificar que frases concretas de un informe respaldan cada nugget y cuales quedan sin cubrir.
- Comparacion de sistemas de recuperacion/generacion: usar las probabilidades como metrica continua para ordenar configuraciones de retrieval y prompting.
- Filtrado de respuestas en produccion: descartar frases con probabilidad baja de soporte antes de ensamblar la respuesta final.
- Generacion de datasets de evaluacion: usar el modelo como juez debil para etiquetar pares (nugget, frase) en nuevos dominios.
- Investigacion en evaluacion de RAG: replicar el pipeline LNA (D → DT → DTN) sobre otros benchmarks con estructura de nuggets.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en fp32 para el backbone de 68M parametros; las cabezas por tema y por nugget son ligeras.
- GPU recomendadas: cualquier GPU consumer (RTX 3060, RTX 4090) es suficiente; tambien funciona en CPU para lotes pequenos.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 1-2 GB de VRAM.
- Opciones de despliegue: inferencia directa con `transformers` (segun el codigo de la model card); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia |
|---|---|---|---|---|
| `ettin-reranker-68m-v1.lna-trecragtime25-collections` | 68M | 1024 tokens | Clasificador de nuggets (cross-encoder) | Apache 2.0 |
| `cross-encoder/ettin-reranker-68m-v1` | 68M | no disponible | Reranker de pares (query, documento) | no disponible |
| `lna-ecir2026/ettin-reranker-68m-v1.lna-trecragtime25-D` | 68M | 1024 tokens | Clasificador de nuggets a nivel de dataset | Apache 2.0 |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles (`en`); no hay evidencia de rendimiento multilingue.
- Es un modelo de evaluacion especifico de TREC RAGTIME 2025: su utilidad fuera de ese benchmark o de dominios con estructura de nuggets no esta validada.
- Riesgo de sobreajuste a los 33 temas y 529 nuggets del dataset; la generalizacion a otros temas no se documenta.
- La truncacion a 1024 tokens afecta solo a la respuesta; respuestas muy largas pueden perder informacion.
- No es un generador: no debe usarse para producir respuestas, solo para puntuarlas.
- La model card no documenta sesgos, datos de entrenamiento ni evaluacion de robustez.
- El repo ocupa 9.6 GB, lo que sugiere almacenamiento de multiples cabezas y checkpoints; conviene descargar solo las subcarpetas necesarias.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base puede tener condiciones adicionales no detalladas.

## Enlaces

- Hugging Face: https://huggingface.co/lna-ecir2026/ettin-reranker-68m-v1.lna-trecragtime25-collections
- Modelo base: https://huggingface.co/cross-encoder/ettin-reranker-68m-v1
- Modelo D (dataset-level): https://huggingface.co/lna-ecir2026/ettin-reranker-68m-v1.lna-trecragtime25-D
- Coleccion LNA: https://huggingface.co/collections/lna-ecir2026/lna-6aff27c627a3d3478f245a88
