# Aadhiiiiii/Lung_Cancer_Tester

## Resumen

Lung_Cancer_Tester es un repositorio de Hugging Face publicado por el usuario Aadhiiiiii que contiene un proyecto de clasificacion multiclase de cancer de pulmon a partir de imagenes de tomografia computarizada (CT). Segun la model card, el modelo es una red neuronal convolucional (CNN) implementada con TensorFlow y Keras, entrenada para distinguir cuatro categorias: adenocarcinoma, carcinoma de celulas grandes, carcinoma escamoso y tejido normal.

El proyecto se presenta como un trabajo educativo y de investigacion, con un flujo de trabajo clasico de vision por computador: recogida del dataset, preprocesado de imagenes, construccion de la CNN, entrenamiento, evaluacion y prediccion sobre nuevas imagenes. No se trata de un modelo de lenguaje ni de un modelo fundacional: es un clasificador de imagenes especifico de dominio, sin pesos publicados en el repositorio (tamano del repo 0.0 GB).

Su relevancia es limitada en el ecosistema actual: cero descargas, cero likes, sin licencia declarada y sin datos de rendimiento publicados. Resulta util unicamente como referencia educativa de un pipeline de clasificacion de imagenes medicas, no como componente listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN (capas convolucionales, ReLU, max pooling, flatten, capas densas y softmax) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (etiquetas de clase en ingles) |
| Licencia | no disponible |
| Formato de pesos | HDF5 (.h5, segun la estructura descrita en la model card); no se incluyen pesos en el repositorio |

## Arquitectura y entrenamiento

La arquitectura descrita es una CNN estandar de clasificacion de imagenes: capas convolucionales con activacion ReLU, capas de max pooling para reducir la dimensionalidad espacial, una capa flatten y capas densas totalmente conectadas que terminan en una capa softmax de cuatro salidas, una por clase (adenocarcinoma, large cell carcinoma, squamous cell carcinoma y normal).

El entrenamiento se realiza sobre un dataset etiquetado de imagenes de CT de pulmon organizado en carpetas `train/` y `test/` con una subcarpeta por clase. El preprocesado incluye redimensionado de imagenes, normalizacion de valores de pixel y preparacion de etiquetas. No se especifican en la model card el numero de imagenes, el numero de tokens o muestras de entrenamiento, el numero de epocas, el optimizador, la funcion de perdida ni si se aplicaron tecnicas de aumento de datos o regularizacion. Tampoco se documenta ningun proceso de ajuste fino supervisado (RLHF/DPO) al no tratarse de un modelo de lenguaje.

## Capacidades

- Clasificacion de imagenes de CT de pulmon en cuatro categorias: adenocarcinoma, large cell carcinoma, squamous cell carcinoma y normal.
- Salida de probabilidades por clase mediante activacion softmax.
- Prediccion sobre una imagen individual subida por el usuario (script `predict.py`).
- Evaluacion con metricas de accuracy, precision, recall, F1-score y matriz de confusion.
- No soporta generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes, capacidades multilingues ni modos de pensamiento.

## Casos de uso

- Prototipo educativo de clasificacion de imagenes medicas: sirve para demostrar un pipeline completo de vision por computador con TensorFlow/Keras, desde la carga del dataset hasta la inferencia sobre una imagen nueva.
- Apoyo a la ensenanza de radiologia computacional: el modelo puede usarse en practicas docentes para ilustrar la diferencia entre las cuatro categorias histologicas a partir de imagenes de CT.
- Experimentacion academica con datasets publicos de cancer de pulmon: el codigo de entrenamiento (`train.py`) permite reproducir el flujo y sustituir el dataset por otro etiquetado con la misma estructura de carpetas.
- Evaluacion de tecnicas de preprocesado: al ser una CNN sencilla, es un banco de pruebas para comparar redimensionado, normalizacion y aumento de datos en tareas de clasificacion medica.
- Generacion de matrices de confusion y curvas de metricas para informes de investigacion: la evaluacion incluida (precision, recall, F1, confusion matrix) facilita documentar resultados en trabajos academicos.
- Integracion en demos interactivas de bajo coste: el script de prediccion puede envolverse en una interfaz web o notebook para mostrar probabilidades por clase en tiempo real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona las metricas que se calculan (accuracy, precision, recall, F1-score y matriz de confusion), pero no reporta valores numericos ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al ser una CNN pequena de clasificacion de imagenes, es previsible que requiera muy poca memoria (del orden de cientos de MB a pocos GB), pero no hay datos confirmados.
- GPU recomendadas: no disponible. Por el tipo de modelo, cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superior) seria suficiente en principio, aunque no se ha verificado.
- Cabe en GPU consumer: previsiblemente si, dado que el modelo se entrena en Google Colab segun la model card, pero no se especifica.
- Opciones de despliegue: TensorFlow/Keras en Python (scripts `train.py` y `predict.py`); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables ni datos de rendimiento que permitan establecer una comparativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- La model card incluye un descargo explicito: el proyecto es solo educativo y de investigacion, no sustituye el diagnostico medico profesional ni la evaluacion clinica, y sus predicciones no deben usarse para tomar decisiones medicas.
- No se han publicado pesos en el repositorio (tamano 0.0 GB), por lo que el modelo no es directamente utilizable sin entrenarlo.
- No hay licencia declarada, lo que impide conocer las condiciones de uso comercial o redistribucion.
- No se documentan sesgos del dataset, numero de muestras, procedencia de las imagenes ni posibles desequilibrios entre clases.
- Riesgo de alucinacion no aplica en sentido estricto (no es un modelo generativo), pero si existe riesgo de falsos positivos y falsos negativos en la clasificacion, sin metricas publicadas que lo cuantifiquen.
- No se especifican requisitos de preprocesado exactos (tamano de imagen, normalizacion) mas alla de la descripcion general, lo que dificulta la reproducibilidad.
- El modelo no esta validado clinicamente ni ha pasado por procesos regulatorios de dispositivos medicos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Aadhiiiiii/Lung_Cancer_Tester
- No se han encontrado otros enlaces (paper, blog, demo o repositorio adicional) en la informacion disponible.
