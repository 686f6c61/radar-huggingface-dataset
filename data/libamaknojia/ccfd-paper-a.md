# LibaMaknojia/ccfd-paper-a

## Resumen

`LibaMaknojia/ccfd-paper-a` es un clasificador tabular de deteccion de fraude en tarjetas de credito, implementado con scikit-learn y empaquetado en formato joblib. No es un modelo de lenguaje ni una red neuronal profunda: se trata de un `RandomForestClassifier` de apenas cinco arboles y profundidad tres, entrenado sobre el dataset publico `mlg-ulb/creditcardfraud` (284.807 transacciones, 492 fraudes, prevalencia del 0,1727 %) con sobremuestreo SMOTE aplicado exclusivamente al conjunto de entrenamiento.

El repositorio reproduce el modelo con mejor F1 de validacion entre los nueve evaluados en Jemai et al., *IEEE Access* (2024), que compara GaussianNB, RandomForest y XGBoost con tecnicas de remuestreo ROS, RUS y SMOTE. Su relevancia es metodologica: sirve como referencia reproducible de un pipeline correcto frente a desbalance extremo (escalado ajustado solo en train, SMOTE sin fuga de datos, evaluacion sobre test intacto) y como linea base ligera (9 KB) para comparar con aproximaciones mas modernas.

El interes practico esta en su bajo coste computacional (0,0194 ms por muestra en CPU) y en que expone de forma explicita el compromiso precision-recall en un problema donde la exactitud global es enganosa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RandomForestClassifier (scikit-learn), 5 estimadores, `max_depth=3`, `max_samples=0.2`, `max_features=0.3` |
| Parametros totales | no disponible (no se reporta numero de parametros; tamano del artefacto 0,0090 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo tabular; entrada de 30 caracteristicas: `Time`, `V1..V28`, `Amount`) |
| Tipos de cuantizacion | no aplica (artefacto joblib en coma flotante de doble precision) |
| Idiomas soportados | no disponible (no aplica; modelo tabular sin componente textual) |
| Licencia | MIT |
| Formato de pesos | joblib (`model.joblib`, `scaler.joblib`) mas `model_info.json` |

## Arquitectura y entrenamiento

El estimador es un bosque aleatorio muy superficial: cinco arboles de decision con profundidad maxima tres, submuestreo de filas del 20 % (`max_samples=0.2`) y del 30 % de caracteristicas por division (`max_features=0.3`), con `random_state=42`. El preprocesado aplica `StandardScaler` unicamente sobre las columnas `Time` (indice 0) y `Amount` (indice 29), ajustado exclusivamente con el conjunto de entrenamiento; las 28 componentes `V1..V28` proceden de un PCA ya anonimizado en el dataset original y no se reescalan.

La particion es estratificada 70/15/15 con `random_state=42`. SMOTE se aplica estrictamente al split de entrenamiento, nunca a validacion ni a test, lo que evita la fuga de datos habitual en este tipo de experimentos. La seleccion del modelo se hizo entre los nueve candidatos del paper (GaussianNB, RandomForest y XGBoost, cada uno con ROS, RUS y SMOTE) escogiendo el mayor F1 en validacion (`val_F1 = 0,3245`, `val_ROC-AUC = 0,9704`). No hay datos de RLHF, DPO ni ajuste por preferencias: es aprendizaje supervisado clasico sobre etiquetas binarias.

## Capacidades

- Clasificacion binaria tabular de transacciones (fraude / no fraude) a partir de 30 caracteristicas numericas.
- Manejo de desbalance extremo mediante SMOTE en la fase de entrenamiento.
- Salida de probabilidad calibrada implicitamente por voto mayoritario de los arboles, con umbral de decision configurable (por defecto 0,5).
- Inferencia en CPU con latencia muy baja: 0,0194 ms por muestra.
- Serializacion ligera (joblib) apta para despliegue embebido en servicios Python.
- No soporta tool calling, agentes, razonamiento multi-paso, vision, audio ni capacidades multilingues.
- No dispone de modo de pensamiento ni de etiquetas think.

## Casos de uso

- Filtro de primera linea en autorizacion de pagos: el modelo evalua cada transaccion en microsegundos y, con un umbral ajustado a la baja, deriva las sospechosas a revision humana, aprovechando su recall del 83,78 % sobre el test.
- Linea base reproducible en investigacion: sirve para validar pipelines de deteccion de fraude antes de invertir en modelos mas complejos, ya que el repositorio documenta particion, escalado y SMOTE de forma auditable.
- Docencia y formacion en aprendizaje desbalanceado: el caso ilustra por que la exactitud del 99,43 % es enganosa y por que deben priorizarse PR-AUC (0,7286), F1 (0,3388) y recall.
- Monitorizacion de deriva en produccion: al ser un artefacto de 9 KB con inferencia determinista, es sencillo versionarlo y comparar su comportamiento entre lotes para detectar cambios en la distribucion de transacciones.
- Sistemas con restricciones de recursos: entornos edge o contenedores sin GPU pueden ejecutar el clasificador sin dependencias pesadas, solo scikit-learn y joblib.
- Generacion de alertas de bajo volumen: en escenarios donde el coste de un falso positivo es asumible (230 falsos positivos frente a 62 verdaderos positivos en test), el modelo actua como tamiz economico previo a modelos mas costosos.
- Analisis de sensibilidad al umbral: permite estudiar el compromiso precision-recall en un problema con prevalencia real del 0,173 %, util para definir politicas de riesgo.

## Benchmarks y rendimiento

Metricas reportadas por el autor sobre el 15 % de test intacto (42.722 filas, 74 fraudes, umbral 0,5):

| Metrica | Valor |
|---|---:|
| Precision | 0,2123 |
| Recall (sensibilidad) | 0,8378 |
| F1 | 0,3388 |
| Especificidad | 0,9946 |
| ROC-AUC | 0,9460 |
| PR-AUC | 0,7286 |
| Exactitud | 0,9943 |
| Inferencia (CPU) | 0,0194 ms/muestra |
| Inferencia (GPU) | no aplica (solo CPU) |
| Tamano del modelo | 0,0090 MB |

Metricas de validacion durante la seleccion: `val_F1 = 0,3245` y `val_ROC-AUC = 0,9704`. No se han publicado resultados comparativos frente a los otros ocho modelos del paper en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplica; el modelo es solo CPU y ocupa 0,0090 MB en disco.
- GPU recomendadas: ninguna; el autor indica explicitamente inferencia solo en CPU.
- Cabe en cualquier GPU consumer y en cualquier CPU moderna, incluidos entornos sin acelerador.
- Opciones de despliegue: carga directa con `joblib.load` en Python, servido mediante FastAPI o Flask, o integracion en pipelines de scikit-learn. No es compatible con vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos de lenguaje.
- Latencia y throughput: 0,0194 ms por muestra en CPU, lo que equivale a mas de 50.000 muestras por segundo en un solo nucleo, segun la medicion del autor.

## Comparativa con modelos similares

| Modelo | Familia | Parametros / complejidad | Contexto / entrada | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `LibaMaknojia/ccfd-paper-a` (RandomForest + SMOTE) | Bosque aleatorio tabular | 5 arboles, profundidad 3 | 30 caracteristicas | Test F1 0,3388; PR-AUC 0,7286; ROC-AUC 0,9460 | MIT | Hugging Face (0 descargas) |
| GaussianNB + ROS/RUS/SMOTE (Paper A) | Modelo generativo Naive Bayes | no disponible | 30 caracteristicas | no disponible en la informacion | no disponible | Referenciado en Jemai et al. (2024) |
| XGBoost + ROS/RUS/SMOTE (Paper A) | Gradient boosting | no disponible | 30 caracteristicas | no disponible en la informacion | no disponible | Referenciado en Jemai et al. (2024) |

Los tres candidatos pertenecen al mismo estudio y comparten dataset y protocolo de particion, por lo que la comparacion es directa en metodologia; sin embargo, la informacion disponible no incluye las metricas de test de los otros ocho modelos, solo el F1 de validacion del ganador.

## Limitaciones y advertencias

- El ensamble es deliberadamente muy superficial (5 arboles, profundidad 3), lo que limita la precision: 230 falsos positivos frente a 62 verdaderos positivos en el conjunto de test.
- La exactitud del 99,43 % es enganosa bajo un desbalance del 0,173 %; deben priorizarse PR-AUC, recall, precision y F1.
- Entrenado con caracteristicas anonimizadas por PCA procedentes de dos dias de transacciones europeas (septiembre de 2013); el rendimiento puede degradarse en flujos de pago modernos o de otras regiones.
- No se reportan analisis de sesgo por subgrupos ni evaluacion de robustez frente a ataques adversariales.
- Licencia MIT: permite uso comercial sin restricciones, pero no hay garantia implicita de idoneidad para produccion.
- El umbral por defecto de 0,5 no esta optimizado para el coste asimetrico de los errores; en produccion conviene recalibrarlo.
- No dispone de versionado de modelo, tarjeta de datos ni pruebas automatizadas en el repositorio.
- El repositorio registra 0 descargas y 0 likes, por lo que no existe validacion externa de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LibaMaknojia/ccfd-paper-a
- Dataset: https://huggingface.co/datasets/mlg-ulb/creditcardfraud
- Articulo de referencia: Jemai et al., *IEEE Access*, 2024 (deteccion de fraude en tarjetas de credito con ROS, RUS y SMOTE); enlace directo no disponible en la informacion proporcionada.
