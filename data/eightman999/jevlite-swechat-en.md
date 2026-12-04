# eightman999/jevlite-swechat-en

## Resumen

JevLite-SWEChat-EN es una cabeza de clasificación y enrutamiento para sesiones de agentes de código, desarrollada por el usuario eightman999 y publicada bajo licencia ODC-BY. No es un modelo generativo: se trata de una arquitectura de "decisión tipada" (typed-decision) en la que un encoder ModernBERT-base lee el estado de una sesión de agente junto con un esquema de pregunta embebido (texto de la pregunta y etiquetas candidatas como tokens marcadores), y una cabeza lineal por etiqueta produce probabilidades mediante softmax agrupado para cada pregunta.

El modelo resuelve un problema concreto en pipelines de agentes de código: decidir antes de ejecutar un turno si la petición del usuario requerirá ejecución de herramientas y cuánta complejidad tendrá, y revisar después del turno si el usuario previsiblemente rechazará la respuesta y cuál debería ser la siguiente acción. Está entrenado sobre el dataset SWE-chat (SALT-NLP), del que deriva las etiquetas de forma determinista a partir del recuento de llamadas a herramientas y de la anotación `prompt_pushback` del prompt siguiente.

Su relevancia actual radica en que ofrece decisiones calibradas y ligeras (1,5 GB de repo, ejecutable en la Neural Engine de Apple con latencias de 7,5 a 29,3 ms) que pueden insertarse como router en un arnés de agente sin coste de generación. El modelo base es answerdotai/ModernBERT-base, con contexto de entrenamiento limitado a 512 tokens y soporte de inglés y japonés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder ModernBERT-base con cabeza lineal por etiqueta y softmax agrupado (typed-decision) |
| Parametros totales | No disponible (deriva de ModernBERT-base; el repo pesa 1,5 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (max_len de entrenamiento); buckets Core ML de 128, 256 y 512 |
| Tipos de cuantizacion | fp16 en los paquetes Core ML; checkpoint PyTorch sin cuantizar indicada |
| Idiomas soportados | Ingles y japones |
| Licencia | ODC-BY |
| Formato de pesos | Checkpoint PyTorch (runtime Open Jev/JevLite) y paquetes Core ML (.mlpackage) |

## Arquitectura y entrenamiento

La arquitectura es un encoder ModernBERT-base que recibe como entrada el estado de la sesión más un esquema de pregunta embebido mediante tokens marcadores. Sobre la representación del marcador de cada etiqueta se aplica una cabeza lineal y un softmax agrupado por pregunta, de modo que el modelo no genera texto sino que emite distribuciones de probabilidad sobre etiquetas discretas. Las cuatro preguntas son `tool_needed` (sí/no), `complexity` (0-3), `needs_correction` (sí/no) y `next_action` (correction/continue/done), con etiquetas derivadas de forma determinista del ground truth de SWE-chat.

El entrenamiento usó 64.000 estados de entrenamiento muestreados de forma disjunta por sesión de SWE-chat (incluyendo las 5.275 filas del pool japonés), 6.000 de validación y 12.000 de test, con max_len 512, 3 épocas, batch 16 y learning rate 3e-5, seleccionando el mejor checkpoint por validación. Se ajustaron temperaturas por tipo de pregunta sobre validación ([1.3, 1.1, 1.2]) para calibrar las probabilidades, con ECE calibrado de 0,016 para `tool_needed` y 0,026 para `needs_correction`. La conversión a Core ML usa fp16 con arquitectura orientada a la Neural Engine y target de despliegue macOS 26.

## Capacidades

- Clasificación pre-turno: predice `tool_needed` (si la petición requerirá ejecución de herramientas) y `complexity` (número esperado de llamadas: 0, 1-3, 4-12, 13+).
- Revisión post-turno: predice `needs_correction` (si el usuario rechazará el turno) y `next_action` (correction, continue, done).
- Enrutamiento por confianza: a umbral 0,90 cubre el 22,8% de las decisiones con una precisión del 0,947, lo que permite derivar solo los casos de alta confianza y escalar el resto.
- Soporte multilingüe parcial: inglés y japonés, con rendimiento inferior en japonés para `complexity`.
- Ejecución en Apple Neural Engine mediante paquetes Core ML con buckets fijos de longitud.
- No soporta generación de texto, tool calling directo, agentes multi-paso ni razonamiento: es exclusivamente una cabeza de decisión.

## Casos de uso

- Enrutamiento pre-turno en arneses de agente: antes de procesar una petición, el modelo decide si hace falta ejecutar herramientas; si `tool_needed` es "no" con alta confianza, el orquestador puede responder sin invocar el bucle de herramientas y ahorrar latencia y coste.
- Planificación de presupuesto de herramientas: la predicción de `complexity` (0-3) permite asignar un límite de llamadas o elegir un modelo mayor o menor según la carga esperada del turno.
- Detección de rechazo del usuario: tras la respuesta del asistente, `needs_correction` anticipa si el usuario protestará, lo que permite activar revisión adicional o reformulación antes de que el usuario responda.
- Decisión de continuación de sesión: `next_action` (correction/continue/done) puede cerrar automáticamente sesiones terminadas o marcar las que requieren corrección, reduciendo turnos innecesarios en producción.
- Despliegue en local en Mac: los paquetes Core ML con latencias de 7,5 ms (128 tokens) a 29,3 ms (512) permiten integrar el router en herramientas de desarrollo para macOS sin GPU dedicada.
- Filtrado y priorización de logs de sesiones: al clasificar sesiones por complejidad y necesidad de corrección, se pueden priorizar las sesiones problemáticas para revisión humana o análisis de calidad.
- Enrutamiento con abstención: usando el umbral de confianza de 0,90, solo el 22,8% de las decisiones se toman automáticamente con precisión 0,947, y el resto se derivan a un clasificador mayor o a revisión, lo que encaja en pipelines con requisitos estrictos de precisión.

## Benchmarks y rendimiento

Resultados en el split de test retenido (12.000 decisiones, temperaturas calibradas):

| Pregunta | Accuracy | Macro F1 | Baseline mayoritaria |
|---|---|---|---|
| tool_needed | 0,825 | 0,823 | 0,509 |
| complexity | 0,576 | 0,474 | 0,491 |
| needs_correction | 0,594 | 0,590 | 0,549 |
| next_action | 0,519 | 0,433 | 0,451 |

Datos adicionales: enrutamiento por confianza a umbral 0,90 con cobertura del 22,8% y accuracy 0,947; ECE calibrado de 0,016 (`tool_needed`) y 0,026 (`needs_correction`); en filas con prompt en japonés, `tool_needed` alcanza 0,767 de accuracy. En Core ML sobre un MacBook Pro M2 Max, latencia mediana de `token_logits` en la Neural Engine de 7,5 ms (secuencia 128), 11,3 ms (256) y 29,3 ms (512), con una concordancia de decisión del 100% frente a la referencia PyTorch en 120 decisiones retenidas (error absoluto máximo de logit 0,023, MAE de confianza 0,0005).

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; al derivar de ModernBERT-base y pesar el repo 1,5 GB, la inferencia en fp32 requiere previsiblemente unos pocos GB y en fp16 aproximadamente la mitad, aunque el dato no está confirmado en la información disponible.
- GPU recomendadas: no se especifican; cualquier GPU capaz de ejecutar ModernBERT-base es suficiente. En Apple, los paquetes Core ML están optimizados para la Neural Engine (M2 Max medido).
- Cabe en GPU de consumo: sí, con alta probabilidad, dado el tamaño del modelo base; no se detallan modelos concretos.
- Opciones de despliegue: runtime Open Jev/JevLite (`JevLite.from_checkpoint`) con checkpoint PyTorch, y paquetes Core ML (`coreml/jevlite-128.mlpackage`, `jevlite-256.mlpackage`, `jevlite-512.mlpackage`, ~286 MB cada uno) para macOS 26.
- Latencia y throughput: latencia mediana en ANE de 7,5/11,3/29,3 ms según longitud; la primera carga compila para la ANE y tarda 10-20 s por paquete, por lo que se recomienda mantenerlos residentes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| JevLite-SWEChat-EN | No disponible (ModernBERT-base) | 512 | tool_needed 0,825 acc; complexity 0,576 acc | ODC-BY | Hugging Face, Core ML |
| JevLite-SWEChat-JA (hermano) | ModernBERT-ja-130m | 512 | Igual o mejor en la mayoría de preguntas según el autor | No disponible | Hugging Face |
| ModernBERT-base (modelo base) | No disponible | No disponible | No aplica (no es clasificador de sesiones) | No disponible | Hugging Face |

No se dispone de datos de otros routers de sesiones de agente comparables en la información proporcionada.

## Limitaciones y advertencias

- `needs_correction` hereda el techo de anotación de `prompt_pushback`, con un acuerdo entre anotadores reportado de ~0,79, lo que limita su precisión máxima.
- `complexity` es débil en sesiones con prompt en japonés (accuracy ~0,43), porque los estados de sesión son mayoritariamente logs de herramientas en inglés independientemente del idioma del prompt.
- El modelo se entrenó con la mezcla de agentes de SWE-chat (predominantemente Claude Code); la transferencia a otros arneses de agente no está medida.
- Las métricas de `complexity` (0,576 acc, 0,474 F1) y `next_action` (0,519 acc, 0,433 F1) están cerca o por debajo de la baseline mayoritaria, por lo que su uso en producción requiere validación propia.
- No genera texto ni ejecuta herramientas: es un componente de decisión que debe integrarse en un orquestador.
- El contexto está limitado a 512 tokens, lo que puede truncar estados de sesión largos.
- Licencia ODC-BY: permite uso comercial con atribución; conviene revisar los términos exactos antes de desplegar.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí de clasificaciones erróneas con confianza alta fuera de la distribución de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/eightman999/jevlite-swechat-en
- Dataset SWE-chat: https://huggingface.co/datasets/SALT-NLP/SWE-chat
- Modelo base ModernBERT-base: https://huggingface.co/answerdotai/ModernBERT-base
- Modelo hermano JevLite-SWEChat-JA: no disponible (enlace no proporcionado en la información)
