# bamin0422/bloop-ondevice-gemma4-e2b

## Resumen

`bloop-ondevice-gemma4-e2b` es un ajuste fino (QLoRA, 3 épocas) del modelo `google/gemma-4-E2B-it` desarrollado por el usuario bamin0422 para la aplicación de mensajería Bloop. Su propósito es generar respuestas cortas de texto que se ejecutan directamente en el teléfono mediante `llama.cpp` (a través de `llama.rn`), lo que lo convierte en un modelo orientado a inferencia en dispositivo (on-device) con requisitos de memoria muy reducidos.

El modelo se entrenó sobre 598 ejemplos breves que corresponden a 261 conversaciones inventadas distintas (las conversaciones en coreano se repitieron tres veces), con respuestas generadas por un modelo maestro de mayor tamaño. Responde en el idioma del mensaje entrante, con el coreano como idioma principal y soporte para inglés y japonés. Los pesos se distribuyen en formato GGUF cuantizado (Q4_K_M, con las dos tablas de embeddings en q2_k) divididos en cinco fragmentos de como máximo 512 MB, con un total de 2,07 GB.

Su relevancia radica en que demuestra un flujo completo de adaptación de un modelo base pequeño a una tarea concreta de mensajería, con cuantización agresiva y despliegue móvil verificado mediante hashes SHA-256 por fragmento. No obstante, es un modelo de nicho: no está pensado como asistente general y su salida debe ser revisada por la persona que envía el mensaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de `google/gemma-4-E2B-it`); detalles internos no disponibles |
| Parametros totales | No disponible (el recuento de parámetros de la ficha de Hugging Face no está verificado y no debe usarse para inferir tamaño) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M con tablas de embeddings (`per_layer_token_embd`, `token_embd`) en q2_k |
| Idiomas soportados | Coreano (principal), inglés, japonés |
| Licencia | Apache-2.0 (heredada del modelo base Gemma 4) |
| Formato de pesos | GGUF, dividido en 5 fragmentos de hasta 512 MB (2,07 GB en total) |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-E2B-it` y se adapta mediante QLoRA durante 3 épocas sobre un conjunto de 598 ejemplos cortos que representan 261 conversaciones inventadas distintas; las conversaciones en coreano se triplicaron para reforzar ese idioma. Las respuestas de entrenamiento fueron escritas por un modelo maestro de mayor tamaño, y el autor declara que no se incluyeron mensajes reales de usuarios ni en el entrenamiento ni en el repositorio.

Tras el ajuste, los pesos se cuantizaron a GGUF en formato Q4_K_M, con las dos tablas de embeddings (`per_layer_token_embd` y `token_embd`) reducidas a q2_k. El resultado se dividió en cinco fragmentos de como máximo 512 MB (2,07 GB en total), acompañados de un `manifest.json` con el tamaño y el SHA-256 de cada fragmento. La aplicación descarga los fragmentos por Wi-Fi uno a uno y verifica cada hash; `llama.cpp` carga todos los fragmentos cuando se le indica el primero. Existe una versión anterior, `e2b-q2k-v1/`, limitada solo al coreano, frente a la actual `e2b-q2k-v2/`.

## Capacidades

- Generación de respuestas cortas de texto para mensajería conversacional.
- Reescritura de mensajes breves (reformulación de texto entrante).
- Detección del idioma del mensaje entrante y respuesta en ese mismo idioma: coreano como prioridad, con inglés y japonés.
- Ejecución en dispositivo mediante `llama.cpp` / `llama.rn`, sin depender de servidores externos.
- Descarga fragmentada con verificación de integridad por SHA-256 (flujo pensado para aplicaciones móviles).
- No dispone de modo de razonamiento extendido, visión, audio, tool calling ni capacidades de agente según la información disponible.

## Casos de uso

- Respuestas sugeridas en una app de mensajería móvil: el modelo recibe el último mensaje entrante y propone una respuesta breve en el mismo idioma, ejecutándose localmente en el teléfono para preservar la privacidad de la conversación.
- Reescritura de mensajes antes de enviarlos: el usuario redacta un borrador y el modelo lo reformula en un tono más adecuado, manteniendo el idioma original.
- Autocompletado de conversaciones en coreano para usuarios de la app Bloop: al estar el coreano reforzado en el entrenamiento (conversaciones triplicadas), es el escenario con mayor cobertura esperada.
- Soporte multilingüe básico en inglés y japonés dentro de la misma app: permite atender a usuarios de esos idiomas con el mismo artefacto GGUF sin modelos adicionales.
- Despliegue offline en dispositivos con conectividad intermitente: al cargarse con `llama.cpp` y ocupar 2,07 GB en disco, funciona sin conexión una vez descargados los fragmentos.
- Integración en pipelines de aplicaciones móviles con verificación de integridad: el `manifest.json` con SHA-256 por fragmento permite validar la descarga antes de cargar el modelo en memoria.
- Prototipado de asistentes de mensajería de dominio acotado: sirve como referencia de un flujo QLoRA + cuantización GGUF + despliegue móvil reproducible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Tamaño en disco: 2,07 GB en total, repartidos en cinco fragmentos GGUF de hasta 512 MB cada uno.
- VRAM/RAM estimada para inferencia: no disponible de forma explícita; el tamaño del repositorio (3,3 GB) incluye los fragmentos y metadatos, por lo que la memoria necesaria para cargar el modelo en `llama.cpp` debe contemplarse en el orden de los 2-3 GB, sin cifra oficial confirmada.
- GPU recomendadas: no disponible; el diseño está orientado a ejecución en teléfono mediante `llama.rn`, no a GPU de servidor.
- Compatibilidad con GPU de consumo: no confirmada en la información proporcionada.
- Opciones de despliegue: `llama.cpp` (escritorio/servidor) y `llama.rn` (móvil, vía React Native); compatible con endpoints según las etiquetas de la ficha de Hugging Face.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `bamin0422/bloop-ondevice-gemma4-e2b` | No disponible | No disponible | Sin benchmarks publicados | Apache-2.0 | Hugging Face (GGUF, 5 fragmentos) |
| `google/gemma-4-E2B-it` (modelo base) | No disponible | No disponible | No disponible en la información proporcionada | Apache-2.0 (según el ajuste) | Hugging Face |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes para establecer una comparativa cuantitativa con otros modelos de la misma categoría; la única referencia directa es el modelo base `google/gemma-4-E2B-it`, del que este artefacto es un ajuste fino cuantizado.

## Limitaciones y advertencias

- Modelo de nicho: está diseñado exclusivamente para respuestas y reescrituras de mensajes cortos; no es un modelo de chat general.
- Entrenamiento muy reducido: 598 ejemplos y 261 conversaciones distintas implican un riesgo alto de sobreajuste y de generalización limitada fuera del dominio de mensajería.
- Riesgo de alucinación: las respuestas deben ser revisadas por la persona que envía el mensaje, tal como advierte el propio autor.
- Cobertura de idiomas limitada a coreano, inglés y japonés; no hay información sobre el comportamiento en otros idiomas.
- Cuantización agresiva: las tablas de embeddings están en q2_k, lo que puede degradar la calidad respecto al modelo base en precisión completa.
- Longitud de contexto no documentada: no se puede garantizar el manejo de conversaciones largas.
- Licencia Apache-2.0 heredada del modelo base Gemma 4; conviene verificar las condiciones de uso del modelo base antes de un despliegue comercial.
- El recuento de parámetros de la ficha de Hugging Face no está verificado y no debe utilizarse para estimar tamaño de pesos ni VRAM.
- No se han publicado benchmarks, por lo que no hay evidencia cuantitativa de calidad frente al modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/bamin0422/bloop-ondevice-gemma4-e2b
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- `llama.cpp`: https://github.com/ggml-org/llama.cpp
- `llama.rn`: https://github.com/mybigday/llama.rn
