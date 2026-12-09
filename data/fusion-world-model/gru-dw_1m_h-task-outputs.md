# fusion-world-model/gru-dw_1m_h-task-outputs

## Resumen

`gru-dw_1m_h-task-outputs` es un conjunto de checkpoints de un modelo del mundo (world model) para plasmas de tokamak, desarrollado por el proyecto fusion-world-model. No es un modelo de lenguaje: es una red recurrente GRU de tipo time-series entrenada para predecir la evolucion temporal de un plasma de fusion, con un presupuesto de 1 millon de parametros. El repositorio contiene el checkpoint seleccionado (`final.pt`), dos replicas con semillas de entrenamiento distintas y los metadatos de la seleccion y la configuracion.

El modelo forma parte de un estudio de diseno y busqueda de configuraciones: se entrenaron 30 configuraciones y `final.pt` corresponde a la de indice 11, la mejor segun la regla de seleccion del propio estudio. La receta se etiqueta como "h reward-only (task outputs)", lo que indica que el objetivo de entrenamiento se basa unicamente en recompensa sobre las salidas de la tarea.

Su relevancia es acotada y muy especifica: sirve como referencia reproducible para investigacion en control y prediccion de plasmas en tokamaks, no como modelo de proposito general. El checkpoint del articulo esta etiquetado con el tag `paper` (commit `94fa3903fbd6589544a5a605fba55f1d8ad73220`) y el repositorio es de tamano practicamente nulo (0.0 GB reportados), coherente con un modelo de 1M parametros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GRU (2 capas, dropout 0.1, warmup de 4.000 pasos) |
| Parametros totales | 1M (presupuesto de diseno) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoints PyTorch en precision de entrenamiento) |
| Idiomas soportados | no aplica (modelo de series temporales, no de lenguaje) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | PyTorch (`.pt`) |

## Arquitectura y entrenamiento

La arquitectura es una red recurrente GRU de dos capas con dropout de 0.1 y un calentamiento (warmup) de 4.000 pasos, dentro de un presupuesto de 1 millon de parametros. La configuracion concreta de `final.pt` se documento en `config.json`. El modelo se entrena como world model de la evolucion temporal de plasmas de tokamak, es decir, aprende a predecir la dinamica del plasma a partir de datos experimentales.

La receta de entrenamiento es la "(h) reward-only (task outputs)", que optimiza exclusivamente la recompensa sobre las salidas de la tarea. El proceso de seleccion entreno 30 configuraciones y eligio la de indice 11 segun la regla de seleccion del estudio, cuyas puntuaciones se guardan en `selection.json`. Las replicas `seed_1.pt` y `seed_2.pt` reentrenan esa misma configuracion con otras semillas para medir variabilidad. Los datos de entrenamiento provienen de FAIR-MAST (UKAEA), HDB5, PR08, la Open Density Limit Database de Alcator C-Mod y la base de transiciones L-H de TCV.

## Capacidades

- Prediccion de series temporales de la evolucion de plasmas de tokamak.
- Modelado de dinamica (world model) para simulacion y analisis de escenarios de plasma.
- Reproducibilidad de resultados: checkpoints con semillas multiples y registro de seleccion.
- No soporta generacion de texto, codigo, matematicas ni vision.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso en el sentido de los LLM.
- No tiene capacidades multilingues (no procesa lenguaje natural).
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Prediccion de la evolucion temporal de un plasma en tokamak: el modelo recibe una secuencia de estados del plasma y estima los estados siguientes, util para analisis offline de descargas.
- Estudio de control y escenarios: sirve como modelo dinamico ligero (1M parametros) para probar estrategias de control en simulacion antes de llevarlas al tokamak.
- Reproduccion de resultados de investigacion: los checkpoints con semillas multiples permiten verificar la estabilidad de las conclusiones del articulo.
- Comparacion de recetas de entrenamiento: la receta reward-only y el registro de seleccion permiten contrastar con otras recetas sobre los mismos datos.
- Analisis de sensibilidad a la semilla: `seed_1.pt` y `seed_2.pt` permiten cuantificar la varianza del entrenamiento sobre la misma configuracion.
- Docencia y divulgacion en fusion: un modelo pequeno y de dominio especifico es adecuado para ilustrar el modelado de datos de tokamak sin requerir infraestructura pesada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: minima, del orden de decenas de MB para un modelo de 1M parametros en precision completa; no disponible una cifra oficial.
- GPU recomendadas: cualquier GPU moderna es suficiente; no se especifican modelos concretos.
- Cabe en GPU de consumo: si, con amplio margen (incluso en CPU para inferencia puntual).
- Opciones de despliegue: al ser checkpoints PyTorch, se cargan con PyTorch directamente; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la informacion proporcionada; no disponible.

## Limitaciones y advertencias

- Modelo de dominio muy especifico (plasmas de tokamak); no es utilizable fuera de ese ambito.
- El nombre del repositorio cambio: hasta el 17 de noviembre de 2026 pertenecia a un GRU de diseno inicial ya retirado; conviene fijar el commit o el tag `paper` para reproducibilidad.
- La licencia CC BY-SA 4.0 exige atribucion y compartir bajo la misma licencia las obras derivadas; revisar implicaciones para uso comercial.
- Los datos de entrenamiento incluyen fuentes con condiciones de atribucion propias (FAIR-MAST, HDB5, PR08, Alcator C-Mod, TCV), que deben citarse segun se indica en la model card.
- No se documentan sesgos, tasas de alucinacion ni limites de contexto; no disponibles.
- Sin resultados de benchmarks publicados en la informacion disponible, por lo que no se puede validar su rendimiento frente a alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/fusion-world-model/gru-dw_1m_h-task-outputs
- Checkpoint del articulo (tag `paper`): commit `94fa3903fbd6589544a5a605fba55f1d8ad73220`
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
- FAIR-MAST (UKAEA), Jackson et al. 2025, IEEE Trans. Plasma Sci. 53, 2440: doi:10.1109/TPS.2025.3583419
- FAIR-MAST, Jackson et al. 2024, SoftwareX 27, 101869: doi:10.1016/j.softx.2024.101869
- HDB5, Verdoolaege et al. 2021, Nucl. Fusion 61, 076006: doi:10.1088/1741-4326/abdb91
- PR08, Roach et al. 2008, Nucl. Fusion 48, 125001: doi:10.1088/0029-5515/48/12/125001
- Open Density Limit Database (Alcator C-Mod): https://github.com/MIT-PSFC/open_density_limit_database
- TCV L-H transition database, Labit y Pau (2025): doi:10.5281/zenodo.14996664
- TCV, Labit et al., Plasma Phys. Control. Fusion (2025): doi:10.1088/1361-6587/adc8ce
