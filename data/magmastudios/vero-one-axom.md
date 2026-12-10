# MagmaStudios/VERO-One-Axom

## Resumen

VERO One Axom es un modelo de lenguaje de 7.615.616.512 parámetros (aproximadamente 7,6 mil millones) desarrollado por Magma Studios (Angelo Fontela) como el "cerebro MAX" de su producto VERO Ember Agent, un agente de navegador web. Se trata de un ajuste fino mediante LoRA sobre Qwen/Qwen2.5-7B-Instruct, con los pesos fusionados y guardados en cuantización de 4 bits (nf4). Su función es emitir acciones JSON que un runtime de Chromium + Playwright ejecuta sobre páginas web reales, cerrando cada turno con una línea `{"action": "done", "answer": "…"}`.

El modelo está diseñado específicamente para el modo MAX de VERO Ember Agent, que permite hasta 10 pasos encadenados, un digest de página más amplio y respuestas finales de hasta 700 tokens. No es un modelo de propósito general: su entrenamiento se centra en navegación web multi-página, comparación de datos entre fuentes y cierre honesto ante bloqueos (403, captcha, 2FA, 429).

Es relevante como ejemplo de ajuste fino de bajo coste (una sola GPU T4, 38,6 minutos, 349 ejemplos) orientado a un producto concreto, y por su enfoque en la disciplina de formato JSON y la honestidad ante fallos de navegación. La licencia Apache-2.0 facilita su reutilización, aunque su utilidad fuera del dominio del agente web es limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), ajuste LoRA fusionado en 4 bits |
| Parametros totales | 7.615.616.512 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2048 tokens (max_seq_length de entrenamiento); contexto nativo de Qwen2.5-7B no indicado en la informacion disponible |
| Tipos de cuantizacion | 4 bits nf4 (bitsandbytes); adaptador LoRA en `lora_adapter/` para seguir entrenando |
| Idiomas soportados | Espanol e ingles (entrenado y evaluado en ambos; la model card lista es y en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (pesos fusionados 4 bits con `quantization_config`); adaptador LoRA aparte |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-7B-Instruct, un transformer decoder-only de la familia Qwen2, y se ajusta mediante LoRA con `r=16`, `lora_alpha=16`, `max_seq_length=2048` y gradient checkpointing de Unsloth. El entrenamiento se realizó con Unsloth + TRL en una única NVIDIA T4 (15,6 GB) durante 38,6 minutos, con 90 pasos, batch 1, acumulación de gradiente 8, learning rate 2e-4 y warmup de 10 pasos. Los parámetros entrenables fueron 40.370.176 (0,53% del total). La pérdida final media de la corrida fue 0,5712, con un último tramo de 0,1382. Los pesos se guardaron como `merged_4bit_forced` en nf4.

El dataset de entrenamiento, `vero_one_axom_dataset_v1.jsonl`, contiene 349 ejemplos bilingües (178 en español, 171 en inglés). El ajuste se centra en comportamientos concretos: cierre JSON obligatorio en una sola línea con la clave `answer` (sin prosa suelta ni clave `summary`), investigación profunda multi-página comparando tres tiendas, planes o fuentes con cifras reales y su página de origen, gestión del presupuesto de pasos (cerrar con lo confirmado y declarar lo no revisado), cierre honesto ante bloqueos (403, Cloudflare, captcha, 2FA, 429) sin fingir acceso, identidad como VERO One Axom de Magma Studios, y citación de precios concretos (Linear Basic 10 USD y Business 16 USD por usuario al mes). No se menciona RLHF ni DPO en la información disponible.

## Capacidades

- Generación de acciones JSON para navegación web: `goto`, `click`, `type`, `read_page`, entre otras, una por línea.
- Cierre de turno obligatorio con `{"action": "done", "answer": "…"}`, donde la respuesta final vive dentro de `answer`.
- Investigación multi-página con hasta 10 pasos encadenados en el modo MAX, comparando datos de varias fuentes con cifras reales y su página de origen.
- Gestión de presupuesto de pasos: cierra con lo confirmado e indica qué no se pudo revisar.
- Manejo honesto de bloqueos: 403, Cloudflare, captcha, 2FA y 429 se cierran en una o dos frases sin simular acceso.
- Identidad de producto: se presenta como VERO One Axom, de Magma Studios, modo MAX de VERO Ember Agent.
- Bilingüe español-inglés.
- Generación de texto conversacional y respuesta final de hasta 700 tokens en el runtime de MAX.
- No se documentan capacidades de visión, audio, tool calling genérico ni modo de razonamiento extendido más allá del encadenamiento de pasos del agente.

## Casos de uso

- Agente de navegador en producción: integrado en VERO Ember Agent (modo MAX) con un runtime de Chromium + Playwright que ejecuta cada acción JSON y devuelve la observación de la página; el modelo decide el siguiente paso y cierra con `answer`.
- Comparación de precios entre servicios: el modelo navega a las páginas de precios de varias herramientas (por ejemplo, Notion y Linear), lee las cifras reales y devuelve una comparación con cada dato atribuido a su página, aprovechando los 10 pasos de MAX.
- Investigación de mercado multi-fuente: comparar tres tiendas, tres planes o tres fuentes en una sola sesión, con digest de página ampliado y respuesta final de hasta 700 tokens.
- Automatización de tareas de lectura web: rellenar formularios, hacer clic en enlaces y leer páginas para extraer información estructurada, siempre que exista un runtime de navegador delante.
- Asistente de atención al cliente con acceso a web: consultar el estado de un pedido o una política en la página del proveedor y responder con lo leído, cerrando honestamente si la página bloquea el acceso.
- Base para ajuste fino adicional: el adaptador LoRA en `lora_adapter/` permite seguir entrenando sobre Qwen2.5-7B-Instruct para otros dominios de agente, reutilizando el formato JSON aprendido.
- Despliegue en entornos con recursos limitados: los pesos fusionados en 4 bits reducen el requisito de VRAM y permiten servir el modelo en una sola GPU de gama media para prototipos de agentes web.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta métricas de entrenamiento: pérdida final media 0,5712 (último tramo 0,1382), 90 pasos, 38,6 minutos en una T4 y 40.370.176 parámetros entrenables (0,53%).

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos se distribuyen ya en 4 bits nf4; un modelo de 7,6B en 4 bits ocupa aproximadamente 4-5 GB de pesos, más overhead de activaciones y contexto (estimación orientativa, no confirmada en la model card).
- GPU recomendadas: NVIDIA T4 (15,6 GB) es la hardware usada para el entrenamiento y suficiente para inferencia en 4 bits; también cabe en RTX 3090, RTX 4090, A100 y H100 con margen amplio.
- Cabe en GPU de consumo: sí, en tarjetas con al menos 8 GB de VRAM en 4 bits (por ejemplo, RTX 3060 Ti, RTX 4060 Ti, RTX 3070 en adelante), sujeto a verificación empírica.
- Opciones de despliegue: transformers con `device_map="auto"` y `load_in_4bit=True` (el repo trae su `quantization_config`); la model card menciona compatibilidad con text-generation-inference y endpoints_compatible según los tags de Hugging Face. No se documentan instrucciones para vLLM, llama.cpp u Ollama.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VERO One Axom | 7,6B | 2048 (entrenamiento) | Agente de navegador web (JSON actions) | Apache-2.0 | Hugging Face (25 descargas, 1 like) |
| Qwen2.5-7B-Instruct | 7,6B | No indicado en la informacion disponible | Asistente generalista | Apache-2.0 | Hugging Face (modelo base) |
| VERO-Ember-Agent (3B) | 3B (aproximado, no confirmado) | No disponible | Agente de navegador (modos Lite y Normal) | No indicada en la informacion disponible | Hugging Face (mismo autor) |

La comparación con otros agentes de navegador de código abierto no está disponible en la información proporcionada. Frente a su modelo base, VERO One Axom añade disciplina de formato JSON, cierre con `answer` y comportamiento específico de agente web, a costa de un dominio mucho más estrecho.

## Limitaciones y advertencias

- Emite acciones y requiere un runtime de navegador delante; por sí solo no es útil como chatbot generalista.
- Entrenado con solo 349 ejemplos del dataset propio de Magma Studios: en tareas alejadas del agente web puede rendir de forma deficiente.
- Los precios y datos que cita proceden de lo que lee en la página, no de una base de datos propia; pueden quedar desactualizados o ser incorrectos si la página cambia.
- Entrenado y evaluado únicamente en español e inglés; no se documenta soporte para otros idiomas.
- Contexto de entrenamiento de 2048 tokens: páginas muy largas pueden truncarse o perder información relevante.
- Riesgo de alucinación en cifras o en la atribución de datos a páginas, especialmente si el digest de página es incompleto.
- Sesgos conocidos: no documentados en la información proporcionada.
- Licencia Apache-2.0: permite uso comercial, pero el autor no ofrece garantías ni soporte; el modelo se distribuye "tal cual".
- El parser del runtime debe aceptar la clave `answer` en el `done` (o tratarla como equivalente a `summary`); si solo conoce `summary`, la integración falla.
- Advertencia de seguridad: al ejecutar acciones sobre páginas reales, un fallo del modelo o del runtime podría provocar clics o envíos de formularios no deseados; conviene sandboxing y límites de pasos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MagmaStudios/VERO-One-Axom
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Copia 4-bit de Unsloth del base: https://huggingface.co/unsloth/Qwen2.5-7B-Instruct-bnb-4bit
- Producto VERO Ember Agent (3B): https://huggingface.co/MagmaStudios/VERO-Ember-Agent
- Organización Magma Studios: https://huggingface.co/MagmaStudios
- Adaptador LoRA: https://huggingface.co/MagmaStudios/VERO-One-Axom/tree/main/lora_adapter
