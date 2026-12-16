# DishaDibyadyuti/leaf-classifier

## Resumen

Leaf-classifier es un modelo de clasificacion de imagenes basado en MobileNetV2, desarrollado por DishaDibyadyuti como material docente para el programa MK:U "AI for Strategic Impact". El modelo clasifica hojas de judia en tres categorias: mancha angular de la hoja (angular_leaf_spot), roya de la judia (bean_rust) y hoja sana (healthy). Se ha obtenido mediante transfer learning a partir de google/mobilenet_v2_1.0_224, afinado durante 3 epocas con una tasa de aprendizaje de 0.0003 sobre el dataset AI-Lab-Makerere/beans.

Con 2.261.827 parametros, es un modelo muy ligero pensado para ejecutarse en dispositivos con recursos limitados y para fines educativos. Su relevancia es acotada: no es un modelo de produccion para decisiones agricolas reales, sino una demostracion practica de transfer learning y despliegue de clasificadores de vision por computador. Se distribuye con licencia MIT en formato ONNX y safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MobileNetV2 (google/mobilenet_v2_1.0_224) |
| Parametros totales | 2.261.827 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de vision por imagenes) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (clasificacion de imagenes, sin componente textual) |
| Licencia | MIT |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo emplea MobileNetV2, una red convolucional disenada para inferencia eficiente en dispositivos moviles y de borde, con convoluciones separables en profundidad y bloques residuales invertidos. La cabeza de clasificacion se ha reentrenado para tres clases (angular_leaf_spot, bean_rust, healthy) mediante transfer learning desde los pesos preentrenados de google/mobilenet_v2_1.0_224.

El ajuste se realizo durante 3 epocas con una tasa de aprendizaje de 0.0003 sobre el dataset AI-Lab-Makerere/beans, alcanzando una precision de validacion de 0.985. No se documentan detalles sobre aumento de datos, congelacion de capas, optimizador ni tecnica de regularizacion. No hay evidencia de entrenamiento con RLHF, DPO ni tecnicas de alineacion, algo esperable en un clasificador de vision.

## Capacidades

- Clasificacion de imagenes de hojas de judia en tres clases: angular_leaf_spot, bean_rust y healthy.
- Inferencia ligera apta para dispositivos con recursos limitados gracias a la arquitectura MobileNetV2.
- Exportacion a ONNX y safetensors, lo que facilita su integracion en pipelines de inferencia en distintos runtimes.
- No soporta generacion de texto, razonamiento, codigo ni matematicas.
- No dispone de tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues ni procesamiento de lenguaje natural.
- No dispone de modo de razonamiento (thinking), vision multimodal ni audio.

## Casos de uso

- Docencia y formacion: el modelo sirve como ejemplo practico de transfer learning sobre MobileNetV2 para ilustrar el ciclo completo de fine-tuning, evaluacion y despliegue en un contexto educativo (programa MK:U "AI for Strategic Impact").
- Demostracion de despliegue en el borde: al ser un modelo de 2,26 millones de parametros exportado a ONNX, permite mostrar como ejecutar un clasificador de imagenes en movil, Raspberry Pi o navegador mediante ONNX Runtime.
- Prototipado de clasificadores agricolas: puede utilizarse como punto de partida para experimentar con clasificacion de enfermedades foliares antes de entrenar modelos mas robustos con datos propios.
- Pruebas de integracion de pipelines de vision: util para validar flujos de preprocesado de imagen, carga de safetensors/ONNX y servido de modelos en entornos de desarrollo.
- Ejercicios de evaluacion de modelos: permite ilustrar conceptos de precision de validacion, matrices de confusion y limitaciones de generalizacion con un caso sencillo de tres clases.
- Base para comparativas de arquitecturas ligeras: sirve como referencia al comparar MobileNetV2 con otras redes eficientes (EfficientNet-Lite, MobileNetV3) en tareas de clasificacion de imagenes.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Precision de validacion | 0.985 |
| Epocas de entrenamiento | 3 |
| Tasa de aprendizaje | 0.0003 |
| Dataset | AI-Lab-Makerere/beans |

No se han publicado resultados de benchmarks adicionales (por ejemplo, MMLU, HumanEval o GSM8K, no aplicables a un clasificador de vision) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision FP32, dado el tamano de 2,26 millones de parametros (aproximadamente 9 MB de pesos en FP32).
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. Cualquier GPU consumer (RTX 3060, RTX 4090) o acelerador de borde es mas que suficiente.
- Cabe en GPU consumer y en dispositivos de borde (Raspberry Pi, moviles) gracias a su tamano reducido y a la exportacion ONNX.
- Opciones de despliegue: ONNX Runtime, TensorFlow/Keras (por el origen MobileNetV2), PyTorch, y servidores de inferencia ligeros compatibles con ONNX.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Leaf-classifier (este modelo) | 2.261.827 | No aplica (vision) | Precision de validacion 0.985 en 3 clases | MIT | Hugging Face |
| MobileNetV2 (google/mobilenet_v2_1.0_224) | Aproximadamente 3,5 millones | No aplica (vision) | Preentrenado en ImageNet-1k | Apache 2.0 | Hugging Face / TensorFlow Hub |
| EfficientNet-Lite | No disponible | No aplica (vision) | No disponible | Apache 2.0 | TensorFlow Hub |
| MobileNetV3 | No disponible | No aplica (vision) | No disponible | Apache 2.0 | Hugging Face / TensorFlow Hub |

No se dispone de datos comparativos de rendimiento en el mismo dataset para los modelos alternativos en la informacion proporcionada.

## Limitaciones y advertencias

- El propio autor indica que es un modelo docente y no debe usarse para decisiones reales sobre cultivos.
- Entrenado con fotos bien iluminadas de un unico dataset; no se ha probado con fotos oscuras, borrosas, de otros cultivos ni de otras regiones.
- Riesgo de sobreajuste al dataset AI-Lab-Makerere/beans y de mala generalizacion fuera de su distribucion.
- No se documentan sesgos especificos, pero al proceder de un dataset unico es probable que herede sus sesgos de iluminacion, fondo y variedad de hojas.
- La precision de validacion de 0.985 no garantiza un rendimiento equivalente en condiciones reales de campo.
- Licencia MIT: permite uso comercial, pero el autor desaconseja explicitamente su uso en decisiones agricolas reales.
- No dispone de documentacion sobre cuantizacion ni sobre latencia en produccion, lo que limita su evaluacion para despliegues criticos.
- No incluye mecanismos de explicabilidad ni de deteccion de incertidumbre.

## Enlaces

- Hugging Face: https://huggingface.co/DishaDibyadyuti/leaf-classifier
- Dataset: https://huggingface.co/datasets/AI-Lab-Makerere/beans
- Modelo base: https://huggingface.co/google/mobilenet_v2_1.0_224
