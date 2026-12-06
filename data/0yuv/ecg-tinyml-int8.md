# 0yuv/ecg-tinyml-int8

## Resumen

ecg-tinyml-int8 es un modelo de clasificacion de latidos de electrocardiograma (ECG) en cinco clases segun el estandar AAMI, desarrollado por el usuario 0yuv y publicado bajo licencia MIT. Se trata de una red neuronal convolucional 1D de tan solo 2.789 parametros, cuantizada a int8, que ocupa 2.940 bytes y esta pensada para ejecutarse en microcontroladores de la clase ESP32. El modelo incluye una implementacion de inferencia en C verificada bit a bit contra el modelo de referencia en NumPy, lo que facilita su integracion en sistemas embebidos con recursos muy limitados.

El problema que aborda es la clasificacion automatica de arritmias a partir de senales ECG en dispositivos de borde (edge), donde no es viable ejecutar modelos de gran tamano. El autor emplea el split inter-paciente DS1/DS2 del MIT-BIH Arrhythmia Database, evitando la fuga de datos entre pacientes que infla artificialmente las metricas en muchos trabajos previos. Con 51.008 latidos de entrenamiento y 49.697 de test, el modelo alcanza una precision de 0,5824 y un macro-F1 de 0,271, con un coste de cuantizacion de solo 0,30 puntos de precision a cambio de reducir el tamano 3,8 veces.

Es relevante ahora porque demuestra un flujo completo de despliegue TinyML para senales biomedicas, con paridad verificada entre el modelo entrenado, la version cuantizada en NumPy y la implementacion en C. No obstante, el propio autor lo etiqueta como demostracion de investigacion y no como dispositivo medico, y reconoce explicitamente que las clases raras (fusion y desconocido) no se aprenden.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN 1D (3 capas convolucionales, ReLU, 2 max-pool, adaptive average pooling a 6 caracteristicas, cabeza lineal) |
| Parametros totales | 2.789 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada de senal ECG por latido, no aplica contexto de texto) |
| Tipos de cuantizacion | int8 con escalas por tensor (model.int8.npz); modelo float original en model.float.pt |
| Idiomas soportados | no disponible (modelo de senal, no de lenguaje) |
| Licencia | MIT |
| Formato de pesos | npz (int8), pt (float, PyTorch), C source (model_weights.c) |
| Tamano del modelo | 2.940 B (int8); 11.156 B (float) |
| Clases de salida | 5 (AAMI: normal, ventricular, fusion, desconocido y una clase adicional segun el estandar) |
| Entrada | latidos ECG individuales (senal 1D) |

## Arquitectura y entrenamiento

La arquitectura es una CNN 1D compacta con tres capas convolucionales de 8, 16 y 16 filtros respectivamente, activacion ReLU, dos capas de max-pooling, un pooling adaptativo que reduce a 6 caracteristicas y una cabeza lineal que proyecta a 5 clases. El modelo completo suma 2.789 parametros, lo que lo situa en el rango de TinyML para microcontroladores. La cuantizacion a int8 se simula en NumPy y se valida mediante una implementacion en C que reproduce exactamente las predicciones del modelo de referencia (200/200 predicciones identicas, error maximo en logits de 1e-5).

El entrenamiento se realiza sobre el MIT-BIH Arrhythmia Database con el split inter-paciente de de Chazal (DS1/DS2), que garantiza que ningun paciente aparezca simultaneamente en entrenamiento y test. Se usan 51.008 latidos para entrenamiento y 49.697 para test. No se menciona en la informacion disponible el uso de RLHF, DPO ni tecnicas de aumentacion de datos. La innovacion principal es el flujo de cuantizacion y la paridad verificada entre Python, NumPy y C para despliegue bare-metal.

## Capacidades

- Clasificacion de latidos ECG en 5 clases segun el estandar AAMI.
- Deteccion de latidos ventriculares con recall de 0,93.
- Clasificacion de latidos normales con recall de 0,58.
- Inferencia en microcontroladores de la clase ESP32 gracias a su tamano de 2.940 bytes.
- Ejecucion bare-metal mediante el fichero model_weights.c enlazable directamente.
- Paridad numerica verificada entre la implementacion en C y el modelo de referencia en NumPy.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (no es un modelo de lenguaje).
- No dispone de capacidades multilingues ni de vision, audio o thinking mode.

## Casos de uso

- Monitorizacion cardiaca portatil: el modelo puede ejecutarse en un ESP32 integrado en un wearable que clasifique latidos en tiempo real y alerte de latidos ventriculares, gracias a su tamano de menos de 3 KB y a su implementacion en C lista para bare-metal.
- Dispositivos Holter de bajo consumo: al caber en microcontroladores con RAM limitada, permite clasificar latidos localmente sin enviar la senal completa a la nube, reduciendo consumo y preservando la privacidad del paciente.
- Prototipado academico de TinyML biomedico: sirve como referencia reproducible para comparar tecnicas de cuantizacion int8 en senales fisologicas, con paridad C/NumPy documentada.
- Sistemas de triaje en entornos con conectividad limitada: la inferencia local permite filtrar latidos ventriculares en zonas rurales o ambulancias sin acceso a red.
- Educacion e investigacion: el modelo y su codigo de entrenamiento en GitHub permiten estudiar el impacto del split inter-paciente frente al split aleatorio en la evaluacion de arritmias.
- Integracion en pipelines de adquisicion ECG: al aceptar latidos individuales y devolver 5 clases, puede encadenarse tras un detector de picos R para etiquetar automaticamente bases de datos de ECG.
- Despliegue en firmware de bajo coste: el fichero model_weights.c permite enlazar los pesos directamente en el binario del firmware, simplificando la actualizacion y el despliegue en produccion de prototipos.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre MIT-BIH con split inter-paciente DS1/DS2:

| Modelo | Accuracy | Macro F1 | Tamano |
|---|---|---|---|
| Float | 0,5854 | 0,270 | 11.156 B |
| int8 (este modelo) | 0,5824 | 0,271 | 2.940 B |

- Coste de cuantizacion: 0,30 puntos de accuracy por un modelo 3,8 veces mas pequeno.
- Acuerdo float/int8: 97,95%.
- Paridad C vs NumPy: 200/200 predicciones identicas, error maximo en logits de 1e-5.
- Recall por clase: ventricular 0,93; normal 0,58; clases fusion y desconocido no aprendidas (cientos y unidades de ejemplos respectivamente).

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que no es un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo ocupa 2.940 bytes en int8 y 11.156 bytes en float, por lo que cabe en la RAM de un microcontrolador.
- GPU recomendadas: no aplica; el modelo esta disenado para CPU y microcontroladores.
- Cabe en consumer GPU: si, pero es irrelevante; el objetivo es ESP32 y dispositivos similares.
- Opciones de despliegue: implementacion en C (c/infer.c) para bare-metal, modelo int8 en NumPy (model.int8.npz), pesos en C (model_weights.c) y modelo float en PyTorch (model.float.pt).
- Latencia y throughput: no disponibles; el autor indica que las cifras en hardware real (latencia, RAM y energia en ESP32) son el siguiente paso.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. Como referencia cualitativa, los clasificadores de arritmias basados en deep learning suelen tener entre decenas de miles y millones de parametros y no estan optimizados para microcontroladores, mientras que este modelo prioriza el despliegue TinyML a costa de una precision modesta. No se dispone de datos concretos de alternativas para una comparacion cuantitativa.

| Modelo | Parametros | Contexto | Accuracy (MIT-BIH inter-paciente) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ecg-tinyml-int8 | 2.789 | no aplica | 0,5824 | MIT | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Precision modesta por diseno: accuracy de 0,5824 y macro-F1 de 0,271; el propio autor lo atribuye a un modelo diminuto y una tarea dificil.
- Clases raras no aprendidas: las clases fusion y desconocido tienen cientos y unidades de ejemplos respectivamente, por lo que el modelo no las detecta de forma fiable.
- Sin validacion clinica: no es un dispositivo medico y no debe usarse para diagnostico.
- Cuantizacion simulada en NumPy: la paridad en C esta verificada, pero las cifras en hardware real (latencia, RAM, energia) aun no se han publicado.
- Dependencia del split: los resultados son validos para el split inter-paciente DS1/DS2; otros splits o poblaciones pueden dar resultados distintos.
- Sin soporte multilingue ni de texto: no es un modelo de lenguaje, por lo que no aplican casos de uso de generacion de texto, codigo o agentes.
- Licencia MIT: permite uso comercial, pero el autor desaconseja explicitamente el uso clinico sin validacion adicional.
- Sin datos de sesgo poblacional: no se dispone de informacion sobre la demografia de los pacientes del MIT-BIH ni sobre posibles sesgos en subgrupos.

## Enlaces

- Hugging Face: https://huggingface.co/0yuv/ecg-tinyml-int8
- Codigo de entrenamiento: https://github.com/0yuv/ecg-tinyml
- MIT-BIH Arrhythmia Database: no disponible en la informacion proporcionada
- Paper del split de de Chazal: no disponible en la informacion proporcionada
