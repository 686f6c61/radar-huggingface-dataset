# iaac-maai/day3-group3-mumbai-rental-profiles

## Resumen

`iaac-maai/day3-group3-mumbai-rental-profiles` es un pipeline de clustering K-Means entrenado con scikit-learn que segmenta anuncios de alquiler de vivienda en Mumbai en cinco perfiles fisicos. Lo desarrollan Ahmed Belahcen, Nandini Rathod, Sanjana Kiran y Akanksha Dhumal (Grupo 03, IAAC MaAI 2026-2027, Term 1, asignatura AI Methods I) como parte de una practica de aprendizaje no supervisado, no como un modelo de lenguaje.

El artefacto no es una red neuronal: es un objeto serializado en joblib que encadena imputacion por mediana, transformacion logaritmica del area, estandarizacion y K-Means con k=5 sobre 18.846 anuncios. Los clusters se definen exclusivamente con tres variables fisicas (`Area_num`, `BHK_num`, `Bathrooms_num`); el alquiler, el amueblamiento, la orientacion y el tipo de propiedad se emplean solo a posteriori para interpretar los grupos.

Su relevancia es acotada y de caracter docente: sirve como ejemplo reproducible de un flujo completo de clustering con validacion interna (silhouette, ARI entre semillas y submuestras), y como utilidad auxiliar para asignar perfiles fisicos a anuncios nuevos. No debe confundirse con un modelo generativo ni usarse para predecir precios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline scikit-learn: imputacion por mediana + ln(1 + area) + estandarizacion + K-Means (k=5, n_init=20, random_state=42) |
| Parametros totales | No disponible (modelo no parametrico; 5 centroides en espacio de 3 dimensiones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (no es un modelo de secuencia) |
| Tipos de cuantizacion | No aplica |
| Idiomas soportados | No disponible (entrada numerica, sin procesamiento de lenguaje) |
| Licencia | MIT para el codigo y el modelo; los datos de origen conservan atribucion CC BY 4.0 |
| Formato de pesos | joblib (pickle); metadatos auxiliares en `cluster_names.json` y `evaluation.json` |

## Arquitectura y entrenamiento

El pipeline recibe un DataFrame de pandas con exactamente tres columnas numericas: `Area_num` (area declarada, en pies cuadrados segun la fuente, sin verificar consistencia de unidades), `BHK_num` (numero de dormitorios) y `Bathrooms_num` (numero de banos, admite NaN y se imputa por mediana). El preprocesamiento aplica imputacion por mediana, transforma el area con ln(1 + area), estandariza las tres variables y ajusta K-Means con k=5, n_init=20 y random_state=42. Se conservan los 18.846 anuncios; 15 valores faltantes de banos se imputan a 2 dentro del pipeline ajustado. Los balcones se excluyen porque mas de la mitad de los registros carecen de ese dato.

Para visualizacion se ajusta un PCA sobre el espacio de tres caracteristicas preparadas, cuyos dos primeros ejes retienen el 96,3069915 % de la varianza, y un t-SNE con todas las filas, perplexity=40, init=pca, learning_rate=auto, max_iter=1000, random_state=42, metodo Barnes-Hut y angle=0.5. Ninguna de las dos proyecciones alimenta a K-Means: son solo mapas visuales, y el t-SNE exportado no puede transformar anuncios nuevos. El pipeline se ajusta sobre la instantanea limpia completa, sin objetivo supervisado ni particion train/test. Entorno de ejecucion: Python 3.12.14, scikit-learn 1.9.1, NumPy 2.5.4, pandas 3.1.0, SciPy 1.18.1 y joblib 1.6.0.

## Capacidades

- Asignacion de un anuncio nuevo a uno de los cinco clusters (ID entero de 0 a 4) mediante `model.predict` sobre un DataFrame con las tres columnas requeridas.
- Segmentacion no supervisada de inventario inmobiliario por perfil fisico (area, dormitorios, banos).
- Interpretacion descriptiva de cada cluster con medianas de area, dormitorios, banos y alquiler en INR/mes.
- Exportacion de nombres descriptivos de cluster mediante `cluster_names.json`.
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision, audio, tool calling ni uso como agente.
- No devuelve estimacion de alquiler, probabilidad, etiqueta de amueblamiento ni coordenada t-SNE.
- No procesa lenguaje natural ni dispone de capacidades multilingues.

## Casos de uso

- Segmentacion de carteras de alquiler: dado un conjunto de anuncios con area, dormitorios y banos, el pipeline asigna cada uno a un perfil (por ejemplo, "Two-bedroom profiles" o "Compact, one-bath profiles") para construir informes agregados por segmento con medianas de alquiler.
- Enriquecimiento de catalogos inmobiliarios: integrar `model.predict` en un ETL que etiquete anuncios nuevos con un ID de cluster antes de publicarlos, siempre validando areas y conteos positivos.
- Analisis exploratorio academico: usar el notebook y los artefactos (`evaluation.json`, dendrograma de Ward) como caso de estudio reproducible de clustering con K-Means frente a Ward a k=5.
- Filtrado y control de calidad de datos: detectar anuncios con combinaciones fisicas atipicas (por ejemplo, area muy grande con un solo bano) revisando la distancia a los centroides antes de aceptarlos en un catalogo.
- Estudio comparativo de metodos no supervisados: reutilizar el pipeline como linea base frente a otros algoritmos sobre el mismo espacio de tres caracteristicas, aprovechando los indices de acuerdo ya calculados (ARI entre semillas y submuestras).
- Docencia y formacion: ilustrar el ciclo completo de imputacion, transformacion logaritmica, estandarizacion, ajuste de k mediante silhouette y evaluacion de estabilidad con ARI.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible en el sentido habitual (MMLU, HumanEval, GSM8K). Si se ofrecen metricas internas de clustering:

| Metrica | Valor |
|---|---|
| Silhouette k=5 (muestra fija de 3.000 filas, semilla 42) | 0,5792832075113192 |
| Silhouette k=4 (misma muestra) | 0,5718932442523518 |
| Inercia a k=5 sobre el conjunto completo | 6962,908980584956 |
| Silhouette K-Means k=5 (refit sobre subconjunto de 3.000 filas) | 0,5817217246340777 |
| Silhouette Ward jerarquico k=5 (mismo subconjunto) | 0,573165655223993 |
| ARI K-Means frente a Ward (k=5) | 0,8839211748987167 |
| ARI medio entre 5 semillas (7, 21, 42, 84, 123) | 0,9922043456759448 (SD poblacional 0,004798840195798869) |
| ARI medio en 5 refits con submuestra del 80 % | 0,9910121873666575 (SD 0,0047200014888221535) |
| ARI con ponderacion equitativa de 2.478 tuplas fisicas distintas | 0,8414894188661575 |

El codo se situa entre cuatro y cinco clusters; cinco es una interpretacion de trabajo, no una verdad de referencia verificada. El ARI mide acuerdo entre asignaciones, no exactitud predictiva.

Perfiles resultantes:

| ID | Perfil tipico | Anuncios | Area mediana | Dormitorios / banos medianos | Alquiler mediano INR/mes |
|---|---|---:|---:|---:|---:|
| 0 | Two-bedroom profiles | 8.006 | 1.025 | 2 / 2 | 65.000 |
| 1 | Three-bedroom profiles | 4.870 | 1.575 | 3 / 3 | 130.000 |
| 2 | Compact, one-bath profiles | 2.272 | 565 | 1 / 1 | 31.000 |
| 3 | Large, multi-room profiles | 1.685 | 2.750 | 4 / 4 | 300.000 |
| 4 | Compact, two-bath profiles | 2.013 | 650 | 1 / 2 | 38.000 |

## Requisitos de hardware

- VRAM: no aplica; la inferencia es CPU pura sobre un pipeline de scikit-learn con cinco centroides en tres dimensiones.
- GPU: no requerida ni aprovechable por el pipeline (PCA y t-SNE del notebook pueden ejecutarse en CPU; el t-SNE con 18.846 filas y max_iter=1000 es la parte mas costosa en tiempo de computo).
- Cabe en cualquier equipo consumer, incluidos portatiles basicos; el repositorio ocupa 0,0 GB segun Hugging Face.
- Despliegue: carga directa con `joblib.load` en Python; no hay soporte de vLLM, llama.cpp, Ollama ni TGI porque no es un modelo de lenguaje.
- Latencia y throughput: no disponibles de forma explicita; por la naturaleza del pipeline (tres caracteristicas, cinco centroides) la prediccion es del orden de microsegundos por fila, aunque este dato no figura en la informacion proporcionada.
- Entorno recomendado: Python 3.12.14 con las versiones fijadas en `requirements.txt` (scikit-learn 1.9.1, NumPy 2.5.4, pandas 3.1.0, SciPy 1.18.1, joblib 1.6.0).

## Comparativa con modelos similares

No hay modelos comparables en el sentido de modelos de IA generativa; se compara con alternativas de clustering sobre el mismo espacio de caracteristicas, segun los datos del propio autor:

| Alternativa | k | Silhouette (subconjunto de 3.000 filas) | ARI frente a K-Means k=5 | Licencia / disponibilidad |
|---|---|---|---|---|
| K-Means (este modelo) | 5 | 0,5817217246340777 | 1 (referencia) | MIT, disponible en Hugging Face |
| Ward jerarquico | 5 | 0,573165655223993 | 0,8839211748987167 | No empaquetado como artefacto; solo dendrograma en el notebook |
| K-Means | 4 | 0,5718932442523518 | No disponible | Misma familia de modelo, distinto k |

## Limitaciones y advertencias

- Sesgos: los clusters dependen de la distribucion del snapshot de Mumbai y de perfiles fisicos repetidos; al ponderar por igual las 2.478 tuplas fisicas distintas, el ARI baja a 0,8414894188661575, lo que evidencia sensibilidad a la sobrerrepresentacion de ciertos perfiles.
- Alucinacion: no aplica en sentido generativo, pero el modelo no estima alquileres ni probabilidades; cualquier uso de los IDs como si fueran categorias ordinales o como prediccion de precio es incorrecto.
- Contexto e idioma: no hay procesamiento de lenguaje; la unidad del area (pies cuadrados) procede de la fuente y su consistencia no esta verificada.
- Validacion de entradas: el pipeline asume entradas numericas validas y no aplica las reglas de elegibilidad para usuarios externos; hay que validar areas y conteos positivos antes de predecir.
- Estabilidad de etiquetas: los IDs de cluster no tienen significado ordinal y pueden cambiar tras un reentrenamiento; los nombres deben consultarse en `cluster_names.json`.
- Licencia: MIT para codigo y modelo, con atribucion CC BY 4.0 para los datos de origen; revisar obligaciones de atribucion si se redistribuyen los datos.
- Seguridad de artefactos: la deserializacion con joblib/pickle puede ejecutar codigo; cargar solo artefactos de una revision de confianza y fijar el commit SHA en lugar de `main`. Un checksum detecta cambios de bytes pero no establece autoria.
- Evaluacion: no existe particion train/test ni metrica supervisada; las cifras de silhouette y ARI son comprobaciones internas exploratorias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/iaac-maai/day3-group3-mumbai-rental-profiles
- Dataset asociado: https://huggingface.co/datasets/iaac-maai/2627-t1-aim1-g03-mumbai-rental-profiles
- Repositorio GitHub: https://github.com/iaac-maai/2627-t1-aim1-g03-unsupervised-learning
- URL de descarga citada en la model card: https://huggingface.co/iaac-maai/2627-t1-aim1-g03-mumbai-rental-profile-clustering/resolve/main/ (nota: el identificador de este enlace no coincide con el ID del repositorio del modelo)
