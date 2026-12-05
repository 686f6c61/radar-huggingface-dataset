# duj626/ants-ts-tiny-ar

## Resumen

Ants TS Tiny AR es un paquete de investigación publicado por el usuario duj626 dentro del proyecto Ants, un sistema para explorar modelos de predicción de series temporales bajo límites de recursos explícitos. No es un modelo de lenguaje ni una red neuronal profunda al uso: contiene tres checkpoints de regresión ridge y dos checkpoints de un perceptrón multicapa (MLP) de arquitectura 16→8→1 con activación tanh, cada uno ajustado a un dataset concreto (ETTh1, ETTm1 o Weather). Todos usan 16 observaciones históricas para predecir de forma recursiva hasta 96 pasos hacia delante.

El objetivo del paquete es servir como referencia metodológica y línea base reproducible: el ridge aporta una referencia lineal en forma cerrada y el MLP una alternativa no lineal entrenada con SGD. La liberación conserva los pesos originales, el preprocesado guardado y el kernel de inferencia en NumPy puro, sin dependencia de PyTorch ni de ejecución de código remoto del Hub. Es relevante para investigadores que necesiten comparar modelos autorregresivos ligeros con métricas estandarizadas y artefactos verificables.

El tamaño es mínimo: el ridge tiene 17 coeficientes ajustados más preprocesado, y cada MLP tiene 145 pesos aprendidos más 48 valores de preprocesado, todos en arrays de tipo binary64. El repositorio ocupa 0.0 GB y la inferencia se ejecuta únicamente con NumPy.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Autorregresiva: regresión ridge (lineal) y MLP 16→8→1 con tanh |
| Parametros totales | Ridge: 17 coeficientes ajustados; MLP: 145 pesos aprendidos (binary64) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 16 observaciones históricas de entrada |
| Tipos de cuantizacion | No disponible (pesos en binary64, sin cuantización int4/int8) |
| Idiomas soportados | en, zh (etiquetas de la model card; el modelo no procesa texto) |
| Licencia | no disponible |
| Formato de pesos | NPZ (NumPy) con código de inferencia en Python; sin safetensors ni GGUF |

## Arquitectura y entrenamiento

La familia ridge resuelve un problema de regresión lineal en forma cerrada sobre ventanas fijas de 16 observaciones, con 17 coeficientes ajustados por checkpoint (incluido el término independiente) más los valores de preprocesado guardados. La familia MLP usa una red 16→8→1 con activación tanh entrenada con descenso de gradiente estocástico: el checkpoint de ETTh1 acumula 38.400 pasos SGD y el de ETTm1, 9.600 pasos. Cada checkpoint está ajustado a un dataset específico y no constituye un modelo universal.

El estudio E45e del que proceden estos artefactos se centró en hacer explícita la escala de cada canal: se guardaron la media y la desviación de entrenamiento por canal junto al modelo y se comparó esa transformación con un control de identidad. La evaluación usa estandarización por varianza de canal de entrenamiento y ratios de MSE recursivo frente a la predicción de repetir el último valor observado. La liberación empaqueta resultados ya existentes y no reentrena nada; el adaptador de inferencia verifica hashes, formas y escalas de los checkpoints antes de usarlos.

## Capacidades

- Predicción autorregresiva de series temporales univariadas por canal, con horizontes de hasta 96 pasos.
- Predicción recursiva libre (H96) y evaluación de un paso (`predict_one_step`) sobre contextos observados.
- Entrada en unidades físicas originales y salida en las mismas unidades, con transformaciones internas ya guardadas.
- Selección de canal mediante índices numéricos que deben coincidir con el orden de columnas original de ETT o Weather.
- Inferencia determinista en NumPy puro, sin GPU, sin llamadas de red y sin código remoto.
- Verificación de integridad de checkpoints (hashes, formas, escalas) en la carga.
- No soporta tool calling, agentes, razonamiento multi-paso, visión ni audio.

## Casos de uso

- Línea base en papers de forecasting: usar los ratios H96 frente a la predicción del último valor como referencia mínima contra la que medir modelos más complejos en ETTh1, ETTm1 y Weather.
- Validación de pipelines de preprocesado: comparar la estandarización por canal guardada con un control de identidad para detectar fugas o errores de escala antes de entrenar modelos mayores.
- Prototipado rápido sin GPU: ejecutar previsiones de hasta 96 pasos en cualquier máquina con NumPy, útil para entornos docentes o de investigación con recursos limitados.
- Estudio del comportamiento recursivo: analizar cómo degrada el error al crecer el horizonte (los ratios H1, H24 y H96 muestran el trade-off) y documentar la acumulación de error en predicción libre.
- Referencia lineal en comparativas de arquitectura: confrontar un MLP pequeño entrenado con SGD contra la solución cerrada ridge para aislar el efecto de la no linealidad en series con estacionalidad.
- Reproducibilidad de experimentos: el empaquetado con revisión fija del archivo y verificación de hashes permite replicar exactamente las mediciones registradas en la model card.
- Análisis de canales individuales en ETT y Weather: predecir cada columna por separado usando su índice original para estudiar qué canales se benefician de la escala explícita.

## Benchmarks y rendimiento

Resultados de la evaluación de desarrollo E45e: ratio de MSE estandarizado recursivo frente a repetir el último valor (menor es mejor; 1 es la línea base).

| Checkpoint | Modelo | Dataset | Ratio H96 | Ratio H24 | Ratio H1 | Pasos SGD |
|---|---|---|---:|---:|---:|---:|
| Ants-TS-0004 | ridge | ETTh1 | 0.701733 | 0.639115 | 1.215353 | 0 |
| Ants-TS-0005 | ridge | ETTm1 | 0.740864 | 0.869437 | 0.913563 | 0 |
| Ants-TS-0006 | ridge | Weather | 0.901586 | 1.053201 | 1.682272 | 0 |
| Ants-TS-0007 | MLP | ETTh1 | 0.735982 | 0.945271 | 3.746453 | 38.400 |
| Ants-TS-0008 | MLP | ETTm1 | 0.802853 | 1.359529 | 1.773188 | 9.600 |

En H96, el ridge reduce el MSE estandarizado aproximadamente un 29,8% en ETTh1, un 25,9% en ETTm1 y un 9,8% en Weather frente a la línea base. Los MLP seleccionados también superan la línea base en H96 en los dos datasets ETT, pero empeoran notablemente en H1 (ratio 3,75 en ETTh1). La comparación entre familias no es de cómputo igualado.

## Requisitos de hardware

- VRAM: no requiere GPU; la inferencia es en CPU con NumPy.
- GPU recomendadas: ninguna; cualquier CPU sirve.
- Cabe en cualquier equipo consumer: el repositorio ocupa 0.0 GB y los arrays son de decenas a centenares de valores binary64.
- Despliegue: solo mediante el paquete descargado con `hf download` y el módulo `inference.py` incluido; no hay soporte para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño de los artefactos, la latencia esperada es de microsegundos a milisegundos por lote, pero no se ha publicado medición.
- Dependencias: solo el rango de NumPy indicado en `requirements.txt`; no requiere PyTorch ni acceso a red en tiempo de inferencia.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ants TS Tiny AR | Ridge / MLP NumPy | 17 coef. / 145 pesos | 16 observaciones | no disponible | Hugging Face |
| Ants TS Periodic | Modelos estacionales analíticos | no disponible | no disponible | no disponible | Hugging Face (familia periódica del mismo proyecto) |
| Línea base last-value | Repetición del último valor | 0 | 1 observación | no aplica | Referencia interna del estudio |
| Modelos Transformer de forecasting (p. ej. PatchTST, iTransformer) | Transformer | Millones | Cientos de pasos | variables | Papers y repos públicos |

La comparación con Transformers de forecasting es cualitativa: no se dispone de resultados de esos modelos en la información proporcionada. La familia periódica Ants comparte proyecto y protocolo de evaluación, pero su model card no detalla parámetros ni contexto en los datos disponibles.

## Limitaciones y advertencias

- Cada checkpoint está ajustado a un dataset concreto; no es un modelo universal y no debe aplicarse a series distintas sin reajuste.
- El horizonte de entrada está fijado en 16 observaciones; no admite contextos más largos.
- El rendimiento en H1 es peor que la línea base en varios checkpoints (ridge ETTh1: 1,215; MLP ETTh1: 3,746), por lo que no es adecuado para predicción de un paso.
- El MLP empeora al crecer el horizonte en ETTm1 (H24: 1,360) y su entrenamiento no está igualado en cómputo con el ridge.
- Los índices de canal deben coincidir con el orden numérico original de ETT o Weather; no hay mapeo semántico automático y un orden incorrecto produce resultados inválidos.
- No se debe reajustar ni estandarizar de nuevo: las transformaciones por canal y entre características y objetivo ya están guardadas.
- Licencia no disponible: no se puede confirmar el uso comercial sin contactar con el autor.
- Riesgo de alucinación no aplica al no ser un modelo generativo de texto; el riesgo equivalente es la extrapolación silenciosa fuera de la distribución de entrenamiento.
- El paquete es un artefacto de investigación sin mantenimiento declarado; la reproducibilidad depende de fijar la revisión del archivo indicada en la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/duj626/ants-ts-tiny-ar
- Proyecto Ants (GitHub): https://github.com/p-to-q/ants
- Dataset con los 112 endpoints E45e y otros resultados: https://huggingface.co/datasets/duj626/ants-forecasting-experiment-results
- Familia periódica Ants: https://huggingface.co/duj626/ants-ts-periodic
