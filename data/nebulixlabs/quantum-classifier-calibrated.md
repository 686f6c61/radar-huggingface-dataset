# Nebulixlabs/Quantum-Classifier-Calibrated

## Resumen

Quantum-Classifier-Calibrated es un clasificador de texto binario desarrollado por Nebulixlabs que distingue entre contenido seguro (etiqueta 0) y contenido no seguro (etiqueta 1). Se trata de un fine-tuning del modelo Nebulixlabs/Quantum-Classifier, orientado a tareas de moderacion de contenido y filtrado de seguridad en entornos multilingues. Con solo un millon de parametros, su proposito es ofrecer un filtro ligero y desplegable en practicamente cualquier infraestructura, incluidos dispositivos con recursos muy limitados.

El modelo emplea una arquitectura transformer compacta con 4 capas, tamaño oculto de 112 y 7 cabezas de atencion, sobre un vocabulario de 4096 tokens y una ventana de contexto de 128 tokens. Su rasgo diferencial es la calibracion de temperatura (1,479935) ajustada sobre datos de validacion, lo que permite interpretar las probabilidades de salida como estimaciones de confianza mas fiables que las de un clasificador sin calibrar.

Es relevante ahora porque los pipelines de moderacion y seguridad necesitan clasificadores rapidos y baratos que puedan ejecutarse en linea junto a modelos generativos grandes, actuando como capa de filtrado previa o posterior. El modelo se distribuye con licencia Apache 2.0 y pesos en formato safetensors, e incorpora pruebas de humo multilingues en ingles, hindi e hinglish.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder compacto con cabeza de clasificacion |
| Parametros totales | 1.000.000 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128 tokens |
| Tipos de cuantizacion | No disponible (pesos safetensors; no se documentan variantes GGUF u otras) |
| Idiomas soportados | Ingles, hindi e hinglish (pruebas de humo); cobertura completa no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

Detalles arquitectonicos adicionales: vocabulario de 4096 tokens, tamaño oculto de 112, 7 cabezas de atencion, 4 capas transformer, FFN de 336 y capa oculta del clasificador de 170.

## Arquitectura y entrenamiento

El modelo es un transformer encoder de 4 capas con 112 dimensiones ocultas y 7 cabezas de atencion, seguido de una capa de clasificacion con 170 unidades ocultas que produce una salida binaria (safe/unsafe). Con un vocabulario de 4096 tokens y un contexto de solo 128 tokens, esta disenado para clasificar fragmentos cortos de texto, no documentos largos.

El fine-tuning se realizo sobre el dataset Nebulixlabs/safety-dataset y el dataset de spam KimDongH/spam_dataset-train-eval-test2, con un tamaño de lote de 128 y 9 epocas. El objetivo de tokens era de 30 millones y se procesaron 30.010.756 tokens reales. Tras el entrenamiento se aplico una calibracion de temperatura de 1,479935 ajustada sobre el conjunto de validacion, lo que mejora la correspondencia entre las probabilidades predichas y la frecuencia real de acierto. La evaluacion sobre el split de test se realiza solo despues del fine-tuning, segun la model card.

## Capacidades

- Clasificacion binaria de texto en dos clases: safe (0) y unsafe (1).
- Deteccion de contenido no seguro orientada a moderacion y filtrado de seguridad.
- Deteccion de spam, gracias a la inclusion del dataset de spam en el entrenamiento.
- Probabilidades calibradas por temperatura, interpretables como niveles de confianza.
- Cobertura multilingue limitada: pruebas de humo en ingles, hindi e hinglish.
- Inferencia extremadamente ligera por su tamaño de un millon de parametros.
- No soporta generacion de texto, tool calling, agentes ni razonamiento multi-paso; es exclusivamente un clasificador.

## Casos de uso

- Filtrado previo en pipelines de moderacion: clasificar mensajes cortos de usuario antes de enviarlos a un modelo generativo o a un revisor humano, aprovechando su bajo coste computacional.
- Moderacion de comentarios en foros y redes: procesar en tiempo real comentarios de hasta 128 tokens para marcar posibles infracciones de las politicas de contenido.
- Deteccion de spam en formularios y correo: el modelo se entreno con un dataset de spam, por lo que puede actuar como primera barrera en formularios de contacto o bandejas de entrada.
- Enrutado de peticiones en atencion al cliente: clasificar el mensaje entrante como seguro o no seguro para decidir si se responde de forma automatica o se escala a un agente humano.
- Filtro de seguridad en aplicaciones de chat multilingues: usar las pruebas de humo en ingles, hindi e hinglish como base para desplegar el clasificador en comunidades con mezcla de idiomas.
- Clasificacion en el borde (edge): al ocupar un millon de parametros, puede ejecutarse en dispositivos moviles o entornos serverless con latencia minima como capa de seguridad local.
- Prefiltrado en conjuntos de datos: clasificar grandes volumenes de texto corto antes de un etiquetado manual, reduciendo el coste de anotacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona una evaluacion sobre el split de test tras el fine-tuning y pruebas de humo multilingues, pero no incluye cifras de precision, recall, F1 ni comparaciones numericas.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa, dado el tamaño de un millon de parametros; en la practica cabe en CPU.
- GPU recomendadas: no requiere GPU; cualquier GPU consumer (incluso integradas) es suficiente. Una RTX 4090 o A100 estarian sobredimensionadas para este modelo.
- Cabe en cualquier GPU consumer y en la mayoria de dispositivos moviles.
- Opciones de despliegue: al ser un modelo de clasificacion en safetensors, puede servirse con la libreria Transformers de Hugging Face, con pipelines de text-classification o mediante un servidor de inferencia ligero como FastAPI. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que estan orientadas a modelos generativos.
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamaño del modelo se espera una latencia muy baja, pero no se aportan mediciones.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria ni datos de rendimiento que permitan una comparacion fundamentada. Como referencia estructural, el modelo base Nebulixlabs/Quantum-Classifier comparte arquitectura y tamaño, pero no se dispone de sus metricas.

## Limitaciones y advertencias

- Contexto muy limitado: solo 128 tokens, insuficiente para documentos o conversaciones largas; el texto debe truncarse o dividirse.
- Vocabulario reducido de 4096 tokens, lo que puede degradar la tokenizacion en idiomas distintos del ingles.
- Cobertura multilingue no verificada mas alla de pruebas de humo en ingles, hindi e hinglish; el rendimiento en otros idiomas es desconocido.
- Riesgo de falsos positivos y negativos en moderacion: un clasificador binario de un millon de parametros no captura matices contextuales complejos.
- No se publican metricas de evaluacion (precision, recall, F1) en la informacion disponible, lo que impide validar su calidad antes de desplegarlo.
- La calibracion de temperatura se ajusto sobre un conjunto de validacion concreto; su validez puede no transferirse a dominios distintos.
- Sesgos conocidos: no documentados en la informacion disponible.
- Licencia Apache 2.0: permite uso comercial y modificacion, pero conviene revisar las condiciones de los datasets de entrenamiento subyacentes.
- El modelo esta pensado como capa auxiliar de filtrado, no como sustituto de una revision humana en decisiones de alto impacto.

## Enlaces

- Hugging Face: https://huggingface.co/Nebulixlabs/Quantum-Classifier-Calibrated
- Modelo base: https://huggingface.co/Nebulixlabs/Quantum-Classifier
- Dataset de seguridad: https://huggingface.co/datasets/Nebulixlabs/safety-dataset
- Dataset de spam: https://huggingface.co/datasets/KimDongH/spam_dataset-train-eval-test2
