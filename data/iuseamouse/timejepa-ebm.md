# IUseAMouse/TimeJEPA-EBM

## Resumen

TimeJEPA-EBM es un modelo de arquitectura de prediccion conjunta por embeddings (JEPA) entrenado sobre 15.850 millones de observaciones de series temporales publicas y utilizado como modelo basado en energia (EBM). Dado un contexto y un futuro candidato, devuelve una energia escalar: baja cuando el futuro es plausible para ese contexto. No genera predicciones, las evalua. Lo desarrolla IUseAMouse, un autor individual, entrenado con tres RTX 3090 fuera de cualquier laboratorio o empresa.

Con 1,1 millones de parametros (1.135.717 segun los metadatos del Hub) y licencia Apache 2.0, el checkpoint publicado es el de preentrenamiento sin ajuste posterior para la tarea de juicio. Su relevancia practica es doble: por un lado, convierte un predictor puntual en probabilistico sin entrenamiento adicional, puntuando un conjunto de candidatos generados por otro modelo; por otro, su encoder congelado (0,6M de parametros) sirve como extractor de caracteristicas para clasificacion, identificacion de anomalias y prediccion de eventos en series fisicas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | JEPA (Joint Embedding Predictive Architecture) con encoder y predictor sobre parches de series temporales |
| Parametros totales | 1.135.717 (encoder ~0,6M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (ventana de parches; en CAFE se usan 512 valores por canal) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo numerico, no linguistico) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El encoder embebe una ventana de la serie parche a parche; el predictor, a partir de los embeddings de un contexto, produce los embeddings de los parches siguientes. El preentrenamiento acerca los embeddings predichos a los del futuro real, lo que convierte al modelo congelado en una funcion de energia sobre pares (contexto, futuro): E(x, y) = 1 - cos(pred(enc(x)), enc(y)). El candidato se codifica por separado usando las estadisticas de normalizacion del contexto, convencion de entrenamiento de estos checkpoints.

Se entrenó durante un epoch del corpus y el inicio de un segundo (checkpoint `epoch01_valloss0.6420`, tiny v3), sobre 15,85 mil millones de observaciones de series temporales publicas. No hay RLHF ni DPO: el modelo es el checkpoint de preentrenamiento tal cual se guardo, sin entrenamiento especifico para la tarea de juicio. La model card menciona un componente posterior llamado CAFE, cuya lectura se eligio en validacion entre tres niveles y el ultimo parche.

## Capacidades

- Puntuacion de plausibilidad: devuelve una energia escalar para pares (contexto, futuro candidato), util para ranking y verificacion.
- Ranking de futuros: ordena el futuro verdadero por encima de alternativas generadas por bootstrap de bloques del propio pasado y del naive estacional.
- Conversion de predictor puntual a probabilistico sin entrenamiento: propone candidatos con un modelo externo, los puntua y lee cuantiles ponderados.
- Deteccion de la direccion del tiempo: separa un futuro de su inversion temporal (AUC 0,808 en un termostato simulado) y responde a acciones invertidas (AUC 0,935).
- Verificacion de propuestas: con un proponente sesgado, desplaza la masa hacia el centro alternativo del conjunto de candidatos.
- Encoder congelado como extractor de caracteristicas: clasificacion, identificacion de anomalias y prediccion de eventos en series fisicas.
- No soporta tool calling, agentes, vision, audio ni capacidades multilingues: es un modelo numerico de series temporales.

## Casos de uso

- Pronostico probabilistico sobre un predictor existente: se usa un modelo como TTM-R3 para proponer un conjunto de futuros, TimeJEPA-EBM los puntua y se leen cuantiles ponderados. En Nixtla long-horizon mejora la perdida de cuantil ponderada frente al naive estacional en seis datasets (por ejemplo 0,88 a 0,77 en ettm1 y 0,95 a 0,78 en etth2).
- Evaluacion de escenarios en energia electrica: el juicio es mas fuerte en electricidad horaria (rank 0,036), por lo que es adecuado para puntuar escenarios de demanda o generacion frente a alternativas generadas por bootstrap.
- Control y verificacion en sistemas fisicos simulados: dado un proponente de acciones, el modelo puntua futuros y puede detectar respuestas invertidas a una accion (AUC 0,935 en el termostato simulado).
- Clasificacion de series con encoder congelado: con la cabeza pequena de CAFE sobre los embeddings, alcanza 0,8154 en clasificacion sobre 19 datasets, en una pasada y 512 valores por canal.
- Identificacion de anomalias en activos industriales: el encoder congelado se evalua en 12 datasets de identificacion de anomalias (0,6351 en CAFE), aplicable a turbinas eolicas, brazos robot o rios.
- Prediccion de eventos en series: 0,7307 en la tarea de prediccion de eventos de CAFE sobre 15 datasets, el mejor resultado de esa subtarea en la comparativa publicada.
- Filtrado de candidatos en pipelines de forecasting: antes de agregar o servir predicciones, se descartan los futuros con energia alta frente al contexto, reduciendo el riesgo de escenarios implausibles.

## Benchmarks y rendimiento

Ranking del futuro verdadero entre 34 candidatos (32 bootstraps de bloques, naive estacional y verdad), rank normalizado medio; 0,50 es un juez aleatorio:

| Checkpoint | Rank del futuro verdadero |
|---|---|
| Azar | 0,500 |
| TimeJEPA-EBM | 0,219 |
| Mismos pesos ajustados como predictor | 0,349 |

En el checkpoint publicado (seis configuraciones de GIFT-Eval, 100 instancias cada una, medido el 2026-10-12), la verdad cae en el top 20 % de candidatos el 63 % de las veces y la energia correlaciona 0,35 con el error absoluto medio de cada candidato. Mejor en electricidad horaria (rank 0,036) y peor en solar de 10 minutos (0,477).

Predictor puntual convertido en probabilistico:

| Proponente | Benchmark | Solo proponente | + TimeJEPA-EBM | Checkpoint |
|---|---|---|---|---|
| TTM-R3 | Nixtla long-horizon (ettm1 / ettm2 / etth1 / etth2 / weather / exchange) | 0,88 / 0,81 / 0,85 / 0,95 / 0,63 / 0,88 | 0,77 / 0,72 / 0,71 / 0,78 / 0,64 / 0,78 | publicado |
| TTM-R3 | GIFT-Eval, 97 configuraciones, 150 instancias, CRPS del pronostico puntual colapsado | 0,7258 | 0,6732 | publicado |

Comparativa CAFE con encoder congelado (media de clasificacion C, anomalias A y eventos FE):

| Modelo | Parametros | CAFE | C | A | FE |
|---|---|---|---|---|---|
| Saturn-20M | 20,8M | 0,7433 | 0,8408 | 0,6592 | 0,7299 |
| Saturn-10M | 10,6M | 0,7408 | 0,8381 | 0,6593 | 0,7249 |
| Saturn-1M | 0,97M | 0,7337 | 0,8244 | 0,6549 | 0,7219 |
| Chronos-2 | 119,5M | 0,7328 | 0,8349 | 0,6428 | 0,7208 |
| ci-proto | 167M | 0,7307 | 0,8393 | 0,6411 | 0,7118 |
| Mantis | 8,1M | 0,7286 | 0,8376 | 0,6545 | 0,6936 |
| TimeJEPA-EBM | 1,1M | 0,7271 | 0,8154 | 0,6351 | 0,7307 |
| Tafsut-Synth | 102,9M | 0,7142 | 0,8321 | 0,6285 | 0,6820 |
| NuTime | 1,2M | 0,7097 | 0,8237 | 0,6501 | 0,6553 |
| TiRex-2 | 82,5M | 0,7067 | 0,8351 | 0,6327 | 0,6524 |
| Timestral-209M | 209,3M | 0,7014 | 0,8343 | 0,6304 | 0,6396 |
| Timestral-5M | 5,2M | 0,6947 | 0,8200 | 0,6114 | 0,6528 |
| TimesFM-3 | 330,7M | 0,6862 | 0,8145 | 0,6226 | 0,6214 |

Intervalo de confianza al 95 % de TimeJEPA-EBM en CAFE: [0,7224, 0,7320]. Las cifras de los demas modelos son las del propio benchmark en el commit `a3bfe49`; las de TimeJEPA-EBM se obtuvieron con el mismo codigo sobre los mismos 46 datasets.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en fp32 para los 1,1M de parametros; en la practica el cuello de botella es el tamano del conjunto de candidatos, no los pesos.
- GPU recomendadas: cualquier GPU consumer sirve; el modelo se entreno en tres RTX 3090, pero la inferencia cabe en GPUs de gama baja o incluso en CPU.
- Cabe en cualquier GPU consumer y en CPU.
- Despliegue: libreria `timejepa` (library_name declarado); no hay informacion sobre soporte en vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | CAFE | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TimeJEPA-EBM | 1,1M | Juez EBM y encoder | 0,7271 | Apache 2.0 | Hugging Face |
| Saturn-1M | 0,97M | Forecast y representacion | 0,7337 | No disponible | No disponible |
| Chronos-2 | 119,5M | Forecast | 0,7328 | No disponible | No disponible |
| Mantis | 8,1M | Forecast y representacion | 0,7286 | No disponible | No disponible |
| NuTime | 1,2M | Representacion de series | 0,7097 | No disponible | No disponible |
| TimesFM-3 | 330,7M | Forecast | 0,6862 | No disponible | No disponible |

TimeJEPA-EBM no compite en generacion de pronosticos: su funcion es puntuar. Frente a los modelos de la tabla, su ventaja es el mejor resultado en prediccion de eventos (FE 0,7307) y un coste de parametros de un orden de magnitud menor que Chronos-2 o TimesFM-3.

## Limitaciones y advertencias

- No genera predicciones: solo devuelve una energia para un par (contexto, futuro). Requiere un proponente externo para producir candidatos.
- El ajuste como predictor degrada el juicio: el mismo run ajustado baja el rank de 0,219 a 0,349; juez y predictor son checkpoints distintos.
- En GIFT-Eval la ganancia en CRPS se paga con un aumento del 3,8 % en el error de la mediana (MASE) y una cobertura del intervalo del 80 % de 0,62 frente al 0,80 nominal.
- Las cifras de GIFT-Eval son comparaciones emparejadas sobre las mismas ventanas, no numeros de leaderboard: el harness limita cada configuracion a 150 instancias y usa el naive estacional local.
- El juicio es debil en solar de 10 minutos (rank 0,477, cerca del azar) y fuerte en electricidad horaria (rank 0,036).
- Entrenado por una sola persona en tres RTX 3090; no hay informacion sobre sesgos del corpus ni sobre composicion detallada del dataset.
- La licencia Apache 2.0 permite uso comercial, pero no se documentan garantias ni soporte.
- El modelo es numerico: no tiene capacidades linguisticas, de vision ni de audio.

## Enlaces

- Hugging Face: https://huggingface.co/IUseAMouse/TimeJEPA-EBM
- CAFE (benchmark de representaciones de series temporales): https://github.com/Forgis-Labs/CAFE
