# gplsi/Gemma-3-4B-OntologyLearning-DBpediaArchivo-TDSelect-MatOnto-Top10-e1

## Resumen

Gemma-3-4B-OntologyLearning-DBpediaArchivo-TDSelect-MatOnto-Top10-e1 es un checkpoint de lenguaje causal derivado de google/gemma-3-4b-pt, desarrollado por el grupo GPLSI de la Universidad de Alicante (Miquel Canal Esteve). El modelo ha recibido una epoca de preentrenamiento continuado (CPT) sobre un subconjunto curado de DBpedia Archivo orientado a la construccion de ontologias, concretamente a la tarea de descubrimiento de taxonomias (taxonomy discovery) del reto LLMs4OL Challenge 2025.

El problema que aborda es la adaptacion semantica de modelos de lenguaje de proposito general al dominio ontologico (RDF, OWL, jerarquias de clases y relaciones de subclase). En lugar de ajustar directamente sobre la tarea final, el autor aplica una seleccion de datos basada en metricas de ontologia, texto y semantica para maximizar el F1 downstream, y despues realiza CPT con una ventana de 4.096 tokens.

El checkpoint no es un modelo final de clasificacion: sirve como punto de partida para el ajuste supervisado posterior (el modelo afinado se publica por separado). Su relevancia actual radica en que documenta una metodologia reproducible de seleccion eficiente de datos para la adaptacion de LLMs a dominios altamente estructurados, con codigo y datasets publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only causal (Gemma 3), con capacidad multimodal image-text-to-text segun tags; el checkpoint se usa como modelo de lenguaje causal |
| Parametros totales | 4.300.079.472 (4,3 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada; el CPT uso una ventana de entrenamiento de 4.096 tokens |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | no disponible |
| Licencia | Gemma Terms of Use (license: gemma) |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-3-4b-pt, un transformer decoder-only causal de 4,3 mil millones de parametros. El checkpoint se carga mediante AutoModelForCausalLM o Gemma3ForConditionalGeneration segun el campo model_type de la configuracion, lo que refleja la naturaleza multimodal de la familia Gemma 3 subyacente. Sobre esta base se aplico una epoca de preentrenamiento continuado con objetivo de modelado de lenguaje causal y ventana de 4.096 tokens.

Los datos de CPT provienen del snapshot de DBpedia Archivo del 15 de julio de 2025 en formato Turtle. El corpus se fragmento y se filtro para retener declaraciones explicitas de subclase que coincidieran con los pares de test dirigidos del benchmark. Los ficheros se ordenaron por dominio segun metricas de ontologia, texto y semantica, ponderadas por su asociacion con el F1 downstream medido sobre corpora de entrenamiento muestreados aleatoriamente. El subconjunto Top10 incluye los ficheros mejor clasificados hasta aproximadamente el 10% del corpus filtrado en numero de tokens, dominado por la Protein Ontology (PR), el NCI Thesaurus (NCIt) y NCBI Taxonomy. La seleccion de ficheros se reutilizo de los experimentos con Llama 3.2-3B y se retokenizo con el tokenizador de Gemma. No se documenta en la informacion disponible el uso de RLHF, DPO ni otras tecnicas de alineacion posteriores.

## Capacidades

- Generacion de texto autoregresiva como modelo base de lenguaje causal.
- Modelado de conocimiento ontologico: representaciones especializadas en jerarquias de clases, relaciones de subclase y vocabulario RDF/OWL tras el CPT.
- Punto de partida para ajuste supervisado en descubrimiento de taxonomias (taxonomy discovery) y clasificacion de pares de clases.
- Capacidad multimodal image-text-to-text heredada de la arquitectura Gemma 3 (segun tags), aunque el entrenamiento realizado es exclusivamente textual.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking, vision o audio: no disponible en la informacion proporcionada para este checkpoint.

## Casos de uso

- Descubrimiento de taxonomias en dominios biomedicos: el modelo sirve como inicializacion para el ajuste supervisado que decide si un par de clases mantiene una relacion de subclase, aprovechando el CPT sobre Protein Ontology, NCIt y NCBI Taxonomy.
- Investigacion en seleccion de datos para CPT: el checkpoint permite reproducir y comparar la metodologia de ranking de ficheros (metricas de ontologia, texto y semantica) frente a selecciones aleatorias o heuristicas.
- Inicializacion de experimentos de clasificacion ontologica: al cargarse como modelo causal, puede adaptarse con cabezas de clasificacion para tareas de vinculacion de entidades y clases.
- Construccion y mantenimiento de ontologias empresariales: partiendo de este checkpoint, un equipo puede afinar un modelo que sugiera relaciones jerarquicas en vocabularios controlados internos.
- Benchmarking academico en LLMs4OL: util como baseline reproducible para comparar con otros modelos de la misma talla en la tarea de taxonomy discovery.
- Estudio de retokenizacion y transferencia entre familias: al reutilizar la seleccion de datos de Llama 3.2-3B retokenizada para Gemma, permite analizar el efecto del tokenizador en el CPT sobre datos estructurados.
- Generacion de tripletas RDF/OWL asistida: tras ajuste adicional, puede emplearse para proponer aserciones de subclase en pipelines de enriquecimiento de grafos de conocimiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que los resultados de benchmark se documentan en la model card del modelo afinado (Gemma-3-4B-OntologyLearning-DBpediaArchivo-TDSelect-MatOnto-Top10-e1-ft), no en este checkpoint de CPT.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa por tamano (4,3 mil millones de parametros), en precision bf16/fp16 el peso ronda los 8,6 GB, por lo que se necesitarian aproximadamente 10-12 GB de VRAM incluyendo cache de activaciones y contexto.
- GPU recomendadas: no especificadas por el autor. Por tamano, cabria en GPUs de gama alta de consumo y en GPUs de datacenter (A100, H100) para mayor throughput.
- GPU de consumo: previsiblemente viable en tarjetas con 16 GB o mas de VRAM en bf16; en cuantizacion de 8 o 4 bits podria caber en tarjetas de 8-12 GB, aunque no se documentan cuantizaciones oficiales.
- Opciones de despliegue: transformers (soporte nativo segun la model card); los tags incluyen text-generation-inference y endpoints_compatible, lo que sugiere compatibilidad con TGI y endpoints de Hugging Face. Otras opciones como vLLM, llama.cpp u Ollama no se mencionan en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-3-4B-OntologyLearning-...-Top10-e1 (este) | 4,3 B | no disponible (CPT a 4.096 tokens) | CPT sobre DBpedia Archivo Top10 para taxonomias | Gemma Terms of Use | Hugging Face (gplsi) |
| google/gemma-3-4b-pt | 4,3 B | no disponible en la informacion | Modelo base de proposito general | Gemma Terms of Use | Hugging Face (google) |
| Gemma-3-4B-OntologyLearning-...-Top10-e1-ft | 4,3 B (derivado) | no disponible | Ajuste supervisado para taxonomy discovery | Gemma Terms of Use | Hugging Face (gplsi) |
| Llama 3.2-3B (experimentos de referencia del autor) | 3 B aprox. | no disponible | Base usada para la seleccion de datos original | Llama license | Hugging Face (Meta) |

La comparacion de rendimiento entre estos modelos no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Este checkpoint es un modelo intermedio de CPT, no un clasificador final: para la tarea de taxonomy discovery debe usarse el modelo afinado publicado por separado.
- Sesgos conocidos: no documentados en la informacion disponible; al derivar de Gemma 3 hereda los sesgos del modelo base.
- Riesgo de alucinacion: como modelo causal de proposito general, puede generar aserciones ontologicas plausibles pero incorrectas; no debe usarse sin validacion en produccion.
- Limitaciones de contexto e idioma: la ventana de contexto no se especifica y el CPT se realizo con 4.096 tokens; los idiomas soportados no estan documentados.
- Restricciones de licencia: se rige por los Gemma Terms of Use, que imponen condiciones de uso comercial y de redistribucion que deben revisarse antes de desplegar.
- Dominio restringido: el corpus de CPT esta dominado por ontologias biomedicas (PR, NCIt, NCBI Taxonomy), por lo que la especializacion fuera de ese dominio es limitada.
- Caveat de produccion: el modelo no ha sido evaluado para uso conversacional general ni para tareas de seguridad; su uso previsto es la investigacion y el ajuste posterior.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gplsi/Gemma-3-4B-OntologyLearning-DBpediaArchivo-TDSelect-MatOnto-Top10-e1
- Modelo base: https://huggingface.co/google/gemma-3-4b-pt
- Modelo afinado para taxonomy discovery: https://huggingface.co/gplsi/Gemma-3-4B-OntologyLearning-DBpediaArchivo-TDSelect-MatOnto-Top10-e1-ft
- Dataset MatOnto Full: https://huggingface.co/datasets/gplsi/DBpediaOntoTrain-for-TaxonomyDiscovery-MatOnto-Full
- Dataset MatOnto Top10: https://huggingface.co/datasets/gplsi/DBpediaOntoTrain-for-TaxonomyDiscovery-MatOnto-Top10
- Pipeline de seleccion de datos: https://github.com/gplsi/OntoSelect4CPT
- Codigo de CPT: https://github.com/gplsi/LMTK/tree/deterministic
- DBpedia Archivo: https://www.dbpedia.org/resources/archivo/
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
