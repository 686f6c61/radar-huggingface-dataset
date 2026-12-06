# fawad-archAI/cityscope-urban-planning-classifier

## Resumen

CITYSCOPE AI M05 es un clasificador de texto clasico, no un modelo de lenguaje neuronal, desarrollado por el autor fawad-archAI dentro del proyecto CITYSCOPE AI (Urban Planning Document Intelligence). Resuelve una tarea acotada: asignar parrafos de documentacion urbanistica a una de seis categorias tematicas (uso del suelo y zonificacion, controles de desarrollo, transporte y movilidad, infraestructura y servicios, medio ambiente y espacio abierto, y gobernanza e implementacion). El artefacto publicado es un `Pipeline` de scikit-learn que encadena un `TfidfVectorizer` con un clasificador `LinearSVC`, de modo que acepta cadenas de texto en crudo.

Su relevancia es metodologica mas que de rendimiento: se presenta explicitamente como una linea base de aprendizaje automatico tradicional (baseline) frente a enfoques neuronales, y documenta con transparencia un pipeline de supervision debil. Las etiquetas de entrenamiento se generaron con reglas de palabras clave, no con anotacion humana individual, y el propio autor advierte que las metricas miden concordancia con esas etiquetas debiles, no precision semantica validada de forma independiente.

El modelo se entreno sobre 1.746 parrafos de un solo tema extraidos de un corpus de 4.010 parrafos procedentes de cuatro documentos fuente. No dispone de ventana de contexto en el sentido de los transformers: procesa cada parrafo de forma independiente mediante representacion TF-IDF dispersa. El repositorio tiene un tamano practicamente nulo (0,0 GB) y no registra descargas ni interacciones en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline scikit-learn: TfidfVectorizer + LinearSVC (clasificador lineal SVM) |
| Parametros totales | no disponible (no es un modelo neuronal; los pesos son coeficientes del SVM y el vocabulario TF-IDF) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; clasifica un parrafo por invocacion, sin ventana contextual |
| Tipos de cuantizacion | no aplica; el artefacto se distribuye como joblib sin cuantizacion |
| Idiomas soportados | no disponible (la model card no declara idiomas; el ejemplo de inferencia esta en ingles) |
| Licencia | other (la model card indica que no se suministra fichero LICENSE y que debe confirmarse la licencia de datos y modelo) |
| Formato de pesos | joblib (`cityscope_m05_final_tfidf_classifier.joblib`) |

## Arquitectura y entrenamiento

La arquitectura es un clasificador lineal sobre representacion de bolsa de palabras con ponderacion TF-IDF. El `TfidfVectorizer` y el `LinearSVC` estan empaquetados en un unico `Pipeline`, por lo que la vectorizacion se aplica automaticamente al llamar a `predict()` con texto en crudo. No hay capas neuronales, atencion ni embeddings contextuales; la capacidad de generalizacion depende de la coincidencia de terminos y de los pesos lineales aprendidos por clase. Se compararon tres clasificadores y se selecciono LinearSVC frente a regresion logistica y MultinomialNB.

El entrenamiento uso 1.746 parrafos de tema unico seleccionados de un corpus de 4.010 parrafos repartidos en cuatro documentos fuente. Las etiquetas se asignaron mediante reglas explicitas de palabras clave en un pipeline de supervision debil y no fueron verificadas individualmente por humanos. Se excluyeron los registros marcados como contexto insuficiente, multitema o pendientes de revision. No se menciona uso de RLHF, DPO ni ajuste fino adicional. La evaluacion se realizo con validacion cruzada dejando fuera un documento fuente completo (Leave-One-Source-Document-Out), lo que da una estimacion de generalizacion entre documentos pero sobre solo cuatro fuentes.

## Capacidades

- Clasificacion de parrafos de planificacion urbana en seis categorias: LAND_USE_ZONING, DEVELOPMENT_CONTROLS, TRANSPORT_MOBILITY, INFRASTRUCTURE_SERVICES, ENVIRONMENT_OPEN_SPACE y GOVERNANCE_IMPLEMENTATION.
- Acepta texto en crudo directamente gracias a la vectorizacion integrada en el pipeline.
- Aprendizaje supervisado debil a partir de reglas de palabras clave, reproducible mediante los registros de procedencia incluidos en `reports/`.
- Inferencia ligera y de baja latencia, adecuada para procesamiento por lotes de grandes volumenes de parrafos.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento agentico.
- No dispone de modo de razonamiento (thinking) ni de capacidades de vision o audio.
- Capacidades multilingues no declaradas ni evaluadas.

## Casos de uso

- Triaje inicial de expedientes urbanisticos: clasificar automaticamente miles de parrafos de planes y normativas por tema para que los revisores humanos prioricen la lectura de las secciones relevantes, aprovechando el bajo coste computacional del pipeline lineal.
- Enrutamiento documental en gestores de expedientes: etiquetar secciones de un plan general o parcial para dirigirlas al departamento correspondiente (movilidad, medio ambiente, gobernanza), usando la salida como primera capa de organizacion sujeta a revision.
- Construccion de indices de busqueda tematica: generar metadatos de categoria por parrafo para mejorar la recuperacion en un buscador interno de documentacion urbanistica.
- Etiquetado asistido para anotacion humana: preetiquetar parrafos con el clasificador y presentarlos a anotadores que corrijan y validen, reduciendo el esfuerzo inicial de anotacion.
- Investigacion academica sobre supervision debil: servir como linea base reproducible para comparar tecnicas de etiquetado por reglas frente a anotacion humana o modelos neuronales en el dominio del urbanismo.
- Filtrado y control de calidad de corpus: detectar parrafos multitema o de contexto insuficiente durante la curaduria de un corpus normativo, apoyandose en las categorias y en los registros de revision del proyecto.
- Analisis exploratorio de distribucion tematica: cuantificar que proporcion de un documento trata de transporte, infraestructura o medio ambiente para estudios comparativos entre jurisdicciones.

## Benchmarks y rendimiento

Resultados de validacion cruzada Leave-One-Source-Document-Out publicados en la model card:

| Modelo | Accuracy | Macro F1 | Weighted F1 |
|---|---:|---:|---:|
| LinearSVC (seleccionado) | 0,7795 | 0,6903 | 0,7682 |
| Regresion logistica | 0,7658 | 0,6860 | 0,7572 |
| MultinomialNB | 0,4118 | 0,2001 | 0,3089 |

Estas cifras miden concordancia con etiquetas debiles generadas por reglas, no rendimiento frente a anotacion humana independiente. El corpus contiene solo cuatro documentos fuente, por lo que la generalizacion a otras jurisdicciones, autoridades, tipos de documento y estilos de redaccion es incierta.

## Requisitos de hardware

- VRAM estimada: no aplica; el modelo se ejecuta en CPU y no requiere GPU.
- GPU recomendadas: ninguna; no se beneficia de aceleracion por GPU.
- Cabe en cualquier equipo consumer: el repositorio ocupa 0,0 GB y el artefacto joblib es de tamano reducido.
- Opciones de despliegue: carga directa con `joblib.load()` en Python con una version compatible de scikit-learn; integrable en servicios web o pipelines de procesamiento por lotes.
- Latencia y throughput: no se publican mediciones; por la naturaleza del modelo (TF-IDF disperso y SVM lineal) se espera inferencia de orden de milisegundos por parrafo en CPU, aunque no hay cifras oficiales.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| CITYSCOPE M05 LinearSVC | TF-IDF + SVM lineal | no disponible | no aplica | Accuracy 0,7795; Macro F1 0,6903 (etiquetas debiles) | other | Hugging Face |
| CITYSCOPE M05 regresion logistica | TF-IDF + regresion logistica | no disponible | no aplica | Accuracy 0,7658; Macro F1 0,6860 | no disponible | Solo como comparacion interna en la model card |
| CITYSCOPE M05 MultinomialNB | TF-IDF + Naive Bayes | no disponible | no aplica | Accuracy 0,4118; Macro F1 0,2001 | no disponible | Solo como comparacion interna en la model card |

No se dispone de comparacion con clasificadores neuronales de texto ni con otros modelos de clasificacion urbanistica en la informacion proporcionada.

## Limitaciones y advertencias

- Las etiquetas son de supervision debil generadas por reglas de palabras clave y no constituyen verdad de referencia humana independiente; el modelo aprende a reproducir esas reglas.
- El corpus procede de solo cuatro documentos fuente, por lo que la generalizacion a otras jurisdicciones y estilos es incierta.
- La distribucion de clases esta desequilibrada, lo que puede sesgar las predicciones hacia las categorias mas frecuentes.
- El modelo no determina si una disposicion es legalmente vigente, exigible o aplicable.
- Riesgo de alucinacion no aplica en sentido generativo, pero si de clasificacion erronea fuera de la distribucion de entrenamiento.
- No se declaran idiomas soportados; el ejemplo de uso esta en ingles y el rendimiento en castellano es desconocido.
- La licencia figura como "other" y la model card indica que no se suministra fichero LICENSE; debe confirmarse la licencia de datos y modelo antes de cualquier uso comercial o redistribucion.
- Solo deben cargarse artefactos joblib o pickle de fuentes de confianza por el riesgo de ejecucion de codigo.
- Las predicciones deben revisarse por una persona con conocimiento del dominio y vincularse a la evidencia del documento original; no deben usarse solas para decisiones de permisos, cumplimiento, legales, de seguridad o de inversion.

## Enlaces

- Hugging Face: https://huggingface.co/fawad-archAI/cityscope-urban-planning-classifier
- Repositorio de evaluacion y procedencia: carpeta `reports/` dentro del repositorio del modelo
- Fichero de pesos: `cityscope_m05_final_tfidf_classifier.joblib` en el repositorio del modelo
- No se han encontrado papers, blogs, repositorios de codigo ni demos adicionales en la informacion disponible.
