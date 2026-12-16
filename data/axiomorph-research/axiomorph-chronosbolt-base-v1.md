# axiomorph-research/Axiomorph-ChronosBolt-Base-v1

## Resumen

Axiomorph-ChronosBolt-Base-v1 es un modelo fundacional de prediccion de series temporales de tipo probabilistico desarrollado por Axiomorph Research. Se trata de un fine-tuning de `amazon/chronos-bolt-base` (205 millones de parametros, arquitectura T5 encoder-decoder) que mantiene exactamente la misma arquitectura, numero de parametros e interfaz de inferencia (`ChronosBoltPipeline`) que el modelo base, pero mejora la calibracion de cuantiles, la precision puntual y la nitidez de los intervalos de prediccion.

El modelo se distribuye en formato `safetensors` estandar con `trust_remote_code=False`, lo que permite usarlo como sustituto directo del modelo original sin codigo personalizado ni sobrecoste de latencia. Su relevancia radica en que ofrece mejoras verificadas en los dos benchmarks de referencia del sector (Salesforce GIFT-Eval, 97 configuraciones, y AutoGluon fev-bench, 20 tareas) manteniendo la licencia Apache-2.0 y el mismo coste computacional que el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | T5 encoder-decoder (Chronos-Bolt) |
| Parametros totales | 205.292.928 (~205 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el modelo base soporta bfloat16) |
| Idiomas soportados | no disponible (modelo numerico de series temporales, no textual) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`trust_remote_code=False`) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura T5 encoder-decoder de Chronos-Bolt, disenada para prediccion probabilistica de series temporales mediante tokenizacion de valores numericos y generacion de cuantiles. El modelo base fue desarrollado por Amazon Science y este fine-tuning lo adapta sobre el dataset `Salesforce/GiftEvalPretrain` junto con series temporales sinteticas, sin solapamiento con los splits de test de GIFT-Eval ni con las tareas de evaluacion de fev-bench (el autor declara `testdata_leakage: "No"`).

La innovacion principal es la mejora de calibracion probabilistica: el modelo reduce el CRPS/WQL normalizado un 0,90 % y el MSIS medio un 4,57 % respecto al modelo base, con una tasa de victoria del 74,2 % en las 97 configuraciones de GIFT-Eval. No se introducen cambios arquitectonicos ni codigo personalizado: los pesos son un ajuste fino directo que conserva la interfaz `ChronosBoltPipeline` y el coste de inferencia del original.

## Capacidades

- Prediccion probabilistica de series temporales univariadas mediante cuantiles configurables (por defecto 9 deciles, de 0,1 a 0,9).
- Prediccion puntual (media) junto con intervalos de prediccion calibrados.
- Inferencia zero-shot sin reentrenamiento por serie, gracias a su naturaleza de modelo fundacional.
- Evaluacion en regimenes de horizonte corto, medio y largo (mejoras verificadas en los tres).
- Robustez numerica verificada: cero salidas no finitas (NaN/Inf) en 13 casos extremos (flatlines, escalas de 1e-6 a 1e8, huecos NaN del 40-65 %, series ultracortas de longitud 12, senales sin ruido, rollouts de 96 pasos).
- Equivariancia de escala verificada con error relativo maximo de 2e-6 a escala 1e-6 y 6e-6 a escala 1e8.
- Cobertura empirica del intervalo del 80 % mejorada de 0,7579 (base) a 0,7877.
- No dispone de capacidades de generacion de texto, codigo, vision, tool calling ni agentes: es un modelo puramente numerico de forecasting.

## Casos de uso

- Prediccion de demanda energetica: el modelo puede generar cuantiles de consumo electrico a horizontes cortos, medios y largos; en el dominio Energy de GIFT-Eval gana en 24/32 configuraciones con una mejora de WQL del 0,64 % y de MSIS del 4,61 % respecto al base, lo que permite dimensionar margenes de reserva con intervalos calibrados.
- Planificacion financiera y economica: en el dominio Econ/Fin gana en 5/6 configuraciones de WQL (-2,50 %) y 6/6 de MASE (-1,45 %), adecuado para proyecciones de ingresos, tipos de cambio o indicadores macro con bandas de incertidumbre.
- Monitorizacion de infraestructura cloud y web: con mejoras del 1,17 % en WQL y del 4,98 % en MSIS en el dominio Web/CloudOps (18/20 victorias en MSIS), sirve para predecir latencias, trafico o consumo de recursos y disparar alertas basadas en intervalos.
- Previsiones de transporte y logistica: en Transport gana en 14/15 configuraciones de WQL (-1,21 %) y mejora MSIS un 5,02 %, util para predecir flujos de pasajeros, tiempos de trayecto o volumen de envios.
- Series sanitarias: en Healthcare gana 5/5 configuraciones con WQL -3,06 % y MASE -1,21 %, aplicable a prevision de ingresos hospitalarios o incidencia de enfermedades con intervalos fiables.
- Integracion como baseline en pipelines de AutoML: al ser un drop-in de `amazon/chronos-bolt-base` con la misma API `ChronosBoltPipeline`, puede sustituir al modelo original en frameworks como AutoGluon sin cambios de codigo, con mejoras del 0,73 % en SQL y del 0,83 % en WQL en fev-bench.
- Analisis de series con huecos y valores atipicos: la robustez verificada frente a huecos NaN del 40-65 % y escalas extremas lo hace apto para datos de sensores reales con calidad irregular.

## Benchmarks y rendimiento

Resultados en las 97 configuraciones oficiales de Salesforce GIFT-Eval (`testdata_leakage: "No"`, bfloat16, 9 deciles, evaluacion univariada):

| Metrica (menor es mejor) | amazon/chronos-bolt-base | Axiomorph-ChronosBolt-Base-v1 | Delta | Tasa de victoria |
|---|---|---|---|---|
| CRPS / WQL normalizado | 0,56215 | 0,55711 | -0,90 % | 72/97 (74,2 %) |
| WQL / CRPS medio | 0,21920 | 0,21823 | -0,44 % | 72/97 |
| MASE[0.5] normalizado | 0,80958 | 0,80559 | -0,49 % | 62/97 (63,9 %) |
| MSIS medio | 29,084 | 27,755 | -4,57 % | 66/97 (68,0 %) |

Desglose por horizonte (GIFT-Eval):

| Horizonte | Configs | WQL geometrico | MASE geometrico | MSIS geometrico |
|---|---|---|---|---|
| Corto | 55 | -0,88 % (41/55) | -0,55 % (38/55) | -0,23 % |
| Medio | 21 | -1,01 % (16/21) | -0,41 % (12/21) | -7,76 % (20/21) |
| Largo | 21 | -0,82 % (15/21) | -0,42 % (12/21) | -8,02 % (20/21) |

Resultados zero-shot en AutoGluon fev-bench (`tasks_mini.yaml`, 20/20 tareas):

| Metrica (menor es mejor) | Delta vs. base | Tasa de victoria |
|---|---|---|
| SQL (probabilistico) | -0,73 % | 17/20 (85 %) |
| WQL | -0,83 % | 16/20 (80 %) |
| MASE | -0,55 % | 16/20 (80 %) |
| WAPE | -0,47 % | 15/20 (75 %) |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 205 M de parametros, en bfloat16 los pesos ocupan aproximadamente 0,4 GB, por lo que la huella total con activaciones es de pocos GB.
- GPU recomendadas: cualquier GPU con al menos unos pocos GB de VRAM; el modelo cabe holgadamente en GPU de consumo como RTX 3060, RTX 4070 o RTX 4090.
- Cabe en GPU de consumo: si, practicamente en cualquier GPU moderna con 4 GB o mas de VRAM.
- Opciones de despliegue: libreria `chronos-forecasting` (`BaseChronosPipeline.from_pretrained`), con `device_map="cuda"` y `dtype=torch.bfloat16`; no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI (son herramientas orientadas a modelos de lenguaje).
- Latencia y throughput: no disponibles; el autor indica que el modelo tiene un 0 % de sobrecoste de latencia de inferencia respecto al modelo base.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Axiomorph-ChronosBolt-Base-v1 | ~205 M | no disponible | GIFT-Eval CRPS norm. 0,55711; fev-bench SQL -0,73 % vs. base | Apache-2.0 | Hugging Face |
| amazon/chronos-bolt-base | ~205 M | no disponible | GIFT-Eval CRPS norm. 0,56215 | Apache-2.0 | Hugging Face |
| Chronos-Bolt (familia, variantes tiny/small/medium) | no disponible | no disponible | no disponible | Apache-2.0 | Hugging Face |
| Otros modelos de forecasting de series temporales (p. ej. TimesFM, Moirai) | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa directa mas solida es frente a su modelo base `amazon/chronos-bolt-base`, del que hereda arquitectura y parametros exactos y al que supera en las cuatro metricas principales de GIFT-Eval y en las cuatro de fev-bench.

## Limitaciones y advertencias

- Modelo puramente numerico de series temporales: no procesa texto, codigo ni imagenes, y no soporta tool calling ni agentes.
- Las mejoras son modestas en terminos absolutos (0,44-0,90 % en WQL/CRPS, 4,57 % en MSIS): no debe esperarse un salto cualitativo frente al modelo base, sino una mejora incremental de calibracion.
- La evaluacion es univariada; el comportamiento en escenarios multivariantes no esta documentado.
- No hay informacion sobre sesgos: al operar sobre datos numericos, el riesgo de sesgo depende de la distribucion de las series de entrenamiento (`Salesforce/GiftEvalPretrain` y series sinteticas), no documentada en detalle.
- Riesgo de alucinacion en sentido estricto no aplica, pero si existe riesgo de predicciones mal calibradas fuera de la distribucion de los datos de entrenamiento; la cobertura empirica del 80 % es 0,7877, ligeramente por debajo del nominal.
- La longitud de contexto y los tipos de cuantizacion no estan documentados en la informacion disponible.
- Licencia Apache-2.0: permite uso comercial sin restricciones significativas, con obligacion de mantener avisos de licencia y atribucion.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta y fue creado en diciembre de 2026; se trata de un modelo muy reciente con poca validacion independiente por parte de la comunidad.
- La evaluacion ha sido realizada por el propio autor (Axiomorph Research); no se han encontrado evaluaciones independientes.

## Enlaces

- Hugging Face: https://huggingface.co/axiomorph-research/Axiomorph-ChronosBolt-Base-v1
- Modelo base: https://huggingface.co/amazon/chronos-bolt-base
- Repositorio de benchmarks del autor: https://github.com/axiomorph-research/benchmarks
- Dataset de entrenamiento: https://huggingface.co/datasets/Salesforce/GiftEvalPretrain
- Benchmark GIFT-Eval: https://github.com/SalesforceAIResearch/gift-eval
- Benchmark fev-bench: https://github.com/autogluon/fev
- Contacto: evals@axiomorph-research.org
