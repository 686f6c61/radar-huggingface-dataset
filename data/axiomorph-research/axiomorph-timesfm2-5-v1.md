# axiomorph-research/Axiomorph-TimesFM2.5-v1

## Resumen

Axiomorph-TimesFM2.5-v1 es un checkpoint de forecasting de series temporales publicado por Axiomorph Research, obtenido mediante post-entrenamiento sobre el modelo base google/timesfm-2.5-200m-pytorch de Google Research. Se distribuye como un ajuste "drop-in" de los pesos originales en formato safetensors, sin cambios arquitectónicos y con la misma librería timesfm, de modo que cualquier código que cargue el modelo base puede sustituirlo cambiando únicamente el identificador del repositorio.

El modelo resuelve el problema de predicción probabilística de series temporales: dado un histórico de hasta 15.360 puntos, genera horizontes de hasta 1.024 pasos con cuantiles continuos, manteniendo causalidad estricta y un único checkpoint global evaluado de forma idéntica en las 97 configuraciones oficiales del benchmark GIFT-Eval. Su relevancia radica en que ofrece una mejora medible y verificable frente al modelo de Google en métricas normalizadas de CRPS/WQL y MASE, con licencia Apache 2.0 y sin contaminación de los datos de test (entrenado solo con el corpus no filtrado Salesforce/GiftEvalPretrain).

El checkpoint tiene 231.289.280 parámetros (aproximadamente 200M según la nomenclatura del modelo base) y un tamaño de repositorio de 0,9 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TimesFM 2.5 (transformer decoder-only para series temporales, según el modelo base google/timesfm-2.5-200m-pytorch) |
| Parametros totales | 231.289.280 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 15.360 puntos (max_context configurado en la evaluación oficial) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de series temporales; no procesa texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (checkpoint TimesFM_2p5_200M_torch, trust_remote_code=False) |

## Arquitectura y entrenamiento

El modelo hereda íntegramente la arquitectura de google/timesfm-2.5-200m-pytorch, un transformer decoder-only diseñado para forecasting de series temporales con soporte de cuantiles continuos (use_continuous_quantile_head=True), normalización de entradas, invarianza a flip temporal e inferencia de positividad. No se han introducido cambios arquitectónicos ni parámetros adicionales: el checkpoint es un ajuste de pesos del modelo base.

El post-entrenamiento se realizó exclusivamente sobre un subconjunto del corpus oficial Salesforce/GiftEvalPretrain, con un 0 % de solapamiento con los 23 conjuntos de test de Salesforce/GiftEval, según declara el autor. La evaluación se ejecuta con la configuración oficial de TimesFM-2.5 (max_context=15360, max_horizon=1024, normalize_inputs=True, use_continuous_quantile_head=True, force_flip_invariance=True, infer_is_positive=True, fix_quantile_crossing=True) sobre un único checkpoint fijo aplicado a las 97 configuraciones del benchmark. No se detallan en la información disponible el número de tokens de entrenamiento, la composición exacta del subconjunto ni si se emplearon técnicas de RLHF/DPO (no aplicables a este tipo de modelo).

## Capacidades

- Predicción probabilística de series temporales con cuantiles continuos (CRPS/WQL).
- Forecasting con horizontes de hasta 1.024 pasos y contexto de hasta 15.360 puntos.
- Evaluación estandarizada en los 7 dominios oficiales de GIFT-Eval: Econ/Fin, Energy, Healthcare, Nature, Sales, Transport y Web/CloudOps.
- Cobertura de 10 frecuencias temporales y horizontes cortos, medios y largos.
- Invarianza a flip temporal (force_flip_invariance) y corrección de cruce de cuantiles (fix_quantile_crossing).
- Inferencia de positividad (infer_is_positive) para series no negativas.
- Compatibilidad directa con la librería timesfm y el harness gift-eval de Salesforce.
- No dispone de tool calling, capacidades de agente, visión, audio ni procesamiento de lenguaje natural.

## Casos de uso

- Previsión de demanda energética: el modelo puede generar predicciones probabilísticas de consumo eléctrico a horizontes de hasta 1.024 pasos con contexto de 15.360 puntos, adecuado para planificación de red y mercados mayoristas; el dominio Energy concentra 32 de las 97 configuraciones evaluadas con 18 victorias y 14 derrotas frente al modelo base.
- Pronóstico de ventas y planificación de inventario: en el dominio Sales (4 configuraciones) el modelo obtiene 2 victorias y 2 derrotas con una mejora geométrica de CRPS del -0,25 %, útil para reposición y previsión de roturas de stock.
- Monitorización de infraestructura y CloudOps: con 20 configuraciones en Web/CloudOps y 11 victorias frente a 9 derrotas, el modelo sirve para detectar anomalías y prever carga de servidores o latencias en sistemas distribuidos.
- Predicción de series financieras y económicas: el dominio Econ/Fin muestra 6 victorias y 0 derrotas con una mejora geométrica de CRPS del -2,03 %, el mejor resultado por dominio, adecuado para gestión de riesgo y planificación presupuestaria.
- Previsión de tráfico y transporte: el dominio Transport (15 configuraciones) obtiene 13 victorias y 2 derrotas con -0,25 % en CRPS y -0,22 % en MASE, aplicable a planificación de flotas y gestión de infraestructuras viarias.
- Series sanitarias y epidemiológicas: en Healthcare (5 configuraciones) el modelo logra 3 victorias y 2 derrotas con -2,72 % en CRPS, útil para previsión de ocupación hospitalaria o incidencia de enfermedades.
- Evaluación reproducible en pipelines de investigación: al ser un checkpoint drop-in sin cambios arquitectónicos, cualquier equipo puede reproducir all_results.csv con el harness oficial de GIFT-Eval para validar comparativas internas antes de adoptarlo en producción.

## Benchmarks y rendimiento

Resultados agregados oficiales en las 97 configuraciones de GIFT-Eval:

| Metrica | google/timesfm-2.5-200m-pytorch | Axiomorph-TimesFM2.5-v1 | Delta |
|---|---:|---:|---:|
| CRPS/WQL normalizado vs. Seasonal_Naive (menor es mejor) | 0,4903 | 0,4883 | -0,40 % |
| MASE[0.5] normalizado vs. Seasonal_Naive (menor es mejor) | 0,7050 | 0,7043 | -0,10 % |
| WQL/CRPS medio | 0,21043 | 0,20951 | -0,44 % |
| WQL/CRPS mediano | 0,11247 | 0,11167 | -0,71 % |
| MSIS medio | 22,253 | 21,406 | -3,81 % |
| Tasa de victorias en 97 splits | — | 59/97 CRPS · 73/97 MASE | — |

Desglose por dominio:

| Dominio | Configs | CRPS V/D | Delta CRPS geom. | Delta MASE geom. |
|---|---:|---|---:|---:|
| Econ/Fin | 6 | 6/0 | -2,03 % | -0,06 % |
| Energy | 32 | 18/14 | -0,07 % | -0,18 % |
| Healthcare | 5 | 3/2 | -2,72 % | +0,02 % |
| Nature | 15 | 6/9 | +0,02 % | -0,08 % |
| Sales | 4 | 2/2 | -0,25 % | -0,14 % |
| Transport | 15 | 13/2 | -0,25 % | -0,22 % |
| Web/CloudOps | 20 | 11/9 | -0,32 % | +0,07 % |

Desglose por horizonte:

| Termino | Configs | CRPS V/D | Delta CRPS geom. | Delta MASE geom. |
|---|---:|---|---:|---:|
| short | 55 | 37/18 | -0,65 % | -0,04 % |
| medium | 21 | 11/10 | +0,02 % | -0,18 % |
| long | 21 | 11/10 | -0,17 % | -0,15 % |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 231 millones de parámetros en fp32 el peso ronda los 0,9 GB, por lo que en la práctica cabe en cualquier GPU consumer.
- GPU recomendadas: no se especifican; por tamaño, cualquier GPU con al menos 2-4 GB de VRAM debería ser suficiente para inferencia en precisión completa.
- Cabe en GPU consumer: sí, previsiblemente en RTX 3060, RTX 4060, RTX 4090 y similares (dato no confirmado explícitamente en la model card).
- Opciones de despliegue: librería oficial timesfm (TimesFM_2p5_200M_torch.from_pretrained) con trust_remote_code=False; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el autor declara 0,0 % de sobrecoste de latencia de inferencia frente al modelo base al no haber cambios arquitectónicos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto max. | Rendimiento (CRPS norm. GIFT-Eval) | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| Axiomorph-TimesFM2.5-v1 | 231.289.280 | 15.360 | 0,4883 | Apache 2.0 | Hugging Face |
| google/timesfm-2.5-200m-pytorch | ~200M | 15.360 | 0,4903 | Apache 2.0 | Hugging Face |
| Otros modelos de forecasting | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparativa directa disponible es frente al modelo base de Google, del que deriva. No se han proporcionado datos de otros modelos de forecasting (por ejemplo, Chronos, Moirai o Lag-Llama) en la información disponible.

## Limitaciones y advertencias

- Mejora modesta: la ganancia agregada es de -0,40 % en CRPS normalizado y -0,10 % en MASE, por lo que en muchos escenarios la diferencia frente al modelo base puede ser marginal.
- Derrotas en varios dominios: en Nature el modelo pierde 9 de 15 configuraciones y el CRPS geométrico empeora un +0,02 %; en Energy pierde 14 de 32 configuraciones.
- Empeoramiento en MASE en Healthcare (+0,02 %) y Web/CloudOps (+0,07 %), por lo que conviene validar por dominio antes de adoptarlo.
- En horizontes medios el CRPS geométrico empeora un +0,02 %; en horizontes largos la mejora es pequeña (-0,17 %).
- Riesgo de sobreajuste al benchmark GIFT-Eval: aunque el autor declara 0 % de solapamiento con los conjuntos de test, el post-entrenamiento se realizó sobre GiftEvalPretrain, por lo que el rendimiento fuera de la distribución de GIFT-Eval no está caracterizado.
- El modelo es específico de series temporales: no procesa texto, no soporta tool calling ni agentes, y no debe usarse para tareas de lenguaje natural.
- No se detallan sesgos conocidos ni el número de tokens de entrenamiento; la información de procedencia se limita a lo declarado por el autor.
- Licencia Apache 2.0: permite uso comercial con atribución, pero al derivar del modelo de Google conviene revisar los términos del modelo base.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; el mantenimiento y soporte por parte del autor no están garantizados.
- No se han publicado resultados de benchmarks fuera de GIFT-Eval en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/axiomorph-research/Axiomorph-TimesFM2.5-v1
- Modelo base: https://huggingface.co/google/timesfm-2.5-200m-pytorch
- Dataset de evaluación: https://huggingface.co/datasets/Salesforce/GiftEval
- Dataset de pretraining: https://huggingface.co/datasets/Salesforce/GiftEvalPretrain
- Repositorio de benchmarks: https://github.com/axiomorph-research/benchmarks
- Contacto: evals@axiomorph-research.org
