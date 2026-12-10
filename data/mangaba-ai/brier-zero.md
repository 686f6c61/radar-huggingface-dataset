# mangaba-ai/brier-zero

## Resumen

Brier-0 es un adaptador LoRA sobre el modelo cuantizado a 4 bits mlx-community/Qwen3-4B-Instruct-2507-4bit, desarrollado por mangaba-ai (Mangaba AI, en constitución, con titularidad registrada a nombre de su fundador Dheiver Santos). No es un modelo generativo de propósito general: es un modelo de decisión que produce etiquetas tipadas en portugués con probabilidades calibradas, orientado a tareas de clasificación y elección entre opciones predefinidas. Sucesor del Brier v5, incorpora una fase de destilación desde un modelo profesor de mayor tamaño (mangaba-titan, identificado como Qwen3.5-122B-A10B) servido en la infraestructura propia de Mangaba AI con 2 GPU NVIDIA L40S.

La propuesta diferencial es doble. Por un lado, el ajuste optimiza explícitamente la calibración mediante la inclusión del Brier score en la pérdida y un mecanismo de consistencia entre dos órdenes de presentación de las opciones, lo que reduce el sesgo de posición del profesor y del alumno. Por otro, el paquete `brier` permite ejecutar el modelo en modo cascada (`zero`), consultando al profesor cuando la confianza del alumno cae por debajo de 0,9 (aproximadamente el 36 % de las preguntas), o en modo local puro (`zero-local`).

El modelo es relevante para equipos que necesitan decisiones estructuradas y auditables en portugués (enrutamiento de tickets, clasificación de sentimiento, puntuaciones escalares) con una huella de despliegue pequeña, pero su licencia es propietaria y el acceso está restringido mediante gate. El repositorio ocupa 0,1 GB y el modelo base es un transformer denso de 4 000 millones de parámetros en formato MLX de 4 bits.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3-4B-Instruct-2507) con adaptador LoRA; pesos base cuantizados a 4 bits en formato MLX |
| Parámetros totales | 4 000 millones (modelo base); tamaño del adaptador no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 4 bits (formato MLX del modelo base); no se detallan otras variantes |
| Idiomas soportados | portugués (pt) |
| Licencia | mangaba-ai-proprietaria (licencia "other" con acceso mediante gate) |
| Formato de pesos | adaptador LoRA sobre pesos MLX de 4 bits; no se especifica safetensors ni GGUF |
| Modelo base | mlx-community/Qwen3-4B-Instruct-2507-4bit |
| Modelo profesor (destilación) | mangaba-titan (Qwen3.5-122B-A10B) |
| Tareas soportadas | `choice`, `score`, `noul` (elección, puntuación y nulo) |
| Tamaño del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B-Instruct-2507, un transformer denso de 4 000 millones de parámetros, en su versión cuantizada a 4 bits para MLX. Sobre esa base se aplica un ajuste LoRA que especializa el modelo en la emisión de decisiones tipadas con distribución de probabilidad sobre las opciones presentadas. La innovación principal no está en la arquitectura, sino en el procedimiento de destilación y en la función de pérdida.

El entrenamiento combina datos etiquetados con destilación desde mangaba-titan. El profesor se consulta únicamente en las tareas donde es fuerte (elección y sí/no) y solo cuando su respuesta coincide con la etiqueta de referencia; en tareas de escala el profesor es más débil que el alumno y no se usa. Para eliminar el sesgo de posición, la distribución del profesor sobre las etiquetas se calcula como media de dos órdenes de presentación de las opciones. En los casos donde los anotadores discrepan, el objetivo pasa a ser la salida del profesor. La pérdida incorpora el Brier score y un término de consistencia entre dos órdenes de opciones. El umbral de cascada (0,9) se seleccionó exclusivamente sobre el conjunto de validación.

## Capacidades

- Clasificación con elección entre opciones (`choice`): devuelve la etiqueta seleccionada junto con probabilidades calibradas.
- Puntuación escalar (`score`): asigna valores numéricos calibrados a un texto según criterios definidos.
- Respuesta nula (`noul`): permite que el modelo decline decidir cuando ninguna opción es adecuada.
- Calibración probabilística: el error de calibración esperado (ECE) en el conjunto sintético baja de 0,055 en v5 a 0,028 en Brier-0.
- Cascada opcional: en preguntas de elección y sí/no con confianza inferior a 0,9 consulta al profesor vía endpoint compatible con OpenAI; sin clave o con el profesor caído, responde solo el alumno e informa del motivo en `cascata.falhas`.
- Idioma: portugués exclusivamente.
- No se documentan capacidades de generación libre, código, matemáticas, visión, audio, tool calling ni razonamiento multi-paso. El modelo está diseñado para emitir decisiones estructuradas, no texto abierto.

## Casos de uso

- Enrutamiento de tickets de soporte: el modelo recibe el texto del cliente y un conjunto de sectores (`suporte`, `logistica`, etc.) y devuelve la etiqueta con probabilidad. El ejemplo de la model card ilustra exactamente este escenario; la calibración permite fijar umbrales de derivación a revisión humana.
- Clasificación de sentimiento en portugués: útil para monitorización de reseñas y redes sociales, aunque la model card advierte que en tweetSentBR la cascada rinde peor que el modo local, por lo que se recomienda `zero-local` en ese dominio.
- Puntuación de severidad o urgencia: la tarea `score` permite asignar valores calibrados a textos (por ejemplo, gravedad de una incidencia) y ordenar la cola de atención.
- Filtrado previo en pipelines de atención al cliente: con un modelo de 4 000 millones de parámetros en 4 bits, el coste por decisión es bajo y permite clasificar grandes volúmenes antes de invocar modelos mayores.
- Evaluación de respuestas en sistemas de anotación: la calibración explícita y el ECE bajo facilitan el uso como juez automático con umbrales de confianza documentados.
- Detección de casos ambiguos: la opción `noul` y la cascada permiten derivar a un modelo mayor o a un humano las decisiones de baja confianza, reduciendo errores silenciosos en producción.
- Clasificación de reclamaciones con daños: el dominio B2W (entregas y averías) está representado en el entrenamiento desde v5, por lo que el modelo es adecuado para ese tipo de textos, aunque esa misma inclusión invalida el B2W como benchmark limpio.

## Benchmarks y rendimiento

Resultados publicados en la model card (mismos ítems de evaluación que la referencia Jev):

| Conjunto | Brier-0 cascada | Brier-0 local | Brier v5 | Jev (referencia) |
|---|---|---|---|---|
| Sintético, subconjunto limpio (n=590) | 92,0 % | 89,3 % | 88,6 % | 91,5 % |
| Sintético, completo (n=779) | 81,4 % | 79,3 % | 77,5 % | 79,5 % |
| ASSIN2 (n=500) | 78,8 % | 78,6 % | 78,6 % | 78,2 % |
| B2W (n=500) | 74,8 % | 75,8 % | 75,8 % | 66,8 % |
| tweetSentBR (n=250) | 66,0 % | 68,8 % | 70,8 % | 67,6 % |

Advertencias del autor sobre estas cifras: el subconjunto limpio son 590 preguntas donde los anotadores coinciden; en las 189 restantes del sintético el oro está contestado y todos los modelos aciertan entre el 42 % y el 48 %. La diferencia de la cascada frente a Jev en el subconjunto limpio (+0,5) no es estadísticamente significativa. La cascada empeora en B2W y tweetSentBR porque en esos dominios el profesor es más débil que el alumno. La parte de entrenamiento de B2W está incluida en el entrenamiento desde v5, de modo que B2W no es una evaluación fuera de dominio. No se han medido todavía en Brier-0 la resistencia a inyección de prompts ni el comportamiento con textos largos; los datos existentes de esas pruebas corresponden a v5.

## Requisitos de hardware

- El modelo base es de 4 000 millones de parámetros en 4 bits, con un repositorio de 0,1 GB para el adaptador; los pesos base deben descargarse aparte.
- VRAM estimada para inferencia local: el formato MLX de 4 bits apunta a Apple Silicon; no se publican requisitos de VRAM para GPU NVIDIA.
- GPU recomendadas: no disponibles para inferencia local. El profesor de la cascada se sirve en 2 GPU NVIDIA L40S en la infraestructura de Mangaba AI, pero esa es la infraestructura del proveedor, no un requisito del alumno.
- Despliegue: el paquete oficial es `brier` (instalación vía `pip install "brier @ git+https://github.com/Mangaba-ai/brier"`). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- La cascada requiere la variable `BRIER_PROFESSOR_CHAVE` y un endpoint compatible con OpenAI; por defecto apunta a `https://llm-gpu.mangaba.ia.br/v1` con el modelo `mangaba-qwen35-122b`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Brier-0 | 4 000 M (base) + LoRA | no disponible | Clasificación y decisión calibrada en portugués | Propietaria, acceso mediante gate | Hugging Face con solicitud |
| Qwen3-4B-Instruct-2507 | 4 000 M | no disponible en esta ficha | Generación de propósito general | Según el modelo base (other) | Pública |
| Brier v5 | no disponible | no disponible | Versión anterior del mismo modelo de decisión | Propietaria | No disponible en la información proporcionada |
| Jev (referencia) | no disponible | no disponible | Modelo de decisión usado como referencia de evaluación | no disponible | no disponible |

No se dispone de datos suficientes para comparar con clasificadores dedicados de la misma categoría (por ejemplo, modelos de sentimiento en portugués tipo BERTimbau) en parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- Licencia propietaria de Mangaba AI: el uso comercial requiere plan y autorización; el acceso está protegido por gate con campos de empresa y uso previsto.
- La titularidad del modelo está registrada a nombre del fundador hasta la constitución formal de la empresa, lo que puede afectar a la seguridad jurídica de contratos de licencia.
- Idioma limitado al portugués; no se documenta soporte de otros idiomas.
- Riesgo de alucinación no evaluado en Brier-0: la resistencia a inyección de prompts y el comportamiento con textos largos no se han medido en esta versión.
- La cascada empeora el rendimiento en B2W y tweetSentBR; para evaluación y redes sociales el autor recomienda explícitamente el modo `zero-local`.
- El resultado en B2W no es una medida fuera de dominio porque su parte de entrenamiento está incluida en el corpus desde v5.
- El subconjunto sintético limpio excluye 189 preguntas con anotación contestada, donde todos los modelos rinden entre el 42 % y el 48 %; el rendimiento en casos ambiguos es bajo.
- La cascada depende de un endpoint externo; sin clave o con el profesor caído, la calidad cae al modo local, aunque el sistema lo notifica en `cascata.falhas`.
- El formato MLX de 4 bits limita el despliegue a entornos Apple Silicon salvo conversión no documentada.
- No se especifican sesgos conocidos ni composición detallada del dataset de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mangaba-ai/brier-zero
- Modelo base: https://huggingface.co/mlx-community/Qwen3-4B-Instruct-2507-4bit
- Repositorio del paquete `brier`: https://github.com/Mangaba-ai/brier
- Licencia: https://github.com/Mangaba-ai/brier/blob/main/LICENSE
- Informe técnico (Space): https://huggingface.co/spaces/mangaba-ai/brier-zero-artigo
- Planes y licenciamiento: https://brier.mangaba.ia.br/pt#planos
- Sitio de Mangaba AI: https://mangaba.ia.br
