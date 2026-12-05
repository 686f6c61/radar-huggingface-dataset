# iaac-maai/2627-t1-aim1-g03-mumbai-rental-profile-clustering

## Resumen

`2627-t1-aim1-g03-mumbai-rental-profile-clustering` es un pipeline de aprendizaje no supervisado basado en K-Means que segmenta anuncios de alquiler residencial en Mumbai en cinco perfiles fisicos de vivienda. Lo desarrolla el Grupo 03 del programa MaAI (Master in Artificial Intelligence) del IAAC durante el curso 2026-2027, en la asignatura AI Methods I, y se publica como artefacto academico reproducible en Hugging Face con licencia MIT. No es un modelo de lenguaje ni una red neuronal: es un objeto serializado con joblib que contiene un `Pipeline` de scikit-learn con imputacion por mediana, transformacion logaritmica del area, estandarizacion y un estimador K-Means con k=5.

El problema que resuelve es acotado y concreto: dado un inmueble descrito unicamente por su area reportada, numero de dormitorios y numero de banos, asignarle una etiqueta de cluster entera entre 0 y 4 que corresponde a un perfil fisico tipico (dos dormitorios, tres dormitorios, compacto con un bano, amplio multihabitacion, compacto con dos banos). El alquiler, el amueblamiento, la orientacion y el tipo de propiedad no intervienen en la formacion de clusters; se usan solo a posteriori para interpretar los grupos. Es relevante como ejemplo docente de segmentacion geoespacial de vivienda y como artefacto reproducible de analisis exploratorio, no como componente de produccion.

El ajuste se realiza sobre una unica instantanea limpia de 18.846 anuncios, sin objetivo supervisado, sin particion de test y sin metrica de exactitud predictiva. La validacion es puramente interna (silueta, inercia, ARI entre semillas y submuestras). El repositorio pesa 0,0 GB y registra cero descargas y cero likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de scikit-learn: imputacion por mediana, ln(1 + area), estandarizacion y K-Means (k=5, n_init=20, random_state=42) |
| Parametros totales | no disponible (no aplica; modelo no parametrico en el sentido de redes neuronales) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica) |
| Tipos de cuantizacion | no disponible (no aplica; artefacto joblib) |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | MIT (el codigo y el modelo); los datos de origen conservan atribucion CC BY 4.0 |
| Formato de pesos | `model.joblib` (serializacion joblib/pickle) y `cluster_names.json` |

## Arquitectura y entrenamiento

La arquitectura es un `Pipeline` clasico de scikit-learn con tres etapas secuenciales: imputacion por mediana de los valores numericos, transformacion logaritmica `ln(1 + area)` y estandarizacion de las tres caracteristicas (`Area_num`, `BHK_num`, `Bathrooms_num`). Sobre ese espacio preparado se ajusta K-Means con k=5, n_init=20 y random_state=42. Los balcones se excluyen porque mas de la mitad de los registros no los declaran. Se conservan los 18.846 anuncios; los 15 valores faltantes de banos se imputan a 2 dentro del pipeline ajustado. El alquiler, el amueblamiento, la orientacion y el tipo de propiedad no forman parte de las entradas del clustering.

No hay datos de entrenamiento en el sentido de corpus de tokens ni fases de RLHF o DPO. El ajuste se hace sobre la instantanea limpia completa, sin objetivo supervisado y sin particion train/test. Para visualizacion se ajusta un PCA sobre el espacio de tres caracteristicas preparadas cuyos dos primeros ejes retienen el 96,3069915 % de la varianza, y un t-SNE con perplexity=40, init=pca, learning_rate=auto, max_iter=1000, random_state=42, Barnes-Hut y angle=0.5 en dos dimensiones. Ninguno de los dos embeddings forma parte de las entradas de K-Means, y el mapa t-SNE exportado no puede transformar anuncios nuevos. Entorno de ejecucion declarado: Python 3.12.14, scikit-learn 1.9.1, NumPy 2.5.4, pandas 3.1.0, SciPy 1.18.1 y joblib 1.6.0.

## Capacidades

- Asignacion de un ID de cluster entero de 0 a 4 a un DataFrame de pandas con exactamente las columnas numericas `Area_num`, `BHK_num` y `Bathrooms_num`.
- Aceptacion de `NaN` en `Bathrooms_num`, imputado a la mediana (2) dentro del pipeline ajustado.
- Prediccion sobre entradas nuevas mediante `model.predict(...)`, a diferencia del mapa t-SNE exportado.
- Recuperacion del nombre descriptivo del cluster mediante `cluster_names.json` (por ejemplo, el ID 0 corresponde a "Two-bedroom profiles").
- Perfilado descriptivo de cada cluster con area mediana, dormitorios y banos medianos y alquiler mediano en INR/mes, calculado a posteriori.
- Analisis exploratorio interno: silueta sobre muestra fija de 3.000 filas, inercia sobre datos completos, dendrograma de Ward y comparacion K-Means frente a Ward jerarquico.
- No soporta tool calling, function calling, razonamiento multi-paso, agentes, vision, audio ni procesamiento de lenguaje natural.
- No devuelve estimacion de alquiler, probabilidad, etiqueta de amueblamiento ni coordenada t-SNE.

## Casos de uso

- Segmentacion exploratoria de carteras de alquiler: cargar un conjunto de anuncios con area, dormitorios y banos y obtener cinco grupos fisicos para analisis de mercado, usando los perfiles medianos como referencia descriptiva.
- Enriquecimiento de dashboards inmobiliarios: asignar un perfil fisico a cada listado para colorear mapas y tablas por tipologia, sin depender de variables economicas que puedan faltar.
- Estudio academico de clustering: servir como caso reproducible de comparacion entre K-Means y Ward jerarquico con metricas ARI y silueta documentadas, util en docencia de aprendizaje no supervisado.
- Filtrado previo en pipelines de analisis: etiquetar inmuebles por perfil fisico antes de un analisis economico posterior, ya que el modelo no contamina la etiqueta con el alquiler.
- Prototipado de sistemas de recomendacion: usar el ID de cluster como caracteristica categorica de entrada en un modelo posterior de precios o de recomendacion de vivienda.
- Auditoria de calidad de datos: detectar anuncios con combinaciones atipicas de area, dormitorios y banos que caen en clusters poco poblados o con dispersion alta.
- Reproduccion de resultados: ejecutar el pipeline con semillas distintas (7, 21, 42, 84, 123) para verificar la estabilidad de la asignacion con ARI medio de 0,9922.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Silueta k=5 (muestra fija de 3.000 filas, semilla 42) | 0,5792832075113192 |
| Silueta k=4 (misma muestra) | 0,5718932442523518 |
| Inercia sobre datos completos en k=5 | 6962,908980584956 |
| Silueta K-Means k=5 en subconjunto de referencia de 3.000 filas | 0,5817217246340777 |
| Silueta Ward jerarquico k=5 en el mismo subconjunto | 0,573165655223993 |
| ARI K-Means frente a Ward en el subconjunto | 0,8839211748987167 |
| ARI medio entre cinco semillas sobre datos completos | 0,9922043456759448 (SD poblacional 0,004798840195798869) |
| ARI medio en cinco refits con submuestra del 80 % | 0,9910121873666575 (SD 0,0047200014888221535) |
| ARI con ponderacion equitativa de 2.478 tuplas fisicas distintas | 0,8414894188661575 |
| Varianza retenida por las dos primeras componentes PCA | 96,3069915 % |

No hay resultados de MMLU, HumanEval, GSM8K ni de ninguna otra prueba de modelos de lenguaje, porque el artefacto no es un modelo de lenguaje. El codo de la inercia se situa entre cuatro y cinco clusters; cinco es una interpretacion de trabajo, no una verdad de referencia verificada. El ARI mide acuerdo entre asignaciones, no exactitud predictiva.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el artefacto se ejecuta en CPU y el repositorio ocupa 0,0 GB.
- GPU recomendadas: no aplica; no requiere GPU.
- Cabe en cualquier GPU consumer y en cualquier CPU moderna; el cuello de botella es la memoria RAM para cargar el DataFrame de entrada.
- Opciones de despliegue: carga directa con `joblib.load` en Python 3.12 con scikit-learn 1.9.1, NumPy 2.5.4, pandas 3.1.0, SciPy 1.18.1 y joblib 1.6.0; tambien es posible servirlo detras de una API propia (por ejemplo, FastAPI) que reciba un DataFrame y devuelva el ID entero.
- Latencia y throughput estimados: no disponibles; no se publican mediciones. Al tratarse de K-Means con tres caracteristicas y cinco centroides, la inferencia es de orden de microsegundos por fila en CPU, pero no hay cifras oficiales.
- Almacenamiento: minimo; `model.joblib` y `cluster_names.json` son los unicos artefactos necesarios.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (K-Means, k=5) | Clustering tabular no supervisado | no aplica | no aplica | MIT | Hugging Face, repo de 0,0 GB |
| Ward jerarquico (referencia interna del mismo notebook) | Clustering jerarquico aglomerativo | no aplica | no aplica | no disponible | Incluido en el notebook del autor |
| K-Means con k=4 (variante interna evaluada) | Clustering tabular no supervisado | no aplica | no aplica | no disponible | No exportado como artefacto separado |
| GMM sobre las mismas tres caracteristicas | Modelo de mezcla gaussiana | no aplica | no aplica | no disponible | No disponible en el repositorio |

No se dispone de comparaciones con otros artefactos publicos de segmentacion de alquiler en Mumbai en la informacion proporcionada. La unica comparacion cuantitativa documentada es la del propio autor frente a Ward jerarquico, con siluetas de 0,5817 y 0,5732 respectivamente y ARI de 0,8839.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no procesa texto, no responde preguntas y no genera contenido. Cualquier expectativa de ese tipo es erronea.
- No produce estimacion de alquiler, probabilidad, etiqueta de amueblamiento ni coordenada t-SNE; solo un ID entero de 0 a 4.
- Los IDs de cluster no tienen significado ordinal y pueden cambiar tras un reentrenamiento; no deben codificarse como valores numericos ordenados.
- El pipeline asume entradas numericas validas y no aplica las reglas de elegibilidad para llamadores externos; hay que validar areas y conteos positivos antes de predecir.
- La consistencia de la unidad de area esta sin verificar: la fuente declara pies cuadrados, pero no se comprobo.
- Los resultados son sensibles a perfiles fisicos repetidos: con ponderacion equitativa de 2.478 tuplas distintas el ARI cae a 0,8415 frente a las asignaciones de referencia.
- No existe particion de test ni evaluacion supervisada; las metricas son comprobaciones internas exploratorias y no garantizan rendimiento en datos externos.
- El modelo esta ajustado sobre una unica instantanea de Mumbai; no se documenta su validez en otras ciudades ni en otros periodos temporales.
- La deserializacion de joblib/pickle puede ejecutar codigo arbitrario; cargar solo artefactos de una revision de confianza y fijar el SHA del commit en lugar de `main`.
- Una suma de comprobacion detecta bytes alterados pero no establece autoria.
- La licencia del codigo y del modelo es MIT, pero los datos de origen conservan atribucion CC BY 4.0, lo que impone obligaciones de atribucion al redistribuir derivados.
- El mapa t-SNE exportado no puede transformar anuncios nuevos; no debe usarse como paso de inferencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/iaac-maai/2627-t1-aim1-g03-mumbai-rental-profile-clustering
- Dataset asociado: https://huggingface.co/datasets/iaac-maai/2627-t1-aim1-g03-mumbai-rental-profiles
- Repositorio GitHub: https://github.com/iaac-maai/2627-t1-aim1-g03-unsupervised-learning
