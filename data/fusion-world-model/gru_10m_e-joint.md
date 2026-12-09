# fusion-world-model/gru_10m_e-joint

## Resumen

`gru_10m_e-joint` es un modelo neuronal de tipo world model (modelo del mundo) entrenado para predecir la evolucion temporal de plasmas de tokamak. Lo desarrolla el colectivo `fusion-world-model` y se publica en Hugging Face bajo licencia CC BY-SA 4.0. No es un modelo de lenguaje: es un modelo de series temporales cientificas cuyo objetivo es aprender la dinamica de un plasma de fusion y permitir simulaciones o predicciones rapidas sobre datos experimentales reales.

La arquitectura es una red recurrente GRU de dos capas con dropout de 0.1 y un calentamiento (warmup) de 4.000 pasos, con un presupuesto de parametros de 10 millones. Corresponde a la receta de entrenamiento (e) "joint training" del proyecto, es decir, entrenamiento conjunto sobre varias fuentes de datos de tokamaks. El repositorio contiene el checkpoint elegido (`final.pt`), dos replicas con semillas distintas (`seed_1.pt`, `seed_2.pt`), la configuracion de entrenamiento y los registros de seleccion y manifiesto.

Su relevancia es doble: por un lado, demuestra que modelos recurrentes pequenos pueden servir como emuladores de fisica de plasmas sobre bases de datos abiertas (FAIR-MAST, HDB5, PR08, entre otras); por otro, la publicacion incluye trazabilidad completa de la seleccion de hiperparametros y de las fuentes de datos, algo poco habitual en modelos cientificos. El checkpoint de referencia del articulo esta en la revision etiquetada `paper`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GRU (red neuronal recurrente con compuertas), 2 capas, dropout 0.1, warmup de 4.000 pasos |
| Parametros totales | 10M (presupuesto de parametros declarado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo linguistico) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | PyTorch (`.pt`), guardados por el codigo de entrenamiento |

## Arquitectura y entrenamiento

El modelo es una GRU de dos capas con dropout de 0.1 y un calentamiento de 4.000 pasos, disenada como "design pilot" ganadora del proyecto. El presupuesto de parametros es de 10M y la receta es la (e) de entrenamiento conjunto. El checkpoint `final.pt` corresponde a la configuracion de indice 21 de las 25 configuraciones evaluadas por la busqueda de hiperparametros, la que la regla de seleccion del proyecto clasifica en primer lugar; `selection.json` contiene las puntuaciones de seleccion. Las semillas `seed_1.pt` y `seed_2.pt` son la misma configuracion reentrenada con otras semillas.

Los datos de entrenamiento proceden de bases de datos publicas de fisica de plasmas de tokamak, entre ellas FAIR-MAST (UKAEA), la base de datos internacional HDB5 (DB5.2.3), PR08 (base de perfiles multi-tokamak del ITPA), la Open Density Limit Database de Alcator C-Mod, la base de transiciones L-H de TCV, OpenSTEP (escenario SPP-001 de STEP), SPARCPublic de Commonwealth Fusion Systems, las tablas de flujos QuaLiKiz (QLKNN10D y QLKNN11D) y descripciones de maquinas de ITER, MAST Upgrade, SPARC y STEP. No se detalla en la informacion disponible el numero de tokens o pasos de entrenamiento ni si hubo RLHF/DPO (no aplicable en este dominio).

## Capacidades

- Prediccion de series temporales de plasmas de tokamak: modela la evolucion de variables fisicas del plasma a partir de datos experimentales.
- Emulacion de dinamica de plasma: puede actuar como sustituto rapido de simulaciones fisicas costosas.
- Entrenamiento conjunto multi-fuente: la receta (e) integra datos de varias bases de datos y maquinas.
- Reproducibilidad: incluye configuracion, seleccion de hiperparametros y manifiesto con SHA-256.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso en el sentido de los LLM.
- No tiene capacidades multilingues, de vision ni de audio.
- No dispone de modo de razonamiento explicito ni etiquetas think.

## Casos de uso

- Prediccion de la evolucion temporal de un plasma en un tokamak: dado un historial de estados del plasma, el modelo GRU predice estados futuros, util para control y planificacion de descargas.
- Emulador rapido en bucles de control: al ser un modelo de 10M de parametros, puede ejecutarse en tiempo real dentro de lazos de control de plasma donde una simulacion completa seria demasiado lenta.
- Analisis de datos de FAIR-MAST y otras bases: el modelo entrenado de forma conjunta puede usarse para interpolar o completar series experimentales.
- Estudio de transiciones L-H: con datos de TCV, puede emplearse para analizar y predecir transiciones de confinamiento.
- Comparacion de escenarios de reactores: usando descripciones de ITER, SPARC y STEP, puede evaluar tendencias de escenarios (por ejemplo, SPP-001 de OpenSTEP).
- Investigacion en world models cientificos: sirve como referencia reproducible para comparar arquitecturas recurrentes frente a alternativas en modelado de plasmas.
- Docencia y prototipado: su tamano reducido permite experimentar en una sola GPU consumer.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio incluye `selection.json` con puntuaciones de seleccion de las 25 configuraciones, pero no se detallan metricas numericas en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; un modelo de 10M de parametros ocupa decenas de MB en precision completa (el repositorio completo pesa 0,1 GB).
- GPU recomendadas: cualquier GPU moderna; no requiere A100 ni H100.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer (RTX 3060, RTX 4090, etc.) e incluso en CPU.
- Opciones de despliegue: PyTorch directamente (los checkpoints son `.pt`); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (world models de plasmas de tokamak) ni sus metricas.

## Limitaciones y advertencias

- Modelo de dominio especifico: no es un modelo de lenguaje ni un asistente general; solo predice series temporales de plasmas.
- Riesgo de extrapolacion: al entrenarse sobre bases de datos concretas, su validez fuera de las maquinas y regimenes cubiertos no esta garantizada.
- Sesgos de datos: las bases de datos de tokamaks estan sesgadas hacia las maquinas y regimenes mejor documentados (por ejemplo, JET, MAST, Alcator C-Mod, TCV, SPARC), lo que puede limitar la generalizacion a otras configuraciones.
- Licencia CC BY-SA 4.0: permite uso comercial, pero exige atribucion y compartir las obras derivadas bajo la misma licencia; ademas, los datos de origen tienen sus propias condiciones de atribucion (FAIR-MAST, HDB5, PR08, SPARCPublic, etc.) que deben respetarse.
- Sin garantias: varios de los datos de origen se proporcionan "as is" y sin licencia formal (PR08), lo que conviene revisar antes de un uso en produccion.
- Trazabilidad de versiones: el nombre `gru_10m_e-joint` cambio de significado el 17 de noviembre de 2026; para reproducir el articulo hay que usar la revision etiquetada `paper` (commit `546720f108e951f82f904ae2423e063ac69a8158`).
- No se documentan limites de contexto, cuantizacion ni metricas de error, lo que dificulta evaluar su robustez en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/fusion-world-model/gru_10m_e-joint
- Revision del articulo (tag `paper`): https://huggingface.co/fusion-world-model/gru_10m_e-joint/tree/paper
- FAIR-MAST (UKAEA): Jackson et al. 2025, IEEE Trans. Plasma Sci. 53, 2440, doi:10.1109/TPS.2025.3583419; Jackson et al. 2024, SoftwareX 27, 101869, doi:10.1016/j.softx.2024.101869
- HDB5 (DB5.2.3): Verdoolaege et al. 2021, Nucl. Fusion 61, 076006, doi:10.1088/1741-4326/abdb91
- PR08: Roach et al. 2008, Nucl. Fusion 48, 125001, doi:10.1088/0029-5515/48/12/125001
- Open Density Limit Database (Alcator C-Mod): https://github.com/MIT-PSFC/open_density_limit_database
- TCV L-H transition database: https://doi.org/10.5281/zenodo.14996664; Labit et al., Plasma Phys. Control. Fusion (2025), doi:10.1088/1361-6587/adc8ce
- OpenSTEP (SPP-001): https://doi.org/10.14468/07jt-s540
- SPARCPublic (Commonwealth Fusion Systems): Creely et al., J. Plasma Phys. 86, 865860502 (2020)
- QLKNN10D: https://doi.org/10.5281/zenodo.3497066; QLKNN11D: https://doi.org/10.5281/zenodo.8017522; van de Plassche et al., Phys. Plasmas 27, 022310 (2020), doi:10.1063/1.5134126
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
