# FinaPolat/Qwen3-8B-GO-KGC-sft-joint-epoch1

## Resumen

GO-KGC (Grounded Ontology-based Knowledge Graph Construction) es un ajuste fino de Qwen3-8B orientado a la construccion de grafos de conocimiento a partir de texto libre siguiendo una ontologia proporcionada. Lo desarrolla FinaPolat y se distribuye como un modelo "joint" que resuelve en un unico conjunto de pesos las dos etapas del pipeline: la extraccion de tripletas (sujeto, relacion, objeto) con anclaje textual y tipado ontologico, y la vinculacion de entidades (entity linking) contra una base de conocimiento como Wikipedia, Wikidata o DBpedia.

El modelo parte de Qwen/Qwen3-8B, un transformer denso de 8.190.735.360 parametros, y se ha obtenido mediante LoRA sobre el dataset GO-KGC, con el adaptador fusionado en los pesos en bf16. La salida no es texto libre: cada sujeto, relacion y objeto queda anclado a un span literal del texto fuente, tipado con la clase mas especifica de la ontologia y, en el caso de las entidades, enlazado a un identificador de la base de conocimiento.

Su relevancia practica esta en que convierte una tarea tradicionalmente fragmentada en varios modelos (NER, resolucion de coreferencia, extraccion de relaciones, clasificacion de tipos y entity linking) en una sola llamada de chat con un prompt fijo. Esta especializacion implica que el modelo no debe usarse con prompts propios: espera exactamente los prompts de GO-KGC, plantilla de chat de Qwen3 con el modo de razonamiento desactivado y decodificacion greedy.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), ajuste fino con LoRA fusionado en bf16 |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 10.240 tokens (configurado en el pipeline; el pipeline trocea documentos largos) |
| Tipos de cuantizacion | bf16 (pesos originales); GGUF Q8_0, Q6_K y Q4_K_M en el repo companion |
| Idiomas soportados | Ingles (unico idioma declarado) |
| Licencia | CC BY-NC-SA 4.0 (la model card indica CC BY-NC-SA 4.0; los metadatos de Hugging Face muestran cc-by-sa-4.0) |
| Formato de pesos | safetensors (repo principal); GGUF (repo companion para Ollama y llama.cpp) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3-8B, un transformer denso con atencion por query/key/value estandar de la familia Qwen3, sin mezcla de expertos. Sobre esa base se aplico un ajuste fino con LoRA cuyo adaptador se ha fusionado en los pesos finales en bf16, de modo que el repositorio contiene un checkpoint unico listo para servir con transformers o vLLM sin cargar adaptadores adicionales.

El entrenamiento se realizo sobre el dataset GO-KGC (DOI 10.5281/zenodo.24691470), disenado especificamente para extraccion de tripletas ancladas y vinculacion de entidades con ontologia. El nombre del checkpoint ("sft-joint-epoch1") sugiere un ajuste supervisado de una sola epoca sobre las dos tareas conjuntamente. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron etapas de RLHF o DPO; la model card no los detalla. La innovacion destacable no es arquitectonica sino de formulacion de la tarea: el modelo aprende a producir anclajes textuales exactos, resolver coreferencia, canonicalizar relaciones segun la ontologia, asignar el tipo mas especifico de la jerarquia y enlazar entidades, todo dentro de una misma respuesta estructurada.

## Capacidades

- Extraccion de tripletas (sujeto, relacion, objeto) a partir de texto y una ontologia de entrada, con anclaje a spans literales del texto fuente.
- Tipado ontologico: asignacion del tipo mas especifico soportado por el texto para cada sujeto y objeto, respetando la jerarquia de la ontologia.
- Canonicalizacion de relaciones: mapeo de expresiones superficiales (verbales, nominales, adjetivales o preposicionales, incluidas multi-palabra) a relaciones canonicas de la ontologia, con correccion de direccion sujeto-objeto.
- Resolucion de coreferencia: resolucion de pronombres, alias y abreviaturas a su antecedente cuando el texto lo respalda.
- Entity linking: dado un mention en contexto y una lista de candidatos recuperados, selecciona la entidad correcta o "none".
- Extraccion de literales: fechas, numeros y otros valores literales como anclajes de tipo "literal".
- Procesamiento conjunto de las dos etapas del pipeline con un unico modelo, lo que simplifica el despliegue frente a pipelines multi-modelo.
- No soporta de forma fiable tool calling, function calling, agentes, vision, audio ni modo de razonamiento: la model card exige el modo thinking desactivado.

## Casos de uso

- Construccion de grafos de conocimiento desde corpus documentales: el pipeline recibe documentos y una ontologia de dominio y devuelve tripletas ancladas y tipadas, listas para cargar en una base de datos de grafos. Adecuado porque el anclaje textual permite trazabilidad y auditoria de cada tripleta.
- Enriquecimiento de bases de conocimiento internas: el modelo enlaza menciones del texto contra una lista de candidatos (Wikipedia, Wikidata o DBpedia) y devuelve el identificador correcto o "none", lo que permite poblar y mantener entidades existentes sin duplicados.
- Extraccion de relaciones para analisis de inteligencia competitiva: procesar notas de prensa e informes y obtener relaciones canonicas (por ejemplo, adquisiciones, alianzas, cargos) normalizadas contra una ontologia corporativa.
- Normalizacion de datos cientificos o biomedicos: dado un esquema ontologico del dominio, extraer entidades y relaciones con su tipo mas especifico, util para pipelines de curación que requieren consistencia taxonomica.
- Alimentacion de sistemas RAG estructurados: construir grafos a partir de documentos para despues recuperar por relaciones y tipos en lugar de solo por similitud vectorial, mejorando la precision en dominios con entidades densamente interrelacionadas.
- Construccion de datasets de entrenamiento para IE: usar el modelo para preanotar corpus y generar datos supervisados de extraccion con anclajes y tipos, que despues se revisan manualmente.
- Auditoria y verificacion de hechos: como cada tripleta queda anclada a un span literal del texto, el modelo sirve para generar evidencias citables en tareas de fact-checking sobre documentos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en bf16: aproximadamente 16,4 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomienda al menos 24 GB para servir con contexto de 10.240 tokens.
- VRAM estimada en cuantizacion GGUF: Q8_0 en torno a 9-10 GB, Q6_K en torno a 7-8 GB y Q4_K_M en torno a 5-6 GB, con margen adicional para contexto.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para bf16; RTX 3090, RTX 4080 o GPUs con 8-12 GB para las variantes GGUF cuantizadas.
- Cabe en GPU de consumo: si, en RTX 4090 en bf16 y en GPUs de 8-12 GB con GGUF Q4_K_M o Q6_K.
- Opciones de despliegue: vLLM (recomendado por el autor, con `--max-model-len 10240`), transformers, llama.cpp y Ollama mediante el repo GGUF; text-generation-inference figura entre los tags del modelo.
- Latencia y throughput: no disponibles. La decodificacion es greedy (temperatura 0), sin penalizacion de repeticion, lo que favorece respuestas deterministas y reproducibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FinaPolat/Qwen3-8B-GO-KGC-sft-joint-epoch1 | 8,19 B | 10.240 tokens | KGC con ontologia y entity linking | CC BY-NC-SA 4.0 | Hugging Face, GGUF, pipeline GO-KGC |
| Qwen/Qwen3-8B (base) | 8,19 B | contexto largo de Qwen3 (no detallado aqui) | Proposito general | licencia de Qwen3 (no detallada aqui) | Hugging Face |
| Modelos genericos de extraccion (por ejemplo, LLMs de proposito general con prompting) | variable | variable | IE sin anclaje ontologico nativo | variable | variable |

La comparativa cuantitativa con alternativas especializadas en construccion de grafos de conocimiento no esta disponible en la informacion proporcionada. La diferencia principal frente al Qwen3-8B base es la especializacion en el formato de salida anclado y tipado, a costa de perder generalidad y de requerir los prompts exactos del pipeline GO-KGC.

## Limitaciones y advertencias

- Restriccion de licencia: CC BY-NC-SA 4.0 prohibe el uso comercial; ademas, los metadatos de Hugging Face indican cc-by-sa-4.0, lo que genera ambiguedad que conviene aclarar con el autor antes de cualquier uso en produccion.
- El modelo solo funciona correctamente con los prompts de GO-KGC, la plantilla de chat de Qwen3 y el modo de razonamiento desactivado; usarlo con prompts propios degrada la calidad de forma significativa.
- Unico idioma declarado: ingles. El rendimiento en castellano u otros idiomas no esta garantizado.
- Riesgo de alucinacion: aunque el diseno exige anclaje textual, el modelo puede generar anclajes que no reproduzcan exactamente el texto fuente o asignar tipos ontologicos plausibles pero no respaldados; se recomienda validacion automatica del anclaje.
- Dependencia de la ontologia y de la lista de candidatos: la calidad del entity linking depende de los candidatos recuperados por el pipeline externo.
- Contexto limitado a 10.240 tokens: documentos mas largos deben trocearse, lo que puede fragmentar relaciones que cruzan fronteras de fragmento.
- Entrenado en una sola epoca sobre un dataset especifico; puede presentar sesgos heredados de Qwen3-8B y del corpus GO-KGC, no documentados en la informacion disponible.
- No soporta tool calling, agentes ni vision; no debe emplearse como sustituto de un LLM generalista.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FinaPolat/Qwen3-8B-GO-KGC-sft-joint-epoch1
- Versiones GGUF: https://huggingface.co/FinaPolat/Qwen3-8B-GO-KGC-joint-gguf
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Repositorio de codigo, pipeline y apps: https://github.com/FinaPolat/GO-KGC
- Dataset GO-KGC: https://doi.org/10.5281/zenodo.24691470
