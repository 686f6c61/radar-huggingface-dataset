# dangd123456/distilbert-emotion-hw2

## Resumen

distilbert-emotion-hw2 es un checkpoint de DistilBERT fine-tuneado para clasificación de emociones en textos cortos en inglés. Lo publica el usuario dangd123456 como entrega de un trabajo académico (HW2) y predice seis clases: sadness, joy, love, anger, fear y surprise. El modelo parte de distilbert-base-uncased y se entrena sobre la configuración `split` del dataset dair-ai/emotion.

Con 66.958.086 parámetros y un repositorio de 0,3 GB, es un modelo pequeño y ligero pensado para inferencia rápida en CPU o GPU de gama baja. No introduce innovaciones arquitectónicas: es un fine-tuning estándar de clasificación de secuencias con dos épocas de entrenamiento, learning rate 2e-5 y semilla 42.

Su relevancia es limitada y de carácter didáctico: sirve para reproducir un experimento de curso y como ejemplo de pipeline de clasificación de emociones, no como modelo de producción. La model card indica explícitamente que el uso previsto es la reproducción del trabajo académico y advierte sobre contexto ausente, emociones mixtas y etiquetas inconsistentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DistilBERT (transformer encoder destilado de BERT), cabeza de clasificación de secuencias |
| Parametros totales | 66.958.086 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (DistilBERT base admite hasta 512 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (inglés) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Modelo base | distilbert/distilbert-base-uncased |
| Dataset de entrenamiento | dair-ai/emotion (configuración `split`) |
| Tarea | text-classification (6 clases) |
| Tamano del repositorio | 0,3 GB |

## Arquitectura y entrenamiento

La arquitectura es DistilBERT, un transformer encoder de 6 capas obtenido por destilación de BERT-base, al que se añade una cabeza de clasificación sobre el token [CLS]. El modelo se inicializa desde distilbert-base-uncased y se fine-tunea para clasificación multiclase de seis emociones.

El entrenamiento se realizó durante dos épocas con learning rate 2e-5, semilla 42 y batch size de 8 por dispositivo, sobre la configuración `split` del dataset dair-ai/emotion. No se documenta el número total de tokens de entrenamiento, la composición exacta del dataset ni el uso de RLHF o DPO; en un fine-tuning de clasificación supervisada estos últimos no aplican. No se describen innovaciones técnicas adicionales (decodificación especulativa, atención lineal, etc.).

## Capacidades

- Clasificación de texto corto en inglés en seis categorías de emoción: sadness, joy, love, anger, fear y surprise.
- Salida de etiqueta y puntuación de confianza mediante el pipeline `text-classification` de Transformers.
- Inferencia rápida por el reducido tamaño del modelo (67 M de parámetros).
- No soporta generación de texto, razonamiento, código ni matemáticas: es exclusivamente un clasificador.
- No soporta tool calling ni function calling.
- No está orientado a agentes ni a razonamiento multi-paso.
- Capacidad multilingüe limitada al inglés.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Análisis de sentimiento y emoción en reseñas cortas: clasificar comentarios de usuarios en inglés en una de las seis emociones para agregar métricas de satisfacción por categoría.
- Moderación de comunidades: detectar mensajes con carga de anger o fear en foros y chats en inglés para priorizar revisión humana.
- Etiquetado asistido de datasets: preanotar textos cortos antes de una revisión manual, aprovechando la precisión reportada del 92,50 % en test.
- Investigación académica y docencia: reproducir el experimento de HW2 y comparar el efecto de hiperparámetros en la precisión de validación.
- Enrutamiento de tickets de soporte: clasificar la emoción del mensaje inicial para derivar casos de frustración o enfado a un agente humano.
- Prototipado rápido en CPU: integrar el clasificador en un servicio ligero con el pipeline de Transformers para demos y pruebas de concepto.
- Análisis de encuestas abiertas: procesar respuestas cortas en inglés y agrupar por emoción para informes exploratorios.

## Benchmarks y rendimiento

Resultados reportados por el autor en la model card:

| Metrica | Conjunto | Valor |
|---|---|---|
| Accuracy | Validación (2.000 ejemplos) | 93,90 % |
| F1 ponderado | Validación (2.000 ejemplos) | 93,88 % |
| Accuracy | Test (2.000 ejemplos) | 92,50 % |

No se han publicado resultados comparativos con otros modelos (MMLU, HumanEval, GSM8K no aplican a esta tarea) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en fp32; el repositorio completo ocupa 0,3 GB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) e incluso CPU es suficiente; no requiere A100 ni H100.
- Cabe en cualquier GPU consumer y en la mayoría de entornos sin GPU.
- Opciones de despliegue: pipeline de Transformers, TorchServe, ONNX Runtime, TGI y FastAPI con transformers; llama.cpp y Ollama no aplican de forma nativa a un clasificador DistilBERT.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño del modelo se espera latencia de milisegundos en GPU y decenas de milisegundos en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| distilbert-emotion-hw2 | 66,9 M | no disponible | Clasificación de emociones (6 clases) | no disponible | Hugging Face |
| distilbert-base-uncased-finetuned-sst-2-english | ~67 M | 512 tokens | Análisis de sentimiento binario | Apache 2.0 | Hugging Face |
| bhadresh-savani/distilbert-base-uncased-emotion | ~67 M | 512 tokens | Clasificación de emociones (6 clases) | no disponible | Hugging Face |
| roberta-base-go_emotions | ~125 M | 512 tokens | Clasificación de emociones (28 clases) | MIT | Hugging Face |

La comparación de rendimiento con estas alternativas no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Modelo de carácter académico: el uso previsto es la reproducción del trabajo de curso, no producción.
- Licencia no especificada, lo que impide confirmar si el uso comercial está permitido.
- Solo admite inglés; no se ha validado en otros idiomas.
- Sensible a contexto ausente y a emociones mixtas, según advierte la propia model card.
- Las etiquetas del dataset original son inconsistentes y contienen textos duplicados entre splits, lo que puede inflar las métricas reportadas.
- Riesgo de alucinación no aplica a la clasificación, pero sí de clasificaciones erróneas en textos ambiguos o muy cortos.
- Sin datos publicados sobre sesgos demográficos o de dominio.
- No hay información sobre cuantizaciones ni sobre rendimiento en dominios distintos al dataset de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dangd123456/distilbert-emotion-hw2
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- Dataset: https://huggingface.co/datasets/dair-ai/emotion
