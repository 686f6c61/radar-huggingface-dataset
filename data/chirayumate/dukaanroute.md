# Chirayumate/DukaanRoute

## Resumen

DukaanRoute es un clasificador de texto desarrollado por Chirayumate que enruta mensajes de soporte al cliente de comercio electrónico en inglés y hinglish hacia una de seis colas de atención: PAY, TRACK, EDIT, RETURN, DAMAGE y REFUND. El modelo parte del encoder congelado `sentence-transformers/all-MiniLM-L6-v2` en formato ONNX cuantizado y añade una cabeza de clasificación ridge de 2.310 parámetros entrenados sobre 1.200 ejemplos sintéticos.

El problema que resuelve es la desambiguación de tickets de soporte en un contexto bilingüe mixto (inglés y hindi romanizado), donde una misma palabra clave puede apuntar a colas distintas según el estado del pedido. El modelo se distribuye como un grafo ONNX de inferencia en CPU, con un script `semantic.py` que permite ejecutar predicciones localmente sin servicios remotos.

Es relevante como ejemplo de adaptación ligera de un encoder pequeño a una tarea concreta mediante una cabeza lineal, con una evaluación honesta frente a baselines más simples. El autor reporta 81 aciertos sobre 120 tickets sintéticos retenidos, frente a 67 del baseline zero-shot por similitud coseno con descripciones de cola.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer (all-MiniLM-L6-v2) congelado + cabeza ridge lineal |
| Parametros totales | No disponible (el encoder base tiene ~22,7 M; la cabeza ridge tiene 2.310 parámetros aprendidos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 256 tokens (sin padding, un solo mensaje) |
| Tipos de cuantizacion | ONNX cuantizado (no se especifica el esquema exacto) |
| Idiomas soportados | Inglés (en) e hindi romanizado / hinglish (hi) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`dukaanroute.onnx`), `classifier.safetensors`, `tokenizer.json` |

## Arquitectura y entrenamiento

El modelo utiliza el encoder `all-MiniLM-L6-v2` en formato ONNX cuantizado y congelado. Sobre las representaciones del encoder (mean-pooling de embeddings de tokens y normalización L2 del vector resultante de 384 dimensiones) se entrena un clasificador ridge con intercepto ajustado que mapea a seis etiquetas. Los 2.310 parámetros aprendidos de la cabeza se almacenan en `classifier.safetensors` y también están embebidos en el grafo ONNX completo.

El entrenamiento se realizó localmente sobre 1.200 ejemplos sintéticos generados a partir de 150 patrones con ocho variaciones cada uno, balanceados entre las seis colas. Los datos varían productos, lugares, importes, métodos de pago, saludos, ortografía y mayúsculas, e incluyen inglés, hindi romanizado y code-switching. El split de evaluación contiene 120 mensajes sintéticos escritos por separado, 20 por cola, con diez en inglés y diez en hindi romanizado o hinglish. No se usaron tickets reales, credenciales de pago ni historiales de pedidos. La regularización del modelo ridge es de fuerza 1.0 con objetivos one-hot.

## Capacidades

- Clasificación de texto corto en seis etiquetas de enrutamiento de soporte: PAY, TRACK, EDIT, RETURN, DAMAGE y REFUND.
- Comprensión de inglés y hindi romanizado / hinglish en mensajes de comercio electrónico.
- Manejo de mensajes de hasta 256 tokens sin padding.
- Inferencia local en CPU mediante ONNX, sin dependencia de servicios remotos.
- Devuelve seis puntuaciones no calibradas, adecuadas únicamente para ranking.
- No soporta tool calling, agentes, generación de texto libre, visión ni audio.

## Casos de uso

- Enrutamiento automático de tickets de soporte: el modelo clasifica un mensaje entrante en una de las seis colas para que el equipo adecuado lo atienda primero, con especial utilidad en mercados donde los clientes escriben en hinglish.
- Triaje previo en bandejas compartidas: antes de asignar un agente humano, el sistema puede etiquetar cada ticket y priorizar colas críticas como PAY o REFUND.
- Detección de solicitudes de reembolso en masa: clasificar automáticamente tickets con etiqueta REFUND permite agregar y monitorizar incidencias de devoluciones pendientes.
- Filtrado de tickets de logística: la etiqueta TRACK separa consultas de paquetes perdidos o retrasados de otras incidencias, facilitando la derivación al equipo de envíos.
- Soporte en mercados hispanohablantes con clientes que escriben en hindi romanizado: el modelo mantiene el rendimiento en la mitad hinglish del conjunto de evaluación, donde el baseline zero-shot falla más.
- Procesamiento por lotes en pipelines internos: al ser ONNX en CPU, puede integrarse en un job que procese miles de tickets sin GPU ni coste de API.
- Prototipado de sistemas de enrutamiento: sirve como punto de partida para equipos que quieran sustituir reglas por palabras clave por un clasificador entrenado con ejemplos propios.

## Benchmarks y rendimiento

El autor reporta resultados sobre 120 tickets sintéticos retenidos (60 en inglés, 60 en hindi romanizado o hinglish):

| Método | Inglés | Hindi romanizado / Hinglish | Aciertos | Accuracy | Macro F1 |
|---|---:|---:|---:|---:|---:|
| Keywords fijas | 22/60 | 22/60 | 44/120 | 36,67 % | 0,3059 |
| Centroides de trigramas de caracteres | 35/60 | 40/60 | 75/120 | 62,50 % | No disponible |
| Baseline zero-shot (coseno con descripciones de cola) | No disponible | No disponible | 67/120 | No disponible | No disponible |
| DukaanRoute (ridge sobre MiniLM) | No disponible | No disponible | 81/120 | No disponible | No disponible |

El autor indica que doce de las catorce rutas correctas adicionales respecto al baseline zero-shot provienen de la mitad hindi romanizado y hinglish del test.

## Requisitos de hardware

- VRAM estimada: no aplica, el modelo está diseñado para inferencia en CPU con ONNX cuantizado.
- GPU recomendadas: no disponibles ni necesarias; el autor especifica ejecución local en CPU.
- Cabe en cualquier equipo consumer: el encoder MiniLM cuantizado ocupa del orden de decenas de MB, aunque el tamaño exacto del repo figura como 0,0 GB en la ficha de Hugging Face.
- Opciones de despliegue: script `semantic.py` con `uv` para ejecución local; el grafo ONNX puede cargarse con ONNX Runtime en cualquier entorno Python.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se han publicado comparativas frente a otros modelos de clasificación de tickets en la información disponible. Como referencias internas del propio autor se incluyen el baseline zero-shot con el mismo encoder (67/120 aciertos), el modelo de centroides de trigramas de caracteres (75/120) y las reglas de palabras clave (44/120). Frente a ellos, DukaanRoute obtiene 81/120.

| Modelo | Enfoque | Aciertos (120 tickets) | Licencia |
|---|---|---:|---|
| Keywords fijas | Reglas | 44 | No aplica |
| Trigramas de caracteres | TF-IDF + centroides | 75 | No disponible |
| Zero-shot con MiniLM | Similitud coseno con descripciones | 67 | Apache 2.0 |
| DukaanRoute | MiniLM + ridge | 81 | Apache 2.0 |

## Limitaciones y advertencias

- El modelo se entrenó y evaluó exclusivamente con datos sintéticos; no hay validación sobre tickets reales de producción.
- Las puntuaciones de salida no están calibradas y solo deben usarse para ranking, no como probabilidades.
- La evaluación se limita a 120 ejemplos, por lo que las métricas tienen alta varianza.
- El detector de idioma de Adaption clasificó la fuente como completamente en inglés pese a los ejemplos en hindi romanizado, lo que indica posibles sesgos en la composición real del dataset.
- La calidad inicial del dataset según Adaption fue de 4/10, aunque las comprobaciones locales confirmaron 1.200 prompts únicos y balance de clases.
- El modelo solo acepta un mensaje sin padding de hasta 256 tokens; no gestiona conversaciones multi-turno ni contexto largo.
- No es un modelo generativo: no produce texto, solo etiquetas de clasificación.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y el dataset sintético deben verificarse para cumplimiento en producción.
- No se especifica el esquema exacto de cuantización ONNX ni el impacto en precisión respecto al modelo sin cuantizar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Chirayumate/DukaanRoute
- Modelo base: https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2
- Herramienta uv mencionada en la model card: https://docs.astral.sh/uv/
