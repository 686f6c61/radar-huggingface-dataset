# illate/qwen3-4b-banking77-lora

## Resumen

qwen3-4b-banking77-lora es un adaptador LoRA sobre el modelo base Qwen/Qwen3-4B-Instruct-2507, publicado por ILLATE, cuyo objetivo es clasificar mensajes de clientes bancarios en las 77 intenciones del conjunto de datos Banking77. No se trata de un modelo generativo de propósito general, sino de un clasificador de intenciones de dominio cerrado que se sirve como un modelo de generación de texto con las etiquetas restringidas en la salida. El adaptador ocupa 0,3 GB y se distribuye con licencia Apache 2.0.

El modelo surge como ejemplo público de verificación de paridad: comprobar si un modelo abierto pequeño y propio puede igualar la tarea de un fine-tune propietario, medido sobre el conjunto de test completo (3.080 mensajes). Según la model card, el adaptador alcanza un 94,0 % de accuracy y macro-F1 sobre Banking77, frente al 63,1 % del mismo Qwen3-4B sin ajuste fino y al 89,3 % de una línea base TF-IDF con regresión logística.

Su relevancia actual es doble. Por un lado, demuestra que un adaptador LoRA de bajo coste sobre un modelo de 4.000 millones de parámetros puede igualar estadísticamente a alternativas propietarias como GPT-5.6 Luna con recuperación de ejemplos, y superar a clasificadores de embeddings como bge-base con regresión logística en términos de paridad. Por otro, se presenta explícitamente como opción de reemplazo ante la deprecación de los fine-tunes de gpt-4.1-nano anunciada por OpenAI para el 23 de octubre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen3-4B-Instruct-2507 |
| Parametros totales | no disponible (adaptador de 0,3 GB sobre un base de 4B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se construye mediante PEFT sobre Qwen3-4B-Instruct-2507, un transformer decoder-only de la familia Qwen3. La tarea es clasificación de intenciones sobre el conjunto Banking77 (PolyAI/banking77), que agrupa 77 categorías de consultas bancarias de clientes. La model card no detalla la configuración del LoRA (rango, alpha, capas objetivo), el número de tokens de entrenamiento, la composición del dataset más allá de Banking77, ni si hubo RLHF o DPO; esos datos no están disponibles en la información proporcionada.

El aspecto técnico destacable es el modo de servicio: el modelo se despliega con vLLM sobre una NVIDIA L4 con las etiquetas restringidas en la salida, de forma que se evitan salidas inválidas (la model card reporta 0 salidas inválidas). La evaluación se realizó con intervalos de confianza por bootstrap sobre los mensajes de test, y los runs con los 20 ejemplos más similares se pre-registraron antes de ejecutarse. El autor documenta también los errores más frecuentes, que corresponden a etiquetas casi duplicadas dentro del conjunto: `fiat_currency_support` leído como `exchange_via_app` (5 veces) y `card_arrival` como `card_delivery_estimate` (4 veces).

## Capacidades

- Clasificación de intenciones bancarias en 77 categorías del conjunto Banking77.
- Generación de texto condicionada a la lista de etiquetas, con salida restringida para eliminar respuestas inválidas.
- Servicio de alta concurrencia mediante vLLM (32 peticiones en vuelo, ~87 req/s, p95 de 0,55 s).
- Clasificación de una sola etiqueta por mensaje, sin razonamiento multi-paso.
- Idioma: únicamente inglés.
- No dispone de tool calling, function calling, capacidades de agente, visión ni audio según la información disponible.

## Casos de uso

- Clasificación de tickets de soporte bancario: el adaptador asigna cada mensaje entrante a una de las 77 intenciones de Banking77, lo que permite enrutar automáticamente las consultas al equipo o flujo correspondiente. Es adecuado porque alcanza un 94,0 % de accuracy sobre el test completo con cero salidas inválidas.
- Reemplazo de fine-tunes de gpt-4.1-nano ante su deprecación: la model card documenta explícitamente este escenario y compara el adaptador con GPT-5.6 Luna, mostrando paridad estadística con la configuración de 20 ejemplos recuperados. Resulta adecuado para organizaciones que necesitan una alternativa autohospedada y de coste fijo.
- Enrutamiento de conversaciones en atención al cliente: con una latencia p50 de 194 ms y p95 de 269 ms en una sola L4, el modelo puede integrarse en un pipeline conversacional multi-turno que clasifique cada mensaje antes de responder.
- Moderación y triaje previo: al clasificar la intención con alta precisión, permite descartar o priorizar mensajes antes de pasarlos a un modelo generativo mayor, reduciendo coste por consulta.
- Despliegue en infraestructura propia con GPU de gama media: al caber en una NVIDIA L4 y servirse con vLLM, es viable en entornos con requisitos de soberanía de datos o sin acceso a APIs propietarias.
- Evaluación comparativa interna: sirve como referencia reproducible para medir si un clasificador propio (TF-IDF, embeddings o LLM con prompt) iguala el rendimiento de un adaptador ajustado sobre el mismo conjunto de test.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente):

| Modelo | Accuracy | IC 95% | Macro-F1 | Salidas invalidas |
|---|---:|---|---:|---:|
| Este adaptador (Qwen3-4B + LoRA) | 94,0 % | 93,1 a 94,8 | 94,0 % | 0 |
| TF-IDF + regresion logistica | 89,3 % | 88,1 a 90,3 | 89,3 % | 0 |
| Qwen3-4B sin ajuste fino (etiquetas en prompt) | 63,1 % | no disponible | no disponible | no disponible |

Comparativa ampliada sobre Banking77 (mismos 3.080 mensajes de test) según la model card:

| Modelo | Configuracion | Accuracy | IC 95% | Este adaptador menos el (IC 95% pareado) | Macro-F1 |
|---|---|---:|---|---:|---:|
| Este adaptador | ajuste fino, una L4 | 94,0 % | 93,1 a 94,8 | — | 94,0 % |
| GPT-5.6 Luna | 20 ejemplos mas similares, JSON schema, reasoning none | 93,8 % | 92,9 a 94,6 | +0,2 (-0,6 a +0,9), empate | 93,8 % |
| bge-base + regresion logistica | entrenado, CPU | 93,5 % | 92,7 a 94,4 | +0,5 (-0,3 a +1,2), empate | 93,5 % |
| GPT-5.6 Luna | 20 ejemplos, reasoning low | 93,5 % | 92,6 a 94,4 | +0,5 (-0,3 a +1,3), empate | 93,5 % |
| bge-small + regresion logistica | entrenado, CPU | 93,4 % | 92,5 a 94,3 | +0,6 (-0,2 a +1,3), empate | 93,4 % |
| GPT-6 Luna | 20 ejemplos, JSON schema, reasoning none | 93,1 % | 92,1 a 94,0 | +0,9 (+0,1 a +1,7) | 93,1 % |
| MiniLM + regresion logistica | entrenado, CPU | 92,8 % | 91,9 a 93,7 | +1,2 (+0,4 a +2,0) | 92,8 % |
| GPT-6 Luna | 20 ejemplos, reasoning low | 91,1 % | 90,1 a 92,1 | +2,9 (+1,9 a +3,8) | 90,9 % |
| TF-IDF + regresion logistica | entrenado, CPU | 89,3 % | 88,1 a 90,3 | +4,7 (+3,7 a +5,8) | 89,3 % |
| GPT-5.6 Luna | un ejemplo por categoria | 87,2 % | 86,0 a 88,4 | +6,8 (+5,7 a +7,9) | 86,9 % |
| gpt-oss-120b | un ejemplo por categoria, una H100 | 85,6 % | 84,3 a 86,8 | +8,4 (+7,2 a +9,6) | 85,0 % |
| GPT-5.6 Luna | solo lista de categorias | 85,4 % | 84,1 a 86,6 | +8,6 (+7,5 a +9,8) | 84,6 % |
| GPT-6 Luna | un ejemplo por categoria | 82,2 % | 80,8 a 83,5 | +11,8 (+10,5 a +13,1) | 81,9 % |
| gpt-oss-120b | solo lista de categorias, una H100 | 82,0 % | 80,7 a 83,4 | +11,9 (+10,6 a +13,3) | 81,3 % |
| GPT-6 Luna | solo lista de categorias | 79,7 % | 78,3 a 81,1 | +14,3 (+12,9 a +15,6) | 78,9 % |
| GPT-4.1-mini | un ejemplo por categoria | 78,7 % | 77,2 a 80,1 | +15,3 (+13,9 a +16,8) | 77,9 % |
| GPT-6 Luna, Decisions API (beta) | 77 etiquetas como opciones, sin descripciones | 76,8 % | 75,3 a 78,2 | +17,2 (+15,8 a +18,7) | 76,3 % |
| GPT-4.1-mini | solo lista de categorias | 74,9 % | 73,3 a 76,4 | +19,1 (+17,6 a +20,6) | 73,8 % |

Según el autor, tres opciones quedan estadísticamente empatadas: GPT-5.6 Luna con los 20 ejemplos más similares, bge-base (y bge-small) con regresión logística y este adaptador. Métricas de servicio reportadas: con vLLM en una L4 y etiquetas restringidas, 93,9 % de accuracy; una petición a la vez, p50 de 194 ms y p95 de 269 ms; 32 en vuelo, ~87 req/s con p95 de 0,55 s.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el adaptador pesa 0,3 GB y se sirve sobre Qwen3-4B-Instruct-2507, por lo que el requisito dominante es el del modelo base.
- GPU recomendada según la model card: una NVIDIA L4 para el servicio con vLLM.
- Cabe en GPU de consumo: no confirmado en la información proporcionada; el modelo base de 4B es compatible con GPUs de consumo típicas, pero el autor no lo documenta.
- Opciones de despliegue: vLLM (usado por el autor, con etiquetas restringidas). Otras opciones como llama.cpp, Ollama o TGI no se mencionan en la información disponible.
- Latencia y throughput: p50 194 ms y p95 269 ms con una petición a la vez; ~87 req/s y p95 0,55 s con 32 en vuelo, en una L4 y en la misma región que la GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Accuracy Banking77 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen3-4b-banking77-lora | adaptador sobre base de 4B | no disponible | 94,0 % | apache-2.0 | Hugging Face, autohospedado |
| GPT-5.6 Luna (con 20 ejemplos) | no disponible | no disponible | 93,8 % | propietaria | API de OpenAI |
| bge-base + regresion logistica | no disponible (modelo de embeddings) | no aplica | 93,5 % | no disponible | CPU, sin GPU |
| gpt-oss-120b (un ejemplo por categoria) | 120B | no disponible | 85,6 % | no disponible | una H100 |

La comparativa se limita a la tarea de clasificación de intenciones sobre Banking77; no se dispone de datos de benchmarks generales para este adaptador.

## Limitaciones y advertencias

- Dominio cerrado: el adaptador está entrenado exclusivamente para las 77 intenciones de Banking77; fuera de ese conjunto de etiquetas no es fiable.
- Idioma: solo inglés; no se documenta soporte multilingüe.
- Errores sistemáticos en etiquetas casi duplicadas: `fiat_currency_support` frente a `exchange_via_app` y `card_arrival` frente a `card_delivery_estimate` son los fallos más frecuentes reportados.
- Métricas no verificadas: los resultados de la model card están declarados por el autor y marcados como no verificados en el model-index.
- Riesgo de alucinación: mitigado parcialmente por la restricción de etiquetas en la salida (0 salidas inválidas reportadas), pero no eliminado si se usa sin restricción.
- Licencia Apache 2.0: permite uso comercial, pero el adaptador hereda las condiciones del modelo base Qwen3-4B-Instruct-2507, que deben revisarse por separado.
- Datos de entrenamiento no documentados: no se detalla el volumen de tokens, la configuración del LoRA ni si hubo ajuste por preferencias.
- Advertencia de producción: la latencia reportada excluye el round trip de red; debe medirse en el entorno de despliegue real.

## Enlaces

- Hugging Face: https://huggingface.co/illate/qwen3-4b-banking77-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- ILLATE: https://illate.dev
- Dataset Banking77: https://huggingface.co/datasets/PolyAI/banking77
- Pagina de deprecaciones de OpenAI: https://developers.openai.com/api/docs/deprecations
- GPT-5.6 Luna: https://developers.openai.com/api/docs/models/gpt-5.6-luna
