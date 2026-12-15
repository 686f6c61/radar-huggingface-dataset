# axiomorph-research/Axiomorph-TiRex2-v1

## Resumen

Axiomorph-TiRex2-v1 es un modelo de series temporales para predicción probabilística, publicado por axiomorph-research como un ajuste fino (fine-tune) del modelo base NX-AI/TiRex-2-gifteval-pretrain. Con 82,5 millones de parámetros, se distribuye como un checkpoint safetensors de tipo "drop-in" sobre la arquitectura TiRex-2 (basada en xLSTM), sin modificaciones arquitectónicas ni código remoto adicional (trust_remote_code=False).

El modelo está entrenado exclusivamente sobre un subconjunto del corpus Salesforce/GiftEvalPretrain, sin solapamiento con los 23 conjuntos de test de Salesforce/GiftEval, y se evalúa bajo el protocolo univariante oficial de GIFT-Eval en 97 configuraciones que cubren 7 dominios, 10 frecuencias y horizontes cortos, medios y largos. Su relevancia radica en que ofrece una mejora marginal pero verificable sobre el modelo base en métricas agregadas (CRPS/WQL normalizado y MASE[0.5]) manteniendo compatibilidad total con el pipeline de evaluación de NX-AI.

La propuesta es, por tanto, un checkpoint especializado en forecasting probabilístico de series temporales, con licencia Apache-2.0 y pensado para sustituir directamente al modelo base en scripts de evaluación y despliegue existentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TiRex-2 (xLSTM), sin modificaciones respecto al modelo base |
| Parametros totales | 82.510.960 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF ni cuantizadas) |
| Idiomas soportados | no disponible (modelo de series temporales, no de texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (tamano del repo: 0,7 GB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura TiRex-2 del checkpoint NX-AI/TiRex-2-gifteval-pretrain, basada en xLSTM (extended LSTM), orientada a predicción probabilística de series temporales. No introduce cambios arquitectónicos: el número de parámetros es idéntico al del modelo base y el coste de inferencia es el mismo (0,0 % de sobrecarga según la model card).

El ajuste se realiza exclusivamente sobre un subconjunto del corpus Salesforce/GiftEvalPretrain, declarado como no contaminante (0 % de solapamiento con los 23 conjuntos de test de Salesforce/GiftEval). El autor reporta un único checkpoint global evaluado de forma idéntica en las 97 configuraciones del protocolo univariante oficial de GIFT-Eval (tirex2.load_model, eval_multivariate=False), con causalidad estricta. No se detallan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset, ni si se emplearon técnicas de RLHF/DPO (poco habituales en forecasting).

## Capacidades

- Predicción probabilística de series temporales (forecasting) en modalidad univariante.
- Evaluación bajo el protocolo oficial GIFT-Eval en 7 dominios: Econ/Fin, Energy, Healthcare, Nature, Sales, Transport y Web/CloudOps.
- Soporte de 10 frecuencias y horizontes de predicción cortos, medios y largos.
- Salida probabilística evaluable con métricas CRPS/WQL, MASE[0.5] y MSIS.
- Compatibilidad directa con la librería tirex-2 y con el script oficial de evaluación de NX-AI (modo univariante).
- Carga con trust_remote_code=False, sin necesidad de código remoto.
- No se documentan capacidades de generación de texto, código, visión, audio, tool calling ni agentes.

## Casos de uso

- Predicción de demanda energética: el modelo puede generar distribuciones predictivas para series de consumo eléctrico en las 32 configuraciones del dominio Energy de GIFT-Eval, donde el ajuste reporta 17 victorias y 15 derrotas frente al modelo base.
- Forecasting financiero y económico: en el dominio Econ/Fin (6 configuraciones) el modelo mejora el CRPS geométrico un 2,72 % y el MASE un 1,67 % respecto al checkpoint original, lo que lo hace adecuado para series de precios o indicadores macro con horizontes cortos y medios.
- Monitorización sanitaria de series temporales: en Healthcare (5 configuraciones) se observa la mayor mejora relativa en CRPS (-3,59 %) y MASE (-1,96 %), útil para series de constantes vitales o indicadores agregados.
- Operaciones web y cloud: en Web/CloudOps (20 configuraciones) el modelo gana en 11 y pierde en 9, con una mejora de CRPS del 0,57 %, adecuado para métricas de tráfico, latencia o uso de recursos.
- Sustitución directa en pipelines existentes: al ser un checkpoint drop-in con la misma firma de carga (tirex2.load_model) y sin sobrecarga de inferencia, puede reemplazar a NX-AI/TiRex-2-gifteval-pretrain en scripts de evaluación o producción sin cambios de código.
- Evaluación comparativa reproducible: el modelo está pensado para reproducir las 97 configuraciones oficiales de GIFT-Eval, por lo que sirve como referencia en estudios comparativos de forecasting probabilístico univariante.
- Predicción en transporte: en Transport (15 configuraciones) el ajuste mejora ligeramente el CRPS (+0,18 % de delta negativo) y el MASE, aplicable a series de movilidad o tráfico.

## Benchmarks y rendimiento

Resultados agregados sobre las 97 configuraciones oficiales de GIFT-Eval (protocolo univariante):

| Metrica | NX-AI/TiRex-2-gifteval-pretrain | Axiomorph-TiRex2-v1 | Delta |
|---|---:|---:|---:|
| CRPS / WQL normalizado vs. Seasonal_Naive (↓) | 0,4669 | 0,4657 | -0,26 % |
| MASE[0.5] normalizado vs. Seasonal_Naive (↓) | 0,6777 | 0,6763 | -0,20 % |
| WQL / CRPS medio (↓) | 0,19453 | 0,19428 | -0,13 % |
| WQL / CRPS mediano (↓) | 0,11435 | 0,11440 | +0,04 % |
| MSIS medio (↓) | 21,758 | 21,312 | -2,05 % |
| Victorias CRPS / MASE / MSIS (de 97) | — | 52 / 49 / 49 | — |

Desglose por dominio (CRPS W/L, delta geométrico CRPS, delta geométrico MASE):

| Dominio | Configs | CRPS W/L | Delta geom. CRPS | Delta geom. MASE |
|---|---:|---|---:|---:|
| Econ/Fin | 6 | 5W / 1L | -2,72 % | -1,67 % |
| Energy | 32 | 17W / 15L | +0,23 % | -0,28 % |
| Healthcare | 5 | 3W / 2L | -3,59 % | -1,96 % |
| Nature | 15 | 8W / 7L | +0,49 % | +0,45 % |
| Sales | 4 | 0W / 4L | +0,83 % | +0,79 % |
| Transport | 15 | 8W / 7L | +0,18 % | +0,18 % |
| Web/CloudOps | 20 | 11W / 9L | -0,57 % | -0,13 % |

Desglose por horizonte:

| Horizonte | Configs | CRPS W/L | Delta geom. CRPS | Delta geom. MASE |
|---|---:|---|---:|---:|
| short | 55 | 29W / 26L | -0,40 % | -0,41 % |
| medium | 21 | 12W / 9L | -0,27 % | -0,03 % |
| long | 21 | 11W / 10L | +0,11 % | +0,21 % |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 82,5 M de parámetros y pesos en safetensors (repo de 0,7 GB), el modelo cabe holgadamente en GPUs de consumo.
- GPU recomendadas: no se especifican modelos concretos; el ejemplo de la model card usa device="cuda". Por tamaño, cualquier GPU con varios GB de VRAM es suficiente.
- Cabe en GPU de consumo: sí, por el tamaño del checkpoint (0,7 GB en disco y ~82,5 M de parámetros).
- Opciones de despliegue: librería tirex-2 (tirex2.load_model); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la model card indica 0,0 % de sobrecarga de inferencia frente al modelo base.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (CRPS norm. GIFT-Eval) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Axiomorph-TiRex2-v1 | 82,5 M | no disponible | 0,4657 | Apache-2.0 | Hugging Face |
| NX-AI/TiRex-2-gifteval-pretrain | 82,5 M | no disponible | 0,4669 | Apache-2.0 | Hugging Face |
| Otros modelos de forecasting GIFT-Eval | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparativa directa documentada es frente al modelo base, del que deriva. No se aportan datos de otros modelos de series temporales en la información disponible.

## Limitaciones y advertencias

- Las mejoras frente al modelo base son marginales: -0,26 % en CRPS normalizado y -0,20 % en MASE normalizado, con un empeoramiento del 0,04 % en el CRPS mediano.
- En el dominio Sales el modelo pierde en las 4 configuraciones (0W / 4L), con un empeoramiento del 0,83 % en CRPS y del 0,79 % en MASE.
- En horizontes largos el ajuste empeora ligeramente (+0,11 % CRPS, +0,21 % MASE), por lo que no es recomendable para predicciones a largo plazo sin validación previa.
- En Nature también hay un ligero empeoramiento (+0,49 % CRPS, +0,45 % MASE).
- El modelo es exclusivamente univariante según la evaluación reportada (eval_multivariate=False); no se documenta soporte multivariante.
- No se documentan sesgos, riesgos de alucinación ni comportamiento multilingüe porque el modelo no es de texto.
- Licencia Apache-2.0: permite uso comercial con atribución y sin garantías; el modelo deriva de NX-AI/TiRex-2-gifteval-pretrain bajo la misma licencia.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que implica ausencia de validación comunitaria independiente.
- No se documentan requisitos de contexto, cuantizaciones ni opciones de despliegue fuera de la librería tirex-2.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/axiomorph-research/Axiomorph-TiRex2-v1
- Modelo base: https://huggingface.co/NX-AI/TiRex-2-gifteval-pretrain
- Dataset de evaluación: https://huggingface.co/datasets/Salesforce/GiftEval
- Benchmark Hub: https://github.com/axiomorph-research/benchmarks
- Contacto: evals@axiomorph-research.org
