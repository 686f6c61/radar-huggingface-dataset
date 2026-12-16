# m-lagnajit/ctd-student-f-deberta

## Resumen

ctd-student-f-deberta es un clasificador de texto en inglés desarrollado por Lagnajit Moharana (m-lagnajit) que recibe en una sola pasada un texto, una pregunta y una lista de opciones, y devuelve una probabilidad calibrada para cada opción. Se basa en DeBERTa-v3-base (unos 184 millones de parámetros) y forma parte de la replicación pre-registrada del informe técnico "Calibrated Typed Decisions" (versión 2), empleando como profesor a Phi-4 para generar etiquetas suaves.

El repositorio contiene tres estudiantes entrenados con semillas distintas cuyas probabilidades se promedian. La propuesta es relevante porque aborda un problema práctico de los clasificadores pequeños: la calibración de la confianza cuando se enfrentan a conjuntos de etiquetas nuevos del mismo tipo (intenciones, emociones, sentimiento de reseñas, propósitos de cita). Según la model card, obtiene el menor log loss entre los estudiantes de tamaño base en SNIPS (intenciones no vistas) y valores competitivos en datos familiares.

No está pensado para tipos de juicio nuevos: en PubMedQA rinde claramente peor que su hermano ctd-student-f y en CommonsenseQA resulta sobreconfiado, como el resto de estudiantes del proyecto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DeBERTa-v3-base) con un scorer lineal compartido sobre un marcador `[MASK]` antes de cada opción |
| Parametros totales | ~184 millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (los inputs más largos se recortan, solo el texto, nunca las opciones) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés |
| Licencia | MIT |
| Formato de pesos | No disponible (el repo ocupa 1,1 GB e incluye `ctd_student.py` y `dials.json`; se carga con `CalibratedStudent.from_pretrained`) |

## Arquitectura y entrenamiento

El estudiante es DeBERTa-v3-base con un scorer lineal compartido que se aplica sobre un marcador `[MASK]` insertado antes de cada opción, de modo que el modelo puntúa todas las opciones en una única pasada. El objetivo de entrenamiento es `0.5 × one-hot(gold) + 0.5 × etiqueta suave corregida de Phi-4`, calculado sobre las 16.995 preguntas de entrenamiento del dataset `m-lagnajit/calibrated-typed-decisions` (versión 2.2 de las etiquetas de Phi-4). En GoEmotions las etiquetas suaves provienen de anotadores humanos.

La receta emplea 3 épocas, batch 16, AdamW con weight decay 0,01, learning rates de 3e-5 para el cuerpo y 1e-3 para el scorer, 10 % de warmup, gradient clipping de 1,0 y precisión mixta, conservando la época con menor log loss de validación. Además, cada semilla tiene sus propios "diales" de calibración ajustados en validación (`dials.json`): una temperatura para preguntas de elección y una temperatura más un desplazamiento de "sí" para preguntas de tipo sí/no. El repositorio agrupa tres semillas cuyas probabilidades se promedian en inferencia.

## Capacidades

- Clasificación de texto con opciones múltiples (hasta 8 opciones) en una sola pasada, devolviendo probabilidades calibradas por opción.
- Preguntas de elección entre opciones con descripciones opcionales de cada opción.
- Preguntas de tipo sí/no con desplazamiento de calibración específico.
- Destilación de conocimiento desde un profesor LLM (Phi-4) mediante etiquetas suaves.
- Calibración de confianza mediante temperaturas ajustadas por semilla.
- No soporta tool calling, agentes, razonamiento multi-paso, visión ni audio.
- Capacidad multilingüe: no disponible (solo inglés).

## Casos de uso

- Clasificación de intenciones en atención al cliente: el modelo recibe el mensaje del cliente y una lista de intenciones (por ejemplo, "card arrival", "lost or stolen card") y devuelve una probabilidad calibrada por intent, lo que permite enrutar conversaciones y umbralizar derivaciones a agentes humanos cuando la confianza es baja.
- Detección de emociones en reseñas o comentarios: con opciones como las etiquetas de GoEmotions, el modelo asigna probabilidades a cada emoción en una pasada, útil para monitorización de sentimiento con confianza explícita.
- Clasificación de sentimiento de reseñas de producto: las probabilidades calibradas permiten agregar puntuaciones y detectar casos ambiguos sin necesidad de un LLM grande en producción.
- Clasificación de propósitos de cita (citation purposes) en textos científicos: el modelo puntúa opciones como "background", "method" o "result" sobre fragmentos cortos, integrándose en pipelines de análisis bibliográfico.
- Clasificación de nuevos conjuntos de etiquetas del mismo tipo: según la model card, en SNIPS (intenciones no vistas) obtiene accuracy 0,977 y log loss 0,089, por lo que es adecuado para desplegar sobre taxonomías nuevas de intenciones similares a las de entrenamiento.
- Filtrado previo en pipelines de datos: usar el modelo como primera etapa para descartar o priorizar ejemplos según la probabilidad calibrada antes de pasar a un modelo mayor.
- Evaluación de calibración en investigación: el repositorio incluye tres semillas y diales por semilla, lo que facilita reproducir experimentos de calibración y comparar log loss y ECE frente a otros estudiantes del proyecto.

## Benchmarks y rendimiento

Resultados medidos sobre los archivos del repositorio (ensemble de tres semillas, cada una con sus diales ajustados en validación). La última columna muestra estudiantes individuales, media (mínimo–máximo).

| Test | Accuracy | ECE | Log loss | Log loss, estudiantes individuales |
|---|---|---|---|---|
| Datos familiares (split de test) | 0,930 | 0,007 | 0,213 | 0,228 (0,227–0,230) |
| Nuevo conjunto de etiquetas (SNIPS) | 0,977 | 0,030 | 0,089 | 0,097 (0,087–0,109) |
| Nuevo tipo de juicio (PubMedQA) | 0,571 | 0,113 | 0,993 | 1,018 (0,976–1,049) |
| Sentido común cotidiano (CommonsenseQA) | 0,437 | 0,123 | 1,453 | 1,502 (1,473–1,524) |

Referencias de la model card: ctd-student-f obtiene log loss 0,910 en PubMedQA; predecir siempre las frecuencias de etiquetas da 0,937 en PubMedQA; adivinar entre las cinco respuestas de CommonsenseQA da accuracy 0,200.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con ~184 millones de parámetros en fp16 el peso ocupa aproximadamente 0,37 GB, más activaciones y el código de inferencia.
- GPU recomendadas: no disponible; por tamaño, cualquier GPU con al menos unos pocos GB de VRAM es suficiente.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superiores), aunque el autor no publica requisitos concretos.
- Opciones de despliegue: carga mediante `transformers>=4.48`, `safetensors`, `huggingface_hub`, `sentencepiece` y `protobuf`, usando el módulo `ctd_student.py` del repositorio; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ctd-student-f-deberta | ~184 M (DeBERTa-v3-base) | 512 tokens | SNIPS log loss 0,089; PubMedQA log loss 0,993 | MIT | Hugging Face (`m-lagnajit/ctd-student-f-deberta`) |
| ctd-student-f | No disponible | No disponible | PubMedQA log loss 0,910 | No disponible en la información | Hugging Face (`m-lagnajit/ctd-student-f`) |
| ctd-student-e | No disponible (ModernBERT) | No disponible | No disponible | No disponible en la información | Hugging Face (`m-lagnajit/ctd-student-e`) |

La model card indica que las comparaciones con los otros estudiantes son descriptivas: este estudiante no se probó cabeza a cabeza bajo la regla de doble comprobación del informe.

## Limitaciones y advertencias

- Solo inglés.
- Máximo 8 opciones por consulta.
- Los inputs de más de 512 tokens se recortan (solo el texto, nunca las opciones), lo que puede perder información relevante.
- Calibrado sobre datos similares a sus fuentes de entrenamiento; lejos de ellos su confianza puede ser excesiva.
- En PubMedQA (nuevo tipo de juicio) rinde claramente peor que ctd-student-f.
- En CommonsenseQA es sobreconfiado, igual que el resto de estudiantes del proyecto.
- Los diales se ajustaron en datos familiares y pueden corregir de más o de menos en datos muy distintos; la model card recomienda comprobar en una pequeña muestra etiquetada si el modelo peca de cauteloso o de confiado antes de fiarse de su confianza.
- Las comparaciones con otros estudiantes son descriptivas y no se realizaron bajo la regla de doble comprobación del informe.
- Licencia MIT para los pesos; los datos de entrenamiento derivan de CLINC150 (CC BY 3.0), Banking77 y MASSIVE (CC BY 4.0), GoEmotions, Amazon Polarity y SciCite (Apache 2.0), por lo que conviene revisar las condiciones de atribución del dataset.
- Riesgo de alucinación: no aplica en el sentido de generación libre, pero sí el riesgo de asignar alta probabilidad a opciones incorrectas fuera de la distribución de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/m-lagnajit/ctd-student-f-deberta
- Dataset: https://huggingface.co/datasets/m-lagnajit/calibrated-typed-decisions
- Informe técnico: https://lagnajitmoharana.web.app/calibrated-typed-decisions-technical-report.pdf
- Blog post: https://lagnajitmoharana.web.app/how-sure-is-sure-understanding-llm-calibration
- Código: https://github.com/Lagnajit09/100x_AI_ML/tree/main/calibrated-typed-decision
- Hermano ctd-student-f: https://huggingface.co/m-lagnajit/ctd-student-f
- Hermano ctd-student-e: https://huggingface.co/m-lagnajit/ctd-student-e
- Modelo base: https://huggingface.co/microsoft/deberta-v3-base
