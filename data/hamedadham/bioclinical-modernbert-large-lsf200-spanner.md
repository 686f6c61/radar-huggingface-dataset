# HamedAdham/bioclinical-modernbert-large-lsf200-spanner

## Resumen

BioClinical-ModernBERT-large LSF-200 SpanNER es un modelo de reconocimiento de entidades nombradas (NER) basado en spans, especializado en la identificacion de 9 categorias canonicas de factores de estilo de vida (Lifestyle Factors, LSF) en resumenes biomedicales en ingles. Lo desarrolla HamedAdham como un fine-tuning del backbone BioClinical-ModernBERT-large de thomas-sounack, orientado a extraer menciones de exposiciones, conductas y determinantes sociales en literatura clinica.

El modelo emplea una formulacion SpanNER (clasificacion de spans candidatos con pooling de inicio, fin, media por suma prefija y embedding de longitud de span) en lugar de un etiquetado BIO token a token, lo que mejora la cobertura de menciones con solapamiento parcial. Se entreno con un curriculum de dos fases sobre 160 resumenes del split de entrenamiento de LSF-200, con seleccion de checkpoint sin fuga de datos sobre 80 resumenes disjuntos de LSF-400 val.

Su relevancia radica en que aborda una tarea de extraccion de informacion muy especifica del dominio biomedical (factores de estilo de vida) con una ventana de inferencia de 2048 tokens que evita truncamiento de resumenes, y publica metricas bajo cuatro formulaciones de evaluacion (exacta estricta, solapamiento parcial MUC-7, mencion candidata y mencion de frontera), lo que permite evaluar el rendimiento de forma transparente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT encoder (transformer bidireccional) con cabeza SpanNER |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens en el backbone; 2048 tokens de longitud maxima de inferencia |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | apache-2.0 |
| Formato de pesos | checkpoint PyTorch `best_spanner.pt` (encoder + cabeza SpanNER) y codigo `modeling_spanner.py` |

## Arquitectura y entrenamiento

El backbone es BioClinical-ModernBERT-large, un encoder ModernBERT con 28 capas, `hidden_size = 1024`, 16 cabezas de atencion y `max_position_embeddings = 8192`. Sobre el se anade una cabeza de clasificacion SpanNER que opera sobre spans candidatos con anchura maxima de 8 tokens (`max_span_width = 8`) y `use_span_pooling = true`, combinando representaciones de inicio, fin, media por suma prefija y un embedding de longitud de span.

El entrenamiento se realizo en dos etapas sobre 160 resumenes del split LSF-200 (120 de train + 40 de val), mapeados a las 9 categorias canonicas LSFO. Primero se inicializo desde un clasificador de tokens BIO entrenado 20 epocas sobre el mismo split. Despues se aplico un curriculum en dos fases: fase 1 (5 epocas) con encoder congelado y warmup de la cabeza (`lr = 1e-3`), y fase 2 (15 epocas) de fine-tuning extremo a extremo (`encoder_lr = 2e-5`, `head_lr = 1e-4`). La seleccion de checkpoint se hizo sobre 80 resumenes disjuntos de LSF-400 val, dejando el split de test LSF-200 (40 resumenes) completamente sin ver durante la seleccion, con `spanner_leakage_delta_f1 = 0.0` frente a seleccion oracle.

## Capacidades

- Reconocimiento de entidades nombradas basado en spans en texto biomedical en ingles.
- Identificacion de 9 categorias canonicas de factores de estilo de vida: `Personal_care_products_and_cosmetic_procedures`, `Substance_use`, `Environmental_exposures`, `Mental_health_practices`, `Non_physical_leisure_time_activities`, `Nutrition`, `Physical_activities`, `Sleep` y `Socioeconomic_factors`, mas la clase `O` (no LSF).
- Extraccion de menciones con solapamiento parcial y de frontera, no solo coincidencia exacta.
- Procesamiento de resumenes largos sin truncamiento hasta 2048 tokens.
- No soporta tool calling, function calling, agentes, vision, audio ni modo de razonamiento: es un modelo discriminativo de etiquetado de spans, no generativo.

## Casos de uso

- Extraccion de factores de estilo de vida en revisiones sistematicas: procesar automaticamente miles de resumenes biomedicales para poblar bases de datos de exposiciones (nutricion, sueno, actividad fisica, consumo de sustancias) sin anotacion manual.
- Construccion de cohortes epidemiologicas: identificar menciones de exposiciones ambientales y factores socioeconomicos en resumenes para filtrar articulos relevantes antes de la lectura completa.
- Enriquecimiento de bases de datos clinicas: anadir capas de metadatos estructurados a registros de literatura para busquedas facetadas por categoria LSF.
- Pipelines de mineria de literatura en ensayos clinicos: detectar intervenciones de estilo de vida (p. ej., psicoterapia grupal, suplementacion con acido folico) en resumenes para clasificar estudios por tipo de intervencion.
- Analisis de tendencias de investigacion: agregar las menciones detectadas por categoria y ano para estudiar la evolucion de la investigacion en factores de estilo de vida.
- Preanotacion asistida para anotadores humanos: generar candidatos de spans que un revisor valida, reduciendo el coste de crear nuevos corpus anotados en el dominio.
- Filtrado previo en motores de busqueda biomedical: usar las menciones detectadas como senal para reordenar resultados segun la categoria LSF de interes del usuario.

## Benchmarks y rendimiento

Evaluacion del autor con umbral `tau = 0.50` y NMS voraz.

Test interno retenido (`LSF-200 test`, 40 resumenes, 251 entidades gold, 251 predicciones):

| Formulacion | Precision | Recall | F1 | Gold cubierto |
|---|---:|---:|---:|---:|
| Exacta estricta (CoNLL) | 62,95 % | 62,95 % | 62,95 % | 158 / 251 |
| Solapamiento parcial (MUC-7) | 77,69 % | 77,69 % | 77,69 % | 195 / 251 |
| Mencion candidata | 78,88 % | 77,69 % | 78,28 % | 195 / 251 |
| Mencion de frontera (agnostica a etiqueta) | 79,28 % | 78,09 % | 78,68 % | 196 / 251 |

Generalizacion entre splits (`LSF-400 val`, 80 resumenes, 1.021 entidades gold, 936 predicciones):

| Formulacion | Precision | Recall | F1 | Gold cubierto |
|---|---:|---:|---:|---:|
| Exacta estricta (CoNLL) | 58,01 % | 53,18 % | 55,49 % | 543 / 1.021 |
| Solapamiento parcial (MUC-7) | 72,22 % | 66,21 % | 69,09 % | 676 / 1.021 |
| Mencion candidata | 72,97 % | 66,11 % | 69,37 % | 675 / 1.021 |
| Mencion de frontera (agnostica a etiqueta) | 75,53 % | 68,07 % | 71,61 % | 695 / 1.021 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repo ocupa 1,6 GB, coherente con un encoder de ~400 M de parametros en precision de 32 bits mas la cabeza SpanNER.
- GPU recomendadas: no disponibles en la informacion proporcionada; por tamano, cualquier GPU con al menos ~2 GB de VRAM libre deberia poder ejecutar inferencia en fp32.
- Cabe en GPU de consumo: si, previsiblemente en tarjetas consumer con 4 GB o mas; no se especifica modelo concreto.
- Opciones de despliegue: el autor proporciona `modeling_spanner.py` cargable con `huggingface_hub.hf_hub_download` y `importlib`; no se mencionan vLLM, llama.cpp, Ollama ni TGI, y al ser un modelo discriminativo con cabeza personalizada no es directamente compatible con servidores de LLM generativos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BioClinical-ModernBERT-large LSF-200 SpanNER (este) | no disponible | 8192 backbone / 2048 inferencia | NER de spans, 9 categorias LSF | apache-2.0 | Hugging Face |
| BioClinical-ModernBERT-large LSF-400 SpanNER (`HamedAdham/bioclinical-modernbert-large-lsf400-spanner`) | no disponible | no disponible | NER de spans, 9 categorias LSF | no disponible | Hugging Face |
| Base `thomas-sounack/BioClinical-ModernBERT-large` | no disponible | 8192 | Encoder biomedical sin cabeza de tarea | no disponible | Hugging Face |

El modelo LSF-400 del mismo autor esta orientado a mejor rendimiento cross-domain en LSF-400, mientras que este LSF-200 se entrena solo con 160 resumenes y prioriza la evaluacion leak-free en el test de LSF-200. No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado con solo 160 resumenes: el rendimiento exacto estricto cae a 55,49 % F1 en LSF-400 val frente a 62,95 % en el test interno, lo que indica una generalizacion limitada a distribuciones distintas.
- Riesgo de alucinacion de spans: la formulacion SpanNER puede generar menciones con fronteras imprecisas; el F1 exacto estricto es notablemente inferior al F1 de solapamiento parcial (62,95 % frente a 77,69 % en test).
- Solo ingles: no soporta otros idiomas.
- Dominio muy restringido: disenado para resumenes biomedicales y las 9 categorias LSF; su uso fuera de ese dominio no esta validado.
- Licencia apache-2.0: permite uso comercial, pero deben respetarse las condiciones de la licencia del modelo base `thomas-sounack/BioClinical-ModernBERT-large`, no detalladas en la informacion disponible.
- Requiere codigo personalizado (`modeling_spanner.py`) para la carga e inferencia; no es un pipeline estandar de Hugging Face (`pipeline: no disponible`).
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validacion externa de la comunidad.
- Umbral `tau = 0.50` y NMS voraz son los usados en la evaluacion; el rendimiento puede variar con otros ajustes no documentados.

## Enlaces

- Hugging Face: https://huggingface.co/HamedAdham/bioclinical-modernbert-large-lsf200-spanner
- Modelo base: https://huggingface.co/thomas-sounack/BioClinical-ModernBERT-large
- Modelo LSF-400 del mismo autor: https://huggingface.co/HamedAdham/bioclinical-modernbert-large-lsf400-spanner
