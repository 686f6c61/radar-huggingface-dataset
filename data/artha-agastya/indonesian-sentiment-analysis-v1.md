# artha-agastya/indonesian-sentiment-analysis-v1

## Resumen

Indonesian Sentiment Analysis v1 es un clasificador de sentimiento en indonesio desarrollado por artha-agastya, afinado a partir de IndoBERT-base y exportado a ONNX para despliegue en dispositivos de borde (edge). Clasifica textos en tres etiquetas —negative, neutral y positive— y esta pensado para escenarios donde el coste computacional y la latencia importan, como analisis de resenas, monitorizacion de redes sociales o procesamiento local sin acceso a GPU de datacenter.

El modelo tiene aproximadamente 110 millones de parametros (124,4 millones segun los metadatos del Hub) y se ha afinado sobre 50.000 muestras del conjunto `carant-ai/indonesian_sentiment_dataset` durante 3 epocas. Su relevancia actual radica en que combina un encoder BERT estandar con un artefacto ONNX (opset 14, ~498 MB) y una licencia MIT permisiva, lo que facilita su integracion en pipelines de produccion y en entornos con recursos limitados.

Se publica en el Hub con el identificador `artha-agastya/indonesian-sentiment-analysis-v1`, acompanado de pesos en safetensors para PyTorch, el export ONNX, un servidor FastAPI de referencia y un Dockerfile en el repositorio del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | IndoBERT-base (transformer encoder BERT) |
| Parametros totales | ~110 M (124.443.651 segun metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 tokens en el ejemplo de inferencia (max_length=128); no se especifica la longitud maxima arquitectonica |
| Tipos de cuantizacion | no disponible (se distribuye en safetensors y ONNX sin cuantizar; el export ONNX es opset 14) |
| Idiomas soportados | indonesio (id) |
| Licencia | MIT |
| Formato de pesos | safetensors (PyTorch), ONNX (opset 14), tokenizer.json / tokenizer_config.json |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de IndoBERT-base, un transformer encoder de tipo BERT con cabeza de clasificacion de secuencias (`AutoModelForSequenceClassification`) y tres clases de salida. Se entreno durante 3 epocas con un batch size de 16, learning rate 2e-5 y longitud maxima de 128 tokens sobre 50.000 muestras del dataset `carant-ai/indonesian_sentiment_dataset`. No se documenta en la informacion disponible si se aplico tecnicas de RLHF, DPO u otro ajuste posterior, ni la composicion detallada del dataset.

La innovacion practica del proyecto es la exportacion a ONNX (opset 14) con un flujo reproducible: el script `fine_tune.py` incluye la bandera `--export-onnx` para generar directamente `sentiment.onnx`, y el repositorio aporta un servidor FastAPI y un Dockerfile para servir el modelo. El repo pesa 1,0 GB porque incluye tanto los pesos PyTorch como el artefacto ONNX y los ficheros del tokenizer.

## Capacidades

- Clasificacion de texto en tres clases: negative (0), neutral (1) y positive (2).
- Inferencia en PyTorch mediante `transformers` y en ONNX Runtime con `onnxruntime`.
- Pensado para despliegue en edge: el export ONNX permite ejecutar en CPU sin necesidad de GPU.
- Servidor de inferencia HTTP listo para usar (FastAPI, endpoint `/predict`).
- Empaquetado Docker para despliegue reproducible.
- Procesamiento de textos cortos (hasta 128 tokens en los ejemplos publicados).
- No soporta tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido (etiquetas think no aplicables; es un clasificador, no un modelo generativo).
- No es multilingue: unicamente indonesio.

## Casos de uso

- Analisis de resenas de productos en comercio electronico: clasificar resenas en positivo, negativo o neutro para alimentar dashboards de satisfaccion; el modelo cabe en CPU y el formato ONNX reduce el coste de inferencia en lotes.
- Monitorizacion de redes sociales en indonesio: procesar menciones y comentarios en tiempo casi real desde un contenedor Docker con el servidor FastAPI incluido, sin GPU.
- Moderacion de contenido y triaje de quejas: usar la clase negative como senal para enrutar tickets de soporte hacia agentes humanos; el umbral de confianza se obtiene de la softmax que devuelve el ejemplo ONNX.
- Procesamiento en el dispositivo (movil, IoT o edge box): el export ONNX de ~498 MB permite ejecutar inferencia local en entornos sin conectividad, ideal para aplicaciones que no pueden enviar texto a la nube por privacidad.
- Clasificacion dentro de pipelines de datos: integrar el modelo en un job batch que etiquete corpus indonesios (por ejemplo, para entrenar o filtrar otros modelos) usando `huggingface-cli download` y ONNX Runtime.
- Prototipado rapido de producto: el script `fine_tune.py` y el Dockerfile permiten reentrenar sobre un dominio concreto (resenas de un sector, encuestas) y recomponer el endpoint `/predict` en minutos.
- Analisis de encuestas de satisfaccion (NPS, CSAT) en indonesio: clasificar respuestas abiertas cortas (menos de 128 tokens) en las tres clases para agregar metricas por segmento.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados, `verified: false`), evaluados sobre `carant-ai/indonesian_sentiment_dataset`:

| Metrica | Valor |
|---|---|
| Accuracy | 0,812 |
| Macro F1 | 0,737 |
| Weighted F1 | 0,810 |

Rendimiento por clase:

| Etiqueta | Precision | Recall | F1 | Soporte |
|---|---|---|---|---|
| negative | 0,79 | 0,76 | 0,77 | 1.929 |
| neutral | 0,55 | 0,53 | 0,54 | 1.817 |
| positive | 0,89 | 0,91 | 0,90 | 6.254 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ni comparaciones con modelos alternativos en la model card.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Para un BERT-base de ~110 M parametros en fp32 se necesita aproximadamente 0,5 GB de memoria de inferencia; en ONNX Runtime CPU el requisito es RAM similar.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM (por ejemplo, GTX 1650, RTX 3060, T4, A100) es sobrada para este modelo; no se publican recomendaciones especificas del autor.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna; tambien funciona en CPU, que es el escenario principal dado el tag `edge`.
- Opciones de despliegue: ONNX Runtime (recomendado por el autor), PyTorch (`transformers`), servidor FastAPI del repositorio, Docker. No se mencionan vLLM, TGI ni llama.cpp en la informacion disponible.
- Latencia y throughput estimados: no disponible (no se publican mediciones).
- Tamano en disco: ~498 MB para el modelo y ~1,0 GB para el repositorio completo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| artha-agastya/indonesian-sentiment-analysis-v1 | ~110 M (124 M en Hub) | 128 tokens en ejemplos | Accuracy 0,812, Macro F1 0,737 | MIT | Hugging Face (safetensors + ONNX) |
| IndoBERT-base (indobenchmark/indobert-base-p1) | ~124 M | 512 tokens (BERT estandar) | no disponible | no disponible en esta busqueda | Hugging Face |
| XLM-RoBERTa-base | ~278 M | 512 tokens | no disponible en esta busqueda | MIT | Hugging Face |

No se dispone de datos publicados en la informacion proporcionada para comparar el rendimiento de este clasificador con otras alternativas de analisis de sentimiento en indonesio. IndoBERT-base figura como modelo base sobre el que se construye, pero no se aportan sus metricas en la ficha.

## Limitaciones y advertencias

- La clase neutral tiene un rendimiento bajo (F1 0,54, precision 0,55) y con soporte desequilibrado: 6.254 positivos frente a 1.817 neutros y 1.929 negativos. Los textos ambiguos tienden a clasificarse como positive o negative.
- Los resultados son autoinformados por el autor y no estan verificados (`verified: false`); no hay evaluacion externa ni independiente publicada.
- Monolingue (solo indonesio): no se ha validado en malayo, javanes ni otros idiomas cercanos, y probablemente presente degradacion en dominios no vistos.
- Longitud de contexto practica de 128 tokens en los ejemplos publicados: textos largos se truncan, lo que puede perder el sentimiento de resenas extensas.
- Riesgo de alucinacion no aplica como en un modelo generativo, pero si de calibracion: el modelo puede devolver alta confianza en predicciones incorrectas, especialmente en la clase neutral.
- Licencia MIT: permite uso comercial sin restricciones de atribucion mas alla del aviso de copyright, aunque el autor no documenta terminos adicionales sobre el dataset de entrenamiento.
- No se documenta la composicion del dataset (fuentes, dominios, posibles sesgos) ni si se realizo una limpieza de datos que evite fuga entre train y test.
- El servidor FastAPI y el Dockerfile del repositorio son referencias de despliegue sin certificacion de seguridad ni pruebas de carga publicadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/artha-agastya/indonesian-sentiment-analysis-v1
- Repositorio GitHub: https://github.com/arthaAgastya/indonesian-sentiment-edge
- Dataset de entrenamiento: https://huggingface.co/datasets/carant-ai/indonesian_sentiment_dataset
- Modelo base IndoBERT: no disponible en los enlaces facilitados
- Paper: no disponible
- Demo: no disponible
