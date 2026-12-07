# devyanggreani8/credit-card-fraud-detection

## Resumen

El repositorio `devyanggreani8/credit-card-fraud-detection` contiene un clasificador binario serializado con `joblib` cuyo objetivo es distinguir transacciones de tarjeta de credito fraudulentas (clase 1) de las legitimas (clase 0). No se trata de un modelo de lenguaje ni de una red neuronal profunda, sino de un `RandomForestClassifier` de scikit-learn 1.6.1 entrenado sobre un conjunto de 2.000 transacciones con 18 caracteristicas de entrada (9 numericas y 5 categoricas declaradas en la model card, con un total de 18 features segun el autor).

El modelo es relevante unicamente como ejemplo didactico o como punto de partida para un pipeline de deteccion de fraude: su tamano es minimo (el repositorio ocupa 0.0 GB segun Hugging Face), no requiere GPU y se carga en memoria en milisegundos. No dispone de model card en castellano ni de documentacion tecnica mas alla del README en indonesio, y no se han publicado pesos en formato abierto estandar (safetensors, GGUF) sino un artefacto `joblib`.

Las metricas declaradas por el autor (accuracy 0.9750, precision 1.0000, recall 0.7436, F1 0.8529) apuntan a un modelo con alta precision pero recall moderado, lo que implica que dejaria pasar aproximadamente una de cada cuatro transacciones fraudulentas. Es un dato relevante para cualquier evaluacion en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RandomForestClassifier (scikit-learn 1.6.1) |
| Parametros totales | no disponible (no es un modelo neuronal; numero de arboles y profundidad no declarados) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (clasificador tabular, no secuencial) |
| Tipos de cuantizacion | no aplica (artefacto joblib, no cuantizable) |
| Idiomas soportados | no disponible (no procesa texto; features categoricas codificadas) |
| Licencia | no disponible |
| Formato de pesos | joblib (serializacion de scikit-learn) |

## Arquitectura y entrenamiento

El modelo es un bosque aleatorio (`RandomForestClassifier`) de scikit-learn, un ensamblado de arboles de decision con bagging y seleccion aleatoria de subconjuntos de features en cada split. No hay informacion sobre el numero de estimadores, la profundidad maxima, el criterio de impureza ni los hiperparametros de regularizacion empleados. Tampoco se documenta el proceso de preprocesado: la model card menciona `X_baru_scaled` en el ejemplo de uso, lo que sugiere que las features numericas se escalan antes de la inferencia, pero no se especifica el escalador (StandardScaler, MinMaxScaler, etc.) ni si forma parte del artefacto serializado.

El conjunto de entrenamiento declarado consta de 2.000 transacciones con 18 features: 9 numericas (`Amount`, `Cardholder_Age`, `Distance_From_Home`, `Transaction_Frequency`, `Previous_Transaction_Amount`, `Average_Transaction_Amount`, `Failed_Transaction_Count`, `Account_Age_Days`, `Credit_Limit`) y 5 categoricas (`Merchant_Category`, `Card_Type`, `Transaction_Type`, `International_Transaction`, `Online_Transaction`). La model card no detalla la tasa de fraude del dataset, el split train/test, ni si se aplico sobremuestreo, submuestreo o ponderacion de clases para compensar el desbalanceo tipico de este dominio.

## Capacidades

- Clasificacion binaria tabular: predice si una transaccion es fraude (1) o no fraude (0) a partir de 14 features declaradas (9 numericas y 5 categoricas).
- Inferencia local sin GPU: al ser un artefacto scikit-learn, se ejecuta en CPU y se integra directamente en pipelines de Python.
- Serializacion ligera: el modelo se carga con `joblib.load` y se invoca con `model.predict(X_baru_scaled)`.
- No soporta tool calling, function calling ni razonamiento multi-paso.
- No tiene capacidades multilingues, de vision, audio ni generacion de texto.
- No dispone de modo thinking ni de decodificacion especulativa.

## Casos de uso

- Filtro previo en un pipeline de scoring de fraude: dado que el modelo es un bosque aleatorio ligero, puede ejecutarse como primera capa de triaje en cada transaccion antes de derivar los casos sospechosos a un modelo mas costoso o a revision manual. Su alta precision (1.0000 declarada) lo hace adecuado para no generar falsos positivos en esta etapa.
- Prototipado rapido de un sistema antifraude: sirve como baseline reproducible en un notebook o script para comparar contra modelos mas complejos (XGBoost, redes neuronales tabulares) antes de invertir en infraestructura.
- Educacion y demos: util para ilustrar el flujo completo de un clasificador tabular (carga con joblib, escalado, prediccion) en cursos o articulos tecnicos.
- Deteccion de anomalias en tiempo casi real en entornos con recursos limitados: al no requerir GPU ni un servidor de inferencia especializado, puede desplegarse en una funcion serverless o en un contenedor pequeno.
- Analisis exploratorio de reglas de negocio: las features de entrada (`Failed_Transaction_Count`, `Distance_From_Home`, `International_Transaction`) permiten inspeccionar que variables pesan mas en la decision, aunque la model card no publica importancias.
- Integracion en un sistema de alertas: las transacciones clasificadas como fraude pueden enrutarse a un panel de revision humana, dado el recall moderado (0.7436) que aconseja supervision.

## Benchmarks y rendimiento

| Metrica | Valor declarado |
|---|---:|
| Accuracy | 0.9750 |
| Precision | 1.0000 |
| Recall | 0.7436 |
| F1-Score | 0.8529 |

No se han publicado resultados de benchmarks adicionales ni comparaciones con otros modelos en la informacion disponible. Las cifras anteriores proceden exclusivamente de la model card del autor y no se especifica sobre que split (train, validacion o test) se calcularon.

## Requisitos de hardware

- VRAM: no aplica; el modelo se ejecuta en CPU.
- GPU recomendadas: ninguna; no requiere aceleracion por hardware.
- Cabe en cualquier equipo consumer: el repositorio ocupa 0.0 GB y un `RandomForestClassifier` de este tamano se carga en pocos megabytes de RAM.
- Opciones de despliegue: scripts Python con `joblib` y scikit-learn 1.6.1; puede envolverse en FastAPI, Flask o una funcion serverless. No es compatible con vLLM, llama.cpp, Ollama ni TGI, que estan disenados para modelos de lenguaje.
- Latencia y throughput: no disponibles en la informacion proporcionada; para un bosque aleatorio de este tamano se espera latencia de milisegundos por prediccion en CPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| credit-card-fraud-detection (este) | RandomForest tabular | no disponible | no aplica | no disponible | Hugging Face (joblib) |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. Cualquier comparacion con XGBoost, LightGBM o redes tabulares requeriria datos que no se han publicado.

## Limitaciones y advertencias

- Recall bajo (0.7436): el modelo dejaria sin detectar aproximadamente el 25,6% de las transacciones fraudulentas, lo que es critico en un dominio donde el coste de un falso negativo suele ser alto.
- Precision de 1.0000 sospechosamente perfecta: con solo 2.000 transacciones y sin documentar el split, es probable que la metrica se haya calculado sobre datos de entrenamiento o un conjunto muy pequeno; no debe tomarse como garantia en produccion.
- Dataset de 2.000 transacciones: tamano muy reducido para un problema de fraude, donde las tasas de positivos suelen ser inferiores al 1%; el modelo puede no generalizar a distribuciones reales.
- Sin informacion sobre el escalador: el ejemplo usa `X_baru_scaled`, pero no se especifica que transformacion se aplico; usar el escalador incorrecto degradara las predicciones.
- Sesgos desconocidos: la model card no documenta la composicion demografica ni geografica del dataset, por lo que no se puede evaluar el sesgo por edad, pais o tipo de tarjeta.
- Licencia no disponible: no se puede confirmar el uso comercial; debe contactarse con el autor antes de cualquier despliegue en produccion.
- Documentacion solo en indonesio y sin model card en castellano ni en ingles.
- Cero descargas y cero likes: no hay evidencia de uso o validacion por parte de la comunidad.
- Relaciones no causales: el propio autor advierte que las correlaciones del dataset no implican causalidad y que las predicciones requieren revision adicional.

## Enlaces

- Hugging Face: https://huggingface.co/devyanggreani8/credit-card-fraud-detection
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion disponible.
