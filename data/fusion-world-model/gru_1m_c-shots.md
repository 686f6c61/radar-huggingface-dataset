# fusion-world-model/gru_1m_c-shots

## Resumen

`gru_1m_c-shots` es un checkpoint de un modelo del mundo (world model) para plasmas de tokamak, desarrollado por el usuario `fusion-world-model`. No es un modelo de lenguaje: es un modelo de series temporales basado en una red recurrente GRU que aprende la dinamica de plasmas de fusion y se usa para prediccion y simulacion de estados de plasma en reactores de tipo tokamak. El modelo forma parte de un estudio mas amplio sobre modelos del mundo aplicados a control y prediccion de fusion nuclear.

El checkpoint publicado corresponde a la configuracion ganadora de una busqueda de 30 configuraciones: una GRU de 2 capas con dropout 0.1, warmup de 4.000 pasos y un presupuesto de parametros de 1M. La receta de entrenamiento es la denominada "(c) shots only", es decir, entrenada unicamente con datos de disparos (shots) experimentales. El repositorio incluye el checkpoint elegido (`final.pt`), dos replicas con semillas distintas (`seed_1.pt`, `seed_2.pt`), la configuracion de entrenamiento, el registro de seleccion y un manifiesto con hashes SHA-256.

La relevancia de este modelo es acotada y muy especializada: se enmarca en la investigacion sobre modelos predictivos para plasmas de fusion, un area donde los modelos del mundo empiezan a aplicarse a problemas de control y planificacion. No esta pensado para uso general ni para inferencia en produccion fuera del dominio de la fusion. El checkpoint etiquetado `paper` (commit `7ab2a08a11fce1457974c1c88fe6937ab36743e2`) es el que corresponde al articulo asociado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GRU (2 capas, dropout 0.1, warmup de 4.000 pasos) |
| Parametros totales | 1M (presupuesto declarado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de series temporales, no de texto) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | PyTorch (`.pt`) |

## Arquitectura y entrenamiento

El modelo es una red neuronal recurrente de tipo GRU con dos capas y dropout de 0.1, entrenada con un warmup de 4.000 pasos y un presupuesto de 1M de parametros. La configuracion concreta corresponde al indice 20 de las 30 configuraciones exploradas en una busqueda de hiperparametros; el criterio de seleccion se documenta en `selection.json`. Se publican dos replicas adicionales con semillas de entrenamiento distintas (`seed_1.pt`, `seed_2.pt`) para evaluar la variabilidad del entrenamiento.

La receta de entrenamiento es "(c) shots only", lo que indica que el modelo se entreno exclusivamente con datos de disparos experimentales de tokamak. Los datos proceden de FAIR-MAST (UKAEA, CC BY-SA 4.0), la base de datos internacional HDB5 (DB5.2.3, CC BY 4.0), el release publico 2008 de la base de perfiles multi-tokamak del ITPA (PR08), la Open Density Limit Database de Alcator C-Mod y la base de datos de transiciones L-H de TCV. No se dispone de informacion sobre el numero de tokens, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO (no aplicables en este dominio). No se documentan innovaciones tecnicas adicionales mas alla de la propia arquitectura GRU y el esquema de seleccion de configuraciones.

## Capacidades

- Prediccion de la evolucion temporal de estados de plasma en tokamaks a partir de datos de disparos.
- Modelado de dinamica de series temporales fisicas en el dominio de la fusion.
- Simulacion de estados de plasma para experimentacion y planificacion de escenarios.
- Capacidad de generar trayectorias de estado condicionadas a la configuracion del plasma.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso en el sentido de los modelos de lenguaje.
- No tiene capacidades multilingues (no procesa texto).
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Prediccion de la evolucion del plasma en tokamaks: el modelo puede usarse para anticipar la trayectoria temporal de variables de estado del plasma a partir de las condiciones iniciales de un disparo, lo que resulta util para planificar escenarios operativos.
- Control predictivo de escenarios de fusion: integrado en un lazo de control, el modelo puede servir como predictor de la dinamica del plasma para ajustar actuadores antes de que se produzcan transiciones no deseadas.
- Planificacion de experimentos en tokamaks: permite simular rapidamente el comportamiento esperado de un disparo antes de ejecutarlo en la maquina, reduciendo el coste experimental.
- Estudio de transiciones L-H: entrenado con datos de TCV, puede emplearse para analizar y predecir transiciones de confinamiento en plasmas.
- Analisis de limites de densidad: con datos de Alcator C-Mod, el modelo puede apoyar el estudio de condiciones cercanas al limite de densidad.
- Reproducibilidad de investigacion: los checkpoints con semillas distintas y el manifiesto SHA-256 permiten replicar y auditar resultados experimentales en publicaciones sobre modelos del mundo para fusion.
- Benchmarking de arquitecturas de modelos del mundo: sirve como linea base de 1M de parametros para comparar con arquitecturas mayores o alternativas en tareas de prediccion de series temporales de plasma.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio incluye `selection.json` con las puntuaciones de seleccion de las configuraciones, pero no se detallan metricas comparativas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB con 1M de parametros en precision completa; practicamente despreciable.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; no se requiere hardware de datacenter.
- Cabe en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) e incluso en CPU.
- Opciones de despliegue: PyTorch nativo (los checkpoints son archivos `.pt`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de la misma categoria (modelos del mundo para plasmas de tokamak con presupuesto de 1M de parametros y receta "shots only").

## Limitaciones y advertencias

- Modelo altamente especializado: no es un modelo de lenguaje ni un modelo de proposito general; su uso fuera del dominio de la fusion no es viable.
- Sesgos conocidos: no documentados, pero al entrenarse con datos de un conjunto limitado de tokamaks (FAIR-MAST, TCV, Alcator C-Mod, entre otros) puede no generalizar a maquinas o regimenes no representados.
- Riesgo de alucinacion: en el sentido de generar predicciones fisicamente implausibles fuera de la distribucion de entrenamiento; no se documentan evaluaciones de robustez.
- Limitaciones de contexto o idioma: no aplica idioma; la longitud de contexto temporal no esta documentada.
- Restricciones de licencia: CC BY-SA 4.0 exige atribucion y compartir bajo la misma licencia las obras derivadas; los datos de entrenamiento incluyen PR08 sin licencia formal, con obligacion de citar.
- Caveats para produccion: no se documentan metricas de rendimiento, latencia ni validacion fuera de distribucion; el modelo esta pensado para investigacion, no para despliegue en produccion sin validacion adicional.
- El nombre del repositorio cambio de significado el 17 de noviembre de 2026; hasta esa fecha correspondia a una GRU de diseno inicial ya eliminada, lo que puede generar confusion en referencias antiguas.

## Enlaces

- Hugging Face: https://huggingface.co/fusion-world-model/gru_1m_c-shots
- Commit del checkpoint del paper: https://huggingface.co/fusion-world-model/gru_1m_c-shots/tree/7ab2a08a11fce1457974c1c88fe6937ab36743e2
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
- FAIR-MAST (UKAEA): Jackson et al. 2025, IEEE Trans. Plasma Sci. 53, 2440, doi:10.1109/TPS.2025.3583419
- FAIR-MAST (software): Jackson et al. 2024, SoftwareX 27, 101869, doi:10.1016/j.softx.2024.101869
- HDB5 (DB5.2.3): Verdoolaege et al. 2021, Nucl. Fusion 61, 076006, doi:10.1088/1741-4326/abdb91
- PR08 (ITPA): Roach et al. 2008, Nucl. Fusion 48, 125001, doi:10.1088/0029-5515/48/12/125001
- Open Density Limit Database (Alcator C-Mod): https://github.com/MIT-PSFC/open_density_limit_database
- TCV L-H transition database: Labit and Pau (2025), Zenodo doi:10.5281/zenodo.14996664
- TCV L-H transition (paper): Labit et al., Plasma Phys. Control. Fusion (2025), doi:10.1088/1361-6587/adc8ce
