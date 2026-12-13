# MagmaStudios/VERO-One-Axom

## Resumen

VERO One Axom es un modelo de lenguaje de 7.615.616.512 parámetros desarrollado por Magma Studios (Angelo Fontela) como el "cerebro MAX" de su agente de navegador VERO Ember Agent. Se trata de un ajuste fino mediante LoRA sobre Qwen/Qwen2.5-7B-Instruct, con los pesos fusionados y guardados en cuantización de 4 bits (nf4). Su propósito no es la generación de texto generalista, sino la emisión estructurada de acciones JSON para un runtime de navegador basado en Chromium y Playwright: el modelo decide qué hacer (`goto`, `click`, `type`, `read_page`), interpreta la observación devuelta por la página y cierra cada turno con una línea `{"action": "done", "answer": "…"}`.

El modelo está pensado específicamente para el modo MAX del producto, que concede hasta 10 pasos encadenados, un digest de página más amplio y 700 tokens de respuesta final. Lite y Normal usan otro modelo de la familia (VERO-Ember-Agent, 8B, basado en Qwen3-8B). La relevancia de esta ficha es acotada: es un modelo de nicho, entrenado sobre un dataset propio de 349 ejemplos, con 141 descargas y 1 like en el momento de la consulta, y su utilidad está indisolublemente ligada al runtime del agente.

La arquitectura subyacente es la de Qwen2.5-7B-Instruct (transformer decoder-only denso), por lo que hereda su ventana de contexto y su tokenizador. El ajuste es deliberadamente ligero: 90 pasos de entrenamiento en una única GPU T4 durante 38,6 minutos. Cualquier evaluación debe hacerse teniendo en cuenta que el modelo no está diseñado para conversación libre ni para tareas ajenas al control de navegador.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Qwen2.5-7B-Instruct como base) |
| Parámetros totales | 7.615.616.512 |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la información proporcionada (la base Qwen2.5-7B-Instruct soporta hasta 32.768 tokens; el entrenamiento LoRA usó `max_seq_length=2048`) |
| Tipos de cuantización | Pesos fusionados en 4 bits nf4 (bitsandbytes); adaptador LoRA en `lora_adapter/` para seguir entrenando sobre la base |
| Idiomas soportados | Español e inglés (la model card declara ambos; el campo `language` del repo solo lista `en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (pesos fusionados en 4 bits con su `quantization_config`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-7B-Instruct, un transformer decoder-only denso con atención causal estándar. Sobre él se aplicó un ajuste LoRA con `r=16`, `lora_alpha=16`, `max_seq_length=2048` y `use_gradient_checkpointing="unsloth"`, usando Unsloth + TRL. El entrenamiento consistió en 90 pasos con `batch 1 × grad-accum 8`, `lr 2e-4` y `warmup 10`, ejecutado en una única NVIDIA T4 (15,6 GB) en 38,6 minutos. Se entrenaron 40.370.176 parámetros (0,53 % del total). La pérdida final media de la corrida fue 0,5712, con un último tramo de 0,1382. Los pesos se guardaron como `merged_4bit_forced`, es decir, fusión del adaptador sobre la base y cuantización nf4.

El dataset es propio: `vero_one_axom_dataset_v1.jsonl`, con 349 ejemplos bilingües (178 en español, 171 en inglés). Los objetivos de entrenamiento declarados son: cierre JSON obligatorio en una sola línea `{"action": "done", "answer": "…"}` sin prosa suelta ni clave `summary`; investigación multi-página comparando tres tiendas, planes o fuentes con cifras reales y cita de página; gestión del presupuesto de pasos cerrando con lo confirmado cuando se agotan; cierre honesto ante bloqueos (403, Cloudflare, captcha, 2FA, 429) sin fingir acceso; identidad MAX como VERO One Axom de Magma Studios; y actualización de precios (Linear Basic 10 USD y Business 16 USD por usuario al mes). No se documenta RLHF ni DPO; el ajuste es supervisado sobre trayectorias de agente.

## Capacidades

- Emisión de acciones JSON de navegador: `goto`, `click`, `type`, `read_page`, entre otras, una por línea.
- Cierre estructurado de turno con `{"action": "done", "answer": "…"}`, con la respuesta final dentro de `answer`.
- Investigación multi-página con hasta 10 pasos encadenados (en el modo MAX del producto).
- Comparación de fuentes con cifras reales y atribución a la página consultada.
- Gestión explícita del presupuesto de pasos: cierre con lo confirmado e indicación de lo no revisado.
- Manejo honesto de bloqueos: 403, Cloudflare, captcha, 2FA y 429 se cierran en una o dos frases sin simular acceso.
- Identidad de producto consistente (VERO One Axom, Magma Studios, modo MAX de VERO Ember Agent).
- Bilingüe español/inglés.
- No se documentan capacidades de visión, audio, tool calling genérico ni modo de razonamiento extendido más allá de la cadena de acciones del agente.

## Casos de uso

- Automatización de comparación de precios: el modelo recorre tres páginas de pricing (por ejemplo, Notion y Linear), extrae las cifras reales de cada plan y cierra con una comparación en `answer`. Es adecuado porque fue entrenado explícitamente para comparar tres tiendas, tres planes o tres fuentes con atribución de página.
- Asistente de compras multi-tienda: dado un producto, navega por varias tiendas, lee fichas y precios y devuelve una recomendación con las fuentes. Los 10 pasos del modo MAX permiten cubrir varias páginas sin agotar el presupuesto.
- Monitorización de planes SaaS: consulta periódica de páginas de precios para detectar cambios. El modelo cita lo que lee en la página, de modo que el runtime puede registrar la observación junto con la respuesta.
- Extracción de datos estructurados de páginas: usando `read_page` y el digest ampliado, el modelo puede localizar campos concretos (precio, condiciones, disponibilidad) y devolverlos en el `answer` para su posterior parseo.
- Navegación asistida con manejo de bloqueos: en flujos donde aparecen 403, captchas o 2FA, el modelo cierra el turno indicando el bloqueo en lugar de inventar contenido, lo que permite al runtime derivar a intervención humana o reintentar.
- Agente de investigación acotada con presupuesto de pasos: cuando se agotan los 10 pasos, el modelo entrega lo confirmado y declara lo que no pudo revisar, lo que encaja en pipelines donde se prefiere una respuesta parcial honesta a una alucinación.
- Integración en productos de automatización web en español: el bilingüismo permite desplegar el mismo modelo en interfaces en castellano e inglés sin un segundo ajuste.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta métricas de entrenamiento: pérdida final media 0,5712 (último tramo 0,1382), 90 pasos, 38,6 minutos en una T4 y 40.370.176 parámetros entrenables (0,53 %).

## Requisitos de hardware

- VRAM estimada para inferencia: el repo distribuye pesos fusionados en 4 bits nf4, por lo que la carga completa ronda los 5,7 GB de pesos más overhead de activaciones y caché KV; en la práctica es viable en GPUs de 8-12 GB.
- GPU recomendadas: NVIDIA T4 (15,6 GB) fue la usada para entrenar; para inferencia son suficientes RTX 3060 12 GB, RTX 4070, RTX 4090, L4, A10, A100 y H100 según concurrencia.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más en cuantización 4 bits; con contexto largo o lotes grandes conviene 12-16 GB.
- Opciones de despliegue: transformers con `device_map="auto"` y `load_in_4bit=True` (el repo trae su `quantization_config`); también es compatible con text-generation-inference según los tags del repo. No se documenta soporte GGUF ni Ollama en la información proporcionada.
- Latencia y throughput estimados: no disponibles. El entrenamiento se completó en 38,6 minutos en una T4, pero no se publican cifras de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VERO One Axom | 7,6 B (4 bits) | No disponible (base hasta 32.768; entrenado a 2.048) | Agente de navegador con cierre JSON | Apache-2.0 | Hugging Face, 141 descargas |
| VERO-Ember-Agent (Magma Studios) | 8 B | No disponible | Agente de navegador (modos Lite/Normal) | No disponible en la información | Hugging Face |
| Qwen2.5-7B-Instruct (base) | 7,6 B | 32.768 tokens | LLM generalista con tool calling | Apache-2.0 | Hugging Face, ampliamente desplegado |
| Qwen3-8B (base del 8B de la familia) | 8 B | No disponible | LLM generalista | No disponible en la información | Hugging Face |

La comparación relevante es contra su propia base: VERO One Axom sacrifica generalidad a cambio de un formato de salida estricto y un comportamiento de agente web. Frente a Qwen2.5-7B-Instruct, no aporta mejoras en conocimiento general y su ventaja se limita al cumplimiento del protocolo JSON y a los sesgos de comportamiento entrenados (cierre honesto, presupuesto de pasos, identidad). No se dispone de benchmarks que permitan cuantificar esa diferencia.

## Limitaciones y advertencias

- El modelo emite acciones y requiere un runtime de navegador delante; por sí solo no es útil para generación de texto general.
- Los precios y datos que cita proceden de lo que lee en la página, no de una base de datos propia; pueden quedar obsoletos.
- Entrenado sobre 349 ejemplos propios: en tareas muy distintas al agente web su rendimiento será flojo.
- Entrenado y evaluado solo en español e inglés; no hay evidencia de comportamiento en otros idiomas.
- Riesgo de alucinación en cifras si la página no se lee correctamente o el digest es insuficiente; el entrenamiento mitiga parcialmente este riesgo con cierres honestos, pero no lo elimina.
- El parser del runtime debe aceptar la clave `answer` en el `done`; si solo conoce `summary`, hay que adaptarlo.
- La model card declara Apache-2.0, pero al derivar de Qwen2.5-7B-Instruct conviene verificar las condiciones de la base para uso comercial.
- No se documentan evaluaciones de sesgo ni de seguridad; el modelo hereda los sesgos de su base.
- El campo `language` del repo lista solo `en` mientras la model card declara `es` y `en`; conviene validar el comportamiento en español en el caso de uso concreto.
- No hay benchmarks publicados, por lo que la calidad debe evaluarse empíricamente en el pipeline objetivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MagmaStudios/VERO-One-Axom
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Copia 4-bit de Unsloth usada en entrenamiento: https://huggingface.co/unsloth/Qwen2.5-7B-Instruct-bnb-4bit
- VERO-Ember-Agent (modelo de los modos Lite y Normal): https://huggingface.co/MagmaStudios/VERO-Ember-Agent
- Organización Magma Studios: https://huggingface.co/MagmaStudios
- Colección VERO AI Series: https://huggingface.co/collections/MagmaStudios/vero-ai-series-magma-studios-6b1ad202723743076b878e57
