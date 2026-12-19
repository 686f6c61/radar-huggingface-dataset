# BH-Language-AI/bs-chat-1.2b-v2

## Resumen

bs-chat-1.2b-v2 es un modelo conversacional de 1.234 millones de parámetros (1.2B) entrenado desde cero para el idioma bosnio por BH-Language-AI. Se construye sobre el modelo base BH-Language-AI/bs-base-1.2b-t20b y está diseñado para tareas de generación de texto, conversación y recuperación aumentada (retrieval), con especial énfasis en la respuesta anclada a contexto (grounded QA). Su arquitectura es de tipo Llama, con 17 capas, dimensión oculta de 2304, 18 cabezas de atención de 128 dimensiones, SwiGLU, RMSNorm, RoPE con theta 10000 y embeddings atados.

El modelo destaca por su enfoque metodológico: el autor publica una evaluación held-out de 452 ítems construida a partir de 5.371 artículos de Wikipedia excluidos del entrenamiento, con script reproducible. En esa evaluación, v2 obtiene un 57,5 % micro y un 59,8 % macro, con un 92,9 % en modo grounded QA (respuesta anclada a texto fuente). Es relevante ahora porque representa un caso poco común de modelo lingüístico para una lengua de bajos recursos (bosnio) entrenado desde cero, con transparencia sobre sus debilidades: el modo closed-book (sin contexto) es débil (25,7 % en FACT, 8,6 % en UNKNOWN), por lo que el autor recomienda explícitamente usarlo solo con contexto recuperado.

La versión v2 sustituye a v1 y ha sido marcada como superseded por v3, que añade extracción programática de QA desde Wikipedia bosnia y alcanza 65,8 macro en el mismo conjunto sellado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | BsLlmForCausalLM — estilo Llama: 17 capas, hidden 2304, 18 cabezas × 128, SwiGLU, RMSNorm, RoPE θ=10000, embeddings atados |
| Parámetros totales | 1.233.992.448 (1.2B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantización | bfloat16 (HF), Q8_0 y Q4_K_M (GGUF) |
| Idiomas soportados | bs (bosnio); tags incluyen bcs |
| Licencia | cc-by-sa-4.0 |
| Formato de pesos | safetensors (HF), GGUF (llama.cpp) |
| Vocabulario | 65.536 (BPE) |
| Plantilla de chat | ninguna; formato de texto plano `Korisnik: ... / Asistent: ...` |
| Modelo base | BH-Language-AI/bs-base-1.2b-t20b |
| Tamaño del repositorio | 4,6 GB |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer causal de estilo Llama con 17 capas, dimensión oculta de 2304, 18 cabezas de atención de 128 dimensiones, activación SwiGLU, normalización RMSNorm, codificación posicional rotatoria RoPE con theta 10000 y embeddings atados entre entrada y salida. El vocabulario BPE es de 65.536 tokens. El contexto máximo es de 1024 tokens, lo que limita las conversaciones multi-turno largas y la inclusión de documentos extensos como contexto.

El entrenamiento parte de un modelo base (bs-base-1.2b-t20b) entrenado desde cero y se completa con SFT (supervised fine-tuning) para convertirlo en modelo conversacional. La model card detalla cuatro correcciones aplicadas al pipeline de datos tras la evaluación: división de frases que ya no corta en expresiones como "1933. godine", filtrado de frases limpias para listas, uso de los 26.797 ejemplos de tool-call (en lugar de 3.000) y 600 ejemplos de rechazo ante entidades desconocidas. No se menciona RLHF ni DPO en la información disponible. El autor publica el conjunto de evaluación held-out (452 ítems, `eval/eval_heldout.jsonl`) y el script (`eval/eval_heldout.py`) para que cualquiera pueda reproducir los resultados.

## Capacidades

- Generación de texto conversacional en bosnio con formato de prompt `Korisnik: ... / Asistent: ...`.
- Respuesta anclada a contexto (grounded QA): dada una pregunta y un texto fuente, devuelve una frase extraída del texto (92,9 % en evaluación held-out).
- Resumen extractivo: "Sažmi u jednoj rečenici" devuelve una subcadena literal del párrafo (98,0 % en COPY).
- Restauración de diacríticos bosnios (č/ć/ž/š/đ) de forma determinista (75,0 % en DIACR).
- Rechazo ante campos inverificables (matični broj, JIB, margen exacto) para entidades inexistentes (100 % en REFUSE).
- Tool calling / function calling mediante etiquetas `<tool_call>` con JSON `{"name": ..., "arguments": {...}}` (50,0 % en TOOL).
- Identidad y capacidades del asistente (58,3 % en IDENT).
- Generación de mensajes de negocio (65,0 % en BIZ).
- Extracción de listas de hechos desde un párrafo (24,0 % en LIST).
- No dispone de visión, audio ni modo de razonamiento extendido (thinking mode) según la información disponible.

## Casos de uso

- Asistente de atención al ciudadano con contexto recuperado: dado un fragmento de Wikipedia bosnia o de un documento oficial, el modelo responde extrayendo una frase literal del texto (92,9 % en grounded QA), lo que lo hace adecuado para consultas factuales donde la fuente debe ser trazable. El pipeline recomendado es recuperar (retrieve) y luego responder (`ask.py`).
- Resumen extractivo de párrafos: para condensar un texto en una sola frase sin parafrasear, el modelo devuelve una subcadena literal del original (98,0 % en COPY), útil en pipelines de resumen verificable donde no se permite inventar contenido.
- Normalización de texto bosnio: restauración de diacríticos (č/ć/ž/š/đ) en corpus digitalizados o textos escritos sin acentos (75,0 % en DIACR), como paso previo a indexación o búsqueda.
- Automatización de acciones vía tool calling: el modelo emite llamadas JSON a herramientas con el formato entrenado (50,0 % en TOOL), por ejemplo crear eventos de calendario o registrar solicitudes en un backend, siempre que se valide el JSON antes de ejecutarlo.
- Generación de mensajes de negocio: redacción de comunicaciones formales en bosnio (65,0 % en BIZ), aunque la model card advierte que esta categoría no discrimina bien porque el modelo base también obtiene 65 %.
- Rechazo controlado ante datos inverificables: el modelo aprende a negarse a proporcionar identificadores o cifras que no puede conocer (100 % en REFUSE), lo que reduce el riesgo de invención en formularios o consultas administrativas.
- Prototipado de modelos lingüísticos para lenguas de bajos recursos: al estar entrenado desde cero y publicar evaluación reproducible, sirve como referencia metodológica y como base para experimentos con bosnio o lenguas cercanas del espacio bcs.

## Benchmarks y rendimiento

Evaluación held-out de 452 ítems, todos procedentes de 5.371 artículos excluidos del entrenamiento. Decodificación greedy, sin penalizaciones de repetición, comprobaciones binarias automáticas. La métrica principal es la media macro (cada categoría ponderada por igual).

| Modelo | FACT 70 | UNKNOWN 70 | COPY 50 | LIST 50 | DIACR 40 | REFUSE 50 | BIZ 20 | IDENT 12 | TOOL 20 | FACT_CTX 70 | Total | Micro | Macro |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| base (sin SFT) | 2,9 | 5,7 | 2,0 | 0,0 | 0,0 | 6,0 | 65,0 | 16,7 | 0,0 | 1,4 | 26/452 | 5,8 | 10,0 |
| v2 (este) | 25,7 | 8,6 | 98,0 | 24,0 | 75,0 | 100,0 | 65,0 | 58,3 | 50,0 | 92,9 | 260/452 | 57,5 | 59,8 |
| v2-prev (v8) | 21,4 | 15,7 | 98,0 | 16,0 | 77,5 | 100,0 | 65,0 | 58,3 | 45,0 | 92,9 | 258/452 | 57,1 | 59,0 |

Progresión en la evaluación anterior de 382 ítems (sin FACT_CTX):

| Modelo | FACT | UNKNOWN | COPY | LIST | DIACR | REFUSE | BIZ | IDENT | TOOL | Total | Macro |
|---|---|---|---|---|---|---|---|---|---|---|---|
| v4 | 14,3 | 12,9 | 94,0 | 10,0 | 70,0 | 98,0 | 75,0 | 66,7 | 50,0 | 181/382 | 54,5 |
| v5 | 11,4 | 12,9 | 92,0 | 16,0 | 70,0 | 100,0 | 70,0 | 58,3 | 40,0 | 178/382 | 52,3 |
| v6 | 12,9 | 32,9 | 94,0 | 42,0 | 70,0 | 100,0 | 70,0 | 58,3 | 60,0 | 211/382 | 60,0 |
| v7 | 18,6 | 31,4 | 96,0 | 36,0 | 75,0 | 100,0 | 70,0 | 58,3 | 50,0 | 212/382 | 59,5 |

La model card indica que v3, versión posterior, alcanza 65,8 macro en el mismo conjunto sellado de 418 ítems (v2: 61,0 en ese mismo conjunto).

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 2,5 GB de pesos (1.234 millones de parámetros × 2 bytes), más overhead de activaciones y KV cache; en la práctica, unos 3-4 GB para contexto de 1024 tokens.
- En cuantización Q8_0 (GGUF): aproximadamente 1,3 GB de pesos; en Q4_K_M: aproximadamente 0,8 GB.
- GPU recomendadas: cualquier GPU con 4 GB o más de VRAM para bfloat16; el modelo cabe holgadamente en GPUs de consumo como RTX 3060, RTX 4060, RTX 4090 o superiores. En cuantización Q4_K_M puede ejecutarse en CPU con llama.cpp.
- Opciones de despliegue: transformers (safetensors, bfloat16), llama.cpp y servidores compatibles con GGUF (Ollama, LM Studio, etc.). Los tags incluyen `endpoints_compatible` y `llama.cpp`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bs-chat-1.2b-v2 | 1.234M | 1024 | Macro 59,8 en held-out de 452 ítems; grounded QA 92,9 % | cc-by-sa-4.0 | Hugging Face, GGUF |
| bs-chat-1.2b-v3 | 1.234M (misma base) | no disponible | Macro 65,8 en conjunto sellado de 418 ítems | cc-by-sa-4.0 | Hugging Face (supersede a v2) |
| bs-chat-1.2b-v1 | 1.234M (misma base) | no disponible | Smoke test 17/17; en held-out real ~50-60 % | cc-by-sa-4.0 | Hugging Face (reemplazado por v2) |
| bs-base-1.2b-t20b (base) | 1.234M | no disponible | Macro 10,0 en held-out de 452 ítems | no disponible en la información | Hugging Face |

No se dispone en la información proporcionada de comparativas frente a modelos multilingües genéricos (por ejemplo, de la familia Llama o Mistral) en bosnio.

## Limitaciones y advertencias

- El modo closed-book es débil: en FACT (entidades vistas en entrenamiento) obtiene 25,7 % y en UNKNOWN (entidades nunca vistas) solo 8,6 %, lo que significa que tiende a inventar respuestas ante preguntas factuales sin contexto. La model card lo señala como "la peor propiedad del modelo" y recomienda usarlo exclusivamente con contexto recuperado.
- Contexto limitado a 1024 tokens: restringe conversaciones multi-turno largas y la inclusión de documentos extensos como contexto.
- La extracción de listas de hechos (LIST) es baja (24,0 %), por lo que no es fiable para tareas de resumen estructurado en viñetas.
- El tool calling acierta en el 50,0 % de los casos; el JSON emitido debe validarse antes de ejecutar acciones.
- La categoría BIZ no discrimina (el modelo base también obtiene 65 %), por lo que no debe usarse como evidencia de calidad en mensajes de negocio.
- Licencia cc-by-sa-4.0: permite uso comercial con atribución y obligación de compartir bajo la misma licencia las obras derivadas; conviene revisar implicaciones si se integra en productos propietarios.
- El modelo ha sido marcado como superseded por v3; para nuevos desarrollos se recomienda evaluar v3.
- No se dispone de información sobre sesgos específicos más allá de los derivados del corpus de entrenamiento (Wikipedia bosnia).
- El formato de prompt no usa plantilla de chat estándar; es necesario respetar el formato `Korisnik: ... / Asistent: ...` para obtener resultados correctos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BH-Language-AI/bs-chat-1.2b-v2
- Versión que lo sustituye (v3): https://huggingface.co/BH-Language-AI/bs-chat-1.2b-v3
- Versión anterior (v1): https://huggingface.co/BH-Language-AI/bs-chat-1.2b-v1
- Modelo base: https://huggingface.co/BH-Language-AI/bs-base-1.2b-t20b
- Conjunto de evaluación held-out: https://huggingface.co/BH-Language-AI/bs-chat-1.2b-v2/blob/main/eval/eval_heldout.jsonl
- Script de evaluación: https://huggingface.co/BH-Language-AI/bs-chat-1.2b-v2/blob/main/eval/eval_heldout.py
