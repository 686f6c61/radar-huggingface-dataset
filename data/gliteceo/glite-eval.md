# gliteceo/glite-eval

## Resumen

glite es un proyecto de investigación de GliteLab (fundado por Winner Ogheneruemu) que explora si un modelo puede aprender a mantener una conversación hablada entrenándose únicamente con audio. El sistema es full-duplex: escucha y habla simultáneamente en dos flujos de audio separados (uno por hablante), lo que le permite modelar turnos de palabra, pausas e interrupciones en lugar de limitarse a responder tras una señal.

La arquitectura consta de un códec neural de audio entrenado desde cero que convierte sonido en tokens discretos y viceversa, y un transformer de aproximadamente 75 millones de parámetros (74,8 M en la ronda 3) que predice los siguientes tokens de audio de ambos hablantes. El entrenamiento es auto-supervisado, sin texto ni transcripciones, y no emplea modelos preentrenados ni LLM internos. Actualmente se encuentra en la ronda 4 (diciembre de 2026), en estado de investigación en curso.

Es relevante porque propone una línea de trabajo poco habitual: conversación hablada aprendida solo desde audio, con evaluación reproducible. No obstante, el propio autor advierte que glite todavía no mantiene conversaciones reales y que este repositorio contiene únicamente las herramientas de evaluación, no los pesos ni el código de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autorregresivo sobre tokens de un codec neural de audio propio; sistema full-duplex de dos flujos |
| Parametros totales | ~75 M (74,8 M en la ronda 3) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (no se publican pesos) |
| Idiomas soportados | Inglés americano (conversación) |
| Licencia | No disponible para el repositorio; datos CANDOR con su propia licencia y Expresso bajo CC BY-NC 4.0 |
| Formato de pesos | No disponible (los pesos no se publican) |

## Arquitectura y entrenamiento

El sistema se compone de dos piezas entrenadas desde cero. Primero, un codec neural de audio que comprime la señal de voz en códigos discretos y la reconstruye; en la ronda 3 se entrenó con 12,47 horas de audio. Segundo, el "cerebro": un transformer de unos 75 M de parámetros que lee los dos flujos de códigos (uno por hablante) y aprende a predecir lo que viene después en ambos, incluyendo los momentos de cambio de turno.

El entrenamiento es auto-supervisado por predicción del siguiente token de audio, sin etiquetas, sin texto y sin transcripciones. Las reglas del proyecto prohíben usar modelos preentrenados o LLM dentro de glite; Whisper se emplea únicamente para evaluar clips ya generados, nunca en el entrenamiento. En la ronda 4 se han introducido un codec entrenado con más audio de CANDOR, aumento de datos (cada conversación se codifica en tres versiones ligeramente distintas), un peso de pérdida extra de 2,0 en los instantes de intercambio de turno y dos evaluaciones más estrictas: una prueba fija de temporización de respuesta y una comprobación de palabras con Whisper con control de audio invertido.

Los resultados publicados de la ronda 3 indican que el cerebro se entrenó hasta unos 45,7k pasos y que la pérdida de validación bajó de 3,76 a aproximadamente 2,80. El autor subraya que una pérdida menor no implica que el modelo hable de forma sensata.

## Capacidades

- Predicción de tokens de audio en dos flujos simultáneos (full-duplex), orientada a modelar turnos de palabra, pausas e interrupciones.
- Codificación y reconstrucción de audio mediante un codec neural propio entrenado desde cero.
- Aprendizaje auto-supervisado sin texto ni transcripciones.
- Evaluación de temporización de respuesta (detección de momentos en que un hablante habla entre 5 y 8 s y se detiene, y medición de si el modelo responde, cuánto espera y si solapa).
- Evaluación de palabras con Whisper y control de audio invertido, con filtrado de bucles de repetición y umbral de confianza.
- No se ha demostrado capacidad de generar palabras reales ni respuestas con significado; el autor no lo reclama.
- Soporte de tool calling, agentes, visión, matemáticas y razonamiento textual: no disponible (el modelo no opera sobre texto).

## Casos de uso

- Investigación en conversación hablada full-duplex: el modelo sirve como banco de pruebas para estudiar cómo emerge el turn-taking desde audio puro, gracias a su representación en dos flujos separados por hablante.
- Reutilización de las herramientas de evaluación: `eval/reply_timing.py` permite analizar grabaciones estéreo de dos personas y medir latencia de respuesta y solapamiento en cualquier sistema conversacional, no solo en glite.
- Validación anti-alucinación en evaluación de voz: `eval/word_check.py` con control de audio invertido sirve para detectar cuándo un transcriptor como Whisper inventa texto fluido a partir de balbuceo, un problema real al evaluar modelos generativos de audio.
- Docencia y reproducción de experimentos: los 31 tests en CPU de `tests/test_eval_tools.py` permiten verificar las herramientas sin audio ni datos, útiles en cursos de procesamiento de voz.
- Línea base para modelos de codec de audio: el enfoque de codec entrenado desde cero con 12,47 h de audio y predicción autorregresiva de códigos es replicable con presupuesto reducido (GPUs T4 gratuitas de Kaggle, unas 30 horas semanales).
- Estudio de mecánicas de interrupción: el peso de pérdida extra en los cambios de turno (2,0 en la ronda 4) es un punto de partida para investigar cómo penalizar o favorecer interrupciones en sistemas de diálogo por voz.
- Evaluación comparativa de sistemas de voz: el formato de manifiesto (`path,kind` con valores como `real` o `glite`) permite mezclar clips reales y generados en una misma batería de pruebas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El único dato cuantitativo reportado es la evolución de la pérdida de validación en la ronda 3, que pasó de 3,76 a aproximadamente 2,80 tras unos 45,7k pasos de entrenamiento. El autor indica explícitamente que no reclama que el modelo produzca palabras reales o respuestas con significado, y que una muestra en modo respuesta de la ronda 3 resultó defectuosa y no se presenta como éxito.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (los pesos no se publican). Por el tamaño del transformer (~75 M de parámetros), la inferencia del "cerebro" sería ligera, pero el coste real depende del codec neural, cuyos requisitos no se detallan.
- GPU recomendadas: no disponible. El entrenamiento se ha realizado en GPUs T4 gratuitas de Kaggle, con un presupuesto aproximado de 30 horas de GPU por semana.
- Cabe en GPU de consumo: probablemente sí para el transformer por tamaño, pero no confirmado al no publicarse pesos ni código de inferencia.
- Opciones de despliegue: no disponible. El repositorio solo incluye herramientas de evaluación en Python (`numpy`, `soundfile`, `scipy`, y `openai-whisper` para la comprobación de palabras), no un runtime de inferencia.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de modelos comparables en la información recibida, y el autor no incluye comparaciones con otros sistemas full-duplex.

## Limitaciones y advertencias

- Estado de investigación en curso (ronda 4, diciembre de 2026): el autor declara que glite todavía no mantiene conversaciones reales.
- No se ha demostrado que el modelo genere palabras reconocibles ni respuestas con sentido; la bajada de pérdida no equivale a calidad conversacional.
- El repositorio no contiene código de entrenamiento, pesos, checkpoints, datos ni audio; solo las herramientas de evaluación.
- Los pesos permanecen privados: los entrenados con CANDOR no se liberarán sin revisar la licencia de CANDOR, y Expresso está bajo CC BY-NC 4.0 (solo uso no comercial).
- Los datos CANDOR no se redistribuyen y no se permite generar medios sintéticos de sus participantes; glite nunca habla con la voz de un participante de CANDOR.
- Idioma limitado a inglés americano conversacional.
- La evaluación con Whisper puede producir texto fluido a partir de balbuceo; por eso se usa el control de audio invertido, pero el propio método reconoce sus límites.
- La principal restricción actual es de cómputo: GPUs T4 gratuitas de Kaggle con unas 30 horas semanales.
- Riesgo de alucinación en el sentido de generar audio plausible pero sin contenido léxico real; no es un riesgo de alucinación textual porque el modelo no maneja texto.
- Sesgos conocidos: no disponibles.

## Enlaces

- Repositorio de Hugging Face: https://huggingface.co/gliteceo/glite-eval
- Sitio del proyecto: https://glitelab.top/
- CANDOR corpus (Reece et al., 2023, Science Advances 9(13)): no disponible enlace directo en la información recibida
- Expresso (Nguyen et al., INTERSPEECH 2023, CC BY-NC 4.0): no disponible enlace directo en la información recibida
