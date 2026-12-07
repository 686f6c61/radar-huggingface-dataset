# gozus19p/JENeSyM

## Resumen

JENeSyM (Joint Embedding Neural Symbolic Model) es un modelo neuro-simbólico desarrollado por el autor gozus19p que representa oraciones exclusivamente a través de embeddings hiperbólicos de conceptos de WordNet anclados en una bola de Poincaré de 128 dimensiones. A diferencia de los modelos de embeddings de oraciones convencionales, no realiza preentrenamiento textual a gran escala: cada oración se reduce a un conjunto de synsets desambiguados y sus relaciones ontológicas, y la similitud entre oraciones se calcula mediante geometría hiperbólica. El modelo acompaña al manuscrito "Does Ontological Pretraining Help Alignment with Human Similarity Judgments? A Falsification-Driven Study of Symbolic Embeddings in Poincaré Space", en revisión para MDPI Machine Learning and Knowledge Extraction.

El repositorio es fundamentalmente un artefacto de reproducibilidad: contiene los checkpoints de las K = 6 semillas de entrenamiento del protocolo multi-semilla, las evaluaciones por semilla, los resultados agregados y los experimentos auxiliares. Todos los resultados principales del artículo se reportan como medias ± IC del 95% sobre las seis semillas, con la ejecución de semilla 42 como referencia en la raíz del repositorio. La tarea declarada es la similitud semántica de oraciones (pipeline sentence-similarity), evaluada sobre SICK-R y STS-B.

El interés del modelo es metodológico y científico más que de producto: plantea una hipótesis falsable sobre si el preentrenamiento ontológico en espacio hiperbólico mejora la alineación con juicios humanos de similitud, e incluye un control de inicialización aleatoria y un estudio de ablación. Su relevancia actual reside en la reproducibilidad multi-semilla y en la exploración de alternativas simbólicas a los embeddings densos convencionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Neuro-simbólica: embeddings hiperbólicos en bola de Poincaré B^128 con c = 1; sin transformer ni preentrenamiento textual |
| Parametros totales | no disponible (el modelo solo aprende embeddings de entidades; el número exacto de parámetros no se declara) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no procesa secuencias de tokens; opera sobre conjuntos de entidades ancladas) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | other (licencia no estándar; consultar términos en el repositorio) |
| Formato de pesos | PyTorch (.pth): pretrained.pth, random-init.pth, post-centroid-pretrained.pth, post-lsa-pretrained.pth, post-centroid-random.pth, post-lsa-random.pth |

## Arquitectura y entrenamiento

JENeSyM es una pipeline neuro-simbólica de varias etapas. Primero, cada oración se etiqueta morfosintácticamente y se lematiza; las palabras de contenido se emparejan con sentidos candidatos de WordNet y un LLM (DeepSeek V4 Flash vía OpenRouter) elige un sentido por palabra en modo zero-shot, con respuestas cacheadas en disco para reproducibilidad determinista. Después, para cada synset desambiguado se lanza una consulta SPARQL que recupera su vecindario en estrella de un salto desde el grafo RDF de WordNet, restringido a una lista blanca de 20 predicados, produciendo un conjunto de aserciones (ABox) por oración.

El preentrenamiento ontológico coloca cada synset, WordSense y forma léxica (unos 465K entidades) como punto en la bola de Poincaré de 128 dimensiones con curvatura c = 1, entrenados con Riemannian Adam sobre un objetivo de cinco términos: subsunción (margin-ranking más hinge radial jerárquico más término de conos de implicación de Ganea et al., 2018), tipado, WordSense-a-Synset, una pérdida de forma léxica ponderada por polisemia y una pérdida genérica de roles basada en la formulación de Nickel y Kiela (2017), ponderada por la inversa de la raíz cuadrada de la frecuencia y que excluye antonimia y marcos verbales. El control de inicialización aleatoria usa embeddings de la misma dimensión muestreados de N(0, (10^-2)^2) sin preentrenamiento.

El postentrenamiento supervisado por similitud parte de los embeddings preentrenados o aleatorios y solo ajusta los embeddings de entidades, con una pérdida de Pearson diferenciable sobre el split de entrenamiento de STS-B y parada temprana sobre el de validación; el modelo no tiene otros parámetros aprendibles. Se comparan dos objetivos de postentrenamiento (centroide y Hungarian/LSA), mientras que en inferencia se usa siempre matching húngaro. El término opcional de regularización ontológica está desactivado en todas las ejecuciones reportadas porque no cambia las métricas convergidas.

## Capacidades

- Representación de similitud semántica de oraciones en inglés mediante agregación de embeddings hiperbólicos de conceptos anclados en WordNet.
- Desambiguación de sentidos de palabras (WSD) zero-shot apoyada en un LLM externo con caché determinista.
- Extracción de aserciones ontológicas desde el grafo RDF de WordNet mediante SPARQL (vecindario de un salto, 20 predicados).
- Agregación de pares de oraciones mediante dos mecanismos: centroides de Fréchet ponderados y matching húngaro (LSA) sobre distancias hiperbólicas por pares.
- Capacidad de evaluación con desglose por solapamiento de entidades entre pares de oraciones.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso en el sentido de los LLM.
- No dispone de modo de razonamiento (thinking), visión ni audio.
- Multilingüismo: solo inglés; no se declaran capacidades en otros idiomas.

## Casos de uso

- Investigación en similitud semántica: reproducción de resultados sobre SICK-R y STS-B con protocolo multi-semilla, útil para estudiar la varianza entre semillas y la robustez de las conclusiones.
- Estudio de representaciones hiperbólicas: análisis de si el preentrenamiento ontológico en la bola de Poincaré mejora la alineación con juicios humanos frente a inicialización aleatoria, gracias al control incluido en el repositorio.
- Evaluación de desambiguación de sentidos: uso de la pipeline de WSD con caché para comparar estrategias de anclaje léxico en tareas de similitud.
- Análisis de solapamiento de entidades: el artefacto overlap_eval.parquet permite estudiar cómo el solapamiento léxico entre pares afecta a las predicciones, útil para diagnosticar sesgos en métricas de similitud.
- Docencia y formación en IA neuro-simbólica: el repositorio completo con checkpoints, configuración y checksums sirve como material reproducible para cursos sobre embeddings hiperbólicos y ontologías.
- Validación de pipelines SPARQL sobre WordNet: la etapa de extracción de ABox puede reutilizarse para construir conjuntos de aserciones ontológicas en otros experimentos de procesamiento de lenguaje natural simbólico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona evaluaciones sobre SICK-R y STS-B con métricas de correlación de Pearson y Spearman, medias ± IC del 95% sobre seis semillas, pero los valores numéricos concretos no se incluyen en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 9.3 GB e incluye los checkpoints de seis semillas más artefactos de evaluación, pero no se declara el tamaño de cada checkpoint individual.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no disponible; al tratarse de embeddings de 128 dimensiones sobre unas 465K entidades, el cómputo de inferencia es ligero, pero no se confirma en la documentación.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI; los pesos están en formato PyTorch (.pth) y requieren la pipeline propia del autor (anclaje, WSD, SPARQL y agregación hiperbólica).
- Latencia y throughput: no disponibles; dependen en gran medida de la llamada al LLM externo para WSD, aunque las respuestas se cachean en disco.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparaciones con otros modelos neuro-simbólicos, embeddings de oraciones o alternativas hiperbólicas, ni datos de rendimiento que permitan establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Solo admite inglés; no se declaran capacidades multilingües.
- Depende de un LLM externo (DeepSeek V4 Flash vía OpenRouter) para la desambiguación de sentidos, lo que introduce dependencia de un servicio de terceros y posibles cambios de comportamiento si el servicio varía.
- La cobertura semántica está limitada a WordNet y a la lista blanca de 20 predicados; conceptos fuera de la ontología no se representan.
- Riesgo de propagación de ruido en la WSD hacia las etapas posteriores, estudiado en el artículo pero no eliminado.
- No es un modelo generativo: no produce texto, código ni respuestas; solo puntúa similitud entre oraciones.
- Licencia "other": es necesario revisar los términos concretos antes de cualquier uso comercial.
- El repositorio está orientado a reproducibilidad científica; no se documentan garantías de soporte, mantenimiento ni estabilidad de API.
- Los resultados reportados son medias sobre seis semillas con intervalos de confianza, lo que implica variabilidad entre ejecuciones que debe tenerse en cuenta al interpretar métricas puntuales.

## Enlaces

- Hugging Face: https://huggingface.co/gozus19p/JENeSyM
- Manuscrito asociado: make-4700893, MDPI Machine Learning and Knowledge Extraction (en revisión; sin URL directa en la información disponible)
- Referencia Ganea et al., 2018 (término de conos de implicación): no disponible en la información proporcionada
- Referencia Nickel y Kiela, 2017 (pérdida de roles): no disponible en la información proporcionada
- Dataset SICK-R: https://huggingface.co/datasets/mteb/sickr-sts
- Dataset STS-B: https://huggingface.co/datasets/sentence-transformers/stsb
