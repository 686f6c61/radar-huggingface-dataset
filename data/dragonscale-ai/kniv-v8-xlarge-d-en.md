# dragonscale-ai/kniv-v8-xlarge-d-en

## Resumen

kniv-v8-xlarge-d-en es un codificador transformer multitarea desarrollado por Dragonscale (dragonscale-ai) que combina un analisis linguistico completo del ingles con una capa de extraccion de conocimiento. Parte del modelo base microsoft/deberta-v3-large y se distribuye en formato ONNX con cuantizaciones fp16 e int8. Su proposito es convertir prosa y conversaciones en ingles en estructuras de entidades y hechos utilizables directamente por agentes, grafos de conocimiento o sistemas de busqueda, sin necesidad de ajuste fino para cada esquema.

La version v8 incorpora dos novedades tecnicas relevantes: un verificador de hechos que relee cada hecho candidato en su contexto para decidir si el texto lo afirma y fijar su polaridad y modalidad, y la extraccion de hechos sin esquema (sujeto, predicado, objeto) decodificados desde la capa linguistica. El modelo es uno de los dos profesores de la familia v8, junto con kniv-v8-xlarge-u-en, y se posiciona como la variante mas precisa sobre conversaciones de negocio con plantilla.

El modelo esta pensado exclusivamente para ingles, con una ventana de 512 subtokens por ventana de procesamiento, licencia Apache-2.0 y un repositorio de 21,3 GB que incluye los grafos ONNX, el tokenizador, la configuracion y el paquete Python `kniv_v8` necesario para la inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder multitarea (DeBERTa-v3-large) con verificador de hechos |
| Parametros totales | no disponible (modelo base deberta-v3-large, aproximadamente 435M, no confirmado en la informacion) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | hasta 512 subtokens por ventana |
| Tipos de cuantizacion | fp16, int8 |
| Idiomas soportados | ingles |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (grafos), tokenizer incluido en el repositorio |
| Version | kniv v8.1 (`deberta-v3-large-v8p3-d123t-span`, verificador `deberta-v3-large-v8p3-d123-ver3g`), 2026-12-06 |
| Modelo base | microsoft/deberta-v3-large |
| Tamano del repositorio | 21,3 GB |
| Libreria | onnxruntime |

## Arquitectura y entrenamiento

El modelo se construye sobre un codificador DeBERTa-v3-large y anade una capa de conocimiento entrenada especificamente para la extraccion de entidades y relaciones. La arquitectura es un encoder multitarea que produce, en una sola pasada, etiquetado gramatical, morfologia, lemas, entidades nombradas, arboles de dependencias, roles semanticos, acto de dialogo y sentimiento por frase, y correferencia. Sobre esa capa linguistica se apoya la capa de conocimiento, que extrae entidades de los tipos indicados en inferencia y hechos para las relaciones especificadas, con polaridad, modalidad, titular y tiempo para cada hecho.

La version v8 retrena la capa de conocimiento manteniendo el encoder y la capa linguistica de v7.1. Segun la model card, frente a kniv-v7-xlarge-d-en (v7.1.2) el modelo gana 24 puntos de precision en textos cortos de validacion con el mismo recall, con 154 hechos falsos menos por cada 100 textos. En relaciones nuevas mejora CoNLL04 de 0,429 a 0,525 con entidades gold y de 0,330 a 0,407 de extremo a extremo. El verificador de hechos, nuevo en v8, relee cada hecho candidato en su contexto para decidir si el texto lo afirma y fijar polaridad y modalidad. La extraccion sin esquema decodifica tripletas (sujeto, predicado, objeto) desde la capa linguistica y las mapea a la relacion conocida mas cercana. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon RLHF o DPO.

## Capacidades

- Analisis linguistico completo en ingles: etiquetado gramatical (POS), morfologia, lematizacion, entidades nombradas, arboles de dependencias, roles semanticos, acto de dialogo y sentimiento por frase, y correferencia.
- Extraccion de entidades de tipos definidos en inferencia (zero-shot respecto al esquema).
- Extraccion de relaciones definidas en inferencia, con nombre y descripcion opcional.
- Hechos con polaridad, modalidad, titular y tiempo asociados.
- Verificacion de hechos: relectura contextual de cada candidato para validar si el texto lo afirma.
- Extraccion de hechos sin esquema (sujeto, predicado, objeto) sin necesidad de definir relaciones.
- Modelado de hablantes como entidades en conversaciones, de modo que "I live in Berlin" produce el hecho (user, lives in, Berlin).
- Orientado a memoria de agentes y construccion de grafos de conocimiento.
- No soporta otros idiomas distintos del ingles.
- No se mencionan capacidades de vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Memoria conversacional de agentes: el modelo identifica a cada hablante como entidad y extrae hechos como lugar de residencia o empleador, lo que permite persistir el estado del usuario entre turnos sin definir un esquema previo.
- Construccion de grafos de conocimiento: a partir de documentos en ingles, extrae entidades y relaciones configurables en inferencia y genera tripletas listas para ingestar en una base de datos de grafos.
- Analisis de documentos y busqueda semantica: la capa linguistica (lemas, dependencias, roles semanticos) permite indexar pasajes con estructura sintactica y semantica, mejorando la recuperacion sobre texto plano.
- Verificacion de afirmaciones: el verificador de hechos relee cada candidato en su contexto y asigna polaridad y modalidad, util para comprobar si un texto afirma, niega o condiciona un hecho.
- Extraccion de informacion sin esquema: cuando no se conoce de antemano el dominio, el modelo produce tripletas sujeto-predicado-objeto y las mapea a relaciones conocidas, lo que sirve para exploracion inicial de corpus.
- Analisis de conversaciones de negocio: segun la model card, acierta de forma exacta en 343 de 400 conversaciones con plantilla y en 67 de 212 conversaciones naturales, lo que lo hace adecuado para extraer acuerdos y datos de clientes en soporte o ventas.
- Enriquecimiento de pipelines de NLP: al ser un encoder multitarea en ONNX, puede sustituir varios modelos especializados (NER, POS, dependencias, sentimiento) por una sola pasada.

## Benchmarks y rendimiento

Los datos disponibles en la model card son comparativos frente a la version anterior, no benchmarks estandar publicos:

| Metrica | kniv-v8-xlarge-d-en | kniv-v7-xlarge-d-en (v7.1.2) |
|---|---|---|
| Precision en textos cortos de validacion (mismo recall) | +24 puntos | linea base |
| Hechos falsos por 100 textos | 154 menos | linea base |
| CoNLL04 con entidades gold | 0,525 | 0,429 |
| CoNLL04 de extremo a extremo | 0,407 | 0,330 |
| Conversaciones con plantilla exactas | 343 de 400 | 146 de 400 |
| Conversaciones naturales de negocio exactas | 67 de 212 | 9 de 212 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El repositorio ocupa 21,3 GB e incluye grafos ONNX en fp16 e int8; el modelo base DeBERTa-v3-large ronda los 435M de parametros, por lo que la inferencia en fp16 requeriria aproximadamente 1 GB de pesos y en int8 alrededor de 0,5 GB, mas el espacio de activaciones y el verificador.
- GPU recomendadas: no especificadas en la informacion. Por tamano, el modelo cabe en GPU de consumo como RTX 3060, RTX 4060 o superiores; para lotes grandes o despliegue en servidor se usarian A100, H100 o L4.
- Cabe en GPU de consumo: si, por el tamano del encoder, aunque no se confirma en la model card.
- Opciones de despliegue: onnxruntime es la via oficial (paquete `kniv_v8` incluido en el repositorio). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un encoder ONNX de este tipo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Base | Parametros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|---|
| kniv-v8-xlarge-d-en | deberta-v3-large | no disponible | 512 subtokens | Encoder multitarea + extraccion de conocimiento | Apache-2.0 |
| kniv-v8-xlarge-u-en | UltraBERT-380M | no disponible | no disponible | Encoder multitarea + extraccion de conocimiento (profesor) | Apache-2.0 |
| kniv-v8-large-en | ModernBERT-base | no disponible | no disponible | Estudiante destilado | Apache-2.0 |
| kniv-v7-xlarge-d-en | deberta-v3-large | no disponible | 512 subtokens | Version anterior, sin verificador ni hechos sin esquema | Apache-2.0 |

No se dispone de comparativas con modelos de extraccion de informacion de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Solo procesa ingles; el resto de idiomas queda fuera de alcance.
- Ventana de 512 subtokens por ventana, lo que obliga a segmentar documentos largos.
- Riesgo de alucinacion en la extraccion de hechos: aunque el verificador reduce falsos positivos, la model card recomienda revision humana en dominios sensibles.
- No debe usarse para tomar decisiones medicas, legales, financieras o laborales sobre personas sin revision.
- Prohibido el perfilado de individuos sin consentimiento segun la model card.
- La precision sobre conversaciones naturales de negocio es limitada (67 de 212 exactas), por lo que en produccion conviene validar los hechos extraidos.
- El paquete `kniv_v7` no ejecuta modelos v8; es necesario usar `kniv_v8`, aunque ambos pueden cargarse en el mismo proceso.
- No se detallan sesgos conocidos en la informacion disponible.
- El uso comercial esta permitido por la licencia Apache-2.0, sin restricciones adicionales indicadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dragonscale-ai/kniv-v8-xlarge-d-en
- Version anterior: https://huggingface.co/dragonscale-ai/kniv-v7-xlarge-d-en
- Modelo profesor alternativo: https://huggingface.co/dragonscale-ai/kniv-v8-xlarge-u-en
- Estudiante destilado large: https://huggingface.co/dragonscale-ai/kniv-v8-large-en
- Estudiante destilado medium: https://huggingface.co/dragonscale-ai/kniv-v8-medium-en
- Estudiante destilado small: https://huggingface.co/dragonscale-ai/kniv-v8-small-en
- Estudiante destilado tiny: https://huggingface.co/dragonscale-ai/kniv-v8-tiny-en
- Modelo base: https://huggingface.co/microsoft/deberta-v3-large
