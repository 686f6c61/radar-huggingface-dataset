# fusion-world-model/gru_100m_h-task-outputs

## Resumen

`gru_100m_h-task-outputs` es un conjunto de checkpoints de un modelo del mundo (world model) de plasmas de tokamak entrenado con una red neuronal recurrente de tipo GRU. Lo publica el usuario `fusion-world-model` en Hugging Face y forma parte de un trabajo de investigacion sobre prediccion de la evolucion de plasmas en reactores de fusion. El modelo aprende la dinamica temporal de descargas de tokamak a partir de bases de datos experimentales publicas, lo que lo hace relevante para la comunidad de fusion por confinamiento magnetico que necesita estimar el comportamiento del plasma antes de ejecutar un disparo real.

La arquitectura es una GRU de dos capas con dropout de 0,1 y un presupuesto de 100 millones de parametros. La receta de entrenamiento se etiqueta como "(h) reward-only", y el checkpoint principal se selecciono mediante una regla de seleccion entre 25 configuraciones exploradas. El repositorio incluye el checkpoint elegido, dos replicas con semillas distintas, la configuracion de entrenamiento y el registro de la seleccion.

Es un modelo de nicho orientado a investigacion, no a produccion general: no es un modelo de lenguaje, no procesa texto ni imagenes, y sus pesos se distribuyen en formato PyTorch nativo (`.pt`). Su interes radica en ser un ejemplo reproducible de modelado de series temporales fisicas con datos de acceso abierto y licencia compartible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GRU (2 capas, dropout 0,1, warmup de 4.000 pasos) |
| Parametros totales | 100M (presupuesto declarado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | PyTorch (`.pt`) |
| Tamano del repositorio | 1,2 GB |
| Libreria | pytorch |
| Pipeline | no disponible |
| Fecha de creacion | 2026-11-15 |
| Ultima actualizacion | 2026-11-17 |
| Descargas | 31 |
| Likes | 0 |

## Arquitectura y entrenamiento

El modelo es una red recurrente GRU de dos capas con dropout de 0,1 y un calentamiento (warmup) de 4.000 pasos, con un presupuesto de 100 millones de parametros. La configuracion concreta corresponde al indice 6 de las 25 configuraciones evaluadas durante la busqueda, seleccionada por la regla de seleccion del propio estudio; el archivo `selection.json` recoge las puntuaciones de esa seleccion. El checkpoint principal es `final.pt`, y `seed_1.pt` y `seed_2.pt` son la misma configuracion reentrenada con semillas distintas, lo que permite estimar la varianza entre ejecuciones.

La receta de entrenamiento se identifica como "(h) reward-only (the task outputs)". Los datos proceden de varias bases de datos publicas de fusion: FAIR-MAST (UKAEA), la base de datos internacional de confinamiento H-mode HDB5 (DB5.2.3), la release publica de 2008 de la base de perfiles multi-tokamak PR08 del ITPA, la Open Density Limit Database de Alcator C-Mod y la base de datos de transicion L-H de TCV (conjunto limitado). El modelo se entrena para predecir la salida de la tarea a partir de la dinamica del plasma; no se documentan en la informacion disponible el numero exacto de tokens, la composicion detallada del dataset ni si hubo RLHF o DPO, algo esperable en un modelo de series temporales fisicas y no de lenguaje.

## Capacidades

- Modelado de series temporales de plasmas de tokamak: aprende la evolucion temporal de variables fisicas del plasma a partir de datos experimentales.
- Prediccion de la salida de la tarea de world model definida por el estudio (receta "h").
- Reproducibilidad experimental: incluye tres checkpoints (final y dos semillas) para evaluar la estabilidad del entrenamiento.
- Trazabilidad de la seleccion: `selection.json` documenta las puntuaciones que justifican la eleccion del checkpoint.
- Integridad de artefactos: `manifest.json` contiene ruta, tamano y SHA-256 de cada archivo.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, capacidades multilingues, vision ni audio; no es un modelo de lenguaje.
- No dispone de modo thinking ni de etiquetas think.

## Casos de uso

- Prediccion de la evolucion de descargas en tokamak: dado un estado inicial del plasma y una secuencia de actuaciones, el modelo estima la trayectoria temporal de las variables de salida, lo que permite planificar disparos sin consumir tiempo de maquina.
- Estudio de transiciones de confinamiento: con datos de la base L-H de TCV, el modelo puede emplearse para analizar la dinamica de la transicion L-H y comparar predicciones con medidas experimentales.
- Analisis de limites de densidad: entrenado con la Open Density Limit Database de Alcator C-Mod, sirve para explorar el comportamiento del plasma cerca del limite de densidad.
- Validacion cruzada entre maquinas: al combinar FAIR-MAST, HDB5 y PR08, permite estudiar la transferibilidad del modelo entre distintos tokamaks y regimes.
- Reproduccion de resultados cientificos: los checkpoints `final.pt`, `seed_1.pt` y `seed_2.pt` permiten replicar el experimento y medir la variabilidad entre semillas.
- Docencia e investigacion en control de fusion: el modelo sirve como banco de pruebas de bajo coste para tecnicas de modelado de mundo y control predictivo en plasmas.
- Auditoria de artefactos de ML cientifico: `manifest.json` y `selection.json` facilitan la verificacion de integridad y la revision de la metodologia de seleccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; con 100M parametros y pesos en precision completa (fp32), el modelo ocuparia del orden de 400 MB, pero no se documenta la precision de entrenamiento ni el formato de inferencia.
- GPU recomendadas: no disponible. Un modelo de 100M parametros es viable en GPU de consumo, pero no se especifican modelos concretos.
- Cabe en GPU de consumo: probablemente si, dado el tamano, aunque no se confirma en la informacion disponible.
- Opciones de despliegue: no disponible; los pesos son archivos PyTorch (`.pt`) guardados por el codigo de entrenamiento, sin integracion documentada con vLLM, llama.cpp, Ollama o TGI (herramientas orientadas a modelos de lenguaje).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. No se han proporcionado modelos comparables de la misma categoria (world models de plasmas de tokamak con arquitectura GRU) en la informacion disponible.

## Limitaciones y advertencias

- Es un modelo de dominio especifico (plasmas de tokamak) y no un modelo de lenguaje: no debe evaluarse con benchmarks de texto, codigo o razonamiento general.
- La model card no documenta sesgos, tasas de alucinacion ni limites de contexto; al ser un modelo fisico, el riesgo principal es la extrapolacion fuera de la distribucion de los datos de entrenamiento.
- El rendimiento depende de la cobertura y calidad de las bases de datos de origen (FAIR-MAST, HDB5, PR08, Alcator C-Mod, TCV); los regimenes poco representados pueden predecirse con menor fidelidad.
- La licencia CC BY-SA 4.0 impone atribucion y compartir igual: los trabajos derivados deben distribuirse bajo la misma licencia, lo que puede condicionar su uso en productos propietarios.
- Los datos de PR08 no tienen licencia formal y se proporcionan "tal cual", con la condicion de citar el paper; conviene revisar las obligaciones de atribucion antes de publicar resultados.
- El repositorio declara 31 descargas y 0 likes, y el nombre del modelo cambio el 17 de noviembre de 2026 (antes designaba un GRU de diseno inicial ya retirado); verificar la revision `paper` (commit `0875544131275e18d1d837f5577fdea382c8ee37`) para reproducir exactamente los resultados del paper.
- No se documentan requisitos de hardware, latencia ni procesos de cuantizacion, lo que dificulta planificar un despliegue en produccion.
- El tag `paper` no se mueve, pero el resto de archivos en `main` pueden cambiar; fijar el commit para garantizar reproducibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/fusion-world-model/gru_100m_h-task-outputs
- Revision `paper` (commit): https://huggingface.co/fusion-world-model/gru_100m_h-task-outputs/tree/0875544131275e18d1d837f5577fdea382c8ee37
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
- FAIR-MAST (UKAEA), Jackson et al. 2025, IEEE Trans. Plasma Sci. 53, 2440: https://doi.org/10.1109/TPS.2025.3583419
- FAIR-MAST, Jackson et al. 2024, SoftwareX 27, 101869: https://doi.org/10.1016/j.softx.2024.101869
- HDB5, Verdoolaege et al. 2021, Nucl. Fusion 61, 076006: https://doi.org/10.1088/1741-4326/abdb91
- PR08, Roach et al. 2008, Nucl. Fusion 48, 125001: https://doi.org/10.1088/0029-5515/48/12/125001
- Open Density Limit Database (Alcator C-Mod): https://github.com/MIT-PSFC/open_density_limit_database
- TCV L-H transition database, Labit y Pau (2025), Zenodo: https://doi.org/10.5281/zenodo.14996664
- TCV, Labit et al., Plasma Phys. Control. Fusion (2025): https://doi.org/10.1088/1361-6587/adc8ce
