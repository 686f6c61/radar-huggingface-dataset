# AIwithAbdias/luxury-churn-model

## Resumen

`luxury-churn-model` es un modelo de clasificación tabular para predicción de abandono (churn) de clientes de lujo, publicado por el usuario AIwithAbdias en Hugging Face bajo licencia MIT. No es un modelo de lenguaje: se trata de un artefacto de scikit-learn empaquetado con joblib que incluye un modelo campeón (regresión logística), un modelo retador (MLP), un modelo condicional de tipo de churn, preprocesadores, calibradores y metadatos.

El repositorio está diseñado para ser consumido por una API de inferencia externa (`backend/app`) que descarga los artefactos mediante `snapshot_download` con una revisión fijada (`v20261218.180512`) y nunca reajusta transformaciones. Incluye un `registry.json` con manifiesto de versión, checksums SHA-256 y versiones de librerías, lo que facilita la trazabilidad y la reproducibilidad del despliegue.

Su relevancia es limitada fuera de su contexto original: el modelo se entrenó exclusivamente con datos sintéticos y el propio autor advierte de que las métricas descritas reflejan únicamente el comportamiento sobre esos datos sintéticos, no observaciones del mercado real de lujo. Aun así, sirve como ejemplo de empaquetado reproducible de modelos tabulares con calibración, umbral de decisión y comparación campeón/retador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelos tabulares de scikit-learn: regresión logística (campeón) y perceptrón multicapa / MLP (retador), más un modelo condicional de tipo de churn |
| Parametros totales | No disponible (los modelos tabulares no reportan número de parámetros; los artefactos se distribuyen como ficheros `model.joblib`) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo tabular, no secuencial) |
| Tipos de cuantizacion | No disponible (no se distribuyen cuantizaciones; se usa joblib/pickle) |
| Idiomas soportados | No disponible (modelo tabular; no procesa texto) |
| Licencia | MIT |
| Formato de pesos | joblib (pickle de scikit-learn): `model.joblib`, `preprocessor.joblib`, `calibrator.joblib`, `metadata.json`, `explain_background.npz` |

## Arquitectura y entrenamiento

El repositorio contiene dos modelos supervisados de clasificación binaria sobre datos tabulares: un `logistic_regression` como campeón (el que usa la API por defecto) y un `mlp` como retador, seleccionable sin cambios de código. Cada carpeta de modelo incluye su propio `preprocessor.joblib` (transformaciones de features), `calibrator.joblib` (calibración de probabilidades), `metadata.json` (features, orden, transformaciones, hiperparámetros, métricas, umbral de decisión, calibración y versiones de librerías) y `explain_background.npz` (fondo para explicaciones tipo SHAP/LIME). Además existe una carpeta `churn_type/` con un modelo condicional de tipo de churn que solo se utiliza si `enabled` está activado en `registry.json`.

El entrenamiento se realizó sobre un conjunto de datos sintético con una única instantánea temporal (2024-12-31). Al no ser posible una partición temporal, se empleó una partición aleatoria estratificada. El evento de churn definido en el dataset es la ausencia de compra en los 12 meses posteriores a la instantánea o la cancelación / no renovación de la membresía. No se dispone de información sobre volumen de tokens, composición del dataset, número de muestras ni si hubo técnicas de ajuste adicionales más allá de la calibración de probabilidades y la selección de umbral de decisión.

## Capacidades

- Clasificación binaria tabular: estima la probabilidad de churn de un cliente a partir de features tabulares.
- Probabilidades calibradas: los artefactos incluyen un calibrador (`calibrator.joblib`) y un umbral de decisión documentado (0,235 en los modelos campeón y retador).
- Comparación campeón / retador: permite alternar entre regresión logística y MLP sin modificar el código de integración.
- Modelo condicional de tipo de churn: opcional, activable mediante `registry.json`.
- Explicabilidad: incluye `explain_background.npz` para generar explicaciones SHAP / LIME.
- Versionado y trazabilidad: `registry.json` con versión, checksums SHA-256 y versiones de librerías.
- No soporta generación de texto, código, matemáticas, visión, tool calling, agentes ni capacidades multilingües.

## Casos de uso

- Puntuación de riesgo de abandono en CRM: el modelo recibe las features tabulares de cada cliente y devuelve una probabilidad calibrada de churn; con el umbral 0,235 se obtiene una clasificación binaria accionable para campañas de retención.
- Priorización de cartera para equipos comerciales: ordenar clientes por probabilidad de churn permite asignar esfuerzo de retención a los casos de mayor riesgo, usando la salida del modelo como ranking.
- Integración en una API de inferencia existente: el repositorio está pensado para ser descargado con `snapshot_download` y revisión fijada, de modo que el backend carga los artefactos sin reajustar transformaciones, garantizando consistencia entre entrenamiento y producción.
- Selección de modelo en producción (A/B): el esquema campeón / retador permite desplegar el MLP como alternativa y comparar su comportamiento frente a la regresión logística sin cambios de código.
- Análisis de tipo de churn: cuando se activa el modelo condicional, se puede clasificar el motivo o tipo de abandono para orientar acciones diferenciadas (por ejemplo, no renovación frente a inactividad de compra).
- Explicabilidad para auditoría o negocio: con `explain_background.npz` y los metadatos se pueden generar explicaciones SHAP/LIME por cliente, útiles para justificar decisiones ante equipos comerciales o de cumplimiento.
- Validación de pipelines de MLOps: el manifiesto con checksums y versiones de librerías sirve como referencia para probar despliegues reproducibles y control de deriva.

## Benchmarks y rendimiento

Métricas de test sobre probabilidades calibradas, según la model card (datos sintéticos):

| Rol | Modelo | ROC-AUC | PR-AUC | Recall | Precision | Threshold |
|---|---|---|---|---|---|---|
| champion | logistic_regression | 0,807 | 0,534 | 0,742 | 0,424 | 0,235 |
| challenger | mlp | 0,807 | 0,530 | 0,751 | 0,419 | 0,235 |

No se han publicado resultados de benchmarks adicionales (por ejemplo, frente a modelos de referencia del sector) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al tratarse de modelos tabulares de scikit-learn (regresión logística y MLP), la inferencia se ejecuta en CPU y el consumo de memoria es mínimo (el tamaño del repo es de 0,0 GB según Hugging Face).
- GPU recomendadas: no aplica; no se requiere GPU para ninguno de los modelos.
- Cabe en cualquier equipo: sí, en CPU convencional, incluidos portátiles y contenedores pequeños.
- Opciones de despliegue: carga directa con scikit-learn y joblib dentro de la API `backend/app` del autor, usando `snapshot_download` con revisión fijada. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de artefacto.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| AIwithAbdias/luxury-churn-model (champion: logistic_regression) | Clasificación tabular (scikit-learn) | No disponible | No aplica | ROC-AUC 0,807 / PR-AUC 0,534 (datos sintéticos) | MIT | Hugging Face |
| AIwithAbdias/luxury-churn-model (challenger: mlp) | Clasificación tabular (scikit-learn) | No disponible | No aplica | ROC-AUC 0,807 / PR-AUC 0,530 (datos sintéticos) | MIT | Hugging Face |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de información sobre modelos comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- Entrenado sobre un dataset sintético: las métricas reportadas describen únicamente el comportamiento sobre datos sintéticos y no deben interpretarse como observaciones del mercado real de lujo.
- Instantánea única (2024-12-31): no fue posible una partición temporal, por lo que se usó una partición aleatoria estratificada; el rendimiento en periodos futuros puede ser inferior.
- Definición del score: es la probabilidad estimada del evento de churn definido en el dataset (sin compra en los 12 meses posteriores a la instantánea, o membresía cancelada / no renovada), no una medida de lealtad ni de satisfacción.
- Explicabilidad no causal: los valores SHAP / LIME describen asociaciones aprendidas por el modelo, no efectos causales.
- Supuestos económicos provisionales: la economía del umbral de decisión utiliza suposiciones de coste/valor marcadas como PLACEHOLDER que deben sustituirse por cifras reales.
- Compatibilidad de pickle: es necesario instalar las versiones de librerías listadas en `registry.json` para garantizar la compatibilidad de los artefactos joblib.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantías sobre el rendimiento en producción con datos reales.

## Enlaces

- Hugging Face: https://huggingface.co/AIwithAbdias/luxury-churn-model
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
