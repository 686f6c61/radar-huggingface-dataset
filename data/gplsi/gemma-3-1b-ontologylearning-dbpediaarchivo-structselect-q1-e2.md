# gplsi/Gemma-3-1B-OntologyLearning-DBpediaArchivo-StructSelect-Q1-e2

## Resumen

Gemma-3-1B-DBpediaArchivo-StructSelect-Q1-e2 es un modelo de lenguaje causal derivado de google/gemma-3-1b-pt mediante aprendizaje continuo (continual pretraining, CPT) sobre un subconjunto estructuralmente seleccionado de ontologías DBpedia Archivo, denominado Q1. Lo desarrolla el grupo GPLSI de la Universidad de Alicante (Miquel Canal Esteve y colaboradores) y su propósito concreto es la generación ontología-a-ontología: el modelo recibe un fragmento RDF/OWL serializado en Turtle y lo continúa con nuevas tripletas coherentes.

El modelo no es un asistente conversacional ni un modelo de propósito general adaptado; es un checkpoint de investigación especializado en la tarea de completar ontologías. Su relevancia radica en que demuestra que una selección de datos guiada por criterios estructurales (subclases medias por clase, relaciones no taxonómicas y densidad de propiedades) permite reducir drásticamente la tasa de error en la generación de tripletas con un presupuesto de entrenamiento muy contenido: 29,50 horas de GPU en A100 de 40 GB y unos 389 millones de tokens.

Con 999.885.952 parámetros reales (aproximadamente 1B), hereda del modelo base la arquitectura transformer de Gemma 3 y su tokenizador. Está pensado para investigación en ingeniería ontológica asistida y edición de ontologías, no para despliegues de chat generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only causal (gemma3_text), derivada de google/gemma-3-1b-pt |
| Parametros totales | 999.885.952 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo contiene pesos en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible (entrenado sobre texto Turtle, mayoritariamente etiquetas y URIs en inglés) |
| Licencia | Gemma Terms of Use |
| Formato de pesos | safetensors (repo de 2,0 GB) |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-3-1b-pt, un transformer decoder-only causal de aproximadamente 1B parámetros, y se adapta mediante dos épocas de continual pretraining con objetivo de modelado de lenguaje causal (predicción del siguiente token) sobre texto Turtle, usando el tokenizador original del modelo base. No se documenta en la información disponible el uso de RLHF, DPO ni ajuste por instrucciones; el resultado es un modelo de continuación de secuencias, no un modelo alineado para diálogo.

El corpus de entrenamiento, Q1, procede del snapshot de DBpedia Archivo del 15 de julio de 2025. La selección se realiza con una puntuación que suma tres medidas normalizadas min-max: media de subclases por clase, media de relaciones no taxonómicas por clase y densidad de propiedades. Las ontologías se añaden en orden de puntuación hasta alcanzar el 25 % del presupuesto de tokens; al incluir la última ontología completa, el conjunto final queda en 37 ontologías y unos 389 millones de tokens, aproximadamente el 31 % del corpus completo. El coste de entrenamiento reportado es de 29,50 horas de GPU en NVIDIA A100 de 40 GB.

## Capacidades

- Generación de tripletas RDF/OWL: continúa un prefijo Turtle con nuevas declaraciones (clases, subclases, propiedades, relaciones no taxonómicas).
- Aprendizaje de estructura ontológica: modela jerarquías de clases y densidad de propiedades, no solo sintaxis.
- Generación de vocabulario controlado: la evaluación reporta una tasa de error de vocabulario del 0,0 % tras el CPT.
- Reducción de repetición de tripletas y de texto: la repetición de tripletas baja del 35,9 % al 4,8 % y la de texto del 3,6 % al 2,0 %.
- Continuación de secuencias largas de Turtle dentro de la ventana de contexto del modelo base (longitud exacta no documentada en la información disponible).
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito.
- Capacidad multilingüe no documentada; el dominio de entrenamiento es terminología ontológica, mayoritariamente en inglés.

## Casos de uso

- Completado de ontologías en ingeniería del conocimiento: dado un fragmento Turtle con clases y una jerarquía parcial, el modelo propone subclases y relaciones adicionales que el ingeniero revisa antes de incorporarlas al repositorio. Es adecuado porque su entrenamiento está alineado exactamente con esa tarea de continuación.
- Asistencia a la edición de ontologías en Protégé u otras herramientas: se integra como generador de sugerencias que el usuario valida, reduciendo el coste de redactar manualmente tripletas repetitivas.
- Enriquecimiento de vocabularios controlados: a partir de un esquema base (por ejemplo, un vocabulario agroalimentario o medioambiental), el modelo genera candidatos de propiedades y relaciones no taxonómicas para su revisión.
- Investigación en selección de datos para LLM: sirve como checkpoint de referencia para reproducir y comparar estrategias de selección de corpus ontológico (Q1 frente al corpus completo), dado que el paper documenta la metodología y las métricas.
- Generación de datos sintéticos ontológicos para entrenamiento posterior: las continuaciones, tras filtrado y validación con un razonador OWL, pueden alimentar pipelines de aumento de datos.
- Docencia y experimentación académica: con 1B parámetros y un repo de 2 GB, es viable en entornos universitarios con una sola GPU para estudiar el efecto del CPT en dominios estructurados.
- Pruebas de consistencia semántica: el modelo puede generar continuaciones que se pasen por un razonador para detectar contradicciones, dado que la evaluación reporta una tasa de contradicción semántica del 0,9 %.

## Benchmarks y rendimiento

La model card reporta una evaluación con 12 prefijos Turtle de las ontologías AGRO, EDAM, MDS y SWEET, con seis continuaciones muestreadas por prefijo y 72 continuaciones por configuración, con tasas de error evaluadas manualmente.

| Modelo | Sintaxis | Repetición de tripletas | Repetición de texto | Redundancia | Ambigüedad | Contradicción semántica | Vocabulario | Tasa media de error |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Modelo base original | 1,4 % | 35,9 % | 3,6 % | 3,6 % | 0,9 % | 0,6 % | 0,1 % | 6,6 % |
| Q1 tras dos épocas | 2,8 % | 4,8 % | 2,0 % | 0,5 % | 2,3 % | 0,9 % | 0,0 % | **1,9 %** |

No se han publicado en la información disponible resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros).

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 2 GB para los pesos (1B parámetros) más overhead de activaciones y caché KV; en la práctica, unos 3-4 GB.
- En cuantización de 8 bits: aproximadamente 1 GB de pesos; en 4 bits, en torno a 0,5-0,6 GB. No se documentan checkpoints cuantizados oficiales.
- GPU recomendadas: NVIDIA A100 40 GB fue la usada para el entrenamiento; para inferencia basta una GPU consumer moderna (RTX 3060 12 GB, RTX 4060, RTX 4090) o incluso CPU con suficiente RAM.
- Cabe holgadamente en cualquier GPU consumer con 6 GB o más de VRAM.
- Opciones de despliegue: transformers (documentado en la model card), text-generation-inference (el repo incluye la etiqueta text-generation-inference y endpoints_compatible), y en principio llama.cpp/Ollama si se convierte a GGUF, aunque no se proporcionan pesos GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-3-1B-DBpediaArchivo-StructSelect-Q1-e2 | ~1B | no disponible | Generación de tripletas RDF/OWL | Gemma Terms of Use | Hugging Face (gplsi) |
| google/gemma-3-1b-pt | ~1B | no disponible | Modelo base de propósito general | Gemma Terms of Use | Hugging Face (google) |
| Modelos LLM para ontologías de propósito general | variable | variable | Generación de texto general, sin CPT ontológico | variable | variable |

La comparación directa más relevante es con el modelo base original, que obtiene una tasa media de error del 6,6 % frente al 1,9 % del checkpoint adaptado. No se dispone en la información proporcionada de otros checkpoints especializados comparables con métricas publicadas equivalentes.

## Limitaciones y advertencias

- Modelo de investigación: no está ajustado por instrucciones ni alineado para diálogo; no debe usarse como asistente conversacional.
- Riesgo de alucinación estructural: aunque la tasa de contradicción semántica es baja (0,9 %), el modelo puede generar tripletas sintácticamente válidas pero semánticamente incorrectas; se recomienda validar con un razonador OWL.
- La tasa de error de sintaxis aumenta del 1,4 % al 2,8 % tras el CPT, por lo que las continuaciones deben parsearse antes de su uso.
- La tasa de ambigüedad sube del 0,9 % al 2,3 %, lo que puede producir declaraciones poco precisas.
- Idiomas soportados no documentados; el dominio de entrenamiento es terminología ontológica, mayoritariamente en inglés.
- Longitud de contexto no documentada; secuencias Turtle muy largas pueden exceder la ventana efectiva.
- Licencia Gemma Terms of Use: impone restricciones de uso comercial y obligaciones de atribución; conviene revisar los términos antes de cualquier despliegue en producción.
- Corpus de entrenamiento limitado a 37 ontologías de DBpedia Archivo; la cobertura de dominios es acotada y puede no generalizar a ontologías muy alejadas de ese conjunto.
- No se documentan evaluaciones de sesgo; al ser un modelo de dominio técnico, el riesgo de sesgo social es bajo pero no evaluado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gplsi/Gemma-3-1B-OntologyLearning-DBpediaArchivo-StructSelect-Q1-e2
- Modelo base: https://huggingface.co/google/gemma-3-1b-pt
- Dataset de entrenamiento: https://huggingface.co/datasets/gplsi/DBpediaOntoTrain
- Repositorio de preparación de datos y evaluación: https://github.com/gplsi/LLM4Onto
- Artículo: Canal-Esteve et al. (2026), "Quality over Quantity: Ontology Dataset Selection for Efficient Triple Generation in LLMs", Procesamiento del Lenguaje Natural, vol. 77, pp. 275-288: http://journal.sepln.org/sepln/ojs/ojs/index.php/pln/article/viewFile/6890/4226
- DBpedia Archivo: https://www.dbpedia.org/resources/archivo/
- Términos de uso de Gemma: https://ai.google.dev/gemma/terms
