# Aurumz/RCT-Reviewer

## Resumen

RCT-Reviewer es un conjunto de artefactos de aprendizaje automatico (no un modelo de lenguaje generativo) empaquetados en el repositorio de Hugging Face `Aurumz/RCT-Reviewer`. Su proposito es alimentar la aplicacion RCT-Reviewer, una herramienta de revision sistematica que evalua el riesgo de sesgo (Risk of Bias) de ensayos clinicos aleatorizados (RCT), extrae componentes PICO (Poblacion, Intervencion, Comparacion, Resultado) y clasifica articulos como RCT. Los artefactos proceden de RobotReviewer, un sistema academico de mineria de evidencia biomedica, y se han convertido a formatos nativos de Python (`.joblib` y `.npz`) para simplificar su despliegue en una aplicacion Streamlit.

El repositorio tiene un tamano aproximado de 0,3 GB y contiene clasificadores y matrices dispersas (tipicamente pesos de SVM lineal y vectores TF-IDF) organizados por tarea en los directorios `bias`, `pico`, `rct` y `vocab`. No se trata de una red neuronal profunda ni de un transformer: la model card indica explicitamente que los ficheros `.pickle`, `.pck` y TensorFlow/CNN heredados no estan incluidos y se alojan en un repositorio aparte (`Aurumz/RCT-Reviewer-pickle`).

Su relevancia radica en que ofrece una via reproducible y ligera para integrar evaluacion automatizada de sesgo y extraccion PICO en flujos de revision sistematica, con licencia GPL-3.0 y soporte exclusivo para ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (clasificadores y matrices dispersas; la model card menciona SVM lineal y TF-IDF como ejemplos de los `.npz`) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje con ventana de contexto) |
| Tipos de cuantizacion | No aplica (artefactos `.joblib` y `.npz`, no pesos de red neuronal) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | GPL-3.0 |
| Formato de pesos | `.joblib` (modelos serializados) y `.npz` (matrices NumPy/dispersas) |
| Tamano del repositorio | 0,3 GB |
| Tareas declaradas | `text-classification`, `token-classification` |
| Pipeline de Hugging Face | No disponible |
| Descargas / likes | 0 descargas, 1 like |
| DOI | 10.57967/hf/9149 |

## Arquitectura y entrenamiento

La model card no describe una arquitectura de red neuronal concreta. Indica que el repositorio contiene artefactos convertidos a `joblib` procedentes de RobotReviewer, y que los ficheros `.npz` contienen tipicamente matrices dispersas usadas para pesos de SVM lineal o vectores TF-IDF. Los artefactos se organizan por tarea: `data/bias/` para modelos de riesgo de sesgo, `data/pico/` para extraccion PICO, `data/rct/` para pesos de clasificacion de RCT y `data/vocab/` para vocabulario y embeddings.

No se proporcionan datos sobre el corpus de entrenamiento, el numero de tokens, la composicion del dataset ni si se aplicaron tecnicas de ajuste como RLHF o DPO. Tampoco se documentan innovaciones tecnicas como decodificacion especulativa o atencion lineal. La unica informacion de procedencia es que los modelos se desarrollaron originalmente en RobotReviewer y se redistribuyen para facilitar el despliegue en la aplicacion RCT-Reviewer.

## Capacidades

- Evaluacion de riesgo de sesgo (Risk of Bias) en ensayos clinicos aleatorizados mediante clasificadores serializados en `.joblib` y `.npz`.
- Extraccion de componentes PICO (Poblacion, Intervencion, Comparacion, Resultado) a partir de texto de articulos cientificos.
- Clasificacion de documentos para determinar si corresponden a un RCT.
- Procesamiento de texto en ingles exclusivamente.
- Carga directa en Python mediante `joblib`, `scipy.sparse.load_npz` y `numpy.load`.
- Descarga automatizada del repositorio mediante `huggingface_hub.snapshot_download` o `hf_hub_download`.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, modo thinking, vision ni audio.

## Casos de uso

- Revision sistematica asistida: el clasificador de RCT permite filtrar automaticamente articulos recuperados de bases como PubMed o Embase, descartando estudios no aleatorizados antes de la criba manual y reduciendo el volumen de lectura.
- Evaluacion preliminar de riesgo de sesgo: los modelos de `data/bias/` generan una primera valoracion de dominios de sesgo que el revisor humano puede confirmar o corregir, acelerando la fase de evaluacion critica.
- Extraccion PICO estructurada: los modelos de `data/pico/` identifican poblacion, intervencion, comparador y resultado en el texto del articulo, alimentando tablas de evidencia y facilitando la comparabilidad entre estudios.
- Construccion de tablas de evidencia: al combinar clasificacion RCT, extraccion PICO y evaluacion de sesgo, el flujo puede poblar automaticamente tablas resumen para revisiones sistematicas o metanalisis.
- Integracion en aplicaciones Streamlit: la model card documenta explicitamente el uso en la aplicacion RCT-Reviewer, por lo que es adecuado para prototipos de herramientas de investigacion desplegadas en entornos Python.
- Reproducibilidad de investigacion: al estar los artefactos versionados en Hugging Face con DOI, se pueden citar y reproducir resultados de evaluacion en estudios metodologicos sobre automatizacion de revisiones sistematicas.
- Formacion y docencia: el repositorio sirve como ejemplo practico de integracion de clasificadores ligeros (SVM, TF-IDF) en pipelines de procesamiento de literatura biomedica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al tratarse de clasificadores ligeros y matrices dispersas, la inferencia se ejecuta en CPU y no requiere GPU.
- GPU recomendadas: no aplica; el repositorio no contiene pesos de red neuronal profunda.
- Cabe en cualquier equipo consumer: si, dado que el repositorio completo ocupa 0,3 GB y los modelos se cargan en memoria RAM con `joblib` y `scipy`.
- Opciones de despliegue: carga directa en Python con `joblib`, `scipy` y `numpy`; descarga mediante `huggingface_hub`; integracion en la aplicacion Streamlit RCT-Reviewer. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que no son modelos de lenguaje.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo / sistema | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RCT-Reviewer (Aurumz/RCT-Reviewer) | Clasificadores y matrices dispersas (joblib, npz) | No disponible | No aplica | GPL-3.0 | Hugging Face |
| RobotReviewer (original) | Sistema de mineria de evidencia biomedica | No disponible | No aplica | No disponible en la informacion proporcionada | GitHub y Zenodo |
| RCT-Reviewer-pickle (Aurumz) | Artefactos legacy (.pickle, .pck, TensorFlow/CNN) | No disponible | No aplica | No disponible en la informacion proporcionada | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles; no se documenta cobertura multilingue.
- No es un modelo de lenguaje generativo: no produce texto libre ni razonamiento, solo clasificaciones y extracciones basadas en los artefactos incluidos.
- Los artefactos proceden de RobotReviewer y se redistribuyen; cualquier limitacion o sesgo del sistema original se hereda sin que la model card los documente.
- No se proporcionan metricas de evaluacion (precision, recall, F1) ni datos de validacion, por lo que el rendimiento real en produccion es desconocido.
- La licencia GPL-3.0 es copyleft: el uso comercial o la redistribucion derivada exige cumplir con las obligaciones de la GPL, lo que puede ser restrictivo en productos propietarios.
- El repositorio tiene 0 descargas y 1 like, lo que indica una adopcion practicamente nula y ausencia de validacion por parte de la comunidad.
- Los ficheros `.pickle`, `.pck` y TensorFlow/CNN no estan incluidos; quien necesite esas variantes debe acudir al repositorio `Aurumz/RCT-Reviewer-pickle`.
- No se documenta pipeline de Hugging Face ni integracion con frameworks de inferencia estandar, lo que limita su uso fuera de Python.
- Riesgo de alucinacion: no aplica en el sentido habitual de modelos generativos, pero si existe riesgo de clasificaciones erroneas o extracciones PICO incompletas que deben ser revisadas por un humano.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Aurumz/RCT-Reviewer
- Repositorio legacy (pickle/TensorFlow): https://huggingface.co/Aurumz/RCT-Reviewer-pickle
- Codigo RCT-Reviewer: https://github.com/aurumz-rgb/RCT-Reviewer
- Web RCT-Reviewer: https://rct-reviewer.github.io
- Zenodo RCT-Reviewer: https://zenodo.org/records/20618339
- RobotReviewer original: https://github.com/ijmarshall/robotreviewer
- Zenodo RobotReviewer: https://zenodo.org/records/6855718
- DOI del repositorio: 10.57967/hf/9149
