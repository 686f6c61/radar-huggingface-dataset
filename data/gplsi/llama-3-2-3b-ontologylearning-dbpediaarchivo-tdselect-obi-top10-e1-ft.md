# gplsi/Llama-3.2-3B-OntologyLearning-DBpediaArchivo-TDSelect-OBI-Top10-e1-ft

## Resumen

El modelo `gplsi/Llama-3.2-3B-OntologyLearning-DBpediaArchivo-TDSelect-OBI-Top10-e1-ft` es un clasificador binario de secuencias especializado en la deteccion de relaciones de subclase (taxonomicas) entre conceptos ontologicos del dominio biomedico OBI (Ontology for Biomedical Investigations). Lo desarrolla el grupo GPLSI de la Universidad de Alicante como parte de la tesis doctoral de Miquel Canal Esteve sobre seleccion eficiente de datos para la adaptacion semantica de modelos de lenguaje al conocimiento ontologico.

El modelo parte de `meta-llama/Llama-3.2-3B`, al que se le aplico una epoca de preentrenamiento continuado (CPT) sobre un subconjunto seleccionado del snapshot de DBpedia Archivo (15 de julio de 2025) en formato Turtle, y posteriormente un ajuste fino supervisado con pares dirigidos de subclase del benchmark LLMs4OL 2025 Task C. La innovacion principal no esta en la arquitectura (es un transformer decoder estandar de 3.212 millones de parametros), sino en la metodologia de seleccion del corpus de CPT (Top10) basada en metricas ontologicas, textuales y semanticas correlacionadas con el F1 downstream.

Es relevante porque demuestra que una seleccion cuidadosa de datos ontologicos para CPT mejora el rendimiento en descubrimiento de taxonomias frente al ajuste fino directo sobre el modelo base: F1 de 0.421 frente a 0.375 en el split de test de OBI. El modelo se distribuye como clasificador de dos clases con cabeza de `AutoModelForSequenceClassification`, no como modelo generativo listo para chat.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (Llama 3.2) con cabeza de clasificacion binaria de secuencias |
| Parametros totales | 3.212.755.968 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens en entrenamiento CPT; inferencia con truncacion a 512 tokens en el ejemplo de la model card |
| Tipos de cuantizacion | no disponible (el repo contiene safetensors en precision original) |
| Idiomas soportados | no disponible (el dominio de uso es terminologia ontologica en ingles) |
| Licencia | Llama 3.2 Community License |
| Formato de pesos | safetensors |
| Tamano del repo | 6,4 GB |
| Pipeline | text-classification |
| Modelo base | gplsi/Llama-3.2-3B-OntologyLearning-DBpediaArchivo-TDSelect-OBI-Top10-e1 |

## Arquitectura y entrenamiento

La arquitectura es la de Llama 3.2 3B: un transformer decoder con atencion causal, adaptado mediante `AutoModelForSequenceClassification` para producir dos logits (no subclase / subclase). El entrenamiento se divide en dos fases. Primero, preentrenamiento continuado con objetivo de modelado de lenguaje causal sobre una ventana de 8.192 tokens, usando el corpus Top10 seleccionado del snapshot de DBpedia Archivo del 15 de julio de 2025 en formato Turtle. El corpus se fragmento y filtro para declaraciones explicitas de subclase coincidentes con los pares dirigidos del benchmark; los ficheros se rankearon por dominio segun metricas ontologicas, textuales y semanticas ponderadas por su asociacion con el F1 downstream. Top10 agrupa los ficheros mejor rankeados hasta aproximadamente el 10 % del corpus filtrado por numero de tokens, con predominio del Gazetteer (GAZ) y NCBI Taxonomy.

Despues, ajuste fino supervisado completo sobre pares dirigidos de subclase del benchmark LLMs4OL 2025 Task C (dominio OBI), con negativos duros extraidos de padres candidatos cercanos. La entrada incluye los nombres del hijo y del padre junto con sus definiciones textuales. En evaluacion, el clasificador puntua hasta 100 candidatos a padre recuperados semanticamente por cada hijo y aplica un umbral de decision calibrado en el split de desarrollo. No se menciona RLHF ni DPO. El codigo de seleccion esta en el repositorio OntoSelect4CPT y el de CPT en LMTK (rama deterministic).

## Capacidades

- Clasificacion binaria de relaciones de subclase entre conceptos ontologicos (predice si un padre propuesto es superclase de un hijo dado).
- Puntuacion de pares dirigidos a partir de nombres y definiciones textuales de los conceptos.
- Descubrimiento de taxonomias (taxonomy discovery) en el dominio biomedico OBI.
- Integracion con etapas de recuperacion semantica de candidatos (hasta 100 candidatos por hijo en la evaluacion).
- No es un modelo generativo de proposito general: no soporta tool calling, agentes ni razonamiento multi-paso.
- Capacidades multilingues: no disponible; el entrenamiento y evaluacion se realizan sobre terminologia ontologica en ingles.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Construccion y mantenimiento de ontologias biomedicas: dado un hijo candidato y varios padres propuestos, el modelo puntua cada par para sugerir jerarquias en OBI, reduciendo el trabajo manual de curacion.
- Enriquecimiento de grafos RDF/OWL: clasificar pares de conceptos extraidos de un grafo para proponer nuevas relaciones `rdfs:subClassOf` antes de validacion humana.
- Alineamiento entre ontologias: usar el clasificador como filtro final sobre candidatos generados por similitud semantica entre terminos de dos vocabularios distintos.
- Auditoria de taxonomias existentes: detectar posibles relaciones de subclase omitidas evaluando pares no declarados dentro de una ontologia en produccion.
- Pipeline de recuperacion mas clasificacion: combinar un retriever semantico (que propone hasta 100 padres por hijo) con este clasificador como re-ranker, tal como se describe en la evaluacion del benchmark.
- Investigacion en adaptacion de LLM a dominios ontologicos: servir como referencia reproducible para experimentos de CPT selectivo frente a ajuste fino directo (comparativa 0.421 vs 0.375 de F1).

## Benchmarks y rendimiento

Resultados en el split de test de OBI (LLMs4OL 2025 Task C), con el mismo protocolo supervisado y hasta 100 candidatos a padre recuperados semanticamente por hijo, umbral calibrado en desarrollo:

| Configuracion | Precision | Recall | F1 |
|---|---:|---:|---:|
| Modelo base original con ajuste fino supervisado | 0.287 | 0.543 | 0.375 |
| CPT Top10, una epoca, seguido de ajuste fino supervisado | 0.346 | 0.537 | 0.421 |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision original (fp16/bf16): aproximadamente 6,5-7 GB solo para pesos, mas overhead de activaciones y tokenizador; en la practica conviene reservar 8-10 GB.
- Cabe en GPUs de consumo con 12 GB o mas (RTX 3060 12 GB, RTX 4070, RTX 4080, RTX 4090) en fp16; en 8 bits o 4 bits cabria en GPUs de 6-8 GB, aunque no se documentan cuantizaciones oficiales.
- GPUs de datacenter recomendadas para lotes grandes: A100, H100, L40S.
- Opciones de despliegue: `transformers` con `AutoModelForSequenceClassification` (metodo documentado); el tag `text-embeddings-inference` y `endpoints_compatible` sugiere compatibilidad con TEI y endpoints gestionados, aunque no se detalla configuracion.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | F1 en OBI (test) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Este modelo (Top10 CPT + SFT) | 3,21 B | 8.192 (CPT) | 0.421 | Llama 3.2 Community | Hugging Face (gplsi) |
| Base con SFT (sin CPT) | 3,21 B | 8.192 (CPT) | 0.375 | Llama 3.2 Community | Hugging Face (gplsi) |
| Otros sistemas del benchmark LLMs4OL 2025 Task C | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos publicados de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo especializado: no es utilizable como modelo generativo, de chat ni para tareas fuera de la clasificacion de pares de subclase en ontologias.
- El benchmark LLMs4OL 2025 Task C se uso tanto para el ajuste fino como para informar la seleccion del corpus de CPT, por lo que los resultados miden rendimiento dentro de ese entorno experimental y pueden sobreestimar la generalizacion.
- La cobertura depende de la etapa de recuperacion de candidatos: si el padre correcto no esta entre los candidatos recuperados, el clasificador no puede acertar.
- Precision moderada (0.346) incluso en la mejor configuracion: el modelo genera falsos positivos con frecuencia y requiere validacion humana en produccion.
- Rendimiento limitado al dominio OBI y a terminologia en ingles; no hay evidencia de transferencia a otros dominios ontologicos.
- Riesgo de sesgo derivado del corpus DBpedia Archivo (predominio de Gazetteer y NCBI Taxonomy), lo que puede favorecer ciertos tipos de conceptos.
- Licencia Llama 3.2 Community: restricciones de uso comercial y obligaciones de atribucion ("Built with Llama"); revisar los terminos antes de desplegar en producto.
- No se documentan cuantizaciones oficiales ni resultados de latencia, lo que complica la planificacion de despliegues a gran escala.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gplsi/Llama-3.2-3B-OntologyLearning-DBpediaArchivo-TDSelect-OBI-Top10-e1-ft
- Modelo base (CPT): https://huggingface.co/gplsi/Llama-3.2-3B-OntologyLearning-DBpediaArchivo-TDSelect-OBI-Top10-e1
- Modelo original Llama 3.2 3B: https://huggingface.co/meta-llama/Llama-3.2-3B
- Licencia Llama 3.2: https://huggingface.co/meta-llama/Llama-3.2-3B/blob/main/LICENSE.txt
- Dataset OBI Full: https://huggingface.co/datasets/gplsi/DBpediaOntoTrain-for-TaxonomyDiscovery-OBI-Full
- Dataset OBI Top10: https://huggingface.co/datasets/gplsi/DBpediaOntoTrain-for-TaxonomyDiscovery-OBI-Top10
- Pipeline de seleccion (OntoSelect4CPT): https://github.com/gplsi/OntoSelect4CPT
- Codigo de CPT (LMTK): https://github.com/gplsi/LMTK/tree/deterministic
- Codigo de ajuste fino e inferencia: https://github.com/gplsi/decoder-taxonomy-discovery-ft/tree/main/src/OBI
- Benchmark LLMs4OL 2025 Task C (OBI): https://github.com/sciknoworg/LLMs4OL-Challenge/tree/main/2025/TaskC-TaxonomyDiscovery/OBI
- DBpedia Archivo: https://www.dbpedia.org/resources/archivo/
