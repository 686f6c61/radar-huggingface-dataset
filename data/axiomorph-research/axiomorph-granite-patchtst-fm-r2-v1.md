# axiomorph-research/Axiomorph-Granite-PatchTST-FM-R2-v1

## Resumen

Axiomorph-Granite-PatchTST-FM-R2-v1 es un modelo fundacional de series temporales para prediccion probabilistica zero-shot, desarrollado por Axiomorph Research (Dan Melcher) como ajuste fino del modelo de IBM Research `ibm-granite/granite-timeseries-patchtst-fm-r2`. Mantiene exactamente la arquitectura Conformer del modelo original, sus 384,6 millones de parametros, el formato `float32` en safetensors y la interfaz de inferencia `PatchTSTFMForPrediction` de la libreria `granite-tsfm`, sin anadir parametros ni sobrecoste de inferencia.

El modelo no es un LLM: es un modelo especifico de forecasting de series temporales que produce predicciones probabilisticas mediante niveles de cuantil (por ejemplo, 0,1 a 0,9), lo que permite construir intervalos de prediccion calibrados. Su relevancia reside en que mejora la calibracion probabilistica y la precision puntual del modelo base en los dos bancos de referencia del sector (Salesforce GIFT-Eval y AutoGluon fev-bench) manteniendo compatibilidad total como reemplazo directo.

La adaptacion se realizo exclusivamente sobre el corpus no contaminante `Salesforce/GiftEvalPretrain` mas curvas sinteticas, con una tasa declarada de solapamiento del 0% con los 23 conjuntos de test de GIFT-Eval y fev-bench. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer (PatchTST-FM, segun la model card; arquitectura upstream preservada) |
| Parametros totales | 384.600.208 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de entrada de series temporales; el ejemplo de la model card usa 512 pasos) |
| Tipos de cuantizacion | no disponible; la model card recomienda mantener los pesos en `float32` durante la inferencia |
| Idiomas soportados | no aplica (modelo numerico de series temporales); no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`float32`) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Conformer del `granite-timeseries-patchtst-fm-r2` de IBM Research, con 384,6 millones de parametros y salida probabilistica por cuantiles. La model card indica que se preserva la interfaz `PatchTSTFMForPrediction` de `granite-tsfm` (version >= 0.3.9), con `trust_remote_code=False` y sin parametros adicionales respecto al modelo base.

El proceso de adaptacion utilizo el corpus oficial `Salesforce/GiftEvalPretrain` (declarado como no contaminante) junto con curvas puramente sinteticas: flatlines constantes, sinusoides a microescala y rampas lineales. La model card afirma un solapamiento del 0% con los 23 conjuntos de test de GIFT-Eval y fev-bench, y marca `testdata_leakage: "No"`. No se detallan en la informacion disponible el numero de tokens o puntos temporales de entrenamiento, la composicion exacta del dataset, ni si se emplearon tecnicas de RLHF o DPO (no aplicables en este dominio). Tampoco se especifica el metodo de ajuste (fine-tuning supervisado, calibracion post-hoc, etc.) mas alla de describirlo como una adaptacion.

## Capacidades

- Prediccion probabilistica zero-shot de series temporales mediante niveles de cuantil configurables (el ejemplo oficial usa 9 niveles: 0,1 a 0,9).
- Forecasting multi-horizonte: la model card reporta evaluacion en horizontes corto, medio y largo.
- Funcionamiento con un unico checkpoint global para 97 configuraciones de GIFT-Eval (7 dominios, 10 frecuencias).
- Estabilidad numerica verificada: 0 cruces de cuantiles adyacentes o externos (`max_inv = 0.0`) y 0 salidas no finitas en casos extremos (flatlines, escalas de 1e-6 a 1e8, huecos de NaN superiores al 65%, rampas y sinusoides sin ruido, rollouts largos).
- Equivarianza de escala verificada a 1e8 (error 0.0) y mejor MAE en rampas lineales sin ruido que el modelo base (0.165 frente a 0.303).
- No dispone de generacion de texto, codigo, vision, tool calling ni capacidades de agente: es un modelo puramente numerico de series temporales.

## Casos de uso

- Prediccion de demanda en retail y ventas: el modelo puede generar pronosticos probabilisticos por cuantiles para horizontes cortos, medios y largos; la model card reporta una mejora del 2,84% en CRPS normalizado en el dominio Sales de GIFT-Eval, lo que lo hace adecuado para planificacion de inventario con intervalos de confianza.
- Prevision financiera y economica: con una mejora del 3,61% en CRPS normalizado en el dominio Econ/Fin, puede emplearse para proyectar indicadores macroeconomicos o series de mercado con intervalos calibrados para gestion de riesgo.
- Planificacion sanitaria: el dominio Healthcare mejora un 1,99% en CRPS normalizado; el modelo sirve para pronosticar series de ocupacion, demanda de servicios o indicadores epidemiologicos con cuantiles que permiten dimensionar recursos.
- Gestion de transporte y logistica: con 12 de 15 configuraciones ganadas en el dominio Transport, es util para predecir flujos de trafico, volumen de envios o demanda de flota a distintas frecuencias.
- Monitorizacion industrial y mantenimiento predictivo: la estabilidad verificada en flatlines constantes, escalas de 1e-6 a 1e8 y huecos de NaN superiores al 65% lo hace apto para sensores con lecturas intermitentes o valores extremos.
- Evaluacion comparativa de modelos de forecasting: al ser un reemplazo directo del modelo base con la misma interfaz `PatchTSTFMForPrediction`, puede integrarse en pipelines existentes de `granite-tsfm` y en los arneses GIFT-Eval y fev-bench sin cambios de codigo.
- Generacion de intervalos de prediccion calibrados: los 9 niveles de cuantil configurables permiten construir bandas de incertidumbre para sistemas de alerta temprana o scoring de riesgo.

## Benchmarks y rendimiento

Resultados en Salesforce GIFT-Eval (97 configuraciones, `float32`, arnes oficial `SalesforceAIResearch/gift-eval`, normalizacion `seasonal_naive`):

| Metrica (menor es mejor) | Modelo base `granite-timeseries-patchtst-fm-r2` | Axiomorph-Granite-PatchTST-FM-R2-v1 | Delta | Tasa de victorias |
|---|---|---|---|---|
| CRPS / WQL normalizado | 0.46713 | 0.46541 | -0.37% | 54/97 |
| MASE[0.5] normalizado | 0.68342 | 0.68128 | -0.31% | 57/97 |
| WQL / CRPS medio | 0.19949 | 0.19883 | -0.33% | 54/97 |
| MSIS medio | 20.239 | 18.861 | -6.81% | 38/97 (barre los 3 terminos) |

Mejoras por dominio en CRPS normalizado: Econ/Fin -3,61% (4/6), Sales -2,84% (3/4), Healthcare -1,99% (4/5), Transport -0,40% (12/15). Nitidez de intervalos (MSIS medio): corto -9,22%, medio -0,56%, largo -1,83%.

Resultados en AutoGluon fev-bench zero-shot (18/18 tareas compatibles de `tasks_mini.yaml`):

| Metrica (menor es mejor) | Delta frente al modelo base | Tasa de victorias |
|---|---|---|
| SQL (probabilistica principal) | -1,39% | 11/18 |
| WQL | -1,47% | 12/18 |
| MASE | -0,68% | 8/18 |
| WAPE | -0,63% | 10/18 |

## Requisitos de hardware

- VRAM estimada para inferencia en `float32`: aproximadamente 1,5 GB para los pesos (384,6 M de parametros a 4 bytes), mas memoria de activaciones dependiente del tamano de lote y de la ventana de entrada.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM libre para lotes pequenos; el modelo cabe en GPUs de consumo como RTX 3060, RTX 4060, RTX 4090, y tambien en GPUs de datacenter (A100, H100) para lotes grandes.
- Cabe en GPU de consumo: si, con holgura, dado el tamano reducido del checkpoint.
- Opciones de despliegue: la model card documenta el uso via `granite-tsfm >= 0.3.9` con `PatchTSTFMForPrediction.from_pretrained`, en PyTorch con `dtype=torch.float32`. No se mencionan en la informacion disponible integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a un modelo de series temporales).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Rendimiento (GIFT-Eval CRPS norm.) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Axiomorph-Granite-PatchTST-FM-R2-v1 | 384,6 M | no disponible (ejemplo con 512 pasos) | 0.46541 | Apache 2.0 | Hugging Face |
| ibm-granite/granite-timeseries-patchtst-fm-r2 | 384,6 M | no disponible | 0.46713 | Apache 2.0 | Hugging Face |
| Otros modelos de forecasting zero-shot (p. ej. Chronos, TimesFM, Moirai) | no disponible en la informacion | no disponible | no disponible en la informacion | no disponible en la informacion | no disponible en la informacion |

La unica comparativa con datos verificados en la informacion disponible es frente a su modelo base, del que mejora en CRPS normalizado (-0,37%), MASE (-0,31%) y MSIS (-6,81%). No se han proporcionado datos de benchmarks frente a otros modelos fundacionales de series temporales.

## Limitaciones y advertencias

- Es un modelo especifico de series temporales: no genera texto, codigo ni responde a instrucciones; no debe evaluarse con benchmarks de LLM.
- La model card recomienda mantener los pesos en `float32`; no se documentan resultados de cuantizacion ni de inferencia en `float16`/`bfloat16`, por lo que el uso en precision reducida no esta verificado.
- Las mejoras frente al modelo base son moderadas en las metricas principales (-0,31% a -0,37% en CRPS y MASE normalizados) y la tasa de victorias es cercana al 50-59% de las configuraciones; no es una mejora uniforme en todos los dominios ni horizontes.
- En MSIS medio la tasa de victorias es de 38/97 configuraciones, aunque la mejora agregada sea del -6,81%: la ganancia se concentra en un subconjunto de configuraciones.
- No se detallan en la informacion disponible sesgos conocidos, limitaciones por idioma (no aplica) ni restricciones adicionales de licencia; la licencia Apache 2.0 permite uso comercial con atribucion.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado en diciembre de 2026: no hay evidencia de adopcion ni validacion independiente por parte de terceros.
- La evaluacion reportada es autocontenida en la model card del autor; no se ha verificado de forma independiente en la informacion disponible.
- No se documentan limitaciones sobre frecuencias excesivamente altas o series multivariantes; el ejemplo oficial usa series univariantes (ultima dimension de tamano 1).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/axiomorph-research/Axiomorph-Granite-PatchTST-FM-R2-v1
- Modelo base: https://huggingface.co/ibm-granite/granite-timeseries-patchtst-fm-r2
- Dataset de adaptacion: https://huggingface.co/datasets/Salesforce/GiftEvalPretrain
- Arnés de evaluacion GIFT-Eval: https://github.com/SalesforceAIResearch/gift-eval
- Libreria de inferencia `granite-tsfm`: no se proporciona URL en la informacion disponible (requiere version >= 0.3.9)
- Paper o blog del modelo: no disponible en la informacion proporcionada
