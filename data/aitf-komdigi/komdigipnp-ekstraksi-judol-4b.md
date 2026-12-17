# aitf-komdigi/KomdigiPNP-ekstraksi-judol-4b

## Resumen

KomdigiPNP Ekstraksi Judol 4B es un modelo de extraccion de entidades afinado por el equipo aitf-komdigi sobre la base Qwen3-4B-Base. Su tarea es concreta: procesar comentarios en indonesio y devolver, en JSON estructurado, los nombres de sitios u operadores de apuestas online detectados (campo `keywords`) y los terminos de apuestas, invitaciones, ofertas o afirmaciones promocionales (campo `remarks`). No es un clasificador de toxicidad ni un moderador generico, sino un extractor de entidades orientado a un dominio muy especifico: el juego online ilegal en Indonesia.

Cada categoria se devuelve como dos arrays alineados por indice: `*_raw` con la cita literal del comentario y `*_clean` con la forma normalizada. El modelo distingue entre una queja que menciona un operador o termino de apuestas (se extrae la entidad, pero no se marca como promocion) y una promocion activa.

Con 4.022.468.096 parametros y licencia Apache 2.0, se distribuye en tres formatos (safetensors FP16 fusionado para vLLM, GGUF Q4_K_M en la rama `gguf` y adaptador LoRA en la rama `lora`). Su relevancia practica esta en que ofrece un pipeline de extraccion listo para produccion con metricas publicadas sobre 977 ejemplos de test, en un nicho donde los modelos generalistas rinden de forma irregular.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only de la familia Qwen3 (modelo base Qwen/Qwen3-4B-Base) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens (longitud de secuencia usada en entrenamiento y en los comandos de inferencia recomendados) |
| Tipos de cuantizacion | FP16 (safetensors fusionado), Q4_K_M (GGUF), QLoRA 4-bit para el run de entrenamiento |
| Idiomas soportados | indonesio (`id`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tres shards en `main`), GGUF (rama `gguf`), adaptador LoRA (rama `lora`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-4B-Base, un transformer decoder-only de 4.022 millones de parametros. El ajuste se realizo mediante SFT con QLoRA en 4 bits, rango 16, alpha 32, durante 2 epocas, con learning rate `2e-4` y longitud de secuencia de 2.048 tokens. El run identificado como `qwen3_4b_base_sft_splits_90_10_v12` empleo 8.296 ejemplos de entrenamiento, 1.084 de validacion y 977 de test.

La exportacion para vLLM fusiona el adaptador LoRA con la base en FP16, generando un modelo autonomo en tres shards `.safetensors`. La rama `gguf` contiene una version Q4_K_M con plantilla ChatML incluida y no requiere adaptador separado. Un detalle critico de despliegue: hay que conservar el tokenizer del repositorio, donde `<|im_end|>` esta mapeado al token EOS `151643`; sustituirlo por el tokenizer de la base degrada la generacion. El formato de salida esperado es JSON con las cuatro claves (`keywords_raw`, `keywords_clean`, `remarks_raw`, `remarks_clean`), con arrays vacios cuando la categoria no aparece.

## Capacidades

- Extraccion de entidades en indonesio: nombres de sitios y operadores de apuestas online en `keywords`.
- Extraccion de terminos de apuestas, invitaciones, ofertas y afirmaciones promocionales en `remarks`.
- Salida JSON estricta con pares `raw`/`clean` alineados por indice, pensada para consumo programatico.
- Distincion entre mencion y promocion: una queja que cita un operador devuelve la entidad pero no la marca como claim promocional.
- Normalizacion de entidades: el campo `clean` ofrece la forma normalizada frente a la cita literal de `raw`.
- Generacion de texto conversacional con formato ChatML (mensaje `system` con el prompt del sistema y un comentario por mensaje `user`).
- Soporte de despliegue en vLLM, llama.cpp y PEFT (via adaptador LoRA).
- No dispone de modo thinking, vision, audio, tool calling ni capacidades de agente multi-paso documentadas.

## Casos de uso

- Moderacion de comentarios en plataformas sociales: el modelo extrae en una sola pasada los operadores citados y las promociones activas de cada comentario, permitiendo priorizar la revision humana por volumen de menciones de un mismo sitio.
- Deteccion de campanas coordinadas de spam: al normalizar los nombres de operador en `keywords_clean`, se pueden agrupar comentarios de distintos usuarios que promocionan el mismo dominio y detectar patrones de difusion.
- Alimentacion de un sistema de listas de bloqueo: los `keywords_clean` sirven para actualizar de forma semiautomatica un registro de dominios y alias de operadores de apuestas.
- Analisis de quejas frente a promociones: la distincion entre mencion y claim permite separar denuncias de usuarios de publicidad encubierta sin un clasificador adicional.
- Investigacion sobre juego online ilegal: procesar corpus historicos de comentarios y construir series temporales de aparicion de operadores y terminos promocionales.
- Integracion en pipelines de moderacion existentes: la salida JSON con esquema fijo y la opcion GGUF Q4_K_M permiten ejecutar el modelo en infraestructura modesta junto a reglas deterministas.
- Filtrado previo en colas de atencion al cliente o foros: descartar comentarios con promociones de apuestas antes de que lleguen a un revisor humano.

## Benchmarks y rendimiento

Metricas publicadas por el autor sobre los 977 ejemplos de test del run `qwen3_4b_base_sft_splits_90_10_v12`:

| Metrica | Valor |
|---|---:|
| JSON valido | 99,80% |
| Esquema valido | 99,80% |
| Pares raw/clean alineados | 97,65% |
| Coincidencia completa | 66,94% |
| F1 strict `keywords_clean` | 94,57% |
| F1 strict `remarks_clean` | 77,49% |

Estos numeros provienen del informe agregado del run (`evaluation/metrics.json`) y, segun el propio autor, no corresponden a una reevaluacion de los exports FP16 o GGUF. No se han publicado comparativas frente a otros modelos en la informacion disponible.

## Requisitos de hardware

- Pesos FP16: aproximadamente 8 GB solo en pesos; el runtime necesita VRAM adicional para cache KV y computacion.
- GGUF Q4_K_M: cuantizacion de 4 bits que reduce el peso a una fraccion del FP16, apta para GPU de consumo y para ejecucion en CPU con llama.cpp.
- GPU recomendadas: no hay datos especificos del autor; por tamano, una GPU con 16 GB o mas de VRAM permite FP16 con contexto de 2.048 tokens, y tarjetas de 8-12 GB pueden usar la version Q4_K_M.
- Despliegue con vLLM: `vllm serve ... --dtype half --max-model-len 2048`, con `temperature=0` y `max_tokens=384` como punto de partida.
- Despliegue con llama.cpp: `llama-cli` sobre el GGUF Q4_K_M con `-c 2048 -n 384 --temp 0` y el prompt del sistema cargado con `-sysf system_prompt.txt`.
- Despliegue con PEFT: rama `lora` sobre la base Qwen3-4B-Base.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KomdigiPNP Ekstraksi Judol 4B | 4,02 B | 2.048 tokens | Extraccion de entidades de apuestas en indonesio | Apache 2.0 | HF (safetensors, GGUF, LoRA) |
| Qwen/Qwen3-4B-Base | 4,02 B | no disponible en la informacion | Modelo base generalista | Apache 2.0 | HF |
| Qwen3-4B (instruct) | 4,02 B | no disponible en la informacion | Generacion y razonamiento general | Apache 2.0 | HF |

La comparativa se limita a la familia base porque la informacion disponible no incluye otros modelos de extraccion de entidades en indonesio. Frente a Qwen3-4B-Base, este modelo anade un formato de salida JSON especifico del dominio y metricas de extraccion publicadas; a cambio, su uso fuera de la tarea de extraccion de apuestas en indonesio no esta evaluado.

## Limitaciones y advertencias

- Dominio estrecho: entrenado solo para extraccion de entidades de apuestas en comentarios en indonesio; su comportamiento en otras tareas o idiomas no esta evaluado.
- La coincidencia completa es del 66,94%: aunque el JSON y el esquema son validos en el 99,80% de los casos, la extraccion exacta falla en un tercio de los ejemplos, con F1 strict de 77,49% en `remarks_clean`.
- Riesgo de alucinacion en entidades: el modelo puede normalizar o completar nombres de operador; el autor recomienda validar el esquema y la alineacion raw/clean antes de almacenar salidas.
- No debe usarse como unica base para decisiones de moderacion; requiere revision humana o reglas adicionales.
- Las metricas proceden del run de entrenamiento y no de una reevaluacion de los exports FP16 o GGUF, por lo que el rendimiento en produccion puede diferir.
- El tokenizer debe ser el del repositorio (EOS `151643`); usar el de la base puede romper la generacion.
- Contexto limitado a 2.048 tokens y recomendacion de procesar un comentario por sesion para evitar contaminacion por historial.
- Sesgos conocidos: no disponibles.
- Restricciones de licencia: Apache 2.0 permite uso comercial; se incluye `LICENSE.upstream` con la licencia de la base Qwen3-4B-Base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aitf-komdigi/KomdigiPNP-ekstraksi-judol-4b
- GGUF Q4_K_M (rama `gguf`): https://huggingface.co/aitf-komdigi/KomdigiPNP-ekstraksi-judol-4b/blob/gguf/Qwen3-4B-Base.Q4_K_M.gguf
- Adaptador LoRA (rama `lora`): https://huggingface.co/aitf-komdigi/KomdigiPNP-ekstraksi-judol-4b/tree/lora
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Base
