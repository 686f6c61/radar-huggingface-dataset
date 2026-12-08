# Ebbad73/jazbaat-xlmr-roman-urdu-emotion

## Resumen

Jazbaat es un modelo de clasificación de emociones en roman urdu (urdu escrito con caracteres latinos), la variante que millones de hablantes de Pakistán usan a diario en WhatsApp, Twitter/X y SMS. Lo desarrolla Ebbad Ur Rehman en la Universidad COMSATS de Islamabad (campus de Lahore) como proyecto del curso ML Fundamentals, y se publica bajo licencia MIT. El modelo resuelve un problema de nicho pero muy real: la mayoría de herramientas de análisis de sentimiento no cubren texto code-mixed urdu-inglés escrito en alfabeto latino.

Técnicamente es un fine-tuning de XLM-RoBERTa-base (278 millones de parámetros) sobre el corpus RUEmoCorp, con 27.914 muestras anotadas manualmente en 7 clases de emoción (anger, disgust, fear, happy, neutral, sad, surprise). La longitud de entrada está limitada a 128 tokens, suficiente para mensajes cortos de redes sociales, y el entrenamiento se completó en unos 45 minutos sobre una GPU T4 de Google Colab.

Su relevancia actual es doble: por un lado, demuestra que un modelo base multilingüe bien ajustado con un dataset pequeño y limpio puede alcanzar un 96,6 % de accuracy en una tarea de baja resource; por otro, cubre un hueco práctico para equipos que analizan feedback de usuarios paquistaníes en fintech, telecomunicaciones o e-commerce. No es un modelo generativo ni conversacional: es un clasificador cerrado de 7 etiquetas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa-base) |
| Parametros totales | 278.049.031 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 128 tokens |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32; admite cuantización estándar vía transformers/bitsandbytes) |
| Idiomas soportados | Roman urdu (urdu en alfabeto latino) con mezcla de inglés; urdu formal y texto puramente inglés fuera de alcance |
| Licencia | MIT |
| Formato de pesos | safetensors (repo de 1,1 GB, incluye también artefactos joblib) |

## Arquitectura y entrenamiento

El modelo es un XLM-RoBERTa-base con una cabeza de clasificación de secuencias de 7 salidas. XLM-RoBERTa es un encoder transformer multilingüe preentrenado con enmascarado de tokens sobre corpus multilingües; el fine-tuning añade una capa lineal sobre el token [CLS] para mapear la representación a las 7 emociones. No hay decodificador, ni mecanismo de generación, ni atención lineal: es un clasificador discriminativo puro.

El entrenamiento usó el dataset RUEmoCorp (28.002 mensajes, 27.914 tras deduplicar y eliminar vacíos), dividido de forma estratificada en 80/10/10 (22.331 / 2.792 / 2.791). Se aplicó AdamW con learning rate 2e-5, warmup lineal de 100 pasos, weight decay 0,01, batch size 32, 5 épocas y max_length 128, seleccionando el mejor checkpoint por macro F1 en validación. No se menciona RLHF, DPO ni técnicas de decodificación especulativa, lógicamente por tratarse de un clasificador. La innovación principal es de dominio: adaptar un encoder multilingüe a una variante ortográfica no estandarizada (roman urdu) sin vocabulario específico.

## Capacidades

- Clasificación de texto en 7 emociones discretas: happy, sad, anger, fear, disgust, surprise y neutral.
- Devuelve distribución de probabilidad sobre las 7 clases (softmax), lo que permite umbrales y análisis de confianza.
- Manejo de texto code-mixed urdu-inglés, frecuente en redes sociales paquistaníes.
- Procesamiento de mensajes cortos de hasta 128 tokens (tuits, mensajes de WhatsApp, comentarios de YouTube).
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene modo thinking, visión ni audio.
- Capacidad multilingüe limitada: el modelo base es multilingüe, pero el fine-tuning está orientado a roman urdu; el rendimiento en otros idiomas no está documentado.

## Casos de uso

- Análisis de sentimiento en redes sociales paquistaníes: procesar lotes de tuits o comentarios de YouTube en roman urdu y agregar la distribución emocional por período o tema; el modelo clasifica cada mensaje en una de 7 emociones con alta precisión reportada.
- Monitorización de atención al cliente en WhatsApp: integrar el clasificador en un pipeline que etiquete los mensajes entrantes de usuarios paquistaníes y derive automáticamente los casos de anger o disgust a un agente humano, usando las probabilidades para priorizar.
- Análisis de feedback en e-commerce y fintech: clasificar reseñas y tickets de soporte escritos en roman urdu para detectar insatisfacción (sad, anger, disgust) y alimentar dashboards de experiencia de cliente.
- Investigación en NLP de bajos recursos: usar el modelo como baseline o como componente de anotación asistida en estudios sobre code-mixing urdu-inglés y variantes ortográficas no estandarizadas.
- Moderación de comunidades online: detectar mensajes con carga emocional negativa (anger, disgust) en foros y grupos, siempre con revisión humana dado el riesgo de falsos positivos por sarcasmo.
- Enriquecimiento de datasets: pre-etiquetar grandes volúmenes de texto roman urdu para revisión posterior por anotadores, reduciendo el coste de anotación manual en corpus de emoción.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente):

| Modelo | Test accuracy | Macro F1 |
|---|---|---|
| XLM-RoBERTa-base (este modelo) | 96,6 % | 96,5 % |
| DistilBERT multilingüe | 93,1 % | 92,8 % |
| TF-IDF + regresión logística | 91,9 % | 91,7 % |

Rendimiento por clase en el conjunto de test:

| Emoción | Precision | Recall | F1 | Support |
|---|---|---|---|---|
| anger | 0,973 | 0,971 | 0,972 | 457 |
| disgust | 0,941 | 0,952 | 0,946 | 376 |
| fear | 0,978 | 0,964 | 0,971 | 390 |
| happy | 0,981 | 0,986 | 0,983 | 492 |
| neutral | 0,942 | 0,952 | 0,947 | 420 |
| sad | 0,976 | 0,968 | 0,972 | 374 |
| surprise | 0,956 | 0,955 | 0,956 | 282 |

El F1 ponderado reportado es 96,6 %. Las clases con peor rendimiento son disgust (0,946) y neutral (0,947), coherente con la confusión documentada entre anger y disgust.

## Requisitos de hardware

- VRAM para inferencia en fp32: aproximadamente 1,1 GB de pesos más overhead de activaciones; con batch pequeño cabe holgadamente en 2 GB.
- VRAM en fp16: alrededor de 550 MB de pesos, ejecutable en cualquier GPU consumer moderna.
- GPU recomendadas: cualquier GPU con al menos 4 GB (GTX 1650, RTX 3050, RTX 4090, T4, A100, H100); el modelo es sobredimensionado para GPUs de gama alta.
- Cabe en GPU consumer sin problema; también puede ejecutarse en CPU con latencias aceptables para lotes pequeños.
- Opciones de despliegue: transformers pipeline, TorchServe, FastAPI + transformers, ONNX Runtime, y cuantización vía bitsandbytes o dynamic quantization de PyTorch. No hay GGUF publicado, por lo que llama.cpp/Ollama requerirían conversión manual.
- Latencia y throughput: no disponibles de forma oficial; por el tamaño (278 M de parámetros) se espera un throughput de cientos a miles de inferencias por segundo en GPU para secuencias de 128 tokens, y decenas por segundo en CPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Jazbaat XLM-R roman urdu | 278 M | 128 tokens | 7 emociones, roman urdu | MIT | Hugging Face |
| DistilBERT multilingüe (baseline del autor) | ~135 M | 512 tokens | Clasificación genérica | Apache 2.0 | Hugging Face |
| XLM-RoBERTa-base sin fine-tuning | 278 M | 512 tokens | Representaciones multilingües | MIT | Hugging Face |
| Modelos de emoción en urdu formal (Nastaliq) | variable | variable | Emoción en urdu formal | variable | Hugging Face |

El baseline TF-IDF + regresión logística del autor (91,9 % accuracy) y DistilBERT multilingüe (93,1 %) son las únicas comparaciones numéricas publicadas. No se dispone de comparaciones con modelos especializados en emoción en roman urdu de otros autores en la información proporcionada.

## Limitaciones y advertencias

- Ortografía no estandarizada: el roman urdu no tiene norma, y el modelo puede fallar con variantes regionales o poco frecuentes (el autor cita khush/khushh como ejemplo de variación cubierta).
- Sarcasmo: los mensajes sarcásticos se clasifican mal con frecuencia, cayendo en la clase positiva o negativa equivocada.
- Confusión anger/disgust: la model card trunca la explicación, pero el F1 más bajo en disgust sugiere solapamiento entre ambas clases.
- Fuera de alcance: urdu formal en escritura Nastaliq, texto puramente inglés, detección de odio, clasificación de intención y cualquier tarea distinta de las 7 emociones.
- Uso de alto riesgo: no apto para triaje de salud mental, decisiones legales o policiales sin revisión humana experta.
- Contexto limitado a 128 tokens: mensajes largos se truncan, lo que puede perder la emoción dominante.
- Sesgos: el dataset procede de redes sociales paquistaníes y puede sobrerrepresentar ciertos registros; no se documentan análisis de sesgo demográfico.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantías ni soporte; los resultados de benchmarks son declarados por el autor y no verificados de forma independiente.
- El repo incluye artefactos joblib además de safetensors; conviene cargar el modelo vía transformers para evitar dependencias frágiles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ebbad73/jazbaat-xlmr-roman-urdu-emotion
- Dataset RUEmoCorp: https://huggingface.co/datasets/Khubaib01/RUEmoCorp
- Modelo base XLM-RoBERTa: https://huggingface.co/xlm-roberta-base
- Demo en Streamlit: https://jazbaat.streamlit.app/
- Código fuente: https://github.com/ebbad-dev/jazbaat
