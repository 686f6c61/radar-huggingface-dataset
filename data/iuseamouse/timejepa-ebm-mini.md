# IUseAMouse/TimeJEPA-EBM-mini

## Resumen

TimeJEPA-EBM-mini es un checkpoint de 3,4 millones de parametros desarrollado por IUseAMouse que implementa una arquitectura de prediccion conjunta de embeddings (JEPA) preentrenada sobre 15.850 millones de observaciones de series temporales publicas y utilizada como modelo basado en energia (EBM). En lugar de generar predicciones, el modelo evalua pares (contexto, futuro candidato) y devuelve un escalar de energia: valores bajos indican futuros plausibles para ese contexto. La energia se define como `E(x, y) = 1 - cos(pred(enc(x)), enc(y))`, es decir, la distancia coseno entre la representacion predicha por el predictor y la codificacion real del futuro candidato.

Su relevancia radica en que, sin entrenamiento posterior, el encoder congelado (1,8M de los 3,4M de parametros) obtiene 0,7217 en el benchmark CAFE de comprension de estados de sistemas fisicos, compitiendo con modelos de hasta 330M de parametros (TimesFM-3, 0,6862) y quedando cerca de Saturn-20M (0,7433). El modelo fue entrenado por una sola persona en tres RTX 3090, fuera de cualquier laboratorio, y se publica bajo licencia Apache 2.0. El repositorio ocupa 0,1 GB y los pesos estan en formato safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | JEPA (Joint Embedding Predictive Architecture) con encoder y predictor; leida como energy-based model |
| Parametros totales | 3.416.517 (3,4M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada; el ejemplo de uso emplea ventanas de 1024 valores |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de series temporales, no de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Libreria | timejepa |
| Pipeline | time-series-forecasting |
| Tamano del repo | 0,1 GB |
| Checkpoint | `timejepa_lotsa_mini_v3/pretrain_True/epoch00_valloss0.5495` |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura JEPA: un encoder embebe una ventana de la serie temporal patch a patch, y un predictor genera, a partir de los embeddings de un contexto, los embeddings de los patches que siguen. El objetivo de preentrenamiento aproxima los embeddings predichos a los embeddings de la continuacion real. El encoder tiene 4 bloques y las features utilizadas en la evaluacion CAFE son los estados ocultos tras el bloque intermedio (bloque 2 de 4), promediados sobre los patches y leidos canal a canal, produciendo un vector de 192 dimensiones por canal.

El preentrenamiento se realizo sobre 15.850 millones de observaciones de series temporales publicas, durante una epoca del corpus. El checkpoint liberado es el de preentrenamiento tal cual se guardo (`epoch00_valloss0.5495`), sin ningun entrenamiento especifico para la tarea de juicio energetico: la funcion de energia emerge directamente del objetivo de prediccion de embeddings. El candidato se codifica por separado con las estadisticas de normalizacion del contexto (convencion de entrenamiento de estos checkpoints) y se compara con lo que el predictor esperaba. No se menciona RLHF, DPO ni tecnicas de ajuste por preferencias.

## Capacidades

- Evaluacion de plausibilidad de futuros candidatos: dada una ventana de contexto y un conjunto de futuros candidatos, devuelve una energia escalar por candidato (menor es mas plausible).
- Ranking de futuros: ordena candidatos por energia; en 6 configuraciones de GIFT-Eval (100 instancias cada una) la verdad cae en el top 20 % de los candidatos el 62,5 % de las veces, con un rango normalizado medio de 0,241 frente a 0,500 del azar.
- Encoder congelado para representacion de estados de sistemas fisicos: clasificacion (C), identificacion de anomalias (A) y prediccion de eventos (FE) en el benchmark CAFE, con 19, 12 y 15 datasets respectivamente.
- Capacidad zero-shot: no requiere entrenamiento posterior para las tareas evaluadas.
- No genera series temporales: el modelo juzga, no predice. No es un forecaster.
- Soporte de tool calling / function calling: no disponible (no es un modelo de lenguaje).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (dominio de series temporales).

## Casos de uso

- Seleccion de candidatos en pipelines de forecasting: un generador de pronosticos (por ejemplo, un modelo autorregresivo o un ensemble estadistico) produce N futuros candidatos y TimeJEPA-EBM-mini los ordena por energia para quedarse con los mas plausibles, sin necesidad de entrenar un juez especifico. El readout propose-judge-reweight con pool de candidatos y calibracion de temperatura esta en `scripts/evaluate_ener` del repositorio.
- Deteccion de anomalias en telemetria industrial: el encoder congelado, con una cabeza pequena entrenada encima, identifica anomalias en 12 datasets de CAFE, aplicable a turbinas eolicas, brazos roboticos, naves espaciales y rios.
- Monitorizacion de sistemas fisicos en produccion: clasificacion de estados operativos (19 datasets en CAFE) usando un vector de 192 dimensiones por canal en un unico forward pass, con un coste computacional minimo (1,8M de parametros en el encoder).
- Prediccion de eventos en series temporales: la tarea FE de CAFE (15 datasets) evalua la capacidad de anticipar eventos; el modelo iguala en esta tarea a modelos cincuenta veces mayores, lo que lo hace adecuado para alertas tempranas en entornos con recursos limitados.
- Filtrado de simulaciones y escenarios: en analisis de riesgo o planificacion, se generan futuros alternativos (bootstraps, naive estacional, escenarios sinteticos) y el modelo descarta los implausibles antes de un analisis costoso aguas abajo.
- Validacion de calidad de datos sinteticos: comparar futuros generados por modelos generativos con el contexto real para detectar salidas incoherentes; la energia correlaciona con el error absoluto medio de cada candidato (correlacion 0,23 en GIFT-Eval).
- Despliegue en dispositivos con recursos muy limitados: con 3,4M de parametros y 0,1 GB de repo, cabe en CPU o en GPUs de gama baja, util para edge computing en sensores industriales.

## Benchmarks y rendimiento

Resultados en el benchmark CAFE (encoder congelado, cabeza pequena, media de C, A y FE), medidos por el autor con el mismo codigo y los mismos 46 datasets; el intervalo de confianza al 95 % de TimeJEPA-EBM-mini es [0,7171, 0,7268]:

| Modelo | Parametros | CAFE | C | A | FE |
|---|---|---|---|---|---|
| Saturn-20M | 20,8M | 0,7433 | 0,8408 | 0,6592 | 0,7299 |
| Saturn-10M | 10,6M | 0,7408 | 0,8381 | 0,6593 | 0,7249 |
| Saturn-1M | 0,97M | 0,7337 | 0,8244 | 0,6549 | 0,7219 |
| Chronos-2 | 119,5M | 0,7328 | 0,8349 | 0,6428 | 0,7208 |
| ci-proto | 167M | 0,7307 | 0,8393 | 0,6411 | 0,7118 |
| Mantis | 8,1M | 0,7286 | 0,8376 | 0,6545 | 0,6936 |
| TimeJEPA-EBM-mini | 3,4M | 0,7217 | 0,8155 | 0,6380 | 0,7116 |
| Tafsut-Synth | 102,9M | 0,7142 | 0,8321 | 0,6285 | 0,6820 |
| TimeJEPA-EBM-tiny | 1,1M | 0,7101 | 0,8119 | 0,6338 | 0,6845 |
| NuTime | 1,2M | 0,7097 | 0,8237 | 0,6501 | 0,6553 |
| TiRex-2 | 82,5M | 0,7067 | 0,8351 | 0,6327 | 0,6524 |
| Timestral-209M | 209,3M | 0,7014 | 0,8343 | 0,6304 | 0,6396 |
| Timestral-5M | 5,2M | 0,6947 | 0,8200 | 0,6114 | 0,6528 |
| TimesFM-3 | 330,7M | 0,6862 | 0,8145 | 0,6226 | 0,6214 |

Ranking del futuro verdadero entre 34 candidatos (32 bootstraps por bloques del propio pasado, naive estacional y la verdad), rango normalizado medio (0,500 = azar):

| Checkpoint | Rango del futuro verdadero |
|---|---|
| Azar | 0,500 |
| TimeJEPA-EBM-mini | 0,241 |
| TimeJEPA-EBM-tiny | 0,219 |

En 6 configuraciones de GIFT-Eval (100 instancias cada una), la verdad cae en el top 20 % de los candidatos el 62,5 % de las veces y la energia correlaciona 0,23 con el error absoluto medio de cada candidato. El juez es mas fuerte en electricidad horaria (rango 0,039) y falla en solar de 10 minutos (0,602, peor que el azar).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; con 3,4M de parametros en precisión completa (fp32) serian aproximadamente 14 MB de pesos, mas activaciones.
- GPU recomendadas: no disponible; el entrenamiento se realizo en tres RTX 3090, pero no se especifican requisitos de inferencia.
- Cabe en consumer GPU: si, por el tamano del modelo (3,4M de parametros, repo de 0,1 GB) es esperable que quepa en cualquier GPU consumer e incluso en CPU, aunque no hay datos publicados de latencia.
- Opciones de despliegue: libreria `timejepa` (instalacion via `pip install git+https://github.com/IUseAMouse/TimeJEPA.git`), carga con `from_pretrained` desde el Hub. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | CAFE | FE | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TimeJEPA-EBM-mini | 3,4M | 0,7217 | 0,7116 | Apache 2.0 | Hugging Face |
| TimeJEPA-EBM-tiny | 1,1M | 0,7101 | 0,6845 | no disponible | Hugging Face |
| Saturn-1M | 0,97M | 0,7337 | 0,7219 | no disponible | no disponible |
| Mantis | 8,1M | 0,7286 | 0,6936 | no disponible | no disponible |
| Chronos-2 | 119,5M | 0,7328 | 0,7208 | no disponible | no disponible |
| TimesFM-3 | 330,7M | 0,6862 | 0,6214 | no disponible | no disponible |

La comparativa se limita a los datos del benchmark CAFE publicados en la model card; no se dispone de informacion sobre contexto, licencia ni disponibilidad de los modelos alternativos en la informacion proporcionada.

## Limitaciones y advertencias

- No es un forecaster: no genera series temporales, solo puntua futuros candidatos. Cualquier uso como generador es incorrecto.
- No ve continuidad: limitacion medida en el modelo tiny y linajes anteriores de la misma receta, listada en su model card.
- Es un clasificador y no un regularizador.
- No selecciona la tasa de muestreo.
- Su energia no tiene un minimo en la verdad: el minimo de la funcion de energia no coincide necesariamente con el futuro verdadero.
- Fallo documentado en solar de 10 minutos (rango 0,602, peor que el azar) y debilidad relativa en la tarea A (0,6380) frente a otros modelos del benchmark.
- Las limitaciones se midieron en el tiny y en linajes anteriores, no directamente en el mini; el autor las traslada como advertencia.
- Riesgo de alucinacion: no aplica en el sentido de modelos de lenguaje, pero la energia puede asignar valores bajos a futuros plausibles que no coinciden con la verdad.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar los terminos de los datos de entrenamiento (series temporales publicas) para casos de produccion.
- Modelo entrenado por una sola persona con 0 descargas y 0 likes en el Hub en el momento de la consulta: sin validacion externa independiente mas alla del benchmark CAFE.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/IUseAMouse/TimeJEPA-EBM-mini
- Modelo tiny (misma receta, 1,1M): https://huggingface.co/IUseAMouse/TimeJEPA-EBM-tiny
- Repositorio de codigo: https://github.com/IUseAMouse/TimeJEPA
- Benchmark CAFE: https://github.com/Forgis-Labs/CAFE
