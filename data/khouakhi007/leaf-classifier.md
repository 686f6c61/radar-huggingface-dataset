# Khouakhi007/leaf-classifier

## Resumen

Leaf-classifier es un modelo de clasificacion de imagenes desarrollado por el usuario Khouakhi007, pensado como material docente para el modulo *AI for Strategic Impact* de MK:U. Se trata de un fine-tuning de google/mobilenet_v2_1.0_224 mediante transfer learning sobre el dataset AI-Lab-Makerere/beans, y clasifica hojas de judia en tres categorias: mancha angular de la hoja (angular_leaf_spot), roya de la judia (bean_rust) y hoja sana (healthy).

El modelo es deliberadamente pequeno y ligero: 2.261.827 parametros totales en formato safetensors, derivados de la arquitectura MobileNetV2 con factor de anchura 1.0 y resolucion de entrada de 224x224 pixeles. Su proposito no es la produccion agricola real, sino servir de ejemplo didactico de un pipeline completo de vision por computador: seleccion de dataset, transfer learning, evaluacion y publicacion en Hugging Face.

La relevancia de esta ficha es acotada: no compite con modelos de clasificacion de proposito general ni con sistemas fitopatologicos comerciales. Su interes reside en que documenta un caso reproducible de fine-tuning con una accuracy de validacion reportada de 0.947 tras solo 3 epocas de entrenamiento, lo que lo convierte en una referencia util para quien quiera entender el coste y los limites de un modelo de ensenanza.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MobileNetV2 (google/mobilenet_v2_1.0_224), CNN con bloques residuales invertidos |
| Parametros totales | 2.261.827 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada 224x224x3) |
| Tipos de cuantizacion | no disponible (existe exportacion ONNX; cuantizaciones no documentadas) |
| Idiomas soportados | no aplica (clasificacion de imagenes; sin modulo de texto) |
| Licencia | MIT |
| Formato de pesos | safetensors y ONNX |

## Arquitectura y entrenamiento

La arquitectura es MobileNetV2, una red convolucional disenada para inferencia eficiente en dispositivos con recursos limitados. Emplea convoluciones separables en profundidad y bloques residuales invertidos con conexiones de cuello de botella, lo que reduce el coste computacional frente a CNN clasicas. El modelo parte de los pesos preentrenados de google/mobilenet_v2_1.0_224 y se ajusta por transfer learning sobre el dataset AI-Lab-Makerere/beans.

El entrenamiento documentado corresponde a la ejecucion `baseline`: 3 epocas con tasa de aprendizaje 0.0003 y accuracy de validacion de 0.947. La model card no detalla el numero de tokens (no aplica), el tamano exacto del conjunto de entrenamiento ni si se aplicaron tecnicas de aumento de datos, regularizacion o ajuste fino selectivo de capas. No se menciona RLHF, DPO ni ninguna innovacion de decodificacion, lo cual es coherente con un modelo de clasificacion y no generativo.

## Capacidades

- Clasificacion de imagenes en tres clases cerradas: angular_leaf_spot, bean_rust y healthy.
- Entrada de imagen RGB a 224x224 pixeles, segun la configuracion estandar de MobileNetV2 1.0 224.
- Exportacion a ONNX, lo que permite despliegue en runtimes ligeros y en entornos sin PyTorch.
- Inferencia de baja latencia y bajo consumo de memoria, adecuada para CPU y dispositivos edge.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues ni de texto.
- No dispone de modo thinking, vision generativa, audio ni ninguna capacidad multimodal mas alla de la clasificacion de imagen.

## Casos de uso

- Docencia y talleres de vision por computador: el modelo sirve como ejemplo completo de transfer learning sobre MobileNetV2, con pesos publicados y metricas de validacion, para que los alumnos reproduzcan el pipeline y comparen con su propio fine-tuning.
- Prototipado rapido de clasificadores de imagenes en el aula: al tener solo 2,26 M de parametros y exportacion ONNX, los estudiantes pueden desplegarlo en un portatil o en una Raspberry Pi y medir latencia real sin infraestructura GPU.
- Demostracion de evaluacion de modelos: la accuracy de validacion de 0.947 permite discutir con datos concretos la diferencia entre metrica de validacion y rendimiento en campo, y por que un modelo de 3 epocas no es suficiente para decisiones agronomicas.
- Prueba de concepto de diagnostico foliar en laboratorio: con fotografias bien iluminadas y del mismo dominio que el dataset de origen, puede usarse para etiquetar lotes de imagenes de judia en un ejercicio controlado, nunca como sustituto de un diagnostico fitopatologico.
- Integracion en pipelines ONNX de demostracion: sirve para validar cadenas de preprocesado de imagen, servicio de inferencia y monitorizacion en un entorno de formacion, con un coste de computo minimo.
- Comparacion de estrategias de fine-tuning: al estar documentada la ejecucion `baseline` (3 epocas, lr 0.0003), es un punto de partida reproducible para experimentar con mas epocas, aumento de datos o descongelado de capas y medir el impacto en accuracy.

## Benchmarks y rendimiento

| Metrica | Valor | Entorno |
|---|---|---|
| Accuracy de validacion | 0.947 | Ejecucion `baseline`, 3 epocas, lr 0.0003, dataset AI-Lab-Makerere/beans |
| MMLU | no disponible (no aplica) | - |
| HumanEval | no disponible (no aplica) | - |
| GSM8K | no disponible (no aplica) | - |

No se han publicado resultados de benchmarks adicionales (matriz de confusion, precision y recall por clase, F1, evaluacion en dominios externos) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB en FP32 para los 2,26 M de parametros, mas el espacio de activaciones de una entrada 224x224; en la practica cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. Cualquier GPU consumer (GTX 1650, RTX 3060, RTX 4090) ofrece latencias muy bajas, aunque el cuello de botella sera el preprocesado de imagen.
- Cabe en GPU consumer: si, en todas las gamas actuales, y tambien en aceleradores edge tipo Raspberry Pi o Coral si se usa la ruta ONNX.
- Opciones de despliegue: ONNX Runtime, PyTorch, TorchServe, Triton Inference Server, o cualquier runtime compatible con ONNX; no aplica vLLM ni llama.cpp por no ser un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo se espera latencia de milisegundos por imagen en CPU moderna, pero no hay medicion publicada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Khouakhi007/leaf-classifier | 2,26 M | Imagen 224x224 | Clasificacion de 3 clases de hoja de judia | MIT | Hugging Face, con exportacion ONNX |
| google/mobilenet_v2_1.0_224 | ~3,5 M | Imagen 224x224 | Clasificacion ImageNet (1000 clases) | Apache 2.0 | Hugging Face, TensorFlow Hub |
| Modelos fitopatologicos comerciales | no disponible | no disponible | Diagnostico agricola multi-cultivo | Propietaria | No publicos |

No se dispone de datos de benchmarks comparativos con otros clasificadores de hojas de judia en la informacion proporcionada. La comparacion con MobileNetV2 base es estructural (mismo backbone), no de rendimiento en la misma tarea.

## Limitaciones y advertencias

- El propio autor advierte que es un modelo docente y no debe usarse para decisiones reales de cultivo.
- Entrenado solo con fotografias bien iluminadas de un unico dataset; no se ha probado con imagenes oscuras, borrosas, de otros cultivos ni de otras regiones.
- Solo reconoce tres clases cerradas; cualquier otra enfermedad o especie se clasificara erroneamente en una de ellas.
- Riesgo alto de alucinacion en el sentido de falsos positivos seguros: al no existir clase "desconocido", el modelo siempre devuelve una de las tres etiquetas con alta confianza aparente.
- No hay evaluacion publicada de sesgos, matriz de confusion ni rendimiento por clase; la accuracy global de 0.947 puede ocultar desequilibrios entre clases.
- Entrenamiento de solo 3 epocas: probable infraajuste o dependencia excesiva de los pesos preentrenados de ImageNet.
- Licencia MIT: permite uso comercial y modificacion, pero el autor desaconseja explicitamente el uso agronomico real; la responsabilidad legal recae en el usuario.
- Sin soporte de texto ni multilingue: no puede integrarse en flujos conversacionales sin un componente adicional.
- Para produccion seria necesario reentrenar con datos del dominio objetivo, anadir una clase de rechazo y validar con un conjunto externo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Khouakhi007/leaf-classifier
- Modelo base: https://huggingface.co/google/mobilenet_v2_1.0_224
- Dataset: https://huggingface.co/datasets/AI-Lab-Makerere/beans
- Paper de MobileNetV2: https://arxiv.org/abs/1801.04381
- Repositorio de referencia de MobileNetV2 en TensorFlow: https://github.com/tensorflow/models/tree/master/research/slim/nets/mobilenet
