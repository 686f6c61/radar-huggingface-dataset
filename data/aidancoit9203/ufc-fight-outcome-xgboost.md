# aidancoit9203/ufc-fight-outcome-xgboost

## Resumen

UFC Fight Outcome XGBoost es un clasificador binario tabular entrenado para predecir el resultado de combates de UFC (victoria o derrota del luchador A) a partir de atributos físicos previos al combate, estadísticas rodantes de striking y grappling, ratings Elo calculados de forma cronológica y cuotas de cierre consensuadas. Lo desarrolla el usuario aidancoit9203 y se publica bajo licencia MIT con el serializado en formato joblib.

No es un modelo de lenguaje ni una red neuronal: se trata de un `XGBClassifier` regularizado envuelto en un `CalibratedClassifierCV` con escalado sigmoide de Platt, lo que le permite emitir probabilidades calibradas (ECE de 10 bins de 0,0439) en lugar de puntuaciones sin calibrar. Su relevancia radica en la construcción sin fuga de información: todas las variables de rendimiento se computan estrictamente de forma cronológica a partir de combates anteriores, con un periodo de calentamiento de 2010 a 2017 excluido del ajuste.

El modelo se evaluó sobre un conjunto de test fuera de muestra de 930 combates entre julio de 2025 y noviembre de 2026, con un entrenamiento de 3.882 combates (2018-2024) y una partición de calibración de 281 combates (primera mitad de 2025). Admite entradas con cuotas de apuestas o solo con estadísticas, gestionando valores ausentes de forma nativa mediante XGBoost.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XGBoost (`XGBClassifier` regularizado) con calibración de Platt (`CalibratedClassifierCV`) |
| Parametros totales | no disponible (modelo de árboles; el número de árboles y profundidad no se detalla en la información proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo tabular; entrada de un vector de features por combate) |
| Tipos de cuantizacion | no aplica; serialización nativa joblib |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | MIT |
| Formato de pesos | `model.joblib` (joblib serializado); esquema en `feature_schema.json` |

## Arquitectura y entrenamiento

El modelo es un gradient boosting de árboles implementado con XGBoost, con regularización y calibración posterior mediante escalado sigmoide de Platt sobre una partición temporal específica (281 combates entre enero y junio de 2025). La construcción de features es cronológica: precisión de striking de carrera, golpes significativos por minuto, derribos por 15 minutos, cuota de tiempo de control, tasa de finalización, rachas de victorias y Elo UFC se calculan exclusivamente a partir de combates previos, con un periodo de calentamiento de 2010 a 2017 que no entra en el ajuste.

El conjunto de entrenamiento cubre 3.882 combates entre enero de 2018 y diciembre de 2024, y el test fuera de muestra comprende 930 combates entre julio de 2025 y noviembre de 2026. Las features incluyen diferencias físicas (edad, altura, alcance, alcance de pierna, guardia), diferencias de estadísticas rodantes, Elo esperado y diferencia de Elo, número de asaltos programados y probabilidades implícitas de mercado. XGBoost maneja de forma nativa valores `None`/`NaN`, lo que permite inferencia tanto con cuotas como sin ellas (luchadores debutantes o proyecciones solo estadísticas). Las dos features de mercado (`market_prob_diff` y `market_implied_prob_a`) concentran el 38,5 % del gain share combinado.

## Capacidades

- Clasificación binaria tabular de resultado de combate con probabilidad calibrada.
- Inferencia con cuotas americanas, cuotas decimales o solo estadísticas (sin cuotas).
- Gestión nativa de valores ausentes para luchadores debutantes o estadísticas incompletas.
- Cálculo implícito de Elo esperado y diferencias de Elo a partir de ratings precalculados.
- Soporte de contexto de combate: título, número de asaltos programados y clase de peso.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (no es un modelo generativo).
- No procesa visión, audio ni texto libre.

## Casos de uso

- Análisis previo de combates para medios especializados: el modelo devuelve una probabilidad calibrada por combate que puede publicarse junto a la ficha técnica, aprovechando el ECE de 0,0439 para que las probabilidades sean interpretables como frecuencias.
- Modelización de cuotas y detección de valor: al comparar la probabilidad del modelo con la cuota de cierre consensuada (slice con cuotas: 741 combates, accuracy 0,6964, ROC-AUC 0,7544) se pueden identificar discrepancias sistemáticas entre mercado y modelo estadístico.
- Proyecciones para luchadores debutantes: la rama sin cuotas (accuracy 0,6516, ROC-AUC 0,6904 sobre 930 combates) permite generar estimaciones cuando no hay línea de apuestas disponible, algo habitual en debuts y carteleras regionales.
- Simulación de escenarios hipotéticos: modificando edad, alcance, Elo o estadísticas rodantes en la entrada se pueden explorar sensibilidades del modelo a variables concretas (por ejemplo, el efecto de `reach_diff` o `age_diff`).
- Investigación académica en sports analytics: la construcción cronológica sin fuga y las particiones temporales documentadas permiten reproducir y comparar baselines (Elo puro: accuracy 0,5710; ROC-AUC 0,5969).
- Integración en pipelines de analítica deportiva: el serializado joblib y el módulo `inference.py` permiten desplegar el modelo como servicio de scoring batch o en una API interna para alimentar dashboards de casas de apuestas o medios.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados externamente):

| Modelo / slice | Test N | Accuracy | ROC-AUC | Log-Loss | Brier | ECE (10 bins) |
|---|---:|---:|---:|---:|---:|---:|
| XGBoost calibrado (todos los combates) | 930 | 0,6849 | 0,7396 | 0,6037 | 0,2079 | 0,0439 |
| XGBoost calibrado (slice con cuotas) | 741 | 0,6964 | 0,7544 | 0,5907 | 0,2020 | 0,0414 |
| Baseline moneyline de cierre consensuada | 741 | 0,6991 | 0,7507 | 0,5910 | 0,2025 | 0,0389 |
| XGBoost solo tale-of-the-tape + stats (sin cuotas) | 930 | 0,6516 | 0,6904 | 0,6369 | 0,2229 | 0,0500 |
| Baseline Elo UFC precombate | 930 | 0,5710 | 0,5969 | 0,6803 | 0,2436 | 0,0333 |

## Requisitos de hardware

- Inferencia en CPU: el modelo es un conjunto de árboles XGBoost serializado en joblib; no requiere GPU.
- VRAM estimada: 0 GB; el consumo es de RAM (no disponible el tamaño exacto del serializado, repo de 0,0 GB).
- GPU recomendadas: no aplica; cualquier CPU moderna es suficiente para scoring en tiempo real.
- Cabe en cualquier entorno consumer, incluidos Raspberry Pi y contenedores ligeros.
- Opciones de despliegue: Python con `xgboost` y `joblib` (el módulo `inference.py` incluido), o exportación a otros runtimes de XGBoost.
- Latencia y throughput: no disponibles en la información proporcionada; por la naturaleza del modelo (árboles poco profundos típicos), se espera latencia de milisegundos por predicción en CPU.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| UFC Fight Outcome XGBoost | XGBoost calibrado | Vector tabular por combate | Accuracy 0,6849; ROC-AUC 0,7396 (N=930) | MIT | Hugging Face |
| Baseline moneyline de cierre | Cuota de mercado | Probabilidad implícita | Accuracy 0,6991; ROC-AUC 0,7507 (N=741) | no disponible | Datos de mercado |
| XGBoost solo stats (sin cuotas) | XGBoost | Vector tabular sin cuotas | Accuracy 0,6516; ROC-AUC 0,6904 (N=930) | MIT | Incluido en el repo |
| Baseline Elo UFC | Rating Elo | Diferencia de Elo | Accuracy 0,5710; ROC-AUC 0,5969 (N=930) | no disponible | Metodología pública |

No se dispone de comparación con otros modelos publicados de predicción de UFC en la información proporcionada.

## Limitaciones y advertencias

- El modelo no supera al baseline de cuotas de cierre consensuadas en el slice con cuotas (0,6964 frente a 0,6991 de accuracy), por lo que su valor añadido sobre el mercado es marginal en ese subconjunto.
- Sesgos potenciales no documentados: la información proporcionada no detalla análisis de sesgo por país, categoría de peso o promotor.
- Riesgo de sobreajuste a la distribución temporal del periodo 2018-2024; el rendimiento fuera de muestra depende de que las distribuciones de features se mantengan estables.
- Dependencia fuerte de las cuotas de mercado: el 38,5 % del gain share procede de dos features de mercado, lo que puede introducir circularidad si las cuotas incorporan información no disponible en el resto de features.
- Los resultados de benchmarks están declarados por el autor y marcados como no verificados (`verified: false`).
- No apto para uso como modelo generativo, de lenguaje ni multimodal.
- Uso comercial permitido por licencia MIT, pero sin garantías; el autor no ofrece soporte ni mantenimiento documentado.
- La fecha de creación del repositorio (2026-12-02) y el rango de test (hasta 2026-11-21) deben interpretarse según lo declarado en la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aidancoit9203/ufc-fight-outcome-xgboost
- Dataset de predicción: https://huggingface.co/datasets/aidancoit9203/ufc-fight-prediction-dataset
- Dataset UFC: https://huggingface.co/datasets/aidancoit9203/ufc-dataset
- Cito UFC API: https://citoapi.com/ufc-api/
- UFC Developer Portal: https://ufcapi.dev/
