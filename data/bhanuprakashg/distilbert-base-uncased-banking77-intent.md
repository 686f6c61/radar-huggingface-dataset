# bhanuprakashg/distilbert-base-uncased-banking77-intent

## Resumen

DistilBERT Banking77 Intent Classifier es un modelo de clasificación de texto en inglés desarrollado por el usuario bhanuprakashg, consistente en un `distilbert-base-uncased` afinado por completo sobre el conjunto de datos PolyAI/banking77. Su función es leer un mensaje de un cliente bancario y asignarlo a una de 77 intenciones predefinidas, como `card_arrival`, `transaction_charged_twice`, `pin_blocked` o `lost_or_stolen_card`. Resuelve el problema de enrutamiento automático de consultas en atención al cliente financiera, un paso previo habitual en cualquier chatbot o sistema de ticketing.

El modelo cuenta con 67.012.685 parámetros y un tamaño de repositorio de 0,3 GB, lo que lo sitúa en la categoría de encoders pequeños. Su ventana de contexto efectiva está limitada por la longitud máxima de entrenamiento de 128 tokens, suficiente para mensajes cortos de soporte. La relevancia actual reside en su bajo coste de inferencia: puede ejecutarse en CPU de portátil y se entrenó en unos dos minutos sobre un Apple M4 Pro.

La licencia Apache 2.0 permite uso comercial sin restricciones adicionales. No obstante, el autor advierte explícitamente de que no es un modelo de vanguardia: se sitúa entre 0,1 y 0,7 puntos por debajo de los mejores DistilBERT para esta tarea y entre 2 y 2,5 puntos por debajo de encoders mayores como RoBERTa o ModernBERT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilBERT, destilación de BERT-base) |
| Parametros totales | 67.012.685 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 tokens (longitud máxima de entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos en safetensors fp32; compatible con cuantización estándar de transformers) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un DistilBERT, es decir, un transformer encoder de 6 capas destilado de BERT-base, con 67 millones de parámetros. Sobre esta base se realizó un ajuste fino completo (full fine-tune) para clasificación de intenciones con 77 clases de salida. La cabeza de clasificación se entrena desde cero sobre las representaciones del encoder.

El entrenamiento utilizó el split de entrenamiento de PolyAI/banking77, con 9.002 ejemplos para entrenamiento y 1.001 para validación (partición estratificada 90/10). La configuración fue de 3 épocas, learning rate 5e-5, batch size 16, longitud máxima 128, weight decay 0,01, semilla 42, precisión fp32 y el `Trainer` de Hugging Face. Se ejecutó sobre Apple M4 Pro (MPS) en aproximadamente 2 minutos, con transformers 4.48.3 y torch 2.15. El autor señala que un primer intento con solo 2.250 ejemplos y 1 época alcanzó únicamente un 15,7% de accuracy, por lo que recomienda usar el conjunto completo si se reentrena. También se probó una variante de 5 épocas que alcanzó 92,08% en test pero no mejoró en validación, lo que implica que el split de test se consultó dos veces.

## Capacidades

- Clasificación de texto en 77 intenciones bancarias predefinidas, devolviendo la etiqueta y una puntuación de confianza.
- Predicción top-k con puntuaciones para cada clase (por ejemplo, top-3).
- Procesamiento por lotes de mensajes con `batch_size` configurable.
- Filtrado por umbral de confianza para derivar mensajes dudosos o fuera de dominio a un flujo humano o a una categoría "otro".
- Ejecución en CPU sin GPU, adecuada para entornos de bajos recursos.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión ni audio.
- Capacidad multilingüe limitada al inglés; no se ha entrenado ni evaluado en otros idiomas.

## Casos de uso

- Enrutamiento de tickets de soporte: el modelo clasifica cada mensaje entrante en una de las 77 intenciones y lo dirige al equipo o cola correspondiente, reduciendo la triage manual en centros de atención bancaria.
- Primer paso de un chatbot financiero: dado que devuelve una intención con puntuación, puede actuar como detector de intención antes de invocar un flujo conversacional específico, con umbral de confianza para derivar a humano.
- Filtrado y priorización de colas: mensajes con intenciones como `lost_or_stolen_card` o `compromised_card` pueden marcarse como prioritarios automáticamente.
- Análisis de volumen de consultas: agregar las intenciones predichas sobre grandes lotes de mensajes permite construir dashboards de motivos de contacto sin coste de GPU.
- Baseline para comparación de modelos: por su tamaño y velocidad, sirve como referencia rápida al evaluar encoders mayores o LLMs en la misma tarea.
- Clasificación en el borde o en dispositivos: al caber en CPU de portátil, puede desplegarse en entornos sin GPU o en arquitecturas serverless de bajo coste.
- Detección de mensajes fuera de dominio: con umbral de confianza en torno a 0,7, el modelo puede rechazar consultas no bancarias y derivarlas a un flujo genérico.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el split de test oficial de Banking77 (3.080 ejemplos), evaluados una vez tras el entrenamiento:

| Metrica | Valor |
|---|---|
| Accuracy | 91,85% |
| Macro-F1 | 0,9186 |

Comparativa con otros modelos publicados para Banking77 (puntuaciones según cada página de modelo, no reejecutadas por el autor):

| Modelo | Parametros | Accuracy / F1 |
|---|---|---|
| Este modelo (DistilBERT full fine-tune) | 67M | 91,85% acc, 0,9186 macro-F1 |
| takuphilchan/banking77-distilbert | 67M | 86,6% acc, 0,860 F1 |
| philschmid/DistilBERT-Banking77 | 67M | 91,99% acc |
| nickprock/distilbert-base-uncased-banking77-classification | 67M | 92,4% acc |
| optimum/distilbert-base-uncased-finetuned-banking77 | 67M | 92,5% acc |
| philschmid/BERT-Banking77 | 110M | 92,64% acc |
| philschmid/RoBERTa-Banking77 | 125M | 93,51% acc |
| sukhrobnurali/modernbert-base-banking77 | 150M | 93,99% acc |
| rajo0113/banking77-llama-1b-lora (Llama 1B + LoRA) | 1B | ~90,2% acc |

El autor advierte de que las recetas de entrenamiento y evaluación difieren entre modelos, por lo que diferencias inferiores a 1 punto deben tratarse como ruido.

Rendimiento por umbral de confianza sobre los 3.080 mensajes de test:

| Confianza minima | Mensajes respondidos | Accuracy sobre esos |
|---|---|---|
| ninguna | 100% | 91,9% |
| 0,5 | 95,5% | 94,2% |
| 0,7 | 89,3% | 96,5% |
| 0,9 | 74,2% | 98,6% |

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en fp32 (67M parámetros, ~268 MB de pesos); en fp16 aproximadamente 134 MB.
- GPU recomendadas: cualquier GPU consumer moderna sirve; el modelo cabe holgadamente en RTX 3060, RTX 4090, A100 o H100, aunque no las necesita.
- Cabe en CPU de portátil: el autor lo entrenó y ejecutó en Apple M4 Pro (MPS) y afirma que funciona en CPU de portátil.
- Opciones de despliegue: `transformers` pipeline, Text Embeddings Inference (el tag `text-embeddings-inference` está presente), endpoints compatibles, y exportación estándar a ONNX o cuantización con las herramientas habituales de transformers.
- Latencia y throughput: no disponibles de forma numérica en la información proporcionada; el entrenamiento de 3 épocas sobre 9.002 ejemplos tardó unos 2 minutos en M4 Pro, lo que da una idea del orden de magnitud del coste computacional.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Accuracy Banking77 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo | 67M | 128 tokens | 91,85% | apache-2.0 | Hugging Face |
| philschmid/DistilBERT-Banking77 | 67M | 512 tokens (BERT estándar) | 91,99% | no disponible en la información | Hugging Face |
| philschmid/BERT-Banking77 | 110M | 512 tokens (BERT estándar) | 92,64% | no disponible en la información | Hugging Face |
| philschmid/RoBERTa-Banking77 | 125M | 512 tokens (RoBERTa estándar) | 93,51% | no disponible en la información | Hugging Face |
| sukhrobnurali/modernbert-base-banking77 | 150M | 8.192 tokens (ModernBERT) | 93,99% | no disponible en la información | Hugging Face |

La comparativa se limita a los modelos citados en la model card; no se dispone de datos verificados de contexto ni licencia para las alternativas más allá de lo indicado.

## Limitaciones y advertencias

- El modelo siempre devuelve una de las 77 intenciones, incluso ante mensajes fuera de dominio; es imprescindible usar el umbral de confianza para filtrar. Ejemplo del autor: "I want to order a pizza" obtuvo 0,09, pero "What's the weather like in Paris tomorrow?" obtuvo 0,62, por lo que un umbral de ~0,7 es un punto de partida razonable.
- Intenciones más débiles por F1 en test: `topping_up_by_card` (0,73), `why_verify_identity` (0,79), `balance_not_updated_after_bank_transfer` (0,80) y `card_payment_not_recognised` (0,82).
- Confusiones frecuentes entre intenciones casi sinónimas: `why_verify_identity` → `verify_my_identity` (10 casos), `fiat_currency_support` → `exchange_via_app` (6), `pending_transfer` → `transfer_timing` (4), `balance_not_updated_after_bank_transfer` → `transfer_timing` (4), `get_disposable_virtual_card` → `getting_virtual_card` (4).
- Solo inglés; no se ha evaluado en otros idiomas.
- Longitud de contexto limitada a 128 tokens, insuficiente para mensajes largos o conversaciones multi-turno sin truncar.
- El split de test se consultó dos veces durante el desarrollo (run de 3 épocas y variante de 5 épocas), lo que introduce un riesgo leve de sobreajuste al test.
- No es estado del arte: queda 0,1–0,7 puntos por debajo de los mejores DistilBERT y 2–2,5 puntos por debajo de RoBERTa y ModernBERT.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí de clasificación errónea con alta confianza en mensajes ambiguos.
- Licencia Apache 2.0 permite uso comercial; no se han identificado restricciones adicionales en la información disponible.
- No dispone de soporte para tool calling, agentes ni razonamiento multi-paso; su uso en producción debe limitarse a clasificación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bhanuprakashg/distilbert-base-uncased-banking77-intent
- Dataset PolyAI/banking77: https://huggingface.co/datasets/PolyAI/banking77
- Modelo base distilbert-base-uncased: https://huggingface.co/distilbert/distilbert-base-uncased
- Paper de referencia (arXiv:2003.04807): https://arxiv.org/abs/2003.04807
