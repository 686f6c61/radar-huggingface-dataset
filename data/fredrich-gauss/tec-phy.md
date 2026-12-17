# FREDRICH-GAUSS/TEC-PHY

## Resumen

TEC-PHY (Thermal-Electrical-Conductive Physical Model) es un modelo de regresión tabular basado en un perceptrón multicapa (MLP) de ancho constante, desarrollado por el usuario FREDRICH-GAUSS y publicado en Hugging Face bajo licencia Apache 2.0. El modelo toma un vector de 81 características de entrada y produce una predicción escalar continua, orientado a tareas de regresión sobre el conjunto de datos Superconduct.

La arquitectura es deliberadamente sencilla: una proyección de entrada a 144 neuronas seguida de cuatro capas ocultas isotrópicas de dimensión (144, 144) y una capa de salida lineal (144, 1), con activaciones ReLU en todas las capas excepto en la salida. Los pesos se distribuyen en formato safetensors junto con el escalador ajustado durante el preprocesamiento, lo que facilita la reproducibilidad en inferencia.

Su relevancia radica en su carácter de modelo ligero y desplegable para regresión física, con métricas de generalización publicadas (RMSE de 12,40 en entrenamiento y 12,96 en test) y una validación frente a datos sintéticos con error máximo acotado en ±9,99. No es un modelo de lenguaje ni un transformer: es un regresor tabular puro.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLP isotrópico de ancho constante (144 neuronas) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo tabular, no secuencial) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con escalador incluido) |

## Arquitectura y entrenamiento

El modelo sigue un diseño de perceptrón multicapa isotrópico: una capa de proyección de entrada que transforma el vector escalado de 81 características en una representación latente de 144 neuronas, seguida de cuatro capas lineales ocultas de dimensión (144, 144) y una capa final lineal de dimensión (144, 1) que emite una predicción escalar continua. Todas las transformaciones lineales, desde la proyección de entrada hasta las capas ocultas, aplican activación ReLU; la capa de salida es puramente lineal.

El entrenamiento se realizó sobre el conjunto de datos Superconduct, con escalado de características aplicado en el preprocesamiento. La optimización de hiperparámetros se llevó a cabo con Optuna y el entrenamiento se ejecutó en una GPU NVIDIA T4. El autor indica que el modelo se distribuye junto con el artefacto del escalador ajustado para garantizar consistencia en la inferencia. No se especifican en la información disponible el número de tokens, la composición del dataset ni si se emplearon técnicas de RLHF o DPO, lo cual es esperable en un modelo de regresión tabular.

## Capacidades

- Regresión tabular sobre vectores de 81 características de entrada.
- Predicción de un valor escalar continuo (salida lineal).
- Preprocesamiento integrado mediante escalador incluido en el repositorio.
- Validación frente a datos sintéticos con error máximo acotado en ±9,99.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües ni de generación de texto.
- No dispone de modo de razonamiento (thinking), visión ni audio.

## Casos de uso

- Predicción de propiedades físicas en materiales: el modelo puede estimar una magnitud continua a partir de 81 descriptores fisicoquímicos, aprovechando su entrenamiento sobre el dataset Superconduct para tareas de regresión en dominios relacionados.
- Integración en pipelines de cribado de materiales: al ser un MLP ligero en safetensors, puede cargarse en un script de PyTorch y evaluar lotes de candidatos en milisegundos, filtrando compuestos antes de simulaciones costosas.
- Servicio de inferencia de baja latencia: su tamaño reducido permite desplegarlo en CPU o en GPU modestas (por ejemplo, T4) como microservicio de predicción dentro de una arquitectura de datos.
- Validación de modelos físicos: el margen de error acotado en ±9,99 frente a datos sintéticos lo hace útil como referencia rápida para contrastar simulaciones numéricas.
- Prototipado en investigación: sirve como línea base reproducible (pesos y escalador incluidos) para comparar frente a modelos más complejos en tareas de regresión tabular.
- Educación y demostraciones: su arquitectura sencilla y su formato de serialización lo convierten en un ejemplo didáctico de flujo completo (preprocesamiento, entrenamiento con Optuna y despliegue con safetensors).

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| RMSE en entrenamiento | 12,40 |
| RMSE en test | 12,96 |
| Error maximo en datos sinteticos | ±9,99 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que el modelo no es de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; el modelo es un MLP de 144 neuronas por capa, por lo que cabe holgadamente en cualquier GPU consumer (menos de 1 GB en la práctica, aunque el dato exacto de parámetros no está disponible).
- GPU recomendadas: NVIDIA T4 (utilizada en entrenamiento), así como cualquier GPU consumer moderna (RTX 3060, RTX 4090) o incluso CPU.
- Cabe en GPU consumer: sí, en cualquier modelo actual.
- Opciones de despliegue: PyTorch nativo con carga de safetensors; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un regresor tabular).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TEC-PHY | MLP tabular (regresion) | no disponible | no aplica | Apache 2.0 | Hugging Face |
| Modelos de regresion tabular de referencia (p. ej. XGBoost, LightGBM) | Arboles/boosting | no aplica | no aplica | MIT / Apache 2.0 | Amplia |
| MLP genericos de PyTorch | Red neuronal tabular | variable | no aplica | MIT | Amplia |

No se dispone de comparativas publicadas frente a modelos equivalentes en la información proporcionada. La comparación con frameworks de boosting (XGBoost, LightGBM) es cualitativa: TEC-PHY ofrece pesos preentrenados y un escalador incluido, mientras que los frameworks de boosting requieren entrenamiento propio sobre los datos del usuario.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; el modelo se entrenó sobre un único dataset (Superconduct) y puede no generalizar fuera de su distribución.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero sí existe riesgo de predicciones fuera de rango si las entradas no se imputan y escalan correctamente.
- Limitaciones de contexto o idioma: no aplica contexto secuencial; el idioma declarado es inglés, aunque en un regresor tabular es irrelevante.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y sin garantías; revisar los términos del dataset Superconduct para usos derivados.
- Caveats para producción: el modelo espera un vector de 81 características; las características ausentes deben imputarse antes del escalado y no dejarse como ceros en bruto. No se documentan versiones cuantizadas ni soporte para frameworks de serving estándar de LLM.

## Enlaces

- Hugging Face: https://huggingface.co/FREDRICH-GAUSS/TEC-PHY
- Dataset Superconduct (referenciado en la model card): no se proporciona URL directa en la información disponible.
- Paper, blog, repositorio o demo adicionales: no disponibles.
