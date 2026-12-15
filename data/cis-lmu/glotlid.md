# cis-lmu/glotlid

## Resumen

GlotLID es un modelo de identificación de idiomas basado en fastText, desarrollado por el grupo CIS de la Universidad Ludwig Maximilian de Múnich (LMU). Su propósito es clasificar texto en más de 2.000 etiquetas de idioma (códigos ISO 639-3 y variantes), cubriendo tanto idiomas mayoritarios como lenguas de bajos recursos que habitualmente quedan fuera de los clasificadores convencionales.

El modelo se distribuye como un clasificador fastText entrenado sobre un corpus masivo y diverso (GlotLID-Corpus), con un tamaño de repositorio de 10,2 GB que refleja la amplitud de su vocabulario y cobertura lingüística. No es un modelo generativo ni un transformer: es un clasificador lineal con representaciones de n-gramas de caracteres, lo que le permite inferencia muy rápida en CPU y despliegue ligero en producción.

Su relevancia actual radica en que ofrece cobertura lingüística extrema (más de 2.000 idiomas) con una licencia permisiva (Apache 2.0 con avisos adicionales), lo que lo convierte en una pieza útil para pipelines de filtrado de datos multilingües, curación de corpus y preprocesamiento en proyectos de NLP a gran escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | fastText (clasificador lineal con n-gramas de caracteres) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (clasificador a nivel de documento/línea) |
| Tipos de cuantizacion | no aplica (modelo fastText en formato binario) |
| Idiomas soportados | más de 2.000 etiquetas de idioma (códigos ISO 639-3 y variantes) |
| Licencia | apache-2.0-plus-notices (Apache 2.0 con avisos adicionales) |
| Formato de pesos | fastText (binario `.bin` y `.ftz`) |

## Arquitectura y entrenamiento

GlotLID emplea la arquitectura de clasificación de texto de fastText: un modelo lineal (bolsa de n-gramas de caracteres y palabras) entrenado con descenso de gradiente estocástico sobre pares (texto, etiqueta de idioma). Esta arquitectura, aunque sencilla, es especialmente adecuada para clasificación de idiomas porque los n-gramas de caracteres capturan patrones ortográficos y morfológicos que distinguen lenguas incluso con textos cortos.

El entrenamiento se realizó sobre el corpus GlotLID-Corpus, un conjunto de datos multilingüe construido específicamente para cubrir un número muy elevado de idiomas, incluyendo lenguas de bajos recursos. No se dispone en la información proporcionada de detalles sobre el número exacto de tokens, la composición del dataset ni si se aplicaron técnicas de ajuste fino como RLHF o DPO (no aplicables a este tipo de clasificador). El modelo se publica junto con los datasets GlotSparse, GlotStoryBook y glotlid-corpus, y está respaldado por el paper arXiv:2310.16248.

## Capacidades

- Identificación de idioma a nivel de documento o fragmento de texto, con más de 2.000 etiquetas posibles.
- Cobertura de lenguas de bajos recursos y variedades regionales poco representadas en clasificadores comerciales.
- Clasificación multilingüe con salida de probabilidades por etiqueta (top-k).
- Inferencia muy rápida en CPU gracias a la naturaleza lineal de fastText.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (no es un modelo generativo).
- No tiene capacidades de visión, audio ni generación de texto.
- No dispone de modo "thinking" ni etiquetas think.

## Casos de uso

- Filtrado de corpus multilingües: en pipelines de curación de datos para entrenamiento de LLM, GlotLID permite etiquetar y filtrar documentos por idioma con cobertura de más de 2.000 lenguas, algo crítico cuando se trabaja con web crawls masivos donde los clasificadores habituales fallan en lenguas minoritarias.
- Enrutamiento de consultas por idioma: en sistemas de atención al cliente o motores de búsqueda multilingües, el modelo puede clasificar la consulta entrante y dirigirla al modelo o índice adecuado, con latencia mínima en CPU.
- Análisis de datos sociales y encuestas: para clasificar millones de publicaciones o respuestas abiertas por idioma antes de aplicar análisis de sentimiento o topic modeling, aprovechando su throughput en CPU.
- Detección de idioma en pipelines de traducción automática: preprocesamiento que decide qué motor de traducción usar o si el texto requiere normalización previa, gracias a su cobertura de variantes dialectales.
- Auditoría de datasets de investigación: verificar la composición lingüística real de un corpus antes de publicarlo o entrenar modelos, identificando sesgos de cobertura.
- Sistemas de moderación de contenido: clasificación rápida de idioma para aplicar reglas específicas por lengua (por ejemplo, filtros legales o políticas regionales) en plataformas con usuarios diversos.
- Indexación y búsqueda multilingüe: etiquetado automático de documentos para construir índices separados por idioma en motores de búsqueda o sistemas de recuperación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el sentido habitual; el modelo fastText se ejecuta en CPU con huella de memoria moderada (el repositorio completo ocupa 10,2 GB, pero la inferencia carga solo los ficheros del modelo).
- GPU recomendadas: no requiere GPU; funciona en CPU. Puede ejecutarse en cualquier máquina con suficiente RAM para cargar el modelo.
- Cabe en consumer GPU: sí, aunque no es necesario; también cabe en equipos sin GPU.
- Opciones de despliegue: fastText (bindings de Python/C++), contenedores Docker con fastText, integración en pipelines de Python (por ejemplo, con la librería `fasttext`), y servicios de inferencia propios en CPU.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por la naturaleza de fastText, se espera un throughput alto en CPU, pero no se aportan cifras concretas.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|
| GlotLID (cis-lmu) | fastText | más de 2.000 | Apache 2.0 con avisos | Hugging Face |
| fastText lid.176 (Facebook) | fastText | 176 | CC BY-SA | fastText oficial |
| CLD3 (Google) | Red neuronal ligera | ~160 | Apache 2.0 | GitHub |
| langid.py | Naive Bayes | 97 | BSD | PyPI |

GlotLID destaca por su cobertura lingüística muy superior (más de 2.000 etiquetas frente a las ~176 de fastText lid.176 o las ~160 de CLD3), a costa de un repositorio mucho mayor (10,2 GB) y una licencia con avisos adicionales. Para tareas con lenguas mayoritarias, fastText lid.176 o CLD3 pueden ser suficientes y más ligeros; para cobertura de lenguas de bajos recursos, GlotLID es la opción más completa de las comparadas.

## Limitaciones y advertencias

- Sesgos conocidos: el rendimiento puede degradarse en lenguas con pocos datos de entrenamiento o en variedades dialectales poco representadas; la clasificación de textos muy cortos (una o dos palabras) es inherentemente ambigua.
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí existe riesgo de clasificación errónea en textos mixtos o con cambio de código (code-switching).
- Limitaciones de contexto o idioma: el modelo clasifica fragmentos o documentos, no mantiene contexto conversacional; no distingue matices pragmáticos ni intención.
- Restricciones de licencia: la licencia es Apache 2.0 con avisos adicionales (`apache-2.0-plus-notices`); es necesario revisar el fichero LICENSE del repositorio para conocer las obligaciones concretas antes de uso comercial.
- Caveats para producción: el repositorio es grande (10,2 GB), lo que puede complicar el despliegue en entornos con almacenamiento limitado; conviene verificar la versión del modelo y los ficheros necesarios para inferencia.

## Enlaces

- Hugging Face: https://huggingface.co/cis-lmu/glotlid
- Paper: https://arxiv.org/abs/2310.16248
- Dataset GlotSparse: https://huggingface.co/datasets/cis-lmu/GlotSparse
- Dataset GlotStoryBook: https://huggingface.co/datasets/cis-lmu/GlotStoryBook
- Dataset glotlid-corpus: https://huggingface.co/datasets/cis-lmu/glotlid-corpus
