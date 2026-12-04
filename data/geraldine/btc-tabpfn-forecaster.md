# Geraldine/btc-tabpfn-forecaster

## Resumen

BTC TabPFN Forecaster es un artefacto de investigación publicado en Hugging Face por el usuario Geraldine que empaqueta un pipeline de previsión zero-shot del precio de cierre de Bitcoin utilizando TabPFN time-series (versión 1.4.0 del paquete `tabpfn-time-series` de Prior Labs y pesos TabPFN-v3.5 cargados localmente desde el checkpoint `tabpfn-v3.5-20260909.safetensors`). No se trata de un modelo entrenado con descenso de gradiente: el repositorio contiene el código de backtest, los datos históricos de velas BTC/USD obtenidos vía CoinMarketCap MCP y las previsiones generadas, mientras que el motor de inferencia subyacente es el modelo fundacional tabular de Prior Labs.

El interés del artefacto reside en su evaluación empírica de granularidades: compara velas de 1 hora, 4 horas y 1 día sobre ventanas rodantes entre el 23 de noviembre y el 4 de diciembre de 2026, concluyendo que la vela de 4 horas con contexto de 288 barras (48 días) y horizonte de 12 pasos (48 horas) es la configuración recomendada para uso agéntico, con MAPE del 2,71 % y MASE de 3,38. El propio autor advierte que MASE superior a 1 en todas las granularidades implica que TabPFN no superó a un baseline naive estacional en el régimen evaluado, que incluye el crash del 3-4 de diciembre de 2026 (-13 % en un día).

Es relevante ahora porque ejemplifica el patrón de "modelo como artefacto reproducible" generado con ML Intern: código, datos y resultados conviven en el repositorio, y el motor subyacente (TabPFN) se invoca sin reentrenamiento. La limitación crítica es la licencia de los pesos TabPFN-v3.5, que prohíbe explícitamente el uso comercial y de producción del modelo y de sus salidas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | TabPFN (transformer tabular con inferencia en contexto), pipeline time-series de Prior Labs |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 288 barras de 4 h (48 días) en la configuración recomendada; 336 barras de 1 h y 100 barras de 1 d en los backtests |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no aplica (modelo numérico de series temporales) |
| Licencia | Código y artefactos: Apache-2.0; pesos TabPFN-v3.5: `tabpfn-3-5-license-v1.0` (prohíbe uso comercial y de producción) |
| Formato de pesos | safetensors (`tabpfn-v3.5-20260909.safetensors`); datos y resultados en CSV y JSON |

## Arquitectura y entrenamiento

El motor subyacente es TabPFN, un transformer que realiza inferencia en contexto sobre datasets tabulares: en lugar de ajustar parámetros, recibe el contexto histórico como "ejemplos" y produce predicciones en una sola pasada. El pipeline `TabPFNTSPipeline` de Prior Labs adapta este mecanismo a series temporales, de modo que el forecaster de BTC no entrena pesos propios: consume las últimas N velas de cierre y emite la trayectoria futura junto con cuantiles. El método está descrito en el paper "From Tables to Time: How TabPFN-v2 Outperforms Specialized Time Series Forecasting Models" (arXiv:2501.02945).

Los datos utilizados son cierres históricos de BTC/USD recuperados vía CoinMarketCap MCP (`token_historical_ohlcv`): cierres horarios del 2 de noviembre al 4 de diciembre de 2026, cierres de 4 horas del 28 de septiembre al 4 de diciembre de 2026 y cierres diarios del 18 de mayo al 3 de diciembre de 2026. Una vela horaria faltante (26 de noviembre, 02:00 UTC) se rellenó en plano. No hay información sobre RLHF, DPO ni composición de dataset de preentrenamiento del modelo base, ya que el autor no entrena el modelo, solo lo aplica.

## Capacidades

- Previsión zero-shot de series temporales univariantes: genera trayectorias futuras a partir del contexto histórico sin ajuste de parámetros.
- Salida probabilística: mediana más cuantiles de 0,1 a 0,9 por cada paso del horizonte.
- Soporte de múltiples granularidades: velas de 1 hora (horizonte 24 h), 4 horas (horizonte 48 h) y 1 día (horizonte 14 días).
- Inferencia local mediante `TabPFNMode.LOCAL` con pesos v3.5.
- Integración con pipelines Python vía `tabpfn_time_series` y pandas.
- No soporta tool calling, agentes multi-paso, visión, audio ni capacidades multilingües: es un modelo numérico de forecasting.
- Reproducibilidad: incluye script de backtest, datos de entrada y resultados agregados por ventana.

## Casos de uso

- Monitorización agéntica del precio de BTC: refresco cada 4 horas tras el cierre de cada vela, generando una trayectoria mediana de 48 horas con bandas de 0,1 a 0,9. Adecuado por la latencia de ~0,6 s en A10G y por ignorar el ruido intradía que domina la serie de 1 hora.
- Investigación académica sobre forecasting zero-shot: el repositorio sirve como referencia reproducible para comparar TabPFN frente a baselines naive estacionales en activos cripto.
- Evaluación de riesgo a corto plazo: las bandas cuantílicas permiten estimar intervalos de confianza para decisiones de tesorería o gestión de exposición, siempre con la advertencia de que el autor recomienda leer las bandas y no la mediana.
- Generación de features para modelos downstream: las predicciones y cuantiles pueden alimentar modelos de clasificación de régimen de mercado o de detección de anomalías.
- Benchmarking de pipelines de series temporales: el código de backtest con ventanas rodantes y métricas MAPE, MASE y SQL (quantile loss) es reutilizable para evaluar otros modelos sobre los mismos datos.
- Docencia y divulgación: ejemplo completo de extremo a extremo (obtención de datos vía MCP, previsión, backtest y publicación de artefactos) para cursos de ML aplicado a finanzas.
- Prototipado rápido de forecasting financiero: permite validar una hipótesis de inversión en minutos sin entrenar modelos, aunque no es apto para producción por licencia.

## Benchmarks y rendimiento

Backtest rodante sobre el 23 de noviembre al 4 de diciembre de 2026, ventanas separadas 1 día, cada ventana predice solo desde su propio contexto:

| Granularidad | Horizonte | Contexto | Ventanas | MAPE | MASE | SQL (0,1-0,9) |
|---|---|---|---|---|---|---|
| 1 h | 24 h | 336 barras (14 d) | 10 | 2,34 % | 4,69 | 920 |
| 4 h (recomendada) | 48 h | 288 barras (48 d) | 10 | 2,71 % | 3,38 | 1152 |
| 1 d | 14 d | 100 barras | 5 | 8,30 % | 4,32 | 3413 |

El autor señala que el MAPE más bajo a 1 h se debe a que su horizonte de 24 pasos acumula menos deriva y no es comparable entre horizontes. En métricas normalizadas por horizonte (MASE frente a naive estacional y SQL), la vela de 4 h es la mejor. MASE superior a 1 en todas las granularidades indica que TabPFN no superó al baseline naive estacional en este régimen; en ventanas tranquilas el MASE oscila entre 0,6 y 1,6 (1 h) y entre 1,2 y 1,9 (4 h). La ventana 0 (corte 2/3 de diciembre, prediciendo hacia el crash) es la peor en todas las granularidades. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) porque no aplican a este modelo.

## Requisitos de hardware

- VRAM estimada: cualquier GPU con al menos 8 GB; medido en una A10G de 24 GB.
- GPU recomendadas: A10G, L4, RTX 3090, RTX 4090, A100 o H100 para mayor margen.
- Cabe en GPU de consumo: sí, desde 8 GB de VRAM.
- Opciones de despliegue: paquete Python `tabpfn_time_series` con `TabPFNMode.LOCAL`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI porque no es un modelo de lenguaje.
- Latencia: aproximadamente 0,6 s por previsión tras el calentamiento en A10G.
- Throughput: no disponible; el diseño es de refresco cada 4 horas, no de alta concurrencia.
- Requisito adicional: aceptación única de la licencia de Prior Labs mediante `TABPFN_TOKEN` (clave gratuita en ux.priorlabs.ai) o colocando el checkpoint en `get_cache_dir()/tabpfn-v3.5-20260909.safetensors`.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BTC TabPFN Forecaster (este) | TabPFN time-series, zero-shot | 288 barras 4 h | MAPE 2,71 %, MASE 3,38 (4 h) | Código Apache-2.0; pesos no comerciales | Hugging Face |
| TabPFN-2 | TabPFN time-series, zero-shot | no disponible | no disponible | Permisiva (según model card) | Hugging Face / Prior Labs |
| Baseline naive estacional | Estadístico | no aplica | MASE de referencia = 1 | no aplica | Implementación propia |
| Modelos especializados de forecasting (p. ej. Chronos, TimesFM) | Series temporales | no disponible | no disponible en la información | no disponible | no disponible |

El autor solo compara explícitamente contra el baseline naive estacional y menciona TabPFN-2 como alternativa con licencia permisiva. No se dispone de datos comparativos con Chronos, TimesFM ni otros modelos en la información proporcionada.

## Limitaciones y advertencias

- Licencia de pesos: `tabpfn-3-5-license-v1.0` permite investigación y evaluación interna, pero prohíbe explícitamente el uso comercial y de producción del modelo y de sus salidas. Para despliegue a escala se requiere licencia enterprise de Prior Labs o migrar a TabPFN-2.
- Rendimiento inferior al baseline: MASE superior a 1 en todas las granularidades durante el periodo evaluado, con especial degradación en la ventana que cubre el crash del 3-4 de diciembre de 2026.
- Ventana de backtest muy corta: 10 ventanas a 1 h y 4 h, y solo 5 a 1 d, lo que limita la significación estadística de las conclusiones.
- Dependencia de una única fuente de datos (CoinMarketCap MCP) y de un único activo (BTC/USD); no se evalúa generalización a otros activos ni a otras fuentes.
- Relleno plano de una vela faltante, que puede introducir sesgo en la serie horaria.
- Riesgo de sobreajuste interpretativo: el autor recomienda leer las bandas cuantílicas y no la mediana, lo que sugiere que la trayectoria puntual es poco fiable.
- No apto para decisiones financieras automatizadas sin supervisión: el propio repositorio se etiqueta como "research build".
- Sin soporte multilingüe, de tool calling ni de agentes multi-paso; no es un modelo de lenguaje.
- Fecha de creación del repositorio (4 de diciembre de 2026) y datos que llegan hasta esa misma fecha: cualquier uso posterior requiere refrescar los datos y reejecutar el backtest.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Geraldine/btc-tabpfn-forecaster
- Pesos TabPFN-v3.5: https://huggingface.co/Prior-Labs/tabpfn_3_5
- Paper del método: https://arxiv.org/abs/2501.02945
- Documentación de Prior Labs: https://docs.priorlabs.ai/capabilities/forecasting
- Código de TabPFN: https://github.com/priorlabs/tabpfn
- Clave de licencia Prior Labs: https://ux.priorlabs.ai
- Contacto enterprise Prior Labs: sales@priorlabs.ai
- ML Intern (entorno de construcción): https://hf.co/chat?mode=ml-intern
