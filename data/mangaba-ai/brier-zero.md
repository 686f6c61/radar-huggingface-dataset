# mangaba-ai/brier-zero

## Resumen

Brier-0 es un modelo de clasificación de texto en portugués desarrollado por Mangaba AI, especializado en decisiones tipadas con probabilidades calibradas (esquema de puntuación de Brier). Se construye como un adaptador LoRA sobre el modelo base mlx-community/Qwen3-4B-Instruct-2507-4bit y se destila a partir de un modelo profesor de mayor tamaño, mangaba-titan (Qwen3.5-122B-A10B), servido en GPUs propias de Mangaba AI.

El modelo resuelve la tarea de emitir decisiones estructuradas en portugués con tres tipos de salida: elección entre opciones (`choice`), puntuación numérica (`score`) y respuesta sí/no (`noul`). Su relevancia reside en la calibración probabilística: el error de calibración esperado (ECE) baja de 0,055 en la versión anterior (Brier v5) a 0,028 en el subconjunto sintético. El paquete `brier` permite además ejecutarlo en modo cascada, consultando al profesor cuando la confianza del alumno es inferior a 0,9.

La arquitectura subyacente es la del Qwen3-4B-Instruct-2507 (transformer denso de 4.000 millones de parámetros en cuantización de 4 bits), sobre el que se aplica un ajuste LoRA. El repositorio ocupa 0,1 GB y la licencia es propietaria de Mangaba AI, con acceso bajo solicitud.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3-4B-Instruct-2507) con adaptador LoRA |
| Parametros totales | 4.000 millones (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (modelo base mlx-community/Qwen3-4B-Instruct-2507-4bit) |
| Idiomas soportados | Portugués (pt, pt-br) |
| Licencia | mangaba-ai-proprietaria (acceso bajo solicitud) |
| Formato de pesos | no disponible (adaptador LoRA sobre base MLX en 4 bits) |

## Arquitectura y entrenamiento

Brier-0 parte del modelo Qwen3-4B-Instruct-2507 en cuantización de 4 bits de la comunidad MLX, sobre el que se aplica un ajuste LoRA. La innovación principal es el proceso de destilación desde el profesor mangaba-titan (Qwen3.5-122B-A10B, servido en 2× NVIDIA L40S). El profesor se usa sin sesgo de posición: la distribución sobre las etiquetas se calcula como la media de dos órdenes de opciones distintas. La destilación se aplica solo en tareas de elección y sí/no, y únicamente cuando el profesor coincide con la etiqueta de referencia (oro); en tareas de escala el profesor es más débil que el alumno y no se destila.

Cuando los anotadores discrepan sobre la etiqueta de referencia, el objetivo de entrenamiento pasa a ser la predicción del profesor. La función de pérdida incluye el escore de Brier y un término de consistencia entre las dos órdenes de opciones. El modelo se ofrece en dos modos de uso: `zero-local` (solo los pesos del alumno) y `zero` (cascada que consulta al profesor cuando la confianza es inferior a 0,9, lo que ocurre en aproximadamente el 36 % de las preguntas). El umbral se seleccionó exclusivamente sobre el conjunto de validación.

## Capacidades

- Clasificación de texto en portugués con salidas tipadas: `choice` (selección entre opciones), `score` (puntuación numérica) y `noul` (sí/no).
- Probabilidades calibradas con escore de Brier; ECE de 0,028 en el subconjunto sintético.
- Modo cascada opcional que delega en el profesor mangaba-titan cuando la confianza del alumno es baja (umbral 0,9).
- Soporte de instrucciones y criterios por campo dentro de una misma consulta (por ejemplo, clasificar un texto en un sector concreto con definiciones por opción).
- Uso mediante el paquete `brier` de Python, con endpoint compatible con OpenAI para el profesor.
- Capacidades multilingües limitadas al portugués; no se documentan capacidades de visión, audio ni tool calling.

## Casos de uso

- Clasificación de tickets de soporte: el modelo recibe el texto de una incidencia y un campo `choice` con criterios por departamento (por ejemplo, `suporte` frente a `logistica`), y devuelve la categoría con probabilidad calibrada; la calibración permite fijar umbrales de derivación a revisión humana.
- Enrutamiento de solicitudes en atención al cliente: con salidas `choice` y `noul`, se puede decidir si una consulta requiere escalado o qué equipo debe atenderla, usando la confianza para activar la cascada cuando el alumno duda.
- Evaluación de riesgo y fraude en portugués: la línea de modelos de Mangaba AI se orienta a decisión, riesgo y fraude; las salidas `score` permiten obtener puntuaciones numéricas calibradas sobre textos de clientes o transacciones descritas.
- Análisis de sentimiento y redes sociales: el modelo se ha evaluado en tweetSentBR (68,8 % en modo local); en este dominio el modo `zero-local` es preferible al cascada, ya que el profesor es más débil que el alumno.
- Moderación y etiquetado de contenido: las preguntas de tipo sí/no con probabilidades calibradas permiten establecer umbrales de revisión y medir la incertidumbre por caso.
- Sistemas de decisión en producción con presupuesto de cómputo limitado: el alumno de 4 bits puede ejecutarse localmente y solo las consultas de baja confianza (~36 %) se envían al profesor, reduciendo coste y latencia media.

## Benchmarks y rendimiento

Resultados publicados en la model card (mismos prompts que la referencia Jev, ítem a ítem):

| Conjunto | Brier-0 cascada | Brier-0 local | Brier v5 | Jev (referencia) |
|---|---|---|---|---|
| Sintético, subconjunto limpio (n=590) | 92,0 % | 89,3 % | 88,6 % | 91,5 % |
| Sintético, completo (n=779) | 81,4 % | 79,3 % | 77,5 % | 79,5 % |
| ASSIN2 (n=500) | 78,8 % | 78,6 % | 78,6 % | 78,2 % |
| B2W (n=500) | 74,8 % | 75,8 % | 75,8 % | 66,8 % |
| tweetSentBR (n=250) | 66,0 % | 68,8 % | 70,8 % | 67,6 % |

Notas de la model card: el subconjunto limpio son 590 preguntas donde los anotadores coinciden; en las 189 restantes del conjunto sintético el oro está contestado y todos los modelos aciertan entre el 42 % y el 48 %. La diferencia cascada frente a Jev en el subconjunto limpio es de +0,5 puntos y no es significativa. La cascada empeora en B2W y tweetSentBR porque en esos dominios el profesor es más débil que el alumno. La parte de entrenamiento de B2W entra en el entrenamiento desde la versión v5, por lo que B2W es del mismo dominio. No se han medido aún en Brier-0 la resistencia a inyección de prompts ni el rendimiento con textos largos; las mediciones conocidas de esos aspectos son de la versión v5. El ECE en el conjunto sintético baja de 0,055 (v5) a 0,028.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; al tratarse de un modelo base de 4.000 millones de parámetros en cuantización de 4 bits, el peso ocupa aproximadamente 2-3 GB, por lo que cabe en GPUs de consumo.
- GPU recomendadas: no disponibles en la documentación; el profesor de la cascada se sirve en 2× NVIDIA L40S según la model card.
- Cabe en GPU de consumo: sí, previsiblemente en tarjetas con 8 GB o más de VRAM, dado el tamaño del modelo base en 4 bits.
- Opciones de despliegue: paquete `brier` de Python (`pip install "brier @ git+https://github.com/Mangaba-ai/brier"`), con autenticación en Hugging Face para acceder al repositorio; el modo cascada requiere un endpoint compatible con OpenAI configurado mediante las variables `BRIER_PROFESSOR_URL`, `BRIER_PROFESSOR_MODELO` y `BRIER_PROFESSOR_CHAVE`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Brier-0 (local) | 4.000 M (base, LoRA) | no disponible | 89,3 % sintético limpio; 78,6 % ASSIN2; 75,8 % B2W; 68,8 % tweetSentBR | Propietaria (acceso bajo solicitud) | Hugging Face con acceso aprobado |
| Brier-0 (cascada) | 4.000 M + profesor 122B-A10B | no disponible | 92,0 % sintético limpio; 78,8 % ASSIN2; 74,8 % B2W; 66,0 % tweetSentBR | Propietaria | Requiere endpoint del profesor |
| Brier v5 | 4.000 M (base, LoRA) | no disponible | 88,6 % sintético limpio; 78,6 % ASSIN2; 75,8 % B2W; 70,8 % tweetSentBR | Propietaria | Versión anterior de la misma línea |
| Jev (referencia) | no disponible | no disponible | 91,5 % sintético limpio; 78,2 % ASSIN2; 66,8 % B2W; 67,6 % tweetSentBR | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia propietaria de Mangaba AI: el uso comercial requiere acceso aprobado y está sujeto a los términos del repositorio; la titularidad está registrada a nombre del fundador hasta la constitución de la empresa.
- El modelo base (mlx-community/Qwen3-4B-Instruct-2507-4bit) pertenece a sus autores y sigue su propia licencia (other), lo que condiciona el uso derivado.
- Sesgos conocidos: no documentados de forma específica; al entrenarse y evaluarse principalmente en portugués de Brasil, el rendimiento en otras variantes del portugués o en otros idiomas no está garantizado.
- Riesgo de alucinación: no evaluado en la documentación; al ser un modelo de clasificación con salidas restringidas, el riesgo se manifiesta como etiquetas incorrectas con confianza alta más que como texto inventado.
- Limitaciones de contexto: la longitud de contexto no está documentada y el rendimiento con textos largos no se ha medido en Brier-0 (solo en v5).
- Resistencia a inyección de prompts: no medida en Brier-0.
- La cascada empeora el rendimiento en dominios como B2W y tweetSentBR; para evaluaciones y redes sociales se recomienda el modo `zero-local`.
- El conjunto B2W es del mismo dominio que el entrenamiento desde la v5, por lo que sus resultados no son una medida limpia de generalización.
- En el subconjunto sintético con oro contestado (189 preguntas), todos los modelos aciertan entre el 42 % y el 48 %, lo que indica un techo de rendimiento en esos casos.
- El modo cascada depende de un endpoint externo; sin clave o con el profesor caído, responde solo el alumno y el motivo se registra en `cascata.falhas`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mangaba-ai/brier-zero
- Modelo base: https://huggingface.co/mlx-community/Qwen3-4B-Instruct-2507-4bit
- Repositorio del paquete `brier`: https://github.com/Mangaba-ai/brier
- Licencia: https://github.com/Mangaba-ai/brier/blob/main/LICENSE
- Informe técnico (Space): https://huggingface.co/spaces/mangaba-ai/brier-zero-artigo
- Planes: https://brier.mangaba.ia.br/#planos
- Colección de la línea Decisión, riesgo y fraude: https://huggingface.co/collections/mangaba-ai/mangaba-ai-decisao-risco-e-fraude-6b0c19cc13450a8df1d30192
- Web de Mangaba AI: https://mangaba.ia.br
- Todos los modelos de Mangaba AI: https://huggingface.co/mangaba-ai
