# Aliyan77/segmentation-sales-insight-models

## Resumen

`Aliyan77/segmentation-sales-insight-models` es un repositorio de modelos de aprendizaje automatico clasico (no un modelo de lenguaje) publicado en Hugging Face por el usuario Aliyan77. Contiene dos pipelines de segmentacion de clientes entrenados con scikit-learn 1.9.1: un Modelo A basado en k-means y un Modelo B basado en PCA seguido de un Gaussian Mixture Model. Las entradas son tres variables de tipo RFM (recency en dias, frequency en dias de compra y monetary como gasto total).

El entrenamiento se realizo sobre 414 perfiles de cliente (genero, ubicacion y antiguedad) procedentes de datos de ventas de 2019 del Space `stanleytenz/Customer_Segmentation_and_Sales_Insights_for_an_Online_Retail_Store`. El artefacto se distribuye como un unico fichero `models.joblib` que, al cargarse, expone las claves `kmeans_3`, `kmeans_5`, `gmm_3` y `gmm_5` dentro de `["pipelines"]`; las metricas de evaluacion se guardan en `metrics.json`.

Es relevante unicamente como ejemplo reproducible de segmentacion RFM con tecnicas no supervisadas, no como alternativa a modelos generativos. El tamano del repositorio es de 0.0 GB, con 0 descargas y 1 like en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es una red neuronal: k-means y PCA + Gaussian Mixture (scikit-learn 1.9.1) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada tabular de 3 variables RFM) |
| Tipos de cuantizacion | no aplica |
| Idiomas soportados | no disponible (modelo numerico, sin procesamiento de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | joblib (`models.joblib`) |
| Libreria | sklearn |
| Tamano del repositorio | 0.0 GB |

## Arquitectura y entrenamiento

El Modelo A aplica k-means directamente sobre las variables RFM, con variantes para 3 y 5 clusters (`kmeans_3`, `kmeans_5`). El Modelo B encadena una reduccion de dimensionalidad mediante PCA y un Gaussian Mixture Model, tambien en configuraciones de 3 y 5 componentes (`gmm_3`, `gmm_5`). Ambos pipelines se entrenaron con scikit-learn 1.9.1.

El conjunto de entrenamiento consta de 414 perfiles de cliente con atributos de genero, ubicacion y antiguedad, derivados de datos de ventas de 2019 del Space `stanleytenz/Customer_Segmentation_and_Sales_Insights_for_an_Online_Retail_Store`. No se documenta en la informacion disponible el numero de iteraciones, el criterio de seleccion de hiperparametros ni el preprocesado exacto (escalado, imputacion) aplicado antes del clustering. Las metricas de evaluacion se almacenan en `metrics.json`, pero sus valores no se incluyen en la informacion proporcionada.

## Capacidades

- Segmentacion no supervisada de clientes a partir de tres variables RFM (recency, frequency, monetary).
- Generacion de etiquetas de cluster para 3 o 5 grupos mediante k-means.
- Generacion de etiquetas de cluster para 3 o 5 grupos mediante PCA + Gaussian Mixture.
- Asignacion de nuevos perfiles a un cluster existente una vez cargado el pipeline con `joblib.load("models.joblib")["pipelines"]`.
- No soporta generacion de texto, codigo, matematicas, vision, audio, tool calling ni razonamiento multi-paso.
- No dispone de capacidades multilingues ni de modo de razonamiento extendido.

## Casos de uso

- Segmentacion de cartera de clientes en comercio electronico: aplicar `kmeans_5` sobre las variables RFM de la base de clientes para obtener cinco grupos homogeneos y disenar campanas diferenciadas por recencia, frecuencia y gasto.
- Identificacion de clientes de alto valor: usar `gmm_3` para separar el segmento de mayor gasto total (`monetary`) y priorizar acciones de retencion sobre ese grupo.
- Analisis exploratorio de retencion: calcular la distribucion de `recency` por cluster con `kmeans_3` para detectar el grupo con mayor riesgo de abandono.
- Comparativa de tecnicas de clustering: ejecutar simultaneamente k-means y PCA + GMM sobre el mismo conjunto RFM y contrastar las metricas de `metrics.json` para elegir el particionado mas estable.
- Prototipado de un panel de analitica de ventas: integrar los pipelines en un script de Python que lea un CSV de transacciones, calcule RFM y devuelva la etiqueta de cluster por cliente.
- Docencia y reproduccion de experimentos: reutilizar los 414 perfiles y los pipelines como ejemplo minimo de segmentacion no supervisada en un curso de ciencia de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que las puntuaciones se encuentran en `metrics.json`, pero los valores concretos no se han proporcionado.

## Requisitos de hardware

- VRAM: no aplica; se ejecuta en CPU.
- GPU recomendadas: no aplica; scikit-learn no requiere GPU para k-means ni para Gaussian Mixture.
- Cabe en cualquier equipo consumer: el repositorio ocupa 0.0 GB y el conjunto de entrenamiento tiene 414 muestras.
- Opciones de despliegue: carga directa con `joblib.load("models.joblib")["pipelines"]` en Python con scikit-learn 1.9.1; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: no disponibles; con 414 muestras y tres variables, la inferencia es practicamente instantanea en CPU.

## Comparativa con modelos similares

| Modelo | Tecnica | Entradas | Numero de clusters | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Aliyan77/segmentation-sales-insight-models | k-means y PCA + GMM | RFM (3 variables) | 3 y 5 | no disponible | Hugging Face, 0 descargas |
| Segmentacion RFM con k-means (implementacion propia) | k-means | RFM | configurable | segun implementacion | no disponible como artefacto |
| Modelos de clustering de scikit-learn (KMeans, GaussianMixture) | k-means / GMM | vector de caracteristicas arbitrario | configurable | BSD-3-Clause (scikit-learn) | Paquete PyPI |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- El conjunto de entrenamiento es muy reducido (414 perfiles), por lo que los clusters pueden no generalizar a otras bases de clientes.
- Las variables de entrada se limitan a tres (recency, frequency, monetary); no se incorporan genero, ubicacion ni antiguedad en el pipeline, pese a estar presentes en los datos de origen.
- No se documenta el preprocesado (escalado, tratamiento de valores atipicos), lo que dificulta reproducir exactamente el entrenamiento.
- La licencia no esta especificada, por lo que no se puede confirmar el uso comercial.
- La model card advierte explicitamente de cargar ficheros joblib solo desde fuentes de confianza, ya que la deserializacion con joblib puede ejecutar codigo arbitrario.
- No hay informacion sobre sesgos; al tratarse de datos de ventas de 2019 de un unico comercio, los segmentos reflejan ese contexto concreto.
- No es un modelo de lenguaje: no debe evaluarse con criterios de MMLU, HumanEval ni GSM8K.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Aliyan77/segmentation-sales-insight-models
- Space de origen de los datos: https://huggingface.co/spaces/stanleytenz/Customer_Segmentation_and_Sales_Insights_for_an_Online_Retail_Store
- Documentacion de scikit-learn (KMeans): https://scikit-learn.org/stable/modules/generated/sklearn.cluster.KMeans.html
- Documentacion de scikit-learn (GaussianMixture): https://scikit-learn.org/stable/modules/generated/sklearn.mixture.GaussianMixture.html
