# IUseAMouse/TimeSSM-2

## Resumen

TimeSSM-2 es un modelo de prediccion de series temporales en modo zero-shot desarrollado por IUseAMouse, un autor independiente sin afiliacion a laboratorio ni empresa. Con 9,62 millones de parametros, aborda la prediccion multivariante con covariables: lee una serie objetivo junto con otras series de su mismo item (otras variables objetivo, covariables observadas hasta el origen del pronostico, covariables conocidas a lo largo del horizonte y acciones). El modelo esta publicado bajo licencia Apache-2.0 y pesa 0,1 GB en el repositorio de Hugging Face.

La relevancia de TimeSSM-2 radica en su rendimiento relativo a su tamano. En fev-bench (100 tareas) obtiene una skill de 50,49 (SQL) y 39,59 (MASE) frente a Seasonal Naive, ocupando la undecima posicion de 52 entradas del leaderboard publico y la primera entre los modelos por debajo de 10 millones de parametros. En las 42 tareas con covariables sube a 52,30 (SQL) y 44,17 (MASE), y en el subconjunto de 30 tareas con covariables conocidas sobre el horizonte alcanza 52,66 y 42,75.

El modelo fue entrenado desde cero con contextos de hasta 32.768 puntos y horizontes de prediccion de hasta 720 pasos. Emite nueve cuantiles para cualquier horizonte en una sola pasada. Su punto fuerte declarado es la prediccion con covariables: en el caso Nord Pool `epf_np`, anadir carga de red y previsiones de energia eolica reduce el CRPS un 24,8% e mejora 44 de 61 pronosticos diarios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | State space model (SSM) con capas de atencion; recursion entre filas de un mismo item en cada capa |
| Parametros totales | 9.622.576 (9,62 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | hasta 32.768 puntos de contexto; horizonte de prediccion hasta 720 puntos |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo numerico de series temporales, no textual) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria `timessm`, `pip install timessm`) |

## Arquitectura y entrenamiento

TimeSSM-2 procesa cada fila del item como una serie univariante a traves de un tronco compuesto por capas de state space model y atencion. En cada capa, cada fila objetivo lee las demas filas de su item en el mismo instante temporal. Una serie suministrada de forma aislada se predice como en un modelo univariante. La salida son nueve cuantiles para cualquier horizonte en una unica pasada.

El modelo fue entrenado desde cero por un solo autor, con contextos de hasta 32.768 puntos y horizontes de hasta 720 puntos. El corpus da un peso muy fuerte a la prediccion con covariables: gran parte de los items incluyen una variable objetivo acompanada de las series que la conducen, ya sean observadas hasta el origen o conocidas de antemano. No se han publicado detalles del numero total de tokens de entrenamiento, composicion del dataset ni si hubo ajuste con RLHF o DPO.

## Capacidades

- Prediccion de series temporales en modo zero-shot sin reentrenamiento por dominio.
- Prediccion multivariante: maneja multiples filas por item con intercambio de informacion entre ellas en cada capa.
- Soporte de covariables en tres regimenes: observadas hasta el origen, conocidas sobre el horizonte y acciones.
- Salida probabilistica con nueve cuantiles por horizonte en una sola pasada.
- Prediccion en modo univariante cuando se le entrega una serie aislada.
- Manejo de contextos largos (hasta 32.768 puntos) y horizontes largos (hasta 720 puntos).
- Prevision multi-frecuencia: resultados reportados desde 10 segundos hasta frecuencia anual.
- No dispone de capacidades textuales, de vision, de audio, de tool calling ni de agentes.

## Casos de uso

- Prevision de precios de energia con covariables: el modelo lee el precio de dia siguiente junto con previsiones de carga de red y generacion eolica publicadas antes de la subasta, reduciendo el CRPS un 24,8% en `epf_np` frente a predecir el precio solo.
- Planificacion de demanda retail con promociones: al introducir eventos promocionales y precios como covariables conocidas sobre el horizonte, el modelo ajusta el pronostico en las 30 tareas fev-bench con covariables anticipadas, donde obtiene skill 52,66 (SQL).
- Control y automatizacion de plantas industriales: las acciones (setpoints, apertura de valvulas) se tratan como covariables, permitiendo simular el efecto de distintas politicas sobre las variables medidas.
- Gestion de inventario y cadena de suministro: prevision de series diarias y semanales (CRPS 0,413 en diarias y 0,588 en semanales en GIFT-Eval) sobre 97 configuraciones zero-shot sin entrenamiento especifico.
- Monitorizacion de infraestructura y telemetria: con contexto de hasta 32.768 puntos y series a 10 segundos (CRPS 0,575 en GIFT-Eval), apto para prevision de corto plazo en sensores.
- Pronostico financiero y de magnitudes economicas con frecuencia trimestral o anual: el modelo cubre tambien esas frecuencias (CRPS 0,735 y 0,764), aunque con margen de mejora respecto a frecuencias horarias.
- Evaluacion comparativa de modelos de series temporales: util como linea base ligera (< 10 M parametros) en pipelines de benchmark fev-bench y GIFT-Eval.

## Benchmarks y rendimiento

Datos declarados por el autor (`verified: false` en el model-index).

fev-bench (100 tareas, skill frente a Seasonal Naive en %, mayor es mejor):

| | Todas (100) | Con covariables (42) | Conocidas sobre el horizonte (30) | Sin covariables (58) |
|---|---|---|---|---|
| SQL skill | 50,49 | 52,30 | 52,66 | 49,14 |
| MASE skill | 39,59 | 44,17 | 42,75 | 36,04 |

GIFT-Eval (97 configuraciones, zero-shot, normalizado por Seasonal Naive, menor es mejor):

| | MASE | CRPS |
|---|---|---|
| TimeSSM-2 | 0,6901 | 0,4687 |

GIFT-Eval por frecuencia de muestreo (CRPS):

| Frecuencia | Configuraciones | CRPS |
|---|---|---|
| 10 segundos | 6 | 0,575 |
| 5 a 15 minutos | 30 | 0,473 |
| Horaria | 31 | 0,412 |
| Diaria | 15 | 0,413 |
| Semanal | 8 | 0,588 |
| Mensual | 5 | 0,653 |
| Trimestral | 1 | 0,735 |
| Anual | 1 | 0,764 |

Comparativa fev-bench declarada por el autor (SQL skill / MASE skill):

| Modelo | Parametros | SQL skill | MASE skill |
|---|---|---|---|
| TimeSSM-2 | 9,62 M | 50,49 | 39,59 |
| TSFM-1-10M | 10 M | 50,16 | 39,49 |
| ChakraTS-OS-10M | 10 M | 49,92 | 38,72 |
| PDM-Femto | 6 M | 47,90 | 36,60 |
| Timestral-5M | 5 M | 46,19 | 34,54 |
| TimeH2O-v1-tiny | 5,83 M | 45,49 | 33,26 |
| Toto-2.0-4m | 4 M | 40,71 | 28,04 |

En GIFT-Eval, entre entradas por debajo de 10 M parametros (CRPS / MASE):

| Modelo | Parametros | CRPS | MASE |
|---|---|---|---|
| ChakraTS-OS-10M | 10 M | 0,4613 | 0,6737 |
| PDM-Femto | 6 M | 0,4676 | 0,6843 |
| TimeH2O-v1-tiny | 5,83 M | 0,4683 | 0,6874 |
| TimeSSM-2 | 9,62 M | 0,4687 | 0,6901 |
| TimeSSM-10M | 9,98 M | 0,4763 | 0,6948 |
| Timestral-5M | 5 M | 0,4789 | 0,7049 |

## Requisitos de hardware

- El modelo tiene 9,62 M parametros y el repositorio ocupa 0,1 GB, por lo que en precision nativa cabe folgadamente en cualquier GPU consumer.
- VRAM estimada para inferencia: no disponible en la informacion proporcionada; con 9,62 M de parametros en float32 son unos 38 MB de pesos, mas activaciones para contextos de hasta 32.768 puntos.
- GPUs recomendadas: no disponible; por tamano, cualquier GPU consumer reciente (RTX 3060, RTX 4090) o incluso CPU deberia ser suficiente, aunque no hay datos oficiales de latencia.
- Cabe en GPU consumer: previsiblemente si, aunque el autor no lo confirma de forma explicita.
- Opciones de despliegue: libreria `timessm` (`pip install timessm`), con notebook de inicio rapido en Google Colab. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | fev-bench SQL skill | fev-bench MASE skill | GIFT-Eval CRPS | Licencia |
|---|---|---|---|---|---|
| TimeSSM-2 | 9,62 M | 50,49 | 39,59 | 0,4687 | Apache-2.0 |
| TSFM-1-10M | 10 M | 50,16 | 39,49 | no disponible | no disponible |
| ChakraTS-OS-10M | 10 M | 49,92 | 38,72 | 0,4613 | no disponible |
| PDM-Femto | 6 M | 47,90 | 36,60 | 0,4676 | no disponible |
| Chronos-3 Base (mayor) | no disponible | 53,13 | no disponible | 0,4354 | no disponible |

## Limitaciones y advertencias

- Los resultados de benchmark estan declarados por el autor y marcados como `verified: false`; no han sido verificados de forma independiente en la informacion disponible.
- El modelo fue entrenado por una sola persona fuera de un laboratorio, sin revision por pares ni documentacion detallada de los datos de entrenamiento.
- No se detalla la composicion del dataset, el numero de tokens de entrenamiento ni si se aplico ajuste por preferencias; esto limita la evaluacion de sesgos.
- El rendimiento es notablemente inferior en frecuencias bajas (trimestral: CRPS 0,735; anual: 0,764) frente a horarias y diarias (0,412 y 0,413).
- En tareas sin covariables el modelo rinde peor (SQL skill 49,14) que en las que tienen covariables (52,30), por lo que su ventaja depende de disponer de buenas covariables.
- Las etiquetas de idioma no estan disponibles; el modelo no procesa texto ni idioma natural.
- Licencia Apache-2.0, sin restricciones comerciales conocidas, pero el autor no documenta garantias de produccion.
- No hay datos de cuantizacion ni de latencia/throughput, lo que dificulta estimar costes reales de despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/IUseAMouse/TimeSSM-2
- Repositorio de codigo: https://github.com/IUseAMouse/TimeSSM/tree/main
- Notebook de inicio rapido (Colab): https://colab.research.google.com/github/IUseAMouse/TimeSSM/blob/main/notebooks/timessm2_quickstart.ipynb
- Modelo anterior: https://huggingface.co/IUseAMouse/timessm-10m
