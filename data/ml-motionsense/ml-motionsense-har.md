# ml-motionsense/ml-motionsense-har

## Resumen

ml-motionsense-har es un paquete de modelos de aprendizaje automático clásico para el reconocimiento de actividad humana (HAR) a partir de sensores de movimiento de teléfonos móviles. Lo desarrolla el usuario ml-motionsense en el contexto de un proyecto académico de la asignatura CIE 317 Machine Learning (el propio autor indica que el material se preparó con asistencia de IA). El problema que resuelve es la clasificación de seis actividades (caminar, correr, subir escaleras, bajar escaleras, sentarse y estar de pie) a partir de ventanas de señal de acelerómetro y giroscopio.

Su relevancia radica en el enfoque cross-device: a diferencia del modelo de fase 1, entrenado únicamente con MotionSense (24 personas, un iPhone 6s), los modelos de fase 2 se entrenaron con 49 personas y tres teléfonos (iPhone 6s, Galaxy S2 y Galaxy S4), lo que mejora la generalización a personas y dispositivos no vistos. No es una red neuronal ni un modelo de lenguaje: se trata de clasificadores tabulares clásicos (Extra Trees, SVM con kernel RBF, XGBoost, regresión logística y Random Forest) serializados con joblib y consumibles desde scikit-learn.

El repositorio ocupa 0,1 GB e incluye cinco modelos principales más 31 modelos adicionales de comparación (36 en total), con puntuaciones de Macro-F1 documentadas para cada combinación de tipo de modelo y conjunto de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Aprendizaje automatico clasico sobre caracteristicas tabulares: Extra Trees, SVM (kernel RBF), XGBoost, regresion logistica, regresion logistica + PCA y Random Forest |
| Parametros totales | No disponible (no aplica: no es una red neuronal; se trata de modelos de arboles y kernels) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible (no aplica; ventana de entrada de 2,56 s: 128 muestras a 50 Hz, 12 canales, 192 caracteristicas) |
| Tipos de cuantizacion | No disponible (los artefactos se distribuyen en joblib sin cuantizacion) |
| Idiomas soportados | No disponibles (modelo de senales, no de texto; las etiquetas de salida son abreviaturas: wlk, jog, ups, dws, sit, std) |
| Licencia | No disponible |
| Formato de pesos | joblib (scikit-learn, XGBoost y SVM serializados) |

## Arquitectura y entrenamiento

Los modelos no emplean aprendizaje profundo. La entrada se transforma en un vector de 192 caracteristicas tabulares (`gravity_v1` en `har.py`) extraidas de ventanas de 2,56 segundos con 128 muestras a 50 Hz y 12 canales de sensores. Sobre esa representacion se entrenan clasificadores de seis actividades: Extra Trees como modelo principal de la fase 1, y en la fase 2 cuatro variantes cross-device (Extra Trees, SVM RBF, XGBoost y una variante de Extra Trees adaptada con los miembros del equipo), todas precedidas por la armonizacion de senal `harmonise.from_50hz`.

El entrenamiento cross-device combina tres fuentes: MotionSense (24 personas, iPhone 6s), Shoaib (10 personas, Galaxy S2) y RealWorld (15 personas, Galaxy S4), con un total de 49 personas y 3 telefonos, y un numero balanceado de ventanas por telefono y actividad (11.340 en total, igual que el conjunto solo de MotionSense con el que se compara). La validacion se hace por persona (5 folds por persona), de modo que una persona nunca aparece simultaneamente en entrenamiento y test. Los modelos `adapted` incorporan adicionalmente datos de los cuatro miembros del equipo, que son los que figuran como evaluadores en la tabla de resultados; por tanto, su puntuacion esperada corresponde a la fila de validacion leave-one-person-out (0,821 con XGBoost). El repositorio contiene 36 modelos resultantes de cruzar 6 tipos de modelo con 6 conjuntos de entrenamiento.

## Capacidades

- Clasificacion de seis actividades humanas a partir de sensores de movimiento: walking (`wlk`), jogging (`jog`), walking upstairs (`ups`), walking downstairs (`dws`), sitting (`sit`) y standing (`std`).
- Clasificacion tabular a partir de 192 caracteristicas derivadas de ventanas de 2,56 s a 50 Hz con 12 canales.
- Generalizacion cross-device: los modelos de fase 2 estan entrenados para funcionar con telefonos y personas no vistos en el entrenamiento.
- Admite adaptacion ligera con datos propios: la variante `adapted` incorpora 4 personas adicionales y reporta una mejora de Macro-F1 de 0,769 a hasta 0,821 en XGBoost.
- Importable directamente con scikit-learn mediante joblib, sin dependencia de GPU ni de librerias de inferencia de redes neuronales.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, vision, tool calling, capacidad de agentes ni modo de razonamiento explicito.

## Casos de uso

- Monitorizacion de actividad en aplicaciones moviles: el modelo clasifica la actividad del usuario en ventanas de 2,56 s con 192 caracteristicas, con una latencia de inferencia propia de Extra Trees o SVM (del orden de microsegundos a milisegundos por ventana), por lo que puede ejecutarse en el propio telefono sin servidor.
- Deteccion de actividad cross-device en flotas heterogeneas: al haberse entrenado con tres modelos de telefono distintos, es adecuado para aplicaciones que se despliegan sobre Android e iPhone sin reentrenar por dispositivo.
- Seguimiento de ejercicio y salud: distingue caminar, correr y subir o bajar escaleras con Macro-F1 de 0,918 sobre personas nuevas de los datasets publicos (5 folds por persona), cifra util para contabilizar escaleras o estimar intensidad sin modelos neuronales.
- Deteccion de sedentarismo: la distincion entre `sit` y `std` permite generar avisos de permanencia sentado o de cambio de postura en aplicaciones de bienestar laboral.
- Personalizacion en el dispositivo con pocos datos: el flujo documentado de los modelos `adapted` muestra que anadir los datos de cuatro usuarios mejora el Macro-F1 de 0,769 a 0,821 (XGBoost) en los propios telefonos de esos usuarios, lo que sirve de patron para entrenar calibraciones por usuario en produccion.
- Pipeline de investigacion reproducible en HAR: los 36 modelos y sus puntuaciones permiten comparar seis familias de clasificadores y seis regimenes de entrenamiento bajo la misma extraccion de caracteristicas (`harmonise.py` y `gravity_v1`), util como linea base para futuros trabajos.
- Analisis de sensores en dispositivos con restricciones de computo: al requerir solo CPU y pesos del orden de decenas de megabytes dentro de un repositorio de 0,1 GB, encaja en gateways, Raspberry Pi o telemetria embebida donde no cabe un modelo profundo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible en el sentido de MMLU, HumanEval o GSM8K (el modelo no es de lenguaje). Los datos de evaluacion proporcionados son de Macro-F1 por persona, con la persona de test fuera del entrenamiento:

| Evaluacion (Macro-F1, Extra Trees) | Entrenado solo con MotionSense | Entrenado con datos cross-device |
|---|---|---|
| Personas nuevas de los datasets publicos (5 folds por persona) | 0,886 | 0,918 |
| Cuatro miembros del equipo, cinco telefonos | 0,720 | 0,769 |

Resultados en los telefonos propios de los cuatro miembros del equipo (media de cuatro personas, persona de test fuera del entrenamiento):

| Datos de entrenamiento | Extra Trees | SVM | XGBoost |
|---|---|---|---|
| Modelo de fase 1, sin cambios | 0,679 | 0,700 | 0,671 |
| Cross-device | 0,769 | 0,761 | 0,763 |
| Cross-device + otros miembros del equipo | 0,789 | 0,805 | 0,821 |

Matriz completa de los 36 modelos por Macro-F1 (conjunto de entrenamiento frente a familia de modelo):

| Entrenado con | Regresion logistica | Regresion logistica + PCA | SVM | Random Forest | Extra Trees | XGBoost |
|---|---|---|---|---|---|---|
| MotionSense, formato original (24 personas) | 0,700 | 0,736 | 0,700 | 0,657 | 0,679 | 0,671 |
| MotionSense, formato comun (24 personas) | 0,775 | 0,773 | 0,731 | 0,685 | 0,720 | 0,710 |
| MotionSense, formato comun + equipo | 0,830 | 0,808 | 0,780 | 0,756 | 0,756 | 0,789 |

Nota: el modelo elegido por los autores es `phase2_adapted_all_team_xgboost.joblib`. Los tres ficheros `adapted` se entrenaron con los cuatro miembros del equipo, por lo que su puntuacion esperada es la de la ultima fila, obtenida dejando una persona fuera cada vez.

## Requisitos de hardware

- VRAM: no aplica; los modelos corren en CPU y no requieren GPU.
- GPU recomendadas: no disponible (ninguna necesaria; cualquier CPU es suficiente).
- Cabe en hardware consumer: si, en portatiles, telefonos y placas como Raspberry Pi, dado que el repositorio completo ocupa 0,1 GB y los modelos principales son ficheros joblib de Extra Trees, SVM, XGBoost o regresion logistica.
- Opciones de despliegue: carga directa con `joblib.load` y scikit-learn (para los modelos XGBoost se requiere tambien la libreria xgboost). No se documentan opciones de vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de artefacto.
- Latencia y throughput: no disponibles de forma explicita en la model card; la inferencia sobre un vector de 192 caracteristicas en Extra Trees, SVM o regresion logistica es del orden de microsegundos a milisegundos por ventana en CPU, pero no se han publicado mediciones.
- Requisito de proceso previo: el pipeline de armonizacion `harmonise.from_50hz` y la extraccion `gravity_v1` (192 caracteristicas) se ejecutan antes de la inferencia y forman parte del coste real del sistema.

## Comparativa con modelos similares

Los terminos de comparacion naturales son los propios modelos de la fase 1 del mismo repositorio y los modelos de la literatura de HAR basados en aprendizaje profundo, cuyas cifras no se proporcionan en la informacion disponible.

| Modelo | Datos de entrenamiento | Contexto / entrada | Macro-F1 en telefonos propios | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `phase1_model.joblib` (Extra Trees) | MotionSense, 24 personas, 1 telefono | Ventana de 2,56 s, 192 caracteristicas | 0,679 | No disponible | Hugging Face |
| `phase2_cross_device.joblib` (Extra Trees) | 49 personas, 3 telefonos (datos publicos) | Ventana de 2,56 s, 192 caracteristicas | 0,769 | No disponible | Hugging Face |
| `phase2_adapted_all_team_xgboost.joblib` (XGBoost) | Cross-device + 4 miembros del equipo | Ventana de 2,56 s, 192 caracteristicas | 0,821 (esperado, leave-one-out) | No disponible | Hugging Face |
| Modelos profundos tipo CNN/LSTM de HAR | No disponible | No disponible | No disponible | No disponible | No disponible |

Comparativa por familia de modelo dentro del repositorio: en formato comun con datos del equipo, la regresion logistica obtiene 0,830 y supera a Extra Trees (0,756) y XGBoost (0,789) en el conjunto MotionSense + equipo, mientras que en los telefonos propios el mejor es XGBoost adaptado (0,821). No hay informacion sobre modelos externos comparables en tamano, contexto, rendimiento, licencia y disponibilidad mas alla de los datasets citados.

## Limitaciones y advertencias

- Licencia no disponible: no hay licencia declarada en el repositorio ni en la model card, por lo que el uso comercial no esta autorizado de forma explicita; es imprescindible contactar con el autor antes de cualquier despliegue productivo.
- Modelo de ambito academico: el autor lo presenta como trabajo de la asignatura CIE 317 y advierte de que se preparo con asistencia de IA; no hay proceso de validacion externo ni mantenimiento declarado.
- Evaluacion muy reducida: las cifras de los telefonos propios se obtienen con solo cuatro personas y cinco telefonos, y el numero de descargas y likes es cero en la fecha de la informacion.
- Riesgo de sobreajuste al dominio: el rendimiento cae de 0,918 sobre personas de los datasets publicos a 0,769-0,821 sobre telefonos propios, lo que indica sensibilidad a cambios de dispositivo, colocacion del telefono y estilo de movimiento.
- Seis clases cerradas: cualquier actividad fuera de `wlk`, `jog`, `ups`, `dws`, `sit` y `std` se forzara a una de las seis etiquetas, sin deteccion de clase desconocida.
- Dependencia del preprocesado: los modelos `cross_device` y `adapted` exigen ejecutar `harmonise.from_50hz`; usarlos con el formato original sin armonizar previsiblemente degradara el resultado, segun la propia tabla del autor (por ejemplo, 0,679 frente a 0,720 en Extra Trees).
- Los ficheros `adapted` contienen datos de los cuatro miembros del equipo en entrenamiento: no son independientes de las metricas publicadas para esos mismos usuarios, y carecen de evaluacion con personas totalmente externas.
- Sesgos conocidos no documentados: no se detalla composicion demografica de los datasets de entrenamiento ni posibles sesgos por edad, sexo o condicion fisica.
- Idiomas: no aplica; las salidas son abreviaturas de actividad en ingles y no se declara soporte multilingue.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto; el riesgo equivalente es clasificacion erronea de la actividad.
- No hay informacion sobre latencia, consumo energetico ni rendimiento en tiempo real en dispositivos concretos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ml-motionsense/ml-motionsense-har
- Codigo y notebook: https://github.com/m7mdlgd/ML-MotionSense
- Listado de los 36 modelos: https://huggingface.co/ml-motionsense/ml-motionsense-har/blob/main/all_models/models.csv
- Modelo de fase 1: https://huggingface.co/ml-motionsense/ml-motionsense-har/blob/main/phase1_model.joblib
- Modelos cross-device y adaptados: https://huggingface.co/ml-motionsense/ml-motionsense-har/blob/main/phase2_cross_device.joblib , https://huggingface.co/ml-motionsense/ml-motionsense-har/blob/main/phase2_adapted_all_team.joblib , https://huggingface.co/ml-motionsense/ml-motionsense-har/blob/main/phase2_adapted_all_team_svm.joblib , https://huggingface.co/ml-motionsense/ml-motionsense-har/blob/main/phase2_adapted_all_team_xgboost.joblib
- Modelos por conjunto de entrenamiento (carpetas de `all_models/`): https://huggingface.co/ml-motionsense/ml-motionsense-har/tree/main/all_models
- Datasets citados en la model card: MotionSense, Shoaib y RealWorld (no se proporcionan URL en la informacion disponible)
