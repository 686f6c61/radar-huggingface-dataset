# HamedAdham/bioclinical-modernbert-large-lsf400-spanner

## Resumen

BioClinical-ModernBERT-large LSF-400 SpanNER es un modelo de reconocimiento de entidades nombradas (NER) basado en spans, especializado en la identificacion de 9 categorias canonicas de factores de estilo de vida (Lifestyle Factors, LSF) en resumenes biomedicos. Lo desarrolla el usuario HamedAdham como un fine-tuning de `thomas-sounack/BioClinical-ModernBERT-large`, un encoder de tipo ModernBERT adaptado al dominio clinico y biomedico.

El modelo resuelve un problema concreto: extraer de forma estructurada menciones a factores de estilo de vida (nutricion, actividad fisica, sueno, consumo de sustancias, exposiciones ambientales, factores socioeconomicos, etc.) que aparecen en abstracts cientificos. Frente a un clasificador token a token clasico (BIO), emplea una formulacion SpanNER con pooling de spans (inicio + fin + media por suma prefija + embedding de longitud del span) y un ancho maximo de span de 8 tokens, lo que permite capturar menciones multi-palabra de forma mas precisa.

Es relevante por su enfoque metodologico: entrena sobre un split pequeno y revisado (240 abstracts de LSF-400) con un curriculum de dos fases (warmup de cabeza con encoder congelado y posterior fine-tuning end-to-end), y evalua de forma exhaustiva bajo cinco formulaciones NER distintas (Strict CoNLL, Partial MUC-7, Candidate Mention, Boundary Mention y Neutral-Overlap Mention), lo que facilita comparaciones rigurosas. Su contexto de inferencia de 2048 tokens evita truncamiento de abstracts.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) con cabeza SpanNER |
| Parametros totales | no disponible (backbone de 28 capas, hidden_size 1024, 16 cabezas de atencion) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 8192 en el backbone; 2048 en inferencia |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | checkpoint PyTorch (`best_spanner.pt`) con `modeling_spanner.py` |

## Arquitectura y entrenamiento

El backbone es `BioClinical-ModernBERT-large`, un encoder transformer de 28 capas con `hidden_size = 1024`, 16 cabezas de atencion y `max_position_embeddings = 8192`. Sobre el se anade una cabeza de clasificacion SpanNER que opera sobre candidatos de span con ancho maximo de 8 tokens y `use_span_pooling = true`, combinando representaciones de inicio, fin, media por suma prefija y un embedding de longitud del span. La longitud maxima de inferencia se fija en 2048 tokens, lo que segun el autor produce un 0% de truncamiento de abstracts tanto en LSF-400 como en LSF-200.

El entrenamiento se realizo sobre 240 abstracts revisados del split `reviewed_balanced/train` de LSF-400, con un curriculum de dos etapas. Primero se inicializo desde un clasificador BIO de 20 epocas entrenado sobre el mismo split. Despues se aplico un entrenamiento SpanNER en dos fases: una fase 1 de 5 epocas de warmup de la cabeza con el encoder congelado (`lr = 1e-3`) y una fase 2 de 15 epocas de fine-tuning end-to-end (`encoder_lr = 2e-5`, `head_lr = 1e-4`). El checkpoint `best_spanner.pt` contiene tanto el encoder ajustado como la cabeza SpanNER, sin necesidad de pesos separados de clasificador token a token.

## Capacidades

- Reconocimiento de entidades nombradas basado en spans sobre texto biomedico en ingles.
- Identificacion de 9 categorias canonicas de factores de estilo de vida: `Personal_care_products_and_cosmetic_procedures`, `Substance_use`, `Environmental_exposures`, `Mental_health_practices`, `Non_physical_leisure_time_activities`, `Nutrition`, `Physical_activities`, `Sleep` y `Socioeconomic_factors` (mas la clase `O` no-LSF).
- Extraccion de menciones multi-palabra de hasta 8 tokens mediante pooling de spans.
- Procesamiento de abstracts largos sin truncamiento gracias a un contexto de inferencia de 2048 tokens.
- Umbral de confianza configurable (`tau`) y supresion no maxima (NMS) voraz para el post-procesado de candidatos.
- No dispone de tool calling, capacidades de agente, vision, audio ni modo de razonamiento; es un modelo discriminativo de extraccion de entidades, no generativo.

## Casos de uso

- Extraccion estructurada de factores de estilo de vida en literatura biomedica: procesar abstracts de PubMed para poblar bases de datos de evidencia sobre nutricion, sueno o actividad fisica, aprovechando el contexto de 2048 tokens que evita truncar abstracts.
- Construccion de corpus anotados para investigacion epidemiologica: usar las predicciones como pre-anotacion que revisores humanos validan, reduciendo el coste de anotacion manual de menciones LSF.
- Filtrado y clasificacion de documentos cientificos: identificar que abstracts mencionan factores de estilo de vida concretos para priorizar su lectura o indexacion en un sistema de revision sistematica.
- Integracion en pipelines de mineria de texto clinico: como componente de extraccion previo a una etapa de normalizacion o vinculacion a ontologias (por ejemplo, mapear menciones de `Nutrition` a conceptos de una taxonomia).
- Analisis de tendencias en investigacion: agregar las entidades extraidas a lo largo de un corpus para medir la frecuencia y evolucion temporal de cada categoria LSF.
- Sistemas de soporte a la decision basados en evidencia: recuperar y estructurar menciones de factores de estilo de vida en articulos relevantes para una consulta clinica, alimentando un modulo de resumen posterior.
- Evaluacion de tecnicas NER: servir como referencia reproducible para comparar formulaciones de evaluacion (Strict CoNLL, Partial MUC-7, Candidate Mention, etc.) sobre un dominio biomedico acotado.

## Benchmarks y rendimiento

Evaluacion in-domain (`LSF-400 val`: 80 abstracts, 1.021 entidades gold, 1.039 predicciones), con `tau = 0.50` y NMS voraz:

| Formulacion | Precision | Recall | F1 | Gold cubierto |
|---|---:|---:|---:|---:|
| Strict Exact (CoNLL) | 67,95% | 69,15% | 68,54% | 706 / 1.021 |
| Partial Overlap (MUC-7) | 81,98% | 83,45% | 82,72% | 852 / 1.021 |
| Candidate Mention | 82,58% | 84,72% | 83,64% | 865 / 1.021 |
| Boundary Mention (label-agnostic) | 84,12% | 86,29% | 85,19% | 881 / 1.021 |
| Neutral-Overlap Mention (9 neutral) | 82,70% | 84,72% | 83,70% | 865 / 1.021 |

Evaluacion out-of-domain (`LSF-200 test`: 40 abstracts, 251 entidades gold, 156 predicciones):

| Formulacion | Precision | Recall | F1 | Gold cubierto |
|---|---:|---:|---:|---:|
| Strict Exact (CoNLL) | 61,54% | 38,25% | 47,17% | 96 / 251 |
| Partial Overlap (MUC-7) | 80,77% | 50,20% | 61,92% | 126 / 251 |
| Candidate Mention | 81,41% | 51,39% | 63,01% | 129 / 251 |
| Boundary Mention (label-agnostic) | 81,41% | 51,79% | 63,31% | 130 / 251 |
| Neutral-Overlap Mention (1 neutral) | 81,65% | 51,39% | 63,08% | 129 / 251 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible; al tratarse de un modelo discriminativo de NER, esas metricas no aplican.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 1,6 GB, lo que sugiere un modelo en precision completa en torno a 1,5 GB de pesos. En fp16 rondaria 0,8 GB y en cuantizacion de 8 bits aproximadamente 0,4 GB, aunque estos valores son estimaciones y no datos publicados.
- GPU recomendadas: no disponible. Al ser un encoder de ~350M-400M de parametros, es previsible que quepa en GPUs de consumo como RTX 3090 o RTX 4090, e incluso en GPUs con 8 GB, pero el autor no publica requisitos.
- Cabe en consumer GPU: previsiblemente si, aunque no confirmado en la model card.
- Opciones de despliegue: el autor proporciona un script `modeling_spanner.py` que se descarga desde Hugging Face y se carga con `load_spanner`, junto con `predict_text`. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI; al ser un modelo de clasificacion de spans con cabeza personalizada, el despliegue estandar via `transformers` no aplica directamente sin el codigo del autor.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BioClinical-ModernBERT-large LSF-400 SpanNER | no disponible (backbone 28 capas, hidden 1024) | 2048 en inferencia (8192 backbone) | NER de spans, 9 categorias LSF | Apache 2.0 | Hugging Face |
| BioClinical-ModernBERT-large (base) | no disponible (misma arquitectura) | 8192 | Encoder biomedico general | no disponible en la informacion | Hugging Face |
| Clasificador BIO de 20 epocas (mencionado como inicializacion) | no disponible | no disponible | NER token a token sobre LSF-400 | no disponible | no disponible |

No se dispone de datos comparativos de rendimiento frente a alternativas en la informacion proporcionada. La comparativa se limita a caracteristicas estructurales y de licencia.

## Limitaciones y advertencias

- Entrenado sobre un conjunto muy pequeno (240 abstracts revisados), lo que limita la generalizacion; el rendimiento cae de forma notable out-of-domain (F1 Strict de 68,54% in-domain a 47,17% en LSF-200 test).
- En dominio desplazado, el umbral por defecto `tau = 0.50` es conservador y produce un recall bajo (38,25% en Strict CoNLL); el autor recomienda bajar el umbral o aplicar Conformal Risk Control para recuperar mas del 95% de recall de menciones en una etapa posterior de adjudicacion.
- Solo soporta ingles; no hay capacidades multilingues.
- Es un modelo discriminativo de extraccion de entidades: no genera texto, no razona de forma autonoma y no soporta tool calling ni agentes.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si existe riesgo de falsos positivos y de fronteras de span incorrectas, especialmente en menciones multi-palabra y en dominios no vistos.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base `thomas-sounack/BioClinical-ModernBERT-large` tiene su propia licencia que debe verificarse antes de un despliegue comercial.
- El despliegue requiere el codigo personalizado `modeling_spanner.py` del autor; no es un modelo estandar de `transformers` y no hay integraciones documentadas con servidores de inferencia habituales.
- No se han publicado datos de sesgos, requisitos de hardware ni latencias; cualquier uso en produccion deberia validarse con una evaluacion propia en el dominio objetivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HamedAdham/bioclinical-modernbert-large-lsf400-spanner
- Modelo base: https://huggingface.co/thomas-sounack/BioClinical-ModernBERT-large
- Script de modelado incluido en el repo: `modeling_spanner.py` (descargable via `hf_hub_download` desde el repositorio del modelo)
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la informacion proporcionada.
