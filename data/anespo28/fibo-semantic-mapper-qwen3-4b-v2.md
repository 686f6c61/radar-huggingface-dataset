# anespo28/fibo-semantic-mapper-qwen3-4b-v2

## Resumen

FIBO Semantic Layer Mapper v2 es un ajuste fino (LoRA) de Qwen/Qwen3-4B-Instruct-2507, desarrollado por Tony Esposito (anespo28), que convierte el DDL SQL de una tabla bancaria en un fragmento de ontología OWL en Turtle, alineado con FIBO (Financial Industry Business Ontology) e importable por AWS Context y el AWS Context Ontology Accelerator. El modelo resuelve el paso mas costoso de la construccion de una capa semantica: mapear tablas fisicas a conceptos de negocio gobernados, tarea que hasta ahora realizaban manualmente los data stewards.

La version v2 introduce un cambio clave: el prompt incluye una lista de hasta 32 conceptos FIBO candidatos recuperados previamente, y el modelo solo puede anclar la tabla a conceptos de esa lista. Segun el autor, v1 generaba URIs FIBO inexistentes en la mitad de los casos sobre entidades bancarias no vistas en entrenamiento; v2 escribe unicamente URIs reales. El modelo tiene 4.022.468.096 parametros y se distribuye con licencia Apache 2.0.

El autor afirma que, tras una busqueda en el Hugging Face Hub en diciembre de 2026, no encontro otro modelo o dataset abierto para generacion de R2RML u ontologias de AWS Context, por lo que lo presenta como el primer modelo abierto entrenado para producir fragmentos de ontologia listos para AWS Context. Es una herramienta de nicho, orientada a equipos de datos en banca que construyen capas semanticas para agentes de IA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3-4B-Instruct-2507) con adaptador LoRA |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3-4B-Instruct-2507; no declarada en la model card) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo de 16,1 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B-Instruct-2507, un transformer decoder-only de 4.000 millones de parametros, y se adapta mediante LoRA para una tarea de generacion estructurada: producir Turtle valido con clases OWL, propiedades de datos y objetos, anotaciones `rdfs:label`, `skos:altLabel` y `skos:closeMatch`, y un `rr:TriplesMap` R2RML. El pipeline de inferencia combina recuperacion y generacion: `fibo_candidates.py` divide nombres de tabla y columna, expande abreviaturas con un glosario (`data/abbreviations.json`) y ordena aproximadamente 3.000 conceptos FIBO por solapamiento de etiquetas; el modelo recibe el namespace, los 32 candidatos y el DDL, y genera el fragmento. Segun el autor, en los conjuntos de prueba el concepto FIBO correcto aparece entre los 32 candidatos en el 96-100% de los casos.

No se documentan en la model card el numero de tokens de entrenamiento, la composicion exacta del dataset (`anespo28/fibo-semantic-mapper`) ni si se aplicaron tecnicas de RLHF o DPO. La innovacion tecnica principal es el anclaje restringido a candidatos: el modelo solo puede emitir URIs FIBO presentes en la lista recuperada, lo que elimina las alucinaciones de URIs observadas en v1. La validacion posterior (`src/validate.py`) aplica las comprobaciones estructurales de AWS Context y verifica que cada URI FIBO exista.

## Capacidades

- Generacion de ontologias OWL en sintaxis Turtle a partir de DDL SQL de tablas bancarias.
- Anclaje a FIBO mediante `rdfs:subClassOf` y `skos:closeMatch`, restringido a los conceptos candidatos incluidos en el prompt.
- Generacion de mapeos R2RML (`rr:TriplesMap`, `rr:logicalTable`, `rr:subjectMap`, `rr:predicateObjectMap`) con tipos xsd exactos.
- Anotacion semantica: `rdfs:label`, `skos:definition`, `skos:altLabel` con el nombre fisico de columna.
- Distincion entre columnas de negocio y columnas tecnicas o de auditoria, que se listan como no mapeadas en un comentario final.
- Convenciones de nombres de propiedad en la forma `<entidad>_<camelCaseProperty>` e identificadores ASCII, segun lo que exige el Context Ontology Accelerator.
- Capacidades conversacionales y de generacion de texto heredadas del modelo base, aunque no son el objetivo del ajuste.
- No se documentan capacidades de vision, audio, tool calling ni modo de razonamiento explicito; las etiquetas think del modelo base no se mencionan en la model card.

## Casos de uso

- Construccion de capas semanticas en banca: un equipo de datos pasa el DDL de sus tablas de prestamos, tarjetas o cuentas y obtiene un borrador de ontologia FIBO que un data steward revisa antes de publicarlo en AWS Context.
- Migracion de catalogos de datos a AWS Context: el modelo genera los fragmentos OWL y R2RML que se importan mediante `IngestOntologyFromS3` tras solicitar una URL prefirmada de S3, reduciendo el trabajo manual de mapeo.
- Documentacion automatica de esquemas legacy: tablas con nombres abreviados como `core.LN_MSTR` o columnas como `LN_ORIG_DT` se traducen a conceptos de negocio legibles y enlazados a la ontologia de industria.
- Generacion de mapeos R2RML para motores de consulta: el `rr:TriplesMap` producido permite que un motor R2RML materialice los datos de la tabla como tripletas RDF enlazadas a FIBO.
- Alimentacion de agentes de IA con significado gobernado: los agentes que consultan datos bancarios reciben definiciones consistentes de conceptos como "loan", "borrower" u "outstanding balance" y saben donde viven en el esquema fisico.
- Estandarizacion entre dominios de un mismo banco: al sustituir el glosario de abreviaturas por el diccionario de datos propio de la entidad, el mismo pipeline se reutiliza para distintos sistemas fuente.
- Auditoria de cobertura ontologica: el comentario final con columnas no mapeadas sirve para detectar campos tecnicos o de negocio que aun no tienen representacion en la capa semantica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta una metrica del recuperador, no del modelo: el concepto FIBO correcto aparece entre los 32 candidatos en el 96-100% de los casos en los conjuntos de prueba.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 8-9 GB para los 4.022 millones de parametros, mas overhead de activaciones y cache KV.
- En cuantizacion de 8 bits: en torno a 4-5 GB; en 4 bits: en torno a 2,5-3,5 GB (estimaciones, no verificadas por el autor).
- GPU recomendadas: A100, H100 o L40S para despliegue en produccion con concurrencia; RTX 4090, RTX 3090 o RTX A6000 para desarrollo.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en fp16 y en tarjetas de 4-6 GB con cuantizacion, siempre que se genere una variante GGUF o similar (no publicada en el repo).
- Opciones de despliegue: transformers con el adaptador LoRA sobre el modelo base; vLLM, TGI o llama.cpp/Ollama requeririan fusionar el adaptador y, en el caso de llama.cpp, convertir a GGUF.
- Latencia y throughput: no disponibles. La tarea genera salidas Turtle de extension moderada (una clase, varias propiedades y un TriplesMap), por lo que la latencia dependera mas del numero de tokens de salida que de la carga del modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fibo-semantic-mapper-qwen3-4b-v2 | 4,02 B | no disponible | DDL → ontologia FIBO + R2RML para AWS Context | apache-2.0 | Hugging Face |
| fibo-concept-extractor-qwen3-4b | no disponible | no disponible | texto → conceptos FIBO | no disponible | Hugging Face (anespo28) |
| Qwen3-4B-Instruct-2507 (base) | 4,02 B | no disponible | generacion de texto general | apache-2.0 | Hugging Face (Qwen) |

No se conocen otros modelos abiertos comparables para generacion de R2RML u ontologias de AWS Context; el propio autor indica que una busqueda en el Hub en diciembre de 2026 no encontro alternativas. El modelo complementario del mismo autor, fibo-concept-extractor-qwen3-4b, cubre el paso anterior del pipeline (extraccion de conceptos FIBO a partir de texto).

## Limitaciones y advertencias

- Dominio muy restringido: disenado para tablas bancarias y ontologia FIBO; fuera de ese ambito su utilidad es marginal.
- Solo ingles: la model card declara unicamente `en`; no hay evidencia de soporte para castellano ni otros idiomas.
- Riesgo de alucinacion mitigado pero no eliminado: el anclaje a candidatos evita URIs FIBO inexistentes, pero el recuperador puede omitir el concepto correcto (hasta un 4% de los casos segun el autor) y el modelo puede asignar propiedades o dominios incorrectos.
- Calidad dependiente del glosario: las abreviaturas se expanden con `data/abbreviations.json`; si no se sustituye por el diccionario de datos de la entidad, la recuperacion de candidatos se degrada.
- Compatibilidad con AWS Context no verificada en un namespace real: las comprobaciones provienen de la documentacion publica y de `validate.py`, pero el autor reconoce que la salida no se ha importado aun en un entorno AWS Context en produccion.
- Requiere revision humana: el flujo esta pensado como propuesta que un data steward valida, no como salida automatica sin supervision.
- Sin datos publicados de benchmarks, cuantizaciones ni contexto maximo; el rendimiento en produccion debe medirse en cada despliegue.
- Licencia Apache 2.0 permisiva para uso comercial, pero el modelo base Qwen3-4B-Instruct-2507 y la ontologia FIBO tienen sus propias condiciones que conviene revisar.
- Repositorio con 0 descargas y 1 like en el momento de la consulta: ecosistema de validacion muy limitado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anespo28/fibo-semantic-mapper-qwen3-4b-v2
- Dataset de entrenamiento: https://huggingface.co/datasets/anespo28/fibo-semantic-mapper
- Modelo complementario (extraccion de conceptos FIBO): https://huggingface.co/anespo28/fibo-concept-extractor-qwen3-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- AWS Context Ontology Accelerator: https://github.com/aws/context-ontology-accelerator
- Especificacion FIBO (EDM Council): https://spec.edmcouncil.org/fibo/ontology/
