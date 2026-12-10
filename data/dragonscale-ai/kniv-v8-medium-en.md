# dragonscale-ai/kniv-v8-medium-en

## Resumen

kniv-v8-medium-en es un codificador transformer multi-tarea en ingles desarrollado por Dragonscale (dragonscale-ai) que unifica en un unico modelo el analisis linguistico completo y la extraccion de conocimiento estructurado. Se construye sobre el codificador base jhu-clsp/ettin-encoder-68m (68 millones de parametros, familia ModernBERT) y se distribuye en formato ONNX con variantes cuantizadas fp16 e int8. El modelo resuelve un problema practico: obtener etiquetado morfosintactico, entidades, dependencias, roles semanticos y hechos estructurados sin necesidad de fine-tuning por tarea ni de definir un esquema de relaciones de antemano.

La version v8 anade dos capacidades nuevas respecto a v7.1: un verificador de hechos que relee cada candidato en su contexto para decidir si el texto lo afirma y fijar su polaridad y modalidad, y la extraccion de hechos sin esquema, que decodifica tripletas (sujeto, predicado, objeto) directamente de la capa linguistica y las mapea a la relacion conocida mas cercana. Este modelo medium es un estudiante destilado de los dos profesores xlarge de la familia v8 (kniv-v8-xlarge-u-en sobre UltraBERT-380M y kniv-v8-xlarge-d-en sobre deberta-v3-large).

La relevancia actual reside en su orientacion a memoria de agentes y grafos de conocimiento: en una conversacion cada interlocutor es una entidad, de modo que una frase como "I live in Berlin" produce el hecho (user, lives in, Berlin). Con 1.024 subvocablos de ventana, licencia Apache-2.0 y un paquete Python incluido en el propio repositorio, esta pensado para integrarse en pipelines de extraccion de informacion en produccion sin dependencias de infraestructura pesada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder multi-tarea (familia ModernBERT) con verificador de hechos |
| Parametros totales | 68 millones (ettin-encoder-68m) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | hasta 1.024 subvocablos por ventana |
| Tipos de cuantizacion | fp16, int8 |
| Idiomas soportados | ingles |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (grafos exportados con tokenizer y settings) |
| Modelo base | jhu-clsp/ettin-encoder-68m |
| Version | kniv v8.1 (ettin-68m-v8f3t, verificador ettin-68m-v8f3t-ver3biz), 2026-12-06 |
| Libreria | onnxruntime |
| Tamano del repositorio | 4,2 GB |
| Pipeline declarado | token-classification |

## Arquitectura y entrenamiento

El modelo es un codificador transformer multi-tarea derivado de ettin-encoder-68m, un encoder de la familia ModernBERT de 68 millones de parametros. Sobre esa base se anaden cabezas para la capa linguistica (etiquetado gramatical, morfologia, lemas, entidades nombradas, arboles de dependencias, roles semanticos, acto de dialogo y sentimiento por oracion, y correferencia) y para la capa de conocimiento (entidades de tipos definidos en inferencia, hechos para relaciones nombradas y hechos sin esquema). La capa linguistica y el encoder se conservan de v7.1.2; lo que se reentrena en v8 es la capa de conocimiento y el verificador.

El entrenamiento de este modelo medium es por destilacion: tanto la capa de conocimiento como el verificador aprenden de los dos profesores xlarge de la familia v8. El verificador es un componente nuevo que relee cada hecho candidato en su contexto, decide si el texto lo afirma y asigna polaridad y modalidad. La extraccion sin esquema decodifica tripletas a partir de la salida linguistica sin necesidad de un esquema de relaciones predefinido, y el verificador filtra las que el texto sostiene realmente, mapeando cada una a la relacion conocida mas cercana. No se detalla en la informacion disponible el numero de tokens de entrenamiento ni la composicion exacta del dataset, ni si hubo RLHF o DPO.

## Capacidades

- Analisis linguistico completo: etiquetado gramatical (POS), morfologia, lematizacion, entidades nombradas, arboles de dependencias, roles semanticos (SRL) y correferencia.
- Analisis a nivel de oracion y conversacion: acto de dialogo y sentimiento por oracion.
- Extraccion de entidades de tipos definidos por el usuario en tiempo de inferencia, sin fine-tuning.
- Extraccion de hechos para relaciones nombradas por el usuario (nombre mas descripcion opcional), con polaridad, modalidad, titular (holder) y tiempo para cada hecho.
- Extraccion de hechos sin esquema: tripletas (sujeto, predicado, objeto) decodificadas de la capa linguistica, filtradas por el verificador y mapeadas a la relacion conocida mas cercana.
- Verificacion de hechos: relectura contextual de cada candidato para decidir si el texto lo afirma y fijar polaridad y modalidad.
- Memoria conversacional: cada interlocutor se modela como entidad, lo que permite construir hechos del tipo (user, lives in, Berlin) a partir del dialogo.
- Capacidades multilingues: no disponibles; el modelo solo soporta ingles.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Memoria de agentes conversacionales: el modelo procesa turnos etiquetados por hablante y devuelve hechos con titular y tiempo, de modo que un agente puede persistir "el usuario vive en Berlin" o "el usuario trabaja para Siemens" entre sesiones sin definir un esquema previo.
- Construccion de grafos de conocimiento: a partir de documentos en ingles se extraen entidades y relaciones nombradas por el usuario, con polaridad y modalidad, para poblar un grafo con tripletas verificadas y reducir el ruido de candidatos no afirmados.
- Analisis de documentos y busqueda semantica: la combinacion de entidades, dependencias y hechos sin esquema permite enriquecer indices de busqueda con estructura linguistica y relaciones, util para recuperacion sobre corpus de prosa tecnica o empresarial.
- Verificacion de afirmaciones: el verificador integrado relee cada hecho candidato en su contexto y decide si el texto lo sostiene, lo que sirve para auditar resumenes o respuestas generadas frente a la fuente original.
- Procesamiento de conversaciones de negocio: la model card reporta exactitud en 47 de 212 conversaciones de negocio naturales, lo que lo hace adecuado para extraer acuerdos, ubicaciones y roles de transcripciones de atencion al cliente o reuniones.
- Analisis de sentimiento y actos de dialogo a nivel de oracion: util para monitorizar calidad de conversaciones, detectar intenciones en turnos de soporte o clasificar intervenciones en un chat.
- Enriquecimiento de pipelines NLP existentes: al ser un encoder de 68 millones en ONNX con variantes int8 y fp16, puede desplegarse como paso de preprocesamiento en flujos que ya usan POS, NER o dependencias, sustituyendo varios modelos especializados por uno solo.

## Benchmarks y rendimiento

Los datos disponibles comparan v8 medium con kniv-v7-medium-en (v7.1.2) del mismo tamano, no con modelos externos:

| Metrica | v7.1 medium | v8 medium |
|---|---|---|
| Precision en textos cortos held-out (al recall de v7.1) | referencia | +16 puntos |
| Hechos falsos por 100 textos | referencia | 345 menos |
| CoNLL04 con entidades gold | 0,136 | 0,389 |
| FewRel zero-shot (5-way) | 0,749 | 0,785 |
| Conversaciones plantilla exactas | 65 de 400 | 162 de 400 |
| Conversaciones de negocio naturales exactas | 8 de 212 | 47 de 212 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: al tratarse de un encoder de 68 millones de parametros, la inferencia en fp16 requiere del orden de 0,15 GB para los pesos y en int8 alrededor de 0,07 GB; el repositorio completo ocupa 4,2 GB porque incluye todas las variantes exportadas.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el modelo cabe holgadamente en tarjetas de 4 GB o menos. No requiere A100 ni H100.
- Cabe en GPU consumer: si, en cualquier GPU con al menos 2 GB de VRAM; tambien puede ejecutarse en CPU con onnxruntime.
- Opciones de despliegue: onnxruntime (dependencia oficial), con el paquete kniv_v8 incluido en el repositorio; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kniv-v8-medium-en | 68 M | 1.024 subvocablos | Encoder multi-tarea linguistico y extraccion de hechos | Apache-2.0 | Hugging Face, ONNX |
| kniv-v8-large-en | no disponible (ModernBERT-base) | no disponible | Misma tarea, estudiante destilado mayor | Apache-2.0 | Hugging Face |
| kniv-v8-tiny-en | 17 M (ettin-encoder-17m) | no disponible | Misma tarea, estudiante destilado menor | Apache-2.0 | Hugging Face |
| kniv-v8-xlarge-u-en | 380 M (UltraBERT-380M) | no disponible | Profesor de la familia v8 | Apache-2.0 | Hugging Face |

La model card no ofrece comparaciones con encoders de proposito general como DeBERTa o ModernBERT en tareas estandar, por lo que no se dispone de datos de rendimiento frente a alternativas externas.

## Limitaciones y advertencias

- Solo soporta ingles; el resto de idiomas queda fuera de alcance.
- No debe usarse para tomar decisiones medicas, legales, financieras o laborales sobre personas sin revision humana, segun la propia model card.
- Prohibido el perfilado de individuos sin su consentimiento.
- Riesgo de alucinacion y de hechos falsos: aunque el verificador reduce el ruido (345 hechos falsos menos por 100 textos frente a v7.1), la extraccion no es perfecta y requiere validacion en dominios sensibles.
- La ventana de 1.024 subvocablos limita el analisis de documentos largos, que deben trocearse en ventanas.
- La capa linguistica (POS, dependencias, NER, roles semanticos, actos de dialogo y correferencia) es la de v7.1.2, sin mejoras en v8.
- El paquete kniv_v7 no ejecuta modelos v8: omitiria el verificador; es necesario usar kniv_v8.
- Licencia Apache-2.0 permite uso comercial, pero conviene revisar las condiciones de los modelos base (ettin-encoder-68m) y de los datos de destilacion.
- No se documentan sesgos especificos ni evaluaciones de robustez en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dragonscale-ai/kniv-v8-medium-en
- Modelo base: https://huggingface.co/jhu-clsp/ettin-encoder-68m
- Version anterior: https://huggingface.co/dragonscale-ai/kniv-v7-medium-en
- Profesor xlarge (UltraBERT-380M): https://huggingface.co/dragonscale-ai/kniv-v8-xlarge-u-en
- Profesor xlarge (deberta-v3-large): https://huggingface.co/dragonscale-ai/kniv-v8-xlarge-d-en
- Estudiante tiny: https://huggingface.co/dragonscale-ai/kniv-v8-tiny-en
- Estudiante small: https://huggingface.co/dragonscale-ai/kniv-v8-small-en
- Estudiante large: https://huggingface.co/dragonscale-ai/kniv-v8-large-en
- Organizacion: https://huggingface.co/dragonscale-ai
