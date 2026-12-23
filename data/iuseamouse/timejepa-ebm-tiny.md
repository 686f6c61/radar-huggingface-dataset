# IUseAMouse/TimeJEPA-EBM-tiny

## Resumen

TimeJEPA-EBM-tiny es un modelo de series temporales desarrollado por el usuario independiente IUseAMouse, publicado bajo el identificador `IUseAMouse/TimeJEPA-EBM-tiny`. Se trata de un Joint Embedding Predictive Architecture (JEPA) preentrenado sobre 15,85 mil millones de observaciones de series temporales publicas y leido como un energy-based model: dada una ventana de contexto y un futuro candidato, devuelve una energia escalar baja cuando el futuro es plausible para ese contexto. No genera predicciones, las evalua.

El modelo tiene 1.135.717 parametros (aproximadamente 1,1 millones) y fue entrenado por una sola persona en tres RTX 3090, fuera de cualquier laboratorio o empresa. Su relevancia actual radica en que convierte un predictor puntual en un predictor probabilistico sin entrenamiento adicional: un proponente genera candidatos, el energy-based model los puntua y los candidatos ponderados se leen como cuantiles. Ademas, su encoder congelado obtiene resultados competitivos en la evaluacion CAFE de lectura del estado de sistemas fisicos, ocupando la octava posicion de un ranking publico con solo 1,1 millones de parametros.

La licencia es Apache 2.0, el formato de pesos es safetensors y la libreria asociada es `timejepa`. El pipeline declarado en el Hub es `time-series-forecasting`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Joint Embedding Predictive Architecture (JEPA) con encoder y predictor, leida como energy-based model |
| Parametros totales | 1.135.717 (aproximadamente 1,1 M); el encoder solo supone unos 0,6 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (la model card menciona ventanas de 512 valores por canal en la evaluacion CAFE) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (modelo de series temporales, no de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Libreria | timejepa |
| Pipeline | time-series-forecasting |
| Tamano del repo | 0,0 GB (repo pequeno, pesos de 1,1 M) |
| Checkpoint publicado | `timejepa_lotsa_tiny_v3/pretrain_True/epoch01_valloss0.6420` |
| Datos de entrenamiento | 15,85 mil millones de observaciones de series temporales publicas, un epoch y el inicio de un segundo |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura JEPA: un encoder embebe una ventana de la serie patch a patch, y un predictor, a partir de los embeddings de un contexto, produce los embeddings de los patches siguientes. El preentrenamiento acerca los embeddings predichos a los embeddings de la continuacion verdadera. Ese objetivo convierte al modelo congelado en una funcion de energia sobre pares (contexto, futuro): E(x, y) = 1 - cos(pred(enc(x)), enc(y)). El candidato se codifica por separado con las estadisticas de normalizacion del contexto, y se compara con lo que el predictor esperaba.

No hay entrenamiento especifico para la tarea de juicio: el checkpoint liberado es el checkpoint de preentrenamiento tal cual se guardo (`epoch01_valloss0.6420`, 1,1 M de parametros, un epoch del corpus y el comienzo de un segundo). El entrenamiento se realizo en tres RTX 3090. No se dispone de informacion sobre la composicion detallada del dataset, el uso de RLHF o DPO (no aplica en un modelo de series temporales) ni sobre innovaciones adicionales como decodificacion especulativa o attention linear.

## Capacidades

- Evaluacion de plausibilidad de futuros candidatos: devuelve una energia escalar baja cuando el futuro es plausible dado el contexto.
- Ranking de futuros verdaderos frente a alternativas generadas por bootstrap: el rango normalizado del futuro verdadero bajo E es 0,219 frente a 0,500 de un juez aleatorio.
- Conversion de un predictor puntual en probabilistico sin entrenamiento: un proponente genera candidatos, el juez los puntua y los ponderados se leen como cuantiles.
- Identificacion de la direccion temporal (flecha del tiempo): en un termostato simulado, separa un futuro de su inversion temporal con AUC de 0,808, y una respuesta invertida a una accion con AUC de 0,935.
- Verificacion con capacidad de descartar al proponente: ante un proponente sesgado, el juez desplaza su masa hacia el centro alternativo del pool.
- Lectura del estado de sistemas fisicos con el encoder congelado: clasificacion (19 datasets), identificacion de anomalias (12) y prediccion de eventos (15) mediante una cabeza pequena entrenada sobre los embeddings.
- No soporta generacion de texto, codigo, matematicas, vision, audio, tool calling ni razonamiento multi-paso en el sentido de los LLM: es un modelo especifico de series temporales.

## Casos de uso

- Prediccion probabilistica de demanda electrica: se usa un proponente (por ejemplo TTM-R3) para generar un pronostico puntual, se recentra y se rodea de innovaciones estacionales bootstrapeadas para formar un pool de candidatos, y TimeJEPA-EBM los puntua para leer cuantiles. En la configuracion horaria de electricidad el juez obtiene un rango de 0,036, su mejor resultado.
- Mejora de pronosticos de largo horizonte en multiples dominios: en el benchmark Nixtla long-horizon, con TTM-R3 como proponente, la weighted quantile loss frente a seasonal naive baja de 0,88 a 0,77 en ettm1, de 0,81 a 0,72 en ettm2, de 0,85 a 0,71 en etth1, de 0,95 a 0,78 en etth2, de 0,63 a 0,64 en weather y de 0,88 a 0,78 en exchange.
- Evaluacion de escenarios en GIFT-Eval: sobre 97 configuraciones con 150 instancias cada una, el CRPS del pronostico puntual colapsado baja de 0,7258 a 0,6732 al anadir el juez.
- Deteccion de anomalias en series de sensores: el encoder congelado, con una cabeza pequena, obtiene 0,6351 en identificacion de anomalias dentro de la evaluacion CAFE, aplicable a turbinas eolicas, brazos roboticos, naves espaciales y rios.
- Clasificacion de estados fisicos a partir de series: con 512 valores por canal y una sola pasada forward, el encoder alcanza 0,8154 en clasificacion en CAFE, util para monitorizacion industrial.
- Prediccion de eventos en series temporales: el encoder obtiene 0,7307 en prediccion de eventos en CAFE, el mejor resultado de su fila en esa metrica, adecuado para mantenimiento predictivo.
- Verificacion de pronosticos en produccion: dado un pool de candidatos de un sistema de forecasting, el juez puede filtrar o reponderar los candidatos antes de emitir cuantiles, actuando como verificador que puede descartar al proponente si esta sesgado.

## Benchmarks y rendimiento

Ranking del futuro verdadero entre 34 candidatos (32 block bootstraps del pasado de la serie, seasonal naive y la verdad), medido en checkpoints congelados sin entrenamiento posterior:

| Checkpoint | Rango del futuro verdadero |
|---|---|
| Azar | 0,500 |
| TimeJEPA-EBM | 0,219 |
| Mismos pesos tras finetuning como predictor | 0,349 |

En el checkpoint liberado (seis configuraciones de GIFT-Eval, 100 instancias cada una, medido el 2026-10-12), la verdad cae en el top 20 % de los candidatos el 63 % de las veces, y la energia correlaciona 0,35 con el error absoluto medio de cada candidato. El juez es mas fuerte en electricidad horaria (rango 0,036) y mas debil en solar de 10 minutos (0,477).

Conversion de predictor puntual a probabilistico con TTM-R3 como proponente:

| Proponente | Benchmark | Solo proponente | + TimeJEPA-EBM |
|---|---|---|---|
| TTM-R3 | Nixtla long-horizon (ettm1 / ettm2 / etth1 / etth2 / weather / exchange) | 0,88 / 0,81 / 0,85 / 0,95 / 0,63 / 0,88 | 0,77 / 0,72 / 0,71 / 0,78 / 0,64 / 0,78 |
| TTM-R3 | GIFT-Eval, 97 configuraciones, 150 instancias, CRPS del pronostico puntual colapsado | 0,7258 | 0,6732 |

Evaluacion CAFE con encoder congelado (media de clasificacion C, identificacion de anomalias A y prediccion de eventos FE):

| Rango | Modelo | Parametros | CAFE | C | A | FE |
|---|---|---|---|---|---|---|
| 1 | Kabosu-0.6M | 0,62 M | 0,7482 | 0,8400 | 0,6715 | 0,7330 |
| 2 | ci-proto | 167 M | 0,7456 | 0,8427 | 0,6598 | 0,7342 |
| 3 | Saturn-20M | 20,8 M | 0,7433 | 0,8408 | 0,6592 | 0,7299 |
| 4 | Saturn-10M | 10,6 M | 0,7408 | 0,8381 | 0,6593 | 0,7249 |
| 5 | Saturn-1M | 0,97 M | 0,7337 | 0,8244 | 0,6549 | 0,7219 |
| 6 | Chronos-2 | 119,5 M | 0,7328 | 0,8349 | 0,6428 | 0,7208 |
| 7 | Mantis | 8,1 M | 0,7286 | 0,8376 | 0,6545 | 0,6936 |
| 8 | TimeJEPA-EBM | 1,1 M | 0,7271 | 0,8154 | 0,6351 | 0,7307 |
| 9 | Tafsut-Synth | 102,9 M | 0,7142 | 0,8321 | 0,6285 | 0,6820 |
| 10 | NuTime | 1,2 M | 0,7097 | 0,8237 | 0,6501 | 0,6553 |
| 11 | TiRex-2 | 82,5 M | 0,7067 | 0,8351 | 0,6327 | 0,6524 |
| 12 | Timestral-209M | 209,3 M | 0,7014 | 0,8343 | 0,6304 | 0,6396 |
| 13 | t0 | 255,6 M | 0,7003 | 0,8185 | 0,6271 | 0,6554 |
| 16 | Timestral-5M | 5,2 M | 0,6947 | 0,8200 | 0,6114 | 0,6528 |
| 18 | TimesFM-3 | 330,7 M | 0,6862 | 0,8145 | 0,6226 | 0,6214 |

Los numeros de GIFT-Eval son comparaciones emparejadas sobre las mismas ventanas, no numeros de leaderboard: el harness limita cada configuracion a 150 instancias y usa el seasonal naive local.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 1,1 M de parametros en safetensors, el peso en fp32 ronda los 4,5 MB, por lo que cabe en cualquier GPU consumer y en CPU.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) es mas que suficiente; tambien se entreno en RTX 3090. En hardware de datacenter (A100, H100) no hay ventaja practica por el tamano del modelo.
- Cabe en GPU consumer: si, en practicamente todas, incluidas integradas.
- Opciones de despliegue: la libreria `timejepa` es la via natural; no se dispone de informacion sobre soporte en vLLM, llama.cpp, Ollama o TGI (son herramientas orientadas a LLM y no aplican directamente).
- Latencia y throughput estimados: no disponibles. La model card indica que el encoder se evalua en una sola pasada forward con 512 valores por canal, lo que sugiere latencias muy bajas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento CAFE | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TimeJEPA-EBM-tiny | 1,1 M | No disponible (512 valores por canal en CAFE) | 0,7271 (rango 8) | Apache 2.0 | Hugging Face |
| Kabosu-0.6M | 0,62 M | No disponible | 0,7482 (rango 1) | No disponible | No disponible |
| Saturn-1M | 0,97 M | No disponible | 0,7337 (rango 5) | No disponible | No disponible |
| Chronos-2 | 119,5 M | No disponible | 0,7328 (rango 6) | No disponible | No disponible |
| NuTime | 1,2 M | No disponible | 0,7097 (rango 10) | No disponible | No disponible |
| TimesFM-3 | 330,7 M | No disponible | 0,6862 (rango 18) | No disponible | No disponible |

La comparativa se limita a los datos de CAFE publicados en la model card. En esa tabla, TimeJEPA-EBM-tiny compite con modelos de hasta 330,7 M de parametros y supera a TimesFM-3, Timestral-209M y t0 con dos ordenes de magnitud menos de parametros, aunque queda por detras de Kabosu-0.6M y Saturn-1M. No se dispone de datos de contexto, licencia ni disponibilidad de los modelos comparados fuera de lo indicado.

## Limitaciones y advertencias

- El modelo no genera predicciones: solo evalua la plausibilidad de futuros candidatos. Requiere un proponente externo para producir pronosticos.
- El finetuning como predictor degrada la capacidad de juicio: el mismo checkpoint finetuneado baja el rango del futuro verdadero de 0,219 a 0,349. El predictor y el juez son dos checkpoints distintos.
- En GIFT-Eval, la ganancia en CRPS se paga con un aumento del 3,8 % en el error de la mediana (MASE) y el intervalo del 80 % cubre 0,62 de los resultados frente al 0,80 nominal.
- El juez es debil en solar de 10 minutos (rango 0,477, practicamente aleatorio) y fuerte en electricidad horaria (rango 0,036); el rendimiento depende fuertemente del dominio.
- Los numeros de GIFT-Eval son comparaciones emparejadas con un harness limitado a 150 instancias y seasonal naive local, no numeros de leaderboard.
- El checkpoint liberado es el de preentrenamiento, con un epoch del corpus y el inicio de un segundo; no es un modelo finetuneado para ninguna tarea concreta.
- Algunas mediciones (AUC de la flecha del tiempo, respuesta invertida a una accion) corresponden a linajes anteriores de preentrenamiento con la misma arquitectura y corpus mixto, no al checkpoint liberado.
- No hay informacion sobre sesgos, riesgos de alucinacion en el sentido de LLM (no aplica), ni sobre restricciones adicionales de licencia mas alla de Apache 2.0.
- El modelo fue entrenado por una sola persona fuera de un laboratorio; la documentacion y el soporte comunitario son limitados (0 likes, 80 descargas en el momento de la consulta).

## Enlaces

- Hugging Face: https://huggingface.co/IUseAMouse/TimeJEPA-EBM-tiny
- CAFE (evaluacion del encoder congelado): https://github.com/Forgis-Labs/CAFE
