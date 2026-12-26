# DanielHafezi/essayevaluator

## Resumen
Essay Evaluator es un ajuste fino de microsoft/Phi-3.5-mini-instruct (3,82 mil millones de parametros) desarrollado por DanielHafezi para la evaluacion automatica de redacciones en ingles. Recibe un texto de ensayo argumentativo y devuelve una puntuacion holistica de 1 a 6 basada en contenido, organizacion y uso del lenguaje.

El modelo nace de un trabajo de fin de master en la Universidad de Northampton (enero de 2025) que compara enfoques de un solo agente y multiagente para la correccion automatica de textos. Su relevancia actual radica en que demuestra que un modelo compacto de 3.8B, tras un ajuste fino especifico, alcanza un acuerdo casi perfecto con evaluadores humanos (QWK de 0.816) frente al 0.289 del modelo base.

Al estar basado en una arquitectura Phi-3.5 Mini con ventana de contexto de 512 tokens durante el entrenamiento y licencia MIT, es una opcion ligera y desplegable en hardware modesto para investigacion educativa y asistencia a docentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Phi-3.5 Mini Instruct) |
| Parametros totales | 3.821.079.552 (3,82B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (longitud maxima usada en el entrenamiento; el modelo base soporta mas) |
| Tipos de cuantizacion | no disponible (repo en safetensors, admite cuantizacion estandar de transformers como bf16) |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Modelo base | microsoft/Phi-3.5-mini-instruct |
| Pipeline | text-generation |
| Biblioteca | transformers |

## Arquitectura y entrenamiento
Se trata de un ajuste fino del modelo Phi-3.5-mini-instruct, un transformer denso de 3,82B parametros. El entrenamiento se realizo sobre 17.307 ensayos argumentativos con puntuaciones holisticas de 1 a 6 procedentes de la competicion de Kaggle "Learning Agency Lab: Automated Essay Scoring 2.0", divididos en 70/15/15 (entrenamiento, validacion y test) con estratificacion por puntuacion.

El conjunto de entrenamiento se balanceo a unas 2.010 redacciones por puntuacion (12.063 en total), submuestreando las puntuaciones sobrerrepresentadas y rellenando las infrarepresentadas con variantes sinteticas generadas por GPT-4o Mini (sustitucion de adjetivos por sinonimos, manteniendo el resto identico). Se elimino cualquier solapamiento con el test mediante hashing.

La configuracion fue de 2 epocas con AdamW, tasa de aprendizaje 2e-5, batch size 1 con 64 pasos de acumulacion de gradiente, 100 pasos de warm-up, weight decay 0.01, norma maxima de gradiente 0.5 y longitud maxima de secuencia de 512 tokens. El entrenamiento se ejecuto en una NVIDIA A100 de 40 GB en Google Colab Pro durante aproximadamente 2 horas y 7 minutos.

## Capacidades
- Evaluacion de redacciones: devuelve una puntuacion numerica unica de 1 a 6 para ensayos argumentativos en ingles.
- Evaluacion holistica basada en contenido, organizacion y uso del lenguaje.
- Generacion de texto conversacional heredada del modelo base (formato chat con system prompt).
- Soporte de chat template (apply_chat_template) con roles system y user.
- Respuesta concisa (un digito) cuando se le indica mediante el system prompt.
- Idioma: ingles unicamente.
- No dispone de tool calling, vision, audio ni modo de razonamiento explicito.

## Casos de uso
- Correccion de primera pasada para docentes: el modelo puntua el ensayo y el profesor revisa solo los casos discrepantes, reduciendo el tiempo de correccion gracias a una tasa de coincidencia exacta del 63,6% y del 98,0% dentro de +/-1 punto.
- Segunda opinion en evaluacion humana: aplicar el modelo a un subconjunto de redacciones para detectar posibles desviaciones del evaluador humano antes de publicar notas.
- Autoevaluacion de estudiantes: integrar el modelo en una plataforma de practica donde el alumno envia su ensayo y obtiene una puntuacion orientativa inmediata.
- Investigacion en evaluacion automatica de ensayos: benchmark reproducible para comparar tecnicas de ajuste fino y estrategias multiagente con un modelo de 3.8B.
- Despliegue en puntos finales compatibles con Inference Endpoints (el repo esta marcado como endpoints_compatible) para crear una API interna de puntuacion.
- Analisis de distribuciones de puntuacion en cohortes escolares: procesar lotes de ensayos para estimar niveles medios de calidad y detectar sesgos de calificacion.
- Filtrado previo en pipelines de datos educativos: descartar o marcar trabajos con puntuaciones extremas (por ejemplo, detectar candidatos a revisión humana en los niveles 1 y 6, donde el error es mayor).

## Benchmarks y rendimiento

Evaluacion sobre 2.597 ensayos reservados del conjunto de test (dissertation, enero de 2025):

| Metrica | Phi-3.5 Mini base | Este modelo |
|---|---|---|
| Quadratic weighted kappa (QWK) | 0.289 | 0.816 |
| Error absoluto medio (puntos) | 1.04 | 0.385 |
| Correlacion de Pearson | no reportado | 0.818 |
| Coincidencia exacta con la nota humana | 26,1% | 63,6% |
| Dentro de 1 punto de la nota humana | 74,3% | 98,0% |

Precision por puntuacion:

| Nota humana | Ensayos en test | Coincidencia exacta | Puntuacion mas alta | Puntuacion mas baja |
|---|---|---|---|---|
| 1 | 188 | 62,2% | 37,8% | 0,0% |
| 2 | 709 | 68,7% | 21,3% | 10,0% |
| 3 | 942 | 57,9% | 21,0% | 21,1% |
| 4 | 589 | 63,7% | 16,5% | 19,9% |
| 5 | 146 | 81,5% | 1,4% | 17,1% |
| 6 | 23 | 34,8% | 0,0% | 65,2% |

Datos adicionales del trabajo: la variante entrenada con la distribucion original sin balancear obtuvo QWK 0,820 y MAE 0,368, diferencia no significativa (p = 0,064). Un esquema de tres agentes (contenido, estructura, lenguaje) no supero al modelo unico de forma estadisticamente significativa y requeria tres llamadas por ensayo.

## Requisitos de hardware
- VRAM para inferencia en bf16: aproximadamente 7,6 GB solo de pesos; con overhead de runtime se situaria en torno a 8-10 GB.
- En cuantizacion de 8 bits (int8), aproximadamente 4 GB; en 4 bits, en torno a 2-2,5 GB (estimaciones, no publicadas por el autor).
- GPU recomendadas: NVIDIA A100 40 GB (la utilizada para entrenar), H100, L40S, A10G o T4 para cuantizaciones reducidas.
- Cabe en GPU de consumo: si, en tarjetas con 8-12 GB o mas (RTX 3060 12 GB, RTX 4070, RTX 4080, RTX 4090) usando bf16 o cuantizacion; en 6-8 GB de VRAM conviene cuantizar.
- Opciones de despliegue: transformers (ejemplo oficial con AutoModelForCausalLM y apply_chat_template), text-generation-inference (marcado como compatible), Inference Endpoints, vLLM y llama.cpp/Ollama si se convierte a GGUF.
- Latencia y throughput: no disponibles en la documentacion. El entrenamiento completo de 2 epocas en una A100 40 GB requirio unas 2 horas y 7 minutos.
- Longitud de salida muy corta (max_new_tokens=4 en el ejemplo oficial), lo que reduce el coste de generacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DanielHafezi/essayevaluator | 3,82B | 512 tokens entrenados | Puntuacion de ensayos en ingles (1-6) | MIT | Hugging Face, demo en Spaces, codigo en GitHub |
| microsoft/Phi-3.5-mini-instruct | 3,82B | 128K tokens (segun el modelo base, no indicado en la informacion proporcionada) | Proposito general en ingles | MIT | Hugging Face |
| Modelos de evaluacion automatica (AES) comerciales | no disponible | no disponible | Puntuacion de ensayos | propietaria | Solo via API; el trabajo no los comparo de forma directa en el conjunto de test completo |
| Esquema multiagente del propio trabajo | 3 x 3,82B como referencia | 512 tokens | Puntuacion de ensayos | MIT | No publicado como checkpoint; rendimiento no significativamente superior |

## Limitaciones y advertencias
- Solo funciona en ingles.
- Entrenado con ensayos argumentativos escolares de una unica fuente (Kaggle AES 2.0); su fiabilidad cae en otros generos, grupos de edad o sistemas de calificacion.
- Devuelve una puntuacion sin justificacion; el proceso de calificacion no es interpretable.
- Debilidad demostrada en los ensayos de puntuacion maxima (6): solo un 34,8% de coincidencia exacta, con tendencia a asignar 5.
- Los resultados proceden de un unico conjunto de datos y una unica particion de test; no se han reproducido en otras colecciones de ensayos.
- El trabajo es de finales de 2024 y no incluye comparaciones con modelos mas recientes.
- No se ha hecho una comparacion equiparable frente a modelos comerciales grandes en el test completo.
- Parte del entrenamiento incluye variantes sinteticas generadas por GPT-4o Mini, lo que puede introducir sesgos del modelo generador.
- La licencia MIT permite uso comercial, pero no hay garantia de precision para decisiones de calificacion de alto impacto; conviene mantener revision humana.
- El limite de 512 tokens de entrenamiento puede truncar ensayos largos si no se gestiona con cuidado.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/DanielHafezi/essayevaluator
- Modelo base: https://huggingface.co/microsoft/Phi-3.5-mini-instruct
- Demo online: https://huggingface.co/spaces/DanielHafezi/essay-evaluator
- Codigo: https://github.com/danielhafezi/EssayEvaluator
- Conjunto de datos original (Kaggle): https://www.kaggle.com/competitions/learning-agency-lab-automated-essay-scoring-2/
