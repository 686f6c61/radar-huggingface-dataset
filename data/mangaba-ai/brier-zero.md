# mangaba-ai/brier-zero

## Resumen

Brier-0 es un modelo de decisión y clasificación de texto en portugués desarrollado por Mangaba AI, afinado mediante LoRA sobre `mlx-community/Qwen3-4B-Instruct-2507-4bit` (4 bits) y destilado a partir del modelo profesor `mangaba-titan` (Qwen3.5-122B-A10B), servido en GPUs propias (2x NVIDIA L40S). Su función es producir decisiones tipadas en portugués (`choice`, `score`, `noul`) con probabilidades calibradas, orientadas a casos de uso de riesgo, fraude y enrutado de decisiones empresariales.

El modelo continúa la línea v5 e incorpora destilación selectiva del profesor: solo en preguntas de elección y sí/no, y únicamente cuando el profesor coincide con el oro. Se distribuye en dos modalidades de uso mediante el paquete `brier`: `zero-local` (solo los pesos del alumno) y `zero` (cascada, que consulta al profesor cuando la confianza baja de 0,9 en preguntas de elección y sí/no, algo que ocurre en aproximadamente el 36 % de las preguntas).

Es relevante porque combina un modelo pequeño (~4B, cuantizado a 4 bits, repo de 0,1 GB) con una arquitectura de cascada opcional hacia un modelo mucho mayor, logrando en el conjunto sintético limpio (n=590) un 92,0 % en cascada frente al 91,5 % de la referencia Jev, con una mejora notable de calibración (ECE de 0,055 a 0,028 en el conjunto sintético). La licencia es propietaria de Mangaba AI, lo que condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Fine-tuning LoRA sobre transformer Qwen3-4B-Instruct-2507 cuantizado a 4 bits; cascada opcional con profesor Qwen3.5-122B-A10B |
| Parametros totales | No especificados (base Qwen3-4B de ~4B; el repo pesa 0,1 GB por la cuantizacion 4-bit y el adaptador) |
| Parametros activos | No aplica (modelo denso; el profesor Qwen3.5-122B-A10B es MoE con 10B activos) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4 bits (modelo base); el repo no detalla otras cuantizaciones del adaptador |
| Idiomas soportados | Portugues (pt, pt-BR) |
| Licencia | `mangaba-ai-proprietaria` (pesos descargables abiertamente; uso comercial requiere licencia de Mangaba AI) |
| Formato de pesos | No disponible (repo de 0,1 GB; base en formato MLX 4-bit) |

## Arquitectura y entrenamiento

Brier-0 es un ajuste LoRA sobre el modelo base `mlx-community/Qwen3-4B-Instruct-2507-4bit`, es decir, un transformer denso de ~4B parámetros cuantizado a 4 bits para su ejecución en formato MLX. Sobre ese ajuste se realiza una destilación desde `mangaba-titan` (Qwen3.5-122B-A10B, un modelo MoE de 122B totales y 10B activos), servido en los servidores GPU de Mangaba AI con 2x NVIDIA L40S.

La destilación incorpora varias decisiones técnicas destacadas: el profesor se consulta sin sesgo de posición (la distribución sobre las etiquetas es la media de dos órdenes de opciones); la destilación se aplica solo donde el profesor es fuerte (elección y sí/no, excluyendo escalas donde el profesor es más débil que el alumno) y solo cuando coincide con el oro; en las muestras donde los anotadores discrepan, el objetivo pasa a ser la salida del profesor. La función de pérdida incluye el Brier score y la consistencia entre dos órdenes de opciones.

El paquete `brier` expone dos modos. `zero-local` utiliza únicamente los pesos locales del alumno. `zero` opera en cascada: en preguntas de elección y sí/no con confianza inferior a 0,9 (aproximadamente el 36 % de los casos), consulta al profesor `mangaba-qwen35-122b` a través de un endpoint compatible con OpenAI, configurable mediante las variables `BRIER_PROFESSOR_URL`, `BRIER_PROFESSOR_MODELO`, `BRIER_PROFESSOR_CHAVE` y `BRIER_LIMIAR_CASCATA`. Si no hay clave o el profesor no está disponible, responde solo el alumno y reporta el motivo en `cascata.falhas`.

## Capacidades

- Decisiones tipadas en portugués con tres tipos de salida: `choice` (elección entre opciones), `score` (puntuación) y `noul` (sin clasificar/escalar).
- Probabilidades calibradas: la ECE en el conjunto sintético pasó de 0,055 (v5) a 0,028 (Brier-0).
- Clasificación de texto en portugués de Brasil (pipeline `text-classification`).
- Enrutado de decisiones múltiples mediante un esquema de criterios por campo (por ejemplo, asignación a departamentos).
- Cascada opcional hacia el profesor `mangaba-titan` en preguntas de elección y sí/no con baja confianza.
- Resistencia a inyección de prompts y manejo de textos largos: no medidos todavía en Brier-0 (solo hay cifras del v5).

## Casos de uso

- Enrutado de incidencias en atención al cliente: el modelo decide a qué equipo corresponde un ticket usando campos de tipo `choice` con criterios por etiqueta, como se muestra en el ejemplo del modelo card (pedido roto asignado a suporte o logística).
- Triaje de riesgo y fraude en operaciones financieras: el tipo `score` permite emitir puntuaciones calibradas, y la ECE de 0,028 hace viable identificar umbrales de escalado a revisión humana.
- Clasificación de reseñas y sentimiento en reseñas de comercio electrónico: evaluaciones del dominio B2W (n=500) alcanzan un 74,8 % en cascada y un 75,8 % en local, con referencia Jev en un 66,8 %.
- Análisis de sentimiento en redes sociales: el modo `zero-local` obtiene un 68,8 % en tweetSentBR (n=250), frente a un 66,0 % en cascada, por lo que es el modo recomendado en este dominio.
- Evaluación de pares de frases y similitud textual: el conjunto ASSIN2 (n=500) obtiene un 78,8 % en cascada y un 78,6 % en local, frente al 78,2 % de la referencia.
- Escalado humano de consultas ambiguas: la categoría `noul` permite que el modelo decline decidir y las derive a una persona, algo útil cuando los anotadores discrepan (los 189 casos contestados del sintético donde todos los modelos aciertan entre un 42 % y un 48 %).
- Despliegue on-premise en empresas brasileñas: al pesar 0,1 GB en 4 bits, puede ejecutarse localmente sobre GPUs modestas con el paquete `brier`, y usar la cascada solo cuando se dispone del endpoint del profesor.

## Benchmarks y rendimiento

| Conjunto | Brier-0 cascada | Brier-0 local | Brier v5 | Jev (referencia) |
|---|---|---|---|---|
| Sintetico, subconjunto limpio (n=590) | 92,0 % | 89,3 % | 88,6 % | 91,5 % |
| Sintetico, completo (n=779) | 81,4 % | 79,3 % | 77,5 % | 79,5 % |
| ASSIN2 (n=500) | 78,8 % | 78,6 % | 78,6 % | 78,2 % |
| B2W (n=500) | 74,8 % | 75,8 % | 75,8 % | 66,8 % |
| tweetSentBR (n=250) | 66,0 % | 68,8 % | 70,8 % | 67,6 % |

Calibración (ECE en el sintético): 0,028 en Brier-0 frente a 0,055 en Brier v5.

Advertencias sobre los datos: el subconjunto limpio son las 590 preguntas donde los anotadores coinciden; en las 189 restantes del sintético (oro contestado) todos los modelos aciertan entre el 42 % y el 48 %. La diferencia de +0,5 puntos de la cascada frente a Jev en el conjunto limpio no es estadísticamente significativa. La cascada mejora en elección y sí/no, pero empeora en B2W y tweetSentBR, donde el profesor es más débil que el alumno. La parte de entrenamiento del B2W entra en el entrenamiento desde el v5, por lo que B2W es un dominio visto en entrenamiento. No hay mediciones de resistencia a inyección de prompts ni de textos largos en Brier-0.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Por el tamaño del repo (0,1 GB) y el modelo base Qwen3-4B-Instruct-2507-4bit, la inferencia en 4 bits requiere aproximadamente 2-3 GB de VRAM/ memoria unificada, cifra orientativa no confirmada por la documentación.
- El modelo base está empaquetado en formato MLX 4-bit (`mlx-community`), lo que implica como plataforma principal Apple Silicon.
- El modo `zero` (cascada) requiere una clave y un endpoint compatible con OpenAI para el profesor `mangaba-qwen35-122b`; el endpoint por defecto es `https://llm-gpu.mangaba.ia.br/v1`.
- Si el profesor no está disponible o no hay clave, el sistema responde solo con el alumno, sin necesidad de GPU adicional.
- Opciones de despliegue: paquete `brier` instalado vía `pip install "brier @ git+https://github.com/Mangaba-ai/brier"`. Soporte de vLLM, llama.cpp, Ollama o TGI: no disponible en la documentación.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento sintetico limpio (n=590) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Brier-0 (cascada) | Base Qwen3-4B + profesor Qwen3.5-122B-A10B | No disponible | 92,0 % | Propietaria (cascada remota) | Pesos descargables; cascada con licencia y endpoint |
| Brier-0 (local) | Base Qwen3-4B cuantizado 4 bits | No disponible | 89,3 % | Propietaria | Pesos descargables gratuitos (requiere licencia comercial) |
| Brier v5 | Base Qwen3-4B equivalente | No disponible | 88,6 % | Propietaria | Version anterior de la misma linea |
| Jev (referencia) | No disponible | No disponible | 91,5 % | No disponible | No disponible |

No hay más detalles sobre el modelo Jev ni comparativas con modelos genéricos de clasificación en la información proporcionada.

## Limitaciones y advertencias

- Licencia propietaria: aunque los pesos son descargables, el uso comercial requiere licencia de Mangaba AI (planes en `brier.mangaba.ia.br/#planos`). El modelo base Qwen3-4B-Instruct-2507-4bit conserva su licencia apache-2.0 propia.
- El modelo está entrenado para portugués y específicamente portugués de Brasil; no hay indicación de soporte multiidioma.
- Sesgo de posición mitigado en la destilación, pero no es una garantía de neutralidad en producción; el propio proceso promedia dos órdenes de opciones para contrarrestarlo.
- La cascada empeora el rendimiento en B2W y tweetSentBR frente al modo local; la documentación recomienda `zero-local` para evaluaciones y redes sociales.
- Porcentaje reseñable de casos con oro contestado (189 de 779 en el sintético) donde todos los modelos aciertan entre el 42 % y el 48 %: el rendimiento en esos casos es próximo al azar.
- Calibración medida solo en el conjunto sintético; la ECE en B2W, ASSIN2 y tweetSentBR no se reporta.
- No hay mediciones de resistencia a inyección de prompts ni de manejo de textos largos en Brier-0; solo hay cifras del v5.
- Riesgo de alucinación: no evaluado explícitamente; al ser un modelo de clasificación con salida tipada y probabilidades, el marco de decisión reduce la exposición a texto libre.
- El modelo no tiene documentación sobre longitud máxima de contexto, por lo que no se pueden garantizar entradas largas.
- La diferencia frente a Jev en el conjunto limpio (+0,5 puntos) carece de significancia estadística; el modelo no supera claramente a la referencia en esa métrica.
- La titularidad de los pesos está registrada en nombre del fundador Dheiver Santos, con cesión prevista a Mangaba AI Tecnologia Ltda: comprobar la licencia en uso comercial real.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mangaba-ai/brier-zero
- Colección de la línea: https://huggingface.co/collections/mangaba-ai/mangaba-ai-decisao-risco-e-fraude-6b0c19cc13450a8df1d30192
- Modelo base: https://huggingface.co/mlx-community/Qwen3-4B-Instruct-2507-4bit
- Repositorio del paquete `brier`: https://github.com/Mangaba-ai/brier
- Licencia: https://github.com/Mangaba-ai/brier/blob/main/LICENSE
- Informe técnico (artículo): https://huggingface.co/spaces/mangaba-ai/brier-zero-artigo
- Planes comerciales: https://brier.mangaba.ia.br/#planos
- Web de Mangaba AI: https://mangaba.ia.br
- Todos los modelos de Mangaba AI: https://huggingface.co/mangaba-ai
