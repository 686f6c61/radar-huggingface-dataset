# fusion-world-model/gru_100m_e-joint

## Resumen

gru_100m_e-joint es un modelo de mundo (world model) para plasmas de tokamak desarrollado por el colectivo fusion-world-model. No es un modelo de lenguaje: es un modelo de series temporales basado en una red recurrente GRU que aprende la dinamica de un plasma de fusion, y se distribuye como checkpoints de PyTorch para su uso en investigacion sobre control y prediccion de plasmas.

El checkpoint publicado corresponde a la receta de entrenamiento (e) "joint training" y a una arquitectura GRU con un presupuesto de 100 millones de parametros, dos capas, dropout de 0,1 y un calentamiento (warmup) de 4000 pasos. El nombre `final.pt` designa la configuracion de indice 13 de las 25 que se exploraron en una busqueda de hiperparametros, seleccionada por la regla de seleccion del propio estudio. Se incluyen ademas los checkpoints `seed_1.pt` y `seed_2.pt`, que reentrenan la misma configuracion con otras semillas.

El modelo entrena sobre datos experimentales de tokamaks (FAIR-MAST, HDB5, PR08, TCV, SPARC, STEP, entre otros) y su interes radica en que permite simular y predecir la evolucion del plasma sin resolver las ecuaciones de la magnetohidrodinamica, lo que lo hace util para diseno de escenarios, control en tiempo real y estudio de transiciones de confinamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GRU (red neuronal recurrente con compuertas), 2 capas, dropout 0,1 |
| Parametros totales | 100M (presupuesto declarado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoints PyTorch nativos) |
| Idiomas soportados | no aplica (modelo de series temporales, no de lenguaje) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | PyTorch (`.pt`) |

## Arquitectura y entrenamiento

La arquitectura es una GRU de dos capas con dropout de 0,1 y un calentamiento de 4000 pasos, con un presupuesto de 100 millones de parametros. El modelo se entrena como world model de plasmas de tokamak, es decir, aprende a predecir la evolucion temporal de las magnitudes del plasma a partir de datos experimentales de multiples dispositivos.

La receta de entrenamiento es la (e) "joint training", que combina conjuntamente las distintas fuentes de datos de tokamaks. El proceso de seleccion entreno 25 configuraciones y eligio la de indice 13 segun la regla de seleccion del estudio; los scores de esa seleccion se guardan en `selection.json`. Los datos de entrenamiento proceden de FAIR-MAST (UKAEA), HDB5 (International Global H-Mode Confinement Database), PR08 (ITPA multi-tokamak profile database), la Open Density Limit Database de Alcator C-Mod, la base de transiciones L-H de TCV, OpenSTEP (escenario SPP-001 de STEP), SPARCPublic (Commonwealth Fusion Systems), las tablas de flujos de QuaLiKiz QLKNN10D y QLKNN11D, y descripciones de maquina de ITER, MAST Upgrade, SPARC y STEP. No se especifica el numero de tokens ni el volumen total de datos de entrenamiento.

## Capacidades

- Prediccion de la evolucion temporal de plasmas de tokamak (perfiles y magnitudes de plasma).
- Modelado conjunto de multiples dispositivos y escenarios mediante la receta de entrenamiento conjunto.
- Simulacion sustitutiva (surrogate) de la dinamica del plasma sin resolver las ecuaciones de la MHD.
- Reproducibilidad: se publican `config.json`, `selection.json` y `manifest.json` con rutas, tamanos y SHA-256 de cada fichero.
- Variabilidad entre semillas: los checkpoints `seed_1.pt` y `seed_2.pt` permiten evaluar la robustez del entrenamiento.
- No soporta tool calling, function calling, agentes ni capacidades multilingues: no es un modelo de lenguaje.

## Casos de uso

- Prediccion de escenarios de plasma: el modelo anticipa la evolucion temporal de las magnitudes del plasma en un tokamak, lo que permite evaluar la viabilidad de un escenario antes de ejecutarlo en la maquina.
- Diseno de escenarios para STEP e ITER: al entrenarse con OpenSTEP (escenario SPP-001) y descripciones de maquina de ITER y STEP, sirve para explorar configuraciones de operacion en reactores de nueva generacion.
- Estudio de transiciones de confinamiento: la inclusion de la base de transiciones L-H de TCV permite analizar condiciones de transicion entre regimenes de confinamiento.
- Analisis de limites de densidad: con la Open Density Limit Database de Alcator C-Mod, el modelo puede usarse para estudiar el limite de densidad y su dependencia de parametros de operacion.
- Control en tiempo real (prototipado): un modelo recurrente de 100M de parametros es lo bastante ligero para evaluar su latencia como componente de un lazo de control, aunque no se han publicado medidas de latencia.
- Reproducibilidad de resultados: los checkpoints con semillas alternativas y el manifiesto con SHA-256 permiten replicar y auditar experimentos de investigacion.
- Transferencia entre dispositivos: el entrenamiento conjunto sobre MAST, TCV, SPARC, STEP y otros permite estudiar la generalizacion entre maquinas de distinto tamano y geometria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio incluye `selection.json` con los scores de seleccion de las 25 configuraciones, pero no se detallan metricas de evaluacion en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Con 100M de parametros en precision de 32 bits, el peso de los pesos es de aproximadamente 400 MB; el consumo real depende de la longitud de secuencia y del tamano de lote, que no se especifican.
- GPU recomendadas: no disponible. Por tamano, cabria en GPU de consumo como RTX 3090 o RTX 4090, pero no hay datos publicados que lo confirmen.
- Cabe en GPU de consumo: probablemente si, dado el tamano de 100M de parametros, aunque no se ha verificado en la informacion disponible.
- Opciones de despliegue: los checkpoints son ficheros PyTorch (`.pt`) guardados por el codigo de entrenamiento; no se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI (herramientas orientadas a modelos de lenguaje).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye otros modelos de mundo para plasmas de tokamak con los que comparar parametros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, codigo ni mantiene conversaciones; cualquier uso en ese sentido es inadecuado.
- Ambito restringido a plasmas de tokamak: las predicciones fuera del dominio de los datos de entrenamiento (dispositivos o regimenes no representados) no estan garantizadas.
- Sin metricas publicadas: no se han divulgado resultados de benchmarks ni errores de prediccion, lo que impide evaluar su calidad de forma independiente.
- Licencia CC BY-SA 4.0: permite uso comercial, pero impone atribucion y compartir bajo la misma licencia las obras derivadas; ademas, los datos de origen tienen condiciones de atribucion especificas (FAIR-MAST, HDB5, PR08, SPARC, entre otros) que deben respetarse.
- Dependencia de datos de terceros: la licencia de los pesos se hereda de FAIR-MAST; el uso debe citar los trabajos indicados en la model card.
- Riesgo de extrapolacion: al ser un modelo sustitutivo entrenado con datos experimentales, puede producir predicciones poco fiables en regimenes alejados de la distribucion de entrenamiento.
- Sin informacion sobre sesgos, alucinacion en sentido estricto, contexto o latencia: no disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fusion-world-model/gru_100m_e-joint
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
- FAIR-MAST (UKAEA): Jackson et al. 2025, IEEE Trans. Plasma Sci. 53, 2440, doi:10.1109/TPS.2025.3583419; Jackson et al. 2024, SoftwareX 27, 101869, doi:10.1016/j.softx.2024.101869
- HDB5 (International Global H-Mode Confinement Database): Verdoolaege et al. 2021, Nucl. Fusion 61, 076006, doi:10.1088/1741-4326/abdb91
- PR08 (ITPA multi-tokamak profile database): Roach et al. 2008, Nucl. Fusion 48, 125001, doi:10.1088/0029-5515/48/12/125001
- Open Density Limit Database (Alcator C-Mod): https://github.com/MIT-PSFC/open_density_limit_database
- TCV L-H transition database: Zenodo doi:10.5281/zenodo.14996664; Labit et al., Plasma Phys. Control. Fusion (2025), doi:10.1088/1361-6587/adc8ce
- OpenSTEP (escenario SPP-001): doi:10.14468/07jt-s540; Hudoba et al., Nucl. Fusion 64, 086055 (2024); Tholerus et al., Nucl. Fusion 64, 106030 (2024)
- SPARCPublic (Commonwealth Fusion Systems): Creely et al., J. Plasma Phys. 86, 865860502 (2020)
- QLKNN10D y QLKNN11D (QuaLiKiz): Zenodo doi:10.5281/zenodo.3497066 y doi:10.5281/zenodo.8017522; van de Plassche et al., Phys. Plasmas 27, 022310 (2020), doi:10.1063/1.5134126
- Descripciones de maquina: ITER Physics Basis, Nucl. Fusion 39 (1999) 2137 y Nucl. Fusion 47 (2007) S1; MAST Upgrade, Nucl. Fusion 64 (2024), doi:10.1088/1741-4326/ad6011 y doi:10.1088/1741-4326/ad56a2; SPARC, Creely et al., J. Plasma Phys. 86 (2020) 865860502 y Phys. Plasmas 30 (2023) 090601; STEP, Meyer and the STEP Team, Phil. Trans. R. Soc. A 382 (2024) 20230406
