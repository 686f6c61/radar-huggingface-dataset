# bhanuprakashg/distilbert-base-uncased-banking77-intent

## Resumen

DistilBERT Banking77 Intent Classifier es un modelo de clasificación de texto desarrollado por el usuario independiente bhanuprakashg. Consiste en un DistilBERT base (67 millones de parámetros) ajustado por completo sobre el conjunto de datos público PolyAI/banking77 para clasificar mensajes de clientes bancarios en una de 77 intenciones predefinidas, como `card_arrival`, `transaction_charged_twice`, `pin_blocked` o `lost_or_stolen_card`. Su propósito es servir como primer paso de enrutamiento en sistemas de atención al cliente, chatbots bancarios o pipelines de triaje de tickets.

El modelo destaca por su eficiencia: con 67 millones de parámetros se ejecuta en CPU de portátil con una latencia de aproximadamente 7 ms por decisión, sin coste de inferencia asociado. El autor lo presenta explícitamente como una alternativa práctica frente a LLMs alojados en la nube para tareas de clasificación cerrada, donde un modelo pequeño ajustado supera en precisión y coste a modelos generativos en modo zero-shot.

La relevancia actual del modelo es doble: por un lado, demuestra que para tareas de clasificación con un espacio de etiquetas fijo y bien definido, un encoder pequeño ajustado sigue siendo competitivo frente a alternativas generativas; por otro, su licencia Apache 2.0 y su reducido tamaño lo hacen desplegable en entornos con recursos limitados o requisitos de privacidad estrictos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilBERT, destilación de BERT) |
| Parametros totales | 67.012.685 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (límite de DistilBERT); entrenado con max_length 128 |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compatible con transformers) |

## Arquitectura y entrenamiento

El modelo es un DistilBERT base completamente ajustado (full fine-tune) para clasificación de secuencias con 77 clases de salida. DistilBERT es un transformer encoder de 6 capas obtenido por destilación de conocimiento de BERT base, con 67 millones de parámetros y una ventana máxima de 512 tokens. La cabeza de clasificación se inicializa para las 77 intenciones del dataset Banking77.

El entrenamiento se realizó sobre el split de train de PolyAI/banking77 (9.002 ejemplos), con una división estratificada 90/10 para validación (1.001 ejemplos). La configuración fue: 3 épocas, learning rate 5e-5, batch size 16, max length 128, weight decay 0.01, semilla 42, precisión fp32 y el `Trainer` de Hugging Face. El entrenamiento completo llevó aproximadamente 2 minutos en un Apple M4 Pro (MPS). El autor señala que un primer intento con solo 2.250 ejemplos y 1 época alcanzó únicamente un 15,7 % de accuracy, por lo que recomienda usar el dataset completo si se reentrena. No se menciona uso de RLHF, DPO ni técnicas de alineación adicionales; es un ajuste supervisado estándar con entropía cruzada.

## Capacidades

- Clasificación de intención en 77 categorías bancarias predefinidas (por ejemplo, `card_arrival`, `transaction_charged_twice`, `pin_blocked`, `lost_or_stolen_card`).
- Predicción con puntuaciones de confianza por clase, lo que permite umbrales de rechazo para mensajes fuera de dominio.
- Soporte de top-k predicciones (`top_k=3`) para desambiguación entre intenciones cercanas.
- Procesamiento por lotes (`batch_size=32`) para clasificación masiva de tickets.
- Inferencia en CPU con latencia de milisegundos, apta para despliegue en dispositivos sin GPU.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento. Es exclusivamente un clasificador de texto.
- Capacidad multilingüe limitada al inglés; no se ha entrenado ni evaluado en otros idiomas.

## Casos de uso

- Enrutamiento automático de tickets de soporte bancario: el modelo clasifica cada mensaje entrante en una de las 77 intenciones y lo dirige al equipo o flujo correspondiente, con una latencia de 7 ms que permite procesar colas de miles de tickets en segundos.
- Primer paso de un chatbot de atención al cliente: dado un mensaje del usuario, el modelo identifica la intención y activa el flujo de diálogo adecuado, reduciendo la necesidad de un LLM generativo en la fase de clasificación.
- Triaje de correos y mensajes en centros de contacto: clasificación por lotes de grandes volúmenes de comunicaciones para priorizar incidencias como cargos duplicados o tarjetas perdidas.
- Filtrado y derivación a agentes humanos: usando la puntuación de confianza, los mensajes con baja certeza o fuera de las 77 categorías se derivan a un humano o a un modelo mayor, evitando errores de clasificación forzada.
- Baseline para evaluación de modelos mayores: el autor lo propone explícitamente como referencia al comparar LLMs o encoders más grandes en tareas de clasificación bancaria.
- Análisis de motivos de contacto: agregación de las intenciones predichas sobre un histórico de conversaciones para identificar los temas más frecuentes y priorizar mejoras en productos o documentación.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse en CPU local sin llamadas a APIs externas, permite clasificar datos financieros sensibles sin salir de la infraestructura propia.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el split de test oficial de Banking77 (3.080 ejemplos), evaluados una vez tras el entrenamiento:

| Métrica | Valor |
|---|---|
| Accuracy | 91,85 % |
| Macro F1 | 0,9186 |

Comparativa con otros modelos publicados en Banking77 (puntuaciones según cada model card, no reejecutadas por el autor; diferencias inferiores a 1 punto se consideran ruido):

| Modelo | Parámetros | Accuracy / F1 |
|---|---|---|
| Este modelo (DistilBERT full fine-tune) | 67M | 91,85 % acc, 0,9186 macro-F1 |
| takuphilchan/banking77-distilbert | 67M | 86,6 % acc, 0,860 F1 |
| philschmid/DistilBERT-Banking77 | 67M | 91,99 % acc |
| nickprock/distilbert-base-uncased-banking77-classification | 67M | 92,4 % acc |
| optimum/distilbert-base-uncased-finetuned-banking77 | 67M | 92,5 % acc |
| philschmid/BERT-Banking77 | 110M | 92,64 % acc |
| philschmid/RoBERTa-Banking77 | 125M | 93,51 % acc |
| sukhrobnurali/modernbert-base-banking77 | 150M | 93,99 % acc |
| rajo0113/banking77-llama-1b-lora (Llama 1B + LoRA) | 1B | ~90,2 % acc |

Comparativa del autor frente a LLMs alojados en 600 filas del test (una ejecución por modelo y fila):

| Sistema (600 filas) | Accuracy | Tiempo por decisión | Coste por 1.000 |
|---|---|---|---|
| Este modelo (67M) | 0,922 | 7 ms en CPU de portátil | ninguno |
| Gemini 3.8 Flash, zero-shot | 0,807 | 4,0 s | 1,81 $ |
| Gemini 3.5 Flash-Lite, zero-shot | 0,752 | 0,4 s | 0,18 $ |
| Claude Haiku 4.5, zero-shot | 0,735 | 0,4 s | 0,63 $ |
| GPT-5.4 mini, zero-shot | 0,723 | 0,6 s | 0,36 $ |
| GPT-5.4 nano, zero-shot | 0,707 | 0,5 s | 0,10 $ |

El autor advierte que esta comparación es fine-tuned frente a zero-shot, que un baseline TF-IDF más regresión logística (0,905) también supera a los LLMs alojados, y que entre pares ajustados el modelo queda en la media (un BERT de 110M alcanza 0,930). Con 77 ejemplos etiquetados en el prompt (300 filas), los LLMs mejoran entre 4 y 7 puntos; el mejor (Gemini 3.8 Flash) llega a 0,883 frente a 0,927 de este modelo en las mismas filas (p emparejado = 0,035).

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (67M parámetros, aproximadamente 268 MB de pesos); en fp16 alrededor de 134 MB.
- GPU recomendadas: no requiere GPU; funciona en CPU. Cualquier GPU consumer (GTX 1060, RTX 3060, RTX 4090) lo ejecuta sobradamente.
- Cabe en cualquier GPU consumer e incluso en CPU de portátil; el autor reporta 7 ms por decisión en CPU de portátil.
- Opciones de despliegue: transformers (pipeline de text-classification), Text Embeddings Inference (tag `text-embeddings-inference`), endpoints compatibles; al no publicarse pesos GGUF, llama.cpp y Ollama no son opciones directas sin conversión.
- Latencia y throughput: 7 ms por decisión en CPU de portátil según el autor; el procesamiento por lotes con `batch_size=32` permite throughput elevado en CPU. No se publican cifras de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Accuracy Banking77 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo | 67M | 512 tokens | 91,85 % | Apache 2.0 | Hugging Face |
| philschmid/BERT-Banking77 | 110M | 512 tokens | 92,64 % | no disponible en la información | Hugging Face |
| philschmid/RoBERTa-Banking77 | 125M | 512 tokens | 93,51 % | no disponible en la información | Hugging Face |
| sukhrobnurali/modernbert-base-banking77 | 150M | 8.192 tokens (ModernBERT) | 93,99 % | no disponible en la información | Hugging Face |

Frente a los encoders mayores, este modelo pierde entre 0,8 y 2,1 puntos de accuracy a cambio de un tamaño entre 1,6 y 2,2 veces menor y una latencia muy baja en CPU. Frente a los LLMs alojados en zero-shot, gana entre 11 y 21 puntos de accuracy con coste cero de inferencia, aunque la comparación no es del todo justa al tratarse de un modelo ajustado.

## Limitaciones y advertencias

- El modelo siempre devuelve una de las 77 intenciones, incluso ante mensajes fuera de dominio; es imprescindible usar la puntuación de confianza para rechazar o derivar entradas dudosas.
- Solo soporta inglés; mensajes en otros idiomas producirán clasificaciones poco fiables.
- Ventana de contexto de 512 tokens (entrenado con 128), adecuada para mensajes cortos de cliente pero no para documentos largos.
- No es estado del arte: queda por debajo de BERT, RoBERTa y ModernBERT en accuracy dentro del mismo dataset.
- El autor advierte que el split de test se consultó dos veces (una variante de 5 épocas alcanzó 92,08 %), por lo que las cifras pueden estar ligeramente optimistas.
- El modelo card incluye un descargo indicando que es investigación personal, que los resultados son experimentales y solo para investigación y educación, y que se proporciona "tal cual" sin garantía; no es asesoramiento legal, financiero ni de cumplimiento.
- Licencia Apache 2.0 permite uso comercial, pero el descargo del autor y la ausencia de validación en producción recomiendan evaluar el modelo en el dominio concreto antes de desplegarlo.
- Riesgo de sesgo heredado de DistilBERT base y del dataset Banking77, que puede no representar la distribución real de mensajes de todos los clientes bancarios.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí de clasificación errónea con alta confianza en intenciones ambiguas o mensajes que mezclan varias peticiones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bhanuprakashg/distilbert-base-uncased-banking77-intent
- Dataset Banking77: https://huggingface.co/datasets/PolyAI/banking77
- Benchmark del autor (dataset): https://huggingface.co/datasets/bhanuprakashg/banking77-small-vs-large-benchmark
- Benchmark del autor (Kaggle): https://www.kaggle.com/benchmarks/tasks/bhanuprakash4499/banking77-intent-bench/1
- Paper de DistilBERT: https://arxiv.org/abs/1910.01108
- Paper de Banking77 (referencia arXiv 2003.04807): https://arxiv.org/abs/2003.04807
