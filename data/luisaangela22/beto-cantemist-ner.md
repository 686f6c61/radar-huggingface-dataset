# LuisaAngela22/beto-cantemist-ner

## Resumen

BETO + Cantemist-NER es un modelo de reconocimiento de entidades nombradas (NER) especializado en morfología neoplásica en textos clínicos oncológicos en español. Lo desarrolla LuisaAngela22 como trabajo académico del Taller 2 de Procesamiento de Lenguaje Natural y Deep Learning de la Maestría en Analítica e Inteligencia de Negocios de la Universidad del Valle, y se publica en Hugging Face bajo licencia CC-BY-4.0.

El modelo parte de `dccuchile/bert-base-spanish-wwm-cased` (BETO, un BERT base en español con whole word masking y cased) y se ajusta mediante fine-tuning supervisado sobre el corpus `PlanTL-GOB-ES/cantemist-ner`, que anota menciones de morfología tumoral con etiquetas BIO (`B-MORFOLOGIA_NEOPLASIA`, `I-MORFOLOGIA_NEOPLASIA`, `O`). Su relevancia práctica radica en que cubre una tarea muy concreta del procesamiento de informes oncológicos en español (extracción de diagnósticos morfológicos como «adenocarcinoma acinar»), un dominio con pocos modelos abiertos y con requisitos de precisión altos.

Con 109,3 millones de parámetros y un tamaño de repositorio de 0,9 GB, es un modelo ligero que se puede ejecutar en una GPU de consumo y desplegar con la librería `transformers` sin infraestructura especial. No es un modelo generativo: es un clasificador de tokens que devuelve etiquetas BIO sobre la secuencia de entrada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT base (encoder transformer), cased, whole word masking |
| Parametros totales | 109.262.595 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (BETO base usa 512 tokens, dato no confirmado en la ficha) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | espanol (es) |
| Licencia | cc-by-4.0 |
| Formato de pesos | safetensors (repo de 0,9 GB) |
| Tarea | token-classification (NER, etiquetas BIO) |
| Modelo base | dccuchile/bert-base-spanish-wwm-cased |
| Dataset de entrenamiento | PlanTL-GOB-ES/cantemist-ner |
| Descargas | 37 |
| Likes | 0 |

## Arquitectura y entrenamiento

El modelo es un encoder BERT base en español (BETO) con tokenización WordPiece case-sensitive y whole word masking. Sobre la representación contextual de BETO se añade una cabeza de clasificación de tokens que predice tres etiquetas BIO: `B-MORFOLOGIA_NEOPLASIA`, `I-MORFOLOGIA_NEOPLASIA` y `O`. El ajuste se realizó sobre el corpus Cantemist-NER, que anota menciones de morfología neoplásica en informes clínicos oncológicos en español.

Los hiperparámetros de entrenamiento publicados en la model card son: batch efectivo de 32 (16 por GPU con 2 pasos de acumulación), optimizador AdamW con learning rate 3e-5 y weight decay 0,01, 5 épocas, scheduler lineal con warmup del 10 % y hardware Google Colab con una GPU Tesla T4. No se documenta en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo técnicas de regularización adicionales más allá del weight decay.

La evolución en validación por época muestra una mejora sostenida: F1 de 0,637 en la época 1, 0,754 en la 2, 0,801 en la 3, 0,806 en la 4 y 0,812 en la 5, con precisión 0,793 y recall 0,831 en la última época. No se observa sobreajuste claro en la curva reportada.

## Capacidades

- Reconocimiento de entidades de morfología neoplásica en textos clínicos oncológicos en español, con etiquetado BIO a nivel de token.
- Extracción de menciones como «adenocarcinoma acinar usual», «carcinoma ductal infiltrante» u otras morfologías tumorales presentes en informes.
- Procesamiento de texto clínico en español con tokenización case-sensitive, adecuada para términos oncológicos con mayúsculas y siglas.
- Salida compatible con `pipeline("token-classification")` de `transformers`, con `aggregation_strategy="simple"` para agrupar tokens en entidades.
- No soporta generación de texto, razonamiento multi-paso, tool calling, agentes, visión, audio ni modo de pensamiento: es exclusivamente un clasificador de tokens.
- Capacidad multilingüe limitada al español; no se documenta soporte para otros idiomas.

## Casos de uso

- Extracción estructurada de diagnósticos oncológicos: a partir de informes de anatomía patológica en español, el modelo identifica las menciones de morfología tumoral para poblar campos estructurados (tipo histológico, subtipo) en bases de datos clínicas o registros de tumores.
- Codificación asistida de informes para investigación: en estudios retrospectivos, permite etiquetar automáticamente cohortes por morfología neoplásica antes de la revisión manual, reduciendo el volumen de lectura.
- Preprocesamiento para pipelines de NLP clínico: sirve como primer eslabón para localizar menciones de morfología y alimentar etapas posteriores de normalización a ontologías (por ejemplo, SNOMED CT o ICD-O) mediante reglas o modelos adicionales.
- Indexación y búsqueda semántica de informes: al etiquetar las menciones de morfología, se pueden construir índices que permitan recuperar informes por tipo tumoral sin depender de búsqueda por palabras clave.
- Anonimización y trazabilidad de datos clínicos: la detección de entidades oncológicas ayuda a marcar fragmentos sensibles o relevantes antes de compartir conjuntos de datos con fines de investigación.
- Docencia y evaluación de modelos NER en dominio biomédico: el modelo y sus métricas publicadas sirven como línea base reproducible para comparar enfoques de NER clínico en español en entornos académicos.
- Validación de extracción en cuadros de mando clínicos: integrado en un pipeline batch, permite generar métricas agregadas de frecuencia de morfologías en un servicio de oncología a partir de informes ya digitalizados.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el conjunto de test de Cantemist-NER (evaluación con seqeval a nivel de entidad, 3.596 entidades):

| Metrica | Valor |
|---|---|
| Precision | 0,785 |
| Recall | 0,840 |
| F1 | 0,811 |
| Entidades evaluadas | 3.596 |

Evolución en validación por época:

| Epoca | Precision | Recall | F1 |
|---|---|---|---|
| 1 | 0,590 | 0,691 | 0,637 |
| 2 | 0,733 | 0,776 | 0,754 |
| 3 | 0,784 | 0,819 | 0,801 |
| 4 | 0,783 | 0,831 | 0,806 |
| 5 | 0,793 | 0,831 | 0,812 |

No se han publicado en la información disponible resultados comparativos con otros modelos en MMLU, HumanEval, GSM8K ni benchmarks generales, ya que el modelo no es generativo.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: alrededor de 0,44 GB solo para pesos (109,3 M de parámetros), más overhead de activaciones y tokenizador; en la práctica cabe holgadamente en cualquier GPU con 2 GB o más.
- En fp16/bf16 los pesos ocupan aproximadamente 0,22 GB, por lo que el modelo es apto para GPU de consumo muy modestas.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) y también GPU de datacenter (T4, A100, H100) si se busca throughput alto en batch. El propio autor entrenó en una Tesla T4 de Google Colab.
- Cabe en CPU para inferencia de baja latencia en documentos individuales, aunque el throughput será menor.
- Opciones de despliegue: `transformers` con `pipeline("token-classification")`, servidores de inferencia compatibles con `transformers` (por ejemplo, TGI o endpoints de Hugging Face, ya que el modelo está marcado como `endpoints_compatible`). No se documenta soporte GGUF ni conversión a llama.cpp/Ollama en la información disponible.
- Latencia y throughput estimados: no disponibles en la información proporcionada. Al tratarse de un BERT base, se espera latencia de milisegundos por secuencia corta en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

No se han publicado en la información disponible comparativas directas con otros modelos NER biomédicos en español. Como referencia estructural, el modelo se puede situar frente a:

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LuisaAngela22/beto-cantemist-ner | 109,3 M | no disponible (BERT base) | NER morfologia neoplasica (es) | CC-BY-4.0 | Hugging Face |
| dccuchile/bert-base-spanish-wwm-cased (BETO) | 110 M aprox. | 512 tokens (BERT base) | Modelo base, sin fine-tuning NER | no disponible en esta ficha | Hugging Face |
| Otros modelos NER biomedicos en espanol | no disponible | no disponible | NER clinico | no disponible | no disponible |

La comparativa cuantitativa de F1 frente a alternativas no está disponible en la información proporcionada; el único dato objetivo es el F1 de 0,811 en test del propio modelo.

## Limitaciones y advertencias

- Uso académico, no clínico: el autor indica explícitamente que el modelo no debe usarse en entornos asistenciales sin validación adicional.
- No distingue negaciones: frases como «sin evidencia de malignidad» pueden generar falsos positivos, ya que el modelo no modela el ámbito de negación.
- Puede marcar como entidad términos de lesión no neoplásica, según advierte la model card.
- Entrenado únicamente sobre Cantemist-NER, un corpus concreto de informes oncológicos en español; la generalización a otros dominios clínicos o a variantes dialectales del español no está garantizada.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero conviene revisar las condiciones de atribución y las restricciones del dataset de origen (PlanTL-GOB-ES/cantemist-ner) antes de un despliegue en producción.
- Riesgo de alucinación no aplica en el sentido generativo (no produce texto libre), pero sí existe riesgo de falsos positivos y falsos negativos en la extracción de entidades, con precisión de 0,785 y recall de 0,840 en test.
- El modelo tiene solo 37 descargas y 0 likes en el momento de la consulta, lo que indica una validación comunitaria muy limitada; conviene tratarlo como un artefacto académico reciente.
- No se documentan mecanismos de calibración de confianza ni umbrales recomendados para filtrar predicciones de baja probabilidad.

## Enlaces

- Hugging Face: https://huggingface.co/LuisaAngela22/beto-cantemist-ner
- Modelo base BETO: https://huggingface.co/dccuchile/bert-base-spanish-wwm-cased
- Dataset Cantemist-NER: https://huggingface.co/datasets/PlanTL-GOB-ES/cantemist-ner
- No se han encontrado en la información proporcionada enlaces adicionales a papers, blogs, repositorios de código o demos.
