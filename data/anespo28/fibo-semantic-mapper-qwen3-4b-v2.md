# anespo28/fibo-semantic-mapper-qwen3-4b-v2

## Resumen

fibo-semantic-mapper-qwen3-4b-v2 es un ajuste fino (LoRA) del modelo Qwen3-4B-Instruct-2507, publicado por Tony Esposito (usuario anespo28) y orientado a una tarea muy concreta: leer el DDL SQL de una tabla bancaria y generar un fragmento de ontologia OWL en Turtle, alineado con FIBO (Financial Industry Business Ontology) e integrado con mapeos R2RML compatibles con AWS Context y su Ontology Accelerator. El modelo resuelve el cuello de botella de construir capas semanticas gobernadas para agentes de IA, donde un data steward debe revisar la propuesta generada antes de su aprobacion.

La version v2 introduce una mejora clave: el prompt incluye una lista de 32 conceptos FIBO candidatos recuperados por solapamiento de etiquetas, y el modelo solo puede fundamentar la tabla en conceptos de esa lista. Segun el autor, esto elimina el problema de v1, que inventaba URIs FIBO inexistentes en aproximadamente la mitad de los casos sobre entidades bancarias no vistas en entrenamiento.

El autor afirma que una busqueda en Hugging Face Hub en diciembre de 2026 no encontro otro modelo o dataset abierto para generacion de ontologias R2RML o AWS Context, por lo que lo presenta como el primer modelo abierto entrenado para producir fragmentos de ontologia listos para AWS Context. El modelo se distribuye bajo licencia Apache 2.0 y solo declara soporte de ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3-4B-Instruct-2507) con adaptador LoRA |
| Parametros totales | No disponible (el autor no publica el recuento verificado; el modelo base Qwen3-4B-Instruct-2507 tiene aproximadamente 4.000 millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan GGUF ni cuantizaciones) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 8,1 GB |
| Modelo base | Qwen/Qwen3-4B-Instruct-2507 |
| Dataset de entrenamiento | anespo28/fibo-semantic-mapper |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B-Instruct-2507, un transformer decoder-only de la familia Qwen3, y se adapta mediante LoRA (Low-Rank Adaptation). No se han publicado en la informacion disponible detalles sobre el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO durante el ajuste. El dataset asociado se identifica como `anespo28/fibo-semantic-mapper`.

La innovacion tecnica principal es el flujo de recuperacion-aumentada que acompaña al modelo: un script (`fibo_candidates.py`) divide los nombres de tabla y columna, expande abreviaturas con un glosario (`data/abbreviations.json`) y clasifica aproximadamente 3.000 conceptos FIBO por solapamiento de etiquetas, devolviendo los 32 candidatos mas relevantes que se inyectan en el prompt. Segun el autor, el concepto FIBO correcto aparece entre esos 32 candidatos en el 96-100% de los casos en los conjuntos de prueba. La generacion se valida despues con `validate.py`, que aplica las comprobaciones estructurales de AWS Context y verifica que cada URI FIBO referenciada existe realmente.

El formato de salida es Turtle con una `owl:Class` por tabla (subclase de FIBO), una propiedad por columna de negocio con `rdfs:label`, `skos:altLabel` (nombre fisico de columna), dominio, rango y `skos:closeMatch` a FIBO, un `rr:TriplesMap` de R2RML y un comentario final que lista las columnas tecnicas no mapeadas. Los nombres de propiedad siguen el patron `<entidad>_<propiedadCamelCase>` y los identificadores son ASCII.

## Capacidades

- Generacion de fragmentos de ontologia OWL en Turtle a partir de DDL SQL de tablas bancarias.
- Fundamentacion (grounding) restringida a una lista de conceptos FIBO candidatos proporcionada en el prompt, evitando URIs inventadas.
- Generacion de mapeos R2RML (`rr:TriplesMap`, `rr:logicalTable`, `rr:subjectMap`, `rr:predicateObjectMap`) con tipos xsd exactos.
- Anotaciones semanticas: `rdfs:label`, `skos:definition`, `skos:altLabel` y `skos:closeMatch`.
- Identificacion y listado de columnas tecnicas o de auditoria que no deben mapearse.
- Cumplimiento del formato documentado por AWS Context Ontology Accelerator para ontologias importadas.
- Soporte de conversacion y generacion de texto (pipeline `text-generation`, tag `conversational`).
- Capacidad de razonamiento multilingue: no disponible (solo ingles declarado).
- Soporte de tool calling, function calling, agentes o vision: no disponible en la informacion proporcionada.

## Casos de uso

- Construccion asistida de capas semanticas bancarias: a partir del DDL de un esquema como `core.LN_MSTR`, el modelo propone una clase OWL subclase de FIBO, propiedades por columna y un TriplesMap R2RML que un data steward revisa y aprueba antes de su publicacion. Es adecuado porque el flujo de recuperacion de candidatos garantiza que las URIs FIBO generadas existen.
- Integracion con AWS Context: el Turtle generado sigue las convenciones del Ontology Accelerator (OWL en Turtle, R2RML con `rr:class`, `rr:tableName` como identificador SQL, tipos xsd exactos), por lo que puede importarse mediante `IngestOntologyFromS3` tras solicitar una URL prefirmada de S3.
- Documentacion automatica de diccionarios de datos: el modelo traduce nombres cripticos como `LN_ORIG_DT` a etiquetas legibles ("origination date of a Loan") y las vincula a conceptos FIBO, acelerando la creacion de glosarios de negocio.
- Gobierno de datos y linaje: al producir mapeos R2RML con dominio y rango explicitos, el modelo facilita la trazabilidad entre columnas fisicas y conceptos de negocio, util en auditorias y cumplimiento regulatorio del sector financiero.
- Alimentacion de agentes de IA con contexto gobernado: los fragmentos generados definen que es un "prestamo", un "prestatario" o un "saldo pendiente" y donde viven en los datos, permitiendo que agentes de consulta operen sobre una capa semantica controlada en lugar de texto libre.
- Prototipado rapido de ontologias en entornos de prueba: el modelo permite generar borradores de ontologia para un esquema bancario completo en minutos, que despues se validan con `validate.py` antes de cualquier importacion real.
- Personalizacion por entidad: el glosario de abreviaturas (`data/abbreviations.json`) puede sustituirse por el diccionario de datos propio del banco, adaptando la recuperacion de candidatos FIBO al vocabulario interno de la organizacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta una metrica interna del pipeline de recuperacion: el concepto FIBO correcto aparece entre los 32 candidatos en el 96-100% de los casos en los conjuntos de prueba, y que v2 elimina las URIs FIBO inexistentes que v1 generaba aproximadamente la mitad de las veces sobre entidades no vistas en entrenamiento. No hay datos de MMLU, HumanEval, GSM8K ni de evaluacion cuantitativa de la calidad de la ontologia generada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada. El autor advierte explicitamente que el recuento de parametros no esta verificado y que no debe inferirse tamano de pesos ni VRAM a partir de el. Como referencia, el modelo base Qwen3-4B-Instruct-2507 en precision completa (bf16) requeriria del orden de 8-10 GB de VRAM, y en cuantizacion de 4 bits del orden de 3-4 GB, pero estos valores son estimaciones basadas en el modelo base y no en datos publicados del adaptador.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible de forma verificada; por el tamano del modelo base (4B), es plausible que quepa en GPUs de consumo con 8-16 GB de VRAM, pero el autor no lo confirma.
- Opciones de despliegue: la model card documenta el uso con `transformers` (`AutoModelForCausalLM`, `AutoTokenizer`) y `torch`, cargando los scripts `fibo_candidates.py` y `validate.py` del repositorio de dataset. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fibo-semantic-mapper-qwen3-4b-v2 | No verificado (base 4B) | No disponible | DDL SQL a ontologia OWL/R2RML (AWS Context) | Apache 2.0 | Hugging Face (57 descargas, 1 like) |
| fibo-concept-extractor-qwen3-4b | No disponible | No disponible | Texto a conceptos FIBO | No disponible | Hugging Face (mismo autor) |
| Qwen3-4B-Instruct-2507 | ~4B | No disponible | Generacion de texto general | No disponible en la informacion | Hugging Face |
| Otros modelos para generacion de ontologias R2RML o AWS Context | No disponible | No disponible | No disponible | No disponible | El autor afirma no encontrar ninguno en diciembre de 2026 |

El autor declara que una busqueda en Hugging Face Hub en diciembre de 2026 no encontro otro modelo o dataset abierto para generacion de ontologias R2RML o AWS Context, por lo que no existen comparables directos conocidos. El modelo hermano `fibo-concept-extractor-qwen3-4b` cubre el paso previo del pipeline (texto a conceptos FIBO) y esta pensado para combinarse con este.

## Limitaciones y advertencias

- Estado de validacion limitado: el modelo se ha probado con AWS Context en un entorno de prueba, pero la salida no se ha importado aun en un namespace real de AWS Context ni se ha usado en produccion. El autor indica que esto no constituye un uso en produccion ni un respaldo de AWS.
- Alucinacion de URIs: aunque v2 restringe la fundamentacion a los 32 candidatos del prompt, el riesgo de URIs incorrectas no es cero; por eso el flujo recomienda validar siempre con `validate.py` antes de importar.
- Dependencia del pipeline de recuperacion: la calidad de la ontologia depende de que el concepto FIBO correcto este entre los 32 candidatos (96-100% segun el autor) y de que el glosario de abreviaturas se adapte al diccionario de datos de cada organizacion.
- Solo ingles: el modelo declara unicamente el idioma `en`; no hay soporte multilingue documentado.
- Ambito muy estrecho: entrenado especificamente para DDL bancario a ontologia FIBO/R2RML; no debe esperarse buen rendimiento en otras tareas de generacion de texto o codigo.
- Requiere revision humana: el autor plantea el modelo como generador de borradores que un data steward revisa, no como sustituto de gobierno de datos.
- Datos de entrenamiento no publicados: no se documentan el numero de tokens, la composicion del dataset ni las tecnicas de alineacion empleadas.
- Recuento de parametros sin verificar: el autor advierte que no debe inferirse tamano de pesos ni VRAM a partir del recuento de parametros.
- Repositorio de 8,1 GB: el tamano del repo (que incluye el modelo base y los artefactos asociados) implica requisitos de almacenamiento y descarga considerables.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/anespo28/fibo-semantic-mapper-qwen3-4b-v2
- Dataset de entrenamiento: https://huggingface.co/datasets/anespo28/fibo-semantic-mapper
- Script de recuperacion de candidatos: https://huggingface.co/datasets/anespo28/fibo-semantic-mapper/blob/main/src/fibo_candidates.py
- Script de validacion: https://huggingface.co/datasets/anespo28/fibo-semantic-mapper/blob/main/src/validate.py
- Modelo hermano (extractor de conceptos FIBO): https://huggingface.co/anespo28/fibo-concept-extractor-qwen3-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- AWS Context Ontology Accelerator: https://github.com/aws/context-ontology-accelerator
- FIBO (Financial Industry Business Ontology): https://spec.edmcouncil.org/fibo/ontology/
