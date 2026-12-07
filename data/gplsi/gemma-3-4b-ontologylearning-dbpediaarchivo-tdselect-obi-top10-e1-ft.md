# gplsi/Gemma-3-4B-OntologyLearning-DBpediaArchivo-TDSelect-OBI-Top10-e1-ft

## Resumen

Gemma-3-4B-OntologyLearning-DBpediaArchivo-TDSelect-OBI-Top10-e1-ft es un clasificador binario de secuencias derivado de Gemma 3 4B, desarrollado por el grupo GPLSI de la Universidad de Alicante. Su tarea concreta es predecir si un concepto hijo es subclase de un concepto padre propuesto dentro de la ontología biomedica OBI (Ontology for Biomedical Investigations). No es un modelo generativo de proposito general, sino un cabezal de clasificacion supervisada sobre un encoder causal adaptado.

El modelo parte de `google/gemma-3-4b-pt`, al que se aplico una epoca de preentrenamiento continuado (CPT) sobre un subconjunto del snapshot de DBpedia Archivo del 15 de julio de 2025, seleccionado mediante un pipeline de ranking por metricas ontologicas, textuales y semanticas. Sobre esa base se realizo un ajuste supervisado con pares dirigidos del benchmark LLMs4OL 2025 Task C (OBI) y negativos duros.

Su relevancia es metodologica: demuestra que la seleccion curada de corpus para CPT mejora el descubrimiento de taxonomias frente al ajuste supervisado directo sobre el modelo base. La mejora es modesta pero medible (F1 de 0,380 a 0,405), y el checkpoint esta pensado para experimentacion en ingenieria ontologica, no para despliegue generico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3) con cabezal de clasificacion binaria de secuencias |
| Parametros totales | 4.300.084.592 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 4.096 tokens usados en CPT; inferencia con truncacion a 128 tokens en el ejemplo del autor |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (entrada en ingles en los ejemplos; el modelo no declara cobertura multilingue) |
| Licencia | Gemma Terms of Use |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura decoder-only de Gemma 3 4B y anade un cabezal de clasificacion binaria (`AutoModelForSequenceClassification`) que puntua cada par dirigido hijo-padre. El entrenamiento se realizo en dos fases. Primero, un preentrenamiento continuado con objetivo de modelado de lenguaje causal y ventana de 4.096 tokens sobre un corpus de DBpedia Archivo en formato Turtle, fragmentado y filtrado para declaraciones explicitas de subclase. Los ficheros se rankearon por dominio combinando metricas de ontologia, texto y semantica ponderadas por su asociacion con el F1 downstream; el conjunto Top10 incluye los ficheros mejor rankeados hasta aproximadamente el 10 % del corpus filtrado en tokens, dominado por el Gazetteer (GAZ) y NCBI Taxonomy. Se reutilizo la seleccion de ficheros de los experimentos con Llama 3.2-3B y se retokenizo con el tokenizador de Gemma.

La segunda fase fue un ajuste supervisado completo con pares dirigidos del benchmark LLMs4OL 2025 Task C (OBI) y negativos duros extraidos de padres candidatos cercanos. La entrada contiene unicamente los nombres del hijo y del padre, sin contexto adicional. En evaluacion, el clasificador puntua hasta 100 candidatos a padre recuperados semanticamente por hijo y aplica un umbral de decision calibrado en el split de desarrollo. No se reporta uso de RLHF ni DPO; el pipeline es CPT mas SFT supervisado.

## Capacidades

- Clasificacion binaria de relaciones de subclase entre un concepto hijo y un padre candidato en la ontologia OBI.
- Puntuacion calibrada de pares dirigidos mediante softmax sobre la clase positiva (subclase).
- Integracion en pipelines de descubrimiento de taxonomias con recuperacion previa de candidatos.
- Ajuste sobre negativos duros, lo que mejora la discriminacion frente a padres plausibles pero incorrectos.
- No soporta generacion de texto libre, tool calling ni razonamiento multi-paso; es un clasificador.
- Capacidades multilingues: no disponibles; el entrenamiento y los ejemplos estan en ingles.
- No dispone de modo de razonamiento extendido, vision ni audio en este checkpoint.

## Casos de uso

- Descubrimiento de taxonomias en OBI: dado un concepto nuevo o no catalogado, el modelo puntua candidatos a padre recuperados semanticamente y permite proponer inserciones en la jerarquia con un umbral calibrado.
- Curacion asistida de ontologias biomedicas: prioriza pares hijo-padre para revision humana, reduciendo el volumen de candidatos que un curador debe inspeccionar manualmente.
- Validacion de extensiones de ontologia: al integrar terminos de nuevas fuentes, el clasificador verifica si las relaciones de subclase declaradas son consistentes con el vocabulario OBI existente.
- Investigacion en seleccion de datos para CPT: sirve como checkpoint de referencia para reproducir y comparar estrategias de seleccion de corpus (Top10 frente al corpus completo) en tareas de adaptacion semantica.
- Benchmarking de modelos en LLMs4OL Task C: util como baseline afinado para comparar arquitecturas y tamanos en descubrimiento de taxonomias.
- Alineacion entre ontologias: combinado con recuperacion de candidatos, ayuda a mapear conceptos de una ontologia externa a la jerarquia OBI evaluando la plausibilidad de cada relacion.
- Filtrado de ruido en grafos de conocimiento: descarta tripletas de subclase espurias generadas por extraccion automatica antes de su ingesta.

## Benchmarks y rendimiento

Resultados reportados por el autor en el split de test de OBI, con hasta 100 candidatos a padre recuperados por hijo y umbral seleccionado en desarrollo:

| Configuracion | Precision | Recall | F1 |
|---|---:|---:|---:|
| Modelo base original con ajuste supervisado | 0,292 | 0,545 | 0,380 |
| CPT Top10, una epoca, mas ajuste supervisado | 0,327 | 0,530 | 0,405 |

No se han publicado resultados de otros benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El autor advierte que el benchmark tambien informo la seleccion del corpus de CPT, por lo que los resultados miden el rendimiento dentro de ese marco experimental y dependen de la etapa de recuperacion de candidatos.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 8,6 GB solo para pesos, mas overhead de activaciones y tokenizador; en la practica, entre 10 y 12 GB.
- En cuantizacion de 8 bits: en torno a 5 GB; en 4 bits: en torno a 3 GB (estimaciones teoricas, no verificadas por el autor).
- GPU recomendadas: A100 o H100 para lotes grandes; RTX 4090, RTX 3090 o A10 para inferencia en fp16 con lotes pequenos.
- Cabe en GPU de consumo: si, en tarjetas con 12 GB o mas en fp16, y en 8 GB con cuantizacion.
- Opciones de despliegue: transformers con `AutoModelForSequenceClassification` (metodo documentado por el autor); vLLM, llama.cpp, Ollama y TGI no estan documentados para este checkpoint de clasificacion.
- Latencia y throughput: no disponibles. La inferencia opera sobre entradas truncadas a 128 tokens en el ejemplo del autor, lo que sugiere latencias bajas por par, pero no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | F1 en OBI | Licencia |
|---|---|---|---|---|---|
| Gemma-3-4B-OntologyLearning-...-Top10-e1-ft | 4,3 B | 4.096 (CPT) | Clasificacion de subclase | 0,405 | Gemma Terms of Use |
| Modelo base con SFT (misma familia) | 4,3 B | 4.096 (CPT) | Clasificacion de subclase | 0,380 | Gemma Terms of Use |
| Experimentos con Llama 3.2-3B (referencia del autor) | ~3 B | no disponible | Clasificacion de subclase | no disponible | Llama license |

No se dispone de datos publicados de otros clasificadores comparables en la informacion proporcionada. La comparacion directa solo es posible con la variante sin CPT del mismo autor y con los experimentos previos sobre Llama 3.2-3B, cuyos resultados no se detallan.

## Limitaciones y advertencias

- El modelo es un clasificador binario especifico de OBI; no generaliza a generacion de texto ni a otras ontologias sin reentrenamiento.
- El F1 absoluto es bajo (0,405), con precision de 0,327; no es adecuado para curacion totalmente automatica sin revision humana.
- El rendimiento depende criticamente de la etapa de recuperacion de candidatos: si el padre correcto no esta entre los 100 candidatos recuperados, el clasificador no puede acertarlo.
- El benchmark informo la seleccion del corpus de CPT, lo que introduce un sesgo de seleccion favorable en los resultados reportados.
- La entrada se limita a los nombres de hijo y padre, sin definiciones ni contexto ontologico, lo que limita la desambiguacion de terminos polisemicos.
- No se declaran idiomas soportados ni evaluacion multilingue; el uso esta orientado a etiquetas en ingles.
- Riesgo de alucinacion no aplica en sentido generativo, pero si existe riesgo de falsos positivos en relaciones de subclase.
- La licencia Gemma Terms of Use impone restricciones a la redistribucion y al uso comercial; es necesario revisar sus clausulas antes de integrar el modelo en productos.
- No se han publicado evaluaciones de sesgo ni de robustez fuera del dominio biomedico.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gplsi/Gemma-3-4B-OntologyLearning-DBpediaArchivo-TDSelect-OBI-Top10-e1-ft
- Modelo base del ajuste: https://huggingface.co/gplsi/Gemma-3-4B-OntologyLearning-DBpediaArchivo-TDSelect-OBI-Top10-e1
- Modelo original de Google: https://huggingface.co/google/gemma-3-4b-pt
- Dataset OBI Top10: https://huggingface.co/datasets/gplsi/DBpediaOntoTrain-for-TaxonomyDiscovery-OBI-Top10
- Dataset OBI Full: https://huggingface.co/datasets/gplsi/DBpediaOntoTrain-for-TaxonomyDiscovery-OBI-Full
- Pipeline de seleccion de corpus: https://github.com/gplsi/OntoSelect4CPT
- Codigo de CPT: https://github.com/gplsi/LMTK/tree/deterministic
- Codigo de ajuste e inferencia: https://github.com/gplsi/decoder-taxonomy-discovery-ft/tree/main/src/OBI
- Benchmark LLMs4OL 2025 Task C (OBI): https://github.com/sciknoworg/LLMs4OL-Challenge/tree/main/2025/TaskC-TaxonomyDiscovery/OBI
- DBpedia Archivo: https://www.dbpedia.org/resources/archivo/
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
