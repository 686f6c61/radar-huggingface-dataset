# anonymous-4FAD/LightGBMGlucosePrediction

## Resumen

LightGBMGlucosePrediction es un modelo de prediccion de glucosa en sangre a multiples horizontes temporales, empaquetado como modelo compatible con la libreria `transformers` de Hugging Face. Lo desarrolla el usuario anonimo `anonymous-4FAD` en el contexto del proyecto MetaboNet, un banco de pruebas para modelos de series temporales aplicados a datos de monitorizacion continua de glucosa (CGM). No es una red neuronal: es un conjunto de 48 boosters de LightGBM (cuatro ablaciones de caracteristicas por doce horizontes de prediccion) que se cargan mediante `trust_remote_code=True`.

El modelo resuelve un problema concreto: predecir los niveles de glucosa de los proximos 60 minutos a intervalos de 5 minutos (12 pasos) a partir de las ultimas 24 muestras de CGM, insulina y carbohidratos. Cada booster predice un unico horizonte, de modo que la salida es un vector de 12 valores. La relevancia practica esta en el ambito de la diabetes y los sistemas de pancreas artificial, donde la prediccion a corto plazo es clave para la dosificacion de insulina y las alertas de hipoglucemia.

El modelo se distribuye bajo licencia Apache 2.0, ocupa 0.3 GB en el repositorio y la inferencia es exclusivamente en CPU, lo que lo hace muy ligero frente a alternativas neuronales. La informacion disponible no incluye datos de rendimiento ni benchmarks publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conjunto de 48 boosters LightGBM (MultiOutputRegressor sobre LGBMRegressor), uno por horizonte y ablacion |
| Parametros totales | no disponible (modelo de arboles; no aplica recuento de parametros) |
| Parametros activos | no disponible |
| Longitud de contexto | 24 pasos de historial (history_length=24) |
| Tipos de cuantizacion | no disponible (no aplica; boosters en texto plano) |
| Idiomas soportados | no disponible (modelo numerico de series temporales, sin entrada de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | Volcados de texto de LightGBM (`Booster.save_model`), 48 ficheros `.txt` en `boosters/<ablacion>/horizon_<NN>.txt` |

## Arquitectura y entrenamiento

El modelo no es un transformer ni una red neuronal. Es un `MultiOutputRegressor(LGBMRegressor)` que agrupa doce boosters independientes, uno por cada horizonte de 5 minutos hasta 60 minutos. El repositorio contiene cuatro ablaciones de caracteristicas: `cgm` (24 retardos de CGM mas `hour_sin`/`hour_cos`, 26 caracteristicas), `insulin` (las anteriores mas 24 retardos de insulina, 50 caracteristicas), `carbs` (las de CGM mas 24 retardos de carbohidratos, 50 caracteristicas) y `all` (CGM mas insulina mas carbohidratos, 74 caracteristicas). En total son 4 ablaciones x 12 horizontes = 48 ficheros de booster.

El entrenamiento se realizo con `train/train_tabular.py` sobre el split de entrenamiento publico de MetaboNet, en formato tabular. La convencion de caracteristicas toma las ultimas 24 muestras ordenadas de mas antigua a mas reciente, y `hour_sin`/`hour_cos` se derivan de la marca de tiempo mas reciente. Los boosters originales se entrenaron sobre arrays de numpy, por lo que los nombres de columna embebidos estan anonimizados (`Column_0..`); los nombres explicitos de `config.json` provienen de artefactos Ridge emparejados con el mismo esquema de preprocesado. No se documenta el numero de tokens ni el uso de RLHF/DPO, que no aplican a este tipo de modelo.

## Capacidades

- Prediccion de glucosa a 12 horizontes (5, 10, ..., 60 minutos) en un unico pase.
- Extraccion de caracteristicas temporales a partir de CGM, insulina y carbohidratos.
- Cuatro configuraciones de ablacion para analisis de contribucion de variables.
- Entrada basada en marcas de tiempo en nanosegundos (int64) y series float.
- Inferencia exclusiva en CPU, sin necesidad de GPU.
- Integracion con el ecosistema `transformers` mediante `AutoConfig`/`AutoModel` y `trust_remote_code=True`.
- Sin soporte de tool calling, agentes, vision, audio ni capacidades multilingues (no aplica).

## Casos de uso

- Prediccion de glucosa en sistemas de pancreas artificial: el modelo genera el vector de 12 predicciones cada 5 minutos que un controlador puede usar para ajustar la infusion de insulina, aprovechando que la inferencia en CPU es rapida y ligera.
- Alertas tempranas de hipoglucemia: comparando la prediccion a 30-60 minutos con umbrales clinicos, un sistema de monitorizacion puede avisar al paciente antes de que se produzca la bajada.
- Analisis de ablacion en investigacion: las cuatro configuraciones (`cgm`, `insulin`, `carbs`, `all`) permiten estudiar que variables aportan mas informacion predictiva en un dataset concreto sin reentrenar.
- Linea base en benchmarks de series temporales: al ser un modelo de arboles ligero, sirve como referencia frente a modelos neuronales (LSTM, transformers temporales) en el banco MetaboNet.
- Prototipado rapido en dispositivos empotrados: al no requerir GPU y pesar 0.3 GB, puede desplegarse en entornos con recursos limitados para validar pipelines de datos CGM.
- Investigacion clinica retrospectiva: procesar cohortes de datos CGM para generar predicciones y comparar con eventos reales de hipoglucemia o hiperglucemia.
- Educacion y docencia: ejemplo reproducible de como empaquetar un modelo clasico de machine learning en el formato de Hugging Face con codigo personalizado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplica; la inferencia es exclusivamente en CPU.
- GPU: no necesaria ni soportada por el diseno del modelo.
- Memoria RAM: el repositorio ocupa 0.3 GB; la carga de los 48 boosters y el historial de entrada requiere un consumo modesto, aunque no se especifica una cifra exacta.
- Cabe en cualquier equipo consumer, incluidos portatiles y dispositivos de bajo consumo.
- Despliegue: mediante `transformers` con `trust_remote_code=True` y `lightgbm>=4.0` instalado localmente. No aplican vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada | Horizontes | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LightGBMGlucosePrediction | Arboles (LightGBM) | CGM, insulina, carbohidratos | 12 (5-60 min) | Apache 2.0 | Hugging Face |
| Modelos neuronales CGM (LSTM/Transformer) | Redes neuronales | Series temporales | Variable | no disponible | no disponible |
| Modelos Ridge del mismo proyecto | Regresion lineal | Mismas caracteristicas | 12 | no disponible | no disponible |

No se dispone de datos de rendimiento de alternativas en la informacion proporcionada, por lo que la comparacion cuantitativa no esta disponible.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no procesa texto ni responde a prompts; cualquier uso fuera de la prediccion de series temporales de glucosa carece de sentido.
- Depende del esquema exacto de MetaboNet: las 24 muestras de historial y el orden de columnas deben respetarse, o las predicciones seran invalidas.
- Los nombres de columna embebidos en los boosters estan anonimizados (`Column_0..`); la correspondencia con los nombres explicitos proviene de artefactos Ridge emparejados, lo que introduce un riesgo de desalineacion si el preprocesado cambia.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo del autor del modelo; conviene auditar `model.py` antes de usarlo en produccion.
- No hay datos publicados de error (MAE, RMSE) ni de rendimiento clinico; no debe usarse para decisiones medicas sin validacion independiente.
- El modelo se entreno sobre un unico dataset publico; su generalizacion a otras poblaciones, dispositivos CGM o pautas de insulina no esta documentada.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de validacion clinica desaconseja cualquier aplicacion medica directa sin estudios adicionales.
- No se documentan sesgos demograficos, pero al desconocerse la composicion del dataset de entrenamiento no puede descartarse un sesgo poblacional.

## Enlaces

- Hugging Face: https://huggingface.co/anonymous-4FAD/LightGBMGlucosePrediction
- Repositorio de codigo del proyecto MetaboNet (`train/train_tabular.py`, `scripts/build_other_models_hub.py`, `models/lightgbm.py`): no disponible como enlace publico en la informacion proporcionada.
- Paper o blog del proyecto MetaboNet: no disponible en la informacion proporcionada.
