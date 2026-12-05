# moeshawky/RockAndEgg-313M

## Resumen

RockAndEgg-313M es un derivado compacto del modelo base Qwen3-0.6B-Base, publicado por el autor independiente moeshawky. No se trata de un modelo generativo ni de un clasificador entrenado para una tarea concreta, sino de un backbone de representacion y clasificacion obtenido mediante cirugia de modelo: se conservan unicamente las 10 primeras capas transformer del donante original de 28 capas, manteniendo intactos el ancho oculto, la topologia de atencion, el tokenizador y el vocabulario.

El resultado es un transformer causal de aproximadamente 312,9 millones de parametros (frente a los 596,1 millones del Qwen3-0.6B-Base), lo que supone una reduccion de profundidad del 64,3 % y de parametros del 47,5 %. La atencion sigue siendo causal con GQA, no bidireccional, un detalle relevante para quien venga del mundo BERT/DeBERTa.

Su relevancia actual reside en que ofrece un backbone pequeno, derivado de Qwen3 y con licencia Apache-2.0, pensado para fine-tuning downstream en clasificacion, regresion, ranking y extraccion de caracteristicas semanticas. Se distribuye deliberadamente sin cabeza de clasificacion, de modo que cada usuario defina su espacio de etiquetas y su objetivo. Existe una version posterior, RockAndEgg-313M-v2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal decoder-only derivado de Qwen3 (GQA), truncado en profundidad |
| Parametros totales | 312.892.928 (aprox. 312,9M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en BF16-compatible; repo de 0,6 GB) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

RockAndEgg-313M no ha sido entrenado desde cero ni destilado: es el resultado de una truncacion fisica de profundidad sobre Qwen3-0.6B-Base (revision `da87bfb608c14b7cf20ba1ce41287e8de496c0cd`). Se retienen las capas transformer 0 a 9 de las 28 originales, conservando hidden size de 1024, tamano FFN/intermedio de 3072, 16 cabezas de query, 8 cabezas KV, dimension de cabeza de 128, vocabulario de 151.936 tokens y tokenizador Qwen3 sin modificaciones. El mecanismo de atencion es causal GQA, identico al del donante.

No hay destilacion, no hay reduccion de ancho, no hay cirugia de tokenizador y no se ha realizado un post-entrenamiento especifico de la tarea. El modelo se publica como un `Qwen3Model` sin cabeza, con aproximadamente 312,89M de parametros en el backbone; una cabeza lineal de 8 etiquetas anadiria solo 8.192 pesos. La model card no documenta datos de entrenamiento adicionales, numero de tokens, RLHF ni DPO, porque el proceso consiste exclusivamente en el truncado del modelo donante.

## Capacidades

- Extraccion de caracteristicas y representaciones semanticas a partir de texto (pipeline `feature-extraction`).
- Clasificacion de texto de una sola etiqueta tras anadir y entrenar una cabeza lineal.
- Clasificacion multietiqueta con objetivo tipo binary cross-entropy sobre etiquetas independientes.
- Regresion y ranking/scoring sobre representaciones del backbone.
- Punto de partida para investigacion comparativa entre representaciones derivadas de decoders causales y clasificadores de la familia BERT/DeBERTa.
- No incluye tool calling, function calling, capacidades de agente, vision, audio ni modo de razonamiento explicito.
- No es un modelo generativo de texto: se usa como backbone, no como LM para producir respuestas.

## Casos de uso

- Clasificacion de tickets de soporte: se anade una cabeza lineal sobre el backbone y se entrena con las categorias propias de la empresa; el modelo es ligero y cabe en GPU de consumo.
- Moderacion de contenido multietiqueta: se entrena con objetivos independientes (spam, toxicidad, off-topic) aprovechando la salida de representaciones del backbone.
- Scoring de relevancia en busqueda: se usa como encoder compacto para puntuar pares consulta-documento en un pipeline de ranking, dado su bajo coste de inferencia.
- Extraccion de embeddings para similitud semantica: se emplea el estado oculto como vector de caracteristicas en sistemas de deduplicacion o clustering de documentos.
- Clasificacion de intenciones en asistentes conversacionales: fine-tuning rapido sobre un conjunto pequeno de etiquetas de intencion, con inferencia de baja latencia.
- Investigacion academica sobre pruning: sirve como caso controlado para estudiar el impacto del truncado de profundidad en la calidad de las representaciones frente al modelo donante completo.
- Clasificacion de sentimiento o topicos en dominios verticales: el backbone se adapta con pocos datos y una cabeza pequena, sin necesidad de desplegar un LLM generativo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,6 GB en BF16 para los pesos del backbone; con una cabeza de clasificacion el incremento es despreciable (miles de pesos).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; A100, H100 o RTX 4090 no son necesarias para inferencia, aunque pueden acelerar el fine-tuning.
- Cabe en GPU de consumo: si, practicamente en cualquier GPU consumer moderna (GTX 1650 en adelante) e incluso en CPU para lotes pequenos.
- Opciones de despliegue: transformers, Text Embeddings Inference (tag `text-embeddings-inference`), y en general cualquier runtime compatible con safetensors y arquitectura Qwen3.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo se espera baja latencia, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RockAndEgg-313M | 312,9M | no disponible | Backbone causal truncado (Qwen3) | Apache-2.0 | Hugging Face |
| Qwen3-0.6B-Base (donante) | 596,1M | no disponible | Decoder causal completo | Apache-2.0 | Hugging Face |
| BERT-base | 110M | 512 tokens | Encoder bidireccional | Apache-2.0 | Hugging Face |
| DeBERTa-v3-base | 86M (backbone) | 512 tokens | Encoder bidireccional | MIT | Hugging Face |

La comparacion de rendimiento frente a estas alternativas no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- No es un clasificador entrenado: sin fine-tuning downstream, la cabeza de clasificacion se inicializa aleatoriamente y no tiene semantica de tarea.
- La atencion es causal, no bidireccional; para tareas de clasificacion puede comportarse de forma distinta a encoders como BERT o DeBERTa y no se ha documentado una comparacion empirica.
- Al ser un truncado de profundidad sin destilacion, es esperable una perdida de capacidad de representacion respecto al Qwen3-0.6B-Base completo; no se han publicado metricas que la cuantifiquen.
- Riesgo de alucinacion y sesgos: no evaluado ni documentado en la model card.
- Idiomas soportados: no disponibles; hereda el tokenizador Qwen3, pero no se declara cobertura linguistica.
- Longitud de contexto: no disponible; conviene verificar la configuracion del modelo antes de usarlo con secuencias largas.
- Licencia Apache-2.0 permite uso comercial, pero el autor declara que el modelo es un derivado independiente no afiliado ni respaldado por Qwen o Alibaba.
- Existe una version posterior (RockAndEgg-313M-v2); conviene evaluar si es preferible para nuevos proyectos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/moeshawky/RockAndEgg-313M
- Version posterior: https://huggingface.co/moeshawky/RockAndEgg-313M-v2
- Modelo donante: https://huggingface.co/Qwen/Qwen3-0.6B-Base
- Repositorio transformers: https://github.com/huggingface/transformers
- Text Embeddings Inference: https://github.com/huggingface/text-embeddings-inference
