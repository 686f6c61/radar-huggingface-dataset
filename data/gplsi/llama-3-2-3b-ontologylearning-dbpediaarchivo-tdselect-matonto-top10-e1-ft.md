# gplsi/Llama-3.2-3B-OntologyLearning-DBpediaArchivo-TDSelect-MatOnto-Top10-e1-ft

## Resumen

El modelo `gplsi/Llama-3.2-3B-OntologyLearning-DBpediaArchivo-TDSelect-MatOnto-Top10-e1-ft` es un clasificador binario de secuencias desarrollado por el grupo GPLSI de la Universidad de Alicante, construido sobre Llama 3.2 3B. Su tarea concreta es predecir si un concepto hijo es subclase de un concepto padre propuesto dentro de MatOnto, una ontologia del dominio de ciencia e ingenieria de materiales. No es un modelo generativo de proposito general, sino un checkpoint especializado en descubrimiento de taxonomias (taxonomy discovery) que devuelve una puntuacion softmax para la etiqueta de subclase.

El modelo parte de `meta-llama/Llama-3.2-3B`, al que se le aplico una epoca de preentrenamiento continuado (CPT) sobre un subconjunto del snapshot de DBpedia Archivo del 15 de julio de 2025, en formato Turtle, seleccionado mediante un pipeline de ranking por metricas ontologicas, textuales y semanticas. Posteriormente se realizo un ajuste supervisado completo con pares dirigidos de subclase del benchmark LLMs4OL 2025 Task C y negativos dificiles, anadiendo una cabeza de clasificacion binaria.

Es relevante porque demuestra que el CPT selectivo sobre ontologias mejora de forma medible la deteccion de relaciones jerarquicas frente al ajuste supervisado directo: el F1 pasa de 0,436 a 0,578 en el split de test de MatOnto. El checkpoint tiene 3.212.755.968 parametros y un tamano de repositorio de 6,4 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2) con cabeza de clasificacion binaria de secuencias |
| Parametros totales | 3.212.755.968 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada; el CPT uso ventana de 8.192 tokens y la inferencia de ejemplo trunca a 128 tokens |
| Tipos de cuantizacion | no disponible (pesos safetensors en el repo) |
| Idiomas soportados | no disponible (la model card no declara idiomas; los conceptos de MatOnto son en ingles) |
| Licencia | Llama 3.2 Community License |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Llama 3.2 con 3.212.755.968 parametros, adaptado a clasificacion mediante `AutoModelForSequenceClassification` con dos etiquetas (no subclase / subclase). El entrenamiento se estructura en dos fases. Primero, un preentrenamiento continuado con objetivo de modelado de lenguaje causal sobre una ventana de 8.192 tokens, usando el snapshot de DBpedia Archivo del 15 de julio de 2025 en formato Turtle. El corpus se fragmento y filtro para retener afirmaciones explicitas de subclase que coincidian con los pares dirigidos del benchmark; los ficheros se ordenaron por dominio segun metricas ontologicas, textuales y semanticas ponderadas por su asociacion con el F1 downstream. El subconjunto Top10 incluye los ficheros mejor rankeados hasta aproximadamente el 10 % del corpus filtrado en numero de tokens, dominado por la Protein Ontology (PR), el NCI Thesaurus (NCIt) y NCBI Taxonomy.

En la segunda fase se realizo un ajuste supervisado completo con pares dirigidos de subclase del benchmark LLMs4OL 2025 Task C (MatOnto) y negativos dificiles extraidos de padres candidatos cercanos. Las entradas contienen unicamente los nombres del hijo y del padre, y la cabeza de clasificacion puntua cada par dirigido. En evaluacion, el clasificador puntua hasta 100 candidatos padre recuperados semanticamente por hijo y se aplica un umbral de decision calibrado sobre el split de desarrollo. El codigo del pipeline de seleccion y del CPT esta disponible en los repositorios `gplsi/OntoSelect4CPT` y `gplsi/LMTK` (rama `deterministic`).

## Capacidades

- Clasificacion binaria de pares concepto hijo / concepto padre para descubrimiento de taxonomias en el dominio de materiales (MatOnto).
- Puntuacion softmax de la etiqueta de subclase para cada par dirigido, apta para ranking de candidatos padre.
- Deteccion de relaciones jerarquicas a partir unicamente de los nombres de los conceptos, sin necesidad de contexto adicional.
- Integracion con etapas de recuperacion semantica de candidatos (hasta 100 candidatos padre por hijo en la evaluacion).
- No soporta generacion de texto libre, tool calling, agentes, vision ni audio: es un clasificador, no un modelo de proposito general.
- Capacidades multilingues: no disponibles; el dominio y los datos de entrenamiento son en ingles.
- Capacidad especial: incorpora conocimiento ontologico inducido por CPT sobre ontologias de ciencias de la vida y materiales (PR, NCIt, NCBI Taxonomy).

## Casos de uso

- Construccion y mantenimiento de ontologias en ciencia de materiales: dado un concepto nuevo, el modelo puntua posibles padres en MatOnto y permite a los curadores priorizar revisiones, reduciendo el trabajo manual de inspeccion de jerarquias.
- Enriquecimiento de grafos de conocimiento RDF/OWL: integrado en un pipeline que recupera candidatos padre y filtra con el clasificador, se pueden proponer axiomas `rdfs:subClassOf` de forma automatica antes de validacion humana.
- Normalizacion de vocabularios controlados: al mapear terminos de catalogos internos de materiales contra MatOnto, el modelo ayuda a decidir bajo que concepto jerarquico encaja cada termino.
- Alineamiento entre ontologias: para emparejar clases de una ontologia propia con MatOnto, se usa el clasificador como verificador de relaciones de subclase entre pares candidatos recuperados semanticamente.
- Investigacion en aprendizaje de ontologias (LLMs4OL): el checkpoint sirve como linea base reproducible para el Task C de descubrimiento de taxonomias y para comparar estrategias de CPT selectivo.
- Filtrado de negativos en pipelines de extraccion: combinado con recuperacion de candidatos, descarta pares padre-hijo espurios antes de pasarlos a un revisor o a un sistema de razonamiento OWL.
- Auditoria de calidad de taxonomias existentes: puntuar pares ya declarados permite detectar relaciones debiles o inconsistentes que merezcan revision.

## Benchmarks y rendimiento

Resultados en el split de test de MatOnto (mismo protocolo supervisado y formato de entrada; hasta 100 candidatos padre recuperados semanticamente por hijo; umbral seleccionado en desarrollo):

| Configuracion | Precision | Recall | F1 |
|---|---:|---:|---:|
| Modelo base original con ajuste supervisado | 0,307 | 0,756 | 0,436 |
| CPT Top10, una epoca, mas ajuste supervisado | 0,483 | 0,720 | 0,578 |

Los resultados son especificos de este benchmark y de la configuracion de recuperacion de candidatos; el benchmark tambien informo la seleccion del corpus de CPT, por lo que miden el rendimiento dentro de ese entorno experimental. La cobertura del clasificador depende de la etapa de recuperacion de candidatos.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 6,4 GB solo para pesos, mas overhead de activaciones y tokenizador; en la practica, unos 8-10 GB para lotes pequenos.
- En cuantizacion de 8 bits cabria en torno a 3,5-4 GB de pesos; en 4 bits, en torno a 2 GB, aunque no se han publicado ficheros GGUF ni cuantizaciones oficiales en el repo.
- GPU recomendadas: A100, H100 o L40S para despliegue con throughput alto; RTX 4090, RTX 3090 o RTX A6000 para inferencia en fp16 con lotes moderados.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en fp16 (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 en adelante); en 4 bits cabria en GPUs de 4-6 GB.
- Opciones de despliegue: `transformers` con `AutoModelForSequenceClassification`; el tag `text-embeddings-inference` y `endpoints_compatible` sugiere compatibilidad con TEI y endpoints gestionados; vLLM y llama.cpp no estan confirmados para esta cabeza de clasificacion.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | F1 MatOnto | Licencia |
|---|---|---|---|---|---|
| Este modelo (Top10 CPT + SFT) | 3,21 B | no disponible | Clasificacion de subclase MatOnto | 0,578 | Llama 3.2 Community |
| Modelo base con SFT (misma familia) | 3,21 B | no disponible | Clasificacion de subclase MatOnto | 0,436 | Llama 3.2 Community |
| Llama 3.2 3B (generativo) | 3,21 B | 128 K (modelo original) | Generacion de proposito general | no aplica | Llama 3.2 Community |

No se dispone de datos publicados de otros clasificadores comparables especificos de MatOnto en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo altamente especializado: solo predice relaciones de subclase en el dominio de MatOnto; no debe usarse como generador de texto ni como asistente general.
- Dependencia de la recuperacion de candidatos: la cobertura y el rendimiento dependen de la etapa que propone padres candidatos; el propio autor lo advierte.
- Sesgo de seleccion del corpus: el benchmark informo la seleccion del corpus de CPT, por lo que los resultados pueden estar optimizados para ese entorno experimental y no generalizar a otras ontologias.
- Dominio limitado: el CPT se apoyo en PR, NCIt y NCBI Taxonomy, ontologias de ciencias de la vida; el comportamiento en otros dominios de materiales no esta validado.
- Riesgo de falsos positivos y negativos: precision de 0,483 y recall de 0,720 en test; no es apto para insercion automatica sin revision humana.
- Idiomas: no se declaran idiomas soportados; los conceptos de entrenamiento son en ingles.
- Licencia Llama 3.2 Community: impone restricciones de uso comercial (incluida la clausula de 700 millones de usuarios mensuales) y obligaciones de atribucion ("Built with Llama"); revisar antes de produccion.
- Entrada limitada a nombres de conceptos: no aprovecha definiciones, axiomas ni contexto estructural de la ontologia.
- No se han publicado cuantizaciones oficiales ni datos de latencia/throughput.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gplsi/Llama-3.2-3B-OntologyLearning-DBpediaArchivo-TDSelect-MatOnto-Top10-e1-ft
- Modelo base (checkpoint CPT): https://huggingface.co/gplsi/Llama-3.2-3B-OntologyLearning-DBpediaArchivo-TDSelect-MatOnto-Top10-e1
- Modelo original: https://huggingface.co/meta-llama/Llama-3.2-3B
- Dataset MatOnto Full: https://huggingface.co/datasets/gplsi/DBpediaOntoTrain-for-TaxonomyDiscovery-MatOnto-Full
- Dataset MatOnto Top10: https://huggingface.co/datasets/gplsi/DBpediaOntoTrain-for-TaxonomyDiscovery-MatOnto-Top10
- Pipeline de seleccion: https://github.com/gplsi/OntoSelect4CPT
- Codigo de CPT: https://github.com/gplsi/LMTK/tree/deterministic
- Codigo de ajuste fino e inferencia: https://github.com/gplsi/decoder-taxonomy-discovery-ft/tree/main/src/MatOnto
- Benchmark LLMs4OL 2025 Task C (MatOnto): https://github.com/sciknoworg/LLMs4OL-Challenge/tree/main/2025/TaskC-TaxonomyDiscovery/MatOnto
- DBpedia Archivo: https://www.dbpedia.org/resources/archivo/
- Licencia Llama 3.2: https://huggingface.co/meta-llama/Llama-3.2-3B/blob/main/LICENSE.txt
