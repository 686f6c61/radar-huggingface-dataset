# inola-ai/decider-open

## Resumen

Inola Decider Open es un modelo de decisión de pesos abiertos de 3,76 mil millones de parámetros, desarrollado por inola-ai y derivado de Qwen3.5-4B. A diferencia de un modelo generativo al uso, no produce texto: dado un estado (un correo, un documento, un log o una conversación) y una pregunta tipada, devuelve probabilidades en un único forward pass. Soporta tres tipos de decisión: `noul` (sí/no), `choice` (selección entre 2 y 26 opciones) y `score` (puntuación sobre una rúbrica ordenada de hasta 36 niveles).

El modelo está pensado para tareas de enrutamiento, triaje, puertas de validación en pipelines, selección de opciones y puntuación basada en rúbricas. Su interés práctico radica en que sustituye la generación de texto por una cabeza de clasificación, lo que reduce la latencia y el coste por decisión a una sola pasada sobre la entrada. La versión 1.6.0 corresponde a los pesos del servicio decider-mini 1.6.0 en el formato de checkpoint abierto, e incorpora una nueva calibración en `prompt.json` ajustada sobre filas reservadas de los datos de entrenamiento.

Con 7,5 GB en bf16, cabe en una GPU de 16 GB con margen para lotes. Se integra con TypecastLM y con Transformers, y su licencia Apache-2.0 permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3.5-4B con cabeza de clasificación (score.weight) en lugar de la salida de generación de texto |
| Parametros totales | 3.759.694.784 (3,76B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el autor indica 7,5 GB en bf16) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (formato de checkpoint de `typecastlm`; compatible con `text-classification` de Transformers y con vLLM) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B (Alibaba Cloud, Apache-2.0) y sustituye la salida de generación de texto por una cabeza de clasificación (`score.weight`, una fila por etiqueta). Los pesos se han ajustado finos sobre datos de decisión. El checkpoint incluye un fichero `head.json` con las filas de cada marca (dos grafías de una letra, se lee la más fuerte) para lectores que aplican la cabeza por su cuenta, y un `prompt.json` con el fraseo de entrenamiento y la calibración (una temperatura por modo y un desplazamiento verdadero/falso para sí/no). La plantilla de chat escribe ella misma el hueco de respuesta, de modo que los dos mensajes de `prompt.json` (la línea de sistema y el turno de usuario) constituyen el prompt completo.

El formato de checkpoint de `typecastlm` incluye una tercera fila de veredicto (`unsure`) que el modo `noul` ignora. Tras las 39 etiquetas compartidas, las filas con formato `<kind>:<name>` corresponden a la cabeza de ese tipo de pregunta. No se detalla en la información disponible el volumen de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Clasificación de decisión en un único forward pass, sin generación de texto.
- Modo `noul`: respuesta sí/no con probabilidad `p(yes)`.
- Modo `choice`: una probabilidad por opción, entre 2 y 26 opciones.
- Modo `score`: una probabilidad por nivel sobre una rúbrica ordenada de hasta 36 niveles.
- Salida calibrada: temperaturas por modo y desplazamiento verdadero/falso ajustados sobre datos reservados.
- Integración como tarea `decision` de `transformers.pipeline` mediante el registro de `typecastlm.pipeline`.
- Uso directo como clasificador de texto estándar (`pipeline("text-classification")`) y en vLLM con `--runner pooling --convert classify` y `"use_activation": false`.
- Soporte en llama-server con `--embeddings --pooling last`.
- Capacidad multilingüe: limitada al inglés según la model card.
- No dispone de tool calling, razonamiento multi-paso ni modo thinking: su función es emitir probabilidades, no generar secuencias.

## Casos de uso

- Enrutamiento de correo entrante: dado el cuerpo de un correo y una pregunta tipo `choice` con las colas o departamentos disponibles, el modelo devuelve una probabilidad por cola y permite derivar el ticket al equipo correcto en una sola pasada.
- Triaje de incidencias: con un log o una alerta como estado y una pregunta `noul` ("¿requiere intervención inmediata?"), se obtiene `p(yes)` para priorizar la cola de trabajo.
- Puertas de validación en pipelines: insertar una llamada al modelo antes de publicar un documento o desplegar un cambio, con una pregunta `noul` sobre si se cumplen los criterios, y bloquear el flujo si la probabilidad cae por debajo de un umbral.
- Selección de opciones en agentes: cuando un agente debe elegir entre varias herramientas o rutas (hasta 26), el modo `choice` proporciona la distribución de probabilidad sobre cada opción sin coste de generación.
- Puntuación con rúbrica: evaluar la calidad de una respuesta o de un documento sobre una escala ordenada de hasta 36 niveles mediante el modo `score`, útil para control de calidad automatizado y para comparar variantes de un sistema.
- Moderación y clasificación de contenido: usar el modelo como clasificador zero-shot sobre textos cortos, aprovechando su compatibilidad con `text-classification` de Transformers para integrarlo en servicios existentes.
- Extracción de señales en procesos documentales: decidir si un documento cumple un requisito concreto (por ejemplo, "¿la factura está pagada?") a partir del texto, como en el ejemplo de la model card.

## Benchmarks y rendimiento

Resultados sobre los 231 ítems públicos de JevBench, con la calibración incluida en `prompt.json`:

| Tipo | Preguntas | Precisión ± EE | NLL | ECE |
|---|---|---|---|---|
| `noul` | 74 | 0,865 ± 0,040 | 0,398 | 0,083 |
| `choice` | 139 | 0,871 ± 0,029 | 0,370 | 0,046 |
| `score` | 18 | 0,778 ± 0,098 | 0,512 | 0,135 |
| Todos | 231 | 0,861 ± 0,023 | 0,390 | 0,059 |

La precisión es la proporción de preguntas en las que la respuesta más probable es la correcta, con su error estándar binomial; NLL es la log-probabilidad negativa media de la respuesta correcta; ECE es el error de calibración esperado de la confianza en la respuesta más probable (10 intervalos de igual anchura). Según el autor, la precisión está cerca de la de Jev 1.14 y los intervalos de confianza al 95 % se solapan en todos los grupos, por lo que la diferencia entre ambos modelos queda dentro del ruido de un conjunto tan pequeño; las 18 preguntas de tipo `score` aportan poca información.

## Requisitos de hardware

- VRAM estimada: 7,5 GB en bf16, según el autor; cabe en una GPU de 16 GB con margen para lotes.
- GPU recomendadas: tarjetas de 16 GB o más (por ejemplo, RTX 4090, A100, H100); no se detallan requisitos adicionales.
- Cabe en GPU de consumo: sí, en modelos con 16 GB o más de VRAM.
- Opciones de despliegue: `typecastlm` (paquete `typecastlm[local]>=1.3`), `transformers.pipeline` con la tarea `decision` o `text-classification`, vLLM (`--runner pooling --convert classify`, endpoint `/classify` con `"use_activation": false`) y llama-server (`--embeddings --pooling last`).
- Latencia y throughput: no disponibles; el autor solo indica que cada respuesta es un único forward pass sobre la entrada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inola Decider Open 1.6.0 | 3,76B | no disponible | Clasificación de decisión (sí/no, elección, puntuación) | Apache-2.0 | Pesos abiertos en Hugging Face |
| Jev 1.14 | no disponible | no disponible | Modelo de decisión comparable según JevBench | no disponible | no disponible |
| Qwen3.5-4B (modelo base) | 4B (aproximado por el nombre) | no disponible | Generación de texto | Apache-2.0 | Pesos abiertos en Hugging Face |

La comparación con Jev 1.14 se limita a los 231 ítems públicos de JevBench, donde las precisiones son 0,861 para Inola Decider Open y las del competidor quedan dentro del solapamiento de intervalos. No se dispone de datos de benchmarks de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Idiomas: la model card solo declara inglés; el rendimiento en castellano u otros idiomas no está evaluado.
- Conjunto de evaluación pequeño: 231 ítems públicos, con intervalos de confianza amplios y solo 18 preguntas de tipo `score`; las conclusiones sobre calidad son frágiles.
- Riesgo de calibración dependiente del dominio: la calibración se ajustó sobre filas reservadas de los datos de entrenamiento y puede no transferirse a distribuciones distintas.
- No genera texto: no sirve para tareas de generación, resumen, traducción ni razonamiento multi-paso; es exclusivamente un clasificador de decisión.
- Límites estructurales de las preguntas: máximo de 26 opciones en modo `choice` y de 36 niveles en modo `score`.
- La tercera fila de veredicto (`unsure`) del formato `typecastlm` se ignora en el modo `noul`, lo que puede afectar a la interpretación de la confianza si se espera ese comportamiento.
- Sesgos: no se documentan sesgos específicos en la información disponible; al derivar de Qwen3.5-4B, podría heredar sesgos del modelo base y de los datos de ajuste.
- Licencia Apache-2.0: permite uso comercial, pero debe conservarse el aviso `NOTICE` y la atribución a Qwen3.5-4B (Alibaba Cloud) como modelo base modificado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/inola-ai/decider-open
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Repositorio del arnés de evaluación: https://github.com/inola-ai/model-evals
- Paquete `typecastlm`: no disponible como enlace directo en la información proporcionada (se instala con `pip install "typecastlm[local]>=1.3"`)
