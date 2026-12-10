# dragonscale-ai/kniv-v8-tiny-en

## Resumen

kniv-v8-tiny-en es un codificador transformer multi-tarea en inglés desarrollado por Dragonscale (dragonscale-ai) que combina un analisis linguistico completo con una capa de extraccion de conocimiento. Se construye sobre el codificador jhu-clsp/ettin-encoder-17m (17 millones de parametros) y se distribuye como estudiante destilado de dos modelos profesores de mayor tamano (kniv-v8-xlarge-u-en y kniv-v8-xlarge-d-en). Su proposito es convertir texto y conversaciones en hechos estructurados sin necesidad de definir un esquema de relaciones de antemano.

La version v8.1 incorpora dos novedades tecnicas: un verificador de hechos que relee cada candidato en su contexto para decidir si el texto lo afirma y fijar su polaridad y modalidad, y la extraccion de hechos sin esquema (sujeto, predicado, objeto) decodificados desde la capa linguistica. El modelo esta pensado para ejecutarse en CPU y navegador, con exportaciones ONNX en fp16 e int8.

Es relevante para desarrolladores que necesitan memoria estructurada para agentes, construccion de grafos de conocimiento o analisis documental con un coste computacional minimo, manteniendo una licencia permisiva Apache-2.0 y una ventana de 1.024 subtokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder multi-tarea (base ModernBERT / ettin-encoder-17m) con verificador de hechos |
| Parametros totales | 17 millones (modelo base ettin-encoder-17m) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1.024 subtokens por ventana |
| Tipos de cuantizacion | fp16, int8 (exportaciones ONNX cuantizadas) |
| Idiomas soportados | Ingles |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (grafos), tokenizer y paquete Python kniv_v8 |
| Version | kniv v8.1 (ettin-17m-s-v8f3t, verificador ettin-17m-s-v8f3t-ver3own), 2026-12-06 |
| Tamano del repositorio | 1,3 GB |
| Libreria | onnxruntime |
| Pipeline | token-classification |

## Arquitectura y entrenamiento

El modelo es un codificador transformer multi-tarea basado en ettin-encoder-17m, un encoder de tipo ModernBERT. Sobre la representacion del encoder se anaden cabeceras para multiples tareas linguisticas (etiquetado gramatical, morfologia, lematizacion, entidades nombradas, arboles de dependencias, roles semanticos, acto de dialogo y sentimiento por frase, y correferencia) y una capa de conocimiento que extrae entidades y hechos segun el esquema indicado en inferencia, o sin esquema. La version tiny es un estudiante destilado: su capa de conocimiento y su verificador aprendieron de los dos profesores v8 (kniv-v8-xlarge-u-en y kniv-v8-xlarge-d-en).

Respecto a v7.1, la capa linguistica del encoder se mantiene y se reentrena la capa de conocimiento. La model card reporta mejoras de 18 puntos de precision en textos cortos fuera de entrenamiento a igual recall, con 308 hechos falsos menos por cada 100 textos, y mejoras en relaciones nuevas (CoNLL04 de 0,203 a 0,456 con entidades gold; FewRel zero-shot de 0,773 a 0,849 en 5-way). No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO.

## Capacidades

- Analisis linguistico completo: etiquetado gramatical (POS), morfologia, lematizacion, entidades nombradas, arboles de dependencias, roles semanticos, acto de dialogo y sentimiento por frase, y correferencia.
- Extraccion de entidades y relaciones segun un esquema definido en tiempo de inferencia (nombre de tipo de entidad o de relacion, con descripcion opcional).
- Extraccion de hechos sin esquema (sujeto, predicado, objeto) decodificados desde la capa linguistica, mapeados a la relacion conocida mas cercana.
- Verificador de hechos: relee cada candidato en su contexto, decide si el texto lo afirma y fija polaridad, modalidad, titular y tiempo.
- Tratamiento de conversaciones multi-turno: cada hablante es una entidad, de modo que "I live in Berlin" produce el hecho (user, lives in, Berlin).
- Soporte de zero-shot para tipos de entidad y relaciones no vistas durante el entrenamiento.
- Orientado a memoria de agentes y construccion de grafos de conocimiento.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Memoria conversacional para agentes: el modelo procesa los turnos de una conversacion y devuelve hechos verificados por hablante (por ejemplo, usuario, lugar de residencia, empleador), lo que permite mantener un estado estructurado del usuario entre sesiones sin esquema predefinido.
- Construccion de grafos de conocimiento: a partir de documentos en ingles, extrae entidades y relaciones con polaridad y modalidad, adecuado para poblar un grafo con hechos verificados y descartar candidatos no afirmados por el texto.
- Analisis documental y busqueda semantica: la capa linguistica (lemas, dependencias, roles) permite indexar documentos con estructura gramatical y enriquecer la busqueda con entidades y relaciones.
- Verificacion de hechos en pipelines editoriales: el verificador relee cada candidato en su contexto y descarta los que el texto no afirma, util para revision automatica de resumenes o respuestas generadas.
- Procesamiento en el navegador o en el borde: al ser un modelo de 17 millones de parametros exportado a ONNX int8, puede ejecutarse en CPU y en navegador para analisis de texto en cliente sin enviar datos a un servidor.
- Analisis de conversaciones de atencion al cliente: clasificacion de actos de dialogo y sentimiento por frase combinada con extraccion de entidades (productos, organizaciones, ubicaciones) para enrutamiento y analitica.
- Preprocesamiento para pipelines de NLP: generacion de anotaciones linguisticas (POS, dependencias, correferencia) que alimentan modelos posteriores o sistemas de reglas.

## Benchmarks y rendimiento

Los datos disponibles en la model card son comparaciones con kniv-v7-tiny-en (v7.1.2) y no constituyen una tabla completa de benchmarks estandar. Se recogen a continuacion los valores reportados:

| Metrica | kniv-v8-tiny-en | kniv-v7-tiny-en (v7.1.2) |
|---|---|---|
| Precision en textos cortos fuera de entrenamiento (a igual recall) | +18 puntos | referencia |
| Hechos falsos por 100 textos | 308 menos | referencia |
| CoNLL04 (con entidades gold) | 0,456 | 0,203 |
| FewRel zero-shot (5-way) | 0,849 | 0,773 |
| Conversaciones de negocio con plantilla resueltas exactamente (de 400) | 147 | 22 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: al tratarse de un modelo de 17 millones de parametros, la inferencia en fp16 ocupa del orden de decenas de megabytes y en int8 aun menos; no se especifica una cifra exacta en la informacion disponible.
- GPU recomendadas: no requiere GPU; esta disenado para CPU y navegador. Cualquier GPU consumer (por ejemplo, RTX 4090) puede ejecutarlo con holgura.
- Cabe en GPU consumer: si, en cualquier GPU consumer e incluso en CPU.
- Opciones de despliegue: onnxruntime (requerido por el paquete kniv_v8), con dependencias tokenizers, numpy y huggingface_hub. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada; la model card lo describe como el modelo v8 mas pequeno y rapido, orientado a CPU y navegador.

## Comparativa con modelos similares

La model card incluye la familia kniv v8, que permite comparar variantes del mismo autor. No se dispone de datos de benchmarks frente a modelos de otros fabricantes.

| Modelo | Encoder base | Rol | Parametros | Contexto | Licencia |
|---|---|---|---|---|---|
| kniv-v8-tiny-en | ettin-encoder-17m | estudiante destilado | 17 M | 1.024 subtokens | Apache-2.0 |
| kniv-v8-small-en | ettin-encoder-32m | estudiante destilado | 32 M | no disponible | no disponible |
| kniv-v8-medium-en | ettin-encoder-68m | estudiante destilado | 68 M | no disponible | no disponible |
| kniv-v8-large-en | ModernBERT-base | estudiante destilado | no disponible | no disponible | no disponible |
| kniv-v8-xlarge-d-en | deberta-v3-large | profesor | no disponible | no disponible | no disponible |
| kniv-v8-xlarge-u-en | UltraBERT-380M | profesor | 380 M | no disponible | no disponible |

## Limitaciones y advertencias

- Solo admite ingles; el resto de idiomas queda fuera de alcance.
- Ventana de contexto limitada a 1.024 subtokens por ventana, lo que obliga a trocear documentos largos.
- Riesgo de alucinacion en la extraccion de hechos: aunque el verificador reduce falsos positivos, la model card reconoce errores y recomienda revision humana en dominios sensibles.
- Uso desaconsejado para tomar decisiones medicas, legales, financieras o laborales sobre personas sin revision.
- Prohibido el perfilado de individuos sin su consentimiento segun las indicaciones del autor.
- La capa linguistica (etiquetado, parsing, NER, roles semanticos, actos de dialogo y correferencia) es la misma que en v7.1.2, por lo que hereda sus limitaciones.
- El paquete kniv_v7 no ejecuta modelos v8 y omitiria el verificador; es necesario usar kniv_v8.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar las condiciones de los modelos base (ettin-encoder-17m) y de los profesores empleados en la destilacion.
- No se documentan sesgos especificos en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dragonscale-ai/kniv-v8-tiny-en
- Modelo base: https://huggingface.co/jhu-clsp/ettin-encoder-17m
- Version anterior: https://huggingface.co/dragonscale-ai/kniv-v7-tiny-en
- Profesor kniv-v8-xlarge-u-en: https://huggingface.co/dragonscale-ai/kniv-v8-xlarge-u-en
- Profesor kniv-v8-xlarge-d-en: https://huggingface.co/dragonscale-ai/kniv-v8-xlarge-d-en
- Variante kniv-v8-small-en: https://huggingface.co/dragonscale-ai/kniv-v8-small-en
- Variante kniv-v8-medium-en: https://huggingface.co/dragonscale-ai/kniv-v8-medium-en
- Variante kniv-v8-large-en: https://huggingface.co/dragonscale-ai/kniv-v8-large-en
