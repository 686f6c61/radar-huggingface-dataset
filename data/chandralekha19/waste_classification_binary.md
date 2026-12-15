# chandralekha19/Waste_Classification_Binary

## Resumen

Waste Classification Using CNN es un modelo de clasificacion de imagenes binario desarrollado por el usuario chandralekha19 y publicado en Hugging Face. Clasifica fotografias de residuos en dos categorias: residuo organico y residuo reciclable. Se trata de un proyecto educativo construido con TensorFlow y Keras en Google Colab, pensado para demostrar un flujo completo de aprendizaje profundo aplicado a la gestion de residuos.

El modelo emplea una red neuronal convolucional (CNN) sencilla con tres bloques convolucionales (32, 64 y 128 filtros) seguidos de capas de max pooling, una capa de aplanado y una capa densa de salida con activacion sigmoide. Se entreno durante 10 epocas con imagenes de 224 x 224 pixeles, tamano de lote 32, optimizador Adam y funcion de perdida de entropia cruzada binaria, usando el dataset publico Waste Classification Data de Kaggle.

Su relevancia es limitada: no es un modelo de proposito general ni compite con modelos fundacionales, sino una pieza de referencia para tareas de vision por computador de clasificacion binaria. Resulta util como ejemplo didactico y como punto de partida para prototipos de segregacion automatica de residuos, aunque carece de documentacion sobre metricas, licencia o condiciones de uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN (red neuronal convolucional) con 3 bloques convolucionales y salida sigmoide |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible (entrenado en TensorFlow/Keras; no se especifica el formato de los pesos publicados) |

## Arquitectura y entrenamiento

La arquitectura es una CNN secuencial: capa convolucional de 32 filtros, max pooling, capa convolucional de 64 filtros, max pooling, capa convolucional de 128 filtros, max pooling, capa de aplanado (flatten) y capa densa de salida con activacion sigmoide para clasificacion binaria. No se especifican el tamano de los kernels, el padding, el stride ni si se emplean capas de normalizacion por lotes o dropout.

El entrenamiento se realizo en Google Colab con TensorFlow y Keras sobre el dataset Waste Classification Data de Kaggle, que contiene dos clases (Organic Waste y Recyclable Waste). Los hiperparametros documentados son: imagenes de 224 x 224, tamano de lote 32, 10 epocas, optimizador Adam, funcion de perdida de entropia cruzada binaria y una division de validacion del 20 %. No se indica el numero total de imagenes del dataset, la composicion exacta de las particiones, ni si se aplicaron tecnicas de aumento de datos, regularizacion o ajuste fino. Tampoco se menciona el uso de RLHF, DPO ni ninguna innovacion tecnica adicional.

## Capacidades

- Clasificacion binaria de imagenes de residuos: distingue entre residuo organico y residuo reciclable.
- Procesamiento de imagenes de entrada de 224 x 224 pixeles.
- Salida probabilistica mediante activacion sigmoide (un unico valor que indica la clase predicha).
- No soporta generacion de texto, razonamiento, codigo ni matematicas.
- No dispone de tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues (no es un modelo de lenguaje).
- No incluye modo de razonamiento, vision avanzada, audio ni otras modalidades.
- Incluye una aplicacion de demostracion con Gradio (archivo app.py) para probar el modelo.

## Casos de uso

- Clasificacion de residuos en estaciones de reciclaje: el modelo puede etiquetar imagenes capturadas por camaras en puntos de recogida para separar residuo organico de reciclable, aprovechando su salida binaria directa.
- Prototipos educativos de vision por computador: sirve como ejemplo completo de entrenamiento de una CNN con TensorFlow y Keras, desde la carga del dataset hasta el despliegue en Gradio.
- Automatizacion de la segregacion en plantas de tratamiento: puede integrarse como primer filtro de clasificacion binaria en cintas transportadoras, aunque requeriria validacion adicional antes de produccion.
- Aplicaciones moviles de reciclaje: el modelo es lo bastante pequeno para ejecutarse en dispositivos con recursos limitados, aunque no se documenta el tamano de los pesos ni la latencia.
- Monitorizacion ambiental: permite registrar la proporcion de residuos organicos frente a reciclables en un entorno mediante captura periodica de imagenes.
- Base para modelos multiclase: el autor propone como mejora futura ampliar a clasificacion multiclase, por lo que este modelo puede servir de linea base para experimentos posteriores.
- Demostracion interactiva con Gradio: la aplicacion incluida permite a usuarios no tecnicos subir una imagen y obtener la prediccion, util en talleres y presentaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Al tratarse de una CNN con tres bloques convolucionales y entrada de 224 x 224, el requisito de memoria es bajo y cabe en GPU consumer, pero no se proporcionan cifras concretas.
- GPU recomendadas: no disponible. Por el tamano de la arquitectura, cualquier GPU con al menos unos pocos GB de VRAM seria suficiente; no se especifica ninguna.
- Cabe en GPU consumer: si, previsiblemente en cualquier GPU consumer moderna (por ejemplo, series RTX 30/40), aunque no se documenta.
- Opciones de despliegue: Gradio (incluido en el repositorio con app.py), TensorFlow/Keras en Python. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de benchmarks ni modelos comparables en la informacion disponible.

## Limitaciones y advertencias

- Proyecto educativo: el propio autor lo declara como proyecto de aprendizaje automatico, no como modelo listo para produccion.
- Sin metricas publicadas: no se documentan precision, recall, exactitud ni matriz de confusion, por lo que no es posible evaluar su rendimiento real.
- Licencia no especificada: no se indica la licencia, lo que impide determinar las condiciones de uso comercial.
- Dataset limitado: solo dos clases (organico y reciclable) y sin informacion sobre el numero de imagenes ni su diversidad; probablemente generaliza mal a condiciones reales de iluminacion, angulo o tipo de residuo.
- Sin informacion sobre sesgos: no se analiza el posible sesgo derivado del dataset de Kaggle empleado.
- Riesgo de alucinacion: en clasificacion binaria el modelo siempre asigna una de las dos clases, incluso ante imagenes que no correspondan a residuos, sin mecanismo de rechazo.
- Entrenamiento corto: 10 epocas sin datos de aumento ni regularizacion documentados, lo que sugiere posible sobreajuste o infraentrenamiento.
- Formato de pesos no documentado: no se indica si los pesos estan disponibles en un formato concreto (SavedModel, HDF5, etc.), lo que dificulta su reutilizacion directa.
- Sin soporte multilingue ni de texto: es exclusivamente un modelo de vision binaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/chandralekha19/Waste_Classification_Binary
- Dataset de Kaggle: https://www.kaggle.com/datasets/techsash/waste-classification-data
