# JonusNattapong/thai-embed-wiki-w100

## Resumen

Thai Wikipedia word embeddings (thai-embed-rs, dim 100) es un conjunto de vectores de palabras estáticos para tailandés, entrenado con arquitectura skip-gram con negative sampling y subwords al estilo fastText. Lo desarrolla JonusNattapong y se distribuye bajo licencia CC BY-SA 4.0. El modelo se ha entrenado íntegramente con thai-embed-rs, una implementación en Rust puro, sobre el volcado de Wikipedia en tailandés del 1 de noviembre de 2023 (864.000 líneas, aproximadamente 32 millones de tokens) segmentado con el tokenizador thai-nlp-segmenter-pud.

El modelo resuelve el problema de disponer de representaciones léxicas ligeras y reproducibles para tailandés, un idioma con segmentación no trivial y recursos limitados. Al no ser un transformer generativo, su función es proporcionar embeddings de palabras y similitud semántica para tareas de NLP downstream (NER, clasificación, clustering), no generar texto. El repositorio incluye además clusters esféricos de k-means sobre las 50.000 palabras más frecuentes con k = 64, 256 y 1024, que según el autor elevan el F1 de entidad en NER de tailandés del 82,4% al 83,0-83,4%.

Es relevante por su enfoque de ingeniería: entrenamiento en Rust puro, en un solo núcleo y en 17 minutos, con un artefacto de 200 MB y dimensión 100. No hay resultados de benchmarks intrínsecos publicados para tailandés, lo que limita su evaluación objetiva más allá de la mejora reportada en NER.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Skip-gram con negative sampling y subwords (fastText) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (embeddings estáticos de palabra) |
| Tipos de cuantización | no disponible (formato propio `.temb`; no se documentan cuantizaciones) |
| Idiomas soportados | tailandés (th) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | `.temb` (formato propio de thai-embed-rs); clusters en TSV |
| Dimensión del embedding | 100 |
| Tamaño del artefacto | 200 MB (repo total 0,2 GB) |
| Vocabulario | 50.000 palabras más frecuentes clusterizadas; vocabulario completo no disponible |
| Corpus de entrenamiento | Wikipedia tailandesa, volcado 2023-11-01, 864k líneas, ~32M tokens |
| Épocas | 5 |
| Tiempo de entrenamiento | 17 minutos en un núcleo |

## Arquitectura y entrenamiento

El modelo emplea skip-gram con negative sampling y representaciones de subwords, el esquema clásico de fastText, implementado en thai-embed-rs (Rust puro). La inclusión de subwords permite obtener vectores para palabras fuera del vocabulario, algo especialmente útil en tailandés por la productividad morfológica y las variantes ortográficas. La dimensión es 100 y el entrenamiento se realizó durante 5 épocas sobre el volcado de Wikipedia tailandesa del 1 de noviembre de 2023 (864.000 líneas, aproximadamente 32 millones de tokens), previamente segmentado con thai-nlp-segmenter-pud.

No se documenta el uso de RLHF, DPO ni ajuste fino supervisado; se trata de un entrenamiento no supervisado sobre texto. Como artefacto adicional, el autor publica clusters-top50k.tsv, resultado de aplicar k-means esférico a las 50.000 palabras más frecuentes con k = 64, 256 y 1024, en formato `word<TAB>id<TAB>id<TAB>id`. Según la model card, estos clusters mejoran el NER de tailandés de 82,4% a 83,0-83,4% de F1 de entidad. No se especifican hiperparámetros adicionales (tamaño de ventana, tasa de aprendizaje, número de negativos).

## Capacidades

- Generación de embeddings de palabras estáticos de dimensión 100 para tailandés.
- Cálculo de similitud semántica entre palabras y entre frases (comando `sim`).
- Búsqueda de vecinos más cercanos para una palabra dada (comando `similar`).
- Representación de palabras fuera del vocabulario mediante subwords.
- Clustering léxico precalculado de las 50.000 palabras más frecuentes (k = 64, 256, 1024).
- No soporta generación de texto, razonamiento, código, matemáticas, visión, audio, tool calling ni agentes; no es un modelo generativo.
- Capacidad multilingüe: no; solo tailandés.

## Casos de uso

- Reconocimiento de entidades nombradas (NER) en tailandés: usar los embeddings y, sobre todo, los clusters-top50k como features adicionales en un modelo de NER; el autor reporta una mejora de 82,4% a 83,0-83,4% de F1 de entidad.
- Búsqueda semántica léxica en corpus tailandeses: calcular similitud entre consultas y documentos a nivel de palabra o frase con el comando `sim`, útil para motores de búsqueda ligeros sin GPU.
- Expansión de consultas y sinónimos: obtener los vecinos más cercanos de un término (`similar`) para enriquecer consultas en sistemas de recuperación de información en tailandés.
- Clasificación de texto y análisis de sentimiento: emplear el promedio de embeddings de las palabras de un documento como representación de entrada para clasificadores lineales o SVM.
- Agrupamiento y exploración de vocabulario: usar los clusters precalculados para organizar vocabulario, detectar temas o construir taxonomías léxicas en corpus tailandeses.
- Preprocesamiento para pipelines de NLP: generar features léxicas para modelos downstream (etiquetado POS, chunking) en entornos con recursos computacionales limitados, dado el reducido tamaño del artefacto (200 MB) y su entrenamiento en un solo núcleo.
- Detección de variantes ortográficas y compuestos: aprovechar los subwords para identificar palabras relacionadas por ortografía o composición, aunque el autor advierte que los vecinos de palabras frecuentes a menudo incluyen variantes y compuestos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no hay puntuación en benchmarks intrínsecos de tailandés todavía. El único dato reportado es la mejora en NER: de 82,4% a 83,0-83,4% de F1 de entidad al añadir los clusters.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo es de embeddings estáticos y se ejecuta en CPU.
- GPU recomendadas: no necesarias; el modelo cabe en memoria RAM convencional (artefacto de 200 MB).
- Cabe en GPU consumer: sí, aunque no es necesario; puede residir en cualquier GPU con más de 1 GB de VRAM si se desea.
- Opciones de despliegue: la herramienta thai-embed-rs (comandos `similar` y `sim`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo generativo.
- Latencia y throughput estimados: no disponibles; el entrenamiento se completó en 17 minutos en un solo núcleo, lo que sugiere una inferencia muy ligera, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Tipo | Dimensión | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| thai-embed-wiki-w100 | Skip-gram + subwords (fastText) | 100 | tailandés | CC BY-SA 4.0 | Hugging Face |
| fastText Wikipedia vectors (oficial) | Skip-gram + subwords | 300 (típico) | multilingüe | CC BY-SA 3.0 (según corpus) | fastText.cc |
| Thai2Vec / embeddings tailandeses comunitarios | Word2Vec / fastText | variable | tailandés | variable | Hugging Face |

No se dispone de datos de rendimiento comparativo en la información proporcionada; la comparativa se limita a características estructurales. No se han identificado alternativas específicas con benchmarks publicados en esta búsqueda.

## Limitaciones y advertencias

- No hay puntuación en benchmarks intrínsecos de tailandés; la evaluación objetiva es limitada.
- Los vecinos más cercanos de palabras frecuentes suelen incluir variantes ortográficas y compuestos que comparten subwords, lo que puede introducir ruido semántico.
- Al ser embeddings estáticos, no capturan polisemia contextual ni dependencias de largo alcance; no sustituyen a un modelo contextual.
- Entrenado únicamente sobre Wikipedia tailandesa (2023-11-01), lo que sesga el vocabulario hacia registro enciclopédico y puede infrarepresentar lenguaje coloquial, jerga o dominios especializados.
- Licencia CC BY-SA 4.0: permite uso comercial con atribución y compartir igual; los derivados deben distribuirse bajo la misma licencia, lo que puede condicionar productos propietarios.
- El corpus de entrenamiento es Wikipedia (CC BY-SA), lo que refuerza las obligaciones de atribución y compartir igual.
- Formato propietario `.temb` y herramienta específica (thai-embed-rs); la interoperabilidad con otros frameworks no está documentada.
- Sin soporte multilingüe; solo tailandés.
- Riesgo de alucinación: no aplica directamente al no ser generativo, pero los clusters y vecinos pueden inducir asociaciones incorrectas si se usan sin validación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JonusNattapong/thai-embed-wiki-w100
- Repositorio thai-embed-rs: https://github.com/dek1billiontoken/thai-embed-rs
- Tokenizador thai-nlp-segmenter-pud: https://huggingface.co/JonusNattapong/thai-nlp-segmenter-pud
