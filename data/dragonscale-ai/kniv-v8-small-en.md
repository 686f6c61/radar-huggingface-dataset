# dragonscale-ai/kniv-v8-small-en

## Resumen

kniv-v8-small-en es un codificador transformer multitarea en inglés desarrollado por Dragonscale (dragonscale-ai), destilado a partir de los modelos profesores kniv-v8-xlarge-u-en y kniv-v8-xlarge-d-en, y construido sobre el encoder jhu-clsp/ettin-encoder-32m (32 millones de parametros). Resuelve dos capas de analisis en una sola pasada: una capa linguistica (etiquetado gramatical, morfologia, lemas, entidades nombradas, arboles de dependencias, roles semanticos, actos de dialogo, sentimiento y correferencia) y una capa de conocimiento (extraccion de entidades y relaciones definidas en tiempo de inferencia, mas hechos sin esquema).

La novedad principal de la version v8 es el verificador de hechos, que relee cada candidato en su contexto para decidir si el texto lo afirma y fijar su polaridad y modalidad, junto con la extraccion de hechos (sujeto, predicado, objeto) sin esquema de relaciones predefinido. El modelo esta disenado para memoria de agentes, grafos de conocimiento, busqueda y analitica documental sin necesidad de fine-tuning.

Con solo 32 millones de parametros, se posiciona como la segunda opcion mas ligera de la familia v8 (por encima del tiny de 17M y por debajo del medium de 68M, large con ModernBERT-base y los dos xlarge profesores). Su licencia Apache-2.0 y su empaquetado en ONNX con cuantizacion fp16 e int8 lo hacen adecuado para despliegues de baja latencia y entornos con recursos limitados, siempre que el texto sea en ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder multitarea (ModernBERT, base ettin-encoder-32m) con verificador de hechos |
| Parametros totales | 32 millones (encoder base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | hasta 1.024 subwords por ventana |
| Tipos de cuantizacion | fp16, int8 |
| Idiomas soportados | ingles |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (grafos), tokenizer, settings y paquete Python kniv_v8 |
| Version | kniv v8.1 (ettin-32m-v8f2t, verificador ettin-32m-v8f2t-ver3biz), 2026-12-06 |
| Modelo base | jhu-clsp/ettin-encoder-32m |
| Tamano del repo | 2.1 GB |
| Pipeline | token-classification |
| Libreria | onnx |

## Arquitectura y entrenamiento

El modelo es un encoder transformer multitarea derivado de ettin-encoder-32m, un encoder de la familia ModernBERT. Sobre esa base se anaden cabezas para las tareas linguisticas (POS, morfologia, lemas, NER, dependencias, roles semanticos, acto de dialogo, sentimiento y correferencia) y para la capa de conocimiento (extraccion de entidades y relaciones, hechos sin esquema y verificador de hechos). La version v8 mantiene el encoder y la capa linguistica de v7.1 y reentrena la capa de conocimiento.

El modelo small es un estudiante destilado: su capa de conocimiento y su verificador aprendieron de los dos profesores v8 xlarge (kniv-v8-xlarge-u-en, basado en UltraBERT-380M, y kniv-v8-xlarge-d-en, basado en deberta-v3-large). La model card no detalla el numero de tokens de entrenamiento ni la composicion exacta del dataset, por lo que esos datos no estan disponibles. La innovacion tecnica destacable es el verificador de hechos, que relee cada hecho candidato en su contexto para confirmar si el texto lo afirma y asignar polaridad y modalidad; a ello se suma la decodificacion de hechos sin esquema a partir de la capa linguistica, mapeados despues a la relacion conocida mas cercana.

## Capacidades

- Analisis linguistico completo: part of speech, morfologia, lematizacion, entidades nombradas, arboles de dependencias, roles semanticos, acto de dialogo y sentimiento por frase, y correferencia.
- Extraccion de entidades y relaciones definidas por el usuario en tiempo de inferencia (nombre y descripcion opcional), sin fine-tuning.
- Hechos sin esquema: tripletas (sujeto, predicado, objeto) decodificadas de la capa linguistica, filtradas por el verificador y mapeadas a la relacion conocida mas cercana.
- Verificador de hechos: decide si el texto afirma cada candidato y fija su polaridad y modalidad.
- Atribucion de hechos con titular y tiempo: en conversaciones, cada hablante es una entidad, de modo que "I live in Berlin" produce (user, lives in, Berlin).
- Soporte para memoria conversacional y de agentes mediante la extraccion de hechos por hablante.
- Capacidad zero-shot para tipos de entidad y relaciones no vistos durante el entrenamiento.
- No dispone de generacion de texto, razonamiento generativo, codigo, matematicas ni vision: es un encoder de extraccion, no un modelo generativo.
- Soporte de tool calling / function calling: no disponible (fuera del alcance de un encoder de extraccion).

## Casos de uso

- Memoria de agentes conversacionales: el modelo procesa los turnos de una conversacion y extrae hechos atribuidos a cada hablante (por ejemplo, (user, lives in, Berlin)), lo que permite construir una memoria estructurada y persistente del agente sin esquema previo.
- Construccion de grafos de conocimiento: a partir de documentos en ingles, extrae entidades y relaciones definidas por el usuario y hechos sin esquema, que se pueden cargar directamente en una base de datos de grafo para analitica o busqueda.
- Analitica documental: el analisis linguistico por frase (POS, dependencias, roles semanticos, sentimiento) permite enriquecer corpus de documentos para tareas de clasificacion, resumen extractivo o mineria de opiniones.
- Verificacion de hechos en pipelines de datos: el verificador relee candidatos en contexto y descarta los que el texto no afirma, lo que reduce falsos positivos antes de alimentar un sistema de knowledge graph o un motor de busqueda.
- Enriquecimiento de busqueda empresarial: la extraccion zero-shot de entidades y relaciones sobre descripciones de negocio (por ejemplo, conversaciones comerciales) permite indexar hechos estructurados y mejorar la recuperacion semantica.
- Procesamiento de conversaciones de atencion al cliente: la clasificacion de actos de dialogo y sentimiento por frase, junto con la extraccion de hechos por hablante, sirve para analizar interacciones y detectar intenciones sin modelos generativos.
- Preprocesado ligero en produccion: con 32M de parametros y formatos fp16/int8 en ONNX, se puede ejecutar en CPU o GPU de gama baja para tareas de etiquetado y extraccion de alto volumen con baja latencia.

## Benchmarks y rendimiento

La model card proporciona comparaciones frente a kniv-v7-small-en (v7.1.2), pero no una tabla completa de benchmarks estandar (MMLU, HumanEval, GSM8K). Los datos disponibles son:

| Metrica | kniv-v8-small-en | kniv-v7-small-en (v7.1.2) |
|---|---|---|
| Precision en textos cortos held-out (al recall de v7.1 small) | +14 puntos | linea base |
| Falsos hechos por 100 textos | 244 menos | linea base |
| CoNLL04 (con entidades gold) | 0,419 | 0,217 |
| Conversaciones de negocio templadas exactas | 198 de 400 | 77 de 400 |
| Conversaciones de negocio naturales exactas | 34 de 212 | 4 de 212 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un encoder de 32M de parametros, el modelo en fp16 ocupa aproximadamente 64 MB de pesos y en int8 unos 32 MB; el consumo real depende del runtime ONNX y del tamano de lote.
- GPU recomendadas: cualquier GPU moderna es suficiente; el modelo cabe holgadamente en RTX 4090, A100, H100 y GPUs de gama de entrada. Tambien puede ejecutarse en CPU.
- Cabe en GPU de consumo: si, en cualquier GPU de consumo actual e incluso en CPU, dado su reducido tamano.
- Opciones de despliegue: ONNX Runtime (dependencia indicada en la model card), con el paquete Python kniv_v8 incluido en el repositorio. No se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI, que estan orientados a modelos generativos.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kniv-v8-small-en | 32M | 1.024 subwords | Encoder multitarea con verificador de hechos | Apache-2.0 | Hugging Face, ONNX |
| kniv-v8-tiny-en | 17M (ettin-encoder-17m) | no disponible | Estudiante destilado, misma familia | Apache-2.0 | Hugging Face |
| kniv-v8-medium-en | 68M (ettin-encoder-68m) | no disponible | Estudiante destilado, misma familia | Apache-2.0 | Hugging Face |
| kniv-v8-large-en | ModernBERT-base | no disponible | Estudiante destilado, misma familia | Apache-2.0 | Hugging Face |

La comparativa se limita a la propia familia kniv v8, ya que la informacion proporcionada no incluye datos de modelos de extraccion de entidades y relaciones de otros autores. No disponible para alternativas externas.

## Limitaciones y advertencias

- Solo soporta ingles; el rendimiento en otros idiomas no esta cubierto.
- Es un encoder de extraccion, no un modelo generativo: no genera texto, no razona de forma generativa ni resuelve tareas de codigo o matematicas.
- Riesgo de alucinacion de hechos: aunque el verificador reduce falsos positivos (244 menos por 100 textos frente a v7.1), persisten errores; no se debe actuar sobre hechos extraidos sin revision en dominios criticos (medico, legal, financiero o decisiones laborales sobre personas).
- Uso no permitido segun la model card: perfilado de individuos sin su consentimiento.
- La ventana de contexto es de 1.024 subwords por ventana, lo que limita el analisis de documentos largos sin segmentacion previa.
- La interfaz requiere el paquete kniv_v8; kniv_v7 no ejecuta modelos v8 (se saltaria el verificador).
- La licencia Apache-2.0 permite uso comercial, pero el modelo se distribuye como ONNX con dependencias de runtime (onnxruntime, tokenizers, numpy, huggingface_hub) que deben gestionarse en produccion.
- Los datos de entrenamiento (tokens, composicion del dataset, uso de RLHF/DPO) no estan disponibles en la model card, lo que limita la evaluacion de sesgos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dragonscale-ai/kniv-v8-small-en
- Modelo base: https://huggingface.co/jhu-clsp/ettin-encoder-32m
- Version anterior: https://huggingface.co/dragonscale-ai/kniv-v7-small-en
- Profesor kniv-v8-xlarge-u-en: https://huggingface.co/dragonscale-ai/kniv-v8-xlarge-u-en
- Profesor kniv-v8-xlarge-d-en: https://huggingface.co/dragonscale-ai/kniv-v8-xlarge-d-en
- kniv-v8-tiny-en: https://huggingface.co/dragonscale-ai/kniv-v8-tiny-en
- kniv-v8-medium-en: https://huggingface.co/dragonscale-ai/kniv-v8-medium-en
- kniv-v8-large-en: https://huggingface.co/dragonscale-ai/kniv-v8-large-en
- Perfil del autor: https://huggingface.co/dragonscale-ai
