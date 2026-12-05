# Kashif786/mBERT-Base-Sindhi-Hate-Speech

## Resumen

mBERT-Base-Sindhi-Hate-Speech es un modelo de clasificación de discurso de odio en sindhi (escritura perso-arábiga) desarrollado por el usuario Kashif786. Se trata de un ajuste fino del checkpoint multilingüe `google-bert/bert-base-multilingual-cased` (12 capas, 768 dimensiones ocultas, 12 cabezas de atención, 177,9 millones de parámetros) sobre el conjunto de datos SiHSOLD-5K, compuesto por 5.000 muestras equilibradas de redes sociales y comentarios en sindhi (3.500 de entrenamiento, 750 de validación y 750 de prueba).

El modelo resuelve dos tareas de forma jerárquica mediante una arquitectura multi-tarea con codificador compartido: una primera cabeza (`det_head`) realiza detección binaria de toxicidad u odio (0: normal, 1: tóxico/odio) y una segunda cabeza (`tgt_head`) resuelve, solo cuando la primera predice toxicidad, la entidad objetivo entre seis categorías (individuo, organización o institución, figura política o partido, creador público o deportista, región u origen, y sin objetivo). En inferencia, si la primera cabeza predice normal, el modelo devuelve determinísticamente `target_category = "NONE"`.

Su relevancia radica en que establece una línea base controlada (sin adaptación de vocabulario) para comparar contra variantes con vocabulario extendido en sindhi, y en que publica resultados desglosados por subtipo de toxicidad, algo poco habitual en modelos de este idioma. El vocabulario estándar de 119.547 tokens produce una fertilidad de 1,7726 tokens por palabra y un 34,7 % de tokens desconocidos sobre texto sindhi perso-arábigo, lo que limita su rendimiento frente a alternativas con vocabulario adaptado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer BERT base (12 capas, 768 ocultas, 12 cabezas) con dos cabezas de clasificación multi-tarea |
| Parametros totales | 177.859.592 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 tokens (longitud máxima de entrenamiento) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | sindhi (sd), inglés (en) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (con `modeling_sihsold.py` para la carga de cabezas personalizadas) |

## Arquitectura y entrenamiento

El modelo parte del codificador BERT multilingüe estándar de 12 capas y añade dos cabezas sobre una representación compartida obtenida mediante mean-pooling enmascarado. La primera cabeza (`det_head`) es una clasificación binaria de toxicidad; la segunda (`tgt_head`) es una clasificación de seis clases que se entrena con `ignore_index=-100` en las filas etiquetadas como normales, de modo que solo aprende a resolver objetivos sobre muestras tóxicas. La pérdida combinada pondera la tarea de objetivo con `lambda_tgt=0.7`.

El ajuste fino se realizó sobre SiHSOLD-5K (3.500/750/750) con `max_length=128`, `batch_size=16`, tasa de aprendizaje `2e-5`, optimizador AdamW, 5 épocas y semilla 42. No se aplicó adaptación de vocabulario ni preentrenamiento continuado: el vocabulario multilingüe de 119.547 tokens genera un 34,7 % de tokens desconocidos sobre sindhi perso-arábigo y una fertilidad de 1,7726 tokens por palabra (46,14 % de palabras divididas). Esta decisión es deliberada y sirve como referencia para comparar contra la variante Sindhi-mBERT-136K-CPT, que extiende el vocabulario a 136.000 tokens con preentrenamiento continuado.

## Capacidades

- Detección binaria de toxicidad, abuso y discurso de odio en comentarios en sindhi perso-arábigo.
- Identificación del objetivo del mensaje tóxico entre seis categorías: individuo, organización o institución, figura política o partido, creador público o deportista, región u origen, y sin objetivo.
- Clasificación jerárquica con gating determinista: la segunda cabeza solo se activa cuando la primera predice toxicidad.
- Diagnóstico por subtipo de toxicidad, con rendimiento diferenciado en sarcasmo, insulto directo, hostilidad política, burla regional, toxicidad mediática y contra-discurso.
- Procesamiento de texto corto de redes sociales (hasta 128 tokens).
- Soporte de inglés como idioma secundario por herencia del modelo base, aunque el ajuste fino se centra en sindhi.
- No dispone de tool calling, function calling, capacidades de agente, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Moderación de comentarios en plataformas de redes sociales en sindhi: el modelo clasifica cada comentario como normal o tóxico y, en caso de toxicidad, identifica si el ataque se dirige a una persona, institución, partido político, figura pública, región o es indiscriminado, lo que permite enrutar la revisión al equipo adecuado.
- Filtrado previo en foros y secciones de comentarios de medios digitales sindhis: con 128 tokens de contexto cubre la mayoría de comentarios cortos, y su tasa de falsos positivos del 10,14 % sobre críticas duras pero legítimas reduce el riesgo de censurar opinión válida.
- Análisis de hostilidad política durante periodos electorales: la categoría `POLITICAL_FIGURE_PARTY` alcanza un recall del 75 % y la subtipo `Political_Hostility` un 95,08 %, lo que lo hace útil para monitorizar discurso dirigido a partidos y figuras políticas.
- Detección de acoso y desmotivación en comunidades educativas o deportivas: los subtipos `Demotivation_Bullying` (recall 83,33 %) y `Direct_Abuse` (recall 90,91 %) permiten construir alertas específicas para entornos de menores.
- Investigación en lingüística computacional del sindhi: al ser una línea base sin adaptación de vocabulario publicada con métricas desglosadas, sirve para estudios comparativos sobre el impacto de la fertilidad y los tokens desconocidos en tareas de clasificación.
- Etiquetado asistido para ampliar corpus de odio en sindhi: el modelo puede preetiquetar grandes volúmenes de comentarios y derivar a revisión humana solo los casos de baja confianza, reduciendo el coste de anotación.
- Monitorización de toxicidad dirigida a regiones u orígenes: la categoría `REGION_ORIGIN` obtiene un F1 del 78,12 %, adecuada para detectar discriminación territorial en discursos regionales.

## Benchmarks y rendimiento

Resultados sobre el conjunto de prueba dorado de SiHSOLD-5K (750 muestras), semilla 42 y resumen multi-semilla:

| Metrica | Valor (seed 42) | Resumen multi-semilla |
|---|---|---|
| Exactitud de detección | 87,87 % | no disponible |
| Macro-F1 de detección | 87,87 % | 87,15 ± 0,60 % |
| Macro-F1 de objetivo (sobre filas tóxicas) | 67,70 % | 70,57 ± 3,07 % |
| Exact-match conjunto (etiqueta + objetivo) | 74,27 % | 74,89 ± 1,59 % |

Comparativa entre modelos sobre el mismo split de prueba:

| Modelo | Det Macro-F1 | Target Macro-F1 | Joint Exact-Match | Fertilidad |
|---|---|---|---|---|
| mBERT Base (12L, 119K) | 87,15 ± 0,60 % | 70,57 ± 3,07 % | 74,89 ± 1,59 % | 1,77 |
| DistilmBERT Base (6L, 119K) | 87,20 % | 68,58 % | 72,93 % | 1,77 |
| XLM-RoBERTa Base (12L, 250K) | 96,14 ± 0,38 % | 88,37 ± 0,04 % | 90,76 ± 0,52 % | 1,49 |
| Mdistillbert-Sindhi-Hate-Speech (6L, 136K CPT) | 95,47 ± 0,57 % | 87,81 ± 1,23 % | 89,69 ± 0,60 % | 1,25 |
| Sindhi-mBERT-136K-Sindhi-Hate-Speech (12L, 136K CPT) | 95,42 ± 0,27 % | 90,06 ± 0,26 % | 90,71 ± 0,23 % | 1,25 |

Rendimiento por categoría de objetivo (semilla 42, 375 filas tóxicas de prueba):

| Categoria | Precision | Recall | F1 | Soporte |
|---|---|---|---|---|
| INDIVIDUAL | 58,21 % | 50,00 % | 53,79 % | 78 |
| ORGANIZATION_INSTITUTION | 82,14 % | 76,67 % | 79,31 % | 60 |
| POLITICAL_FIGURE_PARTY | 69,23 % | 75,00 % | 72,00 % | 60 |
| PUBLIC_CREATOR_ATHLETE | 56,41 % | 73,33 % | 63,77 % | 60 |
| REGION_ORIGIN | 73,53 % | 83,33 % | 78,12 % | 60 |
| UNTARGETED | 70,73 % | 50,88 % | 59,18 % | 57 |

Diagnóstico por subtipo (semilla 42):

| Subtipo | Muestras | Metrica | Valor |
|---|---|---|---|
| Benign_General | 112 | Tasa de falsos positivos | 12,50 % |
| Counter_Speech | 35 | Tasa de falsos positivos | 20,00 % |
| Demotivation_Bullying | 30 | Recall | 83,33 % |
| Direct_Abuse | 11 | Recall | 90,91 % |
| Direct_Insult | 38 | Recall | 81,58 % |
| Encouragement_Support | 35 | Tasa de falsos positivos | 14,29 % |
| Hard_Negative_Critique | 138 | Tasa de falsos positivos | 10,14 % |
| Implicit_Sarcasm | 8 | Recall | 87,50 % |
| Institutional_Hostility | 53 | Recall | 75,47 % |
| Media_Toxicity | 41 | Recall | 87,80 % |
| Political_Hostility | 61 | Recall | 95,08 % |
| Regional_Mockery | 60 | Recall | 88,33 % |
| Sarcasm_Mockery | 16 | Recall | 81,25 % |
| Short_Benign_Reply | 30 | Tasa de falsos positivos | 0,00 % |
| Sincere_Praise_Proverb | 25 | Tasa de falsos positivos | 12,00 % |
| Untargeted_Toxicity | 57 | Recall | 94,74 % |

## Requisitos de hardware

- Inferencia en FP32: aproximadamente 0,7 GB de pesos, con un consumo de VRAM en torno a 1,5-2 GB incluyendo activaciones para lotes pequeños.
- Inferencia en FP16 o bfloat16: alrededor de 0,35 GB de pesos, con un total estimado de 1-1,5 GB de VRAM.
- Cabe en cualquier GPU de consumo: RTX 3060, RTX 4060, RTX 4090, así como en CPU para lotes pequeños.
- GPU recomendadas para producción de alto throughput: A100, H100 o L4 para servir lotes grandes con baja latencia.
- Opciones de despliegue: `transformers` con el helper `modeling_sihsold.py` incluido en el repositorio; vLLM y TGI no soportan directamente las cabezas personalizadas sin adaptación; llama.cpp y Ollama no son viables sin conversión a GGUF, que no está publicada.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Det Macro-F1 | Target Macro-F1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| mBERT-Base-Sindhi-Hate-Speech | 177,9 M | 128 | 87,15 % | 70,57 % | apache-2.0 | Hugging Face |
| Sindhi-mBERT-136K-Sindhi-Hate-Speech | no disponible (12L, vocab 136K) | 128 | 95,42 % | 90,06 % | no disponible | Hugging Face |
| XLM-RoBERTa Base (referencia) | no disponible (12L, vocab 250K) | 128 | 96,14 % | 88,37 % | no disponible | Hugging Face |
| Mdistillbert-Sindhi-Hate-Speech | no disponible (6L, vocab 136K) | 128 | 95,47 % | 87,81 % | no disponible | Hugging Face |

La comparativa muestra que la adaptación de vocabulario al sindhi aporta una mejora de aproximadamente 8 puntos en detección y 20 puntos en resolución de objetivo respecto a esta línea base sin adaptar, con una reducción de la fertilidad de 1,77 a 1,25 tokens por palabra.

## Limitaciones y advertencias

- El vocabulario multilingüe estándar produce un 34,7 % de tokens desconocidos sobre sindhi perso-arábigo, lo que degrada el rendimiento frente a variantes con vocabulario extendido.
- La tasa de falsos positivos sobre contra-discurso es del 20 %, lo que puede censurar respuestas legítimas que combaten el odio.
- La categoría `INDIVIDUAL` es la más débil (F1 53,79 %, recall 50 %), por lo que la identificación de ataques a personas concretas es poco fiable.
- La categoría `UNTARGETED` tiene un recall del 50,88 %, con riesgo de asignar un objetivo incorrecto a toxicidad indiscriminada.
- El contexto máximo es de 128 tokens, insuficiente para hilos de conversación largos o documentos extensos.
- El entrenamiento se realizó sobre 5.000 muestras de un único conjunto de datos, lo que limita la generalización a dominios distintos de redes sociales y comentarios.
- El modelo está especializado en sindhi; su uso en inglés u otros idiomas no está validado por el ajuste fino.
- Riesgo de alucinación en el sentido de clasificaciones erróneas confiadas: el modelo siempre asigna una etiqueta y un objetivo, sin mecanismo de abstención.
- La licencia apache-2.0 permite uso comercial, pero el modelo base subyacente conserva su propia licencia, que debe verificarse.
- La carga requiere el helper `modeling_sihsold.py` del repositorio; no funciona con `AutoModelForSequenceClassification` estándar.
- No se han publicado evaluaciones de sesgo demográfico ni de robustez ante variaciones dialectales del sindhi.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Kashif786/mBERT-Base-Sindhi-Hate-Speech
- Repositorio GitHub (dataset, pipeline y código de entrenamiento): https://github.com/kashifaliturk/SiHSOLD-3K-Sindhi-Hate-Speech
- Modelo base: https://huggingface.co/google-bert/bert-base-multilingual-cased
