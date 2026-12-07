# lna-ecir2026/monot5-base.lna-trecrag25-collections

## Resumen

monot5-base.lna-trecrag25-collections es un conjunto de clasificadores de nuggets a nivel de tema (DT) y a nivel de nugget (DTN) desarrollado por el grupo lna-ecir2026 para la evaluacion de sistemas RAG en el marco de TREC RAG 2024. El modelo parte de castorini/monot5-base-msmarco-10k, un reranker MonoT5 de tipo encoder-decoder, y lo afina para una tarea concreta: dado un nugget (una afirmacion atomica que deberia estar cubierta por una respuesta) y la respuesta completa de un sistema RAG, predecir la probabilidad de que la respuesta soporte dicho nugget.

El repositorio contiene 56 modelos de tema (DT), cada uno con un fine-tune completo sobre un topic concreto, y 779 adaptadores LoRA especificos de nugget (DTN) que se aplican sobre el backbone del tema correspondiente. Todos los modelos comparten un unico tokenizer cargado desde la raiz del repositorio, y cada carpeta se carga mediante el parametro `subfolder` de `from_pretrained`.

La relevancia del modelo reside en su uso como juez automatico para la evaluacion de sistemas de generacion aumentada por recuperacion: permite medir la cobertura de nuggets de las respuestas RAG con un clasificador binario calibrado, sustituyendo o complementando la evaluacion manual. La licencia Apache 2.0 y su naturaleza de modelo pequeno (base T5) lo hacen desplegable en infraestructura modesta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder T5 (MonoT5), con adaptadores LoRA en la etapa DTN |
| Parametros totales | no disponible (modelo base T5-base, ~220M; el repo agrega 56 backbones DT y 779 adaptadores LoRA) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens de entrada; el cuerpo de la consulta se trunca y se conserva siempre la cola ` Relevant:</s>` |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (backbones DT y adaptadores LoRA); tokenizer en tokenizer.json, tokenizer_config.json, special_tokens_map.json y spiece.model |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura MonoT5: un T5-base encoder-decoder reformulado como clasificador de relevancia. La entrada se construye como `Query: {nugget} Document: {answer} Relevant:</s>`, y la puntuacion se obtiene aplicando softmax sobre los logits de los tokens `▁false` y `▁true` en el primer paso del decodificador, tomando la probabilidad de `▁true` como P(soporte). En la variante ragtime, el lado del nugget incluye las respuestas de referencia con el formato `{nugget} (Reference answers) {a1}; {a2}`.

El entrenamiento es jerarquico en tres etapas. La etapa D es un fine-tune completo sobre el conjunto de datos completo, partiendo de castorini/monot5-base-msmarco-10k. La etapa DT parte de D y aplica un fine-tune completo adicional sobre un unico tema (56 temas en total). La etapa DTN parte del modelo DT del tema y anade un adaptador LoRA especifico de nugget (779 nuggets). La etiqueta positiva corresponde a asignacion `support`; `partial_support` y `not_support` se codifican como 0. No se detalla en la informacion disponible el numero de tokens de entrenamiento ni la composicion exacta del dataset.

## Capacidades

- Clasificacion binaria de soporte: dado un par (nugget, respuesta RAG), devuelve P(soporte) con umbral recomendado de 0,5.
- Evaluacion a nivel de tema (DT): un unico modelo por tema evalua cualquier nugget de ese tema.
- Evaluacion a nivel de nugget (DTN): adaptador LoRA especifico por nugget para mayor precision.
- Procesamiento de respuestas completas de sistemas RAG, no solo fragmentos.
- Soporte de respuestas de referencia en el lado del nugget (variante ragtime).
- Carga independiente con solo `torch`, `transformers`, `peft` y `huggingface_hub`.
- Capacidades multilingues: limitadas al ingles.
- No dispone de tool calling, function calling, modo thinking, vision ni audio.

## Casos de uso

- Evaluacion automatica de sistemas RAG: el modelo puntua cada par (nugget, respuesta) y permite calcular cobertura de nuggets sobre un conjunto de consultas, sustituyendo parte de la anotacion manual en experimentos de recuperacion y generacion.
- Benchmarking de pipelines de generacion: integrado en un harness de evaluacion, compara variantes de recuperadores y generadores midiendo la probabilidad media de soporte por nugget y por tema.
- Analisis de errores por tema: al disponer de un backbone DT por topic, permite aislar que temas concentran respuestas con baja cobertura y dirigir la inspeccion manual.
- Filtrado de respuestas en produccion: con umbral 0,5, descarta respuestas que no cubren los nuggets criticos antes de mostrarlas al usuario final.
- Investigacion en metricas de evaluacion: sirve como juez de referencia en estudios sobre metricas de fidelidad y cobertura en RAG, aprovechando la separacion entre etapas D, DT y DTN.
- Evaluacion de sistemas de pregunta-respuesta biomedica y de dominio general: el ejemplo de la model card usa una respuesta sobre recuento de globulos blancos, lo que ilustra su aplicacion a dominios especializados con nuggets atomicos.
- Despliegue en CPU: al ser un T5-base, la inferencia es viable en CPU para lotes pequenos, lo que facilita su inclusion en pipelines de evaluacion sin GPU.

## Benchmarks y rendimiento

Evaluacion en el split de test (25% de las ejecuciones reservadas), umbral 0,5, sobre todos los pares de test (n=8.532). La informacion proporcionada incluye la fila D completa y la fila DT truncada; no se dispone de los valores completos de DT ni de DTN.

| Etapa | Precision | Recall | F1 | Accuracy |
|---|---|---|---|---|
| D | 0,909 | 0,877 | 0,893 | 0,930 |
| DT | no disponible (truncado en la informacion) | no disponible | no disponible | no disponible |
| DTN | no disponible | no disponible | no disponible | no disponible |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: un backbone T5-base en fp32 ocupa aproximadamente 0,9 GB; en fp16, alrededor de 0,45 GB. Los adaptadores LoRA anaden una cantidad marginal. El repositorio completo (70,2 GB) contiene todos los backbones y adaptadores, pero en inferencia solo se carga un backbone DT y, opcionalmente, un adaptador.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para un backbone en fp16; A100, H100, RTX 4090, RTX 3090 o T4 son suficientes. La carga de varios backbones DT en paralelo requiere planificacion de memoria.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna (RTX 3060 en adelante) e incluso en CPU para lotes pequenos.
- Opciones de despliegue: carga directa con `transformers` y `peft` segun el ejemplo de la model card; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, y al ser un modelo de clasificacion con logits sobre tokens concretos, el despliegue con esos servidores requeriria adaptaciones.
- Latencia y throughput: no disponibles en la informacion proporcionada. La longitud maxima de 512 tokens y el unico paso de decodificacion sugieren una latencia baja por par, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| monot5-base.lna-trecrag25-collections | T5-base (~220M) + LoRA | 512 tokens | Clasificacion de soporte de nuggets en RAG | apache-2.0 | Hugging Face |
| castorini/monot5-base-msmarco-10k | T5-base (~220M) | 512 tokens | Reranking de pasajes | apache-2.0 | Hugging Face |
| DylanJHJ/monot5-base.lna-trecrag25-D | T5-base (~220M) | 512 tokens | Clasificacion de nuggets a nivel de dataset | no disponible | Hugging Face |

La comparativa con otros jueces de RAG de proposito general no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo solo soporta ingles; no se ha validado su comportamiento en otros idiomas.
- La entrada se trunca a 512 tokens: respuestas RAG largas pierden parte del contenido, lo que puede infraestimar el soporte de nuggets cubiertos al final del texto.
- La etiqueta positiva agrupa `support` y descarta `partial_support`, de modo que el modelo no distingue soporte parcial de soporte total.
- Es un juez automatico y puede presentar sesgos y errores de calibracion; el umbral 0,5 es una recomendacion, no una garantia.
- Existe riesgo de alucinacion en la clasificacion: respuestas plausibles pero no verificadas pueden recibir puntuaciones altas.
- El repositorio es grande (70,2 GB) por contener todos los backbones y adaptadores; conviene descargar solo las subcarpetas necesarias.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base MonoT5 y sus datos de entrenamiento pueden tener condiciones adicionales que deben revisarse.
- No se documentan resultados completos de las etapas DT y DTN en la informacion disponible, lo que limita la evaluacion de la mejora respecto a D.
- No dispone de soporte para tool calling, agentes ni razonamiento multi-paso; su uso esta restringido a clasificacion de pares (nugget, respuesta).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lna-ecir2026/monot5-base.lna-trecrag25-collections
- Modelo base: https://huggingface.co/castorini/monot5-base-msmarco-10k
- Modelo de etapa D: https://huggingface.co/DylanJHJ/monot5-base.lna-trecrag25-D
- Coleccion LNA: https://huggingface.co/collections/lna-ecir2026/lna-6aff27c627a3d3478f245a88
