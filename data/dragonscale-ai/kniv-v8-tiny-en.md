# dragonscale-ai/kniv-v8-tiny-en

## Resumen

kniv-v8-tiny-en es un codificador transformer multitarea en ingles desarrollado por Dragonscale (dragonscale-ai), disenado para realizar analisis linguistico completo y extraccion de conocimiento en una sola pasada. Se construye sobre el encoder jhu-clsp/ettin-encoder-17m (17 millones de parametros) mediante destilacion desde dos modelos profesores de mayor tamano de la misma familia (kniv-v8-xlarge-d-en y kniv-v8-xlarge-u-en). Resuelve el problema de tener que encadenar multiples modelos especializados (NER, parsing, SRL, coreferencia, extraccion de relaciones) para construir memorias de agente o grafos de conocimiento.

La innovacion principal de la version v8 es la capa de conocimiento: permite nombrar tipos de entidad y relaciones en tiempo de inferencia sin reentrenamiento, y ademas ofrece extraccion de hechos sin esquema (sujeto, predicado, objeto). Incorpora un verificador de hechos que relee cada candidato en su contexto para decidir si el texto lo afirma y asignar polaridad, modalidad, titular y tiempo. Todo el paquete se distribuye en formato ONNX (fp16 e int8) junto con el tokenizador y el paquete Python `kniv_v8`, lo que permite ejecutarlo en CPU y en navegador.

Es relevante ahora porque ofrece extraccion estructurada de informacion con una huella de 17M de parametros y licencia Apache-2.0, lo que lo hace viable para memoria conversacional de agentes, busqueda semantica y analitica documental en entornos con recursos limitados o sin GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder multitarea (ModernBERT-style, base ettin-encoder-17m) con verificador de hechos |
| Parametros totales | 17M (encoder base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 subwords por ventana |
| Tipos de cuantizacion | fp16, int8 |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (grafos), tokenizer y paquete Python `kniv_v8` |
| Version | kniv v8.0 (`ettin-17m-s-v8f3t`, verificador `ettin-17m-s-v8f3t-ver3own`), 2026-11-28 |
| Tamano del repositorio | 0,9 GB |
| Pipeline | token-classification |

## Arquitectura y entrenamiento

El modelo es un encoder transformer multitarea derivado de ettin-encoder-17m. Sobre el encoder se anaden cabeceras para una capa linguistica (part-of-speech, morfologia, lemas, entidades nombradas, arboles de dependencia, roles semanticos, acto de dialogo y sentimiento por frase, coreferencia) y una capa de conocimiento (entidades de tipos definidos en inferencia, hechos para relaciones nombradas con polaridad, modalidad, titular y tiempo, y hechos sin esquema). La version v8 anade un verificador de hechos que relee cada candidato en su contexto y decide si el texto lo afirma.

El entrenamiento es por destilacion: el estudiante tiny aprende la capa de conocimiento y el verificador de dos profesores v8 (kniv-v8-xlarge-u-en basado en UltraBERT-380M y kniv-v8-xlarge-d-en basado en deberta-v3-large). La capa linguistica se mantiene de v7.1.2. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO; la model card solo indica que la capa de conocimiento se reentreno y que se evaluo en textos cortos reservados, CoNLL04, FewRel zero-shot y conversaciones de negocio con plantillas.

## Capacidades

- Analisis linguistico: part-of-speech, morfologia, lematizacion, entidades nombradas, dependencias sintacticas, roles semanticos, acto de dialogo y sentimiento por frase, y coreferencia.
- Extraccion de entidades con tipos definidos por el usuario en tiempo de inferencia (sin fine-tuning).
- Extraccion de relaciones con nombre y descripcion opcional definidos en inferencia.
- Hechos con metadatos: polaridad, modalidad, titular y tiempo para cada hecho extraido.
- Hechos sin esquema (sujeto, predicado, objeto) decodificados desde la capa linguistica, mapeados a la relacion conocida mas cercana.
- Verificador de hechos: relee cada candidato en su contexto y decide si el texto lo afirma.
- Modelado de conversaciones: cada hablante es una entidad, de modo que "I live in Berlin" produce `(user, lives in, Berlin)`.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no es un modelo generativo; aporta extraccion estructurada para memoria de agente, pero no razona ni genera texto.
- Capacidades multilingues: solo ingles.
- Capacidades especiales: ejecucion en CPU y navegador gracias a ONNX fp16/int8.

## Casos de uso

- Memoria conversacional de agentes: el modelo procesa cada turno con el hablante como entidad y extrae hechos como `(user, lives in, Berlin)`, que se almacenan en la memoria del agente sin necesidad de un esquema fijo.
- Construccion de grafos de conocimiento: a partir de documentos en ingles se extraen entidades y relaciones nombradas en inferencia, y el verificador descarta los hechos que el texto no afirma, reduciendo el ruido en el grafo.
- Busqueda y recuperacion semantica: los hechos estructurados y las entidades permiten indexar documentos por relaciones concretas en lugar de solo por similitud de embeddings.
- Analitica documental: extraccion de roles semanticos, dependencias y sentimiento por frase para resumir contratos, informes o articulos en ingles con trazabilidad por frase.
- Verificacion de afirmaciones (fact-checking): el verificador de hechos decide si un texto afirma un candidato y asigna polaridad y modalidad, util para validar resumenes o respuestas generadas por otros modelos.
- Procesamiento en navegador o en el borde: al distribuirse en ONNX int8/fp16 con 17M de parametros, puede ejecutarse en el cliente para anonimizar o estructurar texto antes de enviarlo a un servidor.
- Enriquecimiento de pipelines de NLP: sustituye el encadenamiento de modelos especializados (NER, SRL, coreferencia) por una sola pasada, reduciendo latencia y complejidad operativa.

## Benchmarks y rendimiento

Resultados publicados en la model card frente a kniv-v7-tiny-en (v7.1.2):

| Benchmark | v7.1 tiny | v8 tiny |
|---|---|---|
| Precision en textos cortos reservados (al recall de v7.1) | referencia | +18 puntos, 308 hechos falsos menos por 100 textos |
| CoNLL04 con entidades gold | 0,203 | 0,456 |
| FewRel zero-shot (5-way) | 0,773 | 0,849 |
| Conversaciones de negocio con plantillas (exactas sobre 400) | 22 | 147 |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni comparaciones con modelos de la competencia.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en fp16 e inferior a 0,5 GB en int8 para el encoder de 17M de parametros; el repositorio completo ocupa 0,9 GB.
- GPU recomendadas: no requiere GPU; cualquier GPU con soporte ONNX Runtime acelera la inferencia. Una RTX 4090 o A100 estan sobredimensionadas para este modelo.
- Cabe en GPU de consumo: si, en cualquier GPU consumer e incluso en CPU y navegador.
- Opciones de despliegue: ONNX Runtime (unica via documentada), con el paquete Python `kniv_v8` incluido en el repositorio. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada; la model card solo indica que es el modelo v8 mas pequeno y rapido, pensado para CPU y navegador.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| kniv-v8-tiny-en | 17M | 1.024 subwords | Apache-2.0 | ONNX fp16/int8 | Estudiante destilado, capa de conocimiento v8 con verificador |
| kniv-v8-small-en | 32M (ettin-encoder-32m) | no disponible | Apache-2.0 | no disponible | Estudiante destilado de la misma familia |
| kniv-v8-medium-en | 68M (ettin-encoder-68m) | no disponible | Apache-2.0 | no disponible | Estudiante destilado de la misma familia |
| kniv-v8-large-en | ModernBERT-base | no disponible | Apache-2.0 | no disponible | Estudiante destilado de la misma familia |
| kniv-v7-tiny-en | 17M | no disponible | Apache-2.0 | no disponible | Version anterior; peor en CoNLL04, FewRel y conversaciones |

No se dispone de comparaciones con modelos de extraccion de informacion de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles; el resto de idiomas queda fuera de alcance.
- No es un modelo generativo: no produce texto, razonamiento multi-paso ni respuestas conversacionales por si mismo.
- Riesgo de alucinacion en la extraccion: aunque el verificador reduce hechos falsos, la model card reconoce errores y recomienda revision humana cuando los errores importan.
- Uso prohibido o desaconsejado en decisiones medicas, legales, financieras o de empleo sobre personas sin revision.
- No debe usarse para perfilado de individuos sin consentimiento.
- La ventana de 1.024 subwords por ventana limita documentos largos; no se documenta estrategia de ventaneo o agregacion entre ventanas.
- No se documentan sesgos conocidos ni evaluaciones de equidad en la informacion disponible.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base ettin-encoder-17m debe verificarse por separado si se redistribuye.
- El paquete `kniv_v7` no ejecuta modelos v8 y omitiria el verificador; es necesario migrar a `kniv_v8`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dragonscale-ai/kniv-v8-tiny-en
- Modelo base: https://huggingface.co/jhu-clsp/ettin-encoder-17m
- Profesor kniv-v8-xlarge-u-en: https://huggingface.co/dragonscale-ai/kniv-v8-xlarge-u-en
- Profesor kniv-v8-xlarge-d-en: https://huggingface.co/dragonscale-ai/kniv-v8-xlarge-d-en
- Version anterior kniv-v7-tiny-en: https://huggingface.co/dragonscale-ai/kniv-v7-tiny-en
- Hermano kniv-v8-small-en: https://huggingface.co/dragonscale-ai/kniv-v8-small-en
- Hermano kniv-v8-medium-en: https://huggingface.co/dragonscale-ai/kniv-v8-medium-en
- Hermano kniv-v8-large-en: https://huggingface.co/dragonscale-ai/kniv-v8-large-en
- Organizacion en Hugging Face: https://huggingface.co/dragonscale-ai
