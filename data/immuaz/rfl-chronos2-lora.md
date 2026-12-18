# immuaz/rfl-chronos2-lora

## Resumen

Los adaptadores LoRA `immuaz/rfl-chronos2-lora` son un ajuste fino del modelo base `amazon/chronos-2` para pronostico probabilistico de generacion solar y eolica terrestre a un dia vista en las cuatro zonas de control de la red de transporte alemana (50Hertz, Amprion, TenneT y TransnetBW). Forman parte del sistema Renewable-Forecast-Live, que publica cada pronostico antes de su dia de entrega y lo evalua a posteriori.

El repositorio contiene dos ficheros de pesos: `solar.pt` y `wind_onshore.pt`, de 4,8 MB cada uno. Cada pronostico se emite a las 09:00 (Europe/Berlin) del dia D para el dia D+1 y devuelve 156 pasos de 15 minutos con 9 cuantiles (0,1 a 0,9), expresados como fraccion de la capacidad instalada. La entrada por zona incluye los ultimos 7 dias de generacion (672 pasos) y variables meteorologicas de contexto y horizonte.

La relevancia practica es que el adaptador solar supera a un LightGBM entrenado con los mismos datos (CRPS 1,92 frente a 2,06) y mejora un 17 % al Chronos-2 en modo zero-shot, mientras que el adaptador eolico mejora un 24 % al zero-shot pero queda por detras de LightGBM (CRPS 3,94 frente a 3,47), por lo que no se usa en produccion para eolica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores LoRA sobre `amazon/chronos-2` (transformer de series temporales); LoRA de rango 8 y alpha 16 en las proyecciones q, k, v y o de la self-attention |
| Parametros totales | No disponible (los adaptadores ocupan 4,8 MB por fichero; el modelo base no se detalla en la informacion disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 672 pasos de entrada (7 dias a 15 minutos) y 156 pasos de horizonte (9 cuantiles) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo de series temporales, no de texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.pt` (diccionario `torch.save` propio del proyecto, no es un adaptador PEFT) |

## Arquitectura y entrenamiento

Los adaptadores se aplican sobre `amazon/chronos-2`, un modelo de pronostico de series temporales. El ajuste LoRA tiene rango 8, alpha 16 y se limita a las proyecciones q, k, v y o de la self-attention. La funcion de perdida es pinball loss sobre los 9 cuantiles evaluados en los 96 pasos del dia de entrega, excluyendo los pasos nocturnos en el caso solar.

Los datos de entrenamiento cubren 2024-2025, con cada hora como inicio de pronostico: 67.432 ejemplos solares y 64.744 eolicos. Se uso AdamW con tasa de aprendizaje 1e-4, sin weight decay y con gradient clipping a 1,0, batch size 4 y semilla 42. La duracion fue de 0,131 epocas en solar (2.207 pasos) y 0,125 epocas en eolica (2.018 pasos). El autor indica que la tasa de aprendizaje y el numero de epocas no se ajustaron sobre estos datos, sino que se arrastraron de un ajuste previo de Chronos-2 en otros emplazamientos validado en un ano distinto.

Las variables meteorologicas provienen de ICON-EU tal como se emitio al menos 48 horas antes de cada hora (Open-Meteo `_previous_day2`), replicando las condiciones reales de un pronostico emitido a las 09:00. En solar se usan radiacion de onda corta, directa y difusa, nubosidad, temperatura a 2 m, dispersion de la radiacion entre puntos de rejilla, elevacion y azimut solar y hora del dia (seno y coseno). En eolica se usan temperatura a 2 m, velocidad de viento a 10, 80 y 120 m, direccion del viento a esas alturas (seno y coseno), rachas a 10 m, presion superficial, dispersion de la velocidad a 120 m, elevacion y azimut solar y hora del dia.

## Capacidades

- Pronostico probabilistico de series temporales con 9 cuantiles (0,1 a 0,9) por paso.
- Pronostico a un dia vista con resolucion de 15 minutos (156 pasos por emision).
- Condicionamiento multivariante con covariables meteorologicas y de posicion solar.
- Especializacion en generacion solar y eolica terrestre en las cuatro zonas de control alemanas.
- Salida normalizada como fraccion de capacidad instalada.
- No dispone de generacion de texto, codigo, tool calling, capacidades de agente ni soporte multimodal.

## Casos de uso

- Pronostico solar dia a dia para operadores de red: el adaptador `solar.pt` es el modelo en produccion de Renewable-Forecast-Live y emite 156 pasos con 9 cuantiles a las 09:00 para el dia siguiente, util para planificacion de despacho y reservas.
- Investigacion en pronostico probabilistico de renovables: sirve como referencia reproducible de ajuste LoRA sobre Chronos-2 con variables meteorologicas reales (ICON-EU a 48 h) y evaluacion CRPS sobre un ano de test no visto.
- Comparacion de modelos fundacionales frente a gradient boosting: el repositorio documenta una comparacion directa frente a LightGBM con los mismos datos, util para decidir que familia de modelos emplear en un sistema nuevo.
- Analisis de calibracion de intervalos: los cuantiles permiten estudiar el ancho de banda 10-90 % (cubre el 70,0 % en solar y el 69,1 % en eolica, frente al 80 % nominal), relevante para ajustar intervalos de confianza en sistemas de gestion.
- Prototipado de sistemas de pronostico para otras zonas: el codigo del proyecto permite reconstruir Chronos-2 con las mismas capas LoRA y reentrenar sobre nuevos emplazamientos.
- Evaluacion de calidad de prevision meteorologica: al usar previsiones a 48 h, el modelo sirve para medir cuanto margen de mejora aporta una prevision meteorologica de mayor resolucion.

## Benchmarks y rendimiento

Ano de test 2026 (1 de enero a 30 de noviembre), no usado en entrenamiento. CRPS y nRMSE de la mediana en porcentaje de capacidad instalada; menor es mejor. Las cuatro zonas ponderan por igual y solo se evalua el dia de entrega, sin pasos nocturnos solares.

| Modelo | CRPS solar | nRMSE solar | CRPS eolica | nRMSE eolica |
|---|---:|---:|---:|---:|
| Chronos-2 + estos adaptadores | 1,92 (IC 95 % 1,74-2,11) | 3,63 | 3,94 (3,61-4,28) | 7,14 |
| LightGBM entrenado en 2024-2025 | 2,06 | 3,85 | 3,47 | 6,30 |
| Chronos-2 zero-shot, mismas entradas | 2,31 | 4,35 | 5,19 | 9,44 |
| Persistencia (dia anterior) | 5,57 | 8,36 | 14,17 | 19,09 |

En solar, el adaptador supera a LightGBM (Diebold-Mariano p < 0,001) y mejora un 17 % al zero-shot. En eolica, mejora un 24 % al zero-shot pero es peor que LightGBM. La calibracion es insuficiente: la banda 10-90 % cubre el 70,0 % de los valores reales en solar y el 69,1 % en eolica, cuando lo esperado seria el 80 %.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada. Los adaptadores ocupan 4,8 MB por fichero, pero el requisito depende del modelo base `amazon/chronos-2`, cuyos parametros no se detallan.
- GPU recomendadas: no disponibles.
- El ejemplo de la model card carga el modelo en CPU (`load_finetuned(path, device="cpu")`), lo que sugiere que la inferencia es viable sin GPU.
- Opciones de despliegue: el proyecto proporciona su propio cargador (`rfl.core.finetune.models.load_finetuned`); no se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | CRPS solar | CRPS eolica | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| Chronos-2 + estos adaptadores | LoRA sobre modelo fundacional | No disponible | 672 pasos entrada / 156 salida | 1,92 | 3,94 | Apache-2.0 | Hugging Face |
| Chronos-2 zero-shot | Modelo fundacional | No disponible | Igual que el anterior | 2,31 | 5,19 | Apache-2.0 | Hugging Face (`amazon/chronos-2`) |
| LightGBM (2024-2025) | Gradient boosting | No disponible | No aplica | 2,06 | 3,47 | No disponible | Entrenado por el autor, no publicado como modelo |

## Limitaciones y advertencias

- Entrenado solo en las cuatro zonas de control alemanas con datos de 2024-2025; no se ha probado en otros paises ni zonas.
- Los objetivos son fracciones de capacidad instalada, calculada como el total diario del Marktstammdatenregister por zona; un cambio en la metodologia de capacidad afecta a la interpretacion de las salidas.
- La meteorologia es la media de unos pocos puntos de rejilla por zona, sin ponderar por la ubicacion real de la capacidad instalada.
- Solo se realizo una ejecucion de entrenamiento (una semilla); no se ha medido la dispersion entre ejecuciones.
- Los intervalos de cuantiles estan subcalibrados: la banda 10-90 % cubre aproximadamente el 70 % de los valores reales en lugar del 80 % nominal.
- El adaptador eolico es peor que LightGBM en CRPS y nRMSE, por lo que no se recomienda sustituir un modelo de gradient boosting por el en eolica sin revalidar.
- Los ficheros `.pt` son un formato propio del proyecto (no PEFT) y contienen codigo serializado: `torch.load` con `weights_only=False` ejecuta codigo pickle, por lo que solo deben cargarse desde este repositorio y verificando los SHA-256 publicados.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base y los datos de terceros (SMARD.de, Marktstammdatenregister, Open-Meteo) tienen sus propias condiciones de atribucion (CC BY 4.0 y dl-de/by-2-0).

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/immuaz/rfl-chronos2-lora
- Modelo base: https://huggingface.co/amazon/chronos-2
- Proyecto Renewable-Forecast-Live: https://github.com/muaz-usmani/Renewable-Forecast-Live
- Resultados completos: https://github.com/muaz-usmani/Renewable-Forecast-Live/blob/main/docs/results.md
- Open-Meteo (datos meteorologicos): https://open-meteo.com/
- Referencia de Open-Meteo: Zippenfenig, P. (2023). Open-Meteo.com Weather API. Zenodo. https://doi.org/10.5281/ZENODO.7970649
- Datos de generacion: Bundesnetzagentur | SMARD.de (CC BY 4.0)
- Capacidad instalada: Marktstammdatenregister, dl-de/by-2-0, https://www.govdata.de/dl-de/by-2-0
