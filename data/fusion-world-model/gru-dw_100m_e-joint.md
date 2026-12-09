# fusion-world-model/gru-dw_100m_e-joint

## Resumen

gru-dw_100m_e-joint es un modelo de mundo (world model) para plasmas de tokamak desarrollado por el colectivo fusion-world-model. No es un modelo de lenguaje: es una red recurrente GRU de 100 millones de parametros entrenada sobre series temporales de datos de fisica de plasmas de fusion, con el objetivo de predecir la evolucion de un plasma en un tokamak. Se trata de un modelo de investigacion cientifica, no de un asistente conversacional, y su relevancia radica en la aplicacion de tecnicas de modelado predictivo a la fusion nuclear.

El checkpoint publicado corresponde a la configuracion seleccionada (indice 13 de 25) de una busqueda de diseno de GRU: 2 capas, dropout 0,1 y un warmup de 4.000 pasos. La receta de entrenamiento es la denominada (e) joint training. El repositorio incluye el checkpoint elegido (`final.pt`), dos semillas alternativas (`seed_1.pt`, `seed_2.pt`), la configuracion de entrenamiento, el registro de seleccion y un manifiesto con hashes SHA-256.

El modelo se distribuye bajo licencia CC BY-SA 4.0, heredada de los datos FAIR-MAST (UKAEA) sobre los que fue entrenado. El repositorio ocupa 1,2 GB y esta etiquetado para PyTorch. Su pipeline no esta definido en Hugging Face y no declara idiomas, lo que confirma su naturaleza de modelo cientifico y no linguistico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GRU (2 capas, dropout 0,1, warmup de 4.000 pasos) |
| Parametros totales | 100M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoints PyTorch en punto flotante) |
| Idiomas soportados | no disponible (modelo de series temporales, no linguistico) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | PyTorch (`.pt`) |
| Tamano del repositorio | 1,2 GB |
| Receta de entrenamiento | (e) joint training |
| Checkpoint del paper | revision `paper` (commit `7adc678851c852808bb607b2fdc7639bd7496d5b`) |

## Arquitectura y entrenamiento

La arquitectura es una red neuronal recurrente de tipo GRU con 2 capas y dropout de 0,1, entrenada con un warmup de 4.000 pasos. El presupuesto de parametros es de 100M. La receta de entrenamiento es la (e) joint training, que combina conjuntamente las fuentes de datos. El checkpoint `final.pt` corresponde a la configuracion de indice 13, seleccionada como la mejor de las 25 configuraciones exploradas por la busqueda de diseno, segun la regla de seleccion registrada en `selection.json`.

Los datos de entrenamiento proceden de multiples bases de datos publicas de fisica de plasmas de fusion: FAIR-MAST (UKAEA), la base HDB5 de confinamiento H-mode, PR08 del ITPA, la Open Density Limit Database de Alcator C-Mod, la base de transiciones L-H de TCV, OpenSTEP (SPP-001), SPARCPublic de Commonwealth Fusion Systems, las tablas de flujo QLKNN10D y QLKNN11D de QuaLiKiz, y descripciones de maquinas de ITER, MAST Upgrade, SPARC y STEP. No se especifica el numero de tokens ni la composicion exacta del dataset en la informacion disponible.

## Capacidades

- Prediccion de series temporales de plasmas de tokamak: modelado de la evolucion temporal de variables fisicas del plasma.
- Modelado de mundo (world model): simulacion predictiva del estado del plasma a partir de datos historicos.
- Entrenamiento conjunto (joint training) sobre multiples bases de datos de fusion.
- No dispone de capacidades de generacion de texto, codigo, matematicas, vision ni audio.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso en el sentido de los LLM.
- No tiene capacidades multilingues (no es un modelo linguistico).
- No dispone de modo thinking ni etiquetas think.

## Casos de uso

- Prediccion de la evolucion del plasma en tokamaks: el modelo puede usarse para anticipar la trayectoria temporal de variables de plasma a partir de observaciones, apoyando el control en tiempo real de experimentos de fusion.
- Investigacion en control de plasmas: sirve como componente predictivo en lazos de control para mantener el plasma en regimenes estables, dado que se entreno sobre bases de datos de confinamiento H-mode y transiciones L-H.
- Estudio de escenarios de reactores: al incluir descripciones de ITER, SPARC y STEP, puede emplearse para explorar la evolucion de escenarios en estas maquinas.
- Validacion de modelos fisicos: comparar las predicciones del world model con simulaciones fisicas o datos experimentales en estudios de transporte y confinamiento.
- Analisis de transiciones de regimen: modelar transiciones L-H y limites de densidad a partir de las bases de datos incluidas (TCV, Alcator C-Mod).
- Reproducibilidad de investigacion: el repositorio incluye semillas alternativas (`seed_1.pt`, `seed_2.pt`) y manifiesto con SHA-256, lo que permite reproducir y comparar resultados entre ejecuciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; con 100M de parametros en punto flotante, el checkpoint ronda los 400 MB en FP32, pero no se confirma el formato exacto de almacenamiento.
- GPU recomendadas: no disponible. Por tamano (100M de parametros), el modelo es ligero y probablemente ejecutable en GPUs consumer, pero no se aportan datos concretos.
- Cabe en GPU consumer: probablemente si, dado el tamano de 100M de parametros, pero no confirmado en la informacion disponible.
- Opciones de despliegue: no se especifican (vLLM, llama.cpp, Ollama o TGI no son aplicables a un modelo de series temporales; el despliegue requeriria el codigo de entrenamiento o un wrapper propio en PyTorch).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han proporcionado modelos comparables de world models de plasmas de tokamak en la informacion disponible.

## Limitaciones y advertencias

- Modelo de investigacion cientifica: no es un modelo de lenguaje ni un asistente; no debe evaluarse con criterios de LLM.
- Riesgo de alucinacion: no aplica en el sentido linguistico, pero las predicciones fisicas pueden desviarse de la realidad fuera del dominio de los datos de entrenamiento.
- Dominio limitado: entrenado sobre bases de datos especificas de fusion; su validez fuera de esos regimenes y maquinas no esta garantizada.
- Licencia CC BY-SA 4.0: permite uso comercial con atribucion y compartir-igual; las obras derivadas deben distribuirse bajo la misma licencia.
- Obligaciones de atribucion: la model card exige citar multiples fuentes (FAIR-MAST, HDB5, PR08, Open Density Limit Database, TCV, OpenSTEP, SPARCPublic, QLKNN, descripciones de ITER, MAST Upgrade, SPARC y STEP), cada una con sus propios requisitos de cita.
- SPARCPublic impone un reconocimiento textual especifico sobre los datos de SPARC.
- Sin pipeline definido en Hugging Face: la integracion requiere cargar los `.pt` con PyTorch y el codigo de entrenamiento original.
- Revision `paper`: debe usarse el tag `paper` para reproducir los resultados del paper; `main` puede diferir.
- Sin datos de benchmarks publicados: el rendimiento real no puede verificarse a partir de la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/fusion-world-model/gru-dw_100m_e-joint
- Checkpoint del paper (commit): https://huggingface.co/fusion-world-model/gru-dw_100m_e-joint/tree/7adc678851c852808bb607b2fdc7639bd7496d5b
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
- FAIR-MAST (UKAEA), Jackson et al. 2025, IEEE Trans. Plasma Sci. 53, 2440: doi:10.1109/TPS.2025.3583419
- FAIR-MAST, Jackson et al. 2024, SoftwareX 27, 101869: doi:10.1016/j.softx.2024.101869
- HDB5, Verdoolaege et al. 2021, Nucl. Fusion 61, 076006: doi:10.1088/1741-4326/abdb91
- PR08, Roach et al. 2008, Nucl. Fusion 48, 125001: doi:10.1088/0029-5515/48/12/125001
- Open Density Limit Database (MIT PSFC): https://github.com/MIT-PSFC/open_density_limit_database
- TCV L-H transition database, Labit y Pau (2025): doi:10.5281/zenodo.14996664
- TCV, Labit et al., Plasma Phys. Control. Fusion (2025): doi:10.1088/1361-6587/adc8ce
- OpenSTEP, SPP-001: doi:10.14468/07jt-s540
- STEP, Hudoba et al. 2024, Nucl. Fusion 64, 086055; Tholerus et al. 2024, Nucl. Fusion 64, 106030
- SPARCPublic, Creely et al. 2020, J. Plasma Phys. 86, 865860502
- QLKNN10D: doi:10.5281/zenodo.3497066
- QLKNN11D: doi:10.5281/zenodo.8017522
- QuaLiKiz, van de Plassche et al. 2020, Phys. Plasmas 27, 022310: doi:10.1063/1.5134126
- ITER Physics Basis, Nucl. Fusion 39 (1999) 2137 y Nucl. Fusion 47 (2007) S1
- MAST Upgrade: doi:10.1088/1741-4326/ad6011 y doi:10.1088/1741-4326/ad56a2
- SPARC, Creely et al., Phys. Plasmas 30 (2023) 090601
- STEP, Meyer y STEP Team, Phil. Trans. R. Soc. A 382 (2024) 20230406
