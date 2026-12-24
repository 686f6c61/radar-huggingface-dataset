# almointellect/visu-predict

## Resumen

VISU Predict es un conjunto de modelos de predicción de tráfico para redes de sensores viarios, publicado por almointellect en Hugging Face. El modelo lee la última hora de velocidades de todos los sensores de una red (12 pasos de cinco minutos) y predice la hora siguiente para todos ellos simultáneamente. El repositorio incluye los pesos entrenados para los dos benchmarks estándar del área: METR-LA (Los Ángeles) y PEMS-BAY (área de la bahía de San Francisco).

El paquete reúne 17 entrenamientos de dos arquitecturas: V19 (el modelo principal, de aproximadamente 1,26-1,37 millones de parámetros, que solo necesita las lecturas, la hora y el día de la semana) y D2STGNN (un modelo spatio-temporal basado en grafo, de 0,39-0,40 millones de parámetros, que además requiere el grafo de la red viaria). Ambas combinan mecanismos de transformer y graph neural network para capturar dependencias temporales y espaciales entre sensores.

Su relevancia radica en que reproduce y mejora ligeramente los resultados publicados de referencia en ambos benchmarks (por ejemplo, MAE de 2,85 mph en METR-LA y 1,44 mph en PEMS-BAY al combinar modelos e historial), con pesos abiertos bajo licencia MIT y un tamaño de repositorio de solo 0,2 GB, lo que permite ejecutar inferencia en hardware muy modesto.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Spatio-temporal transformer con graph neural network (V19 y D2STGNN) |
| Parámetros totales | 1,26 M (V19 en METR-LA); 1,37 M (V19 en PEMS-BAY); 0,39-0,40 M (D2STGNN) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 12 pasos de entrada (última hora, intervalos de 5 minutos); horizonte de predicción de 12 pasos (60 minutos). Opcionalmente, 14 días de historial con el módulo de corrección |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible (modelo numérico de series temporales, no lingüístico) |
| Licencia | MIT |
| Formato de pesos | safetensors (`model.safetensors`), PyTorch pickle (`best.pt`) y `correction.pt` |

## Arquitectura y entrenamiento

VISU Predict agrupa dos redes de predicción spatio-temporal. V19 es la red principal: procesa las lecturas de velocidad de todos los sensores junto con la hora y el día de la semana, y no requiere el grafo viario. D2STGNN incorpora además el grafo de conectividad entre sensores para modelar explícitamente las dependencias espaciales, y con una hora de entrada es, de media, más precisa que V19. El repositorio incluye una variante de V19 con lags (`*_lags_*`) que añade el día anterior y la semana anterior, y un pequeño módulo `correction.pt` que ajusta las predicciones finales usando los últimos 14 días.

Los entrenamientos son de diciembre de 2026 y cada carpeta corresponde a una semilla aleatoria (`s42` a `s46`). El protocolo de evaluación es el habitual en la literatura: división temporal 70/10/20, mismas ventanas de test y lecturas ausentes descartadas. Cada configuración se seleccionó sobre datos de validación y se evaluó una sola vez sobre test. No se dispone de información sobre el número de tokens de entrenamiento, composición del dataset ni técnicas de ajuste por preferencias (RLHF/DPO), por tratarse de un modelo de series temporales sin componente lingüístico.

## Capacidades

- Predicción de velocidades de tráfico para todos los sensores de una red a 15, 30 y 60 minutos vista.
- Modelado conjunto de dependencias temporales y espaciales (grafo viario en D2STGNN).
- Incorporación opcional de historial de 14 días (día anterior, semana anterior) mediante lags y módulo de corrección.
- Promediado de dos modelos (V19 + D2STGNN) para reducir el error respecto a un modelo único.
- Inferencia rápida y ligera: los pesos ocupan del orden de 0,2 GB en total.
- Sin capacidades de generación de texto, razonamiento, código, visión ni tool calling; es un modelo numérico especializado en forecasting.

## Casos de uso

- Gestión de tráfico en tiempo real: el modelo predice la velocidad de todos los sensores de una red a 60 minutos vista a partir de los últimos 12 intervalos de 5 minutos, lo que permite alimentar paneles de control y sistemas de gestión de carreteras con horizontes de una hora.
- Sistemas de información al conductor: anticipar congestión en corredores concretos de METR-LA o PEMS-BAY para emitir avisos de retraso con 15, 30 o 60 minutos de antelación.
- Alimentar algoritmos de señalización adaptativa: las predicciones por sensor y por paso temporal sirven como entrada a optimizadores de ciclo semafórico.
- Investigación reproducible en forecasting spatio-temporal: el repositorio incluye resultados completos y configuraciones para comparar V19 y D2STGNN frente a DCRNN, Graph WaveNet, STAEformer o D2STGNN original sobre los mismos splits.
- Detección de anomalías viarias: comparar la predicción con la lectura real para flagrar incidentes o sensores defectuosos.
- Planificación operativa con historial: en PEMS-BAY, las variantes con lags y `correction.pt` mejoran el MAE y resultan adecuadas para herramientas que necesitan capturar patrones semanales (por ejemplo, lunes por la mañana frente al lunes anterior).
- Despliegue en entornos con recursos limitados: con menos de 1,5 millones de parámetros, los modelos pueden ejecutarse en CPU o GPU de consumo dentro de un servicio de bajo coste.

## Benchmarks y rendimiento

MAE en test (mph) a 15 / 30 / 60 minutos. Menor es mejor. Datos declarados por el autor del modelo (no verificados en la model card).

| Modelo | METR-LA | PEMS-BAY |
|---|---|---|
| V19 | 2,64 / 2,95 / 3,33 | 1,30 / 1,60 / 1,87 |
| D2STGNN, entrenado aquí | 2,56 / 2,91 / 3,35 | 1,26 / 1,57 / 1,86 |
| V19 + D2STGNN (media de 2 modelos) | 2,55 / 2,88 / 3,28 | 1,25 / 1,55 / 1,82 |
| V19 + history | — | 1,27 / 1,53 / 1,75 |
| D2STGNN + history | — | 1,24 / 1,54 / 1,80 |
| V19 + D2STGNN, ambos con history | — | 1,23 / 1,50 / 1,73 |
| D2STGNN (VLDB 2022, publicado) | 2,56 / 2,90 / 3,35 | 1,24 / 1,55 / 1,85 |
| STAEformer (CIKM 2023, publicado) | 2,65 / 2,97 / 3,34 | 1,31 / 1,62 / 1,88 |
| Graph WaveNet (IJCAI 2019, publicado) | 2,69 / 3,07 / 3,53 | 1,30 / 1,63 / 1,95 |
| DCRNN (ICLR 2018, publicado) | 2,77 / 3,15 / 3,60 | 1,38 / 1,74 / 2,07 |
| Repetir la última lectura | 4,02 / 5,09 / 6,80 | 1,59 / 2,17 / 3,04 |

Resultados declarados en el model-index (MAE en test, 60 minutos):

| Dataset | Configuración | MAE (mph) | Verificado |
|---|---|---|---|
| METR-LA | V19 | 2,925 | No |
| METR-LA | D2STGNN | 2,875 | No |
| METR-LA | V19 + D2STGNN | 2,850 | No |
| PEMS-BAY | V19 | 1,542 | No |
| PEMS-BAY | D2STGNN | 1,512 | No |
| PEMS-BAY | V19 + D2STGNN | 1,493 | No |
| PEMS-BAY | V19 + history | 1,469 | No |
| PEMS-BAY | V19 + D2STGNN + history | 1,440 | No |

Notas de los resultados: las filas propias son medias sobre entrenamientos con distintas semillas (cinco de V19 en METR-LA, tres en el resto); las medias de dos modelos promedian tres pares. La fila "with history" usa los últimos 14 días y solo debe compararse con modelos que lean historial de días. El promedio de dos modelos no es un modelo único.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en fp32 para los pesos (1,26-1,37 millones de parámetros); el repositorio completo pesa 0,2 GB, por lo que la inferencia cabe en memoria de cualquier GPU moderna o incluso en CPU.
- GPU recomendadas: no requiere acelerador dedicado. Funciona en CPU y en cualquier GPU consumer (RTX 3060, RTX 4090, etc.); tampoco hay impedimento para A100 u H100, aunque estarían sobredimensionadas.
- Cabe en GPU de consumo: sí, ampliamente.
- Opciones de despliegue: el paquete propio `visu-predict` (instalado por `git+https://github.com/almo-intellect/visu-predict`) con `safetensors` y PyTorch; también `best.pt` para cargar con las rutinas estándar del paquete. No hay integración conocida con vLLM, llama.cpp ni Ollama, ya que no es un modelo de lenguaje.
- Latencia y throughput: no se han publicado mediciones. El tamaño de los modelos sugiere inferencia en milisegundos por lote en CPU moderna y borrosamente en cualquier GPU, pero no hay datos oficiales.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto de entrada | METR-LA MAE (60 min) | PEMS-BAY MAE (60 min) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| VISU Predict V19 | 1,26-1,37 M | 12 pasos (1 h); opcional 14 días | 3,33 (V19); 3,28 (2 modelos) | 1,87 (V19); 1,73 (con history) | MIT | Hugging Face |
| VISU Predict D2STGNN | 0,39-0,40 M | 12 pasos + grafo; opcional 14 días | 3,35; 3,28 con V19 | 1,86; 1,73 con history | MIT | Hugging Face |
| D2STGNN (VLDB 2022) | no disponible | 12 pasos + grafo | 3,35 | 1,85 | no disponible | Código público habitual del artículo |
| STAEformer (CIKM 2023) | no disponible | 12 pasos | 3,34 | 1,88 | no disponible | Código público habitual del artículo |
| Graph WaveNet (IJCAI 2019) | no disponible | 12 pasos | 3,53 | 1,95 | no disponible | Código público habitual del artículo |
| DCRNN (ICLR 2018) | no disponible | 12 pasos | 3,60 | 2,07 | no disponible | Código público habitual del artículo |

## Limitaciones y advertencias

- Resultados declarados por el autor y marcados como no verificados en el model-index; no hay validación externa publicada.
- Solo cubre dos redes concretas de sensores (METR-LA y PEMS-BAY); extrapolar a otra red viaria requiere reentrenamiento o adaptación con su propio grafo y datos.
- D2STGNN exige el grafo viario; V19 no, lo que introduce un compromiso entre precisión y requisitos de datos.
- Las variantes "with history" dependen de 14 días de lecturas completas y no son comparables con los modelos de 1 hora; usarlas fuera de ese contexto puede llevar a comparaciones equívocas.
- El promedio de dos modelos (V19 + D2STGNN) no es un único modelo; para despliegue hay que ejecutar dos redes.
- No hay información sobre sesgos, robustez ante fallos masivos de sensores, ni comportamiento con datos faltantes más allá de que las lecturas ausentes se excluyen en evaluación.
- Ausencias de cuantización documentada y de benchmarks de latencia, lo que dificulta planificar despliegues en producción.
- Licencia MIT, por lo que el uso comercial está permitido, pero sin garantías y con la obligación de conservar avisos de copyright.
- Los pesos se publican como safetensors y como pickle (`best.pt`); cargar el pickle de fuentes no confiables conlleva riesgo de ejecución arbitraria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/almointellect/visu-predict
- Demo (Space): https://huggingface.co/spaces/almointellect/visu-predict-demo
- Código: https://github.com/almo-intellect/visu-predict
- Todos los resultados: https://github.com/almo-intellect/visu-predict/blob/main/docs/results.md
- Arquitectura: https://github.com/almo-intellect/visu-predict/blob/main/docs/architecture.md
- Estudio interno (portugués): https://visu.almo.co.mz/estudos/predict
- README en portugués: https://github.com/almo-intellect/visu-predict/blob/main/README.pt-PT.md
- Referencia arXiv 2308.10425: https://arxiv.org/abs/2308.10425
- Referencia arXiv 2206.09112: https://arxiv.org/abs/2206.09112
