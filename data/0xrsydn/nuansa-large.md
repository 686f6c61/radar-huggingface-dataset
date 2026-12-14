# 0xrsydn/nuansa-large

## Resumen

Nuansa Large es un clasificador de sentimiento de tres clases (negativo, neutro, positivo) para indonesio, desarrollado por el usuario independiente 0xrsydn. Se trata de un fine-tuning del backbone IndoBERT Large (indobenchmark/indobert-large-p1) con 335 millones de parámetros y 24 capas, orientado específicamente a texto informal de redes sociales, reseñas de producto y detección de sarcasmo. Forma parte de la familia Nuansa v1.1, que incluye también un modelo base de 110 millones de parámetros.

El problema que aborda es la detección de sentimiento en contextos donde los modelos genéricos fallan: reseñas con múltiples cláusulas contradictorias, quejas expresadas con cortesía, y especialmente sarcasmo formulado con palabras positivas (por ejemplo, "qué calidad tan buena, se rompió a los dos días"). Para ello emplea pares mínimos contrafactuales durante el entrenamiento y una separación por margen coseno en el token de clasificación, sin coste adicional en inferencia.

Es relevante porque combina un rendimiento sólido en benchmarks académicos formales (0,944 de accuracy en IndoNLU SmSA) con capacidades específicas de sarcasmo en dominio no visto, un nicho poco cubierto por los modelos indonesios disponibles en Hugging Face. El modelo se distribuye bajo licencia CC BY-SA 4.0 y soporta indonesio, javanés, sondanés e inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT), 24 capas, fine-tuning de IndoBERT Large |
| Parametros totales | 335.144.963 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (arquitectura BERT, típicamente 512 tokens) |
| Tipos de cuantizacion | ONNX disponible; cuantizaciones GGUF/INT8 no documentadas explícitamente |
| Idiomas soportados | Indonesio (id), javanés (jv), sondanés (su), inglés (en) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo se basa en IndoBERT Large, un encoder transformer BERT de 24 capas y 335 millones de parámetros preentrenado sobre corpus indonesios. Sobre esta base se aplica un fine-tuning de clasificación con tres etiquetas (negativo, neutro, positivo). La innovación técnica destacada es el uso de pares mínimos contrafactuales de sarcasmo combinados con una separación por margen coseno en el embedding del token de clasificación ([CLS]), lo que permite al modelo distinguir enunciados literalmente positivos pero sarcásticos sin añadir latencia en inferencia.

El entrenamiento se realizó exclusivamente sobre datos públicos: los benchmarks académicos IndoNLU (SmSA), NusaX-senti e IndoLEM Sentiment, junto con un conjunto curado de comentarios públicos de redes sociales y productos (jakisjis/e-commerce-sentiment-bahasa-indonesia). El autor declara una garantía de clean-room: cero datos propietarios de clientes ni texto social redistribuido en bruto. No se especifica el número de tokens de entrenamiento ni si hubo RLHF o DPO (no aplica en un clasificador). El preprocesamiento incluye expansión de emojis Unicode y etiquetas de TikTok.

## Capacidades

- Clasificación de sentimiento en tres clases (negativo, neutro, positivo) para indonesio formal e informal.
- Detección de sarcasmo con palabras positivas (deadpan sarcasm) mediante pares contrafactuales.
- Manejo de reseñas de producto con múltiples cláusulas y sentimiento contrastivo.
- Detección de quejas corteses y solicitudes de atención al cliente.
- Comprensión de jerga de redes sociales (TikTok, Instagram) y emojis expandidos.
- Soporte multilingüe parcial: javanés, sondanés e inglés además del indonesio.
- No dispone de tool calling, function calling, capacidades de agente ni generación de texto; es un clasificador puro.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Moderación de reseñas de e-commerce: clasificar automáticamente comentarios de producto en negativo, neutro y positivo, incluyendo casos de sarcasmo donde el texto contiene palabras positivas pero la intención es negativa, gracias al entrenamiento con pares contrafactuales.
- Atención al cliente en marketplaces: detectar quejas corteses ("mohon dibantu") y enrutarlas a agentes humanos con prioridad, usando la clase negativa como señal de escalado.
- Análisis de sentimiento en redes sociales indonesias: procesar comentarios de TikTok e Instagram con jerga y emojis, donde el modelo base de 110M es más rápido pero esta variante aporta mayor precisión en textos complejos.
- Monitorización de reputación de marca: agregar sentimiento sobre menciones públicas en indonesio, javanés y sondanés para paneles de analítica en tiempo casi real.
- Investigación en PLN de lenguas austronesias: usar el modelo como baseline o componente en estudios de análisis de sentimiento y sarcasmo en indonesio y lenguas regionales.
- Filtrado previo en pipelines de datos: clasificar grandes volúmenes de comentarios antes de un análisis más costoso (LLM generativo), reduciendo el coste computacional.
- Detección de sarcasmo en encuestas de satisfacción: identificar respuestas formalmente positivas pero irónicas que sesgarían las métricas de NPS.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente):

| Tarea | Dataset | Métrica | Valor |
|---|---|---|---|
| Análisis de sentimiento | IndoNLU SmSA (test) | Accuracy | 0,944 |
| Análisis de sentimiento | IndoNLU SmSA (test) | Macro F1 | 0,924 |
| Análisis de sentimiento | NusaX-senti indonesio (test) | Accuracy | 0,933 |
| Análisis de sentimiento | NusaX-senti indonesio (test) | Macro F1 | 0,927 |
| Análisis de sentimiento | IndoLEM Sentiment 2-clase (test) | Accuracy | 0,922 |
| Análisis de sentimiento | IndoLEM Sentiment 2-clase (test) | Macro F1 | 0,906 |
| Sarcasmo (zero-shot) | E-commerce Sarcasm (n=64) | Negative Recall | 0,5625 |
| Sarcasmo (zero-shot) | E-commerce Sarcasm (n=64) | F1 | 0,720 |
| Sarcasmo (pares mínimos) | Unseen-Domain Sarcasm Minimal Pairs (n=101 pares) | Pair Accuracy | 0,921 |
| Sarcasmo (pares mínimos) | Unseen-Domain Sarcasm Minimal Pairs (n=101 pares) | Literal Positive Recall | 1,000 |

El autor declara además un rendimiento de 0,786 de accuracy y 0,737 de F1 en sarcasmo real recolectado de la web, y de 0,848 / 0,847 en dominio social interno. El ensemble con nuansa-base alcanza 0,836 de accuracy combinada sobre 2.305 comentarios curados.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 1,3 GB solo para pesos (335M × 4 bytes), más overhead de activaciones; en la práctica unos 2-3 GB.
- En FP16: aproximadamente 670 MB de pesos; en INT8 unos 335 MB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para FP16 (RTX 3060, RTX 4060, T4). Para lotes grandes, A10G, L4 o A100.
- Cabe en GPU de consumo: sí, en cualquier GPU moderna con 4 GB o más; también es viable en CPU para volúmenes moderados.
- Opciones de despliegue: transformers (pipeline de text-classification), ONNX Runtime (pesos ONNX incluidos), Text Embeddings Inference (tag text-embeddings-inference), endpoints compatibles de Hugging Face. No se documenta soporte explícito para vLLM ni llama.cpp (no es un modelo generativo).
- Latencia y throughput: no disponibles en la información proporcionada; el modelo base de 110M se declara 3× más rápido, lo que da una referencia relativa.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | SmSA (Acc) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nuansa-large (este) | 335M | No disponible | 0,944 | CC BY-SA 4.0 | Hugging Face |
| nuansa-base | 110M | No disponible | No disponible | CC BY-SA 4.0 | Hugging Face |
| indobenchmark/indobert-large-p1 | 335M | 512 tokens (típico BERT) | No disponible como clasificador de sentimiento | MIT | Hugging Face |
| IndoBERT base (indobenchmark/indobert-base-p1) | 124M | 512 tokens (típico BERT) | No disponible | MIT | Hugging Face |

La comparación directa con alternativas de la misma categoría (clasificadores de sentimiento indonesios) no está disponible en la información proporcionada; los modelos base de IndoBERT no incluyen cabeza de clasificación de sentimiento y requieren fine-tuning.

## Limitaciones y advertencias

- Los resultados de benchmarks son declarados por el autor y no han sido verificados de forma independiente (campo verified: false en el model-index).
- El rendimiento en sarcasmo zero-shot en e-commerce es moderado (recall negativo de 0,5625), lo que indica que el sarcasmo fuera de dominio sigue siendo difícil.
- El conjunto de evaluación de sarcasmo zero-shot es muy pequeño (n=64), por lo que la métrica tiene alta varianza.
- Es un clasificador de tres clases; no genera texto, no razona de forma abierta y no soporta tool calling ni agentes.
- La licencia CC BY-SA 4.0 es copyleft: obliga a compartir bajo la misma licencia las obras derivadas, lo que puede ser restrictivo para uso comercial propietario.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de clasificaciones erróneas en textos ambiguos, ironía sutil o dominios muy alejados del entrenamiento.
- La longitud de contexto no está documentada; al derivar de BERT, probablemente esté limitada a 512 tokens, insuficiente para documentos largos.
- El soporte de javanés, sondanés e inglés es secundario y no se cuantifica con benchmarks propios en la información disponible.
- El modelo se creó en diciembre de 2026 según los metadatos del Hub y tiene cero descargas y cero likes, por lo que carece de validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/0xrsydn/nuansa-large
- Modelo base: https://huggingface.co/indobenchmark/indobert-large-p1
- Modelo hermano (nuansa-base): https://huggingface.co/0xrsydn/nuansa-base
- Código y benchmarks: https://git.rasyidanaf.com/0xrsydn/nuansa
- Dataset IndoNLU: https://huggingface.co/datasets/indonlp/indonlu
- Dataset NusaX-senti: https://huggingface.co/datasets/indonlp/NusaX-senti
- Dataset IndoLEM Sentiment: https://huggingface.co/datasets/SEACrowd/indolem_sentiment
- Dataset E-commerce Sarcasm: https://huggingface.co/datasets/jakisjis/e-commerce-sentiment-bahasa-indonesia
