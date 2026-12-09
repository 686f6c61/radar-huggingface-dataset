# MrFixy/Crop

## Resumen

Crop es un modelo de clasificacion de imagenes de hojas de cultivo desarrollado por MrFixy, publicado en Hugging Face bajo licencia MIT. Su tarea es identificar 12 categorias que cubren estados sanos y enfermos en tres cultivos: maiz, arroz y trigo. No es un modelo de lenguaje ni un modelo fundacional generativo, sino un clasificador de vision por computador entrenado mediante aprendizaje por transferencia sobre DenseNet201 con TensorFlow/Keras.

El modelo parte de una arquitectura convolucional DenseNet201 preentrenada y se ajusta finamente para la tarea de diagnostico foliar. El autor compara dos aproximaciones: un pipeline original de caracteristicas DenseNet201 combinadas con un SVM lineal (serializado en joblib) y un modelo mejorado con fine-tuning, aumento de datos y ponderacion de clases. El modelo mejorado alcanza un 86,60 % de accuracy y un F1 macro de 82,30 %, frente al 81,16 % y 78,18 % del original, respectivamente.

Es relevante para desarrolladores e investigadores que trabajan en agricultura de precision y diagnostico fitosanitario asistido por vision, porque ofrece un artefacto pequeno (0,2 GB), reproducible y con metricas desglosadas por clase, aunque con un alcance limitado a tres cultivos y sin publicacion de pesos en formatos de inferencia estandar fuera de Keras.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DenseNet201 (CNN con conexiones densas) |
| Parametros totales | no disponible (DenseNet201 base: ~20 M, no confirmado por el autor) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | no disponible (no se documentan versiones cuantizadas) |
| Idiomas soportados | no aplica (clasificacion de imagenes) |
| Licencia | MIT |
| Formato de pesos | `.keras` (modelo mejorado) y `.joblib` (modelo original DenseNet201 + SVM lineal) |

## Arquitectura y entrenamiento

El modelo se basa en DenseNet201, una red convolucional en la que cada capa recibe como entrada las salidas de todas las capas anteriores mediante concatenacion, lo que favorece la reutilizacion de caracteristicas y reduce el numero de parametros frente a arquitecturas equivalentes en profundidad. La cabeza de clasificacion se adapta a 12 clases de salida. El autor indica que el entrenamiento explora aprendizaje por transferencia, fine-tuning, aumento de datos y ponderacion de clases, aunque no se detalla en la informacion disponible el numero de imagenes, la composicion exacta del dataset ni el numero de epocas.

La comparacion interna entre el pipeline original (extraccion de caracteristicas con DenseNet201 y clasificador SVM lineal) y el modelo mejorado sugiere que el ajuste fino de la red completa mas estrategias de regularizacion y balanceo aporta una mejora sustancial en clases minoritarias, reflejada en el salto del F1 macro de 78,18 % a 82,30 %. No se documentan innovaciones como decodificacion especulativa ni mecanismos de atencion lineal, propios de modelos de lenguaje, por lo que no aplican a este artefacto.

## Capacidades

- Clasificacion multietiqueta de imagenes de hojas en 12 categorias de cultivo y estado sanitario.
- Deteccion de enfermedades en maiz: mancha gris, tizon norteño y roya, ademas de estado sano.
- Deteccion de enfermedades en arroz: mancha marron, hispa y anublo foliar, ademas de estado sano.
- Deteccion de enfermedades en trigo: roya de la hoja, roya del tallo y roya estriada, ademas de estado sano.
- Inferencia sobre imagenes individuales mediante Keras (`tf.keras.models.load_model`).
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No tiene capacidades multilingues ni de generacion de texto.
- No dispone de modo thinking, vision generativa, audio ni otras modalidades.

## Casos de uso

- Diagnostico preliminar en campo: una aplicacion movil captura una foto de la hoja y consulta al modelo para obtener una etiqueta entre las 12 clases, orientando al agricultor sobre la posible enfermedad antes de una inspeccion presencial.
- Triaje en cooperativas agricolas: procesamiento por lotes de imagenes recibidas de socios para priorizar las parcelas con mayor incidencia de roya o anublo y asignar tecnicos de campo.
- Investigacion agronomica: uso como linea base reproducible (licencia MIT, pesos incluidos) para comparar nuevas arquitecturas o tecnicas de aumento de datos sobre el mismo conjunto de clases.
- Monitorizacion con drones o robots agricolas: integracion del clasificador en pipelines de vision embebida que analizan capturas de vuelo y generan mapas de incidencia por parcela.
- Formacion y divulgacion: herramienta didactica para demostrar aprendizaje por transferencia y fine-tuning en cursos de vision por computador aplicada a agricultura.
- Control de calidad en viveros: verificacion automatica de lotes de plantulas de maiz, arroz o trigo para detectar sintomas compatibles con las enfermedades cubiertas antes de su distribucion.
- Preetiquetado de datasets: uso del modelo para generar etiquetas iniciales sobre nuevas imagenes que luego se revisan manualmente, acelerando la anotacion de corpus fitosanitarios.

## Benchmarks y rendimiento

Los unicos datos publicados comparan el modelo original (DenseNet201 + SVM lineal) con el modelo mejorado sobre el conjunto de evaluacion del autor.

| Metrica | Modelo original | Modelo mejorado |
|---|---:|---:|
| Accuracy | 81,16 % | 86,60 % |
| Balanced accuracy | 78,24 % | 81,66 % |
| Precision macro | 78,32 % | 83,23 % |
| Recall macro | 78,24 % | 81,66 % |
| F1 macro | 78,18 % | 82,30 % |
| F1 ponderado | 81,18 % | 86,43 % |

No se han publicado resultados comparativos con otros modelos externos ni sobre conjuntos de datos publicos de referencia en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; DenseNet201 en precision FP32 requiere del orden de 1-2 GB de memoria en funcion del tamano de lote y de la resolucion de entrada.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para inferencia por lotes pequenos; GPU de datacenter (A100, H100) solo justificables para procesamiento masivo.
- Cabe en GPU de consumo: si, en tarjetas como GTX 1650, RTX 3050, RTX 4060 o superiores, siempre que se ajuste el tamano de lote.
- Opciones de despliegue: TensorFlow Serving, Keras nativo en Python, exportacion a TensorFlow Lite o ONNX para entornos embebidos (no documentada por el autor).
- Latencia y throughput: no disponibles; dependen de la GPU, del tamano de imagen de entrada y del lote.

## Comparativa con modelos similares

| Modelo | Arquitectura | Clases | Accuracy reportada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MrFixy/Crop | DenseNet201 | 12 (maiz, arroz, trigo) | 86,60 % | MIT | Pesos `.keras` y `.joblib` en Hugging Face |
| Modelos PlantVillage tipicos (p. ej. ResNet50, EfficientNet) | CNN | variable (decenas) | no disponible de forma agregada | variable | Multiples repositorios |
| Modelos fitosanitarios comerciales | no disponible | variable | no disponible | propietaria | APIs de pago |

La comparacion cuantitativa con alternativas publicas no es posible con la informacion disponible, ya que no se han publicado evaluaciones cruzadas sobre el mismo conjunto de datos.

## Limitaciones y advertencias

- Las predicciones dependen fuertemente de la calidad de la imagen y de su similitud con los datos de entrenamiento; el propio autor advierte que el rendimiento en entornos distintos requiere evaluacion adicional.
- Los resultados no deben tratarse como diagnosticos agricolas definitivos; se recomienda validacion por un experto fitosanitario.
- El modelo solo cubre tres cultivos y doce clases; no reconoce otras especies ni enfermedades fuera de ese conjunto.
- No se documenta el dataset de entrenamiento (tamano, procedencia, balance), lo que dificulta evaluar sesgos y generalizacion.
- Riesgo de alucinacion en el sentido de falsos positivos o negativos: una imagen ambigua puede asignarse a una clase incorrecta con alta confianza; no se publican curvas de calibracion.
- La licencia MIT permite uso comercial, pero el autor no ofrece garantias sobre el rendimiento en produccion.
- No se proporcionan pesos en formatos estandar de inferencia (GGUF, ONNX, TFLite) ni scripts de preprocesado completos; el usuario debe replicar la configuracion de normalizacion y dimensiones de entrada del pipeline de entrenamiento.
- El repositorio tiene un numero muy bajo de descargas y likes, por lo que no cuenta con validacion comunitaria extensa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MrFixy/Crop
- Perfil del autor en Hugging Face: https://huggingface.co/MrFixy
- GitHub del autor: https://github.com/MrFixy
