# IUseAMouse/TimeJEPA-EBM

## Resumen

TimeJEPA-EBM es un modelo de series temporales desarrollado por el usuario independiente IUseAMouse (sin afiliación a laboratorio o empresa) y publicado en Hugging Face bajo licencia Apache 2.0. Se trata de una arquitectura de embeddings predictivos conjuntos (JEPA) de 1,1 millones de parámetros, preentrenada sobre 15.850 millones de observaciones de series temporales públicas, que se utiliza como modelo basado en energía: dada una ventana de contexto y un futuro candidato, devuelve una energía escalar baja cuando el futuro es plausible para ese contexto. No genera predicciones, sino que evalúa y ordena candidatos.

Su relevancia radica en que, sin entrenamiento adicional, convierte un predictor puntual en uno probabilístico: un modelo proponente genera un conjunto de futuros candidatos, TimeJEPA-EBM los puntúa y los candidatos ponderados se leen como cuantiles. Además, su codificador congelado (0,6 M de parámetros) obtiene resultados competitivos en la evaluación CAFE de lectura del estado de sistemas físicos, ocupando la octava posición entre modelos de hasta 330 M de parámetros.

El checkpoint publicado corresponde al preentrenamiento bruto (`epoch01_valloss0.6420`), entrenado por una sola persona en tres RTX 3090, y no ha sido ajustado específicamente para la tarea de juicio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | JEPA (Joint Embedding Predictive Architecture) con codificador por parches y predictor de embeddings |
| Parametros totales | 1.135.717 (1,1 M); el codificador supone 0,6 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; tamano del repo 0,0 GB) |
| Idiomas soportados | no aplica (modelo de series temporales; el campo de idiomas no esta disponible) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura JEPA: un codificador embebe una ventana de serie temporal parche a parche y un predictor, a partir de los embeddings del contexto, produce los embeddings de los parches siguientes. El preentrenamiento aproxima los embeddings predichos a los del futuro real, lo que convierte al modelo congelado en una función de energía sobre pares (contexto, futuro): E(x, y) = 1 - cos(pred(enc(x)), enc(y)). El candidato se codifica por separado usando las estadísticas de normalización del contexto, convención de entrenamiento de estos checkpoints.

El entrenamiento se realizó sobre 15.850 millones de observaciones de series temporales públicas, durante una época completa y el inicio de una segunda, en tres RTX 3090. No se aplicó RLHF ni DPO, y el checkpoint liberado es el de preentrenamiento tal cual se guardó (`epoch01_valloss0.6420`), sin entrenamiento posterior para la tarea de juicio. El ajuste fino como predictor degrada la capacidad de juicio (el rango normalizado de la verdad pasa de 0,219 a 0,349), por lo que el predictor y el juez son checkpoints distintos.

## Capacidades

- Puntuación de futuros candidatos: dada una ventana de contexto y un futuro candidato, devuelve una energía escalar; cuanto menor, más plausible.
- Ordenación de candidatos: con 34 futuros construidos (32 block bootstraps del pasado, naive estacional y la verdad), el rango normalizado medio de la verdad es 0,219 frente a 0,500 de un juez aleatorio.
- Conversión de predictor puntual en probabilístico sin entrenamiento: recibe una propuesta, la recentra, la rodea de innovaciones estacionales bootstrap y puntúa el conjunto para leer cuantiles ponderados.
- Sensibilidad a la dirección del tiempo: en un termostato simulado separa un futuro de su inversión temporal con AUC 0,808 y detecta respuesta invertida a una acción con AUC 0,935 (misma arquitectura, linaje anterior).
- Lectura del estado de sistemas físicos con el codificador congelado: clasificación, identificación de anomalías y predicción de eventos sobre aerogeneradores, brazos robóticos, naves espaciales y ríos (evaluación CAFE).
- Capacidad de verificación sobre un proponente sesgado: el juez desplaza su masa hacia el centro alternativo del conjunto de candidatos.
- No soporta tool calling, agentes, visión, audio ni generación de texto; no es un modelo de lenguaje.

## Casos de uso

- Pronóstico probabilístico con modelos puntuales existentes: se toma un predictor como TTM-R3, se genera un conjunto de candidatos con innovaciones bootstrap y TimeJEPA-EBM los puntúa para producir cuantiles; en GIFT-Eval (97 configuraciones) el CRPS baja de 0,7258 a 0,6732 sin reentrenar.
- Verificación de pronósticos en producción: dado un pronóstico y su contexto histórico, el modelo asigna una energía que permite descartar predicciones atípicas o inconsistentes antes de servirlas a un sistema de decisión.
- Detección de anomalías en series industriales: el codificador congelado, con una cabeza pequeña, identifica anomalías (puntuación A de 0,6351 en CAFE) en datos de aerogeneradores, brazos robóticos o ríos.
- Clasificación de estados físicos: con una cabeza ligera sobre los embeddings del codificador se clasifican registros de sistemas físicos (puntuación C de 0,8154 en CAFE, 19 conjuntos de datos).
- Predicción de eventos en series temporales: el codificador permite anticipar eventos (puntuación FE de 0,7307 en CAFE, 15 conjuntos de datos), útil en mantenimiento predictivo.
- Selección entre múltiples modelos proponentes: al puntuar candidatos de varios predictores con la misma función de energía, se pueden ponderar y combinar sus salidas en un único pronóstico probabilístico.
- Evaluación de la calidad de datos históricos: la energía sobre pares (contexto, futuro) sirve para medir la coherencia temporal de segmentos de una serie y detectar cortes, reinicios o errores de registro.

## Benchmarks y rendimiento

| Prueba | Resultado |
|---|---|
| Rango normalizado de la verdad entre 34 candidatos (azar = 0,500) | 0,219 |
| Mismo checkpoint ajustado como predictor | 0,349 |
| Verdad en el top 20 % de candidatos (6 configuraciones GIFT-Eval, 100 instancias) | 63 % |
| Correlación de la energía con el error absoluto medio del candidato | 0,35 |
| Mejor caso: electricidad horaria | rango 0,036 |
| Peor caso: solar a 10 minutos | rango 0,477 |
| AUC separación futuro vs inversión temporal (termostato simulado) | 0,808 |
| AUC respuesta invertida a una acción | 0,935 |

Conversión de predictor puntual en probabilístico (pérdida de cuantil ponderada frente a naive estacional, Nixtla long-horizon, TTM-R3 como proponente):

| Dataset | Proponente solo | + TimeJEPA-EBM |
|---|---|---|
| ettm1 | 0,88 | 0,77 |
| ettm2 | 0,81 | 0,72 |
| etth1 | 0,85 | 0,71 |
| etth2 | 0,95 | 0,78 |
| weather | 0,63 | 0,64 |
| exchange | 0,88 | 0,78 |

En GIFT-Eval (97 configuraciones, 150 instancias cada una), el CRPS del pronóstico puntual colapsado baja de 0,7258 a 0,6732. El coste es un aumento del 3,8 % en el error de la mediana (MASE) y una cobertura del intervalo del 80 % de 0,62 frente al 0,80 nominal. Estas cifras son comparaciones emparejadas en las mismas ventanas, no resultados de leaderboard.

Evaluación CAFE del codificador congelado (media de clasificación, anomalías y eventos):

| Puesto | Modelo | Parámetros | CAFE | C | A | FE |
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

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32; el modelo tiene 1,1 M de parámetros y el repositorio ocupa 0,0 GB.
- GPU recomendadas: cualquier GPU, incluida una RTX 3090 (la usada en entrenamiento) o inferiores; no requiere GPU de datacenter.
- Cabe en GPU de consumo: sí, en cualquier GPU moderna con más de 1 GB de VRAM; también es viable en CPU.
- Opciones de despliegue: la librería `timejepa` referenciada en la model card; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a series temporales).
- Latencia y throughput estimados: no disponibles; el tamaño reducido sugiere inferencia muy rápida, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | CAFE | Licencia | Disponibilidad |
|---|---|---|---|---|
| TimeJEPA-EBM | 1,1 M | 0,7271 | Apache 2.0 | Hugging Face |
| Kabosu-0.6M | 0,62 M | 0,7482 | no disponible | no disponible |
| Saturn-1M | 0,97 M | 0,7337 | no disponible | no disponible |
| Chronos-2 | 119,5 M | 0,7328 | no disponible | no disponible |
| TimesFM-3 | 330,7 M | 0,6862 | no disponible | no disponible |

En la evaluación CAFE, TimeJEPA-EBM supera a modelos de hasta 330 M de parámetros (TimesFM-3, Timestral-209M) con solo 1,1 M, aunque queda por detrás de Kabosu-0.6M y Saturn-1M en la media global; destaca en predicción de eventos (FE 0,7307, el segundo mejor de la tabla). No hay comparativa directa de rango de la verdad ni de conversión probabilística frente a estos modelos en la información disponible.

## Limitaciones y advertencias

- El modelo no genera predicciones: solo puntúa futuros candidatos, por lo que requiere un proponente externo para cualquier tarea de pronóstico.
- El checkpoint liberado es el de preentrenamiento sin ajuste para la tarea de juicio; el ajuste fino como predictor degrada la capacidad de juez (0,219 a 0,349).
- En GIFT-Eval, la ganancia en CRPS se paga con un aumento del 3,8 % en el error de la mediana (MASE) y una cobertura del intervalo del 80 % de 0,62 frente al 0,80 nominal.
- El rendimiento es heterogéneo: rango 0,036 en electricidad horaria frente a 0,477 en solar a 10 minutos.
- Las cifras de GIFT-Eval son comparaciones emparejadas con un harness limitado a 150 instancias por configuración y naive estacional local, no resultados de leaderboard.
- Los resultados de AUC sobre el termostato simulado proceden de un linaje de preentrenamiento anterior, no del checkpoint liberado.
- Entrenado por una sola persona en tres RTX 3090; no se documentan procesos de evaluación de sesgos ni de robustez más allá de las pruebas citadas.
- Licencia Apache 2.0: permite uso comercial con atribución y sin garantías; el autor no ofrece soporte ni mantenimiento documentado.
- No se documentan requisitos de idioma ni de contexto, al no tratarse de un modelo de lenguaje.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/IUseAMouse/TimeJEPA-EBM
- Repositorio CAFE: https://github.com/Forgis-Labs/CAFE
