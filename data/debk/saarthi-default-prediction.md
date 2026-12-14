# Debk/saarthi-default-prediction

## Resumen

SAARTHI es un conjunto de modelos de predicción de impago de crédito (credit default prediction) orientado específicamente a préstamos a micro, pequeñas y medianas empresas (MSME). Lo desarrolla el usuario Debk (DevDaring) como propuesta para la Track 04 de IDBI Innovate 2026, y se distribuye como artefactos serializados con `joblib` que contienen modelos de gradient boosting (LightGBM, XGBoost y CatBoost) entrenados sobre datos tabulares. No es un modelo de lenguaje ni una red neuronal profunda: es un sistema de scoring crediticio clásico empaquetado para su reutilización.

La propuesta técnica central es que el modelo se distribuye preentrenado y después se ajusta finamente (fine-tuning) sobre el libro de préstamos propio de cada entidad financiera, en lugar de entrenarse desde cero con cada carga de datos. El entrenamiento se hizo exclusivamente con datos públicos: 2.875.926 préstamos etiquetados procedentes de 8 corpus públicos de crédito, más 12 millones de transacciones sintéticas de tarjeta para el preentrenamiento autosupervisado del codificador de secuencias.

Es relevante ahora porque aborda de forma explícita y honesta un problema habitual en el scoring crediticio: la transferibilidad entre dominios de préstamo. El autor documenta un resultado negativo (leave-one-dataset-out) que demuestra que el modelo global no transfiere a libros nuevos, y por eso el producto real es el pipeline de ajuste local. El repositorio ocupa 0,1 GB y la licencia es Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Ensemble de gradient boosting (LightGBM + XGBoost + CatBoost) sobre features tabulares; codificador de secuencias preentrenado de forma autosupervisada |
| Parámetros totales | no disponible (modelos de árboles; el número de parámetros no es una métrica aplicable) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada tabular; 15 campos canónicos en el modelo global) |
| Tipos de cuantización | no aplica; serialización `joblib` (sin cuantización) |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | `joblib` (`.joblib`) |
| Tamaño del repositorio | 0,1 GB |
| Campos canónicos | 15 campos de crédito compartidos entre corpus |
| Datos de entrenamiento | 2.875.926 préstamos etiquetados de 8 corpus públicos + 12M transacciones sintéticas de tarjeta |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

El sistema combina dos componentes. Por un lado, un codificador de secuencias preentrenado de forma autosupervisada sobre 12 millones de transacciones sintéticas de tarjeta, que genera representaciones a partir de paneles de comportamiento. Por otro, modelos de gradient boosting por dataset (ensemble de LightGBM, XGBoost y CatBoost) que operan sobre el conjunto completo de features nativas de cada corpus, con calibración isotónica de las probabilidades de salida.

El modelo global agrupa siete corpus (sba, lending_club, home_credit, gmsc, taiwan, german y berka) en un vocabulario canónico compartido de 15 campos, de modo que puede puntuar cualquier libro de préstamos que se mapee a esos campos. La validación usa una partición estricta en tres vías: 60 % para ajuste, 15 % exclusivamente para calibrar el calibrador isotónico y 25 % para test, de forma que el ECE reportado es una estimación fuera de muestra real y no una calibración medida sobre el mismo fold usado para ajustarla. El pipeline de fine-tuning (`finetune.py`) mapea las columnas del banco a los 15 campos canónicos, las normaliza por rangos dentro del propio libro (la misma transformación usada en el preentrenamiento), añade la PD del modelo global como prior y entrena un LightGBM sobre los campos del banco más ese prior, con la misma partición 60/15/25. Todo el proceso se ejecuta localmente.

## Capacidades

- Predicción de probabilidad de impago (PD) para préstamos MSME y crédito al consumo sobre datos tabulares.
- Scoring de nuevos préstamos sin necesidad de columna de resultado (`predict.py`).
- Fine-tuning sobre el libro propio de un prestamista con un único comando y un fichero de mapeo de columnas.
- Calibración isotónica de probabilidades, con reporte de AUC, PR-AUC, Brier y ECE en el fold de test.
- Modelos especialistas por corpus con el conjunto nativo completo de features de cada dataset.
- Modelo global con vocabulario canónico de 15 campos para puntuar libros heterogéneos.
- Uso de la PD del modelo global como prior en el ajuste local.
- Ejecución totalmente local: los datos no salen de la entidad.
- No soporta tool calling, agentes, razonamiento multi-paso, visión, audio ni capacidades multilingües: no es un modelo generativo.

## Casos de uso

- Scoring de solicitudes de préstamo MSME en un banco o fintech: se mapean las columnas del libro a los 15 campos canónicos y se ejecuta `predict.py` para obtener una PD calibrada por solicitud, útil como señal previa al ajuste local.
- Ajuste fino sobre la cartera propia de una entidad: con 2.500 préstamos sintéticos de ejemplo el AUC pasó de 0,526 (modelo global solo) a 0,746 (modelo ajustado), lo que ilustra el flujo recomendado de despliegue.
- Evaluación comparativa de la calidad del dato propio: el script imprime AUC, PR-AUC, Brier y ECE del modelo global y del ajustado, lo que permite decidir si el libro local aporta señal suficiente.
- Punto de partida para equipos de riesgo sin infraestructura de modelado: el repositorio incluye requisitos, script de ajuste, script de predicción y documentación (`FINETUNE.md`), reduciendo el coste de arranque.
- Investigación y docencia sobre transferibilidad entre dominios de crédito: el resultado leave-one-dataset-out documentado sirve como referencia metodológica sobre por qué el pooling entre corpus no funciona.
- Prototipado rápido en entornos con restricciones de privacidad: al ejecutarse en local y no requerir GPU, encaja en estaciones de trabajo de analistas dentro del perímetro del banco.
- Auditoría de calibración: el diseño con fold de calibración separado permite usar el ECE reportado como estimación realista para decisiones de provisiones.

## Benchmarks y rendimiento

Resultados por dataset especialista (fold de test, calibración isotónica):

| Dataset | n | Tasa de impago | AUC test | PR-AUC | ECE | Referencia publicada |
|---|---:|---:|---:|---:|---:|---|
| sba | 897.167 | 0,1756 | 0,9800 | 0,9126 | 0,0015 | ~0,95 (literatura) |
| lending_club | 1.369.566 | 0,2124 | 0,7263 | 0,4104 | 0,0024 | ~0,70-0,73 (sin leakage) |
| home_credit | 307.511 | 0,0807 | 0,7632 | 0,2449 | 0,0011 | 0,805 (ganador de Kaggle) |
| gmsc | 150.000 | 0,0668 | 0,8522 | 0,3629 | 0,0041 | ~0,87 (ganador de Kaggle) |
| taiwan | 30.000 | 0,2212 | 0,7698 | 0,5243 | 0,0074 | ~0,78 (literatura) |
| german | 1.000 | 0,3000 | 0,7668 | 0,5505 | 0,0680 | ~0,79 (literatura) |
| berka | 682 | 0,1111 | 0,8558 | 0,5725 | 0,0295 | no disponible |
| amex | 120.000 | 0,2598 | 0,9580 | 0,8858 | 0,0050 | ~0,96 AUC (ganadores) |
| hc2024 | — | — | fallido | — | — | ~0,86 (ganador de Kaggle) |

Modelo global agrupado (siete corpus, 270.421 filas de test):

| Métrica | Valor |
|---|---|
| AUC test | 0,8605 |
| PR-AUC | 0,5795 |
| ECE | 0,0018 |
| Brier | 0,0868 |

Transferencia leave-one-dataset-out (entrenar sin un corpus y puntuarlo en frío):

| Corpus retenido | n | Pooling bruto | Normalizado por rangos |
|---|---:|---:|---:|
| berka | 682 | 0,4612 | 0,5155 |
| german | 1.000 | 0,4646 | 0,4022 |
| gmsc | 150.000 | 0,7786 | 0,7711 |
| home_credit | 300.000 | 0,4991 | 0,5785 |
| lending_club | 300.000 | 0,5228 | 0,5399 |
| sba | 300.000 | 0,4103 | 0,2574 |
| taiwan | 30.000 | 0,7038 | 0,6989 |
| media | | 0,5486 | 0,5377 |

## Requisitos de hardware

- No requiere GPU: la inferencia y el ajuste usan gradient boosting sobre CPU.
- VRAM estimada: 0 GB; el modelo global y los especialistas caben en memoria RAM convencional (el repositorio completo ocupa 0,1 GB).
- CPU: cualquier procesador de portátil o servidor moderno; el ajuste sobre libros de decenas de miles de filas es viable en minutos.
- RAM: no disponible de forma explícita; para el corpus mayor (lending_club, 1,37 millones de filas) conviene disponer de varios GB libres.
- Despliegue: scripts propios (`finetune.py`, `predict.py`) sobre Python con `joblib`; no aplican vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Almacenamiento: el modelo ajustado se serializa como un `.joblib` propio, de tamaño no especificado.

## Comparativa con modelos similares

| Modelo | Tipo | Datos de entrenamiento | AUC reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SAARTHI (global) | Ensemble GBM + codificador de secuencias | 2,88M préstamos públicos + 12M transacciones sintéticas | 0,8605 (test agrupado) | Apache 2.0 | Hugging Face + código en GitHub |
| Ganador de Kaggle Home Credit 2018 | Ensemble de GBM y redes | Home Credit 2018 | 0,805 | no disponible | no disponible |
| Ganador de Kaggle Give Me Some Credit | GBM | GMSC (150.000 filas) | ~0,87 | no disponible | no disponible |
| Ganador de Kaggle AMEX Default | Red neuronal / GBM | Panel AMEX | ~0,96 AUC | no disponible | no disponible |

La comparación no es estrictamente homogénea: las referencias de Kaggle se miden sobre sus propias particiones y no sobre el esquema 60/15/25 de SAARTHI. Además, SAARTHI no iguala a los ganadores en home_credit (0,7632 frente a 0,805) ni en gmsc (0,8522 frente a ~0,87), lo que es coherente con un modelo genérico y no ajustado por competición.

## Limitaciones y advertencias

- El modelo global no transfiere a corpus no vistos: la media leave-one-dataset-out es 0,5486 (bruta) y 0,5377 (normalizada), con varios corpus por debajo de 0,5, es decir, comportamiento antipredictivo. No debe usarse el modelo global como scoring directo en un libro nuevo.
- El AUC de 0,9800 en sba está inflado por las variables `term` y `approval_year`; esta última captura el ciclo económico (cosechas 2006-2008) y solo se conservan resultados terminales. No es evidencia de que el impago de pequeñas empresas sea tan predecible en general.
- Las particiones son aleatorias y estratificadas, no out-of-time; no se ha validado el rendimiento en un despliegue temporal real.
- El dataset hc2024 falló y no está incluido en los resultados.
- El ejemplo de fine-tuning (AUC 0,526 → 0,746) se obtuvo sobre un libro sintético de 2.500 préstamos con 625 en test, por lo que la cifra tiene alta varianza y no es extrapolable.
- Riesgo de sesgo: los corpus públicos tienen composiciones demográficas y geográficas específicas (EE. UU., Taiwán, Alemania, República Checa) y pueden incorporar sesgos históricos de concesión de crédito; no se documentan análisis de equidad ni de disparidad entre grupos protegidos.
- No hay información sobre alucinación en el sentido generativo, pero sí riesgo de sobreajuste al prior del modelo global durante el ajuste local.
- No se documentan garantías de calibración fuera de las particiones descritas; el ECE en german (0,0680) y berka (0,0295) es notablemente peor que en el resto.
- Uso comercial permitido por Apache 2.0, pero el autor no ofrece garantías ni asume responsabilidad; para producción en una entidad regulada será necesario validación interna, documentación de modelo y cumplimiento normativo propio.
- El proyecto tiene 0 descargas y 0 likes en el momento de la consulta, sin pipeline declarado ni idiomas especificados; la madurez y el mantenimiento no están contrastados.

## Enlaces

- Hugging Face: https://huggingface.co/Debk/saarthi-default-prediction
- Código: https://github.com/DevDaring/IDBI_SAARTHI
- Aplicación en vivo: https://koushikdeb.duckdns.org
- Vídeo de demostración: https://youtu.be/WGtfB9VSff4
