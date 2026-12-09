# fusion-world-model/gru_1m_f-sim

## Resumen

`gru_1m_f-sim` es un modelo neuronal de tipo world model (modelo del mundo) entrenado para emular el comportamiento de plasmas de tokamak. Lo publica el colectivo `fusion-world-model` y forma parte de un esfuerzo por construir un emulador rapido de la receta (f) del simulador, es decir, una red que reproduce la dinamica temporal de un plasma de fusion sin necesidad de ejecutar el simulador fisico completo. El modelo emplea una arquitectura recurrente GRU de dos capas con dropout 0.1, un presupuesto de parametros de aproximadamente 1 millon y un calentamiento (warmup) de 4000 pasos durante el entrenamiento.

El checkpoint publicado como `final.pt` corresponde a la configuracion de indice 8 de las 35 que se entrenaron en la busqueda de hiperparametros, seleccionada por la regla de seleccion del propio estudio (los scores estan en `selection.json`). Ademas se incluyen dos replicas con semillas de entrenamiento distintas (`seed_1.pt` y `seed_2.pt`) para evaluar la variabilidad del entrenamiento. El checkpoint que usa el articulo asociado esta etiquetado con el tag `paper` (commit `07fd5499fc1fc6980d15579d2bfc883615249ae6`).

Es relevante porque demuestra que un modelo recurrente de tamano muy reducido puede actuar como emulador de un simulador de plasma, lo que abre la puerta a sustitutos rapidos para exploracion de escenarios en reactores como ITER, MAST Upgrade, SPARC o STEP. No es un modelo de lenguaje: es un modelo de series temporales cientificas, y su interes es metodologico y de dominio (fusion por confinamiento magnetico), no de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GRU recurrente, 2 capas, dropout 0.1 |
| Parametros totales | presupuesto de 1M (aproximadamente 1 millon) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de series temporales, sin ventana de contexto declarada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo numerico de series temporales) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | PyTorch (`.pt`) |

## Arquitectura y entrenamiento

La arquitectura es una red recurrente GRU de dos capas con dropout 0.1 y un calentamiento de 4000 pasos en el schedule de entrenamiento. El diseno corresponde a la configuracion ganadora del piloto de diseno del estudio, y el modelo se entrena como emulador de la receta (f) del simulador de plasmas de tokamak. El objetivo es aprender la dinamica temporal del plasma a partir de datos de simulacion y de bases de datos experimentales de tokamaks.

Los datos de entrenamiento se apoyan en un conjunto amplio de fuentes cientificas de acceso publico, entre ellas FAIR-MAST (UKAEA, CC BY-SA 4.0), la base de datos de confinamiento HDB5 (DB5.2.3, CC BY 4.0), el release publico PR08 de la base de perfiles multi-tokamak del ITPA, la Open Density Limit Database de Alcator C-Mod, la base de transiciones L-H de TCV, OpenSTEP (escenario SPP-001 de STEP), SPARCPublic de Commonwealth Fusion Systems, las tablas de flujos de QuaLiKiz QLKNN10D y QLKNN11D, y descripciones de maquina de ITER, MAST Upgrade, SPARC y STEP. No se detalla en la informacion disponible el numero exacto de tokens ni la composicion cuantitativa del dataset, ni si se aplicaron tecnicas de RLHF o DPO (no aplicables a este tipo de modelo). Se ofrecen tres checkpoints (final y dos replicas con semillas distintas) para caracterizar la varianza del entrenamiento.

## Capacidades

- Emulacion de la dinamica temporal de plasmas de tokamak bajo la receta (f) del simulador.
- Prediccion de series temporales fisicas a partir de condiciones de contorno y parametros del plasma.
- Reproduccion de escenarios de confinamiento en distintos tokamaks (ITER, MAST Upgrade, SPARC, STEP) segun las bases de datos usadas en entrenamiento.
- Evaluacion de variabilidad mediante los checkpoints con semillas alternativas.
- No soporta tool calling ni function calling (no es un modelo de lenguaje).
- No soporta agentes ni razonamiento multi-paso en el sentido de los LLM.
- No tiene capacidades multilingues (no procesa texto).
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Exploracion rapida de escenarios de plasma: el emulador sustituye al simulador completo en barridos de parametros, reduciendo el coste computacional de cada evaluacion a una inferencia de red recurrente de 1M de parametros.
- Diseno de experimentos en tokamaks: permite predecir la evolucion temporal de un plasma antes de ejecutar la descarga real, lo que ayuda a seleccionar configuraciones prometedoras en maquinas como MAST Upgrade o SPARC.
- Control y planificacion de descargas: al ser un modelo ligero, puede integrarse en bucles de simulacion rapida para estudiar transiciones L-H o limites de densidad usando las bases de datos de TCV y Alcator C-Mod.
- Estudio de sensibilidad y propagacion de incertidumbre: los tres checkpoints (final, seed_1, seed_2) permiten estimar la variabilidad del emulador frente a cambios de semilla en analisis de robustez.
- Prototipado de emuladores para reactores futuros: la receta (f) sirve como base para entrenar emuladores especificos de ITER o STEP a partir de las descripciones de maquina incluidas en los datos.
- Investigacion metodologica en world models cientificos: el modelo es un caso de estudio de como un GRU de 1M de parametros puede aproximar un simulador fisico, util para comparar con aproximaciones mas pesadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB con pesos en precision completa para un modelo de aproximadamente 1M de parametros; el repo ocupa 0.0 GB.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; no se requiere A100 ni H100.
- Cabe en GPU consumer: si, en cualquier GPU con al menos 1 GB de VRAM (por ejemplo, GTX 1650, RTX 3060, RTX 4090), e incluso en CPU.
- Opciones de despliegue: inferencia directa con PyTorch (los checkpoints son ficheros `.pt` guardados por el codigo de entrenamiento); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `gru_1m_f-sim` | aproximadamente 1M | no aplica | Emulador de plasma (receta f) | CC BY-SA 4.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre modelos comparables de la misma categoria en la documentacion proporcionada.

## Limitaciones y advertencias

- El modelo es un emulador de la receta (f) del simulador; su validez esta acotada al regimen y a las condiciones cubiertas por los datos de entrenamiento.
- Riesgo de extrapolacion incorrecta fuera del dominio de los datos (por ejemplo, escenarios de plasma no representados en FAIR-MAST, HDB5, PR08, TCV, SPARC o STEP).
- No es un modelo de lenguaje: no procesa texto, no responde a prompts y no tiene capacidades de razonamiento general.
- La licencia CC BY-SA 4.0 exige atribucion y compartir bajo la misma licencia las obras derivadas, lo que condiciona su uso comercial y la redistribucion de modelos derivados.
- Los datos de entrenamiento incluyen fuentes con requisitos de atribucion especificos (FAIR-MAST, HDB5, PR08, SPARC, QLKNN, entre otros) que deben respetarse en cualquier publicacion o despliegue.
- El nombre `gru_1m_f-sim` pertenecio hasta el 17 de noviembre de 2026 a un GRU de diseno inicial ya retirado; conviene verificar el commit o tag (`paper`) al referenciar resultados.
- No se documentan sesgos en el sentido de los LLM, pero si posibles sesgos de cobertura derivados de la composicion de las bases de datos de tokamaks.

## Enlaces

- Hugging Face: https://huggingface.co/fusion-world-model/gru_1m_f-sim
- Checkpoint del articulo (tag `paper`, commit `07fd5499fc1fc6980d15579d2bfc883615249ae6`): https://huggingface.co/fusion-world-model/gru_1m_f-sim/tree/paper
- FAIR-MAST (UKAEA): doi:10.1109/TPS.2025.3583419 y doi:10.1016/j.softx.2024.101869
- HDB5 (DB5.2.3): doi:10.1088/1741-4326/abdb91
- PR08 (ITPA): doi:10.1088/0029-5515/48/12/125001
- Open Density Limit Database (MIT PSFC): https://github.com/MIT-PSFC/open_density_limit_database
- TCV L-H transition database: doi:10.5281/zenodo.14996664 y doi:10.1088/1361-6587/adc8ce
- OpenSTEP (SPP-001): doi:10.14468/07jt-s540
- SPARCPublic (Commonwealth Fusion Systems): Creely et al., J. Plasma Phys. 86, 865860502 (2020)
- QLKNN10D: doi:10.5281/zenodo.3497066
- QLKNN11D: doi:10.5281/zenodo.8017522
- QuaLiKiz: doi:10.1063/1.5134126
