# MHkhan50/dkt-knowledge-tracing-assist2009-statics2011

## Resumen

Repositorio de dos modelos LSTM de Deep Knowledge Tracing (DKT) publicados por Muzammal Hussain (MHkhan50) para predecir la probabilidad de que un estudiante acierte la siguiente respuesta a partir de su historial de aciertos y errores por habilidad. Se entrenan sobre los conjuntos de datos educativos ASSISTments 2009 (updated) y STATICS 2011, siguiendo los splits estándar de DKVMN con separación estricta de estudiantes entre entrenamiento y test.

Cada modelo es una red pequeña: embedding de tamaño 100 que codifica la combinación de habilidad e indicador de acierto, una capa LSTM de 100 unidades con dropout 0,2 y una capa lineal con una salida por habilidad. El objetivo declarado es servir de base para investigación en políticas de tutoría personalizada, no para calificar estudiantes. El repositorio incluye pesos en safetensors y configuración JSON para cada conjunto de datos, y el código de entrenamiento y comparación con modelos basados en conteo está en un repositorio de GitHub del autor.

La relevancia es metodológica: proporciona una línea base reproducible de DKT frente a modelos de conteo como PFA, con AUC de test de 0,820 (media de 3 semillas) en ASSISTments 2009 y 0,830 en STATICS 2011, frente a 0,734 y 0,818 respectivamente para el mejor modelo de conteo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LSTM de una capa con embedding de entrada y capa lineal de salida (Deep Knowledge Tracing, Piech et al., 2015) |
| Parametros totales | no disponible (no se publica el recuento exacto; embedding de 100, LSTM de 100 unidades y capa lineal de salida por habilidad) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | ventanas de 200 respuestas del historial del estudiante |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible (modelo tabular sobre identificadores de habilidad, no procesa texto) |
| Licencia | MIT |
| Formato de pesos | safetensors (model.safetensors) y config.json por carpeta |

## Arquitectura y entrenamiento

La arquitectura sigue el diseño DKT original: cada interacción se representa mediante un embedding de tamaño 100 que combina el identificador de habilidad con el indicador de acierto (índice `skill + n_skills × correct`), se procesa con una única capa LSTM de 100 unidades con dropout 0,2 y se proyecta mediante una capa lineal con una salida por habilidad. En inferencia se lee la salida correspondiente a la siguiente habilidad para obtener la probabilidad de acierto. Las secuencias de entrada se cortan en ventanas de 200 respuestas.

El entrenamiento usa Adam con tasa de aprendizaje 0,001, 20 épocas y tamaño de lote 64, sobre los splits de entrenamiento y test estándar de DKVMN, con estudiantes de test nunca vistos en entrenamiento. No se documenta un ajuste de hiperparámetros más allá de esta única configuración, ni uso de RLHF/DPO (no aplica a este tipo de modelo). Se incluyen dos variantes: una para ASSISTments 2009 (updated) y otra para STATICS 2011.

## Capacidades

- Predicción de la probabilidad de acierto de la siguiente respuesta dado el historial de (habilidad, acierto/error) del estudiante.
- Modelado secuencial de conocimiento mediante LSTM sobre ventanas de hasta 200 interacciones.
- Clasificación tabular (pipeline `tabular-classification`) orientada a datos educativos.
- Evaluación por habilidad: la capa de salida produce una predicción por cada habilidad del conjunto de datos.
- No procesa texto ni lenguaje natural; no tiene capacidades multilingües, de visión, audio ni tool calling.
- No dispone de modo de razonamiento ni de soporte de agentes.

## Casos de uso

- Investigación en knowledge tracing: comparar DKT frente a modelos de conteo (PFA, BKT) usando los splits estándar y las métricas AUC reportadas.
- Simulación de políticas de tutoría: usar las probabilidades predichas como señal para estudiar qué ejercicios recomendar a continuación en un entorno de investigación.
- Línea base reproducible en papers: servir como referencia DKT con pesos publicados y configuración fija para replicar experimentos.
- Análisis de dominio por habilidad: inspeccionar las salidas de la capa lineal para identificar habilidades con mayor probabilidad de error en un estudiante o cohorte sintética.
- Docencia y formación: ejemplo didáctico de una red LSTM pequeña aplicada a datos tabulares secuenciales, con código de entrenamiento disponible en GitHub.
- Experimentos de ablación sobre longitud de ventana: el corte en ventanas de 200 respuestas permite estudiar el efecto del historial disponible en la precisión de la predicción.

## Benchmarks y rendimiento

| Conjunto de datos | Modelo | Test AUC |
|---|---|---|
| ASSISTments 2009 (updated) | DKT (este repo, media de 3 semillas) | 0,820 |
| ASSISTments 2009 (updated) | Mejor modelo de conteo (PFA + student) | 0,734 |
| STATICS 2011 | DKT (este repo, media de 3 semillas) | 0,830 |
| STATICS 2011 | Mejor modelo de conteo (PFA + student) | 0,818 |

El valor AUC de una semilla concreta está en `results.json` de cada carpeta, no en la model card. No se publican resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de lenguaje, ya que el modelo no es de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja, del orden de decenas de MB; el modelo es una LSTM de 100 unidades con embedding de 100 y una capa lineal de salida por habilidad.
- GPU recomendadas: cualquier GPU consumer sirve; también es viable en CPU.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos unos cientos de MB libres (incluso integradas).
- Opciones de despliegue: PyTorch con `safetensors.torch.load_file` y reconstrucción de capas con `learnpath.dkt` (nombres `emb`, `lstm`, `out`); no se documenta soporte en vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Test AUC | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DKT (este repo, ASSIST2009) | no disponible (LSTM 100 unidades) | 200 respuestas | 0,820 (media 3 semillas) | MIT | Hugging Face + GitHub |
| DKT (este repo, STATICS2011) | no disponible (LSTM 100 unidades) | 200 respuestas | 0,830 (media 3 semillas) | MIT | Hugging Face + GitHub |
| PFA + student (modelo de conteo) | no disponible | no aplica | 0,734 (ASSIST2009) / 0,818 (STATICS2011) | no disponible | Referencia en el repositorio del autor |
| DKVMN | no disponible | no disponible | no disponible en la información proporcionada | no disponible | Splits de referencia citados |

## Limitaciones y advertencias

- No está ajustado: el autor indica que usa una única configuración de hiperparámetros, sin búsqueda ni tuning.
- Predicciones destinadas a investigación sobre políticas de tutoría; el autor advierte explícitamente que no deben usarse para calificar estudiantes.
- Sesgos conocidos: no se documentan sesgos específicos, pero el rendimiento depende de la distribución de estudiantes y habilidades de ASSISTments 2009 y STATICS 2011, y puede degradarse fuera de esos conjuntos.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero las probabilidades predichas son estimaciones y pueden ser poco fiables con historiales cortos o habilidades poco representadas.
- Limitaciones de contexto: las secuencias se cortan en ventanas de 200 respuestas, por lo que el historial más allá de esa ventana no se considera.
- Idioma: no procesa texto; los identificadores de habilidad son específicos de cada conjunto de datos.
- Licencia MIT para los pesos, pero los datos de entrenamiento (ASSISTments, STATICS vía el repositorio DKVMN) mantienen sus propios términos.
- El repositorio tiene 0,0 GB de tamaño declarado y 48 descargas; es un proyecto de investigación pequeño sin garantías de mantenimiento.

## Enlaces

- Hugging Face: https://huggingface.co/MHkhan50/dkt-knowledge-tracing-assist2009-statics2011
- GitHub (código, preparación de datos y comparación con modelos de conteo): https://github.com/MHKhan50/education-personalised-learning-agents
- ORCID del autor: https://orcid.org/0009-0001-2570-5686
- Página del autor: https://masmatixinnovations.co.uk/muzammal-hussain.html
- Referencia DKT: Piech et al., 2015 (Deep Knowledge Tracing)
