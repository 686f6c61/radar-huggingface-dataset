# fusion-world-model/gru-dw_100m_g-residual

## Resumen

`fusion-world-model/gru-dw_100m_g-residual` es un modelo de mundo (world model) para plasmas de tokamak desarrollado por el colectivo fusion-world-model. No es un modelo de lenguaje: es una red recurrente GRU entrenada para emular y corregir la dinamica temporal de descargas de plasma en reactores de fusion, actuando como sustituto rapido de simuladores fisicos costosos. El modelo se enmarca en la linea de investigacion de emuladores de transporte y control predictivo para reactores como ITER, SPARC, STEP y MAST Upgrade.

El checkpoint publicado es el resultado de una busqueda de 25 configuraciones de hiperparametros; `final.pt` corresponde a la configuracion de indice 6, la mejor clasificada por la regla de seleccion del autor. La arquitectura concreta es una GRU de 2 capas con dropout 0.1, 4.000 pasos de warmup y un presupuesto de 100 millones de parametros, siguiendo la receta denominada "g" (emulador + correccion).

La relevancia del modelo es doble: por un lado, demuestra el uso de world models como aceleradores de simulacion en fisica de plasmas; por otro, publica de forma transparente el proceso de seleccion (puntuaciones en `selection.json`), los checkpoints con distintas semillas y el emulador congelado utilizado durante el entrenamiento, lo que facilita la reproducibilidad. El repositorio ocupa 1,2 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GRU (2 capas, dropout 0.1, warmup de 4.000 pasos) |
| Parametros totales | 100M (presupuesto declarado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoints PyTorch en precision de entrenamiento) |
| Idiomas soportados | no aplica / no disponible |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | PyTorch (`.pt`) |

## Arquitectura y entrenamiento

La arquitectura es una red neuronal recurrente de tipo GRU con dos capas y dropout de 0.1, entrenada con un calentamiento (warmup) de 4.000 pasos. El modelo sigue la receta "g" del autor, que combina un emulador congelado (`emulator.pt`) y un mecanismo de correccion sobre la salida del emulador. El presupuesto de parametros es de 100M. No se especifica en la informacion disponible la longitud de secuencia, el numero de tokens de entrenamiento ni la composicion exacta del dataset, aunque la model card detalla todas las fuentes de datos que pueden sustentar el entrenamiento.

Los datos de entrenamiento proceden de bases de datos publicas de fisica de plasmas: FAIR-MAST (UKAEA), HDB5 (International Global H-Mode Confinement Database), PR08 (ITPA), la Open Density Limit Database de Alcator C-Mod, la base de transiciones L-H de TCV, OpenSTEP (escenario SPP-001), SPARCPublic de Commonwealth Fusion Systems, las tablas de flujos QuaLiKiz QLKNN10D y QLKNN11D, y descripciones de maquina de ITER, MAST Upgrade, SPARC y STEP. No se indica si hubo RLHF, DPO ni tecnicas de alineacion, algo esperable en un modelo de series temporales fisicas.

La seleccion del checkpoint final se realizo sobre 25 configuraciones entrenadas; `final.pt` es la mejor segun la regla de seleccion documentada en `selection.json`. Se publican ademas dos checkpoints con semillas alternativas (`seed_1.pt`, `seed_2.pt`) para evaluar la varianza del entrenamiento.

## Capacidades

- Emulacion de la dinamica temporal de plasmas de tokamak a partir de datos de descarga.
- Correccion sobre un emulador congelado (`emulator.pt`) para mejorar la fidelidad de las predicciones.
- Prediccion de series temporales multivariantes propias de la fisica de plasmas (perfiles, confinamiento, limites de densidad, transiciones L-H).
- Generalizacion entre maquinas: el entrenamiento incorpora descripciones de ITER, MAST Upgrade, SPARC y STEP.
- No soporta tool calling, function calling ni razonamiento multi-paso.
- No tiene capacidades multilingues ni de generacion de texto, codigo, vision o audio.
- No dispone de modo de razonamiento (thinking mode) ni etiquetas think.

## Casos de uso

- Control predictivo de descargas en tokamak: el modelo puede sustituir al emulador fisico en bucles de control en tiempo real, reduciendo el coste computacional de la simulacion de la evolucion del plasma.
- Diseno de escenarios en reactores futuros: permite explorar rapidamente configuraciones de plasma para ITER, SPARC o STEP usando las descripciones de maquina incluidas en el entrenamiento.
- Estudio de transiciones L-H: al haberse entrenado con la base de TCV, puede emplearse para analizar la transicion entre regimenes de confinamiento de baja y alta energia.
- Analisis del limite de densidad: entrenado con la Open Density Limit Database de Alcator C-Mod, sirve para predecir el limite operativo de densidad en escenarios de descarga.
- Prediccion de perfiles de plasma: con las tablas QLKNN10D y QLKNN11D y el dataset PR08, puede emular perfiles de transporte en estudios de validacion.
- Investigacion en world models cientificos: como caso de estudio metodologico de emulador + correccion aplicado a series temporales fisicas, con checkpoints y metadatos de seleccion publicados para reproducibilidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 100M parametros en precision de entrenamiento (fp32), el modelo ocupa aproximadamente 0,4 GB; en fp16, alrededor de 0,2 GB. El repositorio completo incluye checkpoints adicionales y el emulador, por lo que el espacio en disco total es de 1,2 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; una RTX 3060, RTX 4090, A100 o H100 funcionan sin problema. El cuello de botella es la longitud de secuencia, no el tamano del modelo.
- Cabe holgadamente en GPU de consumo: GTX 1650, RTX 3050, RTX 4060 y superiores.
- Opciones de despliegue: al ser un modelo PyTorch puro (`.pt`), requiere cargarlo con `torch.load` y el codigo de entrenamiento del autor. No hay soporte nativo de vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. La categoria (world models para plasmas de tokamak con arquitectura GRU) es muy especifica y no se han identificado alternativas publicas con las mismas caracteristicas en el material disponible.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| gru-dw_100m_g-residual | 100M | no disponible | CC BY-SA 4.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo de dominio muy restringido: solo es valido para fisica de plasmas de tokamak; no debe usarse para tareas de NLP, codigo o vision.
- Riesgo de extrapolacion: al entrenarse con bases de datos publicas de un conjunto limitado de maquinas, las predicciones fuera de ese regimen pueden ser poco fiables.
- Varianza entre semillas: se publican `seed_1.pt` y `seed_2.pt` precisamente porque el entrenamiento presenta variabilidad; conviene evaluar las tres versiones antes de usar en produccion.
- Licencia CC BY-SA 4.0: permite uso comercial, pero obliga a atribucion y a compartir bajo la misma licencia las obras derivadas. Ademas, los datos de origen imponen sus propias condiciones (FAIR-MAST CC BY-SA 4.0, PR08 sin licencia formal con requisito de citacion, SPARCPublic con reconocimiento obligatorio, etc.).
- El modelo carga un emulador congelado (`emulator.pt`); su uso requiere respetar las condiciones del emulador y del codigo de entrenamiento original.
- No hay garantias de robustez en produccion: no se documentan tests de estres, calibracion de incertidumbre ni evaluacion de deriva.
- El nombre del repositorio cambio el 17 de noviembre de 2026 (antes correspondia al diseno inicial de la GRU); conviene referenciar el commit concreto para reproducibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/fusion-world-model/gru-dw_100m_g-residual
- Checkpoint del paper (tag `paper`, commit `57389bcaa79ef03cd11294f92baa13ea78a70658`): https://huggingface.co/fusion-world-model/gru-dw_100m_g-residual/tree/paper
- FAIR-MAST (UKAEA): Jackson et al. 2025, IEEE Trans. Plasma Sci. 53, 2440, doi:10.1109/TPS.2025.3583419; Jackson et al. 2024, SoftwareX 27, 101869, doi:10.1016/j.softx.2024.101869
- HDB5 (International Global H-Mode Confinement Database): Verdoolaege et al. 2021, Nucl. Fusion 61, 076006, doi:10.1088/1741-4326/abdb91
- PR08 (ITPA profile database): Roach et al. 2008, Nucl. Fusion 48, 125001, doi:10.1088/0029-5515/48/12/125001
- Open Density Limit Database (MIT PSFC): https://github.com/MIT-PSFC/open_density_limit_database
- TCV L-H transition database: Labit y Pau (2025), Zenodo doi:10.5281/zenodo.14996664; Labit et al., Plasma Phys. Control. Fusion (2025), doi:10.1088/1361-6587/adc8ce
- OpenSTEP (SPP-001): doi:10.14468/07jt-s540
- SPARCPublic (Commonwealth Fusion Systems): Creely et al., J. Plasma Phys. 86, 865860502 (2020)
- QLKNN10D: Zenodo doi:10.5281/zenodo.3497066; QLKNN11D: Zenodo doi:10.5281/zenodo.8017522; van de Plassche et al., Phys. Plasmas 27, 022310 (2020), doi:10.1063/1.5134126
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
