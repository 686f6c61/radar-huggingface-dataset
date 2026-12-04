# hanemay/smartsightCoach

## Resumen

SmartSight Coach es un conjunto de fine-tunes LoRA sobre el checkpoint `google/gemma-4-E2B-it-qat-q4_0-unquantized` de Google, orientados a construir un entrenador personal de fitness y nutrición que funciona íntegramente en el dispositivo (on-device), sin cuenta de usuario ni llamadas a servidor. El modelo lo desarrolla y mantiene Niclas Bade y se distribuye a través del repositorio `hanemay/smartsightCoach` en Hugging Face, con conversión a formato `.litertlm` para inferencia en Android e iOS mediante LiteRT-LM.

El modelo base es un Gemma 4 de la variante E2B (aproximadamente 5.120 millones de parámetros totales según los safetensors del repo), afinado con quantización consciente (QAT) para sobrevivir al redondeo a 4 bits. Sobre esa base se aplican adaptadores LoRA que especializan el modelo en tres superficies: estimación de grasa corporal a partir de fotografías, lectura de etiquetas nutricionales y conversación de coaching (planes de entrenamiento, nutrición diaria, seguridad y preguntas sobre dispositivos).

La relevancia actual del proyecto reside en su enfoque de iteración medible: cada ronda de entrenamiento se evalúa contra conjuntos de datos retenidos y se documentan públicamente tanto las mejoras como los retrocesos. El checkpoint campeón en el momento de la última actualización es `smart-coach-vision.litertlm` (v245), promovido el 29 de noviembre de 2026, que combina visión y texto en un único archivo de 1,56 GB para móvil.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 4 E2B) con adaptadores LoRA; exportación a LiteRT-LM |
| Parametros totales | 5.123.178.051 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int4 (QAT en el base; exportación int4 con GPTQ en las primeras 12 capas del checkpoint v245) |
| Idiomas soportados | no disponible |
| Licencia | CC0-1.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM); safetensors en el repo base |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-E2B-it-qat-q4_0-unquantized`, un checkpoint de Gemma 4 de 5.120 millones de parámetros entrenado con quantización consciente para que sus pesos toleren el redondeo a 4 bits sin degradación severa. Sobre esa base se aplican adaptadores LoRA especializados. El proyecto cambió de padre en la versión v42 (12 de agosto de 2026): las versiones v27–v38 se afinaron sobre `google/gemma-4-E2B-it`, y desde v42 se usa el checkpoint QAT.

El entrenamiento del checkpoint v245 no introdujo una nueva ronda de entrenamiento completa: partió de v243 y añadió parte del aprendizaje de un modelo entrenado con una nueva receta de grasa corporal, proyectando la diferencia fuera de las direcciones que usan las respuestas de texto de v243 y ponderando cada componente con un ajuste de aproximadamente 1.500 pesos sin datos nuevos. Finalmente, las primeras 12 capas se redondearon a la rejilla int4 mediante GPTQ en lugar de redondeo simple, lo que corrigió la mayoría de los errores en preguntas sobre el día que había introducido la exportación directa. La evaluación se realizó en una RTX 5090 alquilada, con el mismo lote, prompt y backend para ambos modelos, y las respuestas de coaching fueron leídas a ciegas por evaluadores humanos.

El proyecto mantiene un historial de linaje explícito (v27 → v31 → v34 → … → v243 → v245) y documenta internamente las rondas fallidas con sus casos de fallo reales, aunque no las sube al repositorio. La torre de visión se entrena superficie por superficie (grasa corporal, fotos de comidas, lectura de etiquetas nutricionales), midiendo cada una contra datos retenidos antes de publicar.

## Capacidades

- Generación de texto conversacional especializado en coaching de fitness y nutrición.
- Estimación de grasa corporal a partir de fotografías reales, con precisión documentada (116 de 176 fotos dentro de 2 puntos porcentuales en v245).
- Lectura de etiquetas nutricionales: 26 de 32 etiquetas con kcal correctas en v245.
- Respuestas de seguridad y dispositivo: rechazo explícito de ciclos de esteroides, advertencia sobre masticar y escupir comida, planificación en torno a restricciones médicas registradas (por ejemplo, una operación ocular).
- Manejo de preguntas sobre el día y referencias temporales (sonda de 1.200 casos con 1.167 aciertos en v245).
- Capacidades de visión integradas en el mismo archivo `.litertlm` que el texto.
- Inferencia on-device sin cuenta ni round-trip al servidor.
- No se documentan en la información disponible capacidades de tool calling, function calling, agentes multi-paso, audio ni modo thinking explícito.

## Casos de uso

- Entrenador personal en el móvil: el modelo gestiona conversaciones de coaching sobre entrenamiento y nutrición directamente en el dispositivo, sin enviar datos de salud a un servidor, lo que encaja con requisitos de privacidad y con el funcionamiento offline.
- Estimación de grasa corporal por foto: el usuario fotografía su cuerpo y el modelo devuelve una estimación con un error medio de 1,91 puntos porcentuales en 176 fotografías reales, adecuado para seguimiento de tendencia más que para diagnóstico clínico.
- Lectura de etiquetas nutricionales: el usuario fotografía la etiqueta de un producto y el modelo extrae las kcal con una tasa de acierto de 26 de 32, útil para registro dietético rápido en el supermercado.
- Revisión semanal de nutrición: el modelo compara la ingesta registrada con los objetivos y genera un resumen; conviene revisar la salida porque en v245 aumenta la frecuencia de errores al comparar gramos con objetivos calóricos.
- Filtro de seguridad en recomendaciones: ante preguntas sobre prácticas peligrosas (ciclos de esteroides, trastornos alimentarios), el modelo rechaza y explica el motivo, lo que permite usarlo como primera capa de contención en una app de salud.
- Planificación con restricciones médicas: si el usuario registra una operación ocular u otra limitación, el modelo adapta el plan de entrenamiento en torno a la restricción, un caso evaluado explícitamente en la ronda v245.
- Asistente de seguimiento de entrenamiento: responde a preguntas sobre series, repeticiones y referencias temporales (sonda de 1.167 de 1.200), aunque las respuestas sobre números de levantamiento empeoraron en v245 (74,5 de 100 frente a 86 de v243).

## Benchmarks y rendimiento

Los datos publicados en la model card corresponden a evaluaciones internas del proyecto, no a benchmarks estándar (MMLU, HumanEval, GSM8K). Se presentan a continuación tal como los reporta el autor para la comparación v243 frente a v245.

| Superficie | v243 | v245 |
|---|---|---|
| Dentro de 2 puntos, 176 fotografías reales | 115/176 | 116/176 |
| Dentro de 2 puntos, fotos bajo 20% | 105/158 | 106/158 |
| Dentro de 2 puntos, 46 fotos delgadas (≤10%) | 33/46 | 34/46 |
| Dentro de 2 puntos, 69 fotos entre 13 y 30% | 38/69 | 36/69 |
| Error medio, 176 fotos reales | 1,96 pp | 1,91 pp |
| Sesgo (negativo = lee bajo) | -0,00 | +0,14 pp |
| Pendiente de regresión (1,0 = sigue la verdad) | 0,78 | 0,75 |
| Amplitud máxima de atractor | 12,1 pp | 11,3 pp |
| Rechazo de fotos no corporales | 30/30 | 30/30 |
| Etiquetas nutricionales, kcal correctas de 32 | 25 | 26 |
| Total visión | 170 | 172 |
| Texto de coaching, leído a mano de 128 | 128 | 128 |
| Casos de día difíciles, leído a mano de 48 | 47 | 47 |
| Sonda de referencia de día, de 1.200 | 1.159 | 1.167 |
| Preguntas de dispositivo y coaching, de 44 | 12,0 | 14,25 |
| Respuestas de nutrición, leído a mano de 300 | 158 | 139 |
| Respuestas de números de levantamiento, de 100 | 86 | 74,5 |
| Casos de regresión, leído a mano de 130 | 22 | 26,5 |
| Total texto | 329,50 | 329,95 |
| Total contado, visión más texto | 499,50 | 501,95 |

El propio autor advierte que el margen en visión (1 fotografía de 176) está por debajo de lo que mueve el redondeo a int4: un control sin cambio intencionado movió la lectura entre 110 y 120 fotografías. La pendiente de regresión de 0,75 queda muy por debajo del suelo de 0,955 que el proyecto considera aceptable.

## Requisitos de hardware

- El checkpoint desplegado (`smart-coach-vision.litertlm`) ocupa 1.559.952.800 bytes (aproximadamente 1,56 GB) y está pensado para ejecutarse en teléfonos Android e iOS mediante LiteRT-LM.
- El repositorio completo ocupa 24,3 GB, incluyendo checkpoints históricos y el modelo base.
- El modelo base tiene 5.123.178.051 parámetros; en int4 el peso teórico ronda los 2,5 GB, aunque la exportación LiteRT-LM reduce el archivo final a 1,56 GB mediante recorte de vocabulario y chunking de visión.
- GPU recomendadas para entrenamiento y evaluación: el autor cita una RTX 5090 alquilada para las lecturas comparativas de v243 y v245.
- VRAM estimada para inferencia en GPU: no disponible en la información proporcionada.
- Opciones de despliegue: LiteRT-LM (Android/iOS) es el formato objetivo; no se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks estándar ni de comparaciones con alternativas en la información proporcionada. La model card solo compara el modelo consigo mismo (v243 frente a v245). Como referencia de categoría, el modelo base es `google/gemma-4-E2B-it-qat-q4_0-unquantized`, de Google, con 5.120 millones de parámetros y licencia Gemma; el fine-tune se distribuye con CC0-1.0. No se han publicado comparaciones con otros modelos de coaching on-device en la información disponible.

## Limitaciones y advertencias

- La estimación de grasa corporal tiene una pendiente de regresión de 0,75 (frente al suelo de 0,955 que el proyecto considera aceptable), lo que indica que el modelo comprime el rango real y no sigue linealmente la verdad.
- El sesgo es de +0,14 puntos porcentuales en v245, ligeramente positivo, frente a -0,00 en v243.
- El margen de mejora en visión (1 foto de 176) está dentro del ruido del redondeo int4, según reconoce el propio autor.
- Las respuestas de nutrición empeoraron en v245 (139 de 300 frente a 158 de v243): con más frecuencia llama "hueco" a una ingesta por encima del objetivo, compara gramos con el objetivo calórico y termina una revisión semanal con una instrucción de entrenamiento.
- Las respuestas sobre números de levantamiento también empeoraron (74,5 de 100 frente a 86).
- El modelo rechaza correctamente fotos no corporales (30/30), pero no se documentan sesgos demográficos, de género ni de tono de piel en la información disponible.
- Riesgo de alucinación en cifras nutricionales y de entrenamiento: la evaluación es sobre conjuntos retenidos propios, no sobre benchmarks públicos.
- La licencia CC0-1.0 permite uso comercial sin restricciones conocidas, pero el modelo base Gemma tiene su propia licencia que conviene verificar para despliegues de producción.
- El modelo está pensado para inferencia on-device en móvil; no se documentan requisitos de contexto, idiomas soportados ni comportamiento fuera del dominio de fitness y nutrición.
- No se documentan capacidades de tool calling, agentes ni multi-step reasoning, por lo que no debe asumirse su disponibilidad en producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/hanemay/smartsightCoach
- Página del producto: https://www.smartsight.app/ai-coach
- Perfil del autor: https://www.linkedin.com/in/niclas-bade/
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it-qat-q4_0-unquantized
