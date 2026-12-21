# axiomorph-research/Axiomorph-Chronos2-v3

## Resumen

Axiomorph-Chronos2-v3 es un ajuste fino (fine-tuning) del modelo de predicción de series temporales `amazon/chronos-2`, publicado por la organización `axiomorph-research`. Mantiene exactamente la misma arquitectura y recuento de parámetros que el modelo base (119.477.664 parámetros, ~119,5 M) y se distribuye como un checkpoint `safetensors` compatible de forma directa con la clase `Chronos2Model` de la librería `chronos-forecasting`, sin necesidad de `trust_remote_code`. El objetivo declarado es mejorar la precisión de predicción probabilística respecto al modelo original, tanto en tareas con covariables como sin ellas, y reforzar la coherencia del orden de los cuantiles en casos límite.

La relevancia del modelo radica en su validación exhaustiva sobre dos suites de referencia del sector: las 97 configuraciones completas de `Salesforce/GiftEval` y las 100 tareas de `fev-bench` (`autogluon/fev`). Según la model card, mejora al modelo base en las tres métricas oficiales de GIFT-Eval (CRPS normalizado, MASE normalizado y MSIS normalizado) y gana en 78 de las 100 tareas de fev-bench, con un único checkpoint fijo evaluado sin ajuste por conjunto de datos. Se publica bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | T5 (modelo de series temporales basado en transformer encoder-decoder, familia Chronos-2) |
| Parametros totales | 119.477.664 (~119,5 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en `safetensors`, evaluado en `bfloat16`) |
| Idiomas soportados | No aplica / no disponible (modelo numérico de series temporales) |
| Licencia | Apache-2.0 |
| Formato de pesos | `safetensors` (checkpoint `Chronos2Model`, `trust_remote_code=False`) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura T5 de `amazon/chronos-2`, un transformer encoder-decoder orientado a predicción probabilística de series temporales. No se introducen cambios estructurales: el recuento de parámetros es idéntico al del modelo base y la carga se realiza con la misma clase `Chronos2Model`, por lo que el coste de inferencia adicional es nulo. La predicción se expresa mediante cuantiles (por ejemplo, niveles 0.1, 0.5, etc.) y una media, con soporte para condicionamiento por covariables.

El ajuste se realizó sobre `Salesforce/GiftEvalPretrain` y corpus sintéticos de calibración, con la declaración de que no hay solapamiento con los conjuntos de test de `Salesforce/GiftEval` ni de `fev-bench` (`testdata_leakage: "No"`). No se detallan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO (poco habituales en este tipo de modelos). Sí se documenta una mejora específica en la coherencia del orden de los cuantiles: las inversiones entre deciles adyacentes en la suite de estrés se reducen de 32 (modelo base, inversión máxima 0.1337) a 3 (inversión máxima 0.0113), con cero inversiones exteriores `q10 > q90`, cero salidas no finitas, error de línea plana de 0.0000, equivarianza de escala exacta entre `1e-6` y `1e8` y manejo limpio de blackouts de `NaN` del 40 % y 65 %.

## Capacidades

- Predicción probabilística de series temporales mediante cuantiles y media.
- Condicionamiento por covariables (46 de las 100 tareas de fev-bench son con covariables).
- Predicción multi-horizonte: horizontes corto, medio y largo evaluados de forma independiente.
- Evaluación en siete dominios: energía, transporte, naturaleza, salud, ventas, economía/finanzas y web/CloudOps.
- Robustez ante valores `NaN` (blackouts de hasta el 65 %) y ante rangos de escala muy amplios (`1e-6` a `1e8`).
- Compatibilidad directa con el ecosistema `chronos-forecasting` (`Chronos2Pipeline`).
- No dispone de capacidades de generación de texto, código, visión, audio, tool calling ni razonamiento multi-paso: es un modelo puramente numérico de forecasting.

## Casos de uso

- Previsión de demanda energética: el modelo predice cuantiles de carga eléctrica a horizontes cortos, medios y largos; su buen comportamiento en el dominio Energy (27 victorias de 32 configuraciones en GIFT-Eval) lo hace adecuado para planificación de red y despacho.
- Mantenimiento predictivo industrial: con covariables de sensores (temperatura, vibración), el modelo puede estimar la distribución futura de una señal y detectar desviaciones anómalas antes de un fallo.
- Gestión de inventario y ventas: el dominio Sales muestra mejoras en las tres métricas; el modelo sirve para prever unidades vendidas por referencia y horizonte, alimentando políticas de reposición.
- Monitorización de infraestructura cloud: el dominio Web/CloudOps es donde se registra la mayor mejora en CRPS (-1.42 %); encaja en sistemas de alerta temprana de latencia o consumo de recursos.
- Planificación de capacidad en transporte: con 12 victorias de 15 configuraciones en Transport, es aplicable a previsión de flujos o demanda de servicio con horizontes medios y largos.
- Análisis financiero y económico: aunque con resultados más mixtos (4 victorias y 2 derrotas en Econ/Fin), puede usarse como componente de modelos de riesgo o previsión de indicadores con bandas de incertidumbre.
- Evaluación comparativa de modelos de forecasting: al ser un drop-in de `amazon/chronos-2`, sirve como referencia en pipelines de benchmarking internos sobre GIFT-Eval o fev-bench.

## Benchmarks y rendimiento

Resultados oficiales en GIFT-Eval (97 configuraciones, `bfloat16`, `cross_learning=True`):

| Metrica | amazon/chronos-2 | Axiomorph-Chronos2-v3 | Delta | Victorias |
|---|---:|---:|---:|---:|
| CRPS / WQL normalizado (↓) | 0.48542 | 0.48142 | -0.82 % | 71/97 (73,2 %) |
| MASE[0.5] normalizado (↓) | 0.69779 | 0.69503 | -0.40 % | 71/97 (73,2 %) |
| MSIS normalizado (↓) | 0.40384 | 0.40229 | -0.38 % | 62/97 (63,9 %) |
| WQL / CRPS medio (↓) | 0.20797 | 0.20485 | -1.50 % | — |
| WQL / CRPS mediano (↓) | 0.11154 | 0.11025 | -1.16 % | — |
| MSIS medio (↓) | 19.707 | 19.554 | -0.78 % | — |

Desglose por dominio (GIFT-Eval):

| Dominio | Configs | CRPS V/D | Delta CRPS | Delta MASE | Delta MSIS |
|---|---:|---|---:|---:|---:|
| Econ/Fin | 6 | 4V/2D | -1.31 % | +0.67 % | +1.60 % |
| Energy | 32 | 27V/5D | -0.77 % | -0.82 % | -0.22 % |
| Healthcare | 5 | 2V/3D | -0.45 % | -1.17 % | 0.00 % |
| Nature | 15 | 10V/5D | -0.69 % | -0.19 % | -1.07 % |
| Sales | 4 | 3V/1D | -0.54 % | -0.02 % | -0.30 % |
| Transport | 15 | 12V/3D | -0.28 % | -0.27 % | +0.18 % |
| Web/CloudOps | 20 | 13V/7D | -1.42 % | -0.17 % | -1.25 % |

Desglose por horizonte (GIFT-Eval):

| Horizonte | Configs | CRPS V/D | Delta CRPS | Delta MASE | Delta MSIS |
|---|---:|---|---:|---:|---:|
| short | 55 | 37V/18D | -0.54 % | -0.28 % | +0.12 % |
| medium | 21 | 19V/2D | -1.23 % | -0.53 % | -1.25 % |
| long | 21 | 15V/6D | -1.16 % | -0.57 % | -0.81 % |

Resultados en fev-bench (100 tareas):

| Split | Tareas | Skill Score base (↑) | Skill Score v3 (↑) | Delta error geom. | Victorias |
|---|---:|---:|---:|---:|---:|
| Todas | 100 | 47.281 % (50,03 % win rate) | 47.473 % (52,64 % win rate) | -0.365 % | 78/100 (78,0 %) |
| Con covariables | 46 | 46.155 % | 46.307 % | -0.282 % | 33/46 (71,7 %) |
| Sin covariables | 54 | 48.221 % | 48.447 % | -0.436 % | 45/54 (83,3 %) |

## Requisitos de hardware

- VRAM estimada para inferencia: con 119,5 M de parámetros, en `bfloat16` los pesos ocupan aproximadamente 0,24 GB; el pico de memoria depende de la longitud de contexto y del tamaño de lote, pero en la práctica cabe holgadamente en cualquier GPU con 2-4 GB de VRAM.
- GPU recomendadas: cualquier GPU moderna es suficiente; se documenta uso con `device_map="cuda"` y `dtype=torch.bfloat16`. Funciona en A100, H100, L4, T4 y GPUs de consumo como RTX 3060, RTX 4070 o RTX 4090.
- Cabe sin problema en GPU de consumo; también es viable en CPU para cargas moderadas.
- Opciones de despliegue: la vía oficial es `Chronos2Pipeline` de la librería `chronos-forecasting`; al ser pesos `safetensors` estándar de `Chronos2Model`, es compatible con cualquier runtime de PyTorch. No se documentan integraciones específicas con vLLM, llama.cpp, Ollama o TGI (no disponibles para este tipo de modelo).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Rendimiento relativo |
|---|---|---|---|---|---|
| Axiomorph-Chronos2-v3 | 119,5 M | No disponible | Apache-2.0 | Hugging Face (repo 0.5 GB) | Mejora al base en GIFT-Eval y fev-bench (ver tablas) |
| amazon/chronos-2 | 119,5 M (mismo recuento) | No disponible | Apache-2.0 | Hugging Face | Referencia base; CRPS 0.48542, MASE 0.69779, MSIS 0.40384 |
| Axiomorph-Chronos2-v2 | No disponible | No disponible | No disponible | No disponible | Mejoraba al base pero con regresión en condicionamiento por covariables |

No se dispone de datos de otros modelos comparables (por ejemplo, de la familia TimesFM o Moirai) en la información proporcionada.

## Limitaciones y advertencias

- Es un modelo especializado exclusivamente en series temporales numéricas; no procesa texto, imágenes ni audio.
- Las mejoras son modestas en términos absolutos (entre -0.38 % y -1.50 % según métrica en GIFT-Eval); en algunos dominios concretos hay retrocesos, como Econ/Fin en MASE (+0.67 %) y MSIS (+1.60 %), o Healthcare con 3 derrotas de 5 configuraciones en CRPS.
- El modelo se distribuye sin métricas de calibración específicas por dominio; conviene validar localmente antes de usarlo en producción en dominios alejados de los evaluados.
- No se documentan sesgos demográficos ni sociales (no aplica a un modelo numérico), pero sí existe riesgo de predicciones poco fiables fuera de la distribución de entrenamiento (series con estacionalidades o escalas no vistas).
- La licencia Apache-2.0 permite uso comercial sin restricciones adicionales conocidas, siempre que se conserve el aviso de licencia y atribución.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y la fecha de creación es 2026-12-20; se trata de un modelo muy reciente y poco contrastado por la comunidad, por lo que las cifras proceden únicamente de la model card del autor.
- No se especifica la longitud de contexto máxima soportada, dato relevante para series muy largas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/axiomorph-research/Axiomorph-Chronos2-v3
- Repositorio de benchmarks del autor: https://github.com/axiomorph-research/benchmarks
- Modelo base: https://huggingface.co/amazon/chronos-2
- Dataset GIFT-Eval: https://huggingface.co/datasets/Salesforce/GiftEval
- Dataset GIFT-Eval Pretrain: https://huggingface.co/datasets/Salesforce/GiftEvalPretrain
- Suite fev-bench: https://github.com/autogluon/fev
- Contacto de evaluación: evals@axiomorph-research.org
