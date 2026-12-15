# axiomorph-research/Axiomorph-Chronos2-v2

## Resumen

Axiomorph-Chronos2-v2 es un ajuste fino (fine-tune) de amazon/chronos-2, el modelo fundacional de prediccion de series temporales de Amazon Science, publicado por axiomorph-research bajo licencia Apache-2.0. El modelo conserva exactamente la arquitectura y el numero de parametros del original (119,5 millones) y se distribuye como checkpoint safetensors compatible con `Chronos2Model`, por lo que funciona como reemplazo directo sin cambios arquitectonicos ni necesidad de `trust_remote_code`.

El objetivo del ajuste es mejorar la calibracion probabilistica de las predicciones (cuantiles) y reducir el numero de cruces entre cuantiles en casos extremos de produccion, manteniendo el rendimiento general en el benchmark GIFT-Eval (97 configuraciones, 7 dominios, 10 frecuencias y horizontes cortos, medios y largos). Segun la model card, el modelo se entreno exclusivamente con un subconjunto de `Salesforce/GiftEvalPretrain` y series sinteticas, sin solapamiento con los 23 conjuntos de test de GIFT-Eval.

Es relevante ahora porque propone una mejora de robustez y calibracion sin coste adicional de inferencia (0,0 % de sobrecarga) y sin cambios en la interfaz de uso, lo que facilita su adopcion en pipelines de forecasting probabilistico ya existentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | T5 (encoder-decoder transformer), segun tag `t5` y `Chronos2Model` |
| Parametros totales | 119.477.664 (119,5 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible de forma explicita; la model card menciona contextos ultra-cortos (L=12) y rollouts largos (H=512) |
| Tipos de cuantizacion | No disponible (la evaluacion se realiza en `bfloat16`) |
| Idiomas soportados | No aplica / no disponible (modelo de series temporales, no de texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (tamano del repo: 0,5 GB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de amazon/chronos-2, un transformer de tipo T5 orientado a forecasting probabilistico de series temporales. No se introducen cambios arquitectonicos ni parametros adicionales respecto al modelo base: el checkpoint es un drop-in de `Chronos2Model` con `trust_remote_code=False`.

El ajuste se realizo sobre un subconjunto del corpus oficial `Salesforce/GiftEvalPretrain` (declarado sin fuga de datos respecto a los 23 datasets de test de GIFT-Eval) junto con series temporales sinteticas. La model card indica que se evalua un unico checkpoint fijo en las 97 configuraciones con `bfloat16` y `cross_learning=True`, sin ajuste por dataset. La innovacion principal declarada es el endurecimiento del ordenamiento nativo de cuantiles: reduce los cruces entre deciles en un conjunto de 13 escenarios extremos de 84 (v1) y 16 (modelo base) a 13, con una inversion maxima de 0,063 y cero inversiones externas `q10 > q90`. No se menciona uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Prediccion probabilistica de series temporales univariadas y multivariadas mediante cuantiles.
- Generacion de intervalos de prediccion calibrados (deciles) con ordenamiento monotono reforzado.
- Forecasting en horizontes cortos, medios y largos (hasta H=512 en rollouts).
- Manejo de contextos muy cortos (L=12) y de huecos contiguos de valores `NaN` superiores al 65 %.
- Equivariancia exacta de escala entre 1e-6 y 1e8 (error normalizado de mediana 0,00000).
- Robustez ante series constantes o planas en cero, cambios de impulso y escalones.
- Evaluacion multi-dominio: economia/finanzas, energia, salud, naturaleza, ventas, transporte y web/cloud ops.
- No soporta tool calling, agentes, vision, audio ni generacion de texto: es un modelo especializado en series temporales.

## Casos de uso

- Prediccion de demanda energetica: el modelo genera cuantiles de consumo electrico a horizontes cortos, medios y largos, adecuado para planificacion de red gracias a su buen rendimiento en el dominio Energy (21 victorias de 32 configuraciones, -2,03 % de CRPS geometrico).
- Gestion de inventario y ventas: forecasting probabilistico de ventas por tienda o producto, con intervalos calibrados para decisiones de reposicion; el dominio Sales obtiene 4 victorias de 4 configuraciones.
- Monitorizacion de infraestructura cloud: prediccion de metricas de CPU, latencia o trafico con el dominio Web/CloudOps, util para alertas proactivas y autoescalado.
- Series financieras y economicas: modelado de indicadores macro y variables de mercado en el dominio Econ/Fin (5 victorias de 6 configuraciones, -3,91 % de CRPS geometrico).
- Prediccion en salud: series de constantes vitales o demanda hospitalaria en el dominio Healthcare (4 victorias de 5 configuraciones, -3,63 % en MASE geometrico).
- Deteccion de anomalias en sensores industriales: la robustez ante huecos `NaN`, series planas y cambios de escala permite usar el modelo en telemetria real con datos faltantes.
- Integracion como drop-in en pipelines GIFT-Eval: se puede sustituir el modelo base en el notebook oficial de `SalesforceAIResearch/gift-eval` cambiando unicamente el identificador del checkpoint.

## Benchmarks y rendimiento

Resultados agregados en las 97 configuraciones oficiales de GIFT-Eval (bfloat16, `cross_learning=True`):

| Metrica | amazon/chronos-2 | Axiomorph-Chronos2-v2 | Delta |
|---|---:|---:|---:|
| CRPS / WQL normalizado vs. Seasonal_Naive (↓) | 0,4854 | 0,4766 | -1,82 % |
| MASE[0,5] normalizado vs. Seasonal_Naive (↓) | 0,6978 | 0,6930 | -0,69 % |
| WQL / CRPS medio (↓) | 0,20797 | 0,19961 | -4,02 % |
| WQL / CRPS mediano (↓) | 0,11154 | 0,10723 | -3,87 % |
| MSIS medio (↓) | 19,707 | 18,941 | -3,89 % |

Desglose por dominio (CRPS geometrico):

| Dominio | Configs | Victorias/Derrotas | Delta CRPS | Delta MASE |
|---|---:|---|---:|---:|
| Econ/Fin | 6 | 5W / 1L | -3,91 % | -1,32 % |
| Energy | 32 | 21W / 11L | -2,03 % | -1,68 % |
| Healthcare | 5 | 4W / 1L | -3,87 % | -3,63 % |
| Nature | 15 | 7W / 8L | -1,09 % | -1,09 % |
| Sales | 4 | 4W / 0L | -1,14 % | -0,34 % |
| Transport | 15 | 6W / 9L | +0,49 % | +0,44 % |
| Web/CloudOps | 20 | 8W / 12L | -2,75 % | +1,25 % |

Desglose por horizonte (CRPS geometrico):

| Horizonte | Configs | Victorias/Derrotas | Delta CRPS | Delta MASE |
|---|---:|---|---:|---:|
| short | 55 | 33W / 22L | -1,48 % | -0,76 % |
| medium | 21 | 12W / 9L | -2,37 % | -0,51 % |
| long | 21 | 10W / 11L | -2,17 % | -0,68 % |

Prueba de estres de monotonicidad (13 escenarios extremos, bfloat16): 13 cruces en v2 frente a 84 en v1 y 16 en el modelo base; inversion maxima de 0,063 frente a 1,684 y 0,557 respectivamente.

## Requisitos de hardware

- VRAM estimada: aproximadamente 0,24 GB en bfloat16 solo para pesos (119,5 M parametros); con overhead de activaciones y contexto, el consumo real sera de alrededor de 1-2 GB.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente; funciona en A100, H100, RTX 4090, RTX 3090 y GPUs consumer de gama media.
- Cabe en GPU consumer: si, incluidas GPUs de gama baja y portatiles con 4 GB o mas.
- Opciones de despliegue: libreria `chronos-forecasting` (`BaseChronosPipeline.from_pretrained`), con `device_map="cuda"` y `dtype=torch.bfloat16`; tambien es posible ejecutarlo en CPU.
- Latencia y throughput: no disponibles en la informacion proporcionada; la model card indica 0,0 % de sobrecarga de latencia respecto al modelo base.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GIFT-Eval CRPS norm. | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| Axiomorph-Chronos2-v2 | 119,5 M | No disponible (L=12 a H=512) | 0,4766 | Apache-2.0 | Hugging Face |
| amazon/chronos-2 | 119,5 M | No disponible | 0,4854 | Apache-2.0 | Hugging Face |
| Axiomorph-Chronos2-v1 | 119,5 M | No disponible | No disponible | Apache-2.0 (derivada) | No disponible en la informacion |

No se dispone de datos de otros modelos comparables (como Chronos-Bolt o TimesFM) en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo especializado en series temporales: no genera texto, codigo ni soporta tool calling, agentes o vision.
- El rendimiento empeora ligeramente respecto al modelo base en el dominio Transport (+0,49 % CRPS) y en MASE de Web/CloudOps (+1,25 %).
- La ganancia global es modesta (-1,82 % en CRPS normalizado); no es un salto cualitativo frente a amazon/chronos-2.
- La evaluacion se limita a GIFT-Eval y a un conjunto de 13 escenarios de estres; el comportamiento en dominios fuera de ese benchmark no esta documentado.
- Riesgo de alucinacion en sentido estadistico: los cuantiles pueden estar mal calibrados en regimenes no vistos, aunque se ha reducido el numero de cruces.
- Licencia Apache-2.0: permite uso comercial, pero se heredan las obligaciones de atribucion del modelo base amazon/chronos-2.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion externa de la comunidad.
- El modelo se publico en diciembre de 2026 y la documentacion disponible es unicamente la model card del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/axiomorph-research/Axiomorph-Chronos2-v2
- Modelo base: https://huggingface.co/amazon/chronos-2
- Dataset de evaluacion: https://huggingface.co/datasets/Salesforce/GiftEval
- Dataset de preentrenamiento: https://huggingface.co/datasets/Salesforce/GiftEvalPretrain
- Repositorio de benchmarks: https://github.com/axiomorph-research/benchmarks
- Contacto: evals@axiomorph-research.org
