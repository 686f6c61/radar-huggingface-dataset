# Ed-doug/leaf-classifier

## Resumen

Leaf-classifier es un modelo de clasificacion de imagenes desarrollado por el usuario Ed-doug, orientado a la identificacion de hojas de judia (bean leaf) en fotografias. Se basa en la arquitectura MobileNetV2, una red neuronal convolucional ligera disenada originalmente para vision por computador en dispositivos con recursos limitados, y se distribuye en formatos ONNX y safetensors para facilitar su despliegue en distintos entornos.

El modelo se presenta explicitamente como una herramienta de ensenanza ("teaching model, not for real crop decisions"), no como un sistema listo para produccion agricola. La version v2 fue reentrenada con aumento de datos para condiciones de poca luz despues de que la precision en fotografias oscuras (otoño) cayera en la version anterior, alcanzando una precision reportada de 0,891 en fotos de verano y 0,953 en condiciones de poca luz.

Con 2.261.827 parametros, es un modelo muy compacto que puede ejecutarse en CPU o en GPUs de gama baja. Su relevancia actual es limitada fuera del ambito educativo, pero ilustra el flujo de trabajo tipico de fine-tuning de una CNN ligera para clasificacion de imagenes en un dominio especifico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MobileNetV2 (CNN) |
| Parametros totales | 2.261.827 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible (se distribuye en ONNX y safetensors; no se detallan variantes cuantizadas) |
| Idiomas soportados | no disponible (clasificacion de imagenes, sin componente textual) |
| Licencia | MIT |
| Formato de pesos | ONNX y safetensors |

## Arquitectura y entrenamiento

La arquitectura es MobileNetV2, una red neuronal convolucional con bloques residuales invertidos y convoluciones separables en profundidad, disenada para minimizar el coste computacional y el numero de parametros. El modelo realiza clasificacion de imagenes de hojas de judia en categorias discretas, aunque la model card no detalla el numero de clases ni la composicion exacta del dataset de entrenamiento.

La informacion disponible indica que la v2 se reentreno con aumento de datos para condiciones de poca luz tras observar una caida de precision en fotografias oscuras de otono en la v1. No se especifica el numero de imagenes de entrenamiento, la resolucion de entrada, el regimen de aumento de datos ni si se aplicaron tecnicas como validacion cruzada o early stopping. Tampoco se menciona el uso de tecnicas de regularizacion, destilacion o aprendizaje por transferencia desde pesos preentrenados de ImageNet, aunque es habitual en este tipo de fine-tuning.

## Capacidades

- Clasificacion de imagenes de hojas de judia en categorias discretas (el numero de clases no se detalla en la informacion disponible).
- Inferencia en formatos ONNX y safetensors, lo que permite ejecucion en ONNX Runtime, TensorFlow y otros frameworks compatibles.
- Modelo ligero (2,26 M de parametros) apto para ejecucion en CPU y dispositivos de borde.
- No soporta generacion de texto, razonamiento, codigo, matematicas ni vision general (solo la tarea especifica de clasificacion de hojas).
- No dispone de tool calling, function calling ni soporte para agentes.
- No tiene capacidades multilingues ni modo de razonamiento (thinking mode).
- No se reportan capacidades de deteccion, segmentacion ni localizacion de objetos; solo clasificacion global de la imagen.

## Casos de uso

- Docencia y aprendizaje de vision por computador: el modelo sirve como ejemplo practico de fine-tuning de MobileNetV2 para clasificacion de imagenes en un dominio concreto, con un dataset pequeno y una tarea acotada.
- Practicas de despliegue en el borde: al tener 2,26 M de parametros y exportarse a ONNX, puede ejecutarse en Raspberry Pi, moviles o microcontroladores con NPU para demostrar pipelines de inferencia ligera.
- Prototipado de aplicaciones agricolas educativas: permite construir una demo que clasifique fotos de hojas en un aula o taller, siempre con la advertencia de que no debe usarse para decisiones reales de cultivo.
- Evaluacion de robustez ante condiciones de iluminacion: la model card reporta precision diferenciada entre fotos de verano (0,891) y poca luz (0,953), lo que lo convierte en un caso de estudio sobre el impacto del aumento de datos en la generalizacion.
- Benchmark de comparacion de formatos: util para medir latencia y tamano entre ONNX y safetensors en el mismo modelo, como ejercicio de optimizacion de despliegue.
- Integracion en pipelines de ensenanza de MLOps: sirve para practicar versionado de modelos (v1 frente a v2), registro de metricas por subconjunto (verano frente a poca luz) y publicacion en el Hub.

## Benchmarks y rendimiento

Los unicos datos de rendimiento publicados en la informacion disponible son las precisiones reportadas en la model card:

| Subconjunto | Precision |
|---|---|
| Fotos de verano | 0,891 |
| Poca luz | 0,953 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, ImageNet top-1/top-5, etc.) en la informacion disponible. Tampoco se detalla el tamano de los conjuntos de test, la matriz de confusion ni las metricas por clase.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB en FP32 (2,26 M de parametros, aproximadamente 9 MB de pesos mas activaciones), por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. Cualquier GPU consumer (GTX 1050, RTX 3050, RTX 4090) es sobrada para esta carga.
- Cabe en GPU consumer y en dispositivos de borde (Raspberry Pi, moviles, microcontroladores con NPU).
- Opciones de despliegue: ONNX Runtime, TensorFlow Lite (previa conversion), OpenCV DNN, y en general cualquier runtime compatible con ONNX o safetensors. No se reporta soporte nativo en vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Dado el tamano del modelo, se espera inferencia en milisegundos en CPU moderna, pero no hay mediciones publicadas.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de los modelos comparables en la informacion proporcionada, por lo que la comparativa se limita a caracteristicas estructurales:

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ed-doug/leaf-classifier | 2,26 M | no aplica | Clasificacion de hojas de judia | MIT | Hub de Hugging Face (ONNX, safetensors) |
| MobileNetV2 (ImageNet) | 3,5 M | no aplica | Clasificacion de imagenes generica (1000 clases) | Apache 2.0 | TensorFlow Hub, TorchVision, ONNX Model Zoo |
| EfficientNet-B0 | 5,3 M | no aplica | Clasificacion de imagenes generica (1000 clases) | Apache 2.0 | TorchVision, TensorFlow Hub |
| ResNet-18 | 11,7 M | no aplica | Clasificacion de imagenes generica (1000 clases) | BSD-3 | TorchVision, ONNX Model Zoo |

La comparativa de rendimiento (precision en el dominio de hojas de judia) no esta disponible para los modelos genericos, ya que no se han evaluado en ese dominio concreto.

## Limitaciones y advertencias

- El autor declara explicitamente que es un "teaching model, not for real crop decisions": no debe usarse para diagnosticar enfermedades o tomar decisiones agricolas reales.
- Riesgo de alucinacion y error de clasificacion: la precision reportada (0,891 en verano, 0,953 en poca luz) procede de conjuntos de test no detallados; no hay informacion sobre el tamano de la muestra ni la varianza de las metricas.
- Sesgo de dominio: el modelo se entreno especificamente con hojas de judia y condiciones fotograficas concretas (verano y poca luz); su comportamiento en otras especies, angulos, fondos o iluminaciones no esta caracterizado.
- Limitacion de contexto e idioma: no aplica, al ser un modelo de vision sin componente textual.
- Restricciones de licencia: licencia MIT, permisiva para uso comercial, aunque el propio autor desaconseja el uso en produccion agricola.
- Caveat para produccion: el repositorio tiene 49 descargas y 0 likes, sin senales de validacion externa; no se documentan versiones de framework, dependencias ni pruebas de reproducibilidad.
- No se detalla el numero de clases ni la taxonomia de etiquetas, lo que impide conocer que tipo de categorias predice exactamente.
- No se reporta calibracion de probabilidades ni umbrales de confianza, relevantes si se quisiera integrar en un sistema con rechazo de predicciones dudosas.

## Enlaces

- Hugging Face: https://huggingface.co/Ed-doug/leaf-classifier

No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion proporcionada.
