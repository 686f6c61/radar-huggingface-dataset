# cxy6184/hw2-distilbert-emotion

## Resumen

hw2-distilbert-emotion es un clasificador de emociones en texto ingles construido mediante fine-tuning de DistilBERT-base-uncased. Lo publica el usuario cxy6184 en Hugging Face y su proposito es asignar una de seis etiquetas emocionales (sadness, joy, love, anger, fear, surprise) a fragmentos cortos de texto. El modelo resuelve el problema clasico de analisis de sentimiento a nivel emocional, mas granular que el analisis positivo/negativo.

Se trata de un ejercicio academico (el nombre "HW2" sugiere una tarea de curso) entrenado sobre 4.000 muestras del split de entrenamiento del dataset Emotion. Con 66.958.086 parametros y un repositorio de 0,3 GB, es un modelo ligero pensado para inferencia rapida en CPU o GPU de gama baja. La ventana de contexto practica es de 64 tokens, segun indica el autor para reproducir la evaluacion.

Su relevancia es limitada: no es un modelo de proposito general ni compite con los grandes LLM, sino una pieza pequena y especializada que puede integrarse como clasificador auxiliar en pipelines de moderacion, analisis de opiniones o enrutamiento de conversaciones. La licencia Apache 2.0 facilita su uso comercial sin restricciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilBERT, 6 capas) |
| Parametros totales | 66.958.086 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 64 tokens (recomendado por el autor para reproduccion) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion dinamica de PyTorch y ONNX) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de distilbert-base-uncased, un transformer encoder de 6 capas y 66 millones de parametros destilado de BERT-base. Sobre esa base se anade una cabeza de clasificacion con seis salidas (una por emocion) y se realiza un fine-tuning supervisado con entropia cruzada. No hay indicios de RLHF, DPO ni tecnicas de alineacion adicionales; es un ajuste clasico de clasificacion.

El conjunto de entrenamiento son 4.000 muestras del split de entrenamiento del dataset Emotion. El split de validacion se empleo para seleccionar el learning rate, fijado en 5e-05. No se especifican el numero de epocas, el tamano de batch ni la composicion exacta del dataset mas alla de su procedencia. La innovacion tecnica es nula: se trata de un fine-tuning estandar de un modelo pequeno, sin decodificacion especulativa ni mecanismos de atencion alternativos.

## Capacidades

- Clasificacion de texto en seis emociones: sadness, joy, love, anger, fear, surprise.
- Inferencia sobre fragmentos cortos de texto en ingles (hasta 64 tokens).
- Salida de probabilidades por clase mediante la cabeza de clasificacion, lo que permite umbrales y analisis de confianza.
- No soporta generacion de texto, razonamiento, codigo, matematicas ni vision.
- No soporta tool calling ni function calling.
- No esta disenado para agentes ni razonamiento multi-paso.
- Capacidad multilingue limitada al ingles.
- No dispone de modo thinking ni capacidades de audio.

## Casos de uso

- Moderacion de comentarios en comunidades: clasificar mensajes cortos en tiempo real para detectar anger o fear y priorizar revision humana, aprovechando el bajo coste de inferencia del modelo.
- Analisis de opiniones en redes sociales: etiquetar tuits o resenas breves en ingles con una de las seis emociones para agregar tendencias por producto o campana.
- Enrutamiento de tickets de soporte: usar la emocion detectada (por ejemplo, anger) para escalar automaticamente incidencias a un agente humano o a un flujo prioritario.
- Investigacion en psicologia computacional: procesar corpus de texto corto en ingles y obtener distribuciones emocionales para estudios cuantitativos, dado que el modelo es ligero y reproducible.
- Etiquetado asistido de datasets: pre-anotar grandes volumenes de texto corto y reducir el trabajo manual de anotadores, con revision posterior.
- Filtrado previo en pipelines de NLP: actuar como primera etapa de un sistema mayor que solo envia a un LLM los textos con carga emocional relevante, ahorrando coste computacional.
- Analisis de encuestas abiertas: clasificar respuestas cortas de clientes en ingles para segmentar por emocion y complementar metricas de satisfaccion.

## Benchmarks y rendimiento

Los unicos datos publicados por el autor en la model card son los siguientes, medidos sobre el split de test del dataset Emotion:

| Metrica | Valor |
|---|---|
| Accuracy (test) | 86,45 % |
| F1 ponderado (test) | 85,14 % |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ni comparaciones con otros modelos en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,27 GB solo para pesos; en la practica menos de 1 GB incluyendo activaciones y overhead del runtime.
- Cabe holgadamente en cualquier GPU consumer: GTX 1060, RTX 3060, RTX 4090, e incluso en CPU.
- GPU recomendadas para alto throughput: T4, L4 o A10G son suficientes; A100 y H100 no aportan ventaja significativa para este tamano.
- Despliegue posible con transformers (pipeline de text-classification), ONNX Runtime, TorchScript, vLLM (soporte limitado para clasificadores), TGI y llama.cpp no aplica (no es un modelo generativo GGUF).
- Latencia estimada: del orden de milisegundos por muestra en GPU y decenas de milisegundos en CPU para lotes pequenos; no se dispone de cifras oficiales de throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hw2-distilbert-emotion | 66,9 M | 64 tokens | Clasificacion de 6 emociones | Apache 2.0 | Hugging Face |
| distilbert-base-uncased-finetuned-sst-2-english | 66,9 M | 512 tokens | Sentimiento positivo/negativo | Apache 2.0 | Hugging Face |
| bhadresh-savani/distilbert-base-uncased-emotion | 66,9 M | 512 tokens | Clasificacion de 6 emociones | Apache 2.0 | Hugging Face |
| j-hartmann/emotion-english-distilroberta-base | 82,1 M | 512 tokens | Clasificacion de 7 emociones | MIT | Hugging Face |

La comparativa se basa en caracteristicas publicas de esos modelos; no se dispone de resultados de benchmarks comparativos directos en la informacion proporcionada. El modelo de este analisis destaca por su ventana de contexto reducida (64 tokens) frente a los 512 de las alternativas, lo que limita su uso a fragmentos muy cortos.

## Limitaciones y advertencias

- Entrenado solo con 4.000 muestras, lo que puede provocar sobreajuste y menor robustez fuera de dominio.
- Ventana de contexto de 64 tokens: textos mas largos se truncan y pierden informacion.
- Solo ingles; no funciona correctamente con texto en castellano u otros idiomas.
- El sarcasmo, las emociones mixtas y las entradas fuera de dominio reducen la precision, segun advierte el propio autor.
- Riesgo de alucinacion no aplica en sentido generativo, pero si de clasificaciones erroneas con alta confianza.
- Sesgos potenciales derivados del dataset Emotion, cuya composicion y balance de clases no se detalla.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte.
- Modelo academico con 0 descargas y 0 likes en el momento de la consulta: no ha sido validado por la comunidad.
- No apto para produccion critica sin una evaluacion propia sobre el dominio objetivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cxy6184/hw2-distilbert-emotion
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- Dataset Emotion (referenciado en la model card): https://huggingface.co/datasets/emotion
