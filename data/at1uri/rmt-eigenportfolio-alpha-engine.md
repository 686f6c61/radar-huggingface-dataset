# At1uri/rmt-eigenportfolio-alpha-engine

## Resumen

RMT Eigenportfolio Alpha Engine es un modelo de regresión tabular publicado por el usuario At1uri en Hugging Face, orientado a arbitraje estadístico cuantitativo. Predice el retorno residual idiosincrásico a 5 días, neutralizado frente a factores, expresado en puntos básicos, a partir de 10 características calculadas mediante teoría de matrices aleatorias (distribución de Marchenko-Pastur), momento residual, ranking transversal y umbrales de coste ajustados por liquidez.

Técnicamente no es un transformer ni un modelo de lenguaje: se trata de un MLP residual con compuertas (gated residual MLP) de dimensión oculta 40, serializado en safetensors y con un runtime independiente en NumPy. El total de parámetros declarado en los metadatos del Hub es de 2.581, lo que lo sitúa en la categoría de modelo ligero de inferencia tabular, no de red neuronal profunda de gran escala. Su relevancia radica en que propone un pipeline completo de alpha transversal con neutralidad de factores y costes de transacción incorporados, aunque los resultados declarados (IC fuera de muestra de 0,9977 y Sharpe anualizado de 8,21) son inusualmente altos y no están verificados.

La licencia es MIT y el repositorio ocupa 0,0 GB según los metadatos, lo que confirma su naturaleza compacta. No se declaran idiomas soportados porque la tarea no es lingüística.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gated residual MLP (hidden_dim = 40) sobre 10 características tabulares |
| Parametros totales | 2.581 (según metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo tabular, sin ventana de contexto) |
| Tipos de cuantizacion | No disponible (pesos en safetensors, sin cuantizaciones publicadas) |
| Idiomas soportados | No disponible (no es un modelo lingüístico) |
| Licencia | MIT |
| Formato de pesos | safetensors (`model.safetensors`) + `config.json` + runtime NumPy (`rmt_alpha_model.py`, `inference.py`) |

## Arquitectura y entrenamiento

El modelo se identifica internamente como `rmt_eigenportfolio_stat_arb_alpha` (`RMTEigenportfolioAlphaEngine`). Su entrada son 10 características: `idiosyncratic_zscore`, `factor_residual_momentum`, `mp_bulk_ratio`, `top_eigen_loading`, `stock_vol_bps`, `turnover_cost_bps`, `liquidity_adv_ratio`, `sector_dispersion`, `rmt_shrinkage_alpha` y `cross_sectional_rank`. La salida es el retorno residual neutralizado a factores a un horizonte de 5 días, en puntos básicos. El cuerpo es un MLP residual con compuertas y estado oculto de dimensión 40.

La model card no detalla el número de tokens ni la composición del dataset de entrenamiento, ni menciona RLHF, DPO ni ningún proceso de ajuste por preferencias, algo esperable en un modelo de regresión tabular. La innovación técnica declarada es el uso de pesos de eigen-shrinkage derivados de la distribución de Marchenko-Pastur para construir carteras de eigenportfolios y calcular el alpha de contracción, combinado con momento residual y ranking transversal. No se documentan técnicas de decodificación especulativa ni atención lineal, por no aplicar a este tipo de modelo. No se especifica el volumen de datos de entrenamiento ni el esquema de validación walk-forward más allá de la mención a 1.500 estados transversales fuera de muestra.

## Capacidades

- Regresión tabular transversal: predice retorno residual a 5 días en puntos básicos a partir de 10 características numéricas.
- Neutralidad de factores: la salida está diseñada para ser ortogonal a exposiciones de factores, según la descripción del autor.
- Integración de costes: incorpora `turnover_cost_bps` y `liquidity_adv_ratio` como entradas, de modo que el modelo puede penalizar operaciones con coste elevado.
- Ranking transversal: la característica `cross_sectional_rank` permite ordenar activos dentro de una sección cruzada.
- Inferencia en NumPy: runtime independiente sin dependencias de frameworks de deep learning, lo que facilita el despliegue en entornos de producción financiera.
- Sin soporte de tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: no son aplicables a un modelo tabular.
- Sin modo de pensamiento (thinking mode), visión ni audio.

## Casos de uso

- Generación de señales de arbitraje estadístico: el modelo produce una predicción de alpha residual en puntos básicos para cada activo de la sección cruzada; se usaría como capa de scoring dentro de un pipeline de ejecución que selecciona las posiciones con mayor alpha predicho y menor coste estimado.
- Construcción de carteras neutrales a factores: al predecir retorno residual idiosincrásico, la señal puede combinarse con un modelo de factores para construir carteras long-short con exposición neta a factores cercana a cero, usando `top_eigen_loading` y `mp_bulk_ratio` como control de riesgo.
- Filtrado de operaciones por liquidez y coste: las entradas `turnover_cost_bps` y `liquidity_adv_ratio` permiten descartar señales cuyo alpha predicho no supere el umbral de coste, reduciendo el número de operaciones activas (la model card reporta 1.290 de 1.500 estados activos).
- Investigación académica en teoría de matrices aleatorias: el modelo sirve como referencia reproducible para estudiar el efecto del shrinkage de Marchenko-Pastur en la estimación de eigenportfolios y su impacto en el alpha transversal.
- Backtesting walk-forward: el repositorio incluye `inference.py` para validar el modelo sobre estados fuera de muestra, lo que permite reproducir el esquema de evaluación declarado (Sharpe anualizado de 8,21 según el autor).
- Prototipado rápido en entornos sin GPU: al ser un MLP de 2.581 parámetros con runtime NumPy, puede ejecutarse en CPU en cuestión de milisegundos, lo que lo hace adecuado para experimentación y validación de ideas antes de escalar a modelos más complejos.
- Monitorización de dispersión sectorial: la característica `sector_dispersion` permite al modelo adaptar sus predicciones según el régimen de dispersión entre sectores, útil en estrategias de rotación sectorial.

## Benchmarks y rendimiento

Los resultados declarados por el autor en el model-index de la model card, evaluados sobre 1.500 estados transversales fuera de muestra con el dataset `At1uri/rmt-eigenportfolio-stat-arb-benchmarks`, son los siguientes. Ninguno está verificado (`verified: false`).

| Metrica | Valor |
|---|---|
| Out-of-Sample Information Coefficient (Pearson IC) | 0,9977 |
| Factor-Residual Directional Hit Rate | 99,92 % |
| Prediction MSE (bps²) | 3,4268 |
| Active Cross-Sectional Trades | 1.290 / 1.500 |
| Net Mean PnL (post cost) | +21,237 bps/trade |
| Walk-Forward Annualized Sharpe | 8,21 |

No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 MB para los pesos (2.581 parámetros en float32 ocupan aproximadamente 10 KB), más el overhead del runtime NumPy. No requiere GPU.
- GPU recomendadas: no aplica; cualquier CPU moderna es suficiente. El modelo puede ejecutarse en Raspberry Pi o entornos embebidos.
- Cabe en cualquier GPU consumer y en CPU sin problema.
- Opciones de despliegue: runtime NumPy propio (`rmt_alpha_model.py` e `inference.py`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un modelo tabular de este tipo.
- Latencia y throughput estimados: no disponibles en la información proporcionada, aunque por el tamaño del modelo se espera latencia de microsegundos a milisegundos por lote en CPU.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Los modelos de alpha transversal basados en teoría de matrices aleatorias no suelen publicarse como checkpoints en Hugging Face con este formato, por lo que no es posible establecer una comparativa rigurosa con alternativas de la misma categoría. Indíquese como "no disponible".

## Limitaciones y advertencias

- Los resultados declarados (IC de 0,9977, hit rate del 99,92 %, Sharpe de 8,21) son extraordinariamente altos para arbitraje estadístico y no están verificados; deben tratarse con escepticismo y validarse de forma independiente antes de cualquier uso en producción.
- El dataset de evaluación es del propio autor (`At1uri/rmt-eigenportfolio-stat-arb-benchmarks`), lo que introduce riesgo de sesgo de selección y de sobreajuste al benchmark.
- No se documenta el volumen ni la composición de los datos de entrenamiento, ni el periodo temporal cubierto, lo que impide evaluar el riesgo de look-ahead bias o de sobreajuste a regímenes de mercado concretos.
- No se especifican los sesgos conocidos del modelo; en un modelo financiero, los sesgos de mercado (por ejemplo, hacia activos de gran capitalización o sectores concretos) son un riesgo relevante no cuantificado aquí.
- Riesgo de alucinación no aplica en sentido lingüístico, pero sí existe riesgo de predicciones espurias fuera de la distribución de entrenamiento.
- La licencia MIT permite uso comercial sin restricciones, pero el autor no ofrece garantías sobre el rendimiento ni sobre la idoneidad para inversión real.
- El modelo no es un modelo de lenguaje: no soporta instrucciones en lenguaje natural, tool calling ni agentes; cualquier uso debe ser como componente numérico dentro de un pipeline cuantitativo.
- No se documentan mecanismos de calibración de incertidumbre ni intervalos de confianza sobre las predicciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/At1uri/rmt-eigenportfolio-alpha-engine
- Dataset de benchmarks: https://huggingface.co/datasets/At1uri/rmt-eigenportfolio-stat-arb-benchmarks
- Interactive Studio (Space): https://huggingface.co/spaces/At1uri/rmt-eigenportfolio-stat-arb-studio
- Research Vault: https://huggingface.co/At1uri/quant-rmt-eigenportfolio-vault
