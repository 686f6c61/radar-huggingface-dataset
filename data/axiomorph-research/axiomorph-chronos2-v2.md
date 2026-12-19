# axiomorph-research/Axiomorph-Chronos2-v2

## Resumen

Axiomorph-Chronos2-v2 es un modelo de prediccion probabilistica de series temporales desarrollado por Axiomorph Research, derivado mediante ajuste fino del modelo base amazon/chronos-2. Se distribuye como checkpoint safetensors de 119,5 millones de parametros compatible de forma directa con la clase Chronos2Model, sin requerir codigo remoto ni cambios arquitectonicos. Su proposito es ofrecer predicciones cuantilicas mas estables y con menor error que el modelo original en escenarios de produccion.

El modelo se evalua sobre el conjunto estandarizado GIFT-Eval de Salesforce, que cubre 97 configuraciones repartidas en 7 dominios, 10 frecuencias y horizontes de prediccion cortos, medios y largos. Frente al amazon/chronos-2 original, reduce el error WQL medio un 4,02 % y el CRPS normalizado oficial un 1,82 %, manteniendo el mismo numero de parametros y sin anadir latencia de inferencia.

Su relevancia actual radica en que aborda un problema practico poco tratado: el cruce de cuantiles (inversiones en las deciles predichas) que degrada la calidad de las predicciones probabilisticas en casos limite. La version v2 reduce estos cruces de 84 en v1 y 16 en el modelo original a 13 sobre una bateria de 13 escenarios de estres, con una inversion maxima de 0,063.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | T5 (transformer encoder-decoder), segun tag del Hub |
| Parametros totales | 119.477.664 (119,5 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (se mencionan contextos de hasta L=12 en pruebas de estres y rollouts H=512) |
| Tipos de cuantizacion | no disponible (evaluado en bfloat16) |
| Idiomas soportados | no disponible (modelo numerico de series temporales, no linguistico) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |
| Libreria | chronos-forecasting |
| Modelo base | amazon/chronos-2 |
| Dataset de entrenamiento | Salesforce/GiftEvalPretrain (subconjunto) + series sinteticas |
| Tamano del repositorio | 0,5 GB |

## Arquitectura y entrenamiento

Axiomorph-Chronos2-v2 hereda la arquitectura T5 del modelo amazon/chronos-2 y se distribuye como un checkpoint estandar de Chronos2Model con cero parametros adicionales y sin necesidad de trust_remote_code=True. No se introducen cambios estructurales: el ajuste es puramente de pesos, lo que garantiza compatibilidad directa con el pipeline oficial BaseChronosPipeline de la libreria chronos-forecasting.

El ajuste fino se realizo exclusivamente sobre un subconjunto del corpus no contaminante Salesforce/GiftEvalPretrain y sobre series temporales sinteticas, con un 0 % de solapamiento declarado con los 23 conjuntos de prueba de GIFT-Eval. La evaluacion emplea un unico checkpoint global fijo, en bfloat16, con cross_learning=True y sin ajuste por conjunto de datos. La innovacion principal de la version v2 es el endurecimiento del orden nativo de cuantiles: reduce las inversiones en las deciles en escenarios limite de produccion (lineas planas constantes o nulas, huecos contiguos con mas del 65 % de NaN, cambios de escala entre 1e-6 y 1e8, impulsos y desplazamientos escalonados) manteniendo equivarianza de escala exacta con error mediano normalizado de 0,00000.

## Capacidades

- Prediccion probabilistica de series temporales univariadas y multivariadas historicas mediante cuantiles (deciles).
- Generacion de predicciones en horizontes cortos, medios y largos (hasta H=512 en rollouts).
- Evaluacion estandarizada sobre los 7 dominios de GIFT-Eval: economico/financiero, energia, salud, naturaleza, ventas, transporte y web/cloud ops.
- Funcionamiento con contextos muy cortos (L=12) y con huecos contiguos de valores faltantes superiores al 65 % de NaN.
- Equivarianza de escala exacta en rangos de 1e-6 a 1e8.
- Robustez ante series constantes o nulas sin producir salidas no finitas.
- Compatibilidad directa con el cuaderno oficial de Chronos-2 en SalesforceAIResearch/gift-eval.
- No soporta tool calling, agentes, vision, audio ni capacidades linguisticas: es un modelo numerico de forecasting.

## Casos de uso

- Prediccion de demanda energetica: el modelo puede generar distribuciones cuantilicas de consumo horario o diario en los dominios Energy (32 configuraciones evaluadas, 21 victorias frente al base), util para planificacion de capacidad y gestion de picos con incertidumbre cuantificada.
- Prevision financiera y economica: en el dominio Econ/Fin obtiene 5 victorias y 1 derrota frente al modelo original, con una mejora geometrica de CRPS del 3,91 %, adecuado para escenarios de riesgo que requieren intervalos de prediccion fiables.
- Monitorizacion de infraestructura cloud: en Web/CloudOps, con 20 configuraciones, mejora el CRPS geometrico un 2,75 %, lo que permite anticipar saturaciones de recursos o anomalias de trafico con bandas de confianza.
- Series clinicas y sanitarias: en Healthcare logra 4 victorias y 1 derrota con mejora de CRPS del 3,87 % y de MASE del 3,63 %, aplicable a seguimiento de constantes o demanda hospitalaria.
- Planificacion de ventas y retail: en el dominio Sales gana en las 4 configuraciones evaluadas, util para prevision de inventario y promociones con horizontes cortos y medios.
- Produccion con datos imperfectos: su tolerancia a huecos de mas del 65 % de NaN y a cambios de escala extremos lo hace apto para pipelines reales con sensores intermitentes o unidades heterogeneas.
- Evaluacion reproducible en CI: al ser un reemplazo directo en el cuaderno oficial de GIFT-Eval sin codigo remoto ni latencia adicional, puede integrarse en pipelines de validacion continua de modelos de forecasting.

## Benchmarks y rendimiento

Resultados agregados sobre las 97 configuraciones oficiales de GIFT-Eval (bfloat16, cross_learning=True):

| Metrica | amazon/chronos-2 | Axiomorph-Chronos2-v2 | Delta |
|---|---:|---:|---:|
| CRPS / WQL normalizado oficial vs Seasonal_Naive (menor es mejor) | 0,4854 | 0,4766 | -1,82 % |
| MASE[0.5] normalizado oficial vs Seasonal_Naive | 0,6978 | 0,6930 | -0,69 % |
| WQL / CRPS medio | 0,20797 | 0,19961 | -4,02 % |
| WQL / CRPS mediano | 0,11154 | 0,10723 | -3,87 % |
| MSIS medio | 19,707 | 18,941 | -3,89 % |
| Tasa de victoria por configuracion | — | 55/97 CRPS, 55/97 MASE, 49/97 MSIS | — |

Desglose por dominio:

| Dominio | Configuraciones | CRPS W/L | Delta CRPS geometrico | Delta MASE geometrico |
|---|---:|---|---:|---:|
| Econ/Fin | 6 | 5W / 1L | -3,91 % | -1,32 % |
| Energy | 32 | 21W / 11L | -2,03 % | -1,68 % |
| Healthcare | 5 | 4W / 1L | -3,87 % | -3,63 % |
| Nature | 15 | 7W / 8L | -1,09 % | -1,09 % |
| Sales | 4 | 4W / 0L | -1,14 % | -0,34 % |
| Transport | 15 | 6W / 9L | +0,49 % | +0,44 % |
| Web/CloudOps | 20 | 8W / 12L | -2,75 % | +1,25 % |

Desglose por horizonte:

| Horizonte | Configuraciones | CRPS W/L | Delta CRPS geometrico | Delta MASE geometrico |
|---|---:|---|---:|---:|
| short | 55 | 33W / 22L | -1,48 % | -0,76 % |
| medium | 21 | 12W / 9L | -2,37 % | -0,51 % |
| long | 21 | 10W / 11L | -2,17 % | -0,68 % |

Pruebas de estres de monotonicidad de cuantiles (13 escenarios limite, bfloat16):

| Modelo | Cruces de deciles | Inversion maxima | Inversiones q10 > q90 |
|---|---:|---:|---:|
| Axiomorph-Chronos2-v1 | 84 | 1,684 | no disponible |
| amazon/chronos-2 | 16 | 0,557 | no disponible |
| Axiomorph-Chronos2-v2 | 13 (0 en 12/13 escenarios) | 0,063 | 0 |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en bfloat16 con 119,5 M de parametros; el repositorio completo ocupa 0,5 GB.
- GPU recomendadas: cualquier GPU con soporte bfloat16 (A100, H100, L40S, RTX 4090, RTX 3090). El modelo cabe con holgura en GPU de consumo.
- Cabe en GPU consumer: si, practicamente en cualquier GPU moderna con al menos 2 GB de VRAM.
- Opciones de despliegue: libreria chronos-forecasting (BaseChronosPipeline), con device_map="cuda" y dtype=torch.bfloat16. No se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponible; el autor declara 0,0 % de sobrecoste de latencia respecto al modelo base.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | CRPS normalizado GIFT-Eval | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| amazon/chronos-2 | 119,5 M (mismo checkpoint base) | no disponible | 0,4854 | Apache-2.0 | Hugging Face |
| Axiomorph-Chronos2-v2 | 119,5 M | no disponible | 0,4766 | Apache-2.0 | Hugging Face |
| Axiomorph-TiRex2-v1 | no disponible | no disponible | no disponible | no disponible | Hugging Face (citado en la model card) |

La comparativa se limita al modelo base y a la variante TiRex2 del mismo autor; no hay datos publicados en la informacion disponible sobre otros modelos de forecasting comparables como Chronos-Bolt o TimesFM.

## Limitaciones y advertencias

- El modelo esta optimizado para forecasting univariado y multivariado historico; para flujos que dependen de covariables externas conocidas en el futuro (promociones programadas, picos festivos, previsiones meteorologicas exogenas) el autor recomienda usar amazon/chronos-2 o Axiomorph-TiRex2-v1.
- En el dominio Transport el rendimiento empeora ligeramente frente al modelo base (+0,49 % en CRPS geometrico, 6 victorias y 9 derrotas), y en Web/CloudOps el MASE geometrico empeora un 1,25 %.
- En Nature el balance es casi plano (7 victorias y 8 derrotas) con mejora de solo el 1,09 %.
- El modelo no procesa texto ni idiomas: las etiquetas de idioma no aplican y no debe esperarse soporte linguistico.
- Riesgo de alucinacion en sentido clasico no aplica, pero si existe riesgo de predicciones poco calibradas en regimenes no representados en el corpus de ajuste (Salesforce/GiftEvalPretrain y series sinteticas).
- Aunque la licencia es Apache-2.0 y permite uso comercial, el modelo deriva de amazon/chronos-2, por lo que conviene conservar las atribuciones y avisos de licencia originales.
- El numero de descargas (56) y de likes (0) es muy bajo; el modelo es reciente (creado el 15 de diciembre de 2026) y carece de validacion independiente por parte de la comunidad.
- No se dispone de informacion sobre cuantizaciones alternativas, longitud maxima de contexto oficial ni latencias medidas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/axiomorph-research/Axiomorph-Chronos2-v2
- Modelo base amazon/chronos-2: https://huggingface.co/amazon/chronos-2
- Variante Axiomorph-TiRex2-v1: https://huggingface.co/axiomorph-research/Axiomorph-TiRex2-v1
- Benchmark Hub: https://github.com/axiomorph-research/benchmarks
- Dataset GIFT-Eval: https://huggingface.co/datasets/Salesforce/GiftEval
- Dataset GiftEvalPretrain: https://huggingface.co/datasets/Salesforce/GiftEvalPretrain
- Contacto de evaluacion: evals@axiomorph-research.org
