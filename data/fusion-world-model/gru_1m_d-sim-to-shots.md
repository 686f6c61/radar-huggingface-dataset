# fusion-world-model/gru_1m_d-sim-to-shots

## Resumen

`gru_1m_d-sim-to-shots` es un checkpoint de un modelo del mundo (world model) para plasmas de tokamak, desarrollado por el usuario `fusion-world-model`. No es un modelo de lenguaje: es una red recurrente GRU de aproximadamente 1 millon de parametros entrenada sobre series temporales de experimentos de fusion. Resuelve el problema de predecir la evolucion temporal de un plasma en un tokamak, lo que resulta util para control, planificacion de escenarios y estudio de transiciones de confinamiento.

La receta de entrenamiento es la etiquetada como (d): preentrenamiento sobre un simulador y posterior ajuste con descargas reales (shots). El checkpoint publicado como `final.pt` corresponde a la configuracion de indice 19 de las 30 que exploro la busqueda de diseno, seleccionada por la regla de seleccion del autor. El repositorio incluye ademas dos semillas alternativas (`seed_1.pt`, `seed_2.pt`) de la misma configuracion.

El modelo es relevante para la comunidad de fusion por su enfoque de mundo simulado a real (sim-to-real) y por la trazabilidad de los datos de entrenamiento, que proceden de bases publicas como FAIR-MAST, HDB5, PR08 y otras. Su tamano reducido (1M de parametros) lo hace desplegable en hardware modesto, aunque su utilidad practica esta acotada al dominio de la fisica de plasmas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GRU (2 capas, dropout 0.1, warmup de 4000 pasos) |
| Parametros totales | ~1 millon (presupuesto declarado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoints PyTorch en precision de entrenamiento) |
| Idiomas soportados | no aplica (modelo de series temporales, no de texto) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | PyTorch (`.pt`) |
| Libreria | pytorch |
| Tamano del repo | 0.0 GB (segun Hugging Face) |
| Fecha de creacion | 2026-11-16 |
| Ultima actualizacion | 2026-11-17 |

## Arquitectura y entrenamiento

La arquitectura es una red recurrente GRU de dos capas con dropout de 0.1 y un warmup de 4000 pasos en el schedule de entrenamiento. El presupuesto de parametros es de 1 millon, lo que la situa en la categoria de modelos ligeros para series temporales. La configuracion concreta corresponde al diseno ganador del piloto de busqueda del autor, y fue entrenada en 30 configuraciones durante la fase de busqueda; la publicada es la que la regla de seleccion del autor clasifica en primer lugar.

El entrenamiento sigue la receta (d): primero un preentrenamiento sobre un simulador de plasmas y despues un ajuste fino con descargas reales (shots). Los datos de entrenamiento se apoyan en un conjunto de fuentes publicas de fisica de fusion, entre ellas FAIR-MAST (UKAEA), la base de datos de confinamiento H-Mode HDB5 (DB5.2.3), la base de perfiles multi-tokamak PR08 del ITPA, la Open Density Limit Database de Alcator C-Mod, la base de transiciones L-H de TCV, OpenSTEP (escenario SPP-001 de STEP), SPARCPublic de Commonwealth Fusion Systems, las tablas de flujos QuaLiKiz QLKNN10D y QLKNN11D, y descripciones de maquinas de ITER, MAST Upgrade, SPARC y STEP. No se especifica en la informacion disponible el numero de tokens ni la composicion exacta del dataset, ni si se aplicaron tecnicas de RLHF o DPO (no procede en este dominio).

## Capacidades

- Prediccion de series temporales de plasmas de tokamak: modela la evolucion de variables del plasma a lo largo de una descarga.
- Preentrenamiento sim-to-real: capacidad de transferir conocimiento de un simulador a datos experimentales reales.
- Modelado de transiciones de confinamiento (L-H) y de limites de densidad, segun las bases de datos usadas en el entrenamiento.
- Generalizacion entre maquinas: los datos de entrenamiento cubren ITER, MAST Upgrade, SPARC y STEP, ademas de otras maquinas de las bases publicas.
- Reproducibilidad: el repositorio incluye `config.json`, `selection.json`, `manifest.json` con SHA-256 de cada fichero y dos semillas alternativas.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues: no es un modelo de lenguaje.

## Casos de uso

- Control predictivo de descargas: el modelo puede usarse como predictor de la evolucion del plasma en un lazo de control, anticipando el estado futuro a partir del historial reciente. Su tamano (1M de parametros) permite inferencia en tiempo real en hardware de control.
- Planificacion de escenarios en tokamaks: dado un conjunto de parametros de descarga, el modelo puede estimar la trayectoria esperada de magnitudes del plasma y ayudar a descartar escenarios inviables antes de ejecutarlos en la maquina.
- Estudio de transiciones L-H: entrenado con la base de TCV, puede emplearse para analizar condiciones de transicion y comparar con datos experimentales.
- Prediccion de limites de densidad: a partir de la Open Density Limit Database de Alcator C-Mod, el modelo puede apoyar la estimacion de limites operativos en escenarios similares.
- Sim-to-real como banco de pruebas: la receta (d) permite estudiar tecnicas de transferencia de simulador a experimento, comparando el checkpoint `final.pt` con las semillas `seed_1.pt` y `seed_2.pt` para evaluar varianza entre entrenamientos.
- Analisis de sensibilidad y atribucion: al ser un modelo ligero y con manifest de integridad, es adecuado para experimentos reproducibles de interpretabilidad sobre series temporales de fusion.
- Docencia e investigacion: su tamano reducido y su licencia CC BY-SA 4.0 facilitan su uso en cursos y trabajos academicos sobre modelado de plasmas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB, dado el presupuesto de 1M de parametros y el formato PyTorch en precision de entrenamiento (estimacion orientativa; no confirmada en la informacion disponible).
- GPU recomendadas: cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superior) es suficiente; tambien es viable en CPU para inferencia por lotes.
- Cabe en GPU consumer: si, con amplio margen.
- Opciones de despliegue: PyTorch nativo (carga directa de los `.pt`); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye otros modelos de world models de tokamak comparables ni sus metricas.

## Limitaciones y advertencias

- Dominio muy restringido: solo modela series temporales de plasmas de tokamak; no es un modelo de lenguaje ni de proposito general.
- Riesgo de extrapolacion fuera de distribucion: al entrenarse con datos de un conjunto acotado de maquinas y escenarios, sus predicciones fuera de ese rango no estan garantizadas.
- Varianza entre semillas: el autor publica dos semillas adicionales, lo que sugiere que la variabilidad entre entrenamientos es un factor a considerar; no se documenta su magnitud.
- Sin benchmarks publicados: no hay metricas de rendimiento en la informacion disponible, por lo que no es posible comparar su calidad de forma objetiva.
- Licencia CC BY-SA 4.0: permite uso comercial y modificacion, pero obliga a atribucion y a compartir las obras derivadas bajo la misma licencia. Ademas, los datos de origen imponen condiciones adicionales de citacion y atribucion (FAIR-MAST, HDB5, PR08, SPARC, entre otros) que deben respetarse.
- PR08 se distribuye sin licencia formal y "tal cual", con requisito de citacion; conviene revisar las condiciones de cada fuente antes de un uso en produccion.
- No se documentan sesgos en el sentido de modelos de lenguaje, pero si posibles sesgos de cobertura derivados de las bases de datos utilizadas (por ejemplo, sobrerrepresentacion de ciertas maquinas o regimenes).
- El repositorio aparece con tamano de 0.0 GB en Hugging Face, lo que puede indicar que los pesos no estan efectivamente alojados o que el tamano se redondea; conviene verificar el `manifest.json` antes de usarlo.

## Enlaces

- Hugging Face: https://huggingface.co/fusion-world-model/gru_1m_d-sim-to-shots
- Checkpoint del paper (tag `paper`, commit `d000f37d11805a2887eb88c36390fa429e622182`): accesible desde el repositorio de Hugging Face
- FAIR-MAST (UKAEA): Jackson et al. 2025, IEEE Trans. Plasma Sci. 53, 2440, doi:10.1109/TPS.2025.3583419; Jackson et al. 2024, SoftwareX 27, 101869, doi:10.1016/j.softx.2024.101869
- HDB5 (DB5.2.3): Verdoolaege et al. 2021, Nucl. Fusion 61, 076006, doi:10.1088/1741-4326/abdb91
- PR08 (ITPA): Roach et al. 2008, Nucl. Fusion 48, 125001, doi:10.1088/0029-5515/48/12/125001
- Open Density Limit Database (Alcator C-Mod): https://github.com/MIT-PSFC/open_density_limit_database
- TCV L-H transition database: Labit y Pau (2025), Zenodo doi:10.5281/zenodo.14996664; Labit et al., Plasma Phys. Control. Fusion (2025), doi:10.1088/1361-6587/adc8ce
- OpenSTEP (SPP-001): doi:10.14468/07jt-s540; Hudoba et al., Nucl. Fusion 64, 086055 (2024); Tholerus et al., Nucl. Fusion 64, 106030 (2024)
- SPARCPublic (Commonwealth Fusion Systems): Creely et al., J. Plasma Phys. 86, 865860502 (2020)
- QLKNN10D: Zenodo doi:10.5281/zenodo.3497066; QLKNN11D: Zenodo doi:10.5281/zenodo.8017522; van de Plassche et al., Phys. Plasmas 27, 022310 (2020), doi:10.1063/1.5134126
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
