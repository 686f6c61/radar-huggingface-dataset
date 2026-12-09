# fusion-world-model/gru-dw_10m_d-sim-to-shots

## Resumen

`gru-dw_10m_d-sim-to-shots` es un modelo del mundo (world model) para plasmas de tokamak desarrollado por el proyecto fusion-world-model. No es un modelo de lenguaje: es una red recurrente GRU de aproximadamente 10 millones de parametros entrenada para predecir la evolucion temporal de un plasma de fusion, un problema de series temporales fisicas de alta dimensionalidad. El modelo se publica como parte del material reproducible de un articulo cientifico sobre modelos del mundo aplicados a tokamak.

La receta de entrenamiento es en dos fases: primero un preentrenamiento sobre datos de simulador y despues un ajuste sobre descargas reales de tokamak (shots). La arquitectura concreta es la configuracion ganadora de la busqueda de diseno de su piloto: 2 capas, dropout de 0,1 y un calentamiento (warmup) de 4000 pasos. El repositorio contiene el checkpoint elegido (`final.pt`), dos replicas con semillas distintas, la configuracion de entrenamiento, el registro de seleccion y un manifiesto con hashes.

Su relevancia es acotada pero clara: ofrece un punto de referencia reproducible y abierto (CC BY-SA 4.0) para quien investigue modelos predictivos de plasmas en reactores de fusion, con trazabilidad completa de los datos de entrenamiento y de las fuentes de atribucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GRU (red neuronal recurrente con compuertas), 2 capas, dropout 0,1 |
| Parametros totales | presupuesto de 10M (aproximadamente 10 millones) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de series temporales, no de lenguaje) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | PyTorch (`.pt`), guardados por el codigo de entrenamiento |

## Arquitectura y entrenamiento

El modelo es una GRU de dos capas con dropout de 0,1 y un calentamiento de 4000 pasos, entrenada con un presupuesto de 10 millones de parametros. La receta, etiquetada como (d), consiste en un preentrenamiento sobre datos de simulador seguido de un ajuste sobre descargas reales de tokamak. El checkpoint publicado (`final.pt`) corresponde a la configuracion de indice 19 de las 30 que entreno la busqueda, seleccionada por la regla de seleccion del propio estudio; `selection.json` recoge las puntuaciones de esa seleccion.

Los datos de entrenamiento pueden apoyarse en un conjunto amplio de fuentes fisicas de acceso publico, entre ellas FAIR-MAST (UKAEA), la base de datos HDB5 de confinamiento H, PR08 del ITPA, la Open Density Limit Database de Alcator C-Mod, la base de transicion L-H de TCV, OpenSTEP, SPARCPublic de Commonwealth Fusion Systems, las tablas de flujos QuaLiKiz QLKNN10D y QLKNN11D, y descripciones de maquina de ITER, MAST Upgrade, SPARC y STEP. La model card no detalla el numero de tokens ni la composicion exacta del dataset, ni si hubo etapas de RLHF o DPO (no aplicables en este dominio).

## Capacidades

- Prediccion de la evolucion temporal de plasmas de tokamak a partir de datos de simulador y de descargas reales.
- Modelado de series temporales fisicas de alta dimensionalidad con una red recurrente compacta (10M de parametros).
- Transferencia simulador a datos reales mediante la receta de preentrenamiento y ajuste.
- Reproducibilidad: se publican el checkpoint elegido, dos replicas con semillas alternativas, la configuracion y el manifiesto con hashes.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni agentes.
- No tiene capacidades multilingues (no procesa texto).
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Investigacion en control de plasma: usar el modelo como predictor de la evolucion del plasma en estudios de escenarios de operacion, aprovechando el ajuste sobre descargas reales.
- Reproduccion de resultados cientificos: cargar el checkpoint de la revision `paper` para replicar las cifras del articulo con la configuracion exacta.
- Comparacion de recetas de entrenamiento: entrenar variantes con las semillas `seed_1` y `seed_2` para medir la varianza entre semillas de la misma configuracion.
- Prototipado de modelos del mundo en fusion: emplear la GRU de 10M como linea base ligera frente a arquitecturas mayores en experimentos de prediccion de series temporales de tokamak.
- Analisis de sensibilidad a datos de simulador: evaluar como cambia el rendimiento al variar la proporcion de preentrenamiento con simulador frente al ajuste con shots.
- Docencia y divulgacion: usar un modelo compacto y abierto para ilustrar el flujo completo de un estudio de aprendizaje automatico aplicado a fusion, desde la busqueda de diseno hasta la seleccion del checkpoint.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy reducida por el tamano del modelo (10M de parametros, repositorio de 0,1 GB); cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos unos pocos GB de VRAM; no requiere A100 ni H100.
- Cabe en GPU consumer: si, en practicamente todas las tarjetas actuales, e incluso en CPU para inferencia.
- Opciones de despliegue: PyTorch nativo (los pesos son ficheros `.pt`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye otros modelos del mundo para plasmas de tokamak con los que comparar parametros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- Modelo de dominio especifico (plasmas de tokamak); no es un modelo de lenguaje ni sirve para tareas generales de texto.
- No se documentan sesgos, pero al entrenarse con bases de datos de maquinas concretas puede no generalizar a tokamaks fuera de esa distribucion.
- Riesgo de error de prediccion fuera del regimen cubierto por los datos de entrenamiento; no se publican metricas de error en la informacion disponible.
- Licencia CC BY-SA 4.0: permite uso comercial con atribucion y obliga a compartir las obras derivadas bajo la misma licencia.
- Requiere cumplir las atribuciones de las fuentes de datos (FAIR-MAST, HDB5, PR08, Alcator C-Mod, TCV, OpenSTEP, SPARCPublic, QLKNN, descripciones de maquina), algunas con condiciones especificas de cita.
- El nombre del repositorio cambio el 17 de noviembre de 2026: hasta esa fecha correspondia a una GRU de diseno inicial ya retirada; conviene fijar la revision `paper` para resultados reproducibles.
- Para produccion, verificar la revision y el commit concretos, ya que las etiquetas no se mueven pero el resto de ficheros de `main` pueden cambiar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fusion-world-model/gru-dw_10m_d-sim-to-shots
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
- FAIR-MAST (UKAEA), Jackson et al. 2025, IEEE Trans. Plasma Sci. 53, 2440: doi:10.1109/TPS.2025.3583419
- FAIR-MAST, Jackson et al. 2024, SoftwareX 27, 101869: doi:10.1016/j.softx.2024.101869
- HDB5, Verdoolaege et al. 2021, Nucl. Fusion 61, 076006: doi:10.1088/1741-4326/abdb91
- PR08, Roach et al. 2008, Nucl. Fusion 48, 125001: doi:10.1088/0029-5515/48/12/125001
- Open Density Limit Database (MIT PSFC): https://github.com/MIT-PSFC/open_density_limit_database
- TCV L-H transition database, Labit y Pau (2025): doi:10.5281/zenodo.14996664
- TCV, Labit et al., Plasma Phys. Control. Fusion (2025): doi:10.1088/1361-6587/adc8ce
- OpenSTEP, STEP SPP-001: doi:10.14468/07jt-s540
- Hudoba et al. 2024, Nucl. Fusion 64, 086055: doi:10.1088/1741-4326/ad6011
- Tholerus et al. 2024, Nucl. Fusion 64, 106030: doi:10.1088/1741-4326/ad56a2
- SPARC, Creely et al., J. Plasma Phys. 86, 865860502 (2020): doi:10.1017/S0022377820001043
- QLKNN10D v1.0: doi:10.5281/zenodo.3497066
- QLKNN11D v1.0.0: doi:10.5281/zenodo.8017522
- van de Plassche et al. 2020, Phys. Plasmas 27, 022310: doi:10.1063/1.5134126
- STEP, Meyer y STEP Team, Phil. Trans. R. Soc. A 382 (2024) 20230406
