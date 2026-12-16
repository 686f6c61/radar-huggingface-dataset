# iaac-maai/day3-team5-melbourne-housing-clustering

## Resumen

`iaac-maai/day3-team5-melbourne-housing-clustering` es un artefacto de aprendizaje automatico no supervisado publicado en Hugging Face por el usuario `iaac-maai`. No es un modelo de lenguaje ni una red neuronal: se trata de un pipeline de clustering K-Means serializado con `joblib` y entrenado con `scikit-learn` sobre 12.078 registros historicos depurados del Melbourne Housing Market de Anthony Pino. El modelo agrupa viviendas en cuatro clusters segun atributos fisicos del inmueble (habitaciones, banos, plazas de garaje, superficie del terreno, antiguedad y distancia al CBD) y el tipo de vivienda.

El objetivo es descriptivo y docente: sirve para explorar perfiles de propiedad en datos historicos de Melbourne (2016-2018) y visualizar patrones, no para valorar inmuebles ni tomar decisiones financieras. El precio queda explicitamente excluido del pipeline de clustering y solo se usa a posteriori para perfilar los grupos. El repositorio ocupa 0,0 GB y no registra descargas ni likes en el momento de la consulta.

Su relevancia es limitada fuera del ambito academico: es un ejemplo reproducible de pipeline completo (imputacion, escalado, one-hot, PCA al 95 % de varianza y K-Means con `k=4`) mas que una herramienta lista para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | K-Means (scikit-learn) sobre representacion PCA; no es una red neuronal |
| Parametros totales | no disponible (no aplica; modelo no parametrico basado en centroides) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica) |
| Tipos de cuantizacion | no disponible (no aplica; artefacto `joblib`) |
| Idiomas soportados | en (etiqueta declarada; el modelo no procesa texto) |
| Licencia | cc-by-nc-sa-4.0 |
| Formato de pesos | joblib (`melbourne_clustering.joblib`) |

## Arquitectura y entrenamiento

El pipeline combina preprocesamiento clasico de `scikit-learn` con un K-Means configurado con `k=4`, `n_init=20` y `random_state=42`. Las variables numericas (`Rooms`, `Bedroom2`, `Bathroom`, `Car`, `Landsize`, `HouseAge`, `Distance`) se imputan por mediana y se estandarizan; la variable categorica `Type` (`h` casa, `u` unidad, `t` townhouse) se codifica en one-hot ignorando categorias desconocidas. Sobre ese espacio se aplica PCA reteniendo al menos el 95 % de la varianza y el clustering opera sobre la representacion reducida. El precio no entra en ninguna etapa de preprocesamiento ni de agrupamiento.

El entrenamiento se realizo sobre 12.078 registros historicos limpios derivados del Melbourne Housing Market de Anthony Pino, con versiones fijadas de `scikit-learn 1.4.2`, `pandas 2.2.2`, `NumPy 1.26.4` y `joblib 1.4.2`. No hay fase supervisada, RLHF ni ajuste fino: es un ajuste no supervisado puro sobre datos tabulares.

## Capacidades

- Asignacion de un identificador de cluster entero (0-3) a un registro de vivienda con los ocho campos de entrada definidos.
- Perfilado descriptivo de grupos: los clusters liberados corresponden a casas antiguas espaciosas en anillo exterior (4.014 registros), casas antiguas espaciosas en anillo interior (2.143), casas nuevas espaciosas en anillo exterior (3.203) y unidades compactas nuevas en anillo interior (2.718).
- Tratamiento de valores ausentes en variables numericas mediante imputacion por mediana.
- Codificacion one-hot de la variable `Type` con tolerancia a categorias no vistas.
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision, audio, tool calling, agentes ni capacidades multilingues: no es un modelo de lenguaje.

## Casos de uso

- Analisis exploratorio en aula: usar el pipeline como ejemplo reproducible de un flujo completo de clustering tabular con imputacion, escalado, PCA y K-Means, comparando resultados con Ward o con distintos valores de `k`.
- Segmentacion descriptiva de un conjunto historico de viviendas: asignar cada registro a uno de los cuatro perfiles para visualizar la distribucion de tipos de inmueble en Melbourne entre 2016 y 2018.
- Visualizacion cartografica: cruzar las etiquetas de cluster con latitud y longitud del dataset original para mapear la distribucion espacial de los perfiles identificados.
- Comparacion de tecnicas de agrupamiento: emplear el artefacto como referencia frente a Ward (silhouette 0,17, ARI 0,43 frente a K-Means en una muestra de 4.000 filas) en ejercicios de validacion.
- Estudio de estabilidad de clusters: reproducir el analisis de submuestras del 80 % (ARI 0,97-0,98 frente a las etiquetas completas) para discutir repetibilidad frente a optimalidad de `k`.
- Docencia sobre fugas de datos: ilustrar por que el precio debe excluirse del pipeline y usarse solo en el perfilado posterior, evitando que una variable objetivo contamine el agrupamiento.
- Prototipado de pipelines tabulares: reutilizar la estructura de preprocesamiento (mediana, estandarizacion, one-hot, PCA al 95 %) como plantilla para otros conjuntos de datos con esquema similar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card reporta unicamente metricas internas de calidad del agrupamiento: silhouette de 0,22 con `k=4` (0,26 con `k=2`), ausencia de codo claro en la curva de inercia, silhouette de 0,17 para Ward con ARI de 0,43 frente a K-Means sobre una muestra de 4.000 filas, y ARI de 0,97-0,98 en cinco submuestras del 80 % frente a las etiquetas del modelo completo.

## Requisitos de hardware

- VRAM: no aplica; el artefacto es un modelo tabular de `scikit-learn` serializado con `joblib` que ocupa 0,0 GB en el repositorio.
- GPU: no requiere GPU; la inferencia se ejecuta en CPU.
- Cabe en cualquier equipo consumer, incluidos portatiles sin GPU dedicada.
- Despliegue: carga directa con `joblib.load` tras descargar el fichero con `huggingface_hub.hf_hub_download`; dependencias declaradas `huggingface_hub`, `joblib`, `pandas` y `scikit-learn==1.4.2`. No aplica despliegue con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada; para un modelo K-Means de cuatro centroides sobre ocho variables cabe esperar latencias de microsegundos por registro en CPU, aunque no se ha medido ni publicado.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `iaac-maai/day3-team5-melbourne-housing-clustering` | K-Means sobre PCA (scikit-learn) | no aplica | no aplica | silhouette 0,22 con k=4 | cc-by-nc-sa-4.0 | Hugging Face, 0 descargas |
| Ward (referencia interna de la model card) | Clustering jerarquico aglomerativo | no aplica | no aplica | silhouette 0,17; ARI 0,43 frente a K-Means | no disponible | Solo como comparacion en la model card |
| K-Means con k=2 (referencia interna) | K-Means | no aplica | no aplica | silhouette 0,26 | no disponible | Solo como comparacion en la model card |

No se identifican en la informacion proporcionada otros artefactos publicados comparables de la misma categoria (clustering tabular del Melbourne Housing Market).

## Limitaciones y advertencias

- La muestra de entrenamiento es historica y procede de resultados scrapeados de Domain.com.au entre 2016 y 2018; no es un censo de viviendas ni de transacciones y no refleja condiciones actuales del mercado.
- El proceso de limpieza excluye registros con precio de venta o ano de construccion ausentes y omite `BuildingArea` por su alta incompletitud, lo que puede sesgar la muestra retenida.
- La imputacion por mediana hace que los registros con valores desconocidos parezcan mas tipicos y puede ocultar variacion real.
- La estandarizacion y el PCA alteran las distancias que ve K-Means; los clusters no equivalen a grupos naturales demostrados.
- Con `k=4` el silhouette es bajo (0,22) y la curva de inercia no muestra codo claro; los cuatro grupos son un corte descriptivo de un continuo, no cuatro clases probadas.
- La pertenencia a un cluster no mide calidad, asequibilidad, seguridad ni deseabilidad de una vivienda.
- Uso fuera de alcance: valoracion de inmuebles, decisiones hipotecarias o de credito, recomendaciones de inversion, estimaciones de mercado actuales, tasaciones automatizadas o decisiones sobre hogares individuales.
- La licencia `cc-by-nc-sa-4.0` prohibe el uso comercial y obliga a compartir bajo la misma licencia las obras derivadas.
- Los identificadores de cluster son arbitrarios y pueden cambiar si el modelo se reajusta; los nombres publicados solo aplican al artefacto liberado.
- El modelo predice una asignacion de cluster, no un precio.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/iaac-maai/day3-team5-melbourne-housing-clustering)
- [Dataset complementario en Hugging Face](https://huggingface.co/datasets/iaac-maai/day3-team5-melbourne-housing-clustering)
- [Repositorio GitHub del curso](https://github.com/iaac-maai/5-day3-assignment)
- [Notebook de clustering](https://github.com/iaac-maai/5-day3-assignment/blob/main/notebook/unsupervised_learning.ipynb)
- [Dataset original en Kaggle (Anthony Pino, Melbourne Housing Market)](https://www.kaggle.com/datasets/anthony)
