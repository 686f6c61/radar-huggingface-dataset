# ImVanderr/Customer-Classification

## Resumen

Customer-Classification es un modelo de clasificacion tabular multiklase publicado por el usuario ImVanderr en Hugging Face. No es un modelo de lenguaje ni una red neuronal profunda: se trata de un artefacto de scikit-learn serializado con joblib que predice la categoria de servicio de un cliente (A, B, C o D) a partir de su perfil demografico y de datos personales basicos. El modelo se desarrollo como proyecto de la asignatura Business Data Science (MN1135) del grado en Management de la Universitas Universal.

El modelo trabaja sobre el dataset publico Customer Segmentation (Telecust1), disponible en Kaggle, compuesto por 1.000 filas y 11 variables de entrada que, tras aplicar one-hot encoding, se transforman en 15 columnas. Las variables cubren aspectos como antiguedad como cliente (tenure), edad, ingresos, antiguedad laboral, region, estado civil, nivel educativo, situacion de jubilacion, genero, direccion y tiempo de residencia.

La relevancia de este modelo es limitada y de ambito academico. Su rendimiento en el conjunto de prueba es bajo (accuracy de 0,37 y macro F1 de 0,3635 sobre cuatro clases), y el propio autor reconoce que apenas supera el azar (0,25 con cuatro clases equiprobables). Resulta util como ejemplo docente de pipeline de clasificacion tabular, pero no es adecuado para uso en produccion sin un rediseno sustancial del enfoque y de las variables de entrada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo clasico de machine learning sobre scikit-learn (serializado con joblib); algoritmo concreto no especificado en la model card |
| Parametros totales | No aplica (modelo no neuronal); no disponible el numero de arboles o coeficientes |
| Parametros activos | No aplica |
| Longitud de contexto | No aplica (entrada tabular fija de 15 columnas tras one-hot encoding) |
| Tipos de cuantizacion | No disponible (no procede; artefacto joblib) |
| Idiomas soportados | No disponible (no procesa texto; etiquetas de clase en la model card en indonesio e ingles) |
| Licencia | MIT |
| Formato de pesos | joblib (model_customer.joblib, scaler.joblib, feature_names.joblib) |

## Arquitectura y entrenamiento

El modelo es un clasificador tabular multiklase construido con scikit-learn y persistido mediante joblib. La model card no especifica el algoritmo concreto (regresion logistica, random forest, gradient boosting, etc.), por lo que este dato debe considerarse no disponible. El pipeline incluye un escalador (scaler.joblib) aplicado a las cuatro variables numericas continuas (tenure, age, income, employ) y un paso de one-hot encoding que expande las variables categoricas hasta un total de 15 columnas de entrada.

El entrenamiento se realizo sobre el dataset Telecust1 (1.000 filas, 11 variables de entrada, variable objetivo custcat con cuatro clases). La evaluacion se llevo a cabo sobre un 20% de datos reservados (200 filas) con estratificacion por clase. No se documentan tecnicas de regularizacion, busqueda de hiperparametros, validacion cruzada ni metodos de balanceo de clases. El autor senala una correlacion de 0,670 entre age y employ, lo que indica multicolinealidad relevante entre dos de las variables numericas.

## Capacidades

- Clasificacion tabular multiklase en cuatro categorias (A, B, C, D) a partir de 11 variables de perfil de cliente.
- Prediccion de probabilidades por clase mediante predict_proba.
- Preprocesado integrado: escalado de variables numericas y one-hot encoding de categoricas.
- Entrada exclusivamente tabular: no procesa texto, imagenes ni audio.
- Sin soporte de tool calling, function calling ni razonamiento multi-paso.
- Sin capacidades multilingues (no hay componente de lenguaje natural).
- Sin modo de razonamiento, vision ni audio.

## Casos de uso

- Docencia de pipelines de clasificacion tabular: sirve como ejemplo completo de flujo con escalado, one-hot encoding, entrenamiento, evaluacion estratificada y serializacion con joblib en asignaturas de ciencia de datos.
- Prototipado rapido de segmentacion de clientes en entornos controlados: permite demostrar de extremo a extremo como cargar un modelo desde Hugging Face y generar predicciones sobre un DataFrame, siempre que se acepte su baja precision.
- Reproduccion de experimentos academicos: util para comparar el rendimiento de un clasificador base frente a alternativas mas complejas sobre el mismo dataset Telecust1.
- Benchmark interno de referencia: puede emplearse como linea base (baseline) de baja complejidad contra la que medir mejoras en nuevas versiones del pipeline.
- Ejemplo de publicacion de artefactos en Hugging Face: ilustra el patron de subir modelo, scaler y lista de features como archivos separados y documentar su uso en la model card.
- Formacion en analisis de limitaciones: el caso permite discutir por que un accuracy del 37% con cuatro clases es insuficiente y como la ausencia de variables de comportamiento limita la capacidad predictiva.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre el 20% de datos de prueba (200 filas), con metricas macro-promediadas:

| Metrica (macro) | Valor |
|---|---|
| Accuracy | 0,37 |
| F1-score | 0,3635 |
| Recall | 0,3649 |
| Precision | 0,371 |
| ROC-AUC | 0,6746 |

No se han publicado comparaciones con otros modelos sobre el mismo dataset en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplica; el modelo es un artefacto de scikit-learn que se ejecuta en CPU.
- GPU: no necesaria; cualquier CPU moderna es suficiente para inferencia sobre lotes de cientos o miles de filas.
- Cabe en cualquier equipo consumer, incluidos portatiles de gama baja, al tratarse de un modelo tabular de muy pequeno tamano.
- Despliegue: carga directa con joblib en Python, exposicion mediante FastAPI, Flask o Streamlit, o integracion en notebooks. No es compatible con vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos de lenguaje.
- Latencia y throughput: no disponibles de forma oficial; por la naturaleza del modelo se espera inferencia en milisegundos por lote en CPU, aunque no se aportan mediciones.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye comparaciones con otros modelos de clasificacion tabular sobre el dataset Telecust1 ni referencias a alternativas equivalentes.

## Limitaciones y advertencias

- Precision baja: accuracy de 0,37 frente a un azar de 0,25 en cuatro clases; el margen sobre la linea base es muy estrecho.
- Ausencia de variables de comportamiento: el modelo solo usa datos demograficos estaticos, sin informacion de gasto, uso o transacciones, lo que limita su capacidad predictiva.
- Multicolinealidad: correlacion de 0,670 entre age y employ, que puede distorsionar los coeficientes en modelos lineales.
- Solapamiento entre clases: el propio autor indica que los perfiles demograficos se solapan, lo que impide una separacion nitida.
- Sesgos potenciales: al entrenar con datos demograficos (genero, edad, region, estado civil, nivel educativo), el modelo puede reproducir sesgos presentes en el dataset original; no se documenta ninguna auditoria de equidad.
- Riesgo de uso indebido: no debe emplearse para decisiones reales sobre clientes (credito, atencion, segmentacion comercial) sin validacion adicional y datos mas ricos.
- Ambito de aplicacion restringido: el modelo esta entrenado sobre un dataset concreto de 1.000 filas; su generalizacion a otras poblaciones o empresas no esta demostrada.
- Licencia MIT: permite uso comercial y modificacion con atribucion, pero la licencia no garantiza idoneidad tecnica ni exime de responsabilidad por malos resultados.
- Idiomas: no procede, ya que no procesa texto; las etiquetas y la documentacion estan en indonesio e ingles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ImVanderr/Customer-Classification
- Dataset original en Kaggle: https://www.kaggle.com/datasets/prathamtripathi/customersegmentation
- Documentacion de scikit-learn: https://scikit-learn.org
- Documentacion de joblib: https://joblib.readthedocs.io
- Documentacion de huggingface_hub: https://huggingface.co/docs/huggingface_hub
