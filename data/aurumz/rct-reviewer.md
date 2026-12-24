# Aurumz/RCT-Reviewer

## Resumen

RCT-Reviewer v4.0 es un paquete de artefactos de aprendizaje automatico clasico, distribuido por el usuario Aurumz, que empaqueta los pesos originales del sistema RobotReviewer para evaluar ensayos clinicos aleatorizados (RCT). No es un modelo generativo ni un transformer: reune clasificadores y extractores entrenados para tres tareas concretas de sintesis de evidencia: evaluacion del riesgo de sesgo (Risk of Bias), extraccion de elementos PICO (poblacion, intervencion, comparador, resultado) y clasificacion de articulos como RCT.

El paquete agrupa pesos en formato `.joblib`, `.npz` y diez ficheros HDF5 (`rct/cnn0.h5` a `rct/cnn9.h5`) que se ejecutan mediante un forward pass en NumPy, por lo que no se requiere TensorFlow en tiempo de inferencia. La clasificacion de RCT emplea un ensemble compuesto por un SVM lineal con pesos dispersos y diez redes convolucionales, con un componente opcional de tipo de publicacion (`ptyp`). El repositorio ocupaba 0,3 GB en su ultima actualizacion.

Su relevancia es practica: facilita el despliegue de RobotReviewer dentro de la aplicacion Streamlit RCT-Reviewer sin depender de los formatos legacy `.pickle`/`.pck`. Las metricas heredadas del sistema original son 71,0 % de exactitud en Risk of Bias, 87 % de precision en texto de soporte y 90 % de recall, atribuidas por el autor directamente a RobotReviewer.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensemble de clasificadores clasicos: SVM lineal (pesos dispersos en `.npz`) y diez CNN (HDF5, forward pass en NumPy) para clasificacion de RCT; clasificadores y vectorizadores serializados en `.joblib` para Risk of Bias y PICO |
| Parametros totales | No disponible (artefactos separados por tarea; no se publica recuento de parametros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el modelo trabaja por documento o seccion, no se especifica limite) |
| Tipos de cuantizacion | No aplica; no hay cuantizacion de pesos, los artefactos se distribuyen en formato nativo Python/NumPy |
| Idiomas soportados | Ingles (`en`) |
| Licencia | GPL-3.0 |
| Formato de pesos | `.joblib` (clasificadores y vectorizadores), `.npz` (matrices dispersas, pesos SVM, embeddings), `.h5` (diez CNN en `rct/cnn0.h5`–`rct/cnn9.h5`) |

## Arquitectura y entrenamiento

El pipeline se divide por tareas dentro del directorio `data`: `bias/` contiene los modelos de Risk of Bias en `.npz` y `.joblib`; `pico/` los extractores PICO en `.npz`; `rct/` los pesos del clasificador de RCT en `.npz` y `.joblib` junto con los diez CNN HDF5; y `vocab/` los vocabularios y embeddings en `.npz`. La clasificacion de RCT combina un SVM lineal con diez redes convolucionales cuyo forward pass se reimplementa en NumPy dentro de `rct_reviewer/ml/cnn_runner.py`, eliminando la dependencia de TensorFlow. El autor indica que probar el SVM aislado fue un experimento de ablacion y no el pipeline desplegado.

Los modelos no se entrenaron en este repositorio: son los artefactos originales de RobotReviewer, convertidos a joblib para su redistribucion. No se detallan en la model card el volumen de tokens, la composicion del conjunto de datos ni procesos de RLHF o DPO, que no aplican a este tipo de clasificadores entrenados con datos etiquetados de revisiones sistematicas y RCT. Las metricas declaradas (71,0 % de exactitud en Risk of Bias, 87 % de precision en texto de soporte y 90 % de recall) son las reportadas por RobotReviewer y se mantienen identicas.

## Capacidades

- Clasificacion de articulos como ensayos clinicos aleatorizados (RCT) mediante el ensemble SVM + CNN, con componente opcional de tipo de publicacion (`ptyp`).
- Evaluacion de riesgo de sesgo (Risk of Bias) por dominio mediante clasificadores serializados en `.joblib`.
- Extraccion conjunta de elementos PICO (poblacion, intervencion, comparador y resultado) a partir de texto clinico en ingles.
- Localizacion de texto de soporte para las decisiones del modelo, con precision declarada del 87 % y recall del 90 %.
- Inferencia puramente en Python con `joblib`, `scikit-learn`, `scipy` y `numpy`, sin frameworks de deep learning obligatorios.
- No dispone de generacion de texto libre, razonamiento conversacional, tool calling, capacidades de agente, vision, audio ni multilingueismo; no existe un modo de razonamiento asociado.

## Casos de uso

- Cribado de referencias en revisiones sistematicas: el ensemble de RCT permite filtrar rapidamente un lote de articulos recuperados en bases bibliograficas y retener solo los ensayos clinicos aleatorizados antes de la lectura completa.
- Extraccion de PICO para tablas de evidencia: los modelos de `pico/` procesan cada articulo seleccionado y estructuran poblacion, intervencion, comparador y resultado, reduciendo la carga manual en sintesis de evidencia.
- Evaluacion de riesgo de sesgo en pipelines de meta-analisis: los clasificadores de `bias/` asignan juicios por dominio sobre el texto del articulo y devuelven el fragmento que respalda cada juicio, lo que facilita la auditoria por parte de revisores humanos.
- Integracion en una aplicacion web de revision asistida: el paquete esta pensado para descargarse mediante `snapshot_download` y ejecutarse dentro de la app Streamlit RCT-Reviewer, sirviendo como backend local sin servicios en la nube.
- Automatizacion en entornos sanitarios con control de datos: al ejecutarse en local con NumPy y joblib, el articulo completo no sale de la infraestructura del hospital o centro de investigacion.
- Docencia y validacion metodologica: la separacion por tareas y la ausencia de dependencia de TensorFlow permiten reproducir la ablacion SVM sola frente al ensemble completo, util para comparar enfoques en cursos de aprendizaje automatico aplicado a medicina.
- Enriquecimiento de repositorios bibliograficos propios: un script batch puede recorrer una coleccion de PDFs ya extraidos a texto y etiquetar sistematicamente cuales son RCT y que elementos PICO contienen.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento declarado por el autor son las metricas heredadas de RobotReviewer: 71,0 % de exactitud en Risk of Bias, 87 % de precision en texto de soporte y 90 % de recall. No se ofrecen comparaciones con otros modelos, resultados de MMLU, HumanEval, GSM8K ni equivalentes.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio completo ocupa 0,3 GB; al ser clasificadores clasicos, la inferencia puede ejecutarse en CPU sin GPU dedicada.
- GPU recomendadas: no es necesario GPU; cualquier CPU moderna es suficiente y el cuello de botella real es la extraccion de texto de los articulos.
- Cabe en GPU consumer: si, y tambien en CPU; la ejecucion en GPU no aporta ventajas significativas con estos modelos.
- Opciones de despliegue: ejecucion directa en Python con la aplicacion Streamlit RCT-Reviewer; los artefactos se descargan con `huggingface_hub.snapshot_download` y se cargan con `joblib.load`, `scipy.sparse.load_npz` y `numpy.load`. No hay soporte de vLLM, llama.cpp, Ollama ni TGI, que son formatos y runtimes para modelos generativos.
- Latencia y throughput estimados: no disponibles. Los tiempos dependen mas del preprocesamiento del articulo que del modelo en si.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| RCT-Reviewer (este paquete) | Ensemble SVM + CNN y clasificadores .joblib/.npz | No disponible | No disponible | 71,0 % exactitud RoB; 87 % precision y 90 % recall en texto de soporte | GPL-3.0 | Hugging Face Aurumz/RCT-Reviewer y GitHub aurumz-rgb/RCT-Reviewer |
| RobotReviewer (original) | Mismo pipeline en formato .pickle/.pck | No disponible | No disponible | Identicas metricas reportadas | Segun repositorio original (no detallado en la card) | GitHub ijmarshall/robotreviewer y Zenodo 6855718 |
| RCT-Reviewer-pickle | Redistribucion legacy en .pickle/.pck | No disponible | No disponible | No disponible | No disponible | Hugging Face Aurumz/RCT-Reviewer-pickle |

Alternativas basadas en LLM generativos para revision sistematica no se comparan en la informacion disponible, por lo que no se puede ofrecer una comparativa con modelos de ese tipo sin inventar datos.

## Limitaciones y advertencias

- Solo admite ingles: cualquier articulo en otro idioma, incluido el castellano, quedara fuera del dominio de entrenamiento.
- La licencia GPL-3.0 es copyleft: integrar los pesos en un producto distribuido obliga a liberar el codigo derivado bajo la misma licencia, lo que limita su uso en software propietario.
- El propio autor advierte de que los pesos son artefactos originales de RobotReviewer; la calidad del sistema depende de un modelo de 2016-2018 y no refleja el estado del arte actual.
- Existe riesgo de falsos positivos y falsos negativos en la clasificacion de RCT y en la asignacion de sesgo; las metricas declaradas (71,0 % de exactitud en RoB) implican un margen de error sustancial que exige revision humana.
- La verificacion de los pesos descargados es critica: los ficheros `.joblib` y `.pickle` pueden ejecutar codigo arbitrario al cargarse; conviene cargar solo desde un origen de confianza y, si es posible, aislar en un entorno controlado.
- No hay soporte documentado para articulos no estructurados o con extraccion de texto deficiente; la precision depende de la calidad del texto de entrada.
- El repositorio no declara versiones minimas de `scikit-learn` ni de `joblib`; incompatibilidades de version pueden impedir la carga de los artefactos.
- No hay garantia de mantenimiento continuo ni de soporte del autor; el ultimo cambio registrado es del 16 de diciembre de 2026 y el numero de descargas es cero en el momento de la consulta.
- La aplicacion no ofrece explicaciones generativas: las salidas son etiquetas y fragmentos de texto, por lo que no se debe presentar como un asistente clinico conversacional.

## Enlaces

- Hugging Face: https://huggingface.co/Aurumz/RCT-Reviewer
- Repositorio legacy: https://huggingface.co/Aurumz/RCT-Reviewer-pickle
- Repositorio GitHub: https://github.com/aurumz-rgb/RCT-Reviewer
- Web de la aplicacion: https://rct-reviewer.github.io
- Zenodo de RCT-Reviewer: https://zenodo.org/records/20618339
- RobotReviewer original: https://github.com/ijmarshall/robotreviewer
- Zenodo de RobotReviewer: https://zenodo.org/records/6855718
- DOI: https://doi.org/10.57967/hf/9149
