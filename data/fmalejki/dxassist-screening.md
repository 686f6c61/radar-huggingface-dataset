# Fmalejki/dxassist-screening

## Resumen

DxAssist Screening (v0.2.0) es un modelo de clasificación tabular para cribado de enfermedad arterial coronaria a partir de 13 características clínicas. Lo desarrolla el usuario Fmalejki como parte de una tesis de ingeniería del proyecto DxAssist. No es un modelo de lenguaje ni una red neuronal profunda: se trata de un XGBoost calibrado mediante escalado de Platt y exportado a ONNX Runtime, con preprocesamiento en NumPy puro definido en un fichero `preprocess.json`.

El modelo resuelve un problema concreto de predicción binaria sobre datos tabulares clínicos, con gestión nativa de valores `NaN` y un grafo de inferencia de 22 entradas codificadas que corresponden a las 13 variables clínicas. Su relevancia es limitada y experimental: el repositorio tiene 0 descargas, 1 like y un tamaño de 0,0 GB, y el propio autor lo declara como modelo de investigación no validado clínicamente. No hay información sobre idiomas ni sobre arquitectura de transformer, contexto o cuantización, porque no aplica a este tipo de modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XGBoost (árboles con boosting de gradiente) calibrado con Platt, exportado a ONNX Runtime |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo tabular, no secuencial) |
| Tipos de cuantizacion | no disponible (exportación ONNX; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible (no aplica; entrada tabular numérica y categórica) |
| Licencia | MIT |
| Formato de pesos | ONNX (`model.onnx`) más `preprocess.json` con orden de features, categorías one-hot y parámetros de calibración de Platt |

## Arquitectura y entrenamiento

La arquitectura es un modelo de boosting de gradiente basado en árboles (XGBoost) para clasificación tabular binaria. El pipeline incluye preprocesamiento en NumPy puro (codificación one-hot de variables categóricas y manejo nativo de `NaN`) y una capa de calibración de Platt para ajustar las probabilidades de salida. El artefacto final es un grafo ONNX con 22 entradas codificadas derivadas de 13 características clínicas.

No se dispone de información sobre el número de árboles, profundidad máxima, hiperparámetros de entrenamiento, función de pérdida ni composición detallada del conjunto de entrenamiento más allá de las métricas reportadas. El autor indica validación mediante validación cruzada anidada 5x5 sobre el conjunto de Cleveland (N=303) y validación externa sobre tres cohortes independientes de UCI (N=617). No se menciona uso de RLHF, DPO ni técnicas equivalentes, que no aplican a este tipo de modelo.

## Capacidades

- Clasificación binaria tabular para cribado de enfermedad arterial coronaria a partir de 13 características clínicas.
- Manejo nativo de valores faltantes (`NaN`) sin imputación explícita documentada.
- Preprocesamiento reproducible mediante `preprocess.json` (orden de features, categorías one-hot y parámetros de calibración de Platt).
- Salida de probabilidad calibrada (calibración de Platt) además de la clase predicha.
- Inferencia portable mediante ONNX Runtime, sin dependencia de frameworks de deep learning.
- No soporta generación de texto, razonamiento, código, visión, tool calling, agentes ni capacidades multilingües, por su naturaleza de modelo tabular.

## Casos de uso

- Cribado preliminar de riesgo cardiovascular en entornos de investigación: el modelo puede aplicarse sobre registros tabulares con las 13 variables clínicas para obtener una probabilidad calibrada de enfermedad arterial coronaria, útil como herramienta exploratoria en estudios epidemiológicos.
- Prototipado de sistemas de apoyo a la decisión (DxAssist): integración del grafo ONNX en un backend para generar puntuaciones de riesgo en tiempo real, aprovechando la portabilidad de ONNX Runtime.
- Validación metodológica en tesis y trabajos académicos: sirve como referencia reproducible de un pipeline completo (preprocesamiento NumPy, calibración de Platt, exportación ONNX) con métricas de calibración (Brier, ECE).
- Evaluación de calibración probabilística: al reportar Brier y ECE en validación interna y externa, es adecuado para experimentos sobre calibración de modelos tabulares en dominios clínicos.
- Benchmarking de modelos tabulares en cardiología: puede usarse como línea base XGBoost frente a alternativas (regresión logística, random forest, redes tabulares) sobre los mismos conjuntos UCI.
- Docencia en machine learning aplicado a salud: ejemplo compacto de extremo a extremo con separación entre artefacto de inferencia (`model.onnx`) y metadatos de preprocesamiento (`preprocess.json`).

## Benchmarks y rendimiento

| Evaluación | ROC-AUC | Brier | ECE |
|---|---|---|---|
| Validación cruzada anidada 5x5 (Cleveland, N=303) | 0,9051 ± 0,0391 | 0,1240 | 0,1154 |
| Validación externa (3 cohortes UCI independientes, N=617) | 0,8655 | 0,1495 | 0,0654 |

No se han publicado resultados de benchmarks adicionales ni comparativas con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al ser un modelo XGBoost exportado a ONNX y con un repositorio de 0,0 GB, la inferencia es viable en CPU sin GPU dedicada.
- GPU recomendadas: no aplica; no se documenta uso de GPU ni aceleración específica.
- Cabe en cualquier equipo consumer: el modelo es de tamaño reducido (repositorio de 0,0 GB) y puede ejecutarse en CPU mediante ONNX Runtime.
- Opciones de despliegue: ONNX Runtime (Python, C++, Java, C# y otros bindings); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos tabulares.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia cualitativa, un XGBoost tabular calibrado compite habitualmente con regresión logística, random forest y redes neuronales tabulares sobre los mismos conjuntos UCI, pero no hay datos en la información disponible para establecer una comparativa con cifras.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DxAssist Screening v0.2.0 | no disponible | no aplica | ROC-AUC 0,9051 (CV) / 0,8655 (externo) | MIT | Hugging Face |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo experimental de investigación creado para una tesis de ingeniería; el autor declara explícitamente que no es un dispositivo médico ni está validado clínicamente.
- No debe usarse para decisiones clínicas reales sin validación regulatoria y clínica adicional.
- Sesgos conocidos: no documentados; los conjuntos UCI (Cleveland y cohortes externas) tienen tamaños reducidos (N=303 y N=617) y posible sesgo de selección.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero sí existe riesgo de predicciones mal calibradas fuera de la distribución de entrenamiento (ECE de 0,1154 en validación interna).
- Limitaciones de contexto o idioma: no aplica; el modelo consume variables tabulares, no texto.
- Restricciones de licencia: licencia MIT, que permite uso comercial con atribución; sin embargo, la naturaleza experimental y la falta de validación clínica limitan su uso en producción sanitaria.
- Caveat para producción: el repositorio tiene 0 descargas y 1 like, con fecha de creación y actualización en 2026; la madurez y el mantenimiento del proyecto no están garantizados.
- Dependencia de `preprocess.json`: cualquier despliegue debe respetar el orden de features y las categorías one-hot documentadas para evitar errores silenciosos de inferencia.

## Enlaces

- Hugging Face: https://huggingface.co/Fmalejki/dxassist-screening
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
