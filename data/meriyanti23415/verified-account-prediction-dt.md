# meriyanti23415/verified-account-prediction-dt

## Resumen

El modelo `verified-account-prediction-dt` es un clasificador binario tabular publicado por el usuario meriyanti23415 en Hugging Face. Su objetivo es predecir si una cuenta que publica tuits sobre temática financiera está verificada (`verified` = 1) o no (`verified` = 0), a partir de metadatos de la cuenta y del contenido del tuit. Se trata de un árbol de decisión ajustado ("tuned"), entrenado sobre el dataset público Stockerbot Twitter Dataset, que recopila tuits financieros con información de emisores de bolsa.

No es un modelo de lenguaje ni una red neuronal: es un clasificador clásico de machine learning supervisado, serializado probablemente con joblib, que requiere un pipeline de preprocesado previo (escalado de variables numéricas y codificación de variables categóricas). Su relevancia es limitada y muy específica: sirve como ejemplo didáctico de clasificación tabular con clases altamente desbalanceadas y como posible filtro de primera línea en un sistema mayor de análisis de tuits financieros.

El rendimiento declarado es bajo: accuracy del 62,30 % con un recall de solo el 29,17 % y una precisión del 1,00 % para la clase positiva, lo que refleja que el modelo apenas detecta cuentas verificadas y lo hace con muchísimos falsos positivos. La clase positiva representa solo el 1,28 % del dataset, un desbalance extremo que explica en gran medida estos resultados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Árbol de decisión (clasificador tabular, ajustado) |
| Parametros totales | no disponible (no es un modelo neuronal; número de nodos y hojas no especificado) |
| Parametros activos | no aplica |
| Longitud de contexto | no aplica (modelo tabular, sin ventana de contexto) |
| Tipos de cuantizacion | no aplica (serialización joblib, sin cuantización) |
| Idiomas soportados | indonesio (`id`) |
| Licencia | MIT |
| Formato de pesos | joblib (según el ejemplo de uso de la model card; no se especifica safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo es un árbol de decisión para clasificación binaria, entrenado sobre el Stockerbot Twitter Dataset (`stockerbot-export.csv`), que contiene metadatos de cuentas y el texto de tuits financieros sobre emisores de acciones. Las variables de entrada son dos numéricas (`text_length`, longitud en caracteres del tuit, y `word_count`, número de palabras) y cuatro categóricas codificadas con la estrategia de top-10 más categoría "Other" (`source`, `symbols`, `company_names`, `url`).

No se documenta el número de árboles, la profundidad máxima, el criterio de división ni el proceso de ajuste de hiperparámetros. Tampoco se indica el volumen de entrenamiento, la partición train/test ni si hubo remuestreo o ponderación de clases para mitigar el desbalance. El pipeline de preprocesado incluye un escalador (`scaler.joblib`) y una lista de nombres de características (`feature_names.joblib`), lo que sugiere que el flujo completo requiere cargar esos artefactos junto con el modelo. No se menciona ningún tipo de entrenamiento por refuerzo ni ajuste fino adicional.

## Capacidades

- Clasificación binaria tabular: predice la etiqueta `verified` (0 o 1) a partir de seis características de un tuit y su cuenta.
- Procesamiento de variables numéricas y categóricas mediante un pipeline con escalado y codificación top-10 más "Other".
- Integración en Python mediante `joblib` para cargar modelo, escalador y lista de características.
- No soporta generación de texto, razonamiento, código, matemáticas ni visión.
- No soporta tool calling ni function calling.
- No está diseñado para agentes ni razonamiento multi-paso.
- Capacidad multilingüe limitada al indonesio según la etiqueta de idioma; el contenido subyacente son tuits financieros.
- No dispone de modo de razonamiento explícito ni etiquetas think.

## Casos de uso

- Filtro de primera línea en un pipeline de análisis de tuits financieros: el modelo puede descartar rápidamente candidatos con baja probabilidad de ser cuentas verificadas antes de aplicar un clasificador más costoso, tal como sugiere la propia model card.
- Etiquetado exploratorio de datasets de tuits: útil para generar una primera anotación aproximada de la variable `verified` y revisar manualmente los positivos, dado el bajo recall.
- Docencia y demostración de clasificación tabular desbalanceada: sirve para ilustrar el impacto del desbalance de clases en métricas como precisión y F1 sobre la clase minoritaria.
- Prototipado rápido de un sistema de scoring de cuentas: al ser un modelo ligero serializado con joblib, se puede desplegar en un script de Python sin infraestructura de GPU.
- Análisis de correlación entre longitud del tuit, número de palabras, fuente y presencia de URL con la verificación de la cuenta, como paso previo a un estudio más amplio.
- Baseline de comparación en experimentos de clasificación: cualquier modelo nuevo sobre el mismo dataset puede contrastarse contra estas métricas de referencia (accuracy 62,30 %, F1 clase 1 de 1,94 %).
- Enriquecimiento de un dashboard de monitorización de tuits financieros: marcar tuits como "posible cuenta verificada" para revisión humana, nunca como decisión automática.

## Benchmarks y rendimiento

Los únicos datos disponibles son las métricas declaradas en la model card sobre el conjunto de prueba:

| Metrica | Valor |
|---|---|
| Accuracy | 62,30 % |
| Recall (clase 1) | 29,17 % |
| Precision (clase 1) | 1,00 % |
| F1-score (clase 1) | 1,94 % |

No se han publicado resultados comparativos con otros modelos (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que no se trata de un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada: no aplica; es un modelo tabular serializado con joblib que se ejecuta en CPU.
- GPU recomendadas: ninguna; no requiere aceleración por hardware.
- Cabe en cualquier equipo consumer: el tamaño del artefacto no se especifica, pero un árbol de decisión ajustado sobre seis características es típicamente de pocos kilobytes o megabytes.
- Opciones de despliegue: script de Python con `joblib` y `pandas`; no es compatible con vLLM, llama.cpp, Ollama ni TGI, que están orientados a modelos de lenguaje.
- Latencia y throughput: no disponibles; en la práctica, la inferencia sería del orden de microsegundos a milisegundos por muestra en CPU.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia cualitativa, alternativas de la misma categoría serían otros clasificadores tabulares (regresión logística, random forest, gradient boosting como XGBoost o LightGBM) entrenados sobre el mismo dataset, pero no se han publicado resultados de ninguno de ellos en la información disponible.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| verified-account-prediction-dt | no disponible | no aplica | Accuracy 62,30 %, F1 clase 1 1,94 % | MIT | Hugging Face |
| Alternativas tabulares | no disponible | no aplica | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Desbalance extremo de clases: la clase positiva representa solo el 1,28 % del dataset, lo que provoca un recall muy bajo (29,17 %) y una precisión del 1,00 % en la clase positiva; el modelo genera muchísimos falsos positivos.
- El accuracy del 62,30 % es engañoso en un contexto tan desbalanceado; un clasificador trivial que prediga siempre la clase mayoritaria podría obtener valores similares o superiores.
- La model card recomienda explícitamente usarlo solo como filtro de primera línea, no como decisión automatizada.
- Idiomas: etiquetado únicamente para indonesio; no hay evidencia de funcionamiento en castellano ni en otros idiomas.
- Sesgos conocidos: no documentados, pero al entrenarse sobre tuits financieros de una fuente concreta (Stockerbot) puede heredar sesgos de cobertura geográfica y de temática.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero sí existe riesgo de clasificaciones erróneas presentadas con aparente certeza.
- Restricciones de licencia: licencia MIT, que permite uso comercial y modificación con atribución; no obstante, la calidad del modelo hace desaconsejable su uso en producción sin una validación exhaustiva.
- No se documentan la partición de datos, el proceso de ajuste ni la versión exacta de las dependencias, lo que dificulta la reproducibilidad.
- El repositorio no registra descargas ni interacciones, por lo que no hay evidencia de uso o validación por parte de la comunidad.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/meriyanti23415/verified-account-prediction-dt)
- No se han encontrado en la búsqueda web papers, blogs, repositorios ni demos adicionales asociados a este modelo.
