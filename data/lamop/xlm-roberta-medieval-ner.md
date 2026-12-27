# LaMOP/xlm-roberta-medieval-ner

## Resumen

XLM-RoBERTa medieval NER es un modelo de clasificación de tokens derivado de `FacebookAI/xlm-roberta-base`, especializado en reconocimiento de entidades nombradas (NER) sobre textos en latin medieval, latin clásico y frances medieval (antiguo y medio). Lo publica el proyecto LaMOP (Laboratoire de médiévistique occidentale de Paris) bajo licencia MIT y está orientado a humanidades digitales.

El modelo se entrena en dos fases: una adaptación lingüística mediante modelado de lenguaje enmascarado (MLM) sobre transcripciones latinas y medievales, seguida de un ajuste supervisado de clasificación de tokens con datos NER anotados. Produce etiquetas BIO para cuatro tipos de entidad: `PER` (persona), `LOC` (lugar), `NORP` (grupo nacional, religioso o político) y `MISC` (otras entidades diversas), con `O` fuera de entidad.

Su relevancia actual radica en que la mayoría de los NER multilingües modernos rinden mal sobre latin medieval y frances antiguo por la variación ortográfica y la escasez de datos anotados. Este modelo cubre esa laguna con un backbone de 277 millones de parámetros y ~512 tokens de contexto, encajable en una GPU de consumo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer tipo XLM-RoBERTa Base, encoder-only con tokenización SentencePiece |
| Parámetros totales | 277.459.977 (según metadatos del Hub) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (límite estándar de XLM-RoBERTa Base; no especificado en la model card) |
| Tipos de cuantización | No disponible en la información proporcionada (formato safetensors en fp32; cuantizaciones parciales/imparciales en vestigios estándar de transformers, sin publicar) |
| Idiomas soportados | Latin (`la`), francés antiguo (`fro`), francés medio (`frm`) |
| Licencia | MIT |
| Formato de pesos | safetensors (tamaño del repo: 1.1 GB) |

## Arquitectura y entrenamiento

El modelo parte de `FacebookAI/xlm-roberta-base`, un encoder transformer preentrenado con tokenizador SentencePiece y vocabulario de 250.000 fichas. Sobre ese backbone se aplica una adaptación de dominio mediante MLM sobre transcripciones latinas y medievales, y a continuación un fine-tuning para token classification con etiquetas BIO. La etiqueta original `PERSON` se normalizó a `PER`.

No se detalla en la information disponible el número de tokens empleados en la fase MLM, la composición exacta del corpus ni si se usó RLHF/DPO (no aplica a un encoder). Tampoco se documentan innovaciones como decodificación especulativa o attention lineal. La salida es una secuencia de etiquetas BIO por subword (por ejemplo, `Fulco Nerra` se descompone en `▁Ful/co/▁Ne/rra` y se agrupa como `PER` con `aggregation_strategy="simple"`).

## Capacidades

- Reconocimiento de entidades nombradas con etiquetas BIO: `PER`, `LOC`, `NORP`, `MISC` y `O`.
- Procesamiento de texto en latin medieval, latin clásico y frances antiguo/medio.
- Compatible con la pipeline `token-classification` de Transformers y con los endpoints de Hugging Face.
- Regroupement automático de subwords mediante `aggregation_strategy="simple"`.
- Inspección directa de logits y etiquetas por subword con `AutoModelForTokenClassification` y `AutoTokenizer`.
- **No soporta** generación de texto, razonamiento generativo, tool calling, agentes ni visión: es un modelo encoder discriminativo.

## Casos de uso

- **Edición diplomática y regesta**: extracción automática de nombres de personas y lugares en cartas y diplomas medievales transcritos en latin, para indexar colecciones archivísticas completas sin anotación manual.
- **Enriquecimiento de corpus de humanidades digitales**: etiquetado previo de entidades en corpus latinos medievales y textos franceses antiguos antes de análisis prosopográfico o geográfico.
- **Indexación de chartriers y bases documentales**: generación automática de listas de personas y lugares citados en un volumen de documentos para su posterior búsqueda y cruce.
- **Investigación sobre onomástica medieval**: normalización y agrupación de menciones de la misma entidad con variantes ortográficas, mediante la salida BIO y el agrupado de subwords.
- **Construcción de corpus anotados**: extracción asisitida de candidatos a entidad para su validación humana, reduciendo el coste de crear gold standards en proyectos de filología medieval.
- **Pipelines de análisis histórico con NER**: integración en flujos de búsqueda de personalidades o instituciones (grupos `NORP`) en textos medievales para prosopografía y estudios de redes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no reporta F1 por conjunto de validación ni comparaciones con otros modelos.

## Requisitos de hardware

- **VRAM estimada**: ~1,1 GB en fp32 para inferencia (277 M de parámetros, ~1,1 GB). En fp16/bf16 ronda ~0,6 GB; cuantizaciones en 8 bits o 4 bits reducen aún más el uso, aunque no se publican formatos cuantizados.
- **GPU recomendadas**: cualquier GPU con ≥2–4 GB de VRAM; encaja en RTX 2060, RTX 3060, RTX 4060, RTX 4090, A100 o H100 sin problemas.
- **Consumer GPU**: sí, cabe en cualquier GPU de consumo con ≥4 GB de VRAM; también corre en CPU con latencia moderada.
- **Despliegue**: Transformers (pipeline `token-classification`), Hugging Face Inference Endpoints; llama.cpp, vLLM u Ollama no son opciones documentadas para este modelo encoder de token classification en la información disponible.
- **Latencia/throughput**: no disponible.

## Comparativa con modelos similares

| Modelo | Base | Parámetros | Contexto | Idiomas | Licencia |
|---|---|---|---|---|---|
| LaMOP/xlm-roberta-medieval-ner | XLM-RoBERTa Base | 277 M | 512 | la, fro, frm | MIT |
| FacebookAI/xlm-roberta-base | - | 277 M | 512 | multilingüe (100 idiomas) | MIT |
| Modelos NER latinos específicos (p. ej. LatinBERT-based) | LatinBERT / similares | no disponible | no disponible | la | variable |
| Modelos NER históricos en francés (p. ej. CamemBERT-histórico) | CamemBERT | ~110 M | 512 | fr | Apache-2.0 / MIT |

La comparativa con modelos específicos de NER medieval no está documentada en la información proporcionada; las filas alternativas indican el tipo de alternativa funcional y su disponibilidad, no cifras de rendimiento verificadas.

## Limitaciones y advertencias

- **Riesgo de alucinación**: no aplica como generación, pero el NER puede producir falsos positivos y agrupar mal entidades con ortografía medieval variante.
- **Cobertura de entidades**: sólo `PER`, `LOC`, `NORP`, `MISC`; no detecta entidades de tiempo, obras, cargos, instituciones específicas ni relaciones.
- **Contexto limitado a 512 tokens** (estándar de XLM-RoBERTa Base); documentos largos deben segmentarse y las menciones que cruzan segmentos se perderán.
- **Idiomas**: entrenado para `la`, `fro`, `frm`; no se garantiza rendimiento en otros idiomas o en francés moderno.
- **Sesgos**: puede heredar los sesgos del corpus medieval (perspectiva eclesiástica, nobiliaria, sesgo geográfico europeo). No se documentan evaluaciones de sesgo.
- **Licencia**: MIT, permite uso comercial sin restricciones más allá de mantener el aviso de copyright. Debe citarse el proyecto LaMOP.
- **Producción**: no se publican métricas F1 ni calibración de la confianza; validar manualmente antes de usar en pipelines críticos. El tamaño del repo (1,1 GB) indica que probablemente sólo estén los pesos en un formato; no se distribuyen cuantizaciones.

## Enlaces

- Hugging Face: https://huggingface.co/LaMOP/xlm-roberta-medieval-ner
- DOI del modelo: 10.57967/hf/12603
- Modelo base: https://huggingface.co/FacebookAI/xlm-roberta-base
- Paper original de XLM-RoBERTa (referencia del backbone): https://arxiv.org/abs/1911.02116
- Proyecto LaMOP: no disponible en la información proporcionada
- Repositorio de código: no disponible en la información proporcionada
- Demo: no disponible en la información proporcionada
