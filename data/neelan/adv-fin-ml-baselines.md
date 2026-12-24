# neelan/adv-fin-ml-baselines

## Resumen

`adv-fin-ml-baselines` es un repositorio de modelos base (baselines) de clasificación tabular orientados a finanzas cuantitativas, publicado por el usuario `neelan` en Hugging Face. No es una red neuronal sino un conjunto de clasificadores de scikit-learn serializados con joblib, entrenados sobre barras de dólares (dollar bars) derivadas de 9.662.943 operaciones del perpetuo DOGE/USDT de Binance, que dan lugar a 6.000 barras. Su propósito declarado es reproducir de forma controlada los capítulos 3, 6 y 7 de *Advances in Financial Machine Learning* (AFML): meta-etiquetado, inflación de precisión out-of-bag (OOB) por solapamiento de etiquetas y validación cruzada purgada (`PurgedKFold`).

El interés del repositorio es metodológico más que predictivo. El propio autor advierte de que ninguno de estos baselines tiene alfa negociable tras aplicar comisiones taker de 10 puntos básicos ida y vuelta; su función es demostrar empíricamente cómo la validación convencional sobre etiquetas solapadas infla las métricas aparentes (de 0,7434 OOB a 0,5520 con validación purgada) y cómo técnicas correctivas como el bagging con límite de unicidad reducen esa brecha.

El modelo es relevante ahora porque ofrece un ejemplo reproducible, con licencia MIT y métricas auditables en `model-index`, de evaluación honesta en series financieras: un terreno donde la fuga de información y el solapamiento de etiquetas son la norma y no la excepción. El repositorio incluye además una plantilla de configuración para el benchmark GIFT-Eval, aunque el autor matiza que ese leaderboard evalúa modelos probabilísticos de forecasting de series temporales y no clasificadores tabulares de un solo activo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Clasificadores de conjunto de scikit-learn (Random Forest y bagging con límite de unicidad) sobre características de barras de dólares; no es una red neuronal |
| Parámetros totales | No disponible (el tamaño del repositorio es de 0,0 GB) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo tabular sin ventana de contexto secuencial) |
| Tipos de cuantización | No aplica; los artefactos se distribuyen como ficheros joblib |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | joblib (`ch03_meta_labeler_rf.joblib`, `ch06_rf_default.joblib`, `ch06_bagged_uniqueness.joblib`) |

## Arquitectura y entrenamiento

Los checkpoints son árboles de decisión agregados en bosques aleatorios implementados con scikit-learn, alimentados con características derivadas de barras de dólares (dollar bars) construidas a partir de agregaciones de operaciones del perpetuo DOGE/USDT de Binance. La serie de entrada comprende 9.662.943 operaciones transformadas en 6.000 barras de dólares; el conjunto de evaluación declarado en `metrics.json` incluye 1.657 filas para el meta-etiquetador del capítulo 3 y 2.750 filas para los dos modelos del capítulo 6, con una unicidad media de etiqueta (ū) de 0,0400.

El elemento técnico distintivo no es la arquitectura del clasificador sino la metodología de partición de datos. Frente a una validación cruzada convencional o a la estimación out-of-bag, el repositorio aplica `PurgedKFold` (AFML capítulo 7), que elimina las observaciones de entrenamiento cuyas etiquetas se solapan temporalmente con las del pliegue de test. El experimento del capítulo 6 compara además un Random Forest por defecto, sujeto a inflación OOB por etiquetas solapadas, contra un esquema de bagging con muestreo limitado por unicidad de etiqueta, que reduce la brecha entre la estimación OOB (0,5995) y la validación purgada (0,5618) hasta 0,0377 puntos, frente a los 0,1914 puntos de inflación del modelo por defecto. No se documenta en la información disponible ningún proceso de RLHF, ajuste supervisado adicional ni dato sobre composición multilingüe del conjunto de entrenamiento.

## Capacidades

- Clasificación tabular binaria o multiclase sobre características de barras financieras (dólares, volumen, agregaciones de operaciones).
- Meta-etiquetado (AFML capítulo 3): el modelo `ch03_meta_labeler_rf` actúa como filtro de decisión sobre las señales de un modelo primario, con una precisión purgada de 0,5015 sobre 1.657 filas.
- Diagnóstico de solapamiento de etiquetas: cuantifica la diferencia entre precisión OOB y precisión purgada para detectar fuga de información.
- Bagging con ponderación o muestreo limitado por unicidad de etiqueta, para reducir la correlación entre observaciones solapadas durante el entrenamiento.
- Integración directa con el ecosistema scikit-learn y joblib: los artefactos se cargan con `joblib.load` y se evalúan con utilidades estándar de partición cruzada.
- No dispone de generación de texto, razonamiento simbólico, matemáticas, visión, tool calling, capacidades de agente ni soporte de modo de razonamiento extendido.
- No se declara soporte multilingüe ni procesamiento de lenguaje natural de ningún tipo.

## Casos de uso

- Auditoría de pipelines de investigación cuantitativa: cargar los tres checkpoints y reproducir la brecha OOB frente a validación purgada para demostrar si un equipo interno está midiendo de más por etiquetas solapadas. Es adecuado porque las métricas vienen fijadas en `model-index` y el código procede de `neelan/adv_fin_ml`.
- Calibración de niveles de triple barrera y meta-etiquetado: usar `ch03_meta_labeler_rf.joblib` como referencia de hasta qué precisión puede aspirar un meta-etiquetador sobre barras de dólares de un perpetuo de alta frecuencia antes de añadir características o modelos no lineales.
- Diseño de esquemas de validación para series financieras: emplear `PurgedKFold` del capítulo 7 como plantilla para proyectos internos que entren con barras solapadas, tomando el repo como referencia de implementación.
- Formación y documentación interna: los tres checkpoints con sus métricas permiten ilustrar con números reales (0,0400 de unicidad media, 0,1914 de inflación OOB) por qué la validación cruzada estándar no es admisible con etiquetas de horizonte temporal.
- Comparación de estrategias de muestreo: contrastar Random Forest por defecto contra bagging con límite de unicidad sobre el mismo conjunto de 2.750 filas para decidir qué esquema de entrenamiento adoptar en producción, sabiendo el coste en precisión aparente que se evita asumir.
- Prueba de humo (smoke test) en despliegues tabulares: incorporar los ficheros joblib en un pipeline de integración continua como caso mínimo de carga, predicción y verificación de métricas, antes de sustituirlos por modelos propios.
- Preparación de envíos a benchmarks de series temporales: usar `gift_eval_config_template.json` como esquema de partida para configurar la evaluación de checkpoints fundacionales de forecasting antes de abrir un PR externo.

## Benchmarks y rendimiento

Los resultados declarados por el autor en el `model-index` y en `metrics.json` (no verificados, `verified: false`) sobre el dataset Binance DOGE/USDT Perpetual AggTrades son los siguientes:

| Checkpoint | Filas | Unicidad media (ū) | Precisión OOB | Precisión Purged 5-Fold CV | Diferencia OOB − Purged | Neg LogLoss |
|---|---:|---:|---:|---:|---:|---:|
| `ch03_meta_labeler_rf.joblib` | 1.657 | – | – | 0,5015 | – | −0,6954 |
| `ch06_rf_default.joblib` | 2.750 | 0,0400 | 0,7434 | 0,5520 | +0,1914 | −0,7514 |
| `ch06_bagged_uniqueness.joblib` | 2.750 | 0,0400 | 0,5995 | 0,5618 | +0,0377 | −0,6867 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks de lenguaje en la información disponible, dado que el artefacto no es un modelo de lenguaje. El autor advierte de que ninguno de estos baselines obtiene alfa negociable tras 10 puntos básicos de comisión taker ida y vuelta, según el panel de 31 símbolos-mes publicado en `neelan/adv-fin-ml-benchmarks`.

## Requisitos de hardware

- VRAM estimada para inferencia: en el rango de megabytes a pocos cientos de megabytes para los bosques aleatorios y el bagging, dado que el repositorio completo ocupa 0,0 GB y los modelos operan sobre tablas de 1.657 a 2.750 filas.
- GPU recomendadas: no disponible; estos clasificadores de scikit-learn se ejecutan íntegramente en CPU y no se benefician de aceleración por GPU.
- Ejecución en GPU de consumo: no aplica, ya que no requiere GPU; cabe en cualquier portátil convencional.
- Opciones de despliegue: carga directa con `joblib.load` dentro de un entorno de Python con scikit-learn; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, que están orientados a modelos de lenguaje.
- Latencia y throughput estimados: no disponible. Con 2.750 filas de evaluación, el coste esperado es de milisegundos por inferencia en CPU, pero el autor no publica mediciones de latencia ni de rendimiento.

## Comparativa con modelos similares

| Modelo / referencia | Tipo | Parámetros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `neelan/adv-fin-ml-baselines` | Clasificador tabular (Random Forest y bagging, scikit-learn) | No disponible | No aplica | Precisión purgada 0,5015 a 0,5618; OOB 0,7434 | MIT | Hugging Face |
| Random Forest de scikit-learn por defecto | Clasificador tabular | No aplica (árboles) | No aplica | Se corresponde con `ch06_rf_default`, precisión purgada 0,5520 | BSD-3-Clause (scikit-learn) | Librería estándar |
| `NeoQuasar/Kronos-base` | Modelo fundacional para series temporales financieras (K-line) | No disponible | No disponible | No disponible | No disponible | Hugging Face |
| `amazon/chronos-bolt-base` | Modelo fundacional probabilístico de forecasting | No disponible | No disponible | No disponible | No disponible | Hugging Face |
| `google/timesfm-2.0-500m-pytorch` | Modelo fundacional de forecasting de series temporales | 500 M (según nombre del modelo) | No disponible | No disponible | No disponible | Hugging Face |

Los tres modelos fundacionales citados pertenecen a una categoría distinta: predicen distribuciones futuras sobre series temporales y se evalúan en suites como GIFT-Eval o FinVerse, mientras que `adv-fin-ml-baselines` es un clasificador tabular de un solo activo. No se dispone de datos comparativos de rendimiento entre ellos y este repositorio en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: los modelos se entrenan con un solo activo (DOGE/USDT perpetuo) y un único mercado (Binance), por lo que no cabe esperar generalización a otros activos, bolsas o regímenes de mercado.
- Riesgo de alucinación: no aplica en el sentido habitual de modelos generativos, pero sí existe riesgo de sobreajuste y de falsa confianza si se interpreta la precisión OOB (0,7434) sin corregir por solapamiento de etiquetas.
- Limitación de rentabilidad: el autor declara explícitamente que ninguno de los baselines obtiene alfa negociable tras 10 puntos básicos de comisión taker ida y vuelta; no deben desplegarse para operar en vivo.
- Limitaciones de contexto e idioma: no se declara soporte multilingüe ni de contexto secuencial; el modelo consume características tabulares precomputadas y no procesa texto.
- Restricciones de licencia: MIT permite uso comercial, modificación y redistribución con atribución; no obstante, la licencia no cubre los datos de entrada, cuyos términos dependen de Binance y de los datasets referenciados (`Obliviongt/binance-futures-aggtrades`, `neelan/adv-fin-ml-benchmarks`).
- Métricas no verificadas: los cuatro valores de precisión del `model-index` figuran con `verified: false`, de modo que proceden únicamente del autor y no han sido reproducidos por un tercero.
- Repositorio con 0 descargas y 0 likes: no hay evidencia externa de uso, incidencias resueltas ni validación independiente de los checkpoints.
- Incompatibilidad de benchmark: el autor advierte de que GIFT-Eval y FinVerse evalúan modelos probabilísticos de forecasting y no clasificadores tabulares, por lo que los resultados de este repositorio no son directamente comparables en esas leaderboards.
- Unicidad de etiqueta muy baja (ū = 0,0400): indica un solapamiento severo entre etiquetas consecutivas, lo que reduce el número efectivo de observaciones independientes y explica la magnitud de la inflación OOB observada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/neelan/adv-fin-ml-baselines
- Repositorio de código del autor: https://github.com/neeland/adv_fin_ml
- Dataset de operaciones de Binance para perpetuos: https://huggingface.co/datasets/Obliviongt/binance-futures-aggtrades
- Dataset de benchmarks financieros del autor: https://huggingface.co/datasets/neelan/adv-fin-ml-benchmarks
- Espacio del benchmark GIFT-Eval: https://huggingface.co/spaces/Salesforce/GIFT-Eval
- Espacio del benchmark FinVerse: https://huggingface.co/spaces/LG-AI-Research/FinVerse
- Modelo fundacional de referencia NeoQuasar/Kronos-base: https://huggingface.co/NeoQuasar/Kronos-base
- Modelo fundacional de referencia amazon/chronos-bolt-base: https://huggingface.co/amazon/chronos-bolt-base
- Modelo fundacional de referencia google/timesfm-2.0-500m-pytorch: https://huggingface.co/google/timesfm-2.0-500m-pytorch
