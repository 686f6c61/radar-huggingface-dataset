# gplsi/Llama-3.2-1B-OntlogyLearning-DBpediaArchivo-StructSelect-Q1-e1

## Resumen

Llama-3.2-1B-OntlogyLearning-DBpediaArchivo-StructSelect-Q1-e1 es un ajuste por preentrenamiento continuado (continual pretraining, CPT) del modelo base meta-llama/Llama-3.2-1B, desarrollado por el grupo GPLSI de la Universidad de Alicante. El modelo está especializado en la generación de ontologías: recibe un fragmento RDF/OWL serializado en Turtle y lo continúa generando nuevas tripletas (clases, subclases, propiedades y relaciones no taxonómicas) coherentes con el prefijo dado.

La adaptación se realizó sobre Q1, un subconjunto de DBpedia Archivo seleccionado por criterios estructurales (media de subclases por clase, media de relaciones no taxonómicas por clase y densidad de propiedades), que comprende 37 ontologías y unos 389 millones de tokens, aproximadamente el 31% del corpus completo. El modelo se presentó y evaluó en el artículo "Quality over Quantity: Ontology Dataset Selection for Efficient Triple Generation in LLMs" (Canal-Esteve et al., 2026).

Con 1.235.814.400 parámetros y un tamaño de repositorio de 2,5 GB, es un modelo pequeño pensado para investigación en ingeniería ontológica y generación de tripletas, no para uso conversacional general. Su relevancia radica en que demuestra que una selección estructural cuidadosa del corpus de entrenamiento reduce drásticamente los errores de generación de tripletas frente al modelo base, con un coste de cómputo muy contenido (11,15 horas de GPU A100 40 GB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal decoder-only (derivada de Llama 3.2 1B) |
| Parametros totales | 1.235.814.400 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (repo con pesos safetensors en el formato original) |
| Idiomas soportados | no disponible (el entrenamiento es sobre texto Turtle, no lenguaje natural) |
| Licencia | Llama 3.2 Community License |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura transformer causal decoder-only de Llama 3.2 1B y se adapta mediante una época de preentrenamiento continuado con objetivo de modelado de lenguaje causal sobre texto Turtle, usando el tokenizador propio del modelo base. No se aplicaron técnicas de RLHF ni DPO; el ajuste es puramente de continuación de preentrenamiento sobre el dominio ontológico.

El corpus Q1 se extrajo del snapshot de DBpedia Archivo del 15 de julio de 2025. La puntuación de selección suma tres medidas normalizadas min-max: media de subclases por clase, media de relaciones no taxonómicas por clase y densidad de propiedades. Las ontologías se añadieron en orden de puntuación hasta alcanzar el 25% del presupuesto de tokens; al incluir la última ontología completa se obtuvieron 37 ontologías y unos 389 millones de tokens (aproximadamente el 31% del corpus completo). El entrenamiento consumió 11,15 horas de GPU en NVIDIA A100 de 40 GB.

## Capacidades

- Generación de tripletas RDF/OWL: dado un prefijo Turtle, el modelo continúa la ontología con nuevas declaraciones coherentes con las clases y propiedades ya definidas.
- Generación de jerarquías de clases mediante `rdfs:subClassOf` y relaciones no taxonómicas entre clases.
- Declaración de propiedades con dominios y rangos dentro del vocabulario de la ontología de entrada.
- Continuación de vocabularios controlados: el modelo aprende la terminología y el estilo de serialización de las ontologías de DBpedia Archivo.
- No soporta tool calling ni function calling de forma nativa.
- No está orientado a razonamiento multi-paso, agentes ni conversación general.
- Capacidades multilingües: no documentadas; el dominio de entrenamiento es Turtle, no lenguaje natural.
- No dispone de modo de razonamiento explícito, visión ni audio.

## Casos de uso

- Ingeniería ontológica asistida: un ingeniero proporciona el esqueleto de una ontología en Turtle y el modelo propone subclases y propiedades adicionales que después se revisan manualmente antes de incorporarlas al repositorio.
- Enriquecimiento de ontologías existentes: dado un fragmento de una ontología de dominio (por ejemplo, agroalimentación o medioambiente), el modelo genera tripletas candidatas para ampliar la cobertura taxonómica y relacional.
- Generación de borradores para revisión experta: el modelo produce continuaciones de bajo coste que un ontólogo valida, reduciendo el tiempo de redacción inicial de vocabularios OWL.
- Investigación en generación de tripletas: sirve como checkpoint de referencia para estudiar el efecto de la selección de datos en la calidad de la generación, con métricas reproducibles de tasa de error.
- Alineación con vocabularios estándar: al haberse entrenado sobre ontologías de DBpedia Archivo, puede generar declaraciones compatibles con convenciones habituales de OWL y RDFS.
- Prototipado rápido de vocabularios en proyectos de datos abiertos: permite obtener un primer borrador de ontología para un dominio nuevo que luego se depura con herramientas de validación como OOPS o ROBOT.

## Benchmarks y rendimiento

La evaluación del autor emplea 12 prefijos Turtle de las ontologías AGRO, EDAM, MDS y SWEET, con seis continuaciones muestreadas por prefijo (72 continuaciones por configuración) y tasas de error evaluadas manualmente en siete categorías. La última columna es la media aritmética de las siete tasas.

| Modelo | Sintaxis | Repetición de tripletas | Repetición de texto | Redundancia | Ambigüedad | Contradicción semántica | Vocabulario | Tasa de error media |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Modelo base original | 3,0% | 30,7% | 9,4% | 2,1% | 0,7% | 0,0% | 0,0% | 6,6% |
| Q1 tras una época | 0,6% | 4,4% | 2,0% | 1,3% | 0,7% | 0,6% | 1,8% | **1,7%** |

## Requisitos de hardware

- VRAM estimada para inferencia: en fp16, en torno a 2,5 GB de pesos más memoria de activaciones y caché KV; en cuantización de 8 bits, aproximadamente 1,3 GB; en 4 bits, alrededor de 0,7 GB.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para fp16; NVIDIA A100 40 GB fue la utilizada en el entrenamiento.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4070 o superiores, e incluso en configuraciones de 4-8 GB con cuantización.
- Opciones de despliegue: transformers (referencia del autor), text-generation-inference (etiqueta `endpoints_compatible`), vLLM, llama.cpp y Ollama si se convierten los pesos a GGUF.
- Latencia y throughput: no disponibles en la información proporcionada; el coste de entrenamiento fue de 11,15 horas en A100 40 GB.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.2-1B-OntlogyLearning-DBpediaArchivo-StructSelect-Q1-e1 | 1.235.814.400 | no disponible | Generación de ontologías en Turtle | Llama 3.2 Community License | Hugging Face (gplsi) |
| meta-llama/Llama-3.2-1B (base) | 1.235.814.400 | 128K tokens (según model card del base) | Propósito general | Llama 3.2 Community License | Hugging Face (meta-llama) |
| Modelos de generación de ontologías de propósito general | no disponible | no disponible | No disponible | no disponible | no disponible |

La comparación directa con el modelo base es la más significativa: sobre el mismo esqueleto arquitectónico, el ajuste Q1 reduce la tasa de error media de 6,6% a 1,7% y la repetición de tripletas de 30,7% a 4,4%. No se dispone de otros checkpoints comparables de generación de ontologías en la información proporcionada.

## Limitaciones y advertencias

- Es un modelo de investigación especializado en Turtle; no es un asistente conversacional y su rendimiento fuera del dominio ontológico no está evaluado.
- Riesgo de alucinación semántica: aunque la contradicción semántica medida es baja (0,6%), las tripletas generadas pueden ser incorrectas y deben revisarse antes de incorporarlas a una ontología en producción.
- La tasa de error de vocabulario (1,8%) indica que el modelo puede introducir términos no presentes en el vocabulario de la ontología de entrada.
- El modelo se entrenó sobre ontologías de DBpedia Archivo, por lo que puede reproducir sesgos de cobertura y estilo de ese corpus (predominio de ciertos dominios y convenciones de serialización).
- Idiomas soportados no documentados; el modelo no está pensado para generación de texto en lenguaje natural multilingüe.
- Longitud de contexto no documentada en la model card; conviene verificar el límite práctico antes de usarlo con prefijos Turtle largos.
- Licencia Llama 3.2 Community License: impone restricciones de uso comercial y obligaciones de atribución ("Built with Llama"); es necesario revisar los términos antes de un despliegue comercial.
- El modelo se distribuye sin garantías y su uso en pipelines automáticos de edición de ontologías requiere validación con herramientas de razonamiento OWL.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gplsi/Llama-3.2-1B-OntlogyLearning-DBpediaArchivo-StructSelect-Q1-e1
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-1B
- Dataset de entrenamiento: https://huggingface.co/datasets/gplsi/DBpediaOntoTrain
- Repositorio de preparación de datos y evaluación: https://github.com/gplsi/LLM4Onto
- Artículo: http://journal.sepln.org/sepln/ojs/ojs/index.php/pln/article/viewFile/6890/4226
- DBpedia Archivo: https://www.dbpedia.org/resources/archivo/
- Licencia Llama 3.2: https://huggingface.co/meta-llama/Llama-3.2-1B/blob/main/LICENSE.txt
