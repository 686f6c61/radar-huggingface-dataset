# fusion-world-model/gru_10m_h-task-outputs

## Resumen

`gru_10m_h-task-outputs` es un checkpoint de un modelo del mundo (world model) de plasmas de tokamak, entrenado para predecir la evolucion temporal de descargas en reactores de fusion. Lo publica el usuario `fusion-world-model` en Hugging Face y se enmarca en un trabajo de investigacion sobre control y modelado de plasmas, con receta identificada como "(h) reward-only" y presupuesto de parametros de 10 millones. No es un modelo de lenguaje: es una red recurrente (GRU) orientada a series temporales cientificas.

El modelo usa una arquitectura GRU de 2 capas con dropout 0,1 y un calentamiento (warmup) de 4.000 pasos, seleccionada como la mejor de 25 configuraciones exploradas por una busqueda automatica. El repositorio contiene el checkpoint elegido (`final.pt`), dos replicas con semillas distintas (`seed_1.pt`, `seed_2.pt`), la configuracion de entrenamiento, el registro de seleccion y un manifiesto con hashes. Su relevancia radica en que ejemplifica el uso de modelos del mundo ligeros para simular y anticipar el comportamiento de plasmas en tokamaks, un area clave para el control de reactores de fusion como ITER o MAST-U.

La licencia es CC BY-SA 4.0, heredada de los datos FAIR-MAST con los que se entreno, lo que impone obligaciones de atribucion y compartir igual. El repositorio es pequeno (0,1 GB) y esta pensado para reproducir resultados de un paper, no como modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GRU recurrente, 2 capas, dropout 0,1, warmup de 4.000 pasos |
| Parametros totales | Presupuesto de 10M (10 millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (checkpoints PyTorch en punto flotante; no se documentan variantes cuantizadas) |
| Idiomas soportados | No aplica (modelo de series temporales, no linguistico) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | PyTorch (`.pt`), guardados por el codigo de entrenamiento |

## Arquitectura y entrenamiento

La arquitectura es una red neuronal recurrente de tipo GRU (Gated Recurrent Unit) con dos capas y dropout de 0,1, disenada para modelar la dinamica temporal de plasmas de tokamak. El checkpoint publicado corresponde a la configuracion de indice 20 de las 25 exploradas por la busqueda de hiperparametros, seleccionada por la regla de seleccion del propio estudio (los puntajes estan en `selection.json`). Se incluyen dos replicas entrenadas con semillas distintas para evaluar la variabilidad del entrenamiento.

Los datos de entrenamiento provienen de varias bases de datos de fusion: FAIR-MAST (UKAEA), la base de datos internacional de confinamiento H-mode HDB5 (DB5.2.3), la base de perfiles multi-tokamak PR08 del ITPA, la Open Density Limit Database de Alcator C-Mod y la base de datos de transicion L-H de TCV. La receta se etiqueta como "(h) reward-only", lo que sugiere un esquema de entrenamiento basado en recompensa sin otros terminos auxiliares, aunque la model card no detalla el algoritmo exacto (RL, ajuste supervisado con recompensa u otro). No se especifica el numero de tokens ni la composicion exacta del dataset mas alla de las fuentes citadas.

## Capacidades

- Modelado y prediccion de la evolucion temporal de plasmas de tokamak a partir de datos de descargas.
- Aprendizaje de dinamicas tipo "modelo del mundo": predice estados futuros del plasma para apoyar control y planificacion.
- Entrenamiento con receta basada en recompensa (reward-only), orientada a optimizar el comportamiento del modelo frente a objetivos del dominio.
- Reproducibilidad: incluye checkpoints con semillas distintas y registro de seleccion de hiperparametros.
- No soporta generacion de texto, codigo, vision, tool calling ni razonamiento multi-paso en el sentido de los LLM.
- Capacidades multilingues: no aplica.

## Casos de uso

- Prediccion de la evolucion de descargas en tokamaks: el modelo puede anticipar la trayectoria temporal de variables del plasma para comparar con datos experimentales de MAST-U o TCV.
- Control predictivo de plasmas: usar las predicciones del modelo del mundo como base para politicas de control que eviten disrupciones o mantengan el confinamiento.
- Estudio de transiciones L-H: modelar la transicion entre regimenes de confinamiento con los datos de TCV incluidos en el entrenamiento.
- Analisis de limites de densidad: emplear la Open Density Limit Database de Alcator C-Mod para estudiar condiciones cercanas al limite de densidad.
- Investigacion en escalado entre tokamaks: aprovechar la base multi-tokamak PR08 para evaluar la transferibilidad del modelo entre dispositivos.
- Reproduccion de resultados cientificos: los checkpoints `paper`, `final.pt` y las semillas permiten replicar y auditar los experimentos del paper asociado.
- Benchmarking de modelos del mundo en fusion: servir como linea base ligera (10M parametros) para comparar con modelos mas grandes en tareas de prediccion de series temporales de plasmas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 10M parametros, el checkpoint en punto flotante ocupa decenas de MB y la inferencia cabe en cualquier GPU consumer (por ejemplo, GTX 1650, RTX 3060) o incluso en CPU.
- GPU recomendadas: no requiere GPU dedicada; cualquier GPU moderna es suficiente. Para entrenamiento o barridos de semillas, una RTX 4090 o A100 acelera el proceso, pero no es imprescindible.
- Cabe en GPU consumer: si, en practicamente todas.
- Opciones de despliegue: PyTorch nativo (carga directa de `.pt`); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles; al ser una GRU de 10M parametros, la inferencia por paso temporal es del orden de microsegundos a milisegundos en GPU, pero no se publican cifras.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. Se trata de un checkpoint de investigacion especifico de un paper, sin linea base publicada en la model card.

## Limitaciones y advertencias

- Modelo de dominio muy especifico (plasmas de tokamak); no es util fuera de ese ambito.
- No es un modelo de lenguaje ni un modelo multimodal: no genera texto, codigo ni imagenes.
- Riesgo de extrapolacion limitado: al entrenarse con bases de datos concretas (FAIR-MAST, HDB5, PR08, Alcator C-Mod, TCV), su validez fuera de esos dispositivos y regimenes no esta garantizada.
- La licencia CC BY-SA 4.0 obliga a atribuir y a compartir las obras derivadas bajo la misma licencia; revisar implicaciones para uso comercial.
- Algunas fuentes de datos tienen licencias propias (PR08 sin licencia formal, Open Density Limit Database con CC BY no versionada), lo que puede anadir restricciones adicionales.
- No se documentan sesgos, tasas de alucinacion ni limites de contexto; al ser un modelo de series temporales, el concepto de alucinacion no aplica directamente, pero si el de prediccion erronea fuera de distribucion.
- Checkpoint de investigacion sin garantias de produccion; requiere validacion frente a datos experimentales antes de cualquier uso critico.

## Enlaces

- Hugging Face: https://huggingface.co/fusion-world-model/gru_10m_h-task-outputs
- Paper de FAIR-MAST: Jackson et al. 2025, IEEE Trans. Plasma Sci. 53, 2440, doi:10.1109/TPS.2025.3583419
- Software FAIR-MAST: Jackson et al. 2024, SoftwareX 27, 101869, doi:10.1016/j.softx.2024.101869
- HDB5 (International Global H-Mode Confinement Database): Verdoolaege et al. 2021, Nucl. Fusion 61, 076006, doi:10.1088/1741-4326/abdb91
- PR08 (ITPA multi-tokamak profile database): Roach et al. 2008, Nucl. Fusion 48, 125001, doi:10.1088/0029-5515/48/12/125001
- Open Density Limit Database (Alcator C-Mod): https://github.com/MIT-PSFC/open_density_limit_database
- TCV L-H transition database: Labit and Pau (2025), Zenodo doi:10.5281/zenodo.14996664; Labit et al., Plasma Phys. Control. Fusion (2025), doi:10.1088/1361-6587/adc8ce
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
