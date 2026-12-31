# huyleit/phobert-emotion-social

## Resumen
PhoBERT Emotion Recognition v1.2 es un modelo de clasificacion de texto en vietnamita desarrollado por huyleit que detecta siete emociones en publicaciones de redes sociales: Enjoyment, Sadness, Disgust, Anger, Fear, Surprise y Other. Es un fine-tuning de `vinai/phobert-base-v2`, el encoder RoBERTa entrenado especificamente para vietnamita, con 135.003.655 parametros y un contexto efectivo de 128 tokens en los ejemplos de inferencia del autor.

El modelo esta pensado para analisis de sentimiento y salud mental en textos sociales vietnamitas, y se distribuye en formato ONNX para despliegue en CPU con baja latencia, ademas de pesos safetensors compatibles con `transformers`. Su relevancia practica esta en que reporta una ganancia frente a la baseline `visolex/phobert-emotion` en el test oficial de UIT-VSMEC y en que exige recursos modestos (no necesita GPU para servir en produccion).

Con 38 descargas y 1 like en el Hub a fecha de actualizacion del 27 de diciembre de 2026, es un modelo de nicho y poca adopcion publica, con licencia MIT y un repo de 4.9 GB que incluye multiples artefactos.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder basado en RoBERTa (PhoBERT), cabeza de clasificacion de secuencia con 7 clases |
| Parametros totales | 135.003.655 (según metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible como limite arquitectonico declarado; los ejemplos usan `max_length=128` |
| Tipos de cuantizacion | Turbo disponibles: safetensors FP32, ONNX FP32, ONNX INT8 |
| Idiomas soportados | vietnamita (`vi`) |
| Licencia | MIT |
| Formato de pesos | safetensors, ONNX (FP32 e INT8), artefactos PyTorch |

## Arquitectura y entrenamiento
El modelo parte de un encoder transformer tipo RoBERTa adaptado al vietnamita (PhoBERT-base-v2) y se especializa mediante fine-tuning supervisado para clasificacion de emociones en texto de redes sociales. La salida es una secuencia de 7 logits correspondientes a las siete clases definidas por el autor. No se declara configuracion MoE, SSM, vision ni modo de razonamiento; es un clasificador estandar de secuencia.

El entrenamiento se realizo sobre el dataset `huyleit/vietnamese-social-emotion`, construido por el autor con un split rigido que excluye 693 muestras del test oficial de UIT-VSMEC para evitar fuga de datos entre validacion y test. No se documentan en la informacion disponible el numero de tokens de preentrenamiento, la composicion exacta del dataset, ni tecnicas de RLHF, DPO o decodificacion especulativa. La innovacion principal declarada es la metodologia de evaluacion leak-free y la disponibilidad de un grafo ONNX optimizado con benchmark comparativo respecto a PyTorch.

## Capacidades
- Clasificacion multiclase de emociones en vietnamita en 7 categorias: Enjoyment, Sadness, Disgust, Anger, Fear, Surprise y Other.
- Produccion de probabilidades por clase mediante softmax sobre los logits, permitiendo umbrales de confianza personalizados.
- Optimizacion para inferencia en CPU con ONNX Runtime (provider `CPUExecutionProvider`).
- Consumo sencillo desde Hugging Face `transformers` y desde `onnxruntime`.
- Truncamiento a 128 tokens en los ejemplos de uso, adecuado para textos cortos de redes sociales.
- No se documentan capacidades de generacion de texto, tool calling, function calling, agentes, vision, audio ni razonamiento multi-paso, al tratarse de un modelo discriminativo.

## Casos de uso
- Monitorizacion de salud mental en redes sociales: el modelo clasifica publicaciones en siete emociones, lo que permite agregar indicadores de tristeza o miedo por usuario o tema y construir alertas tempranas en plataformas de apoyo psicologico.
- Moderacion y triaje de comentarios: al detectar Disgust o Anger con probabilidad alta, un sistema de moderacion puede priorizar revision humana de comentarios antes de su publicacion.
- Analisis de opinion de marca en vietnamita: agregando predicciones sobre menciones de producto se obtiene una distribucion emocional por campaña sin necesidad de modelos generativos costosos.
- Investigacion en NLP social: como baseline reproducible con test leak-free de UIT-VSMEC, sirve para comparar tecnicas de fine-tuning, cuantizacion o aumento de datos en vietnamita.
- Clasificacion desplegada en servidor CPU: con ONNX FP32 a 132,19 ms de latencia media y 7,6 req/s por proceso de 4 hilos, encaja en backends de bajo presupuesto sin GPU.
- Enrutamiento de encuestas y feedback: textos abiertos de usuarios pueden etiquetarse automaticamente por emocion para alimentar dashboards de satisfaccion.
- Preprocesado para pipelines generativos: las etiquetas emocionales pueden condicionar respuestas de un LLM o priorizar casos en un sistema de atencion al cliente en vietnamita.

## Benchmarks y rendimiento
Resultados declarados por el autor (no verificados por terceros) sobre el test oficial de UIT-VSMEC, 693 muestras, sin fuga de datos:

| Metrica | Baseline `visolex/phobert-emotion` | `v1.2` (PyTorch / ONNX FP32) | Delta |
|---|---|---|---|
| Accuracy | 61,18% | 64,07% | +2,89% |
| Macro F1 | 58,45% | 61,31% | +2,86% |
| Weighted F1 | 60,96% | 64,18% | +3,22% |

F1 por clase en el mismo test:

| Clase (support) | Baseline | `v1.2` | Delta F1 |
|---|---|---|---|
| Enjoyment (193) | 70,47% | 71,31% | +0,84% |
| Sadness (116) | 69,41% | 70,00% | +0,59% |
| Disgust (132) | 55,41% | 62,73% | +7,32% |
| Anger (40) | 44,44% | 42,25% | -2,19% |
| Fear (46) | 65,38% | 68,82% | +3,44% |
| Surprise (37) | 53,57% | 57,14% | +3,57% |
| Other (129) | 50,46% | 56,94% | +6,48% |

Rendimiento ONNX en CPU (4 hilos, 693 muestras):

| Formato | Tamano en disco | Latencia media / P95 | Throughput | Accuracy | Macro F1 | Weighted F1 |
|---|---|---|---|---|---|---|
| PyTorch FP32 | 515,02 MB | 183,07 / 195,24 ms | 5,5 req/s | 64,07% | 61,31% | 64,18% |
| ONNX FP32 (recomendado) | 515,26 MB | 132,19 / 167,50 ms | 7,6 req/s | 64,07% | 61,31% | 64,18% |
| ONNX INT8 | 129,56 MB | 155,06 / 222,17 ms | 6,4 req/s | 61,04% | 59,39% | 61,47% |

## Requisitos de hardware
- VRAM estimada: practicamente nula si se ejecuta en CPU; en GPU, unos 0,5 GB para pesos FP32 (515 MB) mas memoria de activaciones.
- GPU recomendadas: no hay recomendacion explicita del autor; el modelo esta optimizado para CPU. Cualquier GPU consumer (por ejemplo, GTX/RTX con 4 GB o mas) puede alojarlo, pero el cuello de botella sera el coste de inferencia, no la memoria.
- Cabe con holgura en GPU consumer, incluso en modelos de gama baja, y por supuesto en A100, H100 o T4.
- Opciones de despliegue: ONNX Runtime con `CPUExecutionProvider` (recomendado por el autor), PyTorch con `transformers`, y conversiones estandar a otros runtimes ONNX. No se documentan integraciones especificas con vLLM, TGI ni Ollama (el modelo es clasificador, no generativo).
- Latencia y throughput declarados: 132,19 ms de latencia media y 7,6 req/s con ONNX FP32 en CPU de 4 hilos; 183,07 ms y 5,5 req/s en PyTorch; 155,06 ms y 6,4 req/s en ONNX INT8.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Accuracy en UIT-VSMEC test | Macro F1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `huyleit/phobert-emotion-social` v1.2 | 135.003.655 | No declarado; uso a 128 tokens | 64,07% | 61,31% | MIT | Hugging Face (safetensors, ONNX) |
| `visolex/phobert-emotion` | no disponible en la informacion proporcionada | no disponible | 61,18% | 58,45% | no disponible | Hugging Face |
| Otros fine-tunes de PhoBERT-base-v2 sobre UIT-VSMEC | no disponible | no disponible | no disponible | no disponible | no disponible | Hugging Face |

La comparacion cuantitativa solo es posible frente a la baseline `visolex/phobert-emotion`, sobre el mismo test de 693 muestras. No se han identificado en la informacion disponible otros modelos con resultados comparables.

## Limitaciones y advertencias
- Ambito limitado al vietnamita; no hay soporte declarado para otros idiomas ni mezcla de idiomas.
- Ventana de contexto no documentada; los ejemplos truncan a 128 tokens, por lo que textos largos o hilos completos pueden perder informacion relevante.
- Accuracy absoluta moderada (64,07%) y rendimiento desigual por clase: en Anger baja respecto a la baseline (-2,19% en F1) y las clases Fear, Surprise y Other rondan el 57-69%, lo que sugiere alta confusion en emociones minoritarias.
- Los resultados son declarados por el autor y no figuran verificados en el model-index; deben tratarse con cautela.
- La cuantizacion INT8 reduce Macro F1 un 1,92%, con una caida de 6,04% en Sadness; no se recomienda para produccion segun el propio autor.
- No se documentan sesgos demograficos ni de dominio; el entrenamiento con texto social vietnamita puede sesgar las predicciones hacia registros coloquiales y jovenes.
- Riesgo de falsos positivos en emociones sensibles (Sadness, Fear) si se usa para alertas de salud mental sin revision humana.
- Licencia MIT, sin restricciones de uso comercial identificadas; aun asi, el autor no ofrece garantias sobre la idoneidad clinica del modelo.
- El repositorio ocupa 4,9 GB, desproporcionado frente a un modelo de 135 M de parametros, probablemente por artefactos duplicados; conviene descargar solo el fichero necesario.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/huyleit/phobert-emotion-social
- Dataset de entrenamiento: https://huggingface.co/datasets/huyleit/vietnamese-social-emotion
- Modelo base: https://huggingface.co/vinai/phobert-base-v2
- Baseline comparada: https://huggingface.co/visolex/phobert-emotion
- Repositorio del proyecto SE121 - Social Media with Mental Health Awareness: no disponible en la informacion proporcionada
- Paper de PhoBERT: no disponible en la informacion proporcionada
- Paper de UIT-VSMEC: no disponible en la informacion proporcionada
