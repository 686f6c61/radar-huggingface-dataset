# gplsi/Llama-3.2-3B-OntologyLearning-DBpediaArchivo-TDSelect-OBI-Top10-e1

## Resumen

El modelo `Llama-3.2-3B-OntologyLearning-DBpediaArchivo-TDSelect-OBI-Top10-e1` es un checkpoint de lenguaje causal desarrollado por el grupo GPLSI de la Universidad de Alicante. Parte de `meta-llama/Llama-3.2-3B` y ha recibido una época de preentrenamiento continuado (continual pretraining, CPT) sobre un subconjunto de DBpedia Archivo seleccionado específicamente para la tarea de descubrimiento de taxonomías sobre la ontología OBI (Ontology for Biomedical Investigations).

El modelo no es un asistente conversacional final, sino un punto de partida para el ajuste supervisado. Su propósito es adaptar el modelo base al dominio ontológico y a la sintaxis RDF/OWL antes de la fase de clasificación. El checkpoint resultante de ese ajuste posterior es el que se emplea en la competición LLMs4OL Challenge 2025 para la tarea de taxonomy discovery sobre OBI.

La relevancia de este checkpoint radica en su enfoque metodológico: la selección de datos de CPT no es aleatoria, sino que se basa en métricas de ontología, texto y semántica ponderadas por su asociación con el F1 downstream. El corpus Top10 seleccionado representa aproximadamente el 10% del corpus filtrado por número de tokens y está dominado por Gazetteer (GAZ) y NCBI Taxonomy.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2) |
| Parametros totales | 3.212.749.824 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 8.192 tokens (ventana de entrenamiento CPT); contexto nativo de Llama 3.2-3B: 128.000 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas por el autor) |
| Idiomas soportados | no disponible (no se documenta en la model card) |
| Licencia | Llama 3.2 Community License |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only denso de 3.212.749.824 parámetros, heredado de la arquitectura Llama 3.2-3B. Sobre esa base se aplicó una época de preentrenamiento continuado con objetivo de modelado de lenguaje causal y una ventana de entrenamiento de 8.192 tokens.

Los datos de CPT provienen del snapshot de DBpedia Archivo del 15 de julio de 2025 en formato Turtle. El corpus fue fragmentado y cribado para retener declaraciones explícitas de subclase que coincidieran con los pares dirigidos de test del benchmark. Los ficheros se clasificaron por dominio mediante métricas de ontología, texto y semántica, ponderadas según su asociación con el F1 downstream calculado sobre corpus de entrenamiento muestreados aleatoriamente. El subconjunto Top10 contiene los ficheros mejor clasificados hasta aproximadamente el 10% del corpus filtrado por número de tokens, con predominio de Gazetteer (GAZ) y NCBI Taxonomy.

No se documenta en la información disponible el uso de RLHF, DPO ni innovaciones de decodificación especulativa. El checkpoint está diseñado como base para un ajuste supervisado posterior orientado a clasificación, no como modelo generativo de propósito general.

## Capacidades

- Generación de texto causal en el dominio ontológico y RDF/OWL tras el CPT.
- Modelado de lenguaje sobre tripletas y declaraciones de subclase en Turtle.
- Punto de partida para ajuste supervisado en tareas de clasificación de taxonomías.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible (no es el objetivo del checkpoint).
- Capacidades multilingües: no documentadas.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Descubrimiento de taxonomías biomédicas: el checkpoint se usa como base para el ajuste supervisado que clasifica pares de términos como relación de subclase en OBI, aprovechando la adaptación previa al vocabulario ontológico.
- Investigación en selección de datos para CPT: sirve como referencia reproducible para estudiar cómo la selección guiada por métricas de ontología afecta al F1 downstream en tareas de clasificación.
- Experimentos de adaptación de dominio en ontologías: permite comparar el efecto del CPT sobre DBpedia Archivo frente al modelo base sin adaptar en tareas de descubrimiento de relaciones jerárquicas.
- Punto de partida para fine-tuning en clasificación de subclases: al cargarse con `AutoModelForCausalLM`, se puede inicializar una cabeza de clasificación para predecir si un par de entidades mantiene una relación de subclase.
- Reproducción de resultados del LLMs4OL Challenge 2025: el checkpoint es el eslabón intermedio documentado entre el modelo base y el clasificador final, lo que facilita la replicación del pipeline completo.
- Estudio de corpus RDF en formato Turtle: el modelo ha visto declaraciones de subclase reales de DBpedia Archivo, por lo que puede emplearse en tareas auxiliares de modelado de lenguaje sobre grafos de conocimiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que los resultados del benchmark se reportan en la model card del checkpoint ajustado (`gplsi/Llama-3.2-3B-OntologyLearning-DBpediaArchivo-TDSelect-OBI-Top10-e1-ft`), no en este checkpoint intermedio.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 6,4 GB solo para pesos, más overhead de activaciones y KV cache.
- VRAM estimada en 8 bits: aproximadamente 3,2 GB; en 4 bits: aproximadamente 1,6 GB (cuantizaciones no publicadas por el autor, estimaciones teóricas).
- GPU recomendadas: A100, H100 o L40S para entrenamiento y ajuste; RTX 4090, RTX 3090 o RTX 4080 para inferencia en fp16.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más en fp16 y en tarjetas con 4-6 GB si se cuantiza.
- Opciones de despliegue: transformers (probado por el autor), text-generation-inference (tag `text-generation-inference`), vLLM y llama.cpp tras conversión a GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Llama-3.2-3B-OntologyLearning-DBpediaArchivo-TDSelect-OBI-Top10-e1 | 3,21 B | 8.192 (entrenamiento) / 128.000 (nativo) | Llama 3.2 Community | CPT sobre DBpedia Archivo para descubrimiento de taxonomías |
| meta-llama/Llama-3.2-3B | 3,21 B | 128.000 | Llama 3.2 Community | Modelo base generalista sin adaptación ontológica |
| gplsi/Llama-3.2-3B-OntologyLearning-DBpediaArchivo-TDSelect-OBI-Top10-e1-ft | 3,21 B | no disponible | Llama 3.2 Community | Checkpoint ajustado para clasificación de taxonomías en OBI |

## Limitaciones y advertencias

- Es un checkpoint intermedio de CPT, no un modelo instruido ni conversacional; su uso directo para generación libre producirá resultados pobres.
- No se han publicado evaluaciones de sesgo ni de alucinación para este checkpoint.
- El corpus de CPT está dominado por Gazetteer y NCBI Taxonomy, lo que puede sesgar la representación hacia esos dominios dentro de OBI.
- Los idiomas soportados no están documentados; no se garantiza un comportamiento multilingüe específico.
- La licencia Llama 3.2 Community impone restricciones de uso comercial y obligaciones de atribución; debe revisarse antes de cualquier despliegue en producción.
- El modelo está pensado para investigación en el contexto del LLMs4OL Challenge 2025; no se recomienda su uso en producción sin un ajuste y evaluación adicionales.
- La ventana de entrenamiento de 8.192 tokens no implica que el modelo haya sido optimizado para contextos largos, aunque herede el contexto nativo de 128.000 tokens de Llama 3.2-3B.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gplsi/Llama-3.2-3B-OntologyLearning-DBpediaArchivo-TDSelect-OBI-Top10-e1
- Checkpoint ajustado: https://huggingface.co/gplsi/Llama-3.2-3B-OntologyLearning-DBpediaArchivo-TDSelect-OBI-Top10-e1-ft
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B
- Licencia Llama 3.2: https://huggingface.co/meta-llama/Llama-3.2-3B/blob/main/LICENSE.txt
- Dataset OBI Top10: https://huggingface.co/datasets/gplsi/DBpediaOntoTrain-for-TaxonomyDiscovery-OBI-Top10
- Dataset OBI Full: https://huggingface.co/datasets/gplsi/DBpediaOntoTrain-for-TaxonomyDiscovery-OBI-Full
- Pipeline de selección: https://github.com/gplsi/OntoSelect4CPT
- Código de CPT: https://github.com/gplsi/LMTK/tree/deterministic
- DBpedia Archivo: https://www.dbpedia.org/resources/archivo/
