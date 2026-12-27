# Giuseppe22/fra-le-righe

## Resumen

Fra-le-righe es un paquete de dos clasificadores de texto en inglés para detección de ironía y reconocimiento de emociones (rabia, alegría, optimismo y tristeza), publicado por Giuseppe22 el 24 de diciembre de 2026 y actualizado el 26 del mismo mes. El autor lo describe como el componente de análisis de opiniones de su aplicación Customer Feedback Analyzer, cuyo código y comparativas están en un repositorio de GitHub.

No es un modelo generativo ni un `transformers` estándar: son dos cabezas de clasificación con el mismo backbone (DeBERTa-v3-base) y un preprocesado propio, por lo que `AutoModel.from_pretrained` no es suficiente y deben cargarse con el código del proyecto. El repo ocupa 0,7 GB y declara macro F1 en el test de TweetEval de 0,731 para ironía (sin hashtags reveladores) y 0,801 para emociones.

Su relevancia es limitada pero concreta: permite priorizar qué comentarios de clientes conviene leer primero en inglés y añade una capa de ironía que los clasificadores de sentimiento habituales pasan por alto. No tiene descargas ni likes registrados en el momento de la ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DeBERTa-v3-base (transformer de tipo encoder) con cabeza de clasificación propia y preprocesado específico |
| Parametros totales | no disponible (el backbone DeBERTa-v3-base tiene ~184 M; el repo no detalla el conteo) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible (no se especifica longitud máxima de entrada) |
| Tipos de cuantizacion | no disponible; los pesos se guardan a 16 bits |
| Idiomas soportados | inglés (`en`) |
| Licencia | no disponible en la cabecera del repo; el autor indica que el modelo base DeBERTa-v3-base es MIT |
| Formato de pesos | safetensors (`irony_deberta.safetensors` y `emotion_deberta.safetensors`) |

## Arquitectura y entrenamiento

Ambos clasificadores parten de `microsoft/deberta-v3-base` y añaden una cabeza de clasificación con un esquema de preprocesado propio. La tarea de ironía es binaria (no irónico / irónico) y la de emociones tiene cuatro clases (rabia, alegría, optimismo, tristeza). Los pesos se almacenan en precisión de 16 bits.

Los datos de entrenamiento y evaluación provienen del benchmark TweetEval (`cardiffnlp/tweet_eval`), que no se incluye en el repo. El autor reporta macro F1 de 0,731 en ironía sobre un conjunto de test con `#irony`, `#sarcasm` y `#not` eliminados, porque esos hashtags filtrarían la etiqueta; conservándolos el resultado sería 0,772. En emociones, el macro F1 es 0,801. No se documentan detalles del régimen de entrenamiento (épocas, batch size, learning rate, si hubo ajuste adicional del backbone o entrenamiento en congelado).

## Capacidades

- Clasificación binaria de ironía en textos en inglés.
- Clasificación multiclase de emociones en cuatro categorías: rabia, alegría, optimismo y tristeza.
- Generación de probabilidades por clase mediante `classifier.probabilities(...)`, según el ejemplo del autor.
- Detección de tono aplicada a comentarios de clientes dentro de un flujo más amplio (Customer Feedback Analyzer).
- No soporta tool calling, function calling ni razonamiento multi-paso: son clasificadores, no modelos de agentes.
- No tiene modo thinking, visión, audio ni otras modalidades.
- Multiigüe: únicamente inglés.

## Casos de uso

- Priorización de comentarios de clientes: aplicar el clasificador de emociones sobre el feed de opiniones para ordenar primero los mensajes con probabilidad alta de rabia o tristeza y atenderlos antes.
- Detección de sarcasmo en revisiones y feedback: cuando el clasificador de ironía marca un texto como irónico, redirigir el comentario a revisión humana antes de calcular un score de satisfacción automático.
- Medición de tendencias de percepción por producto: agrupar los comentarios por mes y calcular la distribución de las cuatro clases de emoción para detectar cambios en la proporción de optimismo o rabia tras un lanzamiento.
- Filtro previo en pipelines de análisis de sentimiento: usar la señal de ironía para invertir o rechazar la puntuación de sentimiento estándar en mensajes marcados como irónicos.
- Protocolo de alertas internas: si la probabilidad de rabia supera la umbral de validación durante un pico de volumen, disparar una notificación al equipo de soporte.
- Clasificación dentro de un panel de encuestas de texto libre en inglés: etiquetar respuestas abiertas con las cuatro emociones para construir cuadros de mando.
- Preetiquetado de corpus para entrenamiento de modelos propios: usar estas salidas como anotación inicial de tono y emociones en datos de Twitter o encuestas en inglés.

## Benchmarks y rendimiento

| Modelo | Tarea (TweetEval) | Macro F1 |
|---|---|---|
| Giuseppe22/fra-le-righe (ironía) | Detección de ironía sin hashtags | 0,731 |
| Giuseppe22/fra-le-righe (ironía) | Detección de ironía con hashtags | 0,772 |
| Giuseppe22/fra-le-righe (emociones) | Reconocimiento de emociones (4 clases) | 0,801 |

No se han publicado resultados de otros benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo pesa 0,7 GB en 16 bits; con dos clasificadores y margen de activaciones, un presupuesto de 2-3 GB de VRAM permite ejecutar ambos.
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM (RTX 3060, RTX 4060, RTX 4090) es suficiente; también cabe en CPU en lotes pequeños.
- Cabe con holgura en GPU consumer; no requiere A100, H100 ni tarjetas de centro de datos.
- Opciones de despliegue: no soporta `AutoModel.from_pretrained` ni flujos estándar de vLLM, TGI o llama.cpp; la vía documentada es el cargador `irorag.classifier.Classifier` del proyecto del autor (con `huggingface_hub.hf_hub_download` para bajar los safetensors).
- Latencia y throughput: no disponibles; no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Giuseppe22/fra-le-righe | no disponible (backbone ~184 M) | no disponible | Ironía 0,731 / Emociones 0,801 (macro F1 TweetEval) | no disponible | Hugging Face, 0 descargas |
| microsoft/deberta-v3-base | ~184 M | no disponible | Backbone base, sin cifras de ironía en esta ficha | MIT | Hugging Face |
| Clasificadores de TweetEval publicados por CardiffNL | no disponible | no disponible | No consultados en esta ficha | no disponible | GitHub / Hugging Face |

Para modelos comparables de ironía y emociones de la misma categoría no se dispone de datos verificados en la información proporcionada.

## Limitaciones y advertencias

- Solo validados en tweets en inglés: el autor advierte de que no se han medido en otros idiomas ni en textos largos.
- Probabilidades no calibradas: para ironía debe usarse la umbral elegida en validación, que se encuentra en `results/selection.json` del repositorio del proyecto.
- Riesgo de alucinación no aplica en sentido textual (son clasificadores), pero sí de falsos positivos y falsos negativos, especialmente en ironía, donde el F1 es moderado (0,731 sin hashtags).
- No son modelos `transformers` estándar: requieren un preprocesado y una cabeza propios; integrarlos en herramientas que esperen `AutoModel` fallará.
- El autor indica que sirven para decidir qué leer primero, no para juzgar personas; no deben usarse como criterio automático en decisiones con impacto sobre clientes o empleados.
- Licencia del paquete no disponible en la cabecera; antes de uso comercial hay que verificar los términos en el repositorio del autor y confirmar la licencia MIT del backbone.
- Estado del repositorio: cero descargas y cero likes al crear la ficha; no hay comunidad ni validación externa todavía.
- Dataset de entrenamiento TweetEval no incluido en el repo: reproducir los resultados requiere descargarlo desde su fuente.

## Enlaces

- Hugging Face: https://huggingface.co/Giuseppe22/fra-le-righe
- Modelo base: https://huggingface.co/microsoft/deberta-v3-base
- Repositorio del proyecto: https://github.com/GiuseppeGiuliani19/customer-feedback-analyzer
- Dataset TweetEval: https://github.com/cardiffnlp/tweeteval
