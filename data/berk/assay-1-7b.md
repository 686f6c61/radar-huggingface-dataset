# Berk/assay-1.7b

## Resumen

assay-1.7b es un modelo de decisión tipada construido sobre el backbone Qwen3-1.7B-Base mediante un adaptador LoRA fusionado en los pesos finales. Lo desarrolla el autor independiente Berk y su propósito no es generar texto, sino responder preguntas estructuradas sobre un estado dado: preguntas booleanas (sí/no), de elección entre 2 y 255 opciones descritas y de puntuación sobre 2 a 10 niveles ordenados. Para cada pregunta devuelve una distribución de probabilidad, una confianza calibrada y una puntuación de evidencia, de modo que la salida nunca puede salirse del esquema definido.

La relevancia del modelo está en su enfoque de abstención: incorpora umbrales de predicción conformal ajustados sobre un conjunto de calibración, lo que le permite no responder cuando no tiene evidencia suficiente en lugar de adivinar. En tareas no vistas durante el entrenamiento actúa sobre el 68% de las preguntas booleanas con un 11,6% de error y sobre el 53% de las de elección con un 6,3% de error, con una precisión global de 0,752.

Con 1.720.574.976 parámetros y un repositorio de 3,5 GB en safetensors, es un modelo pequeño orientado a clasificación zero-shot y salida estructurada, no a generación libre. Está publicado bajo licencia Apache 2.0 y solo declara soporte de inglés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder (Qwen3-1.7B-Base) con adaptador LoRA fusionado y cabeza de evidencia lineal |
| Parámetros totales | 1.720.574.976 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible en la información proporcionada (pesos publicados en safetensors; evaluación en bf16) |
| Idiomas soportados | en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (pesos fusionados) y adaptador LoRA en `adapter/`; cabeza de evidencia en `assay_head.safetensors` |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-1.7B-Base y se ajusta con un LoRA de rango 16, alpha 32, learning rate 5e-05, una época, batch 8 con acumulación 1. Los pesos fusionados están en el repositorio y cargan con transformers como cualquier checkpoint de Qwen. La decisión se lee directamente de los logits del siguiente token sobre los tokens de etiqueta de las opciones en una única posición de decisión, de modo que se aprovecha la competencia zero-shot del modelo base. Las preguntas se organizan como ramas aisladas sobre un estado compartido mediante máscara de atención en bloque y posiciones reiniciadas, lo que garantiza que las peticiones empaquetadas y las separadas produzcan resultados idénticos.

El entrenamiento usa entropía cruzada contra objetivos suaves: distribuciones humanas de etiquetas cuando la fuente las tiene, niveles suavizados con SORD para preguntas ordinales y one-hot en el resto. Las opciones de elección se barajan por ejemplo. Una cabeza de evidencia lineal sobre el token de decisión predice si el estado respalda la pregunta y se entrena con negativos de pasaje intercambiado. Se ajusta una temperatura global de 1,210 sobre el split de calibración de las tareas de entrenamiento y se aplica sin cambios en el resto.

## Capacidades

- Decisión booleana (sí/no) sobre un estado textual, con probabilidad calibrada por pregunta.
- Elección entre 2 y 255 opciones descritas, devolviendo distribución sobre todas ellas.
- Puntuación ordinal sobre 2 a 10 niveles, con suavizado SORD en el entrenamiento.
- Salida estructurada garantizada: al no generar texto, ninguna respuesta puede quedar fuera de esquema.
- Abstención conformal: umbrales de conjunto de predicción y de actuación devueltos como `act` y `set` en cada respuesta.
- Puntuación de evidencia por pregunta mediante cabeza lineal dedicada.
- Procesamiento empaquetado de múltiples preguntas sobre un mismo estado con coste casi constante.
- Clasificación zero-shot en inglés y clasificación de texto genérica.
- Compatible con text-generation-inference y endpoints compatibles según los tags del repositorio.
- No soporta tool calling, agentes multi-paso, visión, audio ni generación de texto libre.

## Casos de uso

- Moderación y filtrado de contenido: enviar un texto como estado y preguntas booleanas tipadas (por ejemplo, si es ofensivo o si infringe una política) permite obtener una probabilidad calibrada y descartar automáticamente los casos en que el modelo se abstiene, derivándolos a revisión humana.
- Enrutamiento de tickets de soporte: con preguntas de elección entre categorías descritas se clasifica cada incidencia en un único paso forward, y el conjunto de predicción indica cuándo varias categorías son plausibles y hace falta un agente humano.
- Extracción de atributos verificables: sobre un pasaje se lanzan varias preguntas booleanas empaquetadas (autorización, plazo, condición) con un coste de latencia casi plano, adecuado para pipelines de validación documental.
- Evaluación de respuestas en sistemas RAG: dado un contexto y una respuesta candidata, preguntas booleanas de soporte y de contradicción con umbral de abstención permiten descartar respuestas no fundamentadas antes de mostrarlas.
- Encuestas y anotación asistida: las preguntas de puntuación ordinal permiten asignar niveles (satisfacción, gravedad, urgencia) con distribución de probabilidad, útil para preetiquetar grandes volúmenes y priorizar la revisión humana.
- Clasificación zero-shot en dominios nuevos: al actuar con error controlado sobre tareas no vistas (68% de actuación con 11,6% de error en booleanas), sirve para prototipar clasificadores sin datos etiquetados y refitear después los umbrales conformales con `python -m assay.conformal`.
- Control de calidad en generación estructurada: verificar con preguntas tipadas que un JSON generado por otro modelo cumple las condiciones exigidas antes de aceptarlo en producción.

## Benchmarks y rendimiento

| Split | n | Precisión | Brier | NLL | ECE | Errores con confianza |
|---|---|---|---|---|---|---|
| Tareas vistas (dev), raw | 5513 | 0,740 | 0,359 | 0,700 | 0,055 | 0,041 |
| Tareas vistas (dev), escalado | 5513 | 0,740 | 0,355 | 0,680 | 0,035 | 0,029 |
| Tareas no vistas (holdout), raw | 2020 | 0,751 | 0,338 | 0,626 | 0,056 | 0,032 |
| Tareas no vistas (holdout), escalado | 2020 | 0,752 | 0,334 | 0,601 | 0,024 | 0,022 |
| kev transfer-v4 dev, raw | 764 | 0,669 | 0,451 | 0,789 | 0,143 | 0,064 |
| kev transfer-v4 dev, escalado | 764 | 0,670 | 0,436 | 0,743 | 0,115 | 0,039 |

Desglose por fuente en transfer-v4 (extracto): sciq 0,888 de precisión con ECE 0,070; qnli 0,875 con ECE 0,087; tweet_offensive 0,725; paws 0,662; emotion 0,595; mmlu 0,569; contrastive_deadline 0,300 con ECE 0,443; contrastive_authorization 0,525.

Abstención sobre tareas no vistas: booleanas con cobertura 0,87, tamaño de conjunto 1,17 y tasa de actuación del 68% con 11,6% de error entre las actuadas; elección con cobertura 0,92, tamaño 1,62 y 53% de actuación con 6,3% de error; puntuación con cobertura 0,79 y tamaño 2,35 sin umbral de actuación. En el suite de transferencia: booleanas 0,78 de cobertura y 72% de actuación con 21,3% de error; elección 0,92 y 43% con 11,6%.

Latencia en una RTX 5090 en bf16 con transformers: 17,8 ms para 1 pregunta empaquetada frente a 17,9 ms separada; 19,7 ms para 6 empaquetadas frente a 106,6 ms separadas; 21,1 ms para 12 frente a 212,2 ms; 32,1 ms para 24 frente a 428,7 ms.

## Requisitos de hardware

- VRAM estimada: alrededor de 3,5 GB en bf16 para los pesos fusionados, más overhead de activaciones y de la cabeza de evidencia; el repositorio ocupa 3,5 GB.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para bf16; se ha medido latencia en una RTX 5090.
- Cabe en GPU de consumo: sí, en tarjetas de 8 GB o más (RTX 3060 Ti, 4060 Ti, 4070, 4080, 4090, 5090).
- Opciones de despliegue: transformers (carga como checkpoint Qwen estándar), text-generation-inference y endpoints compatibles según los tags; el servidor propio `assay.server` gestiona preguntas empaquetadas y devuelve `act` y `set`.
- Latencia: 17,8 ms con una pregunta y 32,1 ms con 24 preguntas empaquetadas sobre un mismo estado en RTX 5090; el empaquetado reduce el coste de 24 preguntas de 428,7 ms a 32,1 ms.
- Throughput: no disponible de forma explícita más allá de las latencias por lote de preguntas.

## Comparativa con modelos similares

| Modelo | Tamaño | Tareas no vistas (precisión / Brier) | transfer-v4 (precisión / Brier) | Licencia |
|---|---|---|---|---|
| assay-0.6b | 0,6B | 0,704 / 0,397 | 0,636 / 0,499 | no disponible |
| assay-1.7b | 1,7B | 0,752 / 0,334 | 0,670 / 0,436 | Apache 2.0 |
| assay-4b | 4B | 0,803 / 0,271 | 0,784 / 0,302 | no disponible |
| assay-8b | 8B | no disponible en el extracto | no disponible en el extracto | no disponible |

La comparativa con modelos de clasificación zero-shot convencionales no está disponible en la información proporcionada; la familia Assay es la referencia directa publicada por el autor.

## Limitaciones y advertencias

- Solo declara inglés; el rendimiento en otros idiomas no está evaluado.
- No genera texto: no sirve para tareas generativas, resumen, traducción ni diálogo.
- Los umbrales conformales se ajustaron sobre el split de calibración de las tareas de entrenamiento; la garantía de cobertura solo es válida para entradas con esa distribución. En el suite de transferencia la tasa de error entre respuestas actuadas sube al 21,3% en booleanas.
- Las preguntas de puntuación suelen no tener umbral de actuación porque la precisión de nivel exacto no es la noción de error adecuada para respuestas ordinales.
- Riesgo de calibración deficiente en dominios alejados: ECE de 0,443 en contrastive_deadline y 0,391 en contrastive_authorization dentro de transfer-v4.
- Dependencia del backbone Qwen3-1.7B-Base, por lo que hereda sus sesgos de los datos de preentrenamiento.
- El repositorio tiene solo 127 descargas y 0 likes en el momento de la consulta, lo que implica poca validación externa.
- La longitud de contexto no está documentada, lo que limita la planificación de estados largos.
- Licencia Apache 2.0 permite uso comercial, pero conviene refitear los umbrales con datos propios antes de desplegar en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Berk/assay-1.7b
- Colección Assay: https://huggingface.co/collections/Berk/assay-calibrated-typed-decisions-6ab2fcb2b7eea0b7aaf785ab
- Código, servidor y receta de entrenamiento: https://github.com/bgokden/assay
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B-Base
- assay-0.6b: https://huggingface.co/Berk/assay-0.6b
- assay-4b: https://huggingface.co/Berk/assay-4b
- Suite pública de transferencia: https://huggingface.co/datasets/jaredpalmer/kev-suites
