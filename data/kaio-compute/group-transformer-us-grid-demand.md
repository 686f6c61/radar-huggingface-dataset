# kaio-compute/group-transformer-us-grid-demand

## Resumen

Group transformer es un modelo de previsión de series temporales desarrollado por kaio-compute que predice la demanda eléctrica horaria de las próximas 24 horas para 49 áreas de red de Estados Unidos de forma simultánea. Se trata de un transformer de 228.888 parámetros entrenado desde cero en una única GPU T4 durante 16 minutos, con un coste de 0,21 dólares, como parte del ejemplo de series temporales S7 del repositorio Kaio Examples.

El modelo resuelve un problema concreto del sector energético: la previsión day-ahead de demanda por área de balance. A diferencia de los enfoques independientes por área, utiliza atención en dos direcciones (entre días de cada área y entre áreas para cada día), de modo que el histórico reciente de una red informa la previsión de otra. Con una ventana de entrada de 336 horas (14 días) y 7 características de calendario, produce una matriz de 49 × 24 valores en MW.

Su relevancia radica en que, con un tamaño mínimo y un coste de entrenamiento trivial, supera a Chronos-2 ajustado fino en 44 de las 49 áreas y al LSTM de 285.000 parámetros en las 49, además de a los pronósticos day-ahead de los propios operadores de red. La licencia MIT y el origen público de los datos (EIA-930) facilitan su reutilización.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atención agrupada en dos ejes (días por área y áreas por día) |
| Parametros totales | 228.888 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 336 horas de entrada (14 días) por área, más 24 × 7 de calendario futuro; salida de 24 horas |
| Tipos de cuantizacion | no disponible (pesos en fp32 PyTorch) |
| Idiomas soportados | no aplica (modelo numérico de series temporales) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`group_transformer.pt`) |

## Arquitectura y entrenamiento

El modelo tokeniza cada área en 14 tokens, uno por día, con cada ventana escalada de forma independiente. Sobre esa secuencia aplica atención en dos direcciones: primero entre los días de una misma área y después entre las 49 áreas para cada día, lo que permite transferir información entre redes con patrones de demanda correlacionados. La clase que implementa el modelo es `GroupForecaster`, definida en el `train.py` del ejemplo.

El entrenamiento se realizó sobre el dataset `kaio-compute/us-grid-demand-hourly` (EIA-930, enero de 2022 a noviembre de 2026), usando todos los inicios de previsión del conjunto de entrenamiento (enero de 2022 a mediados de marzo de 2025) con las 49 áreas a la vez y 10 inicios por paso. Se optimizó con AdamW a tasa 1e-3, pérdida L1 sobre la demanda escalada de cada área y `ReduceLROnPlateau` monitorizando el MASE de validación, hasta 20 épocas. El mejor MASE de validación (0,357) se alcanzó en la época 19, con 47 segundos por época. No se aplicó RLHF ni DPO, al no tratarse de un modelo generativo de lenguaje.

## Capacidades

- Previsión de demanda eléctrica horaria a 24 horas vista para 49 áreas de red simultáneamente.
- Modelado conjunto multi-área mediante atención cruzada entre áreas en cada día.
- Entrada de 14 días de histórico por área con 7 características de calendario (336 × 8) y calendario futuro de 24 horas (24 × 7).
- Escalado por ventana para normalizar cada área de forma independiente.
- Evaluación con métricas MASE y MAPE, con intervalos de confianza al 95 %.
- No soporta tool calling, agentes, visión, audio ni generación de texto.

## Casos de uso

- Previsión day-ahead para operadores de red: el modelo genera cada día a las 00:00 UTC la matriz de 49 × 24 MW, apta como entrada para planificación de despacho y reservas.
- Programación de generación y compra de energía: las previsiones por área permiten a comercializadores estimar la carga horaria y ajustar contratos bilaterales o compras en mercado mayorista.
- Gestión de baterías y almacenamiento: la previsión horaria de 24 horas sirve para decidir ciclos de carga y descarga en función de los picos esperados.
- Detección de anomalías en la demanda: comparar la predicción con la demanda observada permite flagrar desviaciones asociadas a eventos meteorológicos extremos o fallos de medida.
- Planificación de mantenimiento de subestaciones: identificar horas de baja demanda prevista para programar intervenciones con menor impacto.
- Investigación en series temporales: el modelo sirve como referencia reproducible de bajo coste para comparar arquitecturas de atención cruzada entre series.
- Análisis de correlación entre áreas: la atención entre áreas puede inspeccionarse para estudiar dependencias regionales en la demanda.

## Benchmarks y rendimiento

Conjunto de test: enero a noviembre de 2026, evaluado una sola vez; la validación seleccionó la época.

| Modelo | MASE en test [IC 95 %] | MAPE en test |
|---|---|---|
| Este modelo | 0,416 [0,409; 0,424] | 4,5 % |
| Chronos-2 ajustado fino | 0,435 [0,427; 0,445] | 4,4 % |
| LSTM, 285k parámetros | 0,471 [0,462; 0,481] | 4,8 % |
| Repetir el día anterior | 0,671 [0,652; 0,691] | 6,7 % |
| Pronósticos day-ahead de los operadores | 0,785 [0,772; 0,800] | 7,8 % |

El modelo supera a Chronos-2 ajustado fino en 44 de las 49 áreas y al LSTM en las 49. El MASE de validación fue 0,357 en la época 19.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; los pesos ocupan menos de 1 MB en fp32 (228.888 parámetros).
- GPU recomendadas: cualquier GPU con soporte PyTorch, incluidas T4, RTX 3090, RTX 4090, A100 y H100; el entrenamiento original se hizo en una T4.
- Cabe en cualquier GPU de consumo, e incluso en CPU para inferencia puntual.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI; el uso previsto es cargar los pesos con el código del ejemplo (`train.build` y `train.forecast`).
- Latencia y throughput: no disponibles; el entrenamiento consumió 47 segundos por época en una T4.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | MASE en test | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Group transformer (este modelo) | 228.888 | 336 h por área, 49 áreas | 0,416 | MIT | Hugging Face y Kaio Examples |
| Chronos-2 ajustado fino | no disponible | no disponible | 0,435 | no disponible | no disponible en la información |
| LSTM del ejemplo | 285.000 | 336 h por área | 0,471 | MIT (repositorio del ejemplo) | Kaio Examples |
| Pronósticos day-ahead de operadores | no aplica | no aplica | 0,785 | datos públicos EIA | EIA-930 |

## Limitaciones y advertencias

- Una sola ejecución de entrenamiento: los intervalos de confianza cubren variabilidad entre días, no entre semillas.
- No incorpora variables meteorológicas, a diferencia de los pronósticos de los operadores, lo que limita su precisión en eventos climáticos extremos.
- Entrenado y evaluado con datos hasta noviembre de 2026; puede degradarse ante cambios estructurales en la red o en la composición de áreas.
- Depende del código del ejemplo para construir el modelo y escalar las entradas; los pesos no son autónomos.
- El MAPE en test (4,5 %) es ligeramente superior al de Chronos-2 ajustado fino (4,4 %), pese a la ventaja en MASE.
- Licencia MIT sin restricciones comerciales conocidas; los datos EIA son de dominio público.
- No apto para tareas fuera de la previsión numérica de demanda eléctrica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kaio-compute/group-transformer-us-grid-demand
- Dataset: https://huggingface.co/datasets/kaio-compute/us-grid-demand-hourly
- Repositorio Kaio Examples: https://github.com/Kaio-Compute/kaio-examples/tree/dev/timeseries-power-demand
- Código de entrenamiento: https://github.com/Kaio-Compute/kaio-examples/blob/dev/timeseries-power-demand/train.py
- Documentación de la pipeline: https://github.com/Kaio-Compute/kaio-examples/blob/dev/timeseries-power-demand/PIPELINE.md#s7-group-transformer
- Plataforma Kaio: https://kaion5.com
