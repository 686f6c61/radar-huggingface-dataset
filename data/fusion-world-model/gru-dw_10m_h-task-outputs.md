# fusion-world-model/gru-dw_10m_h-task-outputs

## Resumen

`gru-dw_10m_h-task-outputs` es un world model (modelo del mundo) de plasmas de tokamak desarrollado por el proyecto fusion-world-model y publicado en Hugging Face. Se trata de una red neuronal recurrente de tipo GRU de aproximadamente 10 millones de parametros que aprende a predecir la evolucion temporal de un plasma de fusion, una tarea de series temporales cientificas orientada al control y la planificacion de experimentos en reactores de tipo tokamak.

El modelo forma parte de un estudio mas amplio sobre world models aplicados a fusion nuclear, con una receta de entrenamiento denominada "h" (reward-only) que corresponde a los outputs de la tarea. La arquitectura ganadora de su busqueda de diseno fue una GRU de 2 capas con dropout 0.1 y un calentamiento (warmup) de 4.000 pasos. El checkpoint publicado como `final.pt` corresponde a la configuracion de indice 20 de las 25 configuraciones evaluadas en la busqueda, seleccionada por la regla de seleccion del propio estudio.

Su relevancia actual radica en que aplica tecnicas de modelado generativo y world models a un dominio cientifico de alta complejidad como es la fisica de plasmas en tokamaks, con datos de bases de datos internacionales de referencia (FAIR-MAST, HDB5, PR08, entre otras). El repositorio incluye checkpoints con semillas alternativas para reproducibilidad y un manifiesto con hashes SHA-256 de todos los ficheros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GRU (gated recurrent unit), 2 capas, dropout 0.1 |
| Parametros totales | ~10M (presupuesto de 10M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de series temporales, no linguistico) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | PyTorch (`.pt`) |

## Arquitectura y entrenamiento

La arquitectura es una red neuronal recurrente de tipo GRU con dos capas y dropout de 0.1, entrenada con un calentamiento (warmup) de 4.000 pasos. El modelo opera sobre series temporales de datos de plasmas de tokamak y esta dimensionado con un presupuesto de aproximadamente 10 millones de parametros. No se trata de un transformer ni de un modelo de lenguaje, sino de un modelo secuencial especializado en la dinamica temporal de un sistema fisico.

El entrenamiento utilizo la receta (h) reward-only, que corresponde a los outputs de la tarea. Los datos de entrenamiento provienen de varias bases de datos cientificas de referencia en fusion: FAIR-MAST (UKAEA), la International Global H-Mode Confinement Database (HDB5, DB5.2.3), PR08 (ITPA multi-tokamak profile database), la Open Density Limit Database (Alcator C-Mod) y la base de datos de transicion L-H de TCV. El repositorio incluye `final.pt` (configuracion seleccionada), `seed_1.pt` y `seed_2.pt` (misma configuracion con otras semillas), `config.json` (configuracion de entrenamiento), `selection.json` (puntuaciones de seleccion) y `manifest.json` (rutas, tamanos y SHA-256 de cada fichero). Existe una revision etiquetada `paper` con el checkpoint exacto del articulo.

## Capacidades

- Prediccion de la evolucion temporal de plasmas de tokamak a partir de series temporales de datos experimentales.
- Modelado de la dinamica de confinamiento en modo H (H-mode) y de transiciones L-H.
- Aprendizaje de la relacion entre parametros operativos y outputs de la tarea (receta reward-only).
- Reproducibilidad mediante multiples semillas de entrenamiento (`seed_1.pt`, `seed_2.pt`).
- Modelo del mundo (world model) para planificacion y simulacion de escenarios de plasma.
- No soporta tool calling, function calling ni razonamiento multi-paso en el sentido de los LLM.
- No es un modelo multilingue ni genera texto: su salida es numerica (series temporales).
- No dispone de modo de razonamiento (thinking mode), vision ni audio.

## Casos de uso

- Prediccion de la evolucion temporal de un plasma en tokamak: el modelo recibe una secuencia de estados del plasma y predice los estados futuros, lo que permite anticipar el comportamiento del confinamiento en experimentos de fusion.
- Planificacion de escenarios operativos: dado que es un world model, puede usarse para simular el efecto de cambios en parametros de control antes de aplicarlos en el tokamak real, reduciendo el coste y el riesgo de los experimentos.
- Estudio de transiciones L-H: el modelo puede emplearse para analizar y predecir las condiciones bajo las cuales se produce la transicion entre regimenes de confinamiento, a partir de los datos de TCV incluidos en el entrenamiento.
- Analisis de limites de densidad: entrenado con la Open Density Limit Database de Alcator C-Mod, puede apoyar el estudio de los limites operativos de densidad del plasma.
- Investigacion en modelado de series temporales cientificas: sirve como referencia reproducible (multiples semillas, manifiesto con hashes) para comparar arquitecturas recurrentes en dominios fisicos.
- Reproduccion de resultados academicos: la revision `paper` y los ficheros de seleccion permiten replicar exactamente los resultados del articulo asociado.
- Desarrollo de controladores basados en modelo: el world model puede integrarse en bucles de control predictivo (MPC) para regular parametros del plasma en tiempo de simulacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con ~10M de parametros, el modelo ocupa del orden de decenas de MB en precision completa (FP32), por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; una RTX 3060, RTX 4090 o incluso CPU son suficientes.
- Cabe en GPU consumer: si, en practicamente todas las GPU dedicadas modernas y tambien en CPU.
- Opciones de despliegue: PyTorch nativo (los checkpoints son ficheros `.pt` guardados por el codigo de entrenamiento); no se indica soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. Se trata de un modelo de dominio muy especifico (world model de plasmas de tokamak) para el que no se han facilitado alternativas en la informacion disponible.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| gru-dw_10m_h-task-outputs | ~10M | no disponible | CC BY-SA 4.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo de dominio muy especifico: solo es valido para datos de plasmas de tokamak similares a los del entrenamiento; no es un modelo de proposito general.
- Riesgo de extrapolacion: al ser un world model entrenado con bases de datos concretas, su prediccion fuera del regimen de entrenamiento puede degradarse sin aviso.
- Sin datos de benchmarks publicados en la informacion disponible, por lo que el rendimiento real no puede verificarse a partir de la ficha.
- Licencia CC BY-SA 4.0: permite uso comercial con atribucion y compartir bajo la misma licencia; las obras derivadas deben distribuirse con la misma licencia.
- Obligaciones de atribucion adicionales: los datos de entrenamiento imponen citas especificas (FAIR-MAST, HDB5, PR08, Open Density Limit Database, TCV) que deben respetarse en publicaciones y presentaciones.
- PR08 se distribuye sin licencia formal y "tal cual", con la unica condicion de citar su articulo; conviene revisar las condiciones antes de un uso comercial.
- No es un modelo linguistico: no procesa texto ni responde a prompts en lenguaje natural; la interfaz es numerica (series temporales).
- El nombre del repositorio cambio el 17 de noviembre de 2026 (antes correspondia a un GRU de diseno inicial ya eliminado); verificar la revision `paper` para resultados reproducibles.

## Enlaces

- Hugging Face: https://huggingface.co/fusion-world-model/gru-dw_10m_h-task-outputs
- Revision `paper` (commit): https://huggingface.co/fusion-world-model/gru-dw_10m_h-task-outputs/tree/3474821fc7056613111ecc1c77f253f3f672b948
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
- FAIR-MAST (UKAEA): Jackson et al. 2025, IEEE Trans. Plasma Sci. 53, 2440, doi:10.1109/TPS.2025.3583419
- FAIR-MAST (software): Jackson et al. 2024, SoftwareX 27, 101869, doi:10.1016/j.softx.2024.101869
- HDB5 (International Global H-Mode Confinement Database): Verdoolaege et al. 2021, Nucl. Fusion 61, 076006, doi:10.1088/1741-4326/abdb91
- PR08 (ITPA multi-tokamak profile database): Roach et al. 2008, Nucl. Fusion 48, 125001, doi:10.1088/0029-5515/48/12/125001
- Open Density Limit Database (Alcator C-Mod): https://github.com/MIT-PSFC/open_density_limit_database
- TCV L-H transition database: Labit and Pau (2025), Zenodo doi:10.5281/zenodo.14996664
- TCV (articulo): Labit et al., Plasma Phys. Control. Fusion (2025), doi:10.1088/1361-6587/adc8ce
