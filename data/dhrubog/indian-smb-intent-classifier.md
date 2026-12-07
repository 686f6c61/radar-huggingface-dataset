# Dhrubog/indian-smb-intent-classifier

## Resumen

El Indian SMB Intent Classifier es un modelo de clasificación de texto desarrollado por Dhrubog que identifica la intención de un mensaje enviado por un cliente o distribuidor a una pequeña o mediana empresa india. Distingue entre ocho intenciones: realizar un pedido, seguimiento de pago, estado de entrega, consulta de precio, reclamación, cancelación de pedido, devolución o reembolso, y solicitud de documentos. El modelo está afinado a partir de `sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2`, una arquitectura BERT de 118 millones de parámetros, y se distribuye bajo licencia Apache 2.0.

El modelo aborda un problema concreto del mercado indio: la comunicación comercial por WhatsApp, donde los mensajes mezclan inglés, hindi romanizado (hinglish) y bengalí tanto en escritura latina como nativa. Esta mezcla de códigos es habitual en el comercio minorista y mayorista indio y dificulta los sistemas de clasificación entrenados solo con inglés. El modelo cubre tres idiomas declarados (en, bn, hi) y cuatro formas de escritura.

Es relevante por su enfoque metodológico: la selección del checkpoint se optimizó deliberadamente sobre el peor idioma en validación, no sobre la media, para evitar que el modelo sacrificara el rendimiento en bengalí a cambio de una cifra global atractiva. El conjunto de datos de entrenamiento es enteramente sintético (943 mensajes), lo que sitúa al modelo como un punto de partida para afinar con datos reales más que como un clasificador listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo BERT (MiniLM) |
| Parametros totales | 117.656.840 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32; cuantización posible vía herramientas estándar) |
| Idiomas soportados | inglés, bengalí, hindi (hinglish); escritura latina y bengalí |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `paraphrase-multilingual-MiniLM-L12-v2`, un transformer encoder de 12 capas y 118 millones de parámetros orientado originalmente a embeddings de frases multilingües. Sobre esa base se añade una cabeza de clasificación de 8 clases y se afina con entropía cruzada y pesos de clase por frecuencia inversa. El entrenamiento se realizó durante 8 épocas con batch de 16, tasa de aprendizaje de 3e-5, optimizador OneCycle y weight decay de 0.01, seleccionando el mejor checkpoint en la época 4. Todo el proceso se ejecutó en la CPU de un portátil en unos 25 minutos, con semilla 7122026.

Los datos de entrenamiento consisten en 943 mensajes sintéticos repartidos en 8 intenciones y 4 formas de escritura, generados a partir de plantillas. La partición de test se hizo por plantilla, no por fila, de modo que las formulaciones de test nunca aparecieron en entrenamiento. La selección del checkpoint se basó en la precisión de validación del peor idioma, con macro F1 como criterio de desempate, una decisión de diseño explícita para no canjear el rendimiento en bengalí por una media favorable. El test se evaluó una sola vez al final. Una versión previa con la mitad de formulaciones alcanzó 0.644 de precisión y 4 aciertos de 10 en pruebas manuales.

## Capacidades

- Clasificación de intención en 8 categorías: `place_order`, `payment_followup`, `delivery_status`, `price_enquiry`, `complaint`, `cancel_order`, `return_refund`, `document_request`.
- Procesamiento de inglés, hinglish (hindi en caracteres latinos) y bengalí en escritura latina y nativa.
- Manejo de mezcla de códigos dentro de un mismo mensaje, frecuente en el comercio indio.
- Salida de una única etiqueta con puntuación de confianza por mensaje.
- Integración con el pipeline `text-classification` de Transformers y compatibilidad con Text Embeddings Inference y endpoints.
- No soporta tool calling, agentes, razonamiento multi-paso, visión ni audio.

## Casos de uso

- Triaje de bandeja de entrada en WhatsApp Business: clasificar automáticamente los mensajes entrantes de clientes y distribuidores para enrutarlos al equipo adecuado (ventas, cobros, logística o atención posventa), aprovechando la cobertura de hinglish y bengalí.
- Enrutamiento de solicitudes de documentos: detectar peticiones de factura, e-way bill o extracto contable y dirigirlas al departamento fiscal, dado que `document_request` alcanza un F1 de 0.842.
- Priorización de reclamaciones: identificar mensajes de queja (`complaint`, F1 0.811) para escalarlos con antelación en un flujo de atención al cliente.
- Detección de consultas de precio: marcar automáticamente las peticiones de tarifa (`price_enquiry`, F1 0.877) para que el equipo comercial responda con rapidez.
- Seguimiento de cobros: clasificar mensajes de seguimiento de pago (`payment_followup`, F1 0.844) y alimentar un sistema de recordatorios o un CRM.
- Base para afinar por sector: el modelo ya comprende fraseología comercial india, por lo que puede servir como punto de partida para fine-tuning con unos cientos de mensajes reales de una farmacia, boutique u otro negocio con vocabulario distinto.
- Filtrado y analítica de conversaciones: etiquetar históricos de chat para medir volumen de consultas por intención y detectar cuellos de botella operativos.

## Benchmarks y rendimiento

Evaluación sobre la partición de test de `Dhrubog/indian-smb-message-intents` (399 mensajes, partición por plantilla). Precisión global 0.789, macro F1 0.771.

| Idioma | Filas | Precisión |
|---|---|---|
| Inglés | 113 | 0.903 |
| Hinglish | 110 | 0.782 |
| Bengalí en letras latinas | 108 | 0.704 |
| Escritura bengalí | 68 | 0.750 |

| Intención | Precisión | Recall | F1 | Soporte |
|---|---|---|---|---|
| place_order | 0.622 | 0.895 | 0.734 | 57 |
| payment_followup | 0.836 | 0.852 | 0.844 | 54 |
| delivery_status | 0.765 | 0.542 | 0.634 | 48 |
| price_enquiry | 0.781 | 1.000 | 0.877 | 57 |
| complaint | 0.896 | 0.741 | 0.811 | 58 |
| cancel_order | 1.000 | 0.389 | 0.560 | 36 |
| return_refund | 0.939 | 0.807 | 0.868 | 57 |
| document_request | 0.727 | 1.000 | 0.842 | 32 |

En una prueba manual con 10 mensajes redactados a mano, ajenos a las plantillas, acertó 7 de 10. Los tres fallos se asignaron a `delivery_status`.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (117 millones de parámetros), aproximadamente 0.5 GB en el repositorio.
- Cabe holgadamente en cualquier GPU de consumo (RTX 3060, RTX 4090, etc.) e incluso en CPU.
- El entrenamiento original se completó en CPU de portátil en unos 25 minutos.
- Opciones de despliegue: pipeline de Transformers, Text Embeddings Inference (etiqueta `text-embeddings-inference`), endpoints de Hugging Face, y exportación a ONNX o cuantización con herramientas estándar para reducir latencia.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Indian SMB Intent Classifier | 118M | no disponible | en, bn, hi | Apache 2.0 | Afinado para 8 intenciones de negocio indio; datos sintéticos |
| paraphrase-multilingual-MiniLM-L12-v2 (base) | 118M | 128 tokens (típico de MiniLM) | multilingüe | Apache 2.0 | Embeddings de frases; requiere cabeza de clasificación propia |
| Modelos BERT multilingües genéricos | 110M-180M | 512 tokens | multilingüe | variable | Sin afinación específica para intenciones comerciales indias |

No se dispone de comparaciones con otros clasificadores de intención específicos para el mercado indio en la información proporcionada.

## Limitaciones y advertencias

- Recall de `cancel_order` de 0.389: pierde tres de cada cinco cancelaciones, normalmente confundiéndolas con `place_order`. No debe usarse para cancelar pedidos de forma automática.
- `delivery_status` actúa como clase sumidero: recall de 0.542 y absorbe los errores de clasificación, incluidos los tres fallos de la prueba manual.
- El bengalí en letras latinas es la variante más débil (0.704), con gran variabilidad ortográfica (ferot, pherot, phirot).
- La cifra de escritura bengalí se basa en solo 68 filas de test, por lo que es ruidosa.
- Entrenado íntegramente con mensajes sintéticos: los mensajes reales son más cortos, contienen erratas, provienen de notas de voz y a menudo combinan dos intenciones; el modelo devuelve una sola etiqueta.
- Vocabulario limitado a un sector (materiales de construcción y distribución FMCG); otros sectores requerirán fine-tuning.
- Sin soporte para tamil, telugu, marati, guyaratí ni panyabí.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de clasificación errónea en mensajes ambiguos o con doble intención.
- Licencia Apache 2.0 permite uso comercial, pero el autor recomienda tratarlo como punto de partida a afinar con datos propios antes de producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Dhrubog/indian-smb-intent-classifier
- Dataset de entrenamiento y evaluación: https://huggingface.co/datasets/Dhrubog/indian-smb-message-intents
- Modelo base: https://huggingface.co/sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2
