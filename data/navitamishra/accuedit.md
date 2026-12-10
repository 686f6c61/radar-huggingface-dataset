# navitamishra/AccuEdit

## Resumen

AccuEdit es un prototipo de investigación publicado en Hugging Face por el usuario navitamishra, desarrollado en el marco de un proyecto de feria de ciencias STEM (curso 2024–25). No es un modelo de lenguaje ni una red neuronal profunda de gran escala, sino un pipeline de clasificación supervisada orientado a la predicción de ediciones fuera de diana (off-target) en CRISPR-Cas9. Dado un ARN guía, el sistema puntúa cada sitio diana conocido de ese guía en su base de datos interna, indicando la probabilidad de que el corte sea on-target u off-target.

El componente central es un clasificador `MLPClassifier` de scikit-learn con dos capas ocultas (100 y 50 unidades), alimentado con codificación one-hot de tipo de Cas9, PAM y tecnología de ensayo, junto con recuentos de tokens de las secuencias guía y diana. El modelo entrenado se serializa como `trained_model.pkl` y se sirve mediante una API Flask con un frontend React.

Su relevancia es limitada y acotada al ámbito educativo y de prototipado: el repositorio tiene 0 descargas y 0 likes, un tamaño de 0,0 GB y no declara licencia, idiomas ni pipeline. El propio autor lo etiqueta explícitamente como prototipo de investigación no apto para decisiones clínicas o experimentales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline scikit-learn: one-hot encoding + CountVectorizer + MLPClassifier (capas ocultas de 100 y 50 unidades) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; procesa secuencias de ARN guía y sitios diana) |
| Tipos de cuantizacion | no disponible (no aplica; artefacto serializado como `trained_model.pkl`) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | `trained_model.pkl` (pickle de scikit-learn) |
| Tamano del repositorio | 0,0 GB |
| Base de datos de sitios diana | `output.csv`: 16.383 sitios en 94 guías |
| Etiqueta de entrenamiento | `Validation` (on-target / off-target) |
| Framework de servicio | Flask (API) + React (frontend) |

## Arquitectura y entrenamiento

AccuEdit no emplea un transformer ni una arquitectura de aprendizaje profundo moderna. El script `final_model.py` entrena un pipeline de scikit-learn que combina tres fuentes de features: codificación one-hot de variables categóricas (tipo de Cas9, PAM y tecnología de ensayo), recuentos de tokens mediante `CountVectorizer` sobre las secuencias de guía y diana, y un clasificador de red neuronal multicapa (`MLPClassifier`) con dos capas ocultas de 100 y 50 unidades. La variable objetivo es la columna `Validation`, que codifica si una edición es on-target u off-target.

El conjunto de datos de trabajo es `output.csv`, que corresponde a la hoja `output` del fichero `Test Data.xls` y contiene 16.383 sitios diana distribuidos en 94 guías, con metadatos de secuencia diana, PAM, tipo de Cas9, fuente celular y especie. No se especifican en la información disponible el número de tokens de entrenamiento, la composición detallada del dataset, ni si hubo ajuste fino con RLHF/DPO (categorías, por otra parte, no aplicables a este tipo de modelo). El repositorio incluye varios experimentos previos (`model.py`, `model_2.py`, `MultiTarget Classifier.py`, `models.ipynb`) y un cuaderno de figuras (`graphs.ipynb`).

## Capacidades

- Predicción de edición off-target en CRISPR-Cas9: puntúa cada sitio diana conocido de un guía con la probabilidad de corte on-target u off-target.
- Consulta de guías disponibles: el endpoint `/guide-sequences` lista los guías registrados en la base de datos.
- Puntuación por guía: el endpoint `/predict` devuelve las predicciones para todos los sitios diana asociados a un guía.
- Enriquecimiento con metadatos: muestra secuencia diana, PAM, tipo de Cas9, fuente celular y especie junto a cada predicción.
- Interfaz web: frontend React que consume la API Flask en `http://localhost:5000`.
- Despliegue en servidor único: el directorio `deploy/` empaqueta el sitio React compilado y la API en un mismo servidor.
- No soporta tool calling, function calling, razonamiento multi-paso, agentes, visión, audio ni capacidades multilingües; no es un modelo generativo.

## Casos de uso

- Docencia y divulgación en bioinformática: servir como ejemplo didáctico de pipeline completo (features, entrenamiento, serialización, API y frontend) en un contexto de feria de ciencias o asignatura de biología computacional.
- Exploración de guías en un entorno controlado: dado un ARN guía del conjunto de 94 guías, revisar la distribución de probabilidades on-target/off-target de sus sitios diana para entender el perfil de especificidad antes de un experimento de laboratorio.
- Análisis comparativo de tipos de Cas9 y PAM: usar los metadatos (tipo de Cas9, PAM, fuente celular, especie) para estudiar cómo varía la predicción entre variantes enzima-PAM dentro de la base de datos.
- Prototipado de API de scoring biológico: reutilizar la estructura Flask (`/guide-sequences`, `/predict`) como plantilla para exponer otros clasificadores de secuencias.
- Replicación metodológica: reproducir el pipeline de `final_model.py` (one-hot + CountVectorizer + MLPClassifier) sobre `output.csv` para verificar resultados y experimentar con variantes de features.
- Integración en cuadernos de análisis: cargar `trained_model.pkl` desde Python para puntuar lotes de sitios diana en scripts de investigación exploratoria, siempre con validación externa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de precisión, recall, AUC ni comparaciones cuantitativas con otras herramientas de predicción off-target.

## Requisitos de hardware

- VRAM: no aplica; el modelo se ejecuta en CPU. Un `MLPClassifier` de dos capas (100 y 50 unidades) con features dispersas de recuentos de tokens es ligero y no requiere GPU.
- GPU recomendadas: ninguna necesaria; cualquier CPU moderna es suficiente para servir la API.
- Cabe en cualquier equipo de consumo: portátil estándar, Raspberry Pi o contenedor de bajo perfil, dado el tamaño del artefacto y del repositorio (0,0 GB).
- Opciones de despliegue: Flask (`python app.py`) con Python 3.9–3.12 y `deploy/requirements.txt`; frontend React con `npm start` en el puerto 3000; bundle de servidor único en `deploy/`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de artefacto.
- Latencia y throughput: no disponibles en la información proporcionada; dependen del tamaño de la base de datos filtrada por guía y del hardware del servidor.

## Comparativa con modelos similares

| Herramienta | Enfoque | Datos de entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|
| AccuEdit | MLPClassifier scikit-learn sobre one-hot + CountVectorizer | 16.383 sitios, 94 guías | no disponible | Repositorio HF con demo en HF Spaces |
| CRISPRitz / FlashFry | Alineamiento y scoring heurístico de off-targets | No aplica (métodos basados en reglas) | Código abierto (según proyecto) | Repositorios públicos |
| DeepCRISPR / CRISPR-Net | Redes neuronales profundas sobre secuencias | Datasets públicos de edición | Código abierto (según proyecto) | Repositorios públicos |

La comparación cuantitativa de rendimiento con estas alternativas no está disponible en la información proporcionada; el autor no publica métricas comparativas.

## Limitaciones y advertencias

- Prototipo de investigación: el propio autor advierte que no debe usarse para decisiones clínicas o experimentales.
- Cobertura limitada: solo puntúa sitios diana presentes en `output.csv` (16.383 sitios, 94 guías); no generaliza a guías o sitios fuera de esa base de datos.
- Sin métricas publicadas: no hay validación de rendimiento (precisión, recall, AUC) ni comparación con herramientas establecidas de predicción off-target.
- Licencia no declarada: la ausencia de licencia impide determinar condiciones de uso comercial o redistribución.
- Repositorio sin tracción: 0 descargas y 0 likes, lo que reduce la probabilidad de revisión por pares o mantenimiento.
- Riesgo de sobreajuste y sesgo: el pipeline se apoya en recuentos de tokens y variables categóricas de un dataset pequeño y heterogéneo; no se documenta partición train/test ni validación cruzada.
- Sin soporte multilingüe ni de contexto largo: no aplica como modelo de lenguaje; no debe evaluarse con los criterios habituales de LLM.
- Fecha de creación futura en los metadatos (2026-12-10): conviene verificar la integridad y procedencia del repositorio antes de reutilizarlo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/navitamishra/AccuEdit
- Demo en vivo: https://navitamishra-accuedit.hf.space
