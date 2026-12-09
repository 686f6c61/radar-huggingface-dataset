# fusion-world-model/gru_1m_h-task-outputs

## Resumen

`gru_1m_h-task-outputs` es un conjunto de checkpoints de un modelo de mundo (world model) para plasmas de tokamak, desarrollado por el usuario `fusion-world-model` y publicado en Hugging Face. No es un modelo de lenguaje: es un modelo de series temporales basado en una red GRU que aprende la dinamica de plasmas de fusion y se entrena para predecir las salidas de una tarea concreta (receta "h", reward-only). El checkpoint principal, `final.pt`, corresponde a la configuracion de indice 11 de las 30 exploradas en una busqueda de hiperparametros, seleccionada por la regla de seleccion del propio estudio.

El modelo tiene un presupuesto de 1 millon de parametros y una arquitectura GRU de 2 capas con dropout 0,1 y un calentamiento (warmup) de 4000 pasos. Se distribuye junto con dos replicas entrenadas con semillas distintas (`seed_1.pt`, `seed_2.pt`), el fichero de configuracion de entrenamiento, el registro de seleccion y un manifiesto con hashes SHA-256 de todos los ficheros.

Su relevancia es acotada y muy especifica: sirve como artefacto reproducible de un estudio sobre modelos de mundo aplicados a control y prediccion de plasmas en reactores de fusion, no como modelo de proposito general. La version del checkpoint que aparece en la publicacion esta etiquetada con el tag `paper`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GRU (2 capas, dropout 0,1, warmup de 4000 pasos) |
| Parametros totales | 1M (presupuesto de parametros) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de series temporales, no linguistico) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | PyTorch (`.pt`) |

## Arquitectura y entrenamiento

La arquitectura es una red recurrente GRU de dos capas con dropout de 0,1 y una fase de calentamiento del learning rate de 4000 pasos. El modelo se entrena como world model de plasmas de tokamak: recibe secuencias temporales de variables del plasma y produce las salidas asociadas a la tarea definida por la receta "h" (reward-only). El presupuesto de parametros se fija en 1 millon, lo que lo situa en la categoria de modelos ligeros orientados a simulacion y control en tiempo real mas que a modelado de alta fidelidad.

El entrenamiento se realizo sobre datos de bases de datos publicas de fusion, con la siguiente atribucion segun la model card: FAIR-MAST (UKAEA, CC BY-SA 4.0), HDB5 / International Global H-Mode Confinement Database DB5.2.3 (CC BY 4.0), PR08 / ITPA multi-tokamak profile database (sin licencia formal, con requisito de citacion), Open Density Limit Database de Alcator C-Mod (datos CC BY, codigo MIT) y la base de datos de transiciones L-H de TCV (CC BY 4.0). La seleccion del checkpoint final se hizo mediante una busqueda sobre 30 configuraciones, con los scores registrados en `selection.json`. No se detalla en la informacion disponible el numero de tokens ni la composicion exacta del dataset, ni si hubo RLHF o DPO (poco probable en este dominio).

## Capacidades

- Prediccion de series temporales de variables de plasma en tokamaks.
- Modelado de dinamica de plasmas como world model (prediccion del siguiente estado o de salidas de tarea).
- Generacion de salidas asociadas a la tarea "h" (reward-only) definida en el estudio.
- Reproducibilidad mediante semillas multiples (`seed_1.pt`, `seed_2.pt`).
- No soporta tool calling, function calling ni razonamiento multi-paso.
- No tiene capacidades multilingues ni de generacion de texto.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Investigacion en control de plasmas: usar el modelo como predictor ligero de la evolucion del plasma para probar estrategias de control en simulacion antes de llevarlas a un tokamak real.
- Reproduccion de resultados academicos: cargar el checkpoint del tag `paper` para replicar las cifras del estudio original sobre modelos de mundo en fusion.
- Estudio de sensibilidad a semillas: comparar `final.pt` con `seed_1.pt` y `seed_2.pt` para medir la varianza del entrenamiento en un modelo de 1M de parametros.
- Benchmark de modelos de mundo en dominios cientificos: emplear este checkpoint como linea base ligera frente a modelos mas grandes en tareas de prediccion de series temporales fisicas.
- Prototipado de pipelines de inferencia en tiempo real: al tener solo 1M de parametros, puede ejecutarse en CPU o GPU de gama baja para experimentar con latencias de control.
- Docencia y formacion: ejemplo reproducible de entrenamiento de una GRU como world model sobre datos publicos de fusion, con atribucion de fuentes y licencias claras.
- Auditoria de datos cientificos: el `manifest.json` con hashes SHA-256 permite verificar la integridad de los artefactos en flujos de validacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB (modelo de 1M de parametros en precision completa).
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; tambien es viable en CPU.
- Cabe en cualquier GPU consumer (GTX 1060, RTX 3060, RTX 4090, etc.) y en la mayoria de entornos sin GPU.
- Opciones de despliegue: PyTorch nativo (carga directa de los `.pt`); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (world models de plasmas de tokamak con presupuesto de 1M de parametros).

## Limitaciones y advertencias

- Modelo de dominio muy especifico (plasmas de tokamak); no es utilizable fuera de ese contexto.
- Presupuesto de 1M de parametros: capacidad limitada para capturar dinamicas complejas del plasma.
- No se documentan sesgos, pero los datos de entrenamiento provienen de un conjunto reducido de tokamaks y campanas experimentales, lo que puede limitar la generalizacion a otras maquinas o regimenes.
- Riesgo de alucinacion no aplica en el sentido linguistico, pero si existe riesgo de predicciones fisicamente inconsistentes fuera del dominio de entrenamiento.
- Licencia CC BY-SA 4.0: permite uso comercial con atribucion y con obligacion de compartir bajo la misma licencia las obras derivadas; hay que revisar las condiciones de cada base de datos de origen (PR08 no tiene licencia formal y exige citacion).
- El nombre del repositorio cambio el 17 de noviembre de 2026: hasta esa fecha correspondia a un GRU de diseno inicial ya retirado; conviene fijar el tag `paper` para reproducibilidad.
- No hay informacion sobre el pipeline de Hugging Face ni sobre el formato de entrada esperado; es necesario consultar `config.json` y el codigo de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/fusion-world-model/gru_1m_h-task-outputs
- FAIR-MAST (UKAEA): Jackson et al. 2025, IEEE Trans. Plasma Sci. 53, 2440, doi:10.1109/TPS.2025.3583419
- FAIR-MAST software: Jackson et al. 2024, SoftwareX 27, 101869, doi:10.1016/j.softx.2024.101869
- HDB5 / International Global H-Mode Confinement Database: Verdoolaege et al. 2021, Nucl. Fusion 61, 076006, doi:10.1088/1741-4326/abdb91
- PR08 / ITPA multi-tokamak profile database: Roach et al. 2008, Nucl. Fusion 48, 125001, doi:10.1088/0029-5515/48/12/125001
- Open Density Limit Database (Alcator C-Mod): https://github.com/MIT-PSFC/open_density_limit_database
- TCV L-H transition database: Labit y Pau (2025), Zenodo doi:10.5281/zenodo.14996664
- TCV L-H transition, articulo: Labit et al., Plasma Phys. Control. Fusion (2025), doi:10.1088/1361-6587/adc8ce
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
