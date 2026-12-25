# AyushDocs/gait-signal-classifier

## Resumen

Gait Signal Classifier es un paquete de modelos de clasificacion supervisada, empaquetados en formato joblib, que clasifican senales de sensores de marcha (gait) a partir de archivos CSV, Excel o WAV. Lo publica el usuario AyushDocs en Hugging Face, acompanado de una aplicacion Gradio (SDK 5.49.1, archivo `app.py`) que permite subir un archivo y obtener una prediccion por clase.

El flujo de procesamiento es clasico de procesado de senales: filtro paso bajo Butterworth a 40 Hz (orden 1), segmentacion en ventanas de 512 muestras con salto de 256, extraccion de 29 caracteristicas temporales y frecuenciales por ventana, prediccion individual por ventana y voto por mayoria para asignar la clase final al archivo completo.

El repositorio incluye nueve familias de clasificadores: regresion logistica, SVM (kernel RBF y lineal), KNN, arbol de decision, Random Forest, Extra Trees, HistGradientBoosting y Naive Bayes gaussiano, tanto en versiones entrenadas sobre division hold-out como reentrenadas con el conjunto completo. No es un modelo de lenguaje ni una red neuronal profunda, sino un conjunto de modelos tabulares clasicos orientados a una tarea concreta de biomecanica o analisis de marcha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensemble de modelos clasicos de machine learning (regresion logistica, SVM RBF/lineal, KNN, arbol de decision, Random Forest, Extra Trees, HistGradientBoosting, Gaussian NB) sobre caracteristicas extraidas de ventanas de senal |
| Parametros totales | no disponible (no son redes neuronales; el tamano del repo es 0.0 GB) |
| Parametros activos | no aplica |
| Longitud de contexto | no aplica; ventana de 512 muestras con stride 256 |
| Tipos de cuantizacion | no aplica (formato joblib) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | joblib |

## Arquitectura y entrenamiento

El sistema no emplea un transformer ni una red neuronal profunda. Se trata de un pipeline de procesado de senal seguido de clasificadores tabulares: preprocesado con filtro Butterworth paso bajo de 40 Hz y orden 1, ventaneado de 512 muestras con solapamiento (stride 256), extraccion de 29 caracteristicas de tiempo y frecuencia por ventana dde 512 muestras con stride 256), extraccion de 29 caracteristicas de tiempo y frecuencia por ventana, y prediccion por ventana agregada mediante voto por mayoria a nivel de archivo.

Se ofrecen dos variantes por familia de modelo: modelos entrenados sobre una division hold-out y modelos reentrenados con todos los datos. La model card no detalla el volumen del dataset, la composicion de clases, el numero de sujetos ni el protocolo de validacion empleado, por lo que estos datos quedan como no disponibles.

## Capacidades

- Clasificacion de senales de marcha a partir de archivos CSV/Excel (columnas `s,V`) o WAV.
- Preprocesado integrado: filtrado Butterworth paso bajo a 40 Hz, ventaneado y extraccion de 29 caracteristicas por ventana.
- Inferencia a nivel de ventana con agregacion por voto por mayoria para el archivo completo.
- Nueve familias de clasificadores comparables en el mismo paquete (LR, SVM RBF, SVM lineal, KNN, arbol, Random Forest, Extra Trees, HistGradientBoosting, Gaussian NB).
- Variantes hold-out y reentrenadas con todos los datos.
- Interfaz web Gradio incluida para subida y clasificacion de archivos.
- Archivos WAV de demostracion por clase en la carpeta `demo/`.

## Casos de uso

- Clasificacion de patrones de marcha en investigacion biomecanica: subir registros de sensores inerciales o plantillas y obtener la clase de marcha por archivo mediante el pipeline de filtrado, ventaneado y voto por mayoria.
- Prototipado rapido de sistemas de monitorizacion de movilidad: la aplicacion Gradio permite validar el enfoque con archivos de ejemplo antes de integrar los modelos en un pipeline propio.
- Comparativa de algoritmos clasicos en un mismo dataset: al incluir nueve familias con variantes hold-out y full-data, sirve como banco de pruebas para elegir el clasificador mas adecuado a una senal concreta.
- Analisis de datos de wearables en CSV: el formato de entrada `s,V` (senal y valor) encaja con exportaciones de sensores fisicos sin necesidad de reingenieria del formato.
- Clasificacion de senales de audio relacionadas con movimiento: la entrada WAV permite procesar grabaciones acusticas o vibraciones captadas por microfono en lugar de sensores dedicados.
- Deteccion de anomalias o eventos de marcha en entornos controlados: con modelos reentrenados sobre todos los datos y voto por mayoria, es util en estudios con clases bien definidas y volumen moderado de registros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Inferencia sobre CPU: los modelos joblib de clasificadores clasicos y el pipeline de extraccion de caracteristicas se ejecutan en CPU sin GPU; el tamano del repo es 0.0 GB.
- VRAM estimada: no aplica.
- GPU recomendadas: no aplica; no se requiere GPU.
- Cabe en consumer GPU: no aplica (no necesita GPU).
- Opciones de despliegue: aplicacion Gradio incluida (`app.py`, SDK 5.49.1); integracion directa cargando los archivos joblib con scikit-learn/joblib; contenedor Python o servicio web propio.
- Latencia y throughput: no disponibles; dependen del tamano del archivo, del numero de ventanas y de la familia de modelo seleccionada.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto/ventana | Licencia | Disponibilidad |
|---|---|---|---|---|
| AyushDocs/gait-signal-classifier | Ensemble de clasicos (joblib) sobre 29 features | 512 muestras, stride 256 | MIT | Hugging Face |
| Alternativas especificas de clasificacion de marcha | no disponible | no disponible | no disponible | no disponible |
| Modelos comparables en la misma tarea | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre modelos comparables en la busqueda realizada.

## Limitaciones y advertencias

- No es un modelo de lenguaje ni de proposito general: solo clasifica senales con el formato y preprocesado esperados (filtro 40 Hz, ventana 512, stride 256, 29 caracteristicas).
- La model card no documenta el dataset de entrenamiento, el numero de clases, ni el protocolo de evaluacion, por lo que no es posible valorar su generalizacion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta y el tamano del repo es 0.0 GB; los pesos podrian no estar completamente subidos o ser muy pequenos.
- Licencia MIT: permite uso comercial y modificaciones, pero debe conservarse el aviso de copyright.
- No se especifican sesgos conocidos ni riesgos de alucinacion (no es un modelo generativo); los principales riesgos son de sobreajuste y de sensibilidad a cambios en la frecuencia de muestreo, la colocacion del sensor o la calidad de la senal.
- No hay garantia de soporte sobre senales fuera de la distribucion de entrenamiento; conviene validar con datos propios antes de usarlo en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/AyushDocs/gait-signal-classifier
- Repositorio de la aplicacion Gradio: no disponible (integrado en el repo de Hugging Face via `app.py`)
- Paper o documentacion adicional: no disponible
