# axiomorph-research/Axiomorph-Chronos2-99M-v1

## Resumen

Axiomorph-Chronos2-99M-v1 es un modelo de prediccion de series temporales probabilisticas desarrollado por Axiomorph Research, derivado mediante ajuste fino de `amazon/chronos-2` y de la variante intermedia `axiomorph-research/Axiomorph-Chronos2-v1`. Con 99.937.824 parametros (un 16,35 % menos que los 119,5 M del Chronos-2 original), el modelo se presenta como un reemplazo directo ("drop-in") de la clase `Chronos2Model` de la libreria `chronos-forecasting`, cargable con `trust_remote_code=False` y sin kernels personalizados.

El modelo aborda la prevision probabilistica de series temporales (no generacion de texto): produce distribuciones predictivas cuantilicas evaluadas con metricas como CRPS normalizado, MASE, WQL y MSIS sobre el conjunto estandarizado GIFT-Eval de Salesforce, compuesto por 97 configuraciones oficiales. Su relevancia radica en que reduce el coste computacional y de memoria por debajo de los 100 M de parametros manteniendo, e incluso mejorando ligeramente, las metricas del modelo base de Amazon (CRPS normalizado 0,4786 frente a 0,4854; MSIS medio 18,599 frente a 19,707).

La arquitectura declarada en los metadatos del Hub es `t5` (encoder-decoder transformer), con pesos en formato `safetensors`, licencia Apache-2.0 y un tamano de repositorio de 0,4 GB. No se proporcionan datos sobre longitud de contexto, idiomas ni tipos de cuantizacion en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | T5 (encoder-decoder transformer), clase `Chronos2Model` de `chronos-forecasting` |
| Parametros totales | 99.937.824 (99,94 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en `safetensors`; la model card usa `bfloat16` en el ejemplo de carga) |
| Idiomas soportados | No disponible (modelo de series temporales, no de lenguaje natural) |
| Licencia | Apache-2.0 |
| Formato de pesos | `safetensors` (`config.json` + `model.safetensors`, `trust_remote_code=False`) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de `amazon/chronos-2` (y de la variante intermedia `Axiomorph-Chronos2-v1`) con arquitectura T5 encoder-decoder, orientada a la prevision probabilistica de series temporales. La carga se realiza mediante `BaseChronosPipeline.from_pretrained(...)` de la libreria `chronos-forecasting`, en `bfloat16` y con la opcion `cross_learning=True` verificada en la model card. No se emplean kernels personalizados ni codigo remoto.

El entrenamiento y la calibracion se realizaron exclusivamente con el corpus `Salesforce/GiftEvalPretrain`, disenado por Salesforce AI Research para no solaparse con los 23 conjuntos de test de `Salesforce/GiftEval` (la model card declara `testdata_leakage: "No"` y un 0 % de solapamiento). No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si se aplicaron tecnicas de RLHF o DPO (poco habituales en modelos de forecasting). La innovacion principal es la reduccion de parametros en un 16,35 % respecto al Chronos-2 original manteniendo el rendimiento en las 97 configuraciones oficiales de GIFT-Eval.

## Capacidades

- Prevision probabilistica de series temporales univariadas y multivariadas (segun la arquitectura Chronos-2 heredada).
- Generacion de intervalos de prediccion cuantilicos evaluables con CRPS, WQL y MSIS.
- Aprendizaje cruzado entre series (`cross_learning=True`) para mejorar la calibracion en predicciones conjuntas.
- Integracion directa con la libreria `chronos-forecasting` mediante `BaseChronosPipeline`.
- Compatibilidad con el ecosistema Hugging Face (`config.json` + `model.safetensors`) sin codigo remoto.
- No dispone de capacidades de generacion de texto, codigo, vision, audio, tool calling ni agentes; es un modelo especializado exclusivamente en forecasting.

## Casos de uso

- Prediccion de demanda en retail y cadena de suministro: el modelo puede generar distribuciones de demanda futura por SKU y tienda, permitiendo calcular niveles de servicio y stocks de seguridad a partir de cuantiles, gracias a su evaluacion especifica en las tareas de GIFT-Eval orientadas a negocio.
- Planificacion de capacidad en infraestructura cloud: prevision de metricas de uso de CPU, memoria o red con intervalos de confianza para dimensionar recursos y disparar autoescalado; el bajo coste de 99,94 M de parametros permite ejecutarlo junto a los servicios monitorizados.
- Gestion energetica y prevision de carga electrica: estimacion de curvas de consumo horarias con incertidumbre cuantificada, util para programar generacion renovable y compras en mercados mayoristas.
- Monitorizacion de series financieras y de riesgo: generacion de escenarios probabilisticos de variables como volumen de transacciones o indicadores operativos, usando CRPS y WQL como metricas de validacion en backtesting.
- Mantenimiento predictivo industrial: prevision de lecturas de sensores (vibracion, temperatura, presion) con bandas de prediccion que permitan detectar desviaciones anomales antes de un fallo.
- Evaluacion comparativa de modelos de forecasting: al ser un reemplazo directo de `Chronos2Model` y estar evaluado en las 97 configuraciones oficiales de GIFT-Eval, sirve como baseline ligero en pipelines de investigacion y benchmarking de series temporales.

## Benchmarks y rendimiento

Resultados oficiales en las 97 configuraciones de `Salesforce/GiftEval` (valores menores son mejores):

| Modelo | Parametros | Norm CRPS (↓) | Norm MASE (↓) | WQL medio (↓) | WQL mediano (↓) | MSIS medio (↓) | Win-rate vs. Chronos-2 |
|---|---|---|---|---|---|---|---|
| Stock `amazon/chronos-2` | 119,48 M | 0,4854 | 0,6978 | 0,20797 | 0,11154 | 19,707 | — |
| `Axiomorph-Chronos2-v1` | 119,48 M | 0,4761 | 0,6923 | 0,20129 | 0,10931 | 18,781 | 72/97 WQL · 66/97 MASE |
| **`Axiomorph-Chronos2-99M-v1`** | **99,94 M** | **0,4786** (-1,40 %) | **0,6931** (-0,67 %) | **0,20430** | **0,11003** | **18,599** (-5,62 %) | **67/97 WQL · 64/97 MASE** |

El modelo compacto mejora al Chronos-2 original en CRPS normalizado, MASE, WQL medio y MSIS medio, y gana en 67 de las 97 configuraciones en WQL y en 64 de 97 en MASE. Queda ligeramente por detras de la variante de 119,48 M de Axiomorph en CRPS, MASE y WQL, pero mejora el MSIS medio (18,599 frente a 18,781).

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,2 GB en `bfloat16` para los pesos (99,94 M de parametros), mas el overhead de activaciones y batching; el repositorio completo ocupa 0,4 GB.
- GPU recomendadas: cualquier GPU con soporte `bfloat16` (Ampere o posterior), como A100, H100, L4, A10G o RTX 3090/4090; tambien es viable en CPU para cargas por lotes pequenas.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna con 4 GB o mas de VRAM, e incluso en GPUs integradas para inferencia de baja latencia.
- Opciones de despliegue: `chronos-forecasting` (`BaseChronosPipeline.from_pretrained`), ecosistema Hugging Face `transformers`/`safetensors`; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (orientados a modelos de lenguaje).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (Norm CRPS en GIFT-Eval) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `amazon/chronos-2` | 119,48 M | No disponible | 0,4854 | Apache-2.0 | Hugging Face |
| `Axiomorph-Chronos2-v1` | 119,48 M | No disponible | 0,4761 | Apache-2.0 | Hugging Face |
| `Axiomorph-Chronos2-99M-v1` | 99,94 M | No disponible | 0,4786 | Apache-2.0 | Hugging Face |

Los tres modelos comparten arquitectura Chronos-2 y licencia Apache-2.0. La variante 99M reduce parametros y tamano de repositorio (0,4 GB) a costa de una perdida minima de precision frente a la variante de 119,48 M de Axiomorph, manteniendo ventaja sobre el Chronos-2 original. No se dispone de datos de otros modelos de forecasting comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo especializado en series temporales: no genera texto ni codigo y no debe usarse para tareas de lenguaje natural.
- No se documentan sesgos especificos, pero al derivar de `amazon/chronos-2` hereda las limitaciones del modelo base en dominios no representados en `GiftEvalPretrain`.
- Riesgo de predicciones poco fiables en series con regimenes no vistos, cambios estructurales o datos atipicos; los intervalos cuantilicos pueden estar mal calibrados fuera de la distribucion de entrenamiento.
- No se proporciona longitud de contexto ni numero maximo de pasos de prediccion; conviene validar empiricamente el horizonte maximo util.
- La model card declara ausencia de contaminacion con los test de GIFT-Eval, pero no se aportan detalles sobre el proceso de calibracion ni sobre posibles sesgos de seleccion en las 97 configuraciones.
- Licencia Apache-2.0: permite uso comercial con atribucion y sin restricciones copyleft, pero se recomienda revisar las obligaciones de la licencia del modelo base `amazon/chronos-2`.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta y fue creado en diciembre de 2026; se recomienda validacion independiente antes de usarlo en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/axiomorph-research/Axiomorph-Chronos2-99M-v1
- Modelo base intermedio: https://huggingface.co/axiomorph-research/Axiomorph-Chronos2-v1
- Modelo base original: https://huggingface.co/amazon/chronos-2
- Benchmark Hub (GitHub): https://github.com/axiomorph-research/benchmarks/tree/main/time-series
- Dataset GIFT-Eval: https://huggingface.co/datasets/Salesforce/GiftEval
- Dataset GIFT-Eval Pretrain: https://huggingface.co/datasets/Salesforce/GiftEvalPretrain
- Contacto de evaluacion: evals@axiomorph-research.org
