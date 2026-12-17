# duj626/ants-ts-periodic

## Resumen

Ants TS Periodic es un repositorio de modelos de prediccion de series temporales de tipo periodico, desarrollado por el usuario duj626 dentro del proyecto Ants. No es una red neuronal preentrenada universal, sino un conjunto de 192 checkpoints especificos por tarea (cuatro configuraciones, cada una con 48 checkpoints) que cubren cuatro conjuntos de datos de desarrollo (ETTh1, ETTm1, Weather y Exchange), cuatro horizontes de prediccion (96, 192, 336 y 720 pasos) y tres pliegues cronologicos. La inferencia se realiza en NumPy puro, sin dependencias de frameworks de deep learning, lo que reduce drasticamente los requisitos de despliegue.

El modelo resuelve el problema de la prediccion de series temporales con estacionalidad, ofreciendo configuraciones con distintos compromisos entre error de prediccion, tamano del estado ajustado y tiempo de ajuste/evaluacion. La configuracion representativa de precision (Ants-TS-0001) alcanza un MSE relativo de 0,805901 frente al pronostico seasonal-naive especifico del conjunto de datos, con entre 40 y 237 numeros almacenados por tarea. Es relevante ahora porque demuestra que modelos pequenos con preprocesamiento guardado y estado ajustado compacto pueden competir con enfoques mas pesados en tareas de forecasting, con licencia Apache 2.0 y despliegue trivial en CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelos pequenos de forecasting periodico con preprocesamiento guardado; inferencia en NumPy (no es una red transformer ni MoE) |
| Parametros totales | No disponible como conteo de parametros; el estado ajustado almacena entre 30 y 237 numeros por tarea segun configuracion |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible; la ventana de lookback depende de la tarea (definida en el checkpoint) |
| Tipos de cuantizacion | No disponible; los ficheros `.npz` conservan la representacion original y la opcion `quant` de la especificacion fuente no implica un formato int4 empaquetado |
| Idiomas soportados | Ingles (etiqueta `en`); el modelo opera sobre series numericas, no texto |
| Licencia | Apache 2.0 |
| Formato de pesos | `.npz` (NumPy) con preprocesamiento guardado; inferencia offline |

## Arquitectura y entrenamiento

Ants TS Periodic no emplea una arquitectura de red neuronal profunda convencional. Se trata de un conjunto de modelos de forecasting periodico de tipo "small-models" que almacenan un estado ajustado compacto (entre 30 y 237 numeros por tarea) junto con el preprocesamiento (normalizacion por canal). Cada checkpoint se ajusta de forma independiente para una combinacion concreta de conjunto de datos, horizonte y pliegue cronologico, lo que da lugar a 48 tareas por configuracion y 192 checkpoints en total.

El entrenamiento se realizo mediante busqueda de configuraciones (rama E44c del proyecto Ants) con un presupuesto de 7.200 segundos de CPU por ejecucion. La seleccion de las configuraciones representativas (precision, compacta y equilibrada) es una curacion post-hoc transparente, no una hipotesis preregistrada; el corte de 30 segundos para la configuracion equilibrada se aplico a posteriori. El repositorio incluye tambien un checkpoint historico de la rama E44b (Ants-TS-0022) con 48 tareas y MSE relativo de 0,809205, mantenido fuera de la tabla de seleccion E44c por proceder de un estudio separado con flujo de propuestas distinto.

## Capacidades

- Prediccion de series temporales periodicas con horizontes de 96, 192, 336 y 720 pasos.
- Inferencia offline en NumPy puro, sin GPU ni frameworks de deep learning.
- Preprocesamiento guardado por checkpoint: normalizacion por canal y escalado segun la implementacion de referencia archivada.
- Seleccion de checkpoint por conjunto de datos, horizonte y pliegue cronologico mediante la API `list_tasks` y `load_task`.
- Mapeo explicito de canales de entrada mediante el argumento `channels`, que asocia cada fila de la ventana a su canal de normalizacion guardado.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues de texto; su dominio es exclusivamente numerico y de series temporales.
- No dispone de modo de razonamiento (thinking) ni capacidades de vision o audio.

## Casos de uso

- Prediccion de demanda energetica: usar los checkpoints de ETTh1 y ETTm1 para pronosticar consumo electrico a horizontes de 96 a 720 pasos, aprovechando el preprocesamiento guardado para normalizar las series por canal sin reentrenar.
- Planificacion de carga en centros de datos: aplicar los checkpoints de Weather para anticipar variables ambientales que afectan a la refrigeracion, con inferencia en CPU que cabe en el mismo servidor de monitorizacion.
- Analisis financiero de series de exchange: emplear los checkpoints de Exchange para pronosticar tipos de cambio a corto y medio plazo, con la configuracion compacta (Ants-TS-0002) cuando el almacenamiento del estado ajustado sea critico.
- Prototipado rapido de pipelines de forecasting: integrar la API de NumPy en notebooks o scripts de evaluacion para comparar horizontes y pliegues sin instalar PyTorch ni descargar los conjuntos de datos de entrenamiento.
- Sistemas embebidos y edge computing: desplegar la configuracion compacta (30-162 numeros almacenados por tarea) en dispositivos con memoria limitada donde no cabe un modelo de deep learning.
- Investigacion reproducible en forecasting: utilizar los 192 checkpoints y el archivo de resultados experimentales como linea base para estudiar el compromiso entre error, tamano del estado y tiempo de ajuste.
- Monitorizacion industrial de sensores: mapear cada sensor a un canal con `channels` y generar predicciones por lotes con `model.predict`, siempre que las series compartan la distribucion de entrenamiento del checkpoint.

## Benchmarks y rendimiento

| Configuracion | Rol representativo | MSE relativo de desarrollo | Numeros almacenados por tarea | Tiempo de etapa completo |
|---|---|---:|---:|---:|
| Ants-TS-0001 | Precision | 0,805901 | 40-237 | 61,93 s |
| Ants-TS-0002 | Compacta | 0,817862 | 30-162 | 30,68 s |
| Ants-TS-0003 | Equilibrada | 0,808320 | 40-237 | 27,72 s |
| Ants-TS-0022 (E44b) | Historica | 0,809205 | 42-252 | No disponible |

La metrica de referencia es el MSE relativo frente al pronostico seasonal-naive especifico del conjunto de datos, agregado geometricamente con igual peso por familia de origen (ETT cuenta como una sola familia). Los datos proceden de una comparacion de busqueda de desarrollo (E44c), no de una certificacion en benchmark retenido. El tiempo de etapa registrado cubre el ajuste y la evaluacion de las 48 tareas completas, no la latencia de inferencia.

## Requisitos de hardware

- VRAM: no se requiere GPU; la inferencia es en NumPy sobre CPU.
- GPU recomendadas: ninguna; el modelo no usa aceleracion GPU.
- Cabe en cualquier CPU consumer, incluidos dispositivos embebidos, dado el tamano del estado ajustado (30-237 numeros por tarea).
- Opciones de despliegue: Python con NumPy y el modulo `inference` incluido en el repositorio; descarga mediante Hugging Face CLI con revision fija. No aplica vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el tiempo de etapa registrado (27,72-61,93 s) corresponde al ajuste y evaluacion de las 48 tareas, no a la inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ants TS Periodic | Estado ajustado de 30-237 numeros por tarea | Lookback por tarea (no disponible) | MSE relativo 0,805901-0,817862 en desarrollo | Apache 2.0 | Hugging Face |
| Ants TS Tiny AR | No disponible | No disponible | No disponible | No disponible | Hugging Face (duj626/ants-ts-tiny-ar) |
| Seasonal-naive (referencia) | 0 | No aplica | Referencia base (MSE relativo 1,0) | No aplica | Implementacion trivial |

No se dispone de datos de benchmarks de modelos de terceros en la informacion proporcionada para establecer una comparativa cuantitativa adicional.

## Limitaciones y advertencias

- No es un modelo preentrenado universal: cada checkpoint esta ajustado a un conjunto de datos, horizonte y pliegue concretos; pasar series del mundo real no relacionadas no garantiza rendimiento de transferencia.
- La evaluacion E44c es una comparacion de busqueda de desarrollo, no una certificacion en benchmark retenido; la seleccion de configuraciones representativas es una curacion post-hoc.
- El MSE relativo se mide frente a seasonal-naive, no frente a modelos de deep learning de referencia.
- La opcion `quant` de la especificacion fuente no implica un formato int4 empaquetado; los `.npz` conservan la representacion original.
- El tiempo de etapa registrado (27,72-61,93 s) no es latencia de inferencia ni coste total de descubrimiento del modelo.
- El checkpoint historico E44b (Ants-TS-0022) procede de un estudio separado y no constituye una replicacion independiente ni una entrada de leaderboard cruzado.
- El modelo solo procesa series numericas; no tiene capacidades de texto, vision, audio ni razonamiento.
- La licencia Apache 2.0 permite uso comercial, pero la idoneidad en produccion depende de validar el checkpoint concreto contra la distribucion de datos del usuario.
- Los archivos de checkpoint con preservacion parcial (diez endpoints revisados) no son completamente recuperables; consultar `SELECTION.json`.

## Enlaces

- Hugging Face: https://huggingface.co/duj626/ants-ts-periodic
- Repositorio Ants: https://github.com/p-to-q/ants
- Resultados experimentales: https://huggingface.co/datasets/duj626/ants-forecasting-experiment-results
- Ants TS Tiny AR: https://huggingface.co/duj626/ants-ts-tiny-ar
- Checkpoint historico Ants-TS-0022: https://huggingface.co/duj626/ants-ts-periodic/tree/fd9b1ba38ac7b49e1cd08608f6aadb6103893313/models/Ants-TS-0022
- Linaje E44b: https://huggingface.co/duj626/ants-ts-periodic/blob/fd9b1ba38ac7b49e1cd08608f6aadb6103893313/lineage/E44b/README.md
