# jeffespejo/deberta-v3-base-skillspan-udea

## Resumen

El modelo `jeffespejo/deberta-v3-base-skillspan-udea` es un clasificador de tokens (token classification) afinado a partir de `microsoft/deberta-v3-base` para la extracción de habilidades y conocimientos en ofertas de empleo en inglés. Etiqueta cada token con el esquema BIO distinguiendo dos tipos de entidad: `SKILL` (competencias descritas de forma extensa, como "communicate results to stakeholders") y `KNOWLEDGE` (tecnologías y saberes concretos, como "Python" o "Kubernetes"). Lo desarrolla Jefferson Espejo en el marco de un proyecto de curso de la Universidad de Antioquia.

El modelo resuelve el problema de estructurar texto libre de ofertas de trabajo en componentes explotables: permite construir taxonomías de competencias, alimentar motores de matching entre candidatos y vacantes, o analizar tendencias del mercado laboral. Se entrena sobre el corpus SkillSpan, un conjunto de referencia para esta tarea, y se selecciona el backbone mediante una búsqueda en rejilla entre `bert-base-cased`, `jjzha/jobbert-base-cased` y `microsoft/deberta-v3-base`.

Con 183,8 millones de parámetros y una licencia permisiva CC-BY-4.0, es un modelo pequeño y desplegable en hardware modesto, orientado a producción ligera de extracción de entidades en pipelines de procesamiento de ofertas. Su relevancia actual radica en que ofrece un punto de partida reproducible y con métricas publicadas para una tarea de NLP aplicada al mercado laboral, donde los enfoques basados en diccionarios rinden muy por debajo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DeBERTa-v3-base), clasificación de tokens con esquema BIO |
| Parametros totales | 183.835.397 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (la model card no especifica el máximo de tokens de entrada) |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors en fp32/fp16) |
| Idiomas soportados | en (inglés) |
| Licencia | cc-by-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un encoder DeBERTa-v3-base con una cabeza de clasificación de tokens para etiquetado BIO de dos clases de entidad (`SKILL` y `KNOWLEDGE`). DeBERTa-v3 combina atención con disentangled attention y un encoder de posiciones relativas, lo que lo hace adecuado para tareas de comprensión del lenguaje con dependencias locales y de largo alcance. El backbone se eligió mediante búsqueda en rejilla sobre tres alternativas (`bert-base-cased`, `jjzha/jobbert-base-cased` y `microsoft/deberta-v3-base`) cruzadas con la tasa de aprendizaje.

El entrenamiento se realizó sobre el dataset SkillSpan, cuyas dos capas de anotación se fusionaron en una única secuencia de etiquetas; en los 347 tokens de entrenamiento anotados simultáneamente como skill y knowledge (aproximadamente el 3% de los tokens de skill) prevalece la etiqueta `SKILL`. Los hiperparámetros son: learning rate 5e-5, batch size 16, 6 épocas y precisión mixta fp16, conservando el mejor checkpoint de validación (época 5). No se documenta en la información disponible el uso de RLHF, DPO ni un recuento explícito de tokens de entrenamiento más allá del corpus SkillSpan.

## Capacidades

- Extracción de entidades de tipo `SKILL` en ofertas de empleo en inglés, incluyendo spans largos y descriptivos ("communicate results to stakeholders").
- Extracción de entidades de tipo `KNOWLEDGE`, centradas en tecnologías y saberes concretos ("Python", "Kubernetes").
- Etiquetado token a token con esquema BIO, integrable mediante la pipeline `token-classification` de Transformers con `aggregation_strategy="simple"`.
- Capacidad de generalización parcial a spans no vistos en entrenamiento (recall de 0,527 en `SKILL` y 0,647 en `KNOWLEDGE` sobre spans nunca vistos).
- No soporta tool calling ni function calling (es un modelo de clasificación, no generativo).
- No soporta agentes ni razonamiento multi-paso.
- No soporta visión ni audio.
- Capacidad multilingüe limitada al inglés; no se declaran otros idiomas.

## Casos de uso

- Construcción de taxonomías de competencias: procesar lotes de ofertas de empleo y agrupar los spans `SKILL` y `KNOWLEDGE` extraídos para generar un catálogo normalizado de habilidades demandadas por sector y región.
- Matching candidato-vacante: extraer las competencias requeridas en una oferta y compararlas con las declaradas en un currículum o perfil, alimentando un motor de recomendación con solapamiento de entidades.
- Análisis de tendencias del mercado laboral: ejecutar el modelo sobre corpus históricos de ofertas para medir la evolución temporal de la demanda de tecnologías concretas (`KNOWLEDGE`) y competencias transversales (`SKILL`).
- Enriquecimiento de bases de datos de empleo: etiquetar automáticamente ofertas en portales para habilitar filtros facetados por competencia sin intervención manual.
- Preprocesamiento para sistemas de recomendación de formación: identificar brechas de competencias entre el perfil de un usuario y las ofertas objetivo para sugerir cursos o certificaciones.
- Investigación en NLP aplicado: servir como baseline reproducible y con métricas publicadas para experimentos sobre extracción de spans en dominios especializados, comparando con enfoques basados en diccionarios (F1 de 0,184) o LLMs generativos.
- Moderación y control de calidad de anuncios: detectar ofertas que no declaran competencias técnicas y marcarlas para revisión o para solicitar información adicional al anunciante.

## Benchmarks y rendimiento

Resultados en test sobre SkillSpan con F1 estricto a nivel de span (seqeval):

| Metrica | Valor |
|---|---|
| F1 de span (global) | 0,628 |
| F1 de span SKILL | 0,538 |
| F1 de span KNOWLEDGE | 0,709 |
| Precision | 0,602 |
| Recall | 0,656 |
| Recall en spans nunca vistos en entrenamiento (SKILL / KNOWLEDGE) | 0,527 / 0,647 |
| Baseline: diccionario de spans de entrenamiento (F1) | 0,184 |

No se han publicado en la información disponible resultados comparativos con otros modelos sobre MMLU, HumanEval, GSM8K u otros benchmarks estándar, ya que la tarea es de extracción de entidades y no de generación o razonamiento general.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,7 GB en fp16 (183,8 M de parámetros) y alrededor de 1,5 GB en fp32, sin contar el overhead de activaciones y del tokenizador.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; una RTX 3060, RTX 4060 o superior es más que suficiente. Para procesamiento por lotes a gran escala, una A100 o H100 aporta throughput adicional pero no es necesaria.
- Cabe holgadamente en GPU de consumo: GTX 1650, RTX 3050, RTX 4090 y prácticamente cualquier GPU moderna.
- Opciones de despliegue: pipeline de Transformers, `transformers` + PyTorch, ONNX Runtime, o servidores de inferencia como TGI y vLLM (soporte de clasificación de tokens variable según versión). También es viable en CPU para volúmenes moderados.
- Latencia y throughput: no disponibles en la información proporcionada. Por el tamaño del modelo, se espera una latencia de decenas de milisegundos por secuencia corta en GPU de consumo, pero no se aportan mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| jeffespejo/deberta-v3-base-skillspan-udea | 183,8 M | no disponible | Extracción SKILL/KNOWLEDGE en ofertas (SkillSpan) | cc-by-4.0 | Hugging Face |
| microsoft/deberta-v3-base | 184 M aprox. | 512 tokens (estándar de la familia) | Modelo base de propósito general | MIT | Hugging Face |
| jjzha/jobbert-base-cased | no disponible | no disponible | Modelo base especializado en ofertas de empleo | no disponible | Hugging Face |
| bert-base-cased | 108 M | 512 tokens | Modelo base de propósito general | Apache 2.0 | Hugging Face |

La comparación directa de rendimiento con estos modelos no está disponible en la información proporcionada, ya que los tres alternativos son modelos base sin cabeza de clasificación específica para SkillSpan. El autor seleccionó `microsoft/deberta-v3-base` como backbone tras una búsqueda en rejilla frente a `bert-base-cased` y `jjzha/jobbert-base-cased`, lo que indica un mejor rendimiento en validación, pero no se publican las cifras de esa comparación interna.

## Limitaciones y advertencias

- Los spans de habilidad son largos y sus límites son difusos, por lo que el F1 estricto a nivel de span (0,628 global) es notablemente inferior al de tareas NER clásicas; el modelo puede fallar en los bordes de las entidades.
- No soporta spans anidados de skill y knowledge; la fusión de capas de anotación descarta la información de solapamiento.
- El rendimiento en `SKILL` (F1 0,538) es sustancialmente inferior al de `KNOWLEDGE` (F1 0,709), lo que debe tenerse en cuenta en aplicaciones centradas en competencias transversales.
- Solo funciona en inglés; no se ha entrenado ni evaluado en castellano ni en otros idiomas.
- Riesgo de alucinación no aplicable en el sentido generativo, pero sí de falsos positivos y negativos en la delimitación de entidades; se recomienda validación humana en flujos críticos.
- Sesgos potenciales derivados del corpus SkillSpan, que puede no representar la distribución de ofertas de otros sectores, países o formatos.
- Licencia CC-BY-4.0: permite uso comercial con atribución; es necesario citar al autor y respetar los términos de la licencia.
- Proyecto de curso universitario con 80 descargas y sin mantenimiento declarado; conviene evaluar su robustez en el dominio concreto antes de desplegarlo en producción.
- No se documenta la longitud máxima de contexto soportada, lo que obliga a verificar el truncamiento en ofertas largas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jeffespejo/deberta-v3-base-skillspan-udea
- Dataset SkillSpan: https://huggingface.co/datasets/jjzha/skillspan
- Modelo base: https://huggingface.co/microsoft/deberta-v3-base
- Repositorio de código: https://github.com/AndiEspejo/emotions-skills-detox-nlp
