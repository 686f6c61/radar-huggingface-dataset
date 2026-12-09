# laurinplank/depression_datadriven_narrative_plank2027b

## Resumen

`depression_datadriven_narrative_plank2027b` es un modelo de evaluación lingüística (Language-Based Assessment Model, L-BAM) desarrollado por el autor `laurinplank`, cuyo objetivo es estimar la severidad de sintomas depresivos según el inventario BDI-II (Beck Depression Inventory-II) a partir de narrativas escritas. No se trata de un modelo generativo de lenguaje, sino de un regresor estadístico clásico que opera sobre embeddings de frases: concretamente, una regresión por mínimos cuadrados parciales (PLS) de una sola componente entrenada sobre representaciones del modelo `mixedbread-ai/deepset-mxbai-embed-de-large-v1`.

El modelo está pensado para investigación en psicología computacional y lingüística clínica, y se distribuye como un artefacto serializado en formato `.pkl` cargable con `joblib`, dentro del ecosistema `scikit-learn`. Su validación declarada abarca textos en inglés y alemán, lo que lo hace relevante para estudios transculturales que comparan marcadores lingüísticos de depresión en ambos idiomas.

La relevancia actual del modelo reside en su enfoque ligero y reproducible: frente a aproximaciones basadas en LLM generativos, un PLS de una componente sobre embeddings ofrece bajo coste computacional, interpretabilidad lineal y facilidad de auditoría. No obstante, se trata de un artefacto de investigación con cero descargas y sin métricas publicadas en la información disponible, por lo que no debe emplearse en contextos clínicos reales sin validación independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Regresión por mínimos cuadrados parciales (PLS) de 1 componente sobre embeddings de frases |
| Parametros totales | No disponible (modelo lineal; el número de coeficientes depende de la dimensionalidad del embedding de entrada) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de regresión sobre un vector de embedding por texto; la longitud la determina el modelo de embeddings subyacente) |
| Tipos de cuantizacion | No disponible (artefacto `.pkl` de `scikit-learn`; no admite cuantización tipo GGUF/AWQ) |
| Idiomas soportados | Inglés (en), alemán (de) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | `.pkl` (serialización `joblib` de `scikit-learn`); requiere `scikit-learn==1.8.0` |

## Arquitectura y entrenamiento

El modelo no es una red neuronal entrenada de extremo a extremo, sino un pipeline de dos etapas. La primera etapa es un codificador de frases preentrenado, `mixedbread-ai/deepset-mxbai-embed-de-large-v1`, que transforma cada texto en un vector denso. La segunda etapa es una regresión PLS de una única componente latente, ajustada para predecir la puntuación BDI-II a partir de esos vectores. La elección de PLS con una sola componente sugiere una búsqueda deliberada de simplicidad y regularización fuerte, apropiada para muestras pequeñas típicas en estudios psicológicos.

No se especifican en la información disponible el número de textos de entrenamiento, la composición del corpus, el idioma de origen de las muestras ni si hubo ajuste fino del codificador de embeddings. Tampoco se documenta ningún proceso de RLHF, DPO ni calibración posterior. La validación declarada en la model card menciona textos en inglés y alemán, pero sin detallar tamaños de los conjuntos de validación ni métricas de error.

## Capacidades

- Estimación de severidad depresiva según BDI-II a partir de texto libre escrito por el sujeto.
- Procesamiento de narrativas en inglés y alemán.
- Salida de un valor continuo (puntuación BDI-II estimada) por cada texto de entrada.
- Integración sencilla en pipelines de Python mediante `scikit-learn`, `joblib` y `sentence-transformers`.
- No soporta generación de texto, razonamiento, código, matemáticas ni visión.
- No soporta tool calling ni function calling.
- No está diseñado para razonamiento multi-paso ni para uso como agente.
- No dispone de modo de razonamiento explícito ni etiquetas think.

## Casos de uso

- Investigación en psicolingüística clínica: cuantificar correlaciones entre marcadores léxicos y puntuaciones BDI-II en corpus anotados, usando el modelo como extractor de una señal escalar reproducible y auditable.
- Estudios transculturales inglés-alemán: comparar la capacidad predictiva del mismo pipeline en ambos idiomas para detectar sesgos idiomáticos en los embeddings subyacentes.
- Réplica y extensión metodológica: servir como línea base ligera frente a enfoques basados en LLM generativos en experimentos de evaluación automática de depresión.
- Docencia y formación: ejemplo didáctico de pipeline completo (embeddings + regresión) en cursos de NLP clínico, con dependencias mínimas y código de carga explícito.
- Preprocesado en estudios longitudinales: aplicar el modelo a diarios o narrativas recogidas en múltiples oleadas para explorar tendencias temporales, siempre con supervisión de investigadores.
- Auditoría de sesgos en embeddings: analizar cómo un codificador alemán preentrenado propaga sesgos demográficos al puntuar textos de distinta procedencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el regresor PLS es prácticamente despreciable; el coste real proviene del codificador `deepset-mxbai-embed-de-large-v1`, que requiere varios GB de VRAM según precisión (no disponible el dato exacto en la información proporcionada).
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060 en adelante) es suficiente para el codificador; A100 o H100 no aportan ventaja para este tamaño.
- Cabe en GPU consumer: sí, siempre que el codificador de embeddings quepa en memoria (típicamente cualquier GPU con 8 GB o más).
- Opciones de despliegue: `sentence-transformers` para el codificador más `joblib` para el PLS; también es viable ejecución en CPU para lotes pequeños.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|
| `depression_datadriven_narrative_plank2027b` | PLS sobre embeddings | en, de | CC-BY-4.0 | Hugging Face, 0 descargas |
| Modelos L-BAM de la misma familia (`plank2027b`) | PLS sobre embeddings | no disponible | no disponible | no disponible en la información |
| Clasificadores de depresión basados en BETO/XLM-R | Fine-tuning de transformer | es, en, multilingüe | variable | no disponible en la información |
| Enfoques con LLM generativos para evaluación psicológica | LLM zero/few-shot | multilingüe | variable | no disponible en la información |

No se dispone de datos comparativos de rendimiento entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Modelo de investigación con cero descargas y sin métricas publicadas: no hay evidencia empírica disponible sobre su precisión fuera del conjunto de validación del autor.
- Riesgo elevado de sobreajuste: una PLS de una sola componente sobre embeddings de alta dimensionalidad y con muestras psicológicas habitualmente pequeñas puede generalizar mal.
- No es una herramienta diagnóstica: la puntuación BDI-II estimada no sustituye una evaluación clínica ni un cuestionario administrado por profesionales.
- Sesgos potenciales: el codificador subyacente puede introducir sesgos de género, edad, cultura o nivel educativo que se propagan a la predicción.
- Limitación idiomática: solo validado en inglés y alemán; su uso en otras lenguas no está respaldado.
- Dependencia de versión: requiere `scikit-learn==1.8.0`; otras versiones pueden romper la deserialización del `.pkl`.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero ello no implica idoneidad clínica ni exime de las obligaciones éticas y regulatorias aplicables a datos de salud.
- Advertencia ética: el uso sobre textos de personas reales exige consentimiento informado, anonimización y revisión por un comité de ética.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/laurinplank/depression_datadriven_narrative_plank2027b
- Codificador de embeddings: https://huggingface.co/mixedbread-ai/deepset-mxbai-embed-de-large-v1
- Documentación de `sentence-transformers`: https://www.sbert.net/
- Documentación de `scikit-learn` (PLS): https://scikit-learn.org/stable/modules/generated/sklearn.cross_decomposition.PLSRegression.html
- Documentación de `joblib`: https://joblib.readthedocs.io/
