# axiomorph-research/Axiomorph-Chronos2-99M-v2

## Resumen

Axiomorph-Chronos2-99M-v2 es un modelo de prediccion de series temporales probabilistica desarrollado por Axiomorph Research, derivado mediante ajuste fino del modelo base amazon/chronos-2 de Amazon Science. Se trata de una version compacta de menos de 100 millones de parametros (99.937.824 exactamente, un 16,35% menos que los 119,5M de Chronos-2) que mantiene la compatibilidad total con la clase Chronos2Model de la libreria chronos-forecasting, sin requerir codigo personalizado ni kernels propios.

El modelo resuelve el problema de la prevision probabilistica de series temporales multivariantes y univariantes, ofreciendo distribuciones cuantilicas calibradas en lugar de predicciones puntuales. Su relevancia actual radica en que reduce el coste computacional y de memoria respecto al modelo original manteniendo, e incluso mejorando ligeramente, las metricas oficiales del benchmark GIFT-Eval de Salesforce en sus 97 configuraciones. Frente a la version v1 del mismo autor, la v2 mejora el CRPS normalizado (0,4786 a 0,4768), el WQL medio (0,20430 a 0,19868) y el WQL mediano (0,11003 a 0,10784).

La arquitectura subyacente es de tipo T5 (transformer encoder-decoder) adaptada a series temporales, con cuantizacion de valores y prediccion de cuantiles. La longitud de contexto, los idiomas soportados y el pipeline no estan disponibles en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | T5 (transformer encoder-decoder adaptado a series temporales, familia Chronos-2) |
| Parametros totales | 99.937.824 (99,94M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo numerico de series temporales, no linguistico) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo de 0,4 GB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de amazon/chronos-2, basada en un transformer T5 encoder-decoder disenado para prevision de series temporales. Los valores de la serie se tokenizan mediante cuantizacion y el modelo predice distribuciones de cuantiles, lo que permite obtener intervalos de prediccion calibrados. La inferencia se realiza con la clase Chronos2Model de chronos-forecasting en precision bfloat16, con la opcion cross_learning activada, y sin necesidad de trust_remote_code ni kernels personalizados.

El ajuste fino se realizo exclusivamente sobre el corpus Salesforce/GiftEvalPretrain, disenado para evitar contaminacion con los 23 conjuntos de test de Salesforce/GiftEval (el autor declara testdata_leakage: "No" y 0% de solapamiento). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre el uso de RLHF o DPO. Como innovaciones destacables, el autor reporta verificacion de equivarianza de escala entre 1e-6 y 1e8, estabilidad ante valores faltantes, series planas y rollouts largos, cero salidas no finitas y cero inversiones de cuantiles externos, asi como una mejora del 3,05% en WQL geometrico frente al modelo original en las 43 configuraciones multivariantes nativas de GIFT-Eval.

## Capacidades

- Prevision probabilistica de series temporales univariantes y multivariantes mediante prediccion de cuantiles.
- Generacion de intervalos de prediccion calibrados (WQL, MSIS) en lugar de solo valores puntuales.
- Evaluacion estandarizada en las 97 configuraciones oficiales de GIFT-Eval.
- Manejo de valores faltantes, series planas y horizontes de prediccion largos con estabilidad verificada.
- Equivarianza de escala: el comportamiento se mantiene consistente ante cambios de magnitud de los datos entre 1e-6 y 1e8.
- Compatibilidad directa con la API BaseChronosPipeline de chronos-forecasting.
- No dispone de capacidades de generacion de texto, codigo, vision, audio, tool calling ni agentes, al ser un modelo especializado en series temporales.

## Casos de uso

- Prevision de demanda en retail: el modelo puede generar distribuciones de demanda futura por producto y tienda, permitiendo planificar inventario con intervalos de confianza en lugar de estimaciones puntuales; su tamano compacto facilita el despliegue en infraestructura modesta.
- Monitorizacion de infraestructura y capacidad: prediccion de metricas como uso de CPU, memoria o trafico de red con cuantiles, lo que permite configurar alertas basadas en umbrales probabilisticos y anticipar saturaciones.
- Planificacion energetica: prevision de consumo electrico o generacion renovable en horizontes cortos y medios, aprovechando el soporte multivariante para modelar varias series correlacionadas simultaneamente.
- Gestion financiera y tesoreria: proyeccion de flujos de caja o indicadores economicos con bandas de incertidumbre, util para escenarios de riesgo y planificacion presupuestaria.
- Mantenimiento predictivo industrial: prevision de variables de sensores (temperatura, vibracion, presion) para detectar desviaciones respecto a la distribucion esperada antes de que se produzca un fallo.
- Evaluacion comparativa de modelos de forecasting: al ser compatible con GIFT-Eval y con la API estandar de Chronos, sirve como baseline ligero en estudios de investigacion sobre metodos de prevision probabilistica.
- Despliegue en entornos con recursos limitados: con menos de 100M de parametros y pesos en bfloat16, puede ejecutarse en GPU de consumo o incluso en CPU para cargas por lotes, reduciendo costes frente a modelos de mayor tamano.

## Benchmarks y rendimiento

Resultados oficiales en las 97 configuraciones de Salesforce/GiftEval:

| Modelo | Parametros | Norm CRPS (↓) | Norm MASE (↓) | Mean WQL (↓) | Median WQL (↓) | Mean MSIS (↓) | Win-Rate vs. Chronos-2 |
|---|---|---|---|---|---|---|---|
| Stock amazon/chronos-2 | 119,48M | 0,4854 | 0,6978 | 0,20797 | 0,11154 | 19,707 | — |
| Axiomorph-Chronos2-v2 | 119,48M | 0,4766 (-1,82%) | 0,6930 (-0,69%) | 0,19961 (-4,02%) | 0,10723 | 18,941 (-3,89%) | 55/97 WQL · 55/97 MASE |
| Axiomorph-Chronos2-99M-v1 | 99,94M | 0,4786 (-1,40%) | 0,6931 (-0,67%) | 0,20430 | 0,11003 | 18,599 (-5,62%) | 67/97 WQL · 64/97 MASE |
| Axiomorph-Chronos2-99M-v2 | 99,94M | 0,4768 (-1,78%) | 0,6953 (-0,36%) | 0,19868 (-4,47%) | 0,10784 | 18,688 (-5,17%) | 55/97 WQL · 52/97 MASE |

En las 43 configuraciones multivariantes nativas de GIFT-Eval, el autor reporta una mejora del 3,05% en WQL geometrico frente al modelo original.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 99,94M de parametros en bfloat16, los pesos ocupan aproximadamente 0,2 GB; el pico de memoria dependera de la longitud de las series y del tamano de lote, pero es previsiblemente inferior a 1 GB en configuraciones tipicas.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; el modelo cabe en GPU de consumo como RTX 3060, RTX 4060 o superiores, y tambien en GPU de datacenter (A100, H100) donde el cuello de botella sera el procesamiento por lotes, no la memoria.
- Cabe en GPU de consumo: si, practicamente en cualquier GPU moderna con soporte de bfloat16 o float16.
- Opciones de despliegue: la via oficial es la libreria chronos-forecasting mediante BaseChronosPipeline.from_pretrained con device_map y dtype; no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (Norm CRPS GIFT-Eval) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| amazon/chronos-2 | 119,48M | no disponible | 0,4854 | Apache-2.0 | Hugging Face |
| Axiomorph-Chronos2-v2 | 119,48M | no disponible | 0,4766 | Apache-2.0 | Hugging Face |
| Axiomorph-Chronos2-99M-v1 | 99,94M | no disponible | 0,4786 | Apache-2.0 | Hugging Face |
| Axiomorph-Chronos2-99M-v2 | 99,94M | no disponible | 0,4768 | Apache-2.0 | Hugging Face |

El modelo se posiciona como la variante mas ligera de la familia con rendimiento cercano a las versiones de 119,48M: mejora al modelo original de Amazon en CRPS (0,4768 frente a 0,4854) y WQL medio (0,19868 frente a 0,20797) con un 16,35% menos de parametros. Frente a la v1 del mismo autor, mejora CRPS, WQL medio y WQL mediano, aunque empeora ligeramente el MASE (0,6953 frente a 0,6931) y reduce la tasa de victorias frente al modelo original (55/97 frente a 67/97 en WQL).

## Limitaciones y advertencias

- Sesgos conocidos: no se han documentado sesgos especificos en la informacion proporcionada; al ser un modelo numerico de series temporales, el riesgo de sesgo depende de la distribucion de los datos de entrenamiento de GiftEvalPretrain.
- Riesgo de alucinacion: en el contexto de forecasting, el riesgo se traduce en predicciones mal calibradas o extrapolaciones poco fiables fuera de la distribucion de entrenamiento; el autor reporta estabilidad verificada en casos limite, pero no se ofrecen garantias formales.
- Limitaciones de contexto o idioma: la longitud de contexto no esta disponible; el modelo no procesa lenguaje natural, por lo que el soporte multilingue no aplica.
- Restricciones de licencia: Apache-2.0 permite uso comercial, modificacion y redistribucion con atribucion; se debe conservar el aviso de licencia y el reconocimiento a Amazon Science y Salesforce AI Research.
- Caveats para produccion: el modelo tiene 0 descargas y 0 likes en el momento de la ficha, lo que indica una adopcion practicamente nula y ausencia de validacion externa independiente; las metricas reportadas son autoinformadas por el autor y el repositorio de benchmarks asociado debe verificarse antes de confiar en ellas. La fecha de creacion (2026-12-15) y la naturaleza del ajuste fino sobre un modelo base reciente aconsejan una evaluacion propia en el dominio de aplicacion antes de desplegarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/axiomorph-research/Axiomorph-Chronos2-99M-v2
- Modelo base intermedio: https://huggingface.co/axiomorph-research/Axiomorph-Chronos2-v2
- Modelo base original: https://huggingface.co/amazon/chronos-2
- Benchmark Hub (repositorio GitHub): https://github.com/axiomorph-research/benchmarks/tree/main/time-series
- Dataset de evaluacion: https://huggingface.co/datasets/Salesforce/GiftEval
- Dataset de preentrenamiento: https://huggingface.co/datasets/Salesforce/GiftEvalPretrain
- Contacto de evaluacion: evals@axiomorph-research.org
