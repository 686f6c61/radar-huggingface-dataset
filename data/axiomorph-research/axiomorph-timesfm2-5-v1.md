# axiomorph-research/Axiomorph-TimesFM2.5-v1

## Resumen

Axiomorph-TimesFM2.5-v1 es un ajuste fino (fine-tuning) del modelo de series temporales TimesFM 2.5 de 200 millones de parámetros publicado por Google Research. Lo desarrolla axiomorph-research y se distribuye como un checkpoint "drop-in": mantiene exactamente la misma arquitectura, el mismo número de parámetros (231.289.280) y el mismo formato `safetensors`, de modo que puede cargarse con la librería oficial `timesfm` sin `trust_remote_code` ni cambios en el código de inferencia.

El modelo resuelve el problema de la predicción probabilística de series temporales (forecasting con cuantiles) y se ha entrenado exclusivamente sobre un subconjunto del corpus no contaminante `Salesforce/GiftEvalPretrain`, con el objetivo declarado de mejorar el rendimiento del modelo base en el benchmark estandarizado GIFT-Eval (97 configuraciones, 7 dominios, 10 frecuencias y horizontes corto, medio y largo).

Su relevancia radica en la verificabilidad: al ser un checkpoint idéntico en arquitectura al original y estar evaluado con el harness oficial de Google y Salesforce, cualquier tercero puede reproducir el ledger completo de 97 configuraciones. Las ganancias son, sin embargo, modestas: -0,40 % en CRPS normalizado y -0,10 % en MASE normalizado frente al modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | TimesFM 2.5 (transformer decoder-only para series temporales, según el modelo base) |
| Parámetros totales | 231.289.280 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 15.360 (max_context configurado en la evaluación oficial) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no aplica (modelo numérico de series temporales; no procesa texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda íntegramente la arquitectura de `google/timesfm-2.5-200m-pytorch`: un transformer de 200 millones de parámetros diseñado para forecasting de series temporales, con soporte de cabeza de cuantiles continua (`use_continuous_quantile_head=True`), normalización de entradas (`normalize_inputs=True`), invarianza a la inversión de signo (`force_flip_invariance=True`), inferencia de positividad (`infer_is_positive=True`) y corrección de cruce de cuantiles (`fix_quantile_crossing=True`). El horizonte máximo configurado es de 1.024 pasos.

El ajuste fino se realizó sobre un subconjunto del corpus `Salesforce/GiftEvalPretrain`, que el autor declara con 0 % de solapamiento con los 23 conjuntos de test de `Salesforce/GiftEval` (`testdata_leakage: "No"`). No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del subconjunto, ni si se emplearon técnicas de RLHF o DPO (no aplicables en un modelo numérico de forecasting). El checkpoint es único y global: se evaluó de forma idéntica en las 97 configuraciones, sin ajuste por dominio ni por frecuencia.

## Capacidades

- Predicción probabilística de series temporales mediante cuantiles (CRPS/WQL como métricas de evaluación).
- Forecasting puntual con MASE como métrica de error.
- Horizontes cortos, medios y largos (hasta 1.024 pasos configurados).
- Soporte de contexto largo: hasta 15.360 pasos de historia.
- Evaluación en 7 dominios: Econ/Fin, Energy, Healthcare, Nature, Sales, Transport y Web/CloudOps.
- Evaluación en 10 frecuencias distintas.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo numérico, no de lenguaje.
- No dispone de modo de visión, audio ni thinking mode.

## Casos de uso

- Predicción de demanda energética: el modelo puede generar pronósticos probabilísticos de consumo eléctrico a horizontes cortos y medios (hasta 1.024 pasos) usando ventanas de contexto de hasta 15.360 observaciones, adecuado para el dominio Energy (32 configuraciones evaluadas, 18 victorias frente al modelo base).
- Forecasting financiero y económico: en el dominio Econ/Fin el modelo gana 6 de 6 configuraciones con una mejora geométrica de -2,03 % en CRPS, por lo que es adecuado para predicción de series macroeconómicas y financieras con cuantiles de incertidumbre.
- Monitorización de infraestructura cloud: en Web/CloudOps (20 configuraciones, 11 victorias) el modelo sirve para predecir métricas de latencia, tráfico o uso de recursos y detectar anomalías mediante bandas de cuantiles.
- Planificación de transporte y logística: en el dominio Transport (15 configuraciones, 13 victorias, -0,25 % CRPS) el modelo es útil para predecir flujos de pasajeros o volúmenes de envíos.
- Pronóstico sanitario: en Healthcare (5 configuraciones, 3 victorias, -2,72 % CRPS) puede emplearse para series de ocupación hospitalaria o incidencia, aunque el número de configuraciones evaluadas es reducido.
- Predicción de ventas: en Sales (4 configuraciones, 2 victorias) el modelo puede integrarse en pipelines de previsión de demanda comercial con intervalos de confianza derivados de la cabeza de cuantiles.
- Evaluación reproducible de modelos de forecasting: al ser un checkpoint drop-in con ledger público de 97 configuraciones, sirve como referencia para comparar experimentos propios con el harness oficial `gift-eval`.

## Benchmarks y rendimiento

Resultados agregados sobre las 97 configuraciones oficiales de GIFT-Eval:

| Métrica | google/timesfm-2.5-200m-pytorch | Axiomorph-TimesFM2.5-v1 | Delta |
|---|---:|---:|---:|
| CRPS / WQL normalizado vs. Seasonal_Naive (↓) | 0,4903 | 0,4883 | -0,40 % |
| MASE[0,5] normalizado vs. Seasonal_Naive (↓) | 0,7050 | 0,7043 | -0,10 % |
| WQL / CRPS medio (↓) | 0,21043 | 0,20951 | -0,44 % |
| WQL / CRPS mediano (↓) | 0,11247 | 0,11167 | -0,71 % |
| MSIS medio (↓) | 22,253 | 21,406 | -3,81 % |
| Tasa de victorias (97 splits) | — | 59/97 CRPS · 73/97 MASE | — |

Desglose por dominio:

| Dominio | Configs | CRPS W/L | Delta CRPS geom. | Delta MASE geom. |
|---|---:|---|---:|---:|
| Econ/Fin | 6 | 6W / 0L | -2,03 % | -0,06 % |
| Energy | 32 | 18W / 14L | -0,07 % | -0,18 % |
| Healthcare | 5 | 3W / 2L | -2,72 % | +0,02 % |
| Nature | 15 | 6W / 9L | +0,02 % | -0,08 % |
| Sales | 4 | 2W / 2L | -0,25 % | -0,14 % |
| Transport | 15 | 13W / 2L | -0,25 % | -0,22 % |
| Web/CloudOps | 20 | 11W / 9L | -0,32 % | +0,07 % |

Desglose por horizonte:

| Término | Configs | CRPS W/L | Delta CRPS geom. | Delta MASE geom. |
|---|---:|---|---:|---:|
| short | 55 | 37W / 18L | -0,65 % | -0,04 % |
| medium | 21 | 11W / 10L | +0,02 % | -0,18 % |
| long | 21 | 11W / 10L | -0,17 % | -0,15 % |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 231 millones de parámetros en `safetensors` el checkpoint ocupa del orden de 0,9 GB en el repositorio, por lo que la inferencia en fp32 rondaría ~1 GB de pesos más activaciones y buffers de contexto.
- GPU recomendadas: no disponibles explícitamente; por tamaño, cualquier GPU con al menos ~2-4 GB de VRAM podría ejecutar el modelo, incluidas RTX 3060, RTX 4090, A100 o H100.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU consumer moderna con 4 GB o más de VRAM, aunque el dato no está confirmado en la documentación.
- Opciones de despliegue: librería oficial `timesfm` (con `TimesFM_2p5_200M_torch.from_pretrained`), sin necesidad de `trust_remote_code`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de modelo.
- Latencia y throughput: no disponibles; el autor declara 0,0 % de sobrecoste de latencia frente al modelo base.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento GIFT-Eval (CRPS norm.) | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| Axiomorph-TimesFM2.5-v1 | 231.289.280 | 15.360 | 0,4883 | Apache-2.0 | Hugging Face |
| google/timesfm-2.5-200m-pytorch | ~200M (231.289.280 en el checkpoint) | 15.360 | 0,4903 | Apache-2.0 | Hugging Face |
| Otros modelos de forecasting | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación directa disponible en la información es frente al modelo base de Google, del que deriva. No se proporcionan datos de otros modelos de forecasting como Chronos, Moirai o Lag-Llama.

## Limitaciones y advertencias

- Las mejoras frente al modelo base son pequeñas (-0,40 % en CRPS normalizado y -0,10 % en MASE normalizado); en varios dominios el modelo pierde frente al original (Nature 6W/9L, Web/CloudOps 11W/9L, Energy 18W/14L).
- En el horizonte medio el delta de CRPS geométrico es ligeramente negativo para el modelo (+0,02 %), y en Healthcare y Web/CloudOps el delta de MASE geométrico también es positivo (+0,02 % y +0,07 %).
- El modelo es numérico y no procesa texto, por lo que no tiene capacidades multilingües ni de razonamiento simbólico.
- No se documentan sesgos específicos ni riesgos de alucinación en el sentido de modelos de lenguaje; el riesgo principal es la extrapolación incorrecta en series con regímenes no vistos durante el ajuste.
- La licencia Apache-2.0 permite uso comercial, pero el modelo deriva de `google/timesfm-2.5-200m-pytorch` y hereda sus condiciones.
- El autor declara ausencia de contaminación con los datos de test de GIFT-Eval, pero no se detalla la composición exacta del subconjunto de entrenamiento ni el número de tokens.
- El número de descargas (39) y de likes (0) es muy bajo, lo que indica un modelo reciente y poco validado por la comunidad.
- No se especifican requisitos de hardware ni latencias medidas, más allá de la afirmación de 0,0 % de sobrecoste frente al modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/axiomorph-research/Axiomorph-TimesFM2.5-v1
- Modelo base: https://huggingface.co/google/timesfm-2.5-200m-pytorch
- Dataset de evaluación: https://huggingface.co/datasets/Salesforce/GiftEval
- Dataset de preentrenamiento: https://huggingface.co/datasets/Salesforce/GiftEvalPretrain
- Repositorio de benchmarks: https://github.com/axiomorph-research/benchmarks
- Ledger de resultados: https://github.com/axiomorph-research/benchmarks/tree/main/time-series
- Contacto: evals@axiomorph-research.org
