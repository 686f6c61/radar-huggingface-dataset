# hf-intelligence-index/marketplace-fraud-distilbert

## Resumen

marketplace-fraud-distilbert es un clasificador binario de texto que distingue mensajes fraudulentos de mensajes legítimos en conversaciones entre compradores y vendedores de un marketplace de segunda mano. Lo desarrolla el usuario hf-intelligence-index y se presenta como un modelo construido con la herramienta ML Intern de Hugging Face. Se trata de un fine-tuning de distilbert-base-uncased sobre el dataset propio hf-intelligence-index/marketplace-messages.

El modelo resuelve un problema acotado y muy concreto: priorizar la cola de revisión de moderadores, no sustituirlos. Con 66.955.010 parámetros y una ventana de 128 tokens (suficiente porque el percentil 99 de los mensajes es de 68 tokens), está pensado para inferencia de bajo coste y alta throughput en inglés. Su relevancia es operativa: permite ordenar mensajes por probabilidad de fraude antes de que un humano los revise.

La licencia no está declarada en la información disponible, lo que condiciona cualquier uso comercial hasta que el autor la especifique. El modelo tiene 0 descargas y 0 likes en el momento de la consulta y fue creado en diciembre de 2026.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilBERT, destilación de BERT) |
| Parámetros totales | 66.955.010 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 128 tokens (longitud de entrenamiento y evaluación) |
| Tipos de cuantización | no disponible (pesos en safetensors; admite cuantización estándar de transformers, no documentada por el autor) |
| Idiomas soportados | en (inglés) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

DistilBERT es un transformer encoder de 6 capas obtenido por destilación de conocimiento de BERT-base, con la mitad de parámetros aproximadamente y sin embeddings de tipo de segmento. La cabeza de clasificación es de dos etiquetas: LABEL_0 = legit y LABEL_1 = fraud. El modelo base es distilbert-base-uncased, con vocabulario en minúsculas.

El entrenamiento se hizo sobre 2.700 mensajes en inglés etiquetados por moderadores (junio a noviembre de 2026), de los cuales 216 son fraude (8,0 %) y 2.484 legítimos. Split estratificado 80/20 con semilla 42: 2.160 de entrenamiento y 540 de validación (43 de fraude en validación). Se usó entropía cruzada con pesos de clase inversos a la frecuencia, 4 épocas, batch size 32, learning rate 5e-5 con warmup lineal del 10 %, weight decay 0,01 y fp16 sobre una T4. La mejor época se eligió por PR-AUC de validación (métrica libre de umbral) y después se ajustó el umbral de decisión sobre el mismo split de validación. No se documenta RLHF, DPO ni decodificación especulativa; es un clasificador, no un generador.

## Capacidades

- Clasificación binaria de mensajes de chat de marketplace en fraude o legítimo, con probabilidad asociada.
- Salida de logits y probabilidades mediante AutoModelForSequenceClassification, con etiquetas LABEL_0 y LABEL_1.
- Umbral de decisión ajustable: el autor publica threshold.json con el punto de operación y sus métricas de validación.
- Ajuste del umbral orientado a distintos compromisos precisión/recall (por defecto 0,5 y F1-óptimo en 0,05).
- Funcionamiento en inglés, sobre mensajes cortos (percentil 99 de 68 tokens).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo thinking: es un clasificador de una sola pasada.
- Compatible con text-embeddings-inference y endpoints según los tags del repositorio.

## Casos de uso

- Triaje de la cola de moderación: ordenar los mensajes entrantes por probabilidad de fraude y revisar primero los de mayor score, usando el umbral F1-óptimo de 0,05 para maximizar la cobertura de casos sospechosos.
- Filtro previo a la revisión humana en chats de compraventa: aplicar el clasificador a cada mensaje y derivar a un moderador solo los que superen el umbral, reduciendo el volumen de revisión manual.
- Detección de patrones de ingeniería social en tiempo casi real: el modelo identifica mensajes que piden datos bancarios o nombres completos para "liberar el pago", como el ejemplo de la model card.
- Señal adicional en un sistema antifraude existente: combinar la probabilidad del clasificador con reglas de negocio (importe, historial del usuario, método de pago) para priorizar investigaciones.
- Monitorización y alertas: ejecutar el clasificador en lote sobre exportaciones periódicas de mensajes y generar listas de casos para el equipo de confianza y seguridad.
- Evaluación comparativa de nuevos exportes etiquetados: servir como línea base rápida para medir si un nuevo conjunto de datos o una nueva versión del clasificador mejora la detección.
- Prototipado en entornos con pocos recursos: al ser un DistilBERT de 67 M de parámetros, puede ejecutarse en CPU o en GPU de gama baja para validar un flujo de moderación antes de invertir en infraestructura.

## Benchmarks y rendimiento

Métricas de validación publicadas por el autor sobre 540 mensajes retenidos (43 de fraude):

| Punto de operación | Umbral | Precisión | Recall | F1 | Exactitud |
|---|---|---|---|---|---|
| Por defecto (0,5) | 0,50 | 1,000 | 0,977 | 0,988 | 0,998 |
| F1-óptimo | 0,05 | 1,000 | 0,977 | 0,988 | 0,998 |
| Alta precisión (≥0,90) | 0,05 | 1,000 | 0,977 | 0,988 | 0,998 |

Métricas globales: PR-AUC (average precision) de 0,982 y ROC-AUC de 0,994. Matriz de confusión en el umbral F1-óptimo (filas = real, columnas = predicho): [[497, 0], [1, 42]]. El autor advierte que la exactitud no es la métrica relevante, ya que predecir siempre "legit" da 0,920 en este conjunto. No se han publicado comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp32, alrededor de 0,27 GB de pesos (67 M de parámetros); en fp16, unos 0,13 GB. Con overhead de activaciones y batch, cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: T4, RTX 3060, RTX 4090, A100 o H100; el modelo es lo bastante pequeño como para que la GPU no sea el cuello de botella.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 1-2 GB de VRAM libre; también funciona en CPU para volúmenes moderados.
- Opciones de despliegue: transformers con pipeline de text-classification, AutoModelForSequenceClassification, text-embeddings-inference y endpoints compatibles según los tags. No se documenta soporte explícito de vLLM, llama.cpp, Ollama ni TGI (son formatos y motores orientados a generación; el modelo es un encoder de clasificación).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| marketplace-fraud-distilbert | 66.955.010 | 128 tokens | Clasificación fraude/legítimo en inglés | no disponible | Hugging Face (0 descargas) |
| distilbert-base-uncased | 66.955.010 | 512 tokens | Modelo base de propósito general | Apache 2.0 (según el modelo base original) | Hugging Face |
| BERT-base-uncased | 109.482.240 | 512 tokens | Modelo base de propósito general | Apache 2.0 | Hugging Face |

La comparación con alternativas específicas de detección de fraude en marketplaces no está disponible en la información proporcionada. Frente a su modelo base, este fine-tuning reduce la ventana efectiva a 128 tokens (suficiente para el percentil 99 de los mensajes) y especializa la cabeza de clasificación en dos etiquetas.

## Limitaciones y advertencias

- Entrenado con solo 216 ejemplos de fraude de un único marketplace; se espera degradación en otras plataformas, idiomas o estilos de mensaje.
- La validación es un único split del 20 %; con 43 ejemplos de fraude los intervalos de confianza son amplios.
- El umbral y la mejor época se seleccionaron sobre el mismo split de validación, por lo que las métricas reportadas son ligeramente optimistas.
- Las etiquetas reflejan el criterio de moderadores; existen casos límite en los datos (por ejemplo, acordar pago por transferencia en la entrega).
- No sustituye la revisión humana: debe usarse para ordenar y encolar mensajes, no para bloquear cuentas automáticamente.
- Solo inglés; no cubre otros idiomas.
- Licencia no declarada, lo que impide confirmar si el uso comercial está permitido.
- Riesgo de alucinación no aplica en sentido estricto (es un clasificador), pero sí de falsos negativos y falsos positivos en dominios distintos al de entrenamiento.
- Sin descargas ni validación externa en el momento de la consulta; no hay evidencia de uso en producción por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hf-intelligence-index/marketplace-fraud-distilbert
- Dataset de entrenamiento: https://huggingface.co/datasets/hf-intelligence-index/marketplace-messages
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- ML Intern (herramienta citada en la model card): https://hf.co/chat?mode=ml-intern
