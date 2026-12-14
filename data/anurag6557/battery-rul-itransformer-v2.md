# anurag6557/battery-rul-itransformer-v2

## Resumen

iTransformer-v2 es un conjunto de pesos para predicción de estado de salud (SOH) y vida útil restante (RUL) de celdas de ion-litio, publicado por el usuario anurag6557 en Hugging Face bajo licencia MIT. No es un modelo de lenguaje: se trata de un modelo de series temporales basado en iTransformer (atención invertida sobre canales) que predice SOH a horizontes de 1, 10, 25, 50 y 100 ciclos y RUL hasta el 80 % de SOH, con intervalos de predicción calibrados mediante CQR (conformalized quantile regression) con cobertura objetivo del 90 %.

El repositorio incluye dos variantes: un modelo de laboratorio (`itransformer_sc`) de un solo canal que requiere el historial de SOH y un log de capacidad, y modelos de campo por protocolo (NASA, CALCE y Toyota) que no requieren historial de SOH y usan características específicas de cada protocolo. Los pesos ocupan aproximadamente 1 MB, con un límite de 250 000 parámetros en la receta de entrenamiento, y se exportan a ONNX con el preprocesado y postprocesado integrados, lo que permite ejecución en navegador mediante ONNX Runtime Web.

Su relevancia es acotada: el propio autor lo destina a investigación y demostración, no a producción, y advierte de que cada modelo solo es válido para el protocolo con el que se entrenó.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | iTransformer (atención invertida sobre canales), variante de un solo canal (SC) en laboratorio y variantes de campo por protocolo |
| Parametros totales | Aproximadamente 250 k como máximo (pesos de unos 1 MB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible como contexto de lenguaje; lookback de 32 o 64 ciclos en campo (NASA 64, CALCE 32, Toyota 128/32/32 según horizonte) |
| Tipos de cuantizacion | No disponible (exportación a ONNX, sin cuantizaciones publicadas) |
| Idiomas soportados | No aplica (modelo de series temporales; la model card no declara idiomas) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`forecast.pt`, `rul.pt`) y ONNX (`forecast.onnx`, `rul.onnx`) |

## Arquitectura y entrenamiento

El modelo emplea iTransformer, una variante de transformer que aplica la atención sobre la dimensión de canales en lugar de sobre la dimensión temporal. La variante de laboratorio (`itransformer_sc`) toma como entrada el historial de SOH y resúmenes causales de SOH, normalizando la capacidad por la media de los primeros 5 ciclos. La salida son cabezas cuantílicas multi-horizonte directas (q = 0,05 a 0,95, pérdida pinball) para SOH en h = 1, 10, 25, 50 y 100, y para RUL hasta el 80 % de SOH. Los intervalos se obtienen mediante CQR con alpha = 0,1, calibrados sobre celdas no vistas en entrenamiento; la cobertura en el conjunto de calibración es de aproximadamente 0,9000 en todos los horizontes.

Los modelos de campo se entrenan uno por protocolo (NASA con 3 celdas de entrenamiento y 1 reservada, CALCE con 3 y 1, Toyota con 41 y 83) porque las señales de campo son específicas de cada protocolo: las ventanas de voltaje difieren (NASA/CALCE 3,85-4,15 V; Toyota 3,50-3,58 V) y un desplazamiento de lote dentro de un mismo dataset ya rompe las señales. Se usa un ensamble cross-fit de submodelos de pliegues internos (3 para NASA, 3 para CALCE, 5 para Toyota) promediados y exportados como un único grafo ONNX por tarea. El guardia OOD se basa en la distancia del vector de canales escalado del último ciclo respecto a los ciclos de entrenamiento (percentil 99 de entrenamiento, covarianza diagonal o Ledoit-Wolf), con indicadores de canales ausentes e historiales más cortos que el lookback.

## Capacidades

- Predicción de SOH a horizontes de 1, 10, 25, 50 y 100 ciclos.
- Predicción de RUL hasta el 80 % de SOH.
- Estimación de incertidumbre mediante intervalos conformales CQR (alpha = 0,1, cobertura objetivo 0,90).
- Detección de entradas fuera de distribución (OOD) mediante distancia al conjunto de entrenamiento, con indicadores de canales ausentes e historial insuficiente.
- Ejecución en navegador con ONNX Runtime Web, con el paso CQR y la comprobación OOD portados a JavaScript y verificados frente a Python.
- Dos modos de entrada: con historial de SOH (modelo de laboratorio) y sin historial de SOH (modelos de campo por protocolo).
- No dispone de generación de texto, razonamiento, código, visión, tool calling ni capacidades multilingües.

## Casos de uso

- Investigación en degradación de baterías: el modelo permite estimar SOH y RUL sobre celdas cuyo ciclado se parezca a los protocolos NASA, CALCE o Toyota, y evaluar la fiabilidad de la estimación mediante la cobertura de los intervalos conformales.
- Demostración interactiva en navegador: los grafos ONNX con preprocesado y postprocesado integrados, junto al paso CQR portado a JavaScript, permiten ejecutar la inferencia en cliente sin backend, como en el Space del autor.
- Análisis comparativo de protocolos: los modelos de campo por protocolo sirven para estudiar cómo cambia el rendimiento bajo desplazamiento de protocolo, por ejemplo en Toyota test2, donde iTransformer obtiene 1,55 %SOH frente a al menos 2,19 %SOH de las alternativas.
- Validación de pipelines de mantenimiento predictivo en laboratorio: el modelo de un solo canal solo necesita historial de SOH y un log de capacidad, lo que reduce los requisitos de instrumentación frente a variantes multicanal.
- Detección de datos anómalos o incompletos: el guardia OOD y los indicadores de canales ausentes permiten marcar ciclos que no se parecen a los de entrenamiento antes de aceptar una predicción.
- Docencia y prototipado de incertidumbre conformal: el repositorio incluye recetas, tablas de benchmarks y ADRs que documentan las decisiones de calibración y despliegue, útiles como ejemplo reproducible de CQR en series temporales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona tablas generadas en `reports/tables/` y un veredicto sobre el ranking de modelos (LSTM con 2,25 frente a iTransformer con 2,33 en el ranking global), pero no se incluyen en la información proporcionada los valores completos de MMLU, HumanEval, GSM8K ni equivalentes, que no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada: inferior a 1 MB para los pesos; el modelo cabe en CPU sin GPU dedicada.
- GPU recomendadas: no se requiere GPU; cualquier CPU moderna es suficiente para la inferencia.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer e incluso en navegador mediante ONNX Runtime Web.
- Opciones de despliegue: PyTorch (`forecast.pt`, `rul.pt`), ONNX Runtime en Python y ONNX Runtime Web en navegador; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / lookback | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| iTransformer-v2 (este modelo) | Hasta 250 k | 32-128 ciclos según protocolo | Ranking global 2,33; Toyota test2 SOH 1,55 %SOH | MIT | Hugging Face y GitHub |
| LSTM (referencia del autor) | No disponible | No disponible | Ranking global 2,25; Toyota test2 SOH al menos 2,19 %SOH | No disponible | Referencia interna del repositorio |
| Variante multicanal de iTransformer | No disponible | No disponible | Estadísticamente empatada con la variante SC en la mayoría de condiciones | No disponible | Referencia interna del repositorio |

## Limitaciones y advertencias

- Uso previsto exclusivamente de investigación y demostración; el autor no lo respalda para producción.
- Específico de protocolo: un modelo solo es válido para el protocolo con el que se entrenó; otras químicas, protocolos de carga o temperaturas no están soportados.
- El guardia OOD es débil: marca aproximadamente el 6 % de los ciclos de Toyota test2 y no puede calibrarse en NASA con 3 celdas de entrenamiento (B0018 se marca casi siempre).
- La transferencia zero-shot entre químicas falla, según el ADR-0012 citado en la model card.
- Los intervalos conformales subcubren bajo desplazamiento de protocolo en Toyota test2.
- El modelo de laboratorio requiere un log de capacidad, que no siempre está disponible en usuarios públicos.
- No hay datos de sesgos, alucinación ni rendimiento multilingüe porque no es un modelo de lenguaje.
- La licencia MIT permite uso comercial, pero el autor restringe el uso previsto a investigación y demostración.

## Enlaces

- Hugging Face: https://huggingface.co/anurag6557/battery-rul-itransformer-v2
- Repositorio GitHub: https://github.com/anuragjha6557/battery-rul-transformers
- Demo (Space): https://huggingface.co/spaces/anurag6557/battery-rul-itransformer-v2
- ADR-0006 (límite de parámetros): https://github.com/anuragjha6557/battery-rul-transformers/blob/main/docs/decisions/0006-equal-budget-tuning.md
- ADR-0008 (hallazgos de baseline): https://github.com/anuragjha6557/battery-rul-transformers/blob/main/docs/decisions/0008-baseline-findings.md
- ADR-0011 (método de incertidumbre): https://github.com/anuragjha6557/battery-rul-transformers/blob/main/docs/decisions/0011-uq-method.md
- ADR-0012 (transferencia entre químicas): https://github.com/anuragjha6557/battery-rul-transformers/blob/main/docs/decisions/0012-toyo (enlace truncado en la información proporcionada)
- ADR-0014 (selección final de modelo): https://github.com/anuragjha6557/battery-rul-transformers/blob/main/docs/decisions/0014-final-model-selection.md
- ADR-0015 (despliegue): https://github.com/anuragjha6557/battery-rul-transformers/blob/main/docs/decisions/0015-deployment.md
- ADR-0018 (política de outliers e entradas de campo): https://github.com/anuragjha6557/battery-rul-transformers/blob/main/docs/decisions/0018-outlier-policy-and-field-inputs.md
- ADR-0021 (veredicto de iTransformer en campo): https://github.com/anuragjha6557/battery-rul-transformers/blob/main/docs/decisions/0021-itransformer-field-verdict.md
- ADR-0022 (despliegue en campo): https://github.com/anuragjha6557/battery-rul-transformers/blob/main/docs/decisions/0022-field-deployment.md
