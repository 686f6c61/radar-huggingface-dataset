# Eng-Ali/housing-price-model

## Resumen
Eng-Ali/housing-price-model es un modelo de regresión tabular basado en `LinearRegression` de scikit-learn (versión 1.2.2) que estima el precio de una vivienda a partir de doce características (superficie, habitaciones, baños, plantas, servicios y estado de amueblado). Lo publica el autor Eng-Ali en Hugging Face con licencia MIT y el identificador `Eng-Ali/housing-price-model`.

Se distribuye como un archivo `housing.pkl` serializado con joblib y consumible directamente mediante la librería `sklearn`, sin pesos neuronales ni tokenizador. Está entrenado sobre el dataset propio `Eng-Ali/housing-prices`, compuesto por 545 viviendas, y reporta un R² de 0,676 y un error absoluto medio cercano a 770.000 en la escala monetaria del dataset (precio mediano: 4.340.000).

Su relevancia es práctica y acotada: sirve como ejemplo mínimo de extremo a extremo (dataset, entrenamiento, publicación y ejemplo de inferencia) para modelos tabulares pequeños en Hugging Face, útil como línea base de regresión inmobiliaria o plantilla de despliegue con scikit-learn. No compite con modelos de lenguaje: es un artefacto de 0,0 GB de tamaño de repositorio y 0 descargas en el momento de la consulta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Regresión lineal (`sklearn.linear_model.LinearRegression`) |
| Parámetros totales | 12 coeficientes más un término independiente (13 parámetros aprendidos) |
| Parámetros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (modelo tabular; entrada de 12 columnas por fila) |
| Tipos de cuantización | No disponible (no aplica; artefacto serializado con joblib, sin cuantización) |
| Idiomas soportados | Inglés (etiqueta `en`); nombres de columnas y documentación en inglés y árabe |
| Licencia | MIT |
| Formato de pesos | `housing.pkl` (serialización joblib de scikit-learn 1.2.2) |

## Arquitectura y entrenamiento
El modelo aplica una regresión lineal ordinaria sobre 12 variables de entrada: `area`, `bedrooms`, `bathrooms`, `stories`, `mainroad`, `guestroom`, `basement`, `hotwaterheating`, `airconditioning`, `parking`, `prefarea` y `furnishingstatus`. Las columnas binarias de tipo sí/no se codifican como `yes = 1` y `no = 0`, mientras que `furnishingstatus` se codifica de forma ordinal como `furnished = 0`, `semi-furnished = 1` y `unfurnished = 2`. El artefacto se guarda con scikit-learn 1.2.2, de modo que la compatibilidad de carga depende de esa versión o de una compatible del paquete.

Los datos de entrenamiento proceden del dataset `Eng-Ali/housing-prices`, con 545 viviendas. Las métricas reportadas son R² = 0,676 y un error absoluto medio de aproximadamente 770.000, frente a un precio mediano de 4.340.000. La propia model card advierte de que esas métricas se midieron sobre el conjunto completo, que incluye las filas de entrenamiento, por lo que no constituyen una evaluación de generalización fuera de muestra. No se documenta partición train/test, validación cruzada, regularización, escalado de características ni búsqueda de hiperparámetros. Los factores con mayor peso reportados son baños, aire acondicionado, calentador de agua y zona preferente.

## Capacidades
- Predicción de precio de vivienda mediante regresión tabular sobre 12 características numéricas y binarias.
- Inferencia local con pandas y joblib: la entrada es un `DataFrame` con las columnas en el formato indicado y la salida es un valor numérico de precio.
- Descarga directa desde Hugging Face Hub mediante `hf_hub_download`.
- Compatibilidad con el ecosistema scikit-learn (inspección de coeficientes e intercepto, integración en pipelines de Python).
- Sin soporte de generación de texto, visión, audio, tool calling, agentes, razonamiento multietapa ni capacidades multilingües más allá de la documentación.
- Sin modo de razonamiento ni etiquetas think.

## Casos de uso
- Estimación rápida de precio para una vivienda concreta: cargar `housing.pkl` y pasar un `DataFrame` de una fila con las 12 columnas para obtener una tasación orientativa en el rango del dataset.
- Línea base en proyectos de regresión inmobiliaria: sirve como referencia mínima (R² = 0,676) frente a la que comparar modelos de árboles o boosting en el mismo dataset de 545 viviendas.
- Plantilla de publicación en Hugging Face: el repositorio muestra el flujo completo (dataset vinculado, tag de pipeline `tabular-regression`, métricas en la model card y snippet de inferencia), reutilizable para otros modelos tabulares pequeños.
- Filtro de primer nivel en un catálogo inmobiliario: aplicar la predicción en lote sobre un CSV de propiedades para detectar anuncios con precios anómalos antes de una revisión humana.
- Material docente de regresión lineal: permite ilustrar la interpretación de coeficientes y el efecto de cada característica, dado que el autor documenta los factores de mayor peso.
- Evaluación de sensibilidad de precios: introducir variaciones controladas en variables como `airconditioning` o `bathrooms` y observar el desplazamiento de la predicción para análisis exploratorio.
- Prueba de integración continua de servicios de ML: artefacto muy ligero (repositorio de 0,0 GB) que permite validar un pipeline de descarga, carga con joblib y predicción en entornos de CI sin recursos de GPU.

## Benchmarks y rendimiento
Los únicos datos publicados en la información disponible son los de la model card, medidos sobre el conjunto completo, que incluye las filas de entrenamiento:

| Métrica | Valor | Nota |
|---|---|---|
| R² | 0,676 | Medido sobre el dataset completo (incluye entrenamiento) |
| Error absoluto medio (MAE) | Aproximadamente 770.000 | Frente a un precio mediano de 4.340.000 |
| Tamaño del dataset | 545 viviendas, 12 características | Origen: `Eng-Ali/housing-prices` |

No se han publicado resultados de benchmarks comparativos adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, y dada la naturaleza del modelo (regresión tabular) esas métricas no son aplicables.

## Requisitos de hardware
- VRAM: no aplica; el modelo no se ejecuta en GPU. La inferencia corre en CPU y el artefacto serializado es de tamaño despreciable (el repositorio completo ocupa 0,0 GB).
- GPU recomendadas: ninguna; no se requiere aceleración gráfica.
- Cabe en cualquier hardware, incluidos portátiles sin GPU, Raspberry Pi y contenedores con límites de memoria mínimos.
- Despliegue: Python con `scikit-learn` 1.2.2 (o versión compatible), `pandas`, `joblib` y `huggingface_hub`; no aplican vLLM, llama.cpp, Ollama ni TGI, al no tratarse de un modelo de lenguaje.
- Latencia y throughput: no disponibles de forma explícita; por la naturaleza del modelo (12 coeficientes y una multiplicación matricial por fila) la latencia es de microsegundos a milisegundos por predicción en CPU y el rendimiento está limitado por la lectura del `DataFrame`, no por el modelo.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada | Métrica reportada | Licencia | Notas |
|---|---|---|---|---|---|
| Eng-Ali/housing-price-model | Regresión lineal (scikit-learn) | 12 columnas tabulares | R² 0,676 (dataset completo) | MIT | 545 viviendas; sin partición train/test documentada |
| Regresión Ridge o Lasso sobre el mismo dataset | Regresión lineal regularizada | 12 columnas tabulares | No disponible | No aplica | Alternativa habitual para reducir sobreajuste con muestras pequeñas |
| Gradient Boosting (scikit-learn) sobre el mismo dataset | Árboles de decisión potenciados | 12 columnas tabulares | No disponible | No aplica | Suele mejorar el MAE en datasets tabulares pequeños, a costa de interpretabilidad |
| Modelos de fundación tabulares (p. ej. familia TabPFN) | Transformer tabular | Columnas tabulares | No disponible | No disponible | No se dispone de datos comparativos publicados para este dataset |

No se dispone de resultados de benchmarks de los modelos alternativos en la información proporcionada; la comparación se limita a características estructurales.

## Limitaciones y advertencias
- El modelo es lineal y el dataset tiene solo 545 filas: la propia model card advierte de que los errores crecen en viviendas caras.
- Las métricas (R² = 0,676 y MAE aproximado de 770.000) se midieron sobre el conjunto completo, incluyendo las filas de entrenamiento; no hay evaluación fuera de muestra ni validación cruzada documentada, por lo que el rendimiento real será inferior.
- La unidad monetaria del precio no se especifica en la información disponible; el MAE de 770.000 solo tiene sentido en la escala del dataset de origen.
- Codificación ordinal de `furnishingstatus` (0, 1, 2) impone un orden artificial entre categorías, lo que condiciona la interpretación de su coeficiente.
- Riesgo de estimaciones inválidas ante valores fuera del rango del conjunto de entrenamiento (extrapolación lineal sin control) y ante columnas con el nombre, tipo o codificación incorrectos.
- No hay tratamiento documentado de valores ausentes ni de escalado de características; la entrada debe respetar exactamente el esquema de 12 columnas.
- Solo se documenta el idioma inglés para la interfaz y la documentación del modelo; no tiene capacidades multilingües.
- Dependencia de la versión: el artefacto se serializó con scikit-learn 1.2.2; cargarlo con versiones muy distintas puede fallar o producir predicciones distintas.
- Licencia MIT: permite uso comercial, modificación y redistribución con atribución y sin garantía; debe conservarse el aviso de licencia.
- Repositorio sin descargas registradas y de creación reciente (20 de diciembre de 2026): no hay evidencia pública de uso en producción ni de validación independiente.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Eng-Ali/housing-price-model
- Dataset de entrenamiento: https://huggingface.co/datasets/Eng-Ali/housing-prices
- Perfil del autor: https://huggingface.co/Eng-Ali
- Artifacto de pesos: https://huggingface.co/Eng-Ali/housing-price-model/blob/main/housing.pkl
- Documentación de scikit-learn (obligatoria para la carga): https://scikit-learn.org/
