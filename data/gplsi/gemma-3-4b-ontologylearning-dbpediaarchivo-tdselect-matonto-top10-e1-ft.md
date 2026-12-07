# gplsi/Gemma-3-4B-OntologyLearning-DBpediaArchivo-TDSelect-MatOnto-Top10-e1-ft

## Resumen

Gemma-3-4B-DBpediaArchivo-TDSelect-MatOnto-Top10-e1-ft es un clasificador binario de secuencias derivado de google/gemma-3-4b-pt, desarrollado por el grupo GPLSI de la Universidad de Alicante. Su tarea concreta es predecir si un concepto hijo es subclase de un padre propuesto dentro de MatOnto, una ontologia del dominio de ciencia y ingenieria de materiales. No es un modelo generativo de proposito general: es un checkpoint de 4.300.084.592 parametros con una cabeza de clasificacion para descubrimiento de taxonomias.

El modelo parte de un checkpoint intermedio, gplsi/Gemma-3-4B-OntologyLearning-DBpediaArchivo-TDSelect-MatOnto-Top10-e1, que recibio una epoca de preentrenamiento continuado (CPT) sobre un subconjunto del snapshot de DBpedia Archivo del 15 de julio de 2025 en formato Turtle, filtrado y priorizado por metricas ontologicas, textuales y semanticas. Sobre esa base se aplico un ajuste supervisado con pares dirigidos de subclase del benchmark LLMs4OL 2025 Task C y negativos duros.

Su relevancia es metodologica: demuestra que la seleccion cuidadosa de corpus ontologico para CPT mejora de forma medible el descubrimiento de taxonomias frente al ajuste supervisado sobre el modelo base (F1 de 0,511 frente a 0,359 en el split de test de MatOnto). Es un artefacto de investigacion reproducible, con codigo y datasets publicados, orientado a pipelines de ingenieria ontologica y no a uso conversacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3) con cabeza de clasificacion binaria de secuencias |
| Parametros totales | 4.300.084.592 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada; el CPT uso ventana de 4.096 tokens y la inferencia de ejemplo trunca a 128 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors sin cuantizar en el repo) |
| Idiomas soportados | no disponible (la model card no declara idiomas; entradas en ingles en el ejemplo) |
| Licencia | Gemma Terms of Use |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Gemma 3 con 4.300.084.592 parametros, al que se le sustituye la cabeza de lenguaje por una cabeza de clasificacion binaria (`AutoModelForSequenceClassification`). El entrenamiento se articula en dos fases. Primero, un preentrenamiento continuado con objetivo de modelado de lenguaje causal y ventana de 4.096 tokens sobre un corpus extraido del snapshot de DBpedia Archivo del 15 de julio de 2025 en Turtle, fragmentado y cribado para declaraciones explicitas de subclase coincidentes con los pares dirigidos del benchmark. Los ficheros se rankearon por dominio combinando metricas de ontologia, texto y semantica ponderadas por su asociacion con el F1 downstream; el conjunto Top10 agrupa los ficheros mejor rankeados hasta aproximadamente el 10% del corpus filtrado en tokens, dominado por Protein Ontology (PR), NCI Thesaurus (NCIt) y NCBI Taxonomy. La seleccion de ficheros se reutilizo de los experimentos con Llama 3.2-3B y se retokenizo con el tokenizador de Gemma.

Segundo, un ajuste supervisado completo sobre pares dirigidos de subclase del benchmark LLMs4OL 2025 Task C (MatOnto) con negativos duros extraidos de padres candidatos cercanos. La entrada contiene unicamente los nombres del hijo y del padre, sin descripciones ni contexto adicional. En evaluacion, el clasificador puntua hasta 100 candidatos a padre recuperados semanticamente por hijo y se aplica un umbral de decision calibrado en el split de desarrollo sobre la puntuacion de la clase positiva. No se documenta en la informacion disponible el uso de RLHF ni DPO.

## Capacidades

- Clasificacion binaria de pares dirigidos (hijo, padre) para decidir si existe relacion de subclase en el dominio de MatOnto (ciencia e ingenieria de materiales).
- Puntuacion calibrable: devuelve un score softmax para la etiqueta de subclase, lo que permite fijar umbrales de decision segun el compromiso precision/recall deseado.
- Integracion en pipelines de recuperacion de candidatos: el modelo esta disenado para reordenar hasta 100 padres candidatos por hijo obtenidos en una etapa previa de recuperacion semantica.
- Descubrimiento de taxonomias: soporta la construccion y extension de jerarquias ontologicas a partir de conceptos sueltos.
- No dispone de tool calling, function calling, capacidades de agente, vision, audio ni modo de razonamiento extendido (etiquetas think) en esta configuracion.
- Capacidades multilingues: no disponibles; el modelo se entreno y evaluo con entradas en ingles.
- No es un modelo generativo en este checkpoint: la cabeza de lenguaje se ha reemplazado por la de clasificacion.

## Casos de uso

- Extension de ontologias de materiales: dado un concepto nuevo no ubicado en MatOnto, el modelo puntua su relacion con padres candidatos y permite insertarlo en la jerarquia con un umbral de confianza definido por el equipo de ingenieria ontologica.
- Curacion de grafos RDF/OWL: en un pipeline que extrae tripletas de subclase de fuentes heterogeneas, este clasificador actua como filtro de validacion para descartar relaciones espurias antes de publicar el grafo.
- Reordenacion de candidatos en busqueda semantica de ontologias: combinado con un retriever de embeddings que proponga hasta 100 padres por hijo, el modelo aporta una segunda fase de ranking supervisada especifica del dominio.
- Auditoria de taxonomias existentes: puntuar pares ya declarados en una ontologia permite detectar relaciones inconsistentes o de baja confianza y priorizar la revision manual.
- Investigacion en seleccion de datos para CPT: el checkpoint sirve como referencia reproducible para comparar estrategias de seleccion de corpus ontologico (Top10 frente a corpus completo) con el mismo protocolo supervisado.
- Alineamiento entre vocabularios: para mapear conceptos de una taxonomia externa a MatOnto, el modelo evalua cada par candidato y reduce el esfuerzo de mapeo manual a la revision de los pares con score alto.
- Docencia y reproduccion experimental: con codigo, datasets y umbrales publicados, es util para replicar experimentos de LLMs4OL Task C con modelos de la familia Gemma.

## Benchmarks y rendimiento

Resultados en el split de test de MatOnto, con recuperacion de hasta 100 candidatos a padre por hijo y umbral seleccionado en el split de desarrollo:

| Configuracion | Precision | Recall | F1 |
|---|---:|---:|---:|
| Modelo base original con ajuste supervisado | 0,232 | 0,776 | 0,359 |
| CPT Top10, una epoca, mas ajuste supervisado | 0,390 | 0,740 | 0,511 |

Los resultados son especificos de este benchmark y de la configuracion de recuperacion de candidatos. El benchmark tambien guio la seleccion del corpus de CPT, por lo que las cifras miden el rendimiento dentro de ese entorno experimental. No se han publicado resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks generales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp16/bf16): en torno a 8,6 GB solo para pesos, mas overhead de activaciones y tokenizador; con fp32 se duplica aproximadamente.
- Cuantizacion: la model card no publica versiones GGUF ni cuantizadas; habria que generarlas a partir de los safetensors (por ejemplo, con llama.cpp o herramientas de cuantizacion de transformers), sin garantia de soporte oficial para la cabeza de clasificacion.
- GPU recomendadas: A100 40 GB u 80 GB, H100, L40S o cualquier GPU con al menos 16 GB de VRAM para bf16 con margen; una RTX 4090 (24 GB) es suficiente para inferencia en bf16.
- GPU de consumo: cabe en tarjetas con 12-16 GB si se aplica cuantizacion de 8 bits o menor; en 24 GB (RTX 3090/4090) funciona sin cuantizar en bf16.
- Opciones de despliegue: transformers con `AutoModelForSequenceClassification`; vLLM y TGI no estan pensados para esta cabeza de clasificacion y requeririan adaptacion; llama.cpp u Ollama solo si se convierte el modelo, con soporte incierto para la cabeza de clasificacion.
- Latencia y throughput: no disponibles en la informacion proporcionada. La carga practica dominante sera la recuperacion de candidatos (hasta 100 pares por hijo), no la inferencia del clasificador en si.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | F1 en MatOnto | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Gemma-3-4B-OntologyLearning-DBpediaArchivo-TDSelect-MatOnto-Top10-e1-ft | 4.300.084.592 | no disponible (CPT a 4.096) | Clasificacion binaria de subclase | 0,511 | Gemma Terms of Use | Hugging Face (gplsi) |
| Gemma-3-4B-OntologyLearning-DBpediaArchivo-TDSelect-MatOnto-Top10-e1 | 4.300.084.592 | no disponible | Base con CPT, sin cabeza supervisada | no disponible | Gemma Terms of Use | Hugging Face (gplsi) |
| google/gemma-3-4b-pt | 4.300.084.592 aproximadamente | no disponible | Modelo base generativo | 0,359 con ajuste supervisado | Gemma Terms of Use | Hugging Face (google) |
| Experimentos equivalentes con Llama 3.2-3B | no disponible | no disponible | Clasificacion de subclase | no disponible | Llama license | Referenciados en la model card como origen de la seleccion de ficheros |

La comparativa con alternativas de la misma categoria (clasificadores de descubrimiento de taxonomias) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Dominio restringido: entrenado y evaluado exclusivamente en MatOnto (ciencia e ingenieria de materiales); su comportamiento fuera de ese dominio no esta caracterizado.
- Dependencia de la recuperacion de candidatos: la cobertura del clasificador esta limitada por la etapa previa de recuperacion; si el padre correcto no figura entre los candidatos, el modelo no puede recuperarlo.
- Precision moderada: con F1 de 0,511 y precision de 0,390, una parte sustancial de las relaciones predichas como positivas sera incorrecta; requiere revision humana o umbrales conservadores en produccion.
- Sesgo de seleccion experimental: el benchmark guio la seleccion del corpus de CPT, por lo que los resultados pueden sobreestimar el rendimiento en escenarios reales no vistos.
- Riesgo de alucinacion conceptual: al operar solo con nombres de conceptos, el modelo puede verse influido por etiquetas lexicamente parecidas pero semanticamente no relacionadas; los negativos duros mitigan pero no eliminan este problema.
- Idiomas: la model card no declara soporte multilingue y el entrenamiento se realizo con entradas en ingles; no hay garantias para conceptos en castellano u otras lenguas.
- Licencia: Gemma Terms of Use, con las restricciones de uso comercial y de redistribucion que establece dicho acuerdo; revisar antes de integrar en productos.
- Formato: es un clasificador de secuencias, no un modelo de chat; no debe desplegarse como endpoint conversacional ni esperar respuestas generativas.
- Datos no disponibles: no se documentan cuantizaciones oficiales, latencia, throughput ni evaluaciones fuera del benchmark MatOnto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gplsi/Gemma-3-4B-OntologyLearning-DBpediaArchivo-TDSelect-MatOnto-Top10-e1-ft
- Modelo base intermedio (CPT): https://huggingface.co/gplsi/Gemma-3-4B-OntologyLearning-DBpediaArchivo-TDSelect-MatOnto-Top10-e1
- Modelo original de Google: https://huggingface.co/google/gemma-3-4b-pt
- Dataset MatOnto Full: https://huggingface.co/datasets/gplsi/DBpediaOntoTrain-for-TaxonomyDiscovery-MatOnto-Full
- Dataset MatOnto Top10: https://huggingface.co/datasets/gplsi/DBpediaOntoTrain-for-TaxonomyDiscovery-MatOnto-Top10
- Pipeline de seleccion de corpus: https://github.com/gplsi/OntoSelect4CPT
- Codigo de CPT: https://github.com/gplsi/LMTK/tree/deterministic
- Codigo de ajuste fino e inferencia: https://github.com/gplsi/decoder-taxonomy-discovery-ft/tree/main/src/MatOnto
- Benchmark LLMs4OL 2025 Task C (MatOnto): https://github.com/sciknoworg/LLMs4OL-Challenge/tree/main/2025/TaskC-TaxonomyDiscovery/MatOnto
- DBpedia Archivo: https://www.dbpedia.org/resources/archivo/
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
