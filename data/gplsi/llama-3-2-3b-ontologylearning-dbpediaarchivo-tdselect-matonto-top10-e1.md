# gplsi/Llama-3.2-3B-OntologyLearning-DBpediaArchivo-TDSelect-MatOnto-Top10-e1

## Resumen

El modelo `Llama-3.2-3B-OntologyLearning-DBpediaArchivo-TDSelect-MatOnto-Top10-e1` es un checkpoint de lenguaje causal desarrollado por el grupo GPLSI de la Universidad de Alicante, obtenido mediante un epoch de preentrenamiento continuado (continual pretraining, CPT) sobre `meta-llama/Llama-3.2-3B`. El objetivo no es un modelo de propósito general, sino un punto de partida especializado en el dominio ontológico: el corpus de CPT procede del snapshot de DBpedia Archivo del 15 de julio de 2025 en formato Turtle, filtrado y seleccionado para la tarea de descubrimiento de taxonomías del reto LLMs4OL Challenge 2025.

La selección de datos (denominada MatOnto Top10) se realizó mediante un pipeline que fragmenta y criba el corpus por declaraciones explícitas de subclase, y luego ordena los ficheros por métricas ontológicas, textuales y semánticas ponderadas según su asociación con el F1 downstream. El subconjunto Top10 retiene aproximadamente el 10% del corpus filtrado en número de tokens y está dominado por la Protein Ontology (PR), el NCI Thesaurus (NCIt) y NCBI Taxonomy.

Este checkpoint es un artefacto intermedio: la model card indica explícitamente que para la tarea de descubrimiento de taxonomías debe usarse el clasificador afinado derivado (`...-e1-ft`), que documenta los resultados de benchmark y el formato de entrada esperado. Su relevancia radica en mostrar una metodología reproducible de adaptación semántica de modelos de lenguaje pequeños a dominios altamente estructurados (RDF/OWL), con código de selección y de CPT publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only causal (Llama 3.2), preentrenamiento continuado sobre el checkpoint base |
| Parametros totales | 3.212.749.824 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; la ventana de entrenamiento del CPT fue de 8.192 tokens |
| Tipos de cuantizacion | no disponible (repo en safetensors sin variantes GGUF publicadas) |
| Idiomas soportados | no disponible |
| Licencia | Llama 3.2 Community License (license: llama3.2) |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.2 3B: un transformer decoder-only causal con atención por grupos (GQA) y RoPE, del que no se detallan aquí más hiperparámetros porque la model card no los especifica. Sobre ese checkpoint base se aplicó un epoch de preentrenamiento continuado con objetivo de modelado de lenguaje causal y una ventana de entrenamiento de 8.192 tokens.

Los datos de CPT provienen del snapshot de DBpedia Archivo del 15 de julio de 2025 en Turtle. El corpus se fragmentó y se cribó para retener declaraciones explícitas de subclase que casaran con los pares dirigidos del test del benchmark. Después, los ficheros se ordenaron por dominio combinando métricas de ontología, texto y semántica, ponderadas por su asociación con el F1 downstream medido sobre corpus de entrenamiento muestreados aleatoriamente. El Top10 incluye los ficheros mejor rankeados hasta aproximadamente el 10% del corpus filtrado en tokens. No se documenta en la model card el uso de RLHF, DPO ni ninguna innovación de decodificación (decodificación especulativa, atención lineal, etc.). El pipeline de selección está publicado en el repositorio OntoSelect4CPT y el código de CPT en el repositorio LMTK (rama `deterministic`).

## Capacidades

- Generación de texto causal en inglés y dominio ontológico, heredada del modelo base Llama 3.2 3B.
- Modelado de conocimiento estructurado en formato RDF/OWL y Turtle, gracias al CPT sobre DBpedia Archivo.
- Reconocimiento implícito de relaciones de subclase (taxonomías) en texto ontológico, orientado a la tarea de descubrimiento de taxonomías.
- Punto de partida para fine-tuning supervisado en tareas de clasificación ontológica (el checkpoint afinado derivado es el destinado a inferencia de la tarea).
- Soporte de tool calling / function calling: no documentado en la model card.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: no documentadas.
- Capacidades especiales (thinking mode, visión, audio): no documentadas.

## Casos de uso

- Punto de partida para fine-tuning en descubrimiento de taxonomías: el checkpoint sirve como inicialización para el SFT del reto LLMs4OL 2025; se cargaría con `AutoModelForCausalLM` y se entrenaría con el clasificador derivado como referencia.
- Investigación en adaptación de dominio de modelos pequeños: permite reproducir el efecto del CPT sobre un corpus ontológico filtrado y comparar con el modelo base sin adaptar.
- Experimentos de selección de datos: el pipeline OntoSelect4CPT y los datasets MatOnto Full y Top10 permiten evaluar cómo la selección por métricas afecta al F1 downstream.
- Extracción de relaciones de subclase en corpus RDF: al haberse entrenado sobre declaraciones de subclase, el modelo es un candidato para tareas de clasificación de pares término-hiperónimo en ontologías biomédicas (PR, NCIt, NCBI Taxonomy).
- Reproducibilidad académica: el checkpoint y los datasets publicados permiten replicar los resultados del capítulo de tesis de Miquel Canal Esteve sobre selección eficiente de datos para adaptación semántica.
- Base para clasificadores de ontología en pipelines de ingeniería del conocimiento: el checkpoint afinado derivado se usaría para etiquetar pares de términos con relaciones taxonómicas en la construcción de ontologías.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite explícitamente al checkpoint afinado (`gplsi/Llama-3.2-3B-OntologyLearning-DBpediaArchivo-TDSelect-MatOnto-Top10-e1-ft`) para los resultados de benchmark y el formato de entrada esperado.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: en torno a 6,4 GB solo de pesos (el repo ocupa 6,4 GB), más overhead de activaciones y caché KV; se recomienda un mínimo de 8 GB de VRAM en fp16.
- VRAM estimada en cuantización de 8 bits: aproximadamente 3,5-4 GB de pesos.
- VRAM estimada en cuantización de 4 bits: aproximadamente 2-2,5 GB de pesos, aunque no hay variantes GGUF publicadas en el repo.
- GPU recomendadas: A100, H100 o L40S para entrenamiento y fine-tuning; RTX 4090, RTX 3090 o RTX 4080 para inferencia en fp16.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más en fp16 (RTX 3060 Ti, RTX 4060 Ti 16 GB, RTX 4070, etc.), y en 4 bits en GPUs de 4-6 GB.
- Opciones de despliegue: transformers (`AutoModelForCausalLM`), text-generation-inference (tag `text-generation-inference` y `endpoints_compatible`); no se documentan variantes para llama.cpp, Ollama ni vLLM.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Este checkpoint (Llama-3.2-3B CPT ontologico) | 3.212.749.824 | no disponible (entrenado con ventana de 8.192) | Llama 3.2 Community | Hugging Face (420 descargas) | Especializado en dominio ontologico via CPT |
| meta-llama/Llama-3.2-3B | 3.212.749.824 | 128.000 tokens (según model card de Meta) | Llama 3.2 Community | Hugging Face | Modelo base sin adaptacion ontologica |
| gplsi/Llama-3.2-3B-...-e1-ft | no disponible | no disponible | Llama 3.2 Community | Hugging Face | Clasificador afinado para descubrimiento de taxonomias; reporta benchmarks |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Es un checkpoint intermedio de CPT, no un modelo instruido ni un clasificador listo para producción; para la tarea de descubrimiento de taxonomías debe usarse el checkpoint afinado derivado.
- Sesgos conocidos: no documentados, pero hereda los sesgos del modelo base Llama 3.2 3B y los del corpus DBpedia Archivo.
- Riesgo de alucinación: el modelo es un LM causal sin alineamiento específico documentado; puede generar declaraciones ontológicas plausibles pero incorrectas.
- Limitaciones de contexto: la model card no documenta la longitud de contexto final; la ventana de entrenamiento del CPT fue de 8.192 tokens.
- Limitaciones de idioma: los idiomas soportados no están documentados; el corpus de CPT es mayoritariamente inglés técnico.
- Restricciones de licencia: Llama 3.2 Community License, con las restricciones de uso comercial y de redistribución que impone Meta; debe revisarse el texto completo antes de uso en producción.
- El corpus Top10 está dominado por PR, NCIt y NCBI Taxonomy, por lo que el sesgo de dominio hacia ontologías biomédicas es probable.
- No hay variantes cuantizadas publicadas, lo que limita el despliegue en entornos con restricciones de memoria sin conversión manual.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gplsi/Llama-3.2-3B-OntologyLearning-DBpediaArchivo-TDSelect-MatOnto-Top10-e1
- Checkpoint afinado derivado: https://huggingface.co/gplsi/Llama-3.2-3B-OntologyLearning-DBpediaArchivo-TDSelect-MatOnto-Top10-e1-ft
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B
- Licencia Llama 3.2: https://huggingface.co/meta-llama/Llama-3.2-3B/blob/main/LICENSE.txt
- Dataset MatOnto Full: https://huggingface.co/datasets/gplsi/DBpediaOntoTrain-for-TaxonomyDiscovery-MatOnto-Full
- Dataset MatOnto Top10: https://huggingface.co/datasets/gplsi/DBpediaOntoTrain-for-TaxonomyDiscovery-MatOnto-Top10
- Pipeline de selección OntoSelect4CPT: https://github.com/gplsi/OntoSelect4CPT
- Código de CPT (LMTK, rama deterministic): https://github.com/gplsi/LMTK/tree/deterministic
- DBpedia Archivo: https://www.dbpedia.org/resources/archivo/
