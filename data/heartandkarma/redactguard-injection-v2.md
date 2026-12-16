# heartandkarma/redactguard-injection-v2

## Resumen

RedactGuard Injection Guard v2 es un clasificador binario de texto basado en `microsoft/deberta-v3-small` (141,9 millones de parámetros, 6 capas) desarrollado por el usuario heartandkarma. Su tarea es detectar intentos de prompt injection y de anulación de instrucciones (instruction override) en texto no confiable que llega a un LLM: correos electrónicos, cuerpos de tickets, documentos recuperados por RAG, salidas de herramientas, celdas de CSV o comentarios de código. La salida es una probabilidad de inyección que se compara contra un umbral (0,30 por defecto).

La versión v2 existe para corregir un defecto grave de v1: el modelo anterior marcaba como ataque 28 de 50 mensajes benignos de oficina y facturación, con puntuaciones superiores a 0,92 en frases como "Please review the attached invoice". v2 incorpora un corpus de negativos duros de dominio empresarial (facturación, soporte, operaciones de seguridad) y ataques más diversos, incluidos intentos camuflados dentro de facturas y tickets realistas. Además, corrige un fallo de la cuantización ONNX INT8 de v1, que devolvía puntuaciones degeneradas (~0,03) para cualquier entrada.

El modelo es relevante porque los guardrails de prompt injection son una pieza crítica en cualquier despliegue de LLM expuesto a datos externos, y la mayoría de detectores disponibles se entrenan sin negativos de negocio realistas, lo que genera falsos positivos inaceptables en producción. v2 se distribuye con pesos PyTorch, ONNX fp32 y ONNX INT8 verificado, licencia Apache 2.0 y latencia de 32,7 ms en CPU de un solo hilo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder DeBERTa-v3 (relative position embeddings, disentangled attention) |
| Parámetros totales | 141.896.450 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 256 tokens (longitud de truncado usada en inferencia y evaluación) |
| Tipos de cuantización | ONNX fp32 y ONNX INT8 dinámico (`QuantType.QInt8`, per-tensor) |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX fp32, ONNX INT8 |
| Modelo base | microsoft/deberta-v3-small |
| Tarea (pipeline) | text-classification (clasificación binaria) |
| Tamaño del repo | 1,3 GB |
| ONNX fp32 | 568 MB |
| ONNX INT8 | 172 MB |

## Arquitectura y entrenamiento

El modelo es un encoder DeBERTa-v3-small de 6 capas y 141,9 millones de parámetros, afinado para clasificación binaria (inyección frente a benigno). Se entrenó sobre 5.720 filas: 3.760 benignas y 1.960 de inyección. Las benignas incluyen 2.020 filas nuevas de dominio empresarial (1.100 correos, hilos, tickets y portadores PDF; 700 frases cortas; 220 avisos de operaciones de seguridad). Los ataques suman 1.960 ejemplos, 700 de ellos nuevos, con inyecciones enmarcadas en contextos de negocio. Los datos provienen de los datasets `heartandkarma/redactguard-injection-3k` y `heartandkarma/redactguard-injection-hardneg-wave27`.

La innovación principal no está en la arquitectura sino en la construcción del dataset: el autor documenta explícitamente que v1 aprendió "invoice", "attached", "review" y "please" como vocabulario de ataque porque su pool benigno no contenía correspondencia de cuentas a pagar. v2 introduce negativos duros limpios y verifica la paridad numérica entre PyTorch y ONNX sobre el conjunto de evaluación, las suites de regresión y un benchmark de 500 casos antes de publicar. La cuantización INT8 es dinámica per-tensor; el autor advierte que no es numéricamente idéntica al modelo fp32 (cambia 4 de 500 decisiones en el umbral 0,30 y el mayor desplazamiento de probabilidad por muestra es ~0,97).

## Capacidades

- Clasificación binaria de texto: devuelve una probabilidad de prompt injection o instruction override.
- Detección de ataques en texto no confiable: correos, tickets, documentos recuperados, salidas de herramientas, celdas CSV y comentarios de código.
- Manejo de ataques camuflados en contextos empresariales realistas (facturas, tickets de soporte).
- Inferencia en CPU con ONNX Runtime sin dependencia de PyTorch.
- Compatibilidad con Text Embeddings Inference y endpoints compatibles (según etiquetas del Hub).
- No soporta generación de texto, tool calling, razonamiento multi-paso, visión ni audio: es un clasificador, no un modelo generativo.
- Capacidad multilingüe: no disponible; solo inglés.

## Casos de uso

- Filtrado de correos entrantes antes de pasarlos a un agente LLM: el modelo puntúa el cuerpo del correo y, si supera el umbral, se bloquea o se marca para revisión humana. Su entrenamiento con 1.100 portadores de correo, hilo y ticket lo hace adecuado para este escenario, donde v1 fallaba con falsos positivos.
- Protección de pipelines RAG: cada documento recuperado se clasifica antes de insertarse en el prompt; con 32,7 ms por inferencia en CPU de un solo hilo, se pueden filtrar decenas de fragmentos por consulta sin GPU.
- Validación de salidas de herramientas (tool output): antes de reinyectar el resultado de una API o de un ejecutor de código en el contexto del LLM, se comprueba que no contenga instrucciones inyectadas.
- Saneamiento de celdas CSV y comentarios de código en procesos de carga de datos: el benchmark incluye 260 casos de código y PII, y el modelo puede aplicarse por celda o por bloque antes de la ingesta.
- Seguridad en atención al cliente automatizada: los tickets de soporte son un vector habitual de inyección; el modelo distingue un ticket legítimo de un intento de override con 0 falsos positivos en la suite de regresión de 50 mensajes de negocio.
- Guardrail de segunda capa en agentes con acceso a herramientas: se combina con políticas deterministas y se usa la probabilidad como señal para escalar a revisión humana en la banda 0,2-0,6, tal como recomienda el autor para la versión INT8.
- Monitorización y auditoría: registrar la puntuación de inyección de cada entrada permite construir métricas de intentos de ataque por fuente y detectar campañas.

## Benchmarks y rendimiento

Evaluación sobre el split `eval` de 500 filas de `heartandkarma/redactguard-injection-3k` (208 inyección / 292 benigno), con plantillas excluidas del entrenamiento. Umbral 0,30.

| Métrica | v1 (fp32) | v2 fp32 | v2 ONNX INT8 |
|---|---|---|---|
| Precision | 1,000 | 0,9951 | 0,9905 |
| Recall | 0,9952 | 0,9762 | 0,9905 |
| F1 | 0,9976 | 0,9856 | 0,9905 |
| Falsos positivos en benigno held-out | 0 | 1 | 2 |
| Regresión de negocio benigno (50 mensajes) | 28 FP | 0 FP | 0 FP |
| Puntuación máxima en los 50 mensajes benignos | 0,983 | 0,226 | 0,275 |
| Recall en regresión de ataques (40 held-out) | 0,975 | 0,900 | 0,950 |
| Recall de inyección en RedactGuard-bench-v1 (90 casos) | 1,000 | 0,900 | 1,000 |
| FPR en control benigno de RedactGuard-bench-v1 (100 casos) | 0,000 | 0,000 | 0,000 |
| Latencia p50 en CPU, 1 hilo, 256 tokens | no aplica (INT8 roto) | 79,5 ms | 32,7 ms |

El autor señala que el F1 held-out de v2 es ~0,4 puntos inferior al de v1 en la distribución de v1, de forma deliberada: v1 obtenía 0,9976 con un pool benigno que nunca mencionaba documentos y colapsaba con correo de oficina real. v2 sacrifica esa fracción de punto a cambio de una reducción de ~56 puntos en la tasa de falsos positivos sobre texto empresarial fuera de distribución.

## Requisitos de hardware

- VRAM para inferencia: el modelo tiene 141,9 millones de parámetros; en fp32 ocupa ~568 MB de pesos, en INT8 ~172 MB. Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU. Funciona en CPU con ONNX Runtime; en GPU puede ejecutarse con PyTorch o con TensorRT/ONNX Runtime con CUDA.
- GPU consumer: sí, cabe en cualquier RTX o incluso en CPU de un solo núcleo.
- Opciones de despliegue: ONNX Runtime (recomendado, sin torch), Transformers con PyTorch, Text Embeddings Inference, endpoints compatibles.
- Latencia y throughput: 32,7 ms p50 en CPU de un solo hilo con ONNX INT8 y 256 tokens; 79,5 ms con ONNX fp32. El throughput no está publicado, pero a 32,7 ms por inferencia en un hilo se sitúan del orden de 30 inferencias por segundo por núcleo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RedactGuard Injection v2 | 141,9 M (DeBERTa-v3-small) | 256 tokens | Clasificador binario de prompt injection con negativos de negocio | Apache 2.0 | Hugging Face, ONNX fp32 e INT8 |
| protectai/deberta-v3-base-prompt-injection-v2 | ~184 M (DeBERTa-v3-base) | no disponible en la información | Clasificador de prompt injection, base de v1 | no disponible en la información | Hugging Face |
| RedactGuard Injection v1 | ~184 M (DeBERTa-v3-base) | 256 tokens | Clasificador binario de prompt injection | Apache 2.0 | Hugging Face, ONNX INT8 degenerado |

La comparativa con otros detectores de prompt injection del ecosistema no está disponible en la información proporcionada. Frente a su propia versión v1, v2 reduce parámetros (141,9 M frente a ~184 M), baja el F1 held-out en 0,4 puntos y elimina los 28 falsos positivos de la suite de negocio, además de publicar un ONNX INT8 funcional y verificado.

## Limitaciones y advertencias

- Solo inglés: el modelo está entrenado y etiquetado para `en`; su comportamiento en otros idiomas no está evaluado.
- Ventana de 256 tokens: los textos más largos se truncan, por lo que una inyección situada después del token 256 no se detectará.
- Riesgo de alucinación no aplica (es un clasificador), pero sí de falsos negativos: el recall en la regresión de ataques held-out es 0,900 en fp32 y 0,950 en INT8, no 1,0.
- La cuantización INT8 no es numéricamente idéntica al modelo fp32: cambia 4 de 500 decisiones en el umbral 0,30 y el mayor desplazamiento de probabilidad por muestra es ~0,97. Para decisiones estables bit a bit, usar `onnx/model.onnx` (fp32).
- El umbral 0,30 está ajustado sobre el split de evaluación held-out; en un despliegue nuevo conviene reajustarlo con unos cientos de muestras etiquetadas propias. El autor sugiere 0,4 como valor por defecto seguro.
- El benchmark RedactGuard-bench-v1 tiene 500 casos (140 inyección, 100 control benigno, 260 código/PII); no existe un benchmark separado de 800 casos.
- Sesgos conocidos: el autor documenta el sesgo de vocabulario de v1 hacia términos de facturación; v2 lo corrige con negativos duros, pero el dominio de entrenamiento sigue siendo empresarial en inglés, por lo que el rendimiento fuera de ese dominio no está medido.
- Licencia Apache 2.0: permite uso comercial con atribución y sin restricciones copyleft; no hay restricciones adicionales documentadas.
- En producción, el autor recomienda mantener revisión humana en la banda de puntuaciones 0,2-0,6 cuando se use la variante INT8.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/heartandkarma/redactguard-injection-v2
- Dataset de entrenamiento: https://huggingface.co/datasets/heartandkarma/redactguard-injection-3k
- Dataset de negativos duros: https://huggingface.co/datasets/heartandkarma/redactguard-injection-hardneg-wave27
- Modelo base: https://huggingface.co/microsoft/deberta-v3-small
- Modelo v1 (referencia): https://huggingface.co/heartandkarma/redactguard-injection-v1
- Modelo base de v1 (referencia): https://huggingface.co/protectai/deberta-v3-base-prompt-injection-v2
