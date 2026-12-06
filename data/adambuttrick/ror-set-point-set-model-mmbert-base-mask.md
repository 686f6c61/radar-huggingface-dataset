# adambuttrick/ror-set-point-set-model-mmbert-base-mask

## Resumen

El modelo `ror-set-point-set-model-mmbert-base-mask` es un cross-encoder de extraccion de caracteristicas desarrollado por adambuttrick para la resolucion de afiliaciones institucionales contra el Research Organization Registry (ROR). Dado un string de afiliacion (por ejemplo, el pie de autoria de un articulo cientifico) y un conjunto de candidatos ROR, el modelo asigna a cada candidato la probabilidad de que el string nombre esa organizacion. Forma parte del pipeline de "ROR set point matching", donde un retriever genera los candidatos y este modelo decide cuales son correctos.

Arquitectonicamente es un fine-tuning de `jhu-clsp/mmBERT-base`, un encoder multilingue de tipo ModernBERT con 306,9 millones de parametros totales. El modelo procesa el string y todos los candidatos en una unica entrada con formato `[CLS] string [SEP] record 1 [SEP] record 2 [SEP] ...`, lo que le permite aprender reglas comparativas entre candidatos (por ejemplo, distinguir el hospital de la universidad que aparece en su nombre). La salida se calibra mediante Platt scaling para producir probabilidades interpretables.

Es relevante porque aborda un problema recurrente en bibliometria y ciencia de datos: la desambiguacion de afiliaciones institucionales a gran escala. El modelo se entrena con juicios de un modelo docente de pesos abiertos (StartLux-Decision v1.1 27B Instant) sobre 3,76 millones de pares (string, registro ROR), lo que lo convierte en una pieza completamente abierta dentro de una cadena de procesamiento tambien abierta. Su licencia MIT facilita la integracion en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT), cross-encoder con cabeza lineal de scoring por candidato |
| Parametros totales | 306.939.648 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo base multilingue; incluye datos sinteticos no latinos) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Modelo base | jhu-clsp/mmBERT-base |
| Pipeline | feature-extraction |
| Tamano del repo | 2,2 GB |
| Dataset de entrenamiento | adambuttrick/ror-set-point-matching-train-validation-test |
| Calibracion | Platt scaling (a = 2,3029, b = -3,2924) |

## Arquitectura y entrenamiento

El modelo parte de `jhu-clsp/mmBERT-base`, un encoder de la familia ModernBERT, y anade una cabeza lineal que puntua cada candidato a partir de la media de los estados de sus tokens. La entrada concatena el string de afiliacion y todos los candidatos (aproximadamente 38: top 32 del retriever mas top 10 lexico no duplicado) en una sola secuencia separada por tokens `[SEP]`. Esta lectura conjunta permite al modelo aprender comparaciones entre candidatos en lugar de puntuar cada par de forma aislada.

El entrenamiento se estructura en dos etapas. La etapa 1 usa juicios del modelo docente StartLux-Decision v1.1 27B Instant sobre 3.763.451 pares (string, registro ROR), que se calibran con Platt scaling sobre el logit del docente; se anaden ademas 133.749 strings sinteticos no latinos. En esta etapa se aplica una "mascara de mencion" que elimina algunos negativos de la perdida. La etapa 2 realiza un ajuste supervisado sobre 20.170 strings de los conjuntos `affiliations` y `openalex_sample` con etiquetas reales, usando el top 32 del retriever mas el top 10 del indice lexico como candidatos. La calibracion final transforma cada score en probabilidad mediante `p = 1 / (1 + exp(-(a·score + b)))`, y se considera respuesta valida todo candidato con `p >= 0,5`.

## Capacidades

- Puntuacion de candidatos ROR: asigna una probabilidad calibrada a cada registro candidato de que el string de afiliacion lo nombre.
- Razonamiento comparativo entre candidatos: al leer todos los candidatos en una misma entrada, puede aplicar reglas como "etiquetar el hospital pero no la universidad que aparece en su nombre".
- Deteccion de ausencia de organizacion: una respuesta vacia (ningun candidato con `p >= 0,5`) indica que el string no nombra ninguna organizacion.
- Extraccion de caracteristicas: pipeline `feature-extraction` con soporte para text-embeddings-inference y endpoints compatibles.
- Cobertura multilingue y no latina: el entrenamiento incluye 133.749 strings sinteticos no latinos.
- Integracion en pipelines de entity linking: disenado para operar como etapa de re-ranking dentro de un sistema retriever-mas-cross-encoder.
- No soporta tool calling, agentes ni generacion de texto: es un modelo discriminativo de scoring.

## Casos de uso

- Desambiguacion de afiliaciones en bases bibliograficas: dado el pie de autoria de un articulo, el modelo recibe los candidatos del retriever y devuelve los ROR correctos con probabilidad calibrada, permitiendo normalizar la institucion de cada autor a escala de millones de registros.
- Enriquecimiento de datos de publicaciones cientificas: integrado en pipelines ETL que procesan OpenAlex, Crossref o PubMed, asigna identificadores ROR estables a cada afiliacion para facilitar analisis de colaboracion institucional.
- Construccion de grafos de colaboracion institucional: al normalizar afiliaciones a ROR, permite agregar coautoria por institucion sin duplicados por variantes de nombre (por ejemplo, "Univ. Tokyo" frente a "University of Tokyo").
- Evaluacion de calidad de metadatos editoriales: el modelo puede auditar afiliaciones ya etiquetadas y senalar discrepancias cuando la probabilidad asignada al ROR existente es baja.
- Sistemas de recomendacion y busqueda institucional: dado un texto libre de afiliacion, recuperar y puntuar registros ROR para interfaces de busqueda o autocompletado.
- Limpieza de datos de financiacion y subvenciones: resolver la institucion beneficiaria a partir de descripciones textuales en convocatorias y memorias, donde los nombres aparecen con abreviaturas o traducciones.
- Investigacion en bibliometria: generar datasets normalizados a ROR para estudios de movilidad cientifica, con trazabilidad del score de confianza por asignacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta cifras de throughput en inferencia: 141 strings por segundo en batches con padding sobre una NVIDIA H200, y 674 strings por segundo con el matcher del repositorio (sin padding y con flash-attention) sobre el test de `openalex_sample` en la misma GPU.

## Requisitos de hardware

- VRAM estimada para inferencia: con 306,9 millones de parametros, en fp16 requiere aproximadamente 0,6 GB solo para pesos; contando activaciones y batches, se estima un uso de 2-4 GB en fp16 y de 1-2 GB en int8 (estimacion, no confirmada en la model card).
- GPU recomendadas: NVIDIA H200 (cifra reportada por el autor), A100 y H100 para produccion de alto throughput; RTX 4090 y GPUs consumer de gama alta son suficientes para inferencia en lote.
- Cabe en GPU consumer: si, en tarjetas con 8 GB o mas de VRAM en fp16, y en 4-6 GB con cuantizacion a int8.
- Opciones de despliegue: `transformers` (script `set_model.py` incluido en el repo), text-embeddings-inference, endpoints compatibles con Hugging Face. No se documenta soporte especifico para vLLM, llama.cpp u Ollama.
- Latencia y throughput: 141 strings/s en batches con padding sobre H200; 674 strings/s con el matcher optimizado (sin padding, flash-attention) sobre el test de `openalex_sample`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ror-set-point-set-model-mmbert-base-mask | 306,9 M | no disponible | Scoring de candidatos ROR (cross-encoder) | MIT | Hugging Face |
| ror-set-point-retriever-e5-base | no disponible | no disponible | Recuperacion de candidatos ROR (bi-encoder) | no disponible | Hugging Face |
| StartLux-Decision v1.1 27B Instant | 27 B | no disponible | Modelo docente de decision (juicios de pares) | pesos abiertos | Hugging Face |

El retriever `ror-set-point-retriever-e5-base` es complementario, no alternativo: genera los candidatos que este modelo puntua. El modelo docente StartLux es el origen de las etiquetas de la etapa 1 y opera a una escala muy superior (27B frente a 307M), por lo que este modelo destila parte de su comportamiento a un coste de inferencia mucho menor. No se dispone de datos de benchmarks para comparar rendimiento entre ellos.

## Limitaciones y advertencias

- Dependencia del retriever: si el registro ROR correcto no aparece entre los candidatos generados por el retriever y el indice lexico, el modelo no puede seleccionarlo.
- Sesgos heredados del docente: las etiquetas de la etapa 1 provienen de los juicios de StartLux-Decision v1.1 27B Instant, por lo que los sesgos de ese modelo pueden propagarse.
- Riesgo de calibracion: la calibracion Platt se ajusto sobre 615.010 pares de entrenamiento; su validez fuera de esa distribucion (otras disciplinas, paises o idiomas) no esta documentada.
- Cobertura idiomatica no documentada: aunque el modelo base es multilingue y se entrenaron 133.749 strings sinteticos no latinos, la model card no detalla el rendimiento por idioma.
- Uso limitado a entity linking: no genera texto, no soporta tool calling ni agentes; cualquier uso fuera del scoring de candidatos ROR esta fuera de su diseno.
- Licencia MIT: permite uso comercial y modificacion, pero el modelo base `jhu-clsp/mmBERT-base` puede tener sus propias condiciones que conviene verificar.
- Volumen de descargas bajo (76) y ausencia de likes: ecosistema de validacion reducido, sin evidencia de adopcion en produccion por terceros.
- Fechas de creacion y actualizacion del repositorio (noviembre y diciembre de 2026) posteriores a la fecha actual de consulta: conviene verificar la vigencia de los artefactos antes de integrarlos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/adambuttrick/ror-set-point-set-model-mmbert-base-mask
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- Dataset de entrenamiento: https://huggingface.co/datasets/adambuttrick/ror-set-point-matching-train-validation-test
- Coleccion ROR set point matching: https://huggingface.co/collections/adambuttrick/ror-set-point-matching-6ada8733c9e6fb018f382d0b
- Retriever complementario: https://huggingface.co/adambuttrick/ror-set-point-retriever-e5-base
- Modelo docente: https://huggingface.co/startlux-models/StartLux-Decision-v1.1-27B-Instant
- Codigo en GitHub: https://github.com/adambuttrick/ror-set-point-matching
