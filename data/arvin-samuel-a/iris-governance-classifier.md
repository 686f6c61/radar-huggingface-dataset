# arvin-samuel-a/iris-governance-classifier

## Resumen

`iris-governance-classifier` es un clasificador tabular basado en un arbol de decision de profundidad 4 (`sklearn.tree.DecisionTreeClassifier(max_depth=4, random_state=1)`) que predice la especie de una flor de iris (setosa, versicolor o virginica) a partir de cuatro medidas en centimetros. Lo desarrolla el usuario arvin-samuel-a como entregable de la semana 9 del curso MLOps del programa IITM BS, con el objetivo declarado de demostrar practicas de ML responsable: auditoria de equidad con Fairlearn, explicabilidad con SHAP, monitorizacion de deriva y documentacion rigurosa del modelo.

No es un modelo de lenguaje ni un transformer: es un artefacto scikit-learn de proposito didactico, serializado con skops (`model.skops`), entrenado sobre el dataset IRIS de Fisher tal como lo distribuye scikit-learn (150 flores, 50 por especie, 4 caracteristicas). Su relevancia no esta en el rendimiento predictivo (trivial en IRIS) sino en servir como plantilla reproducible de model card: cada cifra del documento se reproduce reejecutando los scripts del repositorio fuente, con todas las semillas fijadas.

La licencia es MIT y el pipeline declarado es `tabular-classification`. El modelo no soporta idiomas, generacion de texto ni tool calling; cualquier uso fuera de la docencia y la revision metodologica queda explicitamente fuera de alcance segun el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Arbol de decision CART (`sklearn.tree.DecisionTreeClassifier`, `max_depth=4`, `random_state=1`) |
| Parametros totales | no disponible (arbol con profundidad maxima 4; numero de nodos no publicado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo tabular, sin ventana de contexto) |
| Tipos de cuantizacion | no disponible (no se documenta cuantizacion; el artefacto es `model.skops`) |
| Idiomas soportados | no disponible (no procesa lenguaje natural) |
| Licencia | MIT |
| Formato de pesos | skops (`model.skops`), serializado con skops 0.16.0 sobre scikit-learn 1.9.1 |
| Entradas | `sepal_length`, `sepal_width`, `petal_length`, `petal_width` (cm, float) |
| Salida | etiqueta de especie; `predict_proba` devuelve una probabilidad por clase |
| Atributo sensible | `location` (0/1, aleatorio, excluido del entrenamiento; solo para auditoria) |
| Version | semana 9 (2026-12), rama `week_9` |
| Framework | scikit-learn 1.9.1, skops 0.16.0 |

## Arquitectura y entrenamiento

El modelo es un arbol de decision CART con profundidad maxima 4, entrenado con scikit-learn 1.9.1. Trabaja sobre cuatro caracteristicas numericas continuas en centimetros y produce tres clases. Al ser un arbol poco profundo, el modelo es intrinsecamente interpretable: las decisiones se pueden trazar nodo a nodo, y el autor complementa esa interpretabilidad nativa con valores SHAP exactos calculados con el explainer `Exact` de shap 0.51 usando las 150 flores como conjunto de fondo. La suma del valor base y los valores SHAP reproduce exactamente `predict_proba`, lo que permite auditar cada prediccion de forma aditiva.

Los datos de entrenamiento son las 150 flores del dataset IRIS de Fisher tal como lo distribuye scikit-learn, con 50 ejemplares por especie y cuatro medidas. Se aplica un split estratificado con `random_state=42`: 90 flores para entrenamiento y 60 para test. El atributo sensible `location` se genera de forma aleatoria (semilla 42 de numpy; 71 flores en la ubicacion 0 y 79 en la 1) y se excluye del entrenamiento: es un identificador de grupo para la auditoria de Fairlearn, no un predictor. Al ser aleatorio, no contiene informacion sobre la flor, lo que convierte al modelo en un caso de control util para validar el propio procedimiento de auditoria. No hay RLHF, DPO ni fases de ajuste: es un ajuste supervisado clasico sobre un dataset de juguete. La innovacion tecnica destacable no esta en el algoritmo sino en el envoltorio de gobernanza: model card reproducible, auditoria de equidad con test de permutacion, monitorizacion de deriva con Kolmogorov-Smirnov, distancia de Wasserstein y PSI, y explicaciones SHAP exactas por clase.

## Capacidades

- Clasificacion tabular multiclase (tres especies de iris) a partir de cuatro caracteristicas numericas.
- Prediccion probabilistica por clase mediante `predict_proba`.
- Explicabilidad exacta por instancia y por clase mediante valores SHAP aditivos.
- Auditoria de equidad integrada: metricas desagregadas por grupo, demographic parity y equal opportunity con Fairlearn `MetricFrame`.
- Monitorizacion de deriva de datos: test de dos muestras de Kolmogorov-Smirnov por caracteristica, con Wasserstein y PSI como tamanos del efecto.
- Serializacion segura y portable con skops, apta para despliegue en pipelines de scikit-learn.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni capacidades multilingues.

## Casos de uso

- Docencia de ML responsable: el modelo sirve como ejemplo completo de model card reproducible, con scripts sembrados que regeneran cada metrica, para cursos de MLOps y auditoria de modelos.
- Validacion de procedimientos de auditoria de equidad: al usar un atributo sensible aleatorio, permite comprobar que la herramienta de auditoria (Fairlearn) no detecta brechas espurias y que el test de permutacion se comporta como se espera bajo la hipotesis nula.
- Demostracion de explicabilidad SHAP: con solo cuatro caracteristicas y tres clases, es un banco de pruebas ideal para ensenar explicaciones aditivas exactas y comparar la importancia global con la local.
- Prueba de sistemas de monitorizacion de deriva: el autor simula datos de produccion con desplazamientos conocidos (petal_length +1,5 cm, petal_width +0,4 cm, sepal_length +0,8 cm) para verificar que el detector KS con Wasserstein y PSI dispara las alertas correctas.
- Plantilla de gobernanza para equipos: el formato de la model card (uso previsto, datos, rendimiento desagregado, equidad, explicabilidad, deriva) se puede reutilizar como esqueleto en proyectos reales de clasificacion tabular.
- Integracion en pipelines de CI/CD de scikit-learn: el artefacto skops se puede cargar y evaluar en tests automatizados para verificar que el modelo no ha cambiado entre versiones del pipeline.
- Ejercicio de analisis de proxies: el propio autor advierte que un atributo sensible real puede correlacionarse con las caracteristicas aunque se excluya del entrenamiento; el modelo sirve para ilustrar ese riesgo en un entorno controlado.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el split de test (60 flores). Precision y recall son macro-promediados sobre las tres especies. Ninguna metrica esta verificada de forma independiente (`verified: false`).

| Metrica | Global | Ubicacion 0 (24) | Ubicacion 1 (36) | Brecha | p de permutacion |
|---|---:|---:|---:|---:|---:|
| Accuracy | 0,950 | 0,958 | 0,944 | 0,014 | 1,00 |
| Precision (macro) | 0,951 | 0,958 | 0,944 | 0,014 | 0,79 |
| Recall (macro) | 0,950 | 0,967 | 0,949 | 0,018 | 0,73 |
| Tasa de seleccion virginica (paridad demografica) | 0,317 | 0,333 | 0,306 | 0,028 | 1,00 |
| Recall virginica (igualdad de oportunidad) | 0,900 | 1,000 | 0,846 | 0,154 | 0,41 |

La mayor brecha entre grupos es el recall de virginica (0,154): la ubicacion 1 falla 2 de sus 13 virginicas y la ubicacion 0 ninguna de sus 7. El test de permutacion (1.000 rebarajados aleatorios de `location`) encuentra una brecha igual o mayor en el 41 % de los rebarajados, por lo que el autor la atribuye a ruido de muestra pequena y no a sesgo. No se han publicado resultados de benchmarks comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: practicamente nula; el artefacto es un arbol de profundidad 4 serializado con skops, del orden de kilobytes.
- GPU recomendadas: ninguna; el modelo se ejecuta en CPU sin necesidad de aceleracion.
- Cabe en cualquier GPU consumer y en cualquier CPU moderna, incluidos entornos de menos de 1 GB de RAM.
- Opciones de despliegue: carga directa con `skops.load` en Python, servicio REST con FastAPI o Flask, integracion en pipelines de scikit-learn, contenedores ligeros (imagenes de decenas de MB). No aplica vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos de lenguaje.
- Latencia y throughput: no disponibles de forma publicada; para un arbol de este tamano la inferencia es del orden de microsegundos por muestra en CPU, aunque el autor no reporta mediciones.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Accuracy en IRIS (test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| iris-governance-classifier | Arbol de decision (profundidad 4) | no disponible | no aplica | 0,950 | MIT | Hugging Face |
| Regresion logistica sobre IRIS | Modelo lineal | no disponible | no aplica | no disponible | no disponible | scikit-learn |
| Random Forest sobre IRIS | Ensemble de arboles | no disponible | no aplica | no disponible | no disponible | scikit-learn |
| SVM con kernel RBF sobre IRIS | Modelo kernel | no disponible | no aplica | no disponible | no disponible | scikit-learn |

No se dispone de resultados publicados de estos modelos alternativos sobre el mismo split en la informacion proporcionada; la comparativa se limita a la categoria y al marco de uso. La diferencia relevante frente a las alternativas no es el rendimiento sino el envoltorio de gobernanza (auditoria de equidad, SHAP exacto, monitorizacion de deriva y model card reproducible) que acompana al artefacto.

## Limitaciones y advertencias

- Uso previsto exclusivamente docente y de revision metodologica; fuera de alcance la identificacion botanica real y cualquier decision sobre personas.
- El modelo solo conoce tres especies de iris; ante una flor de otra especie devolvera con seguridad una de las tres.
- El atributo sensible `location` es aleatorio y no informativo: la ausencia de brechas de equidad es el resultado esperado y no demuestra que el procedimiento funcione con atributos sensibles reales.
- Riesgo de discriminacion por proxy: un atributo sensible real puede correlacionarse con las caracteristicas aunque se excluya del entrenamiento; el autor recomienda repetir la auditoria cuando cambien los datos o el significado de `location`.
- Con aproximadamente 30 flores de test por grupo, solo se detectan brechas grandes de forma fiable; las brechas pequenas pueden pasar desapercibidas.
- Las metricas declaradas no estan verificadas de forma independiente (`verified: false`); proceden de los scripts del autor.
- El modelo no procesa lenguaje natural: no tiene capacidades multilingues, de generacion de texto ni de razonamiento.
- La licencia MIT permite uso comercial, pero el propio autor desaconseja cualquier aplicacion fuera de la docencia y la auditoria metodologica.
- No se documenta cuantizacion ni formatos alternativos de pesos; el unico artefacto publicado es `model.skops`, lo que limita su uso fuera del ecosistema scikit-learn/skops.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/arvin-samuel-a/iris-governance-classifier
- Dataset IRIS de scikit-learn: https://huggingface.co/datasets/scikit-learn/iris
- Documentacion de scikit-learn: https://scikit-learn.org
- Documentacion de skops: https://skops.readthedocs.io
- Documentacion de Fairlearn: https://fairlearn.org
- Documentacion de SHAP: https://shap.readthedocs.io
