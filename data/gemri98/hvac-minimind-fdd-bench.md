# GeMri98/hvac-minimind-fdd-bench

## Resumen

`GeMri98/hvac-minimind-fdd-bench` es un repositorio de benchmark publicado por el usuario GeMri98 que agrupa tres modelos de lenguaje de 64 millones de parametros entrenados desde cero con el framework MiniMind (commit 96de892) y ajustados para la tarea de deteccion y diagnostico de fallos en sistemas HVAC (HVAC-FDD, fault detection and diagnosis). El objetivo no es ofrecer un modelo de proposito general, sino evaluar si un transformer pequeno entrenado desde pesos aleatorios puede competir con metodos tabulares clasicos (gradient boosting, random forest, MLP, k-NN, regresion logistica) sobre datos de sensores de un edificio simulado.

La relevancia es metodologica: el autor publica una tabla comparativa con intervalos de confianza al 95% para 12 sistemas, incluyendo tres variantes del LLM (A: solo SFT; B1: preentrenamiento de dominio mas SFT con entrada log + residuos; B2: preentrenamiento de dominio mas SFT solo con log). La mejor variante LLM (B1) alcanza un 67,0% de diagnostico correcto frente al 77,5% del gradient boosting con log y residuos, y presenta una tasa de falsas alarmas del 16,1%, por encima del umbral de usabilidad del 10% fijado por el autor.

El repositorio ocupa 1,1 GB y se distribuye bajo licencia Apache 2.0. La model card advierte explicitamente de que los resultados proceden de un edificio simulado, con un unico clima y un unico ano meteorologico, y no han sido validados en un edificio real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (framework MiniMind, commit 96de892) |
| Parametros totales | 64 millones (64M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (el repositorio ocupa 1,1 GB; no se detalla el formato de los ficheros) |

## Arquitectura y entrenamiento

Los tres modelos son transformers decoder-only de 64M de parametros entrenados desde pesos aleatorios con MiniMind, un framework de entrenamiento de LLMs pequenos. Se distinguen tres variantes segun el regimen de entrenamiento y la representacion de entrada:

- **A**: entrenamiento desde cero con SFT, entrada compuesta por log + residuos. Diagnostico correcto del 55,1% [51,2; 58,8], falsas alarmas del 24,5%.
- **B1**: preentrenamiento de dominio seguido de SFT, entrada log + residuos. Diagnostico correcto del 67,0% [63,7; 70,4], falsas alarmas del 16,1%.
- **B2**: preentrenamiento de dominio seguido de SFT, entrada solo con log. Diagnostico correcto del 44,3% [40,3; 48,1], falsas alarmas del 72,9%.

El preentrenamiento de dominio aporta una mejora de 11,9 puntos porcentuales en exactitud de diagnostico entre A y B1, y reduce las falsas alarmas de 24,5% a 16,1%. La entrada con residuos (B1) frente a solo log (B2) supone una diferencia de 22,7 puntos porcentuales, lo que indica que la senal residual es critica para el modelo. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Clasificacion de fallos HVAC en datos tabulares serializados como texto (entrada log + residuos).
- Diagnostico multi-clase de tipo de fallo (fault-type macro-F1 del 87,3% en la variante B1).
- Deteccion de dias con fallo (94,0% de dias defectuosos detectados en B1).
- Generacion de texto libre: no documentada; el modelo esta especializado en la tarea FDD.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles.
- Modo de razonamiento (thinking): no disponible.

## Casos de uso

- **Diagnostico de fallos en edificios simulados**: el modelo B1 puede clasificar el estado de una unidad HVAC a partir de series de log y residuos, con un 67,0% de exactitud y un 94,0% de deteccion de dias defectuosos, adecuado para prototipos de investigacion en entornos simulados.
- **Linea base para investigacion en LLMs pequenos**: sirve como referencia para comparar si un transformer de 64M entrenado desde cero supera a metodos tabulares clasicos en tareas de series temporales de sensores.
- **Estudio de representacion de entrada**: la comparacion A/B1/B2 permite analizar el impacto de incluir residuos frente a solo log en el rendimiento de un LLM pequeno sobre datos tabulares.
- **Prototipado de mantenimiento predictivo en HVAC**: con la tasa de falsas alarmas del 16,1% (por encima del umbral del 10% del autor), el modelo B1 no es apto para produccion sin recalibracion, pero puede usarse en entornos de laboratorio para generar hipotesis de fallo.
- **Evaluacion comparativa de clasificadores**: el repositorio incluye en su tabla los resultados de gradient boosting, random forest, MLP, k-NN y regresion logistica, lo que permite usar el benchmark como suite de evaluacion para nuevos metodos.
- **Investigacion sobre preentrenamiento de dominio**: el salto de 11,9 puntos entre A y B1 documenta el efecto del preentrenamiento de dominio en un LLM de 64M, util para disenar experimentos similares en otros dominios industriales.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre HVAC-FDD-Bench v1 (edificio simulado, un clima, un ano meteorologico):

| # | Modelo | Tipo | Entrada | Diagnostico correcto % (IC 95%, dias) | IC (semanas) | Falsas alarmas en dias sanos % | Usable (FA <= 10%) | Dias con fallo detectados % | Fault-type macro-F1 % |
|---|---|---|---|---|---|---|---|---|---|
| 1 | Gradient boosting, log + residuos | Tabular | log + residuos | 77,5 [74,4; 80,7] | [67,3; 88,9] | 10,9 [6,9; 15,5] | No | 93,8 | 87,9 |
| 2 | MLP (64-64) | Tabular | residuos | 72,3 [68,9; 75,6] | [61,2; 84,1] | 15,1 [10,1; 19,9] | No | 94,4 | 84,8 |
| 3 | Random forest | Tabular | residuos | 71,9 [68,3; 75,3] | [59,1; 85,5] | 3,6 [1,1; 6,5] | Si | 86,5 | 86,9 |
| 4 | Gradient boosting, residuos + umbral sano (x12, elegido por CV) | Tabular | residuos | 70,8 [67,3; 74,4] | [57,8; 84,2] | 3,1 [1,0; 5,8] | Si | 87,3 | 86,8 |
| 5 | Gradient boosting, residuos | Tabular | residuos | 70,2 [67,0; 73,5] | [57,5; 83,7] | 8,9 [5,0; 13,2] | Si | 92,3 | 86,9 |
| 6 | Regresion logistica | Tabular | residuos | 67,9 [64,4; 71,4] | [56,8; 79,2] | 22,9 [16,9; 28,8] | No | 97,7 | 82,1 |
| 7 | MiniMind 64M, preentrenamiento de dominio + SFT (B1) | LLM, desde cero | log + residuos | 67,0 [63,7; 70,4] | [55,3; 78,5] | 16,1 [11,1; 21,6] | No | 94,0 | 87,3 |
| 8 | k-NN (k=7) | Tabular | residuos | 64,9 [61,3; 68,6] | [54,3; 76,2] | 20,8 [15,0; 26,9] | No | 93,8 | 81,2 |
| 9 | Gradient boosting, solo log | Tabular | log | 62,4 [58,5; 65,9] | [55,2; 70,8] | 37,5 [31,0; 44,2] | No | 79,4 | 70,5 |
| 10 | MiniMind 64M, desde cero, SFT (A) | LLM, desde cero | log + residuos | 55,1 [51,2; 58,8] | [42,7; 69,0] | 24,5 [18,3; 30,7] | No | 93,5 | 83,1 |
| 11 | MiniMind 64M, preentrenamiento de dominio + SFT (B2) | LLM, desde cero | log | 44,3 [40,3; 48,1] | [34,6; 52,7] | 72,9 [66,7; 79,4] | No | 83,1 | 59,9 |
| 12 | Clase mayoritaria | Tabular | residuos | 28,6 [25,3; 31,8] | [6,2; 58,3] | 0,0 [0,0; 0,0] | Si | 0,0 | 7,4 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Con 64M de parametros, la inferencia en precision completa (fp32) requeriria aproximadamente 256 MB de pesos, y en fp16 alrededor de 128 MB, pero estos calculos no estan confirmados por el autor.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: si, por el tamano del modelo (64M), es esperable que quepa en cualquier GPU de consumo actual, aunque el autor no lo documenta.
- Opciones de despliegue: no disponible (no se mencionan vLLM, llama.cpp, Ollama ni TGI).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

La comparativa relevante es con los metodos tabulares del propio benchmark, ya que no se identifican LLMs comparables de 64M especializados en HVAC-FDD en la informacion disponible.

| Modelo | Parametros | Contexto | Diagnostico correcto % | Falsas alarmas % | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| MiniMind 64M B1 (este repo) | 64M | no disponible | 67,0 | 16,1 | Apache 2.0 | Hugging Face |
| Gradient boosting (log + residuos) | no aplica | no aplica | 77,5 | 10,9 | no disponible | no disponible |
| Random forest | no aplica | no aplica | 71,9 | 3,6 | no disponible | no disponible |
| Gradient boosting (residuos + umbral) | no aplica | no aplica | 70,8 | 3,1 | no disponible | no disponible |

## Limitaciones y advertencias

- **Validacion limitada**: los resultados proceden de un edificio simulado, con un unico clima y un unico ano meteorologico; no hay validacion en edificios reales.
- **Rendimiento inferior a metodos tabulares**: la mejor variante LLM (B1) obtiene 67,0% de diagnostico correcto frente al 77,5% del gradient boosting con log y residuos.
- **Falsas alarmas elevadas**: B1 presenta un 16,1% de falsas alarmas en dias sanos, por encima del umbral de usabilidad del 10% fijado por el autor; ninguna variante LLM es "usable" segun ese criterio.
- **Sensibilidad a la representacion de entrada**: B2 (solo log) cae al 44,3% de exactitud y al 72,9% de falsas alarmas, lo que muestra una dependencia critica de los residuos.
- **Sesgos conocidos**: no disponibles.
- **Riesgo de alucinacion**: no evaluado en la informacion disponible; el modelo se usa como clasificador, no como generador abierto.
- **Restricciones de licencia**: Apache 2.0 permite uso comercial, pero la ausencia de validacion en edificios reales desaconseja su despliegue en produccion sin recalibracion.
- **Caveat de produccion**: el autor no documenta formato de pesos, contexto, cuantizaciones ni requisitos de hardware, lo que dificulta la integracion directa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GeMri98/hvac-minimind-fdd-bench
- Dataset y leaderboard: https://huggingface.co/datasets/GeMri98/hvac-fdd-bench
- Framework MiniMind (commit 96de892): no se proporciona URL directa en la informacion disponible.
