# luxfi/zen-reranker-8B-GGUF

## Resumen

Zen Reranker 8B GGUF (`luxfi/zen-reranker-8B-GGUF`) es una reedicion cuantizada en formato GGUF de un modelo de reranking cross-encoder de 8.188.548.096 parametros, publicado bajo el paraguas de Zen LM y etiquetado como "Lux Network Edition". Su funcion es puntuar pares consulta-documento para ordenar resultados en pipelines de recuperacion (RAG, busqueda semantica), tarea para la que se declara con `pipeline_tag: text-classification` y tags de `reranker` y `retrieval`. La arquitectura subyacente se deriva de la familia Qwen3, segun los tags del repositorio, pero la model card no detalla capas, dimensiones ni regimen de entrenamiento.

El modelo se distribuye bajo licencia Apache-2.0, con pesos en un unico formato GGUF de 5,0 GB en el repositorio, y declara soporte solo para ingles y chino. Es relevante ahora para desarrolladores que quieran integrar reranking local de 8B en infraestructura propia sin depender de API externas, siempre que acepten que la documentacion tecnica publicada es minima: no hay benchmarks, no hay especificacion de cuantizaciones disponibles y el repositorio registra cero descargas y cero likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cross-encoder derivado de la familia Qwen3 (detalle de capas no disponible) |
| Parametros totales | 8.188.548.096 (~8,19 B) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (la model card no enumera variantes; solo se declara formato GGUF) |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (repositorio de 5,0 GB) |

## Arquitectura y entrenamiento

El modelo se declara como cross-encoder de reranking para puntuacion de relevancia de alta precision y pipelines RAG dentro de la suite Zen LM. Los tags del Hub apuntan a la familia Qwen3 y el campo `pipeline_tag` lo clasifica como `text-classification`, lo que es coherente con un cross-encoder que recibe pares (consulta, documento) y emite una puntuacion de relevancia. No se publica informacion sobre numero de capas, cabezas de atencion, dimension del estado oculto, funcion de activacion, ni sobre si emplea atencion completa o alguna variante eficiente.

Tampoco hay datos sobre el corpus de entrenamiento: no se indica el numero de tokens, la composicion del dataset, ni si hubo fases de ajuste con datos etiquetados de relevancia, RLHF o DPO. El unico dato de procedencia es que `luxfi/zen-reranker-8B-GGUF` es un `finetune` sobre `zenlm/zen-reranker-8B-GGUF`, es decir, una redistribucion adaptada para la red Lux con atestacion post-cuantica e inferencia verificable on-chain, segun la model card. No se describen innovaciones tecnicas adicionales como decodificacion especulativa, atencion lineal u otras.

## Capacidades

- Reranking de pares consulta-documento: puntuacion de relevancia para reordenar resultados de un retriever en pipelines RAG y busqueda.
- Clasificacion de texto: el pipeline declarado es `text-classification`, con salida de puntuacion sobre el par de entrada.
- Multilingue limitado: ingles y chino declarados explicitamente; no se anuncia soporte de otros idiomas.
- Uso conversacional: el tag `conversational` aparece en el Hub, aunque la funcion principal documentada es el reranking.
- Compatibilidad con endpoints: el tag `endpoints_compatible` sugiere despliegue gestionado tipo API, aunque la model card solo documenta una ruta local con `hanzo-engine`.
- Tool calling, function calling y agentes multi-paso: no documentado en la informacion disponible.
- Vision, audio y modo de razonamiento explicito: no documentado.

## Casos de uso

- Reranking de segunda etapa en un pipeline RAG: recuperar un top-k amplio con un retriever vectorial o BM25 y reordenar con este cross-encoder antes de pasar el contexto al modelo generador, lo que reduce el ruido en el prompt.
- Busqueda documental en corpus bilingues ingles-chino: el modelo cubre los dos idiomas declarados, por lo que sirve para bases de conocimiento mixtas en entornos de comercio internacional o documentacion tecnica en ambos idiomas.
- Filtrado de respuestas candidatas en atencion al cliente: dado un conjunto de fragmentos de base de conocimiento, puntuar cuales responden realmente a la pregunta del usuario antes de componer la respuesta.
- Evaluacion de relevancia en conjuntos de datos propios: usar la salida de clasificacion para etiquetar o priorizar pares consulta-documento en tareas de anotacion asistida.
- Reordenacion de resultados en buscadores internos de empresa: integrar el modelo en la capa de ranking para mejorar la precision del top-5 sin salir de la infraestructura local con GGUF.
- Inferencia verificable en nodos Lux L0/L1: la edicion esta pensada para atestacion post-cuantica e inferencia verificable on-chain, un nicho concreto para operadores de esa red.
- Despliegue local en GPU de consumo: al distribuirse en GGUF y ocupar 5,0 GB en el repositorio, es viable ejecutarlo en una unica GPU consumer con suficiente VRAM para las instancias cuantizadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la model card. Como referencia puramente aritmetica, un modelo de 8,19 B parametros en GGUF de 5,0 GB apunta a una cuantizacion de circa 4-5 bits por peso; en fp16 requeriria del orden de 16,4 GB solo de pesos, y con una cuantizacion de 4 bits se situaria en torno a 4-5 GB mas la cache de contexto, cuyo tamano no se puede calcular por falta de la longitud de contexto.
- GPU recomendadas: no especificadas por el autor. Por tamano, encaja en RTX 4090, RTX 3090, A10G y L4 para cuantizaciones bajas; A100 y H100 quedan sobredimensionadas salvo por volumen de peticiones.
- GPU de consumo: si cabe en tarjetas de 8 GB o mas segun se confirme la cuantizacion del archivo de 5,0 GB, dato no desglosado en el repositorio.
- Opciones de despliegue: la model card documenta `hanzo-engine serve -m luxfi/zen-reranker-8B-GGUF --port 36900` tras instalar `hanzo.sh`. No se documentan vLLM, TGI, Ollama ni llama.cpp, aunque el formato GGUF abre la puerta a llama.cpp y derivados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| luxfi/zen-reranker-8B-GGUF | ~8,19 B | no disponible | Sin benchmarks publicados | Apache-2.0 | Hugging Face, GGUF, 0 descargas |
| zenlm/zen-reranker-8B-GGUF (modelo base) | ~8,19 B | no disponible | Sin benchmarks publicados | Apache-2.0 | Hugging Face |
| Otros cross-encoder de reranking de 8B | no disponible | no disponible | no disponible | no disponible | no disponible |

La informacion proporcionada solo permite identificar el modelo base del que deriva esta edicion; no se ofrece comparativa oficial con alternativas de la misma categoria.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan. Al estar entrenado solo en ingles y chino, el comportamiento en castellano u otros idiomas no esta garantizado y probablamente degrade la calidad del ranking.
- Riesgo de alucinacion: en un cross-encoder la salida es una puntuacion, no texto generado, pero no hay calibracion publicada de esas puntuaciones ni umbrales recomendados.
- Limitacion de contexto: la longitud maxima de contexto no se publica, lo que impide dimensionar los documentos largos que puede puntuar.
- Cuantizaciones: no se enumeran los niveles disponibles ni se comparan frente al modelo base sin cuantizar; puede haber perdida de precision en el ranking respecto al original.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta, y creado y actualizado el mismo dia; el mantenimiento futuro no esta garantizado.
- Restricciones de licencia: Apache-2.0 permite uso comercial con obligaciones de atribucion y entrega de NOTICE, pero el repositorio incluye condiciones adicionales de la edicion Lux que conviene revisar en `LICENSE` y `NOTICE`.
- Dependencia de tooling propietario: la unica ruta de despliegue documentada es `hanzo-engine`, lo que puede limitar la portabilidad fuera de ese stack.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/luxfi/zen-reranker-8B-GGUF
- Modelo base: https://huggingface.co/zenlm/zen-reranker-8B-GGUF
- Coleccion Zen Reranker: https://huggingface.co/collections/zenlm/zen-reranker-search-relevance
- Zen LM: https://zenlm.io
- Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
- Lux Network: https://lux.network
- Script de instalacion del runtime: https://hanzo.sh
