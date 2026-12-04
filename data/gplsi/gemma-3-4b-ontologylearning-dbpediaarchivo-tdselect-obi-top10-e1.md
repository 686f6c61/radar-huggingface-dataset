# gplsi/Gemma-3-4B-OntologyLearning-DBpediaArchivo-TDSelect-OBI-Top10-e1

## Resumen

Gemma-3-4B-OntologyLearning-DBpediaArchivo-TDSelect-OBI-Top10-e1 es un checkpoint de lenguaje causal desarrollado por el grupo GPLSI de la Universidad de Alicante. Parte del modelo base google/gemma-3-4b-pt y ha recibido una epoca de preentrenamiento continuado (CPT) sobre un subconjunto curado de DBpedia Archivo, orientado especificamente a la tarea de descubrimiento de taxonomias del reto LLMs4OL Challenge 2025 para el dominio OBI (Ontology for Biomedical Investigations).

El modelo no es un asistente conversacional final: es una pieza intermedia de una cadena de experimentacion. Su proposito es adaptar el modelo base al vocabulario y las estructuras ontologicas (RDF/OWL) antes de un ajuste fino supervisado posterior, que se distribuye como checkpoint separado (sufijo -ft). Resulta relevante para investigadores que trabajan en aprendizaje de ontologias con modelos de lenguaje y en seleccion eficiente de datos de preentrenamiento.

Arquitectura transformer multimodal de la familia Gemma 3, con 4.300 millones de parametros totales y ventana de entrenamiento de 4.096 tokens. El checkpoint se publica con pesos en safetensors y licencia Gemma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Gemma 3, tipo gemma3, compatible con Gemma3ForConditionalGeneration) |
| Parametros totales | 4.300.079.472 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (ventana de entrenamiento CPT: 4.096 tokens) |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; cuantizaciones GGUF no documentadas) |
| Idiomas soportados | No disponible |
| Licencia | Gemma Terms of Use |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El checkpoint hereda la arquitectura Gemma 3 de 4B parametros, un transformer decoder-only con objetivo de modelado de lenguaje causal. La configuracion registrada en el checkpoint determina la clase de carga (Gemma3ForConditionalGeneration para model_type gemma3, o AutoModelForCausalLM en caso contrario), lo que refleja el caracter multimodal del modelo base original (image-text-to-text), aunque este checkpoint se emplea como generador de texto.

El entrenamiento consistio en una epoca de preentrenamiento continuado con objetivo causal y ventana de 4.096 tokens. El corpus procede del snapshot de DBpedia Archivo del 15 de julio de 2025 en formato Turtle, fragmentado y filtrado para retener afirmaciones explicitas de subclase que coinciden con los pares dirigidos del benchmark. Los ficheros se rankearon por dominio mediante metricas de ontologia, texto y semantica ponderadas por su asociacion con el F1 downstream en corpus de entrenamiento muestreados aleatoriamente. El subconjunto Top10 incluye los ficheros mejor rankeados hasta aproximadamente el 10% del corpus filtrado en numero de tokens, dominado por Gazetteer (GAZ) y NCBI Taxonomy. Gemma reutilizo exactamente la seleccion de ficheros obtenida en los experimentos con Llama 3.2-3B y la retokenizo con el tokenizer de Gemma. No se documenta en la informacion disponible el uso de RLHF o DPO.

## Capacidades

- Generacion de texto con objetivo de modelado de lenguaje causal.
- Modelado de vocabulario y estructuras ontologicas (RDF, OWL, Turtle) adquirido mediante CPT.
- Punto de partida para ajuste fino supervisado en descubrimiento de taxonomias.
- Inicializacion de experimentos de clasificacion de relaciones de subclase.
- Compatibilidad con la libreria transformers y con text-generation-inference (tag endpoints_compatible).
- Capacidad multimodal heredada del modelo base Gemma 3 (image-text-to-text), no validada en este checkpoint.
- Soporte de tool calling, agentes o modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion en aprendizaje de ontologias: sirve como inicializacion para experimentos de descubrimiento de taxonomias sobre OBI, evitando entrenar desde cero y partiendo de un modelo ya expuesto a estructuras de subclase.
- Reproduccion de resultados del LLMs4OL Challenge 2025: permite replicar la cadena CPT mas ajuste fino publicada por el autor y comparar con la variante -ft.
- Seleccion eficiente de datos de preentrenamiento: el checkpoint ejemplifica una metodologia de ranking de corpus por metricas de ontologia, texto y semantica, reutilizable para estudiar el impacto del filtrado en el F1 downstream.
- Adaptacion de dominio biomedico: el corpus dominado por NCBI Taxonomy lo hace adecuado como base para tareas de clasificacion taxonomica en ciencias de la vida.
- Experimentos de retokenizacion entre familias: al reutilizar la seleccion de Llama 3.2-3B con el tokenizer de Gemma, permite estudiar como afecta el tokenizer a la transferencia de corpus entre modelos.
- Base para clasificadores de relaciones ontologicas: puede inicializar clasificadores de pares subclase/superclase en pipelines de construccion semiautomatica de ontologias.
- Docencia e investigacion doctoral: vinculado a la tesis de Miquel Canal Esteve, sirve como material reproducible para estudiar seleccion de datos en adaptacion semantica de modelos de lenguaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible para este checkpoint. La model card indica que los resultados de benchmark se reportan en la model card del checkpoint ajustado (sufijo -ft), no en este.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 8,6 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomienda 12-16 GB.
- Cuantizacion a 8 bits: en torno a 4,3-5 GB de pesos; a 4 bits, en torno a 2,5-3 GB (estimaciones teoricas, no validadas para este checkpoint).
- GPU recomendadas: A100, H100 o L40S para entrenamiento y ajuste fino; RTX 4090 o RTX 3090 para inferencia en precision completa.
- Cabe en GPU de consumo: si, en tarjetas con 12 GB o mas en bf16 (RTX 3060 12 GB, RTX 4070 Ti, RTX 4090) y en tarjetas de 8 GB con cuantizacion.
- Opciones de despliegue: transformers (ruta documentada por el autor), text-generation-inference (tag endpoints_compatible); vLLM, llama.cpp u Ollama no estan documentados para este checkpoint.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-3-4B-OntologyLearning-DBpediaArchivo-TDSelect-OBI-Top10-e1 | 4,3B | No disponible | CPT para descubrimiento de taxonomias (OBI) | Gemma Terms of Use | Hugging Face |
| google/gemma-3-4b-pt | 4,3B (aprox.) | No disponible | Modelo base generalista | Gemma Terms of Use | Hugging Face |
| Variante -ft del mismo autor | 4,3B | No disponible | Ajuste fino supervisado para clasificacion OBI | Gemma Terms of Use | Hugging Face |
| Experimentos Llama 3.2-3B del mismo grupo | 3B (aprox.) | No disponible | Misma seleccion de corpus, distinto tokenizer | Llama | Hugging Face |

La comparacion con modelos genericos de proposito general no es directa: este checkpoint esta especializado en una tarea de investigacion concreta y su rendimiento debe medirse con el benchmark del LLMs4OL Challenge 2025, no con benchmarks generales.

## Limitaciones y advertencias

- No es un modelo listo para produccion: esta pensado como inicializacion para ajuste fino o clasificacion, no como asistente final.
- Sesgos conocidos: no documentados en la informacion disponible; hereda los sesgos del modelo base Gemma 3 y del corpus DBpedia Archivo.
- Riesgo de alucinacion: presente como en cualquier modelo causal; el corpus ontologico no elimina la generacion de afirmaciones de subclase incorrectas.
- Limitaciones de idioma: los idiomas soportados no estan documentados; el corpus de CPT es fundamentalmente terminologico y en ingles tecnico.
- Restricciones de licencia: sujeto a los Gemma Terms of Use, que imponen condiciones de uso comercial y de redistribucion; revisar antes de cualquier despliegue.
- El corpus esta dominado por Gazetteer y NCBI Taxonomy, lo que puede sesgar el modelo hacia esos dominios y reducir la generalizacion a otras ontologias.
- Ventana de entrenamiento de 4.096 tokens: secuencias mas largas no estan cubiertas por el CPT.
- Los resultados de benchmark solo se publican para el checkpoint -ft; no deben extrapolarse a este checkpoint.
- La fecha de creacion del repositorio (2026) y el snapshot de datos (2025) deben verificarse contra la documentacion oficial del reto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gplsi/Gemma-3-4B-OntologyLearning-DBpediaArchivo-TDSelect-OBI-Top10-e1
- Checkpoint ajustado (-ft): https://huggingface.co/gplsi/Gemma-3-4B-OntologyLearning-DBpediaArchivo-TDSelect-OBI-Top10-e1-ft
- Modelo base: https://huggingface.co/google/gemma-3-4b-pt
- Dataset OBI Full: https://huggingface.co/datasets/gplsi/DBpediaOntoTrain-for-TaxonomyDiscovery-OBI-Full
- Dataset OBI Top10: https://huggingface.co/datasets/gplsi/DBpediaOntoTrain-for-TaxonomyDiscovery-OBI-Top10
- Pipeline de seleccion de datos: https://github.com/gplsi/OntoSelect4CPT
- Codigo de CPT: https://github.com/gplsi/LMTK/tree/deterministic
- DBpedia Archivo: https://www.dbpedia.org/resources/archivo/
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
