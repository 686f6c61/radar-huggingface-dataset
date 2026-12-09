# fusion-world-model/gru_10m_c-shots

## Resumen

`gru_10m_c-shots` es un modelo de mundo (world model) para plasmas de tokamak desarrollado por el usuario `fusion-world-model`. No es un modelo de lenguaje: es un modelo de series temporales basado en una red recurrente GRU que predice la evolucion dinamica de un plasma de fusion, entrenado sobre datos experimentales de multiples tokamaks. Su presupuesto de parametros es de 10 millones, lo que lo situa en la categoria de modelos ligeros para simulacion y control en tiempo real.

El checkpoint publicado corresponde a la receta de entrenamiento "(c) shots only", es decir, entrenado unicamente con datos de disparos (shots) experimentales. La configuracion elegida (`final.pt`) es la de indice 21 de las 25 configuraciones exploradas en una busqueda de hiperparametros, y se selecciono mediante una regla de seleccion documentada en `selection.json`. Se incluyen ademas dos semillas alternativas (`seed_1.pt`, `seed_2.pt`) de la misma configuracion para evaluar la varianza del entrenamiento.

El modelo es relevante en el contexto de la investigacion en fusion nuclear, donde los modelos de mundo aprendidos pueden acelerar la prediccion de estados de plasma, el diseno de controladores y la exploracion de regimenes operativos sin necesidad de costosas campanas experimentales. La existencia de una revision etiquetada `paper` sugiere que acompana a una publicacion cientifica. La licencia CC BY-SA 4.0 permite uso comercial con atribucion y compartir igual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GRU (2 capas, dropout 0.1, warmup de 4.000 pasos) |
| Parametros totales | 10M (presupuesto declarado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de series temporales, no linguistico) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | PyTorch (`.pt`) |

## Arquitectura y entrenamiento

La arquitectura es una red neuronal recurrente de tipo GRU con dos capas y dropout de 0.1, con un calentamiento (warmup) de 4.000 pasos durante el entrenamiento. El modelo actua como world model de plasmas de tokamak: aprende la dinamica temporal del estado del plasma a partir de secuencias de disparos experimentales. El presupuesto de parametros es de 10 millones, coherente con un modelo disenado para inferencia rapida y despliegue en entornos de control.

El entrenamiento se realizo con la receta "(c) shots only", es decir, unicamente con datos de disparos experimentales, sin otras fuentes auxiliares. Los datos proceden de varias bases de datos de fusion: FAIR-MAST (UKAEA), la base de datos internacional HDB5 de confinamiento H-mode, la base de perfiles multi-tokamak PR08 del ITPA, la Open Density Limit Database de Alcator C-Mod y la base de datos de transiciones L-H de TCV. La configuracion final se selecciono entre 25 configuraciones exploradas; no se documentan en la informacion disponible detalles sobre el numero de tokens, la composicion exacta del dataset ni el uso de RLHF o DPO (no aplicables a este tipo de modelo).

## Capacidades

- Prediccion de la evolucion temporal del estado de un plasma de tokamak (world model de dinamica).
- Modelado de series temporales multivariantes procedentes de diagnosticos de plasma.
- Generalizacion entre distintos tokamaks gracias al entrenamiento con bases de datos multi-maquina (MAST, JET/DB5, Alcator C-Mod, TCV, PR08).
- Evaluacion de varianza mediante multiples semillas de entrenamiento (`seed_1.pt`, `seed_2.pt`).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso en el sentido de los LLM.
- No tiene capacidades multilingues ni de vision, audio o generacion de texto.
- No dispone de modo de razonamiento (thinking mode).

## Casos de uso

- Prediccion de la evolucion del plasma en tiempo real: el modelo puede integrarse en bucles de control para anticipar el estado del plasma a corto plazo y ajustar actuadores, gracias a su bajo coste computacional (10M parametros).
- Simulacion acelerada para diseno de escenarios: permite explorar regimenes operativos sin ejecutar disparos reales, reduciendo el coste de campanas experimentales.
- Control predictivo basado en modelo (MPC): el world model puede actuar como modelo interno de un controlador predictivo para regular parametros como la densidad o el confinamiento.
- Deteccion temprana de disruptciones: al predecir la trayectoria del plasma, puede senalar desviaciones hacia regimenes inestables antes de que ocurran.
- Estudio de transiciones L-H: entrenado con la base de datos de TCV, puede emplearse para analizar y predecir transiciones de confinamiento.
- Benchmarking de tecnicas de modelado de series temporales en fusion: sirve como linea base reproducible (con semillas multiples) para comparar arquitecturas alternativas.
- Investigacion sobre generalizacion entre maquinas: util para estudiar hasta que punto un modelo entrenado en varios tokamaks transfiere a uno no visto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; un modelo de 10M parametros en precision completa ocupa del orden de 40 MB, y menos aun en cuantizacion (aunque no se documentan cuantizaciones oficiales).
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; no requiere A100 ni H100.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con unos pocos GB de VRAM, e incluso en CPU para inferencia por lotes.
- Opciones de despliegue: PyTorch nativo (los checkpoints son `.pt`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de world models de tokamak con los que establecer una comparacion de parametros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- Modelo de dominio muy especifico (plasmas de tokamak); no es un modelo de lenguaje ni de proposito general.
- Entrenado unicamente con datos de disparos ("shots only"), lo que puede limitar su cobertura frente a regimenes poco representados en las bases de datos.
- Riesgo de extrapolacion incorrecta fuera del dominio de entrenamiento (maquinas o regimenes no representados).
- No se documentan metricas de error ni benchmarks, por lo que el rendimiento real no puede verificarse a partir de la informacion disponible.
- La licencia CC BY-SA 4.0 exige atribucion y compartir igual; el uso comercial es posible pero las obras derivadas deben distribuirse bajo la misma licencia.
- Los datos de entrenamiento tienen licencias heterogeneas (CC BY-SA 4.0, CC BY 4.0, sin licencia formal en el caso de PR08), lo que conviene revisar antes de un uso en produccion.
- El nombre del repositorio cambio de significado el 17 de noviembre de 2026 (antes designaba un GRU de diseno inicial, ya retirado); verificar la revision `paper` (commit `39f99a26630f666d1dfb66672354025a00588e17`) para reproducir resultados del articulo.
- No se documentan sesgos en el sentido de sesgos sociales; el riesgo relevante es el sesgo de muestreo de las bases de datos experimentales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fusion-world-model/gru_10m_c-shots
- Revision `paper` (commit): https://huggingface.co/fusion-world-model/gru_10m_c-shots/tree/39f99a26630f666d1dfb66672354025a00588e17
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
- FAIR-MAST (UKAEA), Jackson et al. 2025, IEEE Trans. Plasma Sci. 53, 2440: https://doi.org/10.1109/TPS.2025.3583419
- Jackson et al. 2024, SoftwareX 27, 101869: https://doi.org/10.1016/j.softx.2024.101869
- HDB5, Verdoolaege et al. 2021, Nucl. Fusion 61, 076006: https://doi.org/10.1088/1741-4326/abdb91
- PR08, Roach et al. 2008, Nucl. Fusion 48, 125001: https://doi.org/10.1088/0029-5515/48/12/125001
- Open Density Limit Database (MIT PSFC): https://github.com/MIT-PSFC/open_density_limit_database
- TCV L-H transition database, Labit y Pau (2025), Zenodo: https://doi.org/10.5281/zenodo.14996664
- Labit et al., Plasma Phys. Control. Fusion (2025): https://doi.org/10.1088/1361-6587/adc8ce
