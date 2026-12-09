# HQH56/phobert-base-v2-vsfc

## Resumen

PhoBERT-base-v2-vsfc es un modelo de clasificación de texto en vietnamita obtenido por fine-tuning del encoder `vinai/phobert-base-v2` sobre el corpus UIT-VSFC (Vietnamese Students' Feedback Corpus), un conjunto de comentarios de estudiantes universitarios. Lo publica el usuario HQH56 como parte de un trabajo academico de la asignatura de Aprendizaje Profundo (grupo 18, tema 06). El repositorio contiene dos cabezas de clasificación entrenadas sobre el mismo encoder: una para analisis de sentimiento de tres clases y otra para analisis de sentimiento basado en aspectos (ABSA) con cuatro categorias de aspecto.

El modelo resuelve dos tareas relacionadas pero distintas: clasificar la polaridad global de un comentario (negativo, neutro, positivo) y extraer pares aspecto-sentimiento sobre los aspectos lecturer, program, facility y others. La arquitectura es la de un encoder transformer tipo RoBERTa adaptado al vietnamita, con un vector de representacion `<s>` que pasa por dropout y una capa lineal de clasificacion. El resultado reportado en la model card es de 93,78 de accuracy y 83,00 de Macro-F1 en la tarea de sentimiento, y 83,13 de Pair-F1 en ABSA.

Es relevante por su caracter especializado: no es un modelo generativo ni multilingue, sino un clasificador de dominio concreto (feedback educativo en vietnamita) que puede integrarse en sistemas de analisis de opiniones estudiantiles. Su licencia AGPL-3.0 y su naturaleza de fine-tune academico condicionan su uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer tipo RoBERTa (PhoBERT-base-v2) con cabeza lineal de clasificacion |
| Parametros totales | no disponible (el modelo base PhoBERT-base-v2 ronda los 135 M, pero no se confirma en la informacion) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible de forma explicita; `heads.json` registra la longitud maxima usada en entrenamiento |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | vietnamita (vi) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors (`sentiment.safetensors`, `absa.safetensors`) y `heads.json` con metadatos de las cabezas |

## Arquitectura y entrenamiento

El modelo parte de `vinai/phobert-base-v2`, un encoder basado en RoBERTa preentrenado especificamente para vietnamita. Sobre ese encoder se anaden dos cabezas: una capa lineal para clasificacion de sentimiento en tres clases (Negative, Neutral, Positive) y, para ABSA, cuatro cabezas (una por aspecto: lecturer, program, facility, others) con cuatro estados cada una (None, Negative, Neutral, Positive). La representacion utilizada es el vector `<s>` del encoder, pasado por dropout antes de la capa lineal.

El entrenamiento se realizo sobre UIT-VSFC, un corpus de respuestas de estudiantes universitarios. La model card indica que la entrada debe preprocesarse igual que en entrenamiento, usando la columna `clean_word_keep_punct`: normalizacion, segmentacion de palabras con PyVi y conservacion de la puntuacion. No se detallan en la informacion el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO (no procede en un clasificador de este tipo). Tampoco se especifican hiperparametros, epocas ni estrategia de validacion.

## Capacidades

- Clasificacion de sentimiento en vietnamita en tres clases: negativo, neutro y positivo.
- Analisis de sentimiento basado en aspectos (ABSA) sobre cuatro categorias: lecturer, program, facility y others, con estados None, Negative, Neutral y Positive por aspecto.
- Procesamiento de texto corto y medio propio de comentarios de feedback estudiantil.
- Requiere preprocesamiento especifico (normalizacion, PyVi, puntuacion conservada) para obtener resultados comparables a los reportados.
- No soporta generacion de texto, tool calling, agentes, vision ni audio.
- No es multilingue: solo vietnamita.
- No dispone de modo de razonamiento explicito ni etiquetas think.

## Casos de uso

- Analisis de encuestas de satisfaccion docente: clasificar automaticamente miles de comentarios abiertos de estudiantes en negativos, neutros y positivos para alimentar dashboards de calidad educativa.
- Deteccion de aspectos problematicos en evaluaciones de asignaturas: usar la cabeza ABSA para identificar si las quejas se concentran en el profesorado (lecturer), el plan de estudios (program) o las instalaciones (facility), y priorizar intervenciones.
- Monitorizacion continua de feedback en plataformas universitarias: procesar en lote los comentarios recogidos cada cuatrimestre y generar alertas cuando la proporcion de sentimiento negativo sobre un aspecto supere un umbral.
- Triaje de reclamaciones estudiantiles: enrutar automaticamente los comentarios negativos hacia el departamento correspondiente segun el aspecto detectado, reduciendo el trabajo manual de clasificacion.
- Investigacion en procesamiento de lenguaje natural en vietnamita: servir como linea base reproducible para experimentos de ABSA o de sentimiento sobre UIT-VSFC, dado que el codigo y los pesos estan publicados.
- Analisis de opiniones en foros internos o canales de atencion al estudiante: clasificar mensajes entrantes para medir el clima general y detectar temas recurrentes de insatisfaccion.
- Enriquecimiento de datasets: etiquetar de forma automatica grandes volumenes de comentarios no anotados para construir corpus de entrenamiento adicionales, con revision humana posterior.

## Benchmarks y rendimiento

Resultados reportados en la model card sobre el conjunto de test de UIT-VSFC:

| Tarea | Metrica | Valor |
|---|---|---|
| Sentimiento (3 clases) | Accuracy | 93,78 |
| Sentimiento (3 clases) | Macro-F1 | 83,00 |
| ABSA (par aspecto-sentimiento) | Pair-F1 | 83,13 |
| ABSA (aspecto) | Accuracy de aspecto | 87,87 |

No se han publicado en la informacion disponible resultados comparativos con otros modelos ni desgloses por clase.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por el tamano del repositorio (1,1 GB) y la naturaleza del encoder, es compatible con GPU de gama baja y con CPU para inferencia en lote.
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM deberia ser suficiente para inferencia en fp32 o fp16; no se especifican requisitos oficiales.
- Cabe en GPU de consumo: si, previsiblemente en modelos como RTX 3060, RTX 4060 o superiores; no confirmado en la informacion.
- Opciones de despliegue: al ser un modelo de la familia transformers con pesos safetensors, es desplegable con la libreria `transformers` de Hugging Face; no se confirma soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HQH56/phobert-base-v2-vsfc | no disponible | no disponible | Clasificacion de sentimiento y ABSA en vietnamita | AGPL-3.0 | Hugging Face |
| vinai/phobert-base-v2 | no disponible | no disponible | Encoder base para vietnamita | no disponible en esta ficha | Hugging Face |
| Otros fine-tunes de PhoBERT sobre UIT-VSFC | no disponible | no disponible | Clasificacion de sentimiento en vietnamita | variable | Hugging Face |

No se dispone en la informacion proporcionada de datos de rendimiento de modelos alternativos para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- Modelo especializado exclusivamente en vietnamita; no funciona correctamente con otros idiomas.
- Entrenado sobre un unico dominio (feedback de estudiantes universitarios); el rendimiento puede degradarse fuera de ese contexto.
- Requiere replicar exactamente el preprocesamiento de entrenamiento (normalizacion, PyVi, puntuacion conservada); omitirlo invalida las metricas reportadas.
- Macro-F1 de 83,00 frente a accuracy de 93,78 sugiere un desequilibrio de clases notable; la clase neutra o las minoritarias pueden tener peor rendimiento.
- Riesgo de alucinacion no aplica en sentido generativo, pero si de clasificaciones erroneas en textos ambiguos o sarcasticos.
- Licencia AGPL-3.0: impone obligaciones de liberacion de codigo si se usa como servicio en red; revisar compatibilidad antes de uso comercial.
- Proyecto academico sin mantenimiento declarado, con 0 descargas y 0 likes en el momento de la consulta; no hay garantias de soporte.
- No se documentan sesgos especificos, pero al derivar de un corpus de un unico pais e institucion puede reflejar sesgos de esa poblacion.
- No se especifican limitaciones de longitud de contexto mas alla de la registrada en `heads.json`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HQH56/phobert-base-v2-vsfc
- Modelo base: https://huggingface.co/vinai/phobert-base-v2
- Codigo fuente y demo Gradio: https://github.com/dungxnguyen666/dl-nhom18-team_nghien-vietnamese-sentiment-analysis
