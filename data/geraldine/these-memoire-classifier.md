# Geraldine/these-memoire-classifier

## Resumen

`these-memoire-classifier` es un clasificador binario de texto desarrollado por el usuario Geraldine que distingue entre paginas de titulo de tesis doctorales ("these") y de memorias academicas ("memoire") en frances. No es un modelo neuronal de lenguaje, sino un pipeline clasico de scikit-learn que combina vectorizacion TF-IDF sobre n-gramas de caracteres con una regresion logistica, encapsulado en un objeto `sklearn.pipeline.Pipeline` serializado en formato joblib.

El pipeline completo incluye una etapa previa de OCR mediante `PleIAs/Pleias-OCR` (sistema ONNX de unos 28 millones de parametros con inferencia en CPU) que extrae el texto de la imagen de la pagina de titulo antes de clasificarla. El modelo se entreno sobre un corpus propio de 292 imagenes (155 memorias y 137 tesis) procedente de dos fuentes fusionadas y deduplicadas por URL.

Su relevancia es acotada pero practica: resuelve una tarea de catalogacion documental muy especifica en repositorios academicos francofonos, con un coste computacional minimo (CPU, sin GPU) y una licencia MIT permisiva. Es un ejemplo de como un enfoque de machine learning clasico bien calibrado puede cubrir una necesidad de extraccion de metadatos sin recurrir a modelos generativos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline scikit-learn: TF-IDF de n-gramas de caracteres (`char_wb`, n-gramas 3-5) + regresion logistica (`C=4.0`, `class_weight="balanced"`) |
| Parametros totales | No disponible (modelo estadistico clasico; no aplica el concepto de parametros neuronales) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (clasificador de texto, no modelo generativo) |
| Tipos de cuantizacion | No aplica (pesos en joblib; sin cuantizacion) |
| Idiomas soportados | Frances (`fr`) |
| Licencia | MIT |
| Formato de pesos | joblib (`classifier.joblib`) |
| Libreria | scikit-learn |
| Tamano del repo | 0.0 GB (segun metadatos de Hugging Face) |
| Pipeline de Hugging Face | text-classification |
| OCR asociado | `PleIAs/Pleias-OCR` (ONNX, ~28M parametros, CPU) |
| Dataset de entrenamiento | `Geraldine/theses-memoires-titlepage-corpus` (292 imagenes) |

## Arquitectura y entrenamiento

El modelo no emplea una arquitectura de red neuronal profunda. Se trata de un pipeline de procesamiento de lenguaje natural clasico compuesto por dos etapas: (1) un vectorizador TF-IDF configurado con n-gramas de caracteres de longitud 3 a 5 usando el modo `char_wb` (que respeta los limites de palabra), y (2) un clasificador de regresion logistica con regularizacion `C=4.0` y ponderacion de clases balanceada. Todo el pipeline se serializa en un unico archivo `classifier.joblib`.

Los datos de entrenamiento provienen de la fusion de dos fuentes: `Geraldine/humatheque-vlm-grounded-truth` (79 imagenes con columnas `image_uri` y `doc_type`) y una tabla Smartbiblia (213 imagenes con columnas `URL` y `Type`). Tras deduplicar por URL se obtuvieron 292 imagenes, que se procesaron con Pleias-OCR para extraer 292 textos utilizables. La distribucion final fue de 155 memorias y 137 tesis. La seleccion de hiperparametros se realizo mediante validacion cruzada de 5 pliegues, alcanzando un macro-F1 de 0.9181 en CV. No se menciona uso de RLHF, DPO ni tecnicas de aumento de datos.

## Capacidades

- Clasificacion binaria de texto en frances: distingue entre paginas de titulo de tesis doctorales y de memorias academicas.
- Salida probabilistica mediante `predict_proba`, con formato `{'thèse': 0.13, 'mémoire': 0.87}`.
- Inferencia end-to-end desde imagen: la funcion `classify_image()` aplica OCR (Pleias-OCR) y clasificacion en un solo paso.
- Clasificacion directa desde texto ya extraido mediante `classify_text()`, sin coste de OCR.
- Ejecucion en CPU sin necesidad de GPU, gracias al uso de ONNX para el OCR y de scikit-learn para el clasificador.
- No soporta tool calling, agentes, razonamiento multi-paso, vision nativa, audio ni modo de pensamiento. No es un modelo generativo.

## Casos de uso

- Catalogacion automatica de repositorios academicos: procesar lotes de imagenes de portadas de trabajos academicos para etiquetar automaticamente si son tesis o memorias, acelerando la clasificacion en bibliotecas digitales francesas.
- Enriquecimiento de metadatos en gestores bibliograficos: integrar el pipeline en una herramienta que, al importar un PDF o una imagen de portada, determine el tipo de documento y rellene el campo correspondiente.
- Control de calidad en flujos de digitalizacion: detectar errores de etiquetado en colecciones ya catalogadas comparando la etiqueta existente con la prediccion del modelo.
- Filtrado previo en pipelines de extraccion: usar la clasificacion como paso previo para dirigir cada documento a un extractor especifico (por ejemplo, un parser de tesis con campos distintos al de memorias).
- Analisis de corpus para investigacion bibliometrica: cuantificar la proporcion de tesis frente a memorias en un conjunto de imagenes de portadas sin etiquetar.
- Prototipado rapido en entornos sin GPU: al ejecutarse integramente en CPU y con dependencias ligeras (scikit-learn, joblib, onnxruntime), es adecuado para pruebas de concepto en portatiles o servidores modestos.
- Clasificacion de texto ya digitalizado: cuando el OCR se ha realizado por otra via, `classify_text()` permite clasificar directamente sin reprocesar la imagen.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Accuracy (holdout 20%, estratificado, seed 42) | 0.8814 |
| Balanced accuracy | 0.8802 |
| Macro-F1 | 0.8808 |
| Macro-F1 en validacion cruzada (5-fold) | 0.9181 |
| Hiperparametros seleccionados | `clf__C=4.0`, `tfidf__ngram_range=(3, 5)` |

Matriz de confusion (filas = verdad, columnas = prediccion; clases: memoire | these):

| verdad \ predicho | memoire | these |
|---|---|---|
| memoire | 28 | 3 |
| these | 4 | 24 |

N-gramas mas discriminantes segun los pesos de la regresion logistica:

- Tesis: `doct`, `doc`, `thès`, `thèse`, `thè`, `hèse`, `hès`, ` th`, ` thè`, ` doc`, ` doct`, ` thès`.
- Memorias: `moire`, `moir`, `moi`, `émo`, `mémoi`, `mém`, `mémo`, `émoir`, `émoi`, ` mémo`, ` mém`, `enté `.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible, ya que el modelo no es un modelo de lenguaje generativo.

## Requisitos de hardware

- VRAM estimada para inferencia: 0 GB. El pipeline completo (OCR ONNX + TF-IDF + regresion logistica) se ejecuta en CPU.
- GPU recomendadas: no requiere GPU. Funciona en cualquier CPU moderna.
- Cabe en GPU consumer: no aplica; no necesita GPU.
- Opciones de despliegue: ejecucion directa como script Python (`predict.py`) con dependencias `scikit-learn`, `joblib`, `onnxruntime`, `opencv-python-headless`, `pillow`, `numpy` y `huggingface-hub`. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. El OCR Pleias-OCR (unos 28 millones de parametros, ONNX) domina el coste computacional; la clasificacion TF-IDF + regresion logistica es practicamente instantanea.

## Comparativa con modelos similares

No se dispone de modelos comparables identificados en la informacion proporcionada. Este clasificador es una solucion ad hoc para una tarea muy especifica (distinguir tesis de memorias en portadas francesas) y no tiene equivalentes publicos conocidos en el ecosistema de Hugging Face segun los datos disponibles.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| these-memoire-classifier | No aplica (TF-IDF + regresion logistica) | No aplica | Macro-F1 0.8808 (holdout) | MIT | Hugging Face |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Corpus de entrenamiento muy pequeno (292 imagenes): los resultados son indicativos y pueden no generalizar a colecciones con distribuciones o formatos diferentes.
- El OCR puede introducir ruido en escaneos antiguos o de baja calidad, degradando la clasificacion.
- El clasificador solo utiliza el texto extraido por OCR, no la maquetacion, el diseno visual ni elementos graficos de la portada, lo que limita su robustez ante portadas atipicas.
- La deduplicacion del corpus se realizo unicamente por URL, por lo que un mismo documento podria aparecer en ambas fuentes bajo URLs distintas, introduciendo posible duplicidad en entrenamiento y evaluacion.
- El modelo solo soporta frances; no se ha evaluado su comportamiento en otros idiomas.
- Riesgo de alucinacion: no aplica en sentido generativo, pero si existe riesgo de clasificacion erronea en portadas ambiguas o con terminologia atipica.
- Aunque la licencia MIT permite uso comercial sin restricciones, la fiabilidad del modelo en produccion no esta garantizada dado el tamano del corpus y la ausencia de benchmarks externos.
- No se han documentado sesgos especificos, pero el corpus proviene de fuentes academicas concretas (HumaTheque y Smartbiblia) que pueden no representar la diversidad de instituciones y formatos existentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Geraldine/these-memoire-classifier
- Dataset de entrenamiento: https://huggingface.co/datasets/Geraldine/theses-memoires-titlepage-corpus
- Dataset fuente 1: https://huggingface.co/datasets/Geraldine/humatheque-vlm-grounded-truth
- OCR utilizado: https://huggingface.co/PleIAs/Pleias-OCR
- Documentacion de entrenamiento: `TRAINING_REPORT.md` en el repositorio del modelo (https://huggingface.co/Geraldine/these-memoire-classifier/blob/main/TRAINING_REPORT.md)
- Metricas detalladas: `metrics.json` en el repositorio del modelo (https://huggingface.co/Geraldine/these-memoire-classifier/blob/main/metrics.json)
