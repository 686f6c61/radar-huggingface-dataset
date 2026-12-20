# LaMOP/xlm-roberta-medieval-ner

## Resumen

`LaMOP/xlm-roberta-medieval-ner` es un modelo de reconocimiento de entidades nombradas (NER) especializado en latín medieval y francés medieval, desarrollado por el laboratorio LaMOP (Laboratoire de Médiévistique Occidentale de Paris). Se construye a partir de `FacebookAI/xlm-roberta-base` mediante un proceso en dos fases: adaptación lingüística por modelado de lenguaje enmascarado (MLM) sobre transcripciones latinas y medievales, seguida de un ajuste fino supervisado para clasificación de tokens.

El modelo resuelve un problema específico de las humanidades digitales: la extracción automática de personas, lugares, grupos y otras entidades en corpus históricos medievales, donde los modelos NER genéricos rinden mal por la variación ortográfica, el vocabulario arcaico y la mezcla de latín con francés antiguo. Con 277.459.977 parámetros y arquitectura XLM-RoBERTa Base, produce etiquetas BIO sobre el conjunto `PER`, `LOC`, `NORP`, `MISC` y `O`.

Es relevante porque cubre un nicho escasamente servido (NER histórico multilingüe latino-romance) con licencia MIT y pesos en safetensors, lo que facilita su integración en pipelines de investigación y su reutilización comercial sin restricciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa Base) |
| Parametros totales | 277.459.977 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (XLM-RoBERTa Base admite hasta 512 tokens, no confirmado en la ficha) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantización posible vía herramientas externas) |
| Idiomas soportados | la (latín), fro (francés antiguo), frm (francés medio) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `FacebookAI/xlm-roberta-base`, un encoder transformer multilingüe con 277 millones de parámetros. El entrenamiento se realizó en dos etapas documentadas en la model card: primero una adaptación lingüística mediante MLM sobre transcripciones latinas y medievales, y después un ajuste fino supervisado para clasificación de tokens (token classification) sobre datos NER anotados.

La salida sigue el esquema BIO con las etiquetas `PER`, `LOC`, `NORP`, `MISC` y `O`. La etiqueta original `PERSON` se armonizó a `PER`. No se detallan en la información disponible el número de tokens de entrenamiento, la composición exacta del corpus ni si se aplicaron técnicas de RLHF o DPO (no aplicables en un encoder de clasificación). Tampoco se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Reconocimiento de entidades nombradas en latín medieval y francés medieval con etiquetas BIO (`PER`, `LOC`, `NORP`, `MISC`, `O`).
- Clasificación a nivel de subword con tokenizador SentencePiece (marcador `▁` para inicio de palabra).
- Agrupación automática de subwords en entidades mediante `aggregation_strategy="simple"` en la pipeline `token-classification` de Transformers.
- Procesamiento de textos históricos con variación ortográfica y vocabulario arcaico.
- Soporte multilingüe limitado a los tres idiomas declarados (la, fro, frm).
- No dispone de generación de texto, razonamiento generativo, tool calling, capacidades de agente, visión ni audio: es un modelo discriminativo de etiquetado de tokens.

## Casos de uso

- Indexación de corpus diplomáticos medievales: extraer automáticamente nombres de personas y lugares en cartularios latinos para construir índices onomásticos y toponímicos consultables, aprovechando el ajuste específico al latín medieval.
- Enriquecimiento de ediciones digitales: anotar entidades en transcripciones de textos franceses antiguos (`fro`) y medios (`frm`) para alimentar bases de datos de humanidades digitales con enlaces a autoridades.
- Búsqueda semántica en archivos históricos: preprocesar colecciones documentales extrayendo entidades para habilitar consultas por personaje, lugar o grupo religioso sobre corpus de gran volumen.
- Análisis de redes históricas: extraer menciones de `PER` y `NORP` en crónicas y actas para construir grafos de relaciones entre individuos e instituciones.
- Normalización de topónimos: identificar `LOC` en documentos medievales para reconciliar variantes ortográficas con catálogos geográficos.
- Pipelines de investigación reproducible: integrar el modelo en flujos de Transformers con `AutoModelForTokenClassification` y `AutoTokenizer` para experimentos de NER histórico comparables.
- Filtrado y clasificación previa en proyectos de digitalización: detectar entidades relevantes en transcripciones OCR antes de la revisión humana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,1 GB (tamaño del repo de pesos); en fp16 alrededor de 550 MB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para inferencia en fp16; RTX 3060, RTX 4090, A100 o H100 son suficientes y sobredimensionadas para este tamaño.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (por ejemplo, GTX 1660, RTX 2060 en adelante) e incluso en CPU para lotes pequeños.
- Opciones de despliegue: pipeline `token-classification` de Transformers, `AutoModelForTokenClassification`, servidores de inferencia compatibles con Transformers (TGI, endpoints de Hugging Face); no se documenta soporte GGUF ni llama.cpp en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LaMOP/xlm-roberta-medieval-ner | 277 M | no disponible | NER latín/francés medieval | MIT | Hugging Face |
| FacebookAI/xlm-roberta-base | 278 M | 512 tokens (estándar) | MLM multilingüe (base) | MIT | Hugging Face |
| Modelos NER genéricos multilingües (p. ej. basados en XLM-R) | variable | variable | NER general | variable | Hugging Face |

La comparativa con alternativas específicas de NER histórico no está disponible en la información proporcionada. Frente a `xlm-roberta-base`, este modelo añade adaptación al latín y francés medieval más ajuste fino NER, a costa de perder capacidades generativas (que el base tampoco ofrece como encoder puro).

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; cabe esperar sesgos derivados del corpus histórico de entrenamiento (predominio de fuentes occidentales medievales).
- Riesgo de alucinación: bajo en sentido generativo (es un clasificador), pero puede producir etiquetas erróneas en entidades ambiguas o fuera de dominio.
- Limitaciones de contexto o idioma: restringido a latín, francés antiguo y francés medio; el rendimiento en otros idiomas o en latín clásico no está garantizado.
- Restricciones de licencia: MIT, permite uso comercial sin restricciones significativas, con atribución.
- Caveats para producción: el modelo tiene 0 descargas y 1 like en el Hub en el momento de la consulta, lo que sugiere validación limitada por la comunidad; no se publican métricas de evaluación (F1, precisión, recall) en la información disponible; el tamaño de contexto no está confirmado en la ficha; la tokenización SentencePiece requiere agrupación de subwords para obtener entidades completas.

## Enlaces

- Hugging Face: https://huggingface.co/LaMOP/xlm-roberta-medieval-ner
- DOI: 10.57967/hf/12603
- Modelo base: https://huggingface.co/FacebookAI/xlm-roberta-base
