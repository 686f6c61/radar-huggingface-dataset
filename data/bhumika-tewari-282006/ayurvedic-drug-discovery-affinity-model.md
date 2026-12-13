# bhumika-tewari-282006/ayurvedic-drug-discovery-affinity-model

## Resumen

El modelo `ayurvedic-drug-discovery-affinity-model` es un regresor de tipo RandomForest publicado por bhumika-tewari-282006 en el marco de un proyecto academico invernal (RCCIIT/MAKAUT Winter Project 2026). Su objetivo es predecir la afinidad de union proteina-ligando, expresada como pKd, dentro de un pipeline computacional de priorizacion de fitoquimicos ayurvedicos como candidatos a farmacos. No es un modelo de lenguaje ni una red neuronal: es un modelo de aprendizaje automatico tabular serializado con joblib que opera sobre un vector de 39 caracteristicas numericas.

La relevancia del artefacto no reside en su rendimiento predictivo, que el propio autor califica de modesto, sino en su honestidad metodologica: entrena sobre datos reales de PDBBind v2013-core con caracteristicas derivadas de docking real mediante AutoDock Vina `--score_only`, aplica una particion por scaffolds de Bemis-Murcko con control de fuga por similitud de Tanimoto y publica el conjunto de entrenamiento procesado como dataset companero. El tamano del repositorio es de 0.0 GB y el modelo no registra descargas ni likes en el momento de la consulta.

El modelo resuelve un problema acotado: disponer de una linea base reproducible y trazable para el triaje computacional de compuestos, con metricas divulgadas sin suavizar. Su utilidad practica es la de una herramienta de generacion de hipotesis, no la de un predictor validado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RandomForest regressor (scikit-learn), ensemble de arboles de decision |
| Parametros totales | no disponible (el numero de arboles y su profundidad no se documentan) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo tabular, entrada de 39 caracteristicas) |
| Tipos de cuantizacion | no disponible (serializacion joblib, sin cuantizacion documentada) |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | MIT |
| Formato de pesos | joblib (diccionario con claves `model`, `scaler`, `feature_names`, `model_name`) |

## Arquitectura y entrenamiento

La arquitectura es un RandomForest regressor de scikit-learn, seleccionado frente a GradientBoosting, Ridge y XGBoost por tener el menor MAE en el conjunto de test retenido. La entrada es un vector de 39 caracteristicas en orden fijo, escalado con el mismo `scaler` ajustado durante el entrenamiento; el artefacto serializado empaqueta modelo, escalador, nombres de caracteristicas y nombre del modelo en un unico diccionario joblib.

Las 39 caracteristicas se agrupan en tres bloques. Diez son derivadas de docking real con AutoDock Vina `--score_only` sobre la pose cristalina de cada complejo: `vina_affinity`, `ligand_efficiency`, `intermolecular_energy`, `torsional_energy`, `desolvation_energy`, `num_hbonds`, `num_hydrophobic_contacts`, `num_vdw_contacts`, `electrostatic_score` y `pocket_occupancy`. Dieciocho son descriptores QSAR de RDKit: `molecular_weight`, `logp`, `hbd`, `hba`, `tpsa`, `rotatable_bonds`, `heavy_atom_count`, `ring_count`, `aromatic_ring_count`, `fraction_csp3`, `num_aliphatic_rings`, `num_heterocycles`, `formal_charge`, `num_radical_electrons`, `bertz_ct`, `balaban_j`, `bcut2d_mwhi` y `qed_score`. Las once restantes son heuristicas fitoquimicas y ayurvedicas (`phytochemical_class_flavonoid`, `phytochemical_class_alkaloid`, `phytochemical_class_terpenoid`, `phytochemical_class_phenolic`, `phytochemical_class_saponin`, `phytochemical_class_tannin`, `is_privileged_scaffold`, `traditional_use_score`, `ayurvedic_dosha_vata`, `ayurvedic_dosha_pitta`, `ayurvedic_dosha_kapha`) que, segun la model card, toman valor cero o por defecto en el conjunto PDBBind porque estos complejos no son fitoquimicos ayurvedicos; se incluyen para mantener la misma forma de vector en entrenamiento e inferencia sobre datos ayurvedicos reales.

El entrenamiento se ejecuto en un kernel de Kaggle con GPU habilitada, con los datos procesados integramente dentro del entorno. El conjunto consta de 127 ejemplos de entrenamiento, 18 de validacion y 36 de test retenido, con particion por scaffolds de Bemis-Murcko y comprobacion de fuga por similitud de Tanimoto (similitud maxima entre particiones de 0.915). De 195 complejos candidatos se excluyeron honestamente 14 por fallos reales de parseo o puntuacion (fallos de parseo de SDF de ligando con RDKit, un fallo de salida de Vina, etiquetas ausentes), registrados y nunca sustituidos por datos fabricados. El conjunto procesado final (181 filas: 39 caracteristicas mas etiqueta pKd real) se publica como dataset companero.

## Capacidades

- Prediccion de afinidad de union proteina-ligando como valor continuo de pKd a partir de un vector de 39 caracteristicas tabulares.
- Integracion en pipelines de quimioinformatica que ya dispongan de descriptores RDKit y de energia de docking de AutoDock Vina.
- Comparacion de compuestos candidatos para triaje y priorizacion relativa dentro de una misma tanda de inferencia.
- Soporte de un esquema de caracteristicas fijo y versionado que permite reutilizar el mismo vector en entrenamiento e inferencia.
- Serializacion portable en joblib con escalador y nombres de caracteristicas incluidos, lo que facilita la reproducibilidad del preprocesamiento.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, vision, audio, tool calling, capacidades de agente ni soporte multilingue.

## Casos de uso

- Triaje inicial de fitoquimicos ayurvedicos: dado un lote de compuestos con descriptores RDKit y energia de docking calculada, el modelo produce un pKd estimado que permite ordenar candidatos antes de invertir en ensayos de laboratorio. Es adecuado porque su MAE de aproximadamente 1.35 unidades de pKd es informativo para ranking relativo, aunque no para prediccion absoluta.
- Filtrado de descarte temprano en pipelines de descubrimiento: los compuestos con prediccion muy desfavorable pueden marcarse para revision o descarte, reduciendo el numero de candidatos que pasan a etapas costosas de validacion experimental.
- Linea base reproducible para investigacion academica: el autor publica el conjunto de entrenamiento procesado y documenta la particion por scaffolds, lo que permite replicar el experimento y comparar futuros modelos contra esta referencia.
- Generacion de hipotesis en estudios etnofarmacologicos: las once caracteristicas heuristicas ayurvedicas permiten, en principio, incorporar informacion de clase fitoquimica y uso tradicional cuando se aplique sobre datos reales de compuestos ayurvedicos, aunque su aportacion predictiva no esta cuantificada.
- Docencia y formacion en quimioinformatica: el artefacto sirve como ejemplo completo de pipeline con docking real, descriptores QSAR, particion por scaffolds, control de fuga y comparacion honesta de cuatro regresores.
- Auditoria de calidad de datos en proyectos de drug discovery: el registro explicito de los 14 complejos excluidos por fallos de parseo o puntuacion constituye un caso practico de trazabilidad de datos y de gestion de valores ausentes sin imputacion fabricada.

## Benchmarks y rendimiento

Metricas reales sobre el conjunto de test retenido (36 ejemplos), segun la model card:

| Modelo | MAE | RMSE | R² | Pearson | Spearman |
|---|---|---|---|---|---|
| RandomForest (seleccionado) | 1.35 | 1.59 | 0.01 | 0.30 | 0.31 |
| GradientBoosting | 1.47 | 1.79 | -0.27 | 0.13 | 0.12 |
| Ridge | 1.67 | 1.93 | -0.47 | 0.13 | 0.15 |
| XGBoost | 1.64 | 1.90 | -0.42 | 0.08 | 0.01 |

Un R² de 0.01 indica que el modelo explica practicamente nada de la varianza mas alla de la media en complejos no vistos con este tamano de entrenamiento. El MAE de 1.35 unidades de pKd es la cifra mas informativa para un uso de ranking o triaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo es tabular y se ejecuta en CPU.
- GPU recomendadas: no necesarias para inferencia. El entrenamiento se realizo en un kernel de Kaggle con GPU habilitada, pero un RandomForest de este tamano puede entrenarse en CPU.
- Cabe en cualquier GPU consumer y en cualquier CPU convencional; el cuello de botella real es el calculo previo de descriptores RDKit y de docking con AutoDock Vina.
- Opciones de despliegue: carga directa con `joblib.load` en Python; integracion como funcion o servicio dentro de pipelines de quimioinformatica; no aplican vLLM, llama.cpp, Ollama ni TGI por no ser un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; para un RandomForest de este tamano se espera inferencia en el orden de milisegundos por muestra en CPU, aunque no se documenta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ayurvedic Drug Discovery Affinity Model (RandomForest) | no disponible | no aplica (39 caracteristicas) | MAE 1.35, R² 0.01 en test de 36 ejemplos | MIT | Hugging Face |
| GradientBoosting (mismo estudio) | no disponible | no aplica | MAE 1.47, R² -0.27 | MIT (mismo repo) | Incluido en el estudio |
| Ridge (mismo estudio) | no disponible | no aplica | MAE 1.67, R² -0.47 | MIT (mismo repo) | Incluido en el estudio |
| XGBoost (mismo estudio) | no disponible | no aplica | MAE 1.64, R² -0.42 | MIT (mismo repo) | Incluido en el estudio |

No se dispone de informacion sobre modelos externos comparables de la misma categoria en la documentacion proporcionada.

## Limitaciones y advertencias

- Rendimiento predictivo bajo: R² de 0.01 en test significa que el modelo apenas supera la prediccion de la media en complejos no vistos; no debe usarse como predictor absoluto de afinidad.
- Tamano de entrenamiento muy reducido (127 ejemplos), lo que limita la generalizacion y hace que las metricas tengan alta varianza.
- Las once caracteristicas ayurvedicas y fitoquimicas toman valores cero o por defecto en el conjunto PDBBind, por lo que su capacidad predictiva sobre datos ayurvedicos reales no esta validada.
- Riesgo de extrapolacion fuera del dominio de aplicabilidad: la model card exige una comprobacion de dominio antes de aceptar cualquier prediccion.
- Las predicciones no constituyen validacion clinica ni experimental; cualquier candidato requiere validacion en laboratorio humedo y ensayos clinicos antes de cualquier afirmacion terapeutica.
- Dependencia de un pipeline externo para generar las 39 caracteristicas: sin descriptores RDKit correctos y sin ejecucion de AutoDock Vina `--score_only`, el modelo no puede utilizarse.
- Licencia MIT, que permite uso comercial y modificacion con atribucion; no obstante, la licencia no exime de las advertencias cientificas anteriores.
- No se documentan sesgos demograficos ni linguisticos por no operar sobre texto ni sobre personas, pero si existe un sesgo de seleccion derivado del conjunto PDBBind y de la exclusion de 14 complejos con fallos de procesamiento.
- No se documentan parametros del bosque (numero de arboles, profundidad maxima), lo que dificulta la auditoria del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bhumika-tewari-282006/ayurvedic-drug-discovery-affinity-model
- Dataset companero de entrenamiento: https://huggingface.co/datasets/bhumika-tewari-282006/ayurvedic-affinity-training-data
- Dataset PDBBind v2013-core en Kaggle: https://www.kaggle.com/datasets/madukacharles/pdbbind-protein-ligand-binding-affinity-dataset
