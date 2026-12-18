# BH-Language-AI/bs-chat-2.4b-v1

## Resumen

bs-chat-2.4b-v1 es un modelo de chat en bosnio de 2,41 mil millones de parámetros desarrollado por BH-Language-AI, entrenado desde cero y especializado en question answering con grounding (responder a partir de un texto proporcionado). Se construye mediante depth growth a partir de la serie propia de 1,2B: cada bloque de 17 capas se duplica hasta 34 capas, con inicialización de identidad en los bloques copiados, y después se somete a continued pretraining y SFT sobre un corpus bosnio/croata/serbio.

El modelo está optimizado para RAG y QA anclado a contexto: obtiene 86,0 de micro y 97,8 de macro en la evaluación grounded sobre 300 preguntas retenidas, con 96,8 en FACT_CTX y 100 en COPY. Su contexto es corto (1024 tokens) y su licencia es CC-BY-SA-4.0, lo que condiciona el uso comercial. Es relevante como ejemplo de modelo lingüístico de bajo recurso entrenado íntegramente en infraestructura europea (LUMI, AMD MI250X) y publicado con pesos en safetensors y GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BsLlmForCausalLM (transformer decoder-only): 34 capas, hidden 2304, 18 cabezas x 128, SwiGLU, RMSNorm, RoPE theta=10000, embeddings atados |
| Parametros totales | 2.316.987.648 (2,4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | bfloat16 (HF), Q8_0 y Q4_K_M (GGUF) |
| Idiomas soportados | bs (bosnio); corpus de entrenamiento tambien incluye hr y sr |
| Licencia | cc-by-sa-4.0 |
| Formato de pesos | safetensors (bfloat16, 4,63 GB, 240 tensores), GGUF (Q8_0 2,46 GB, Q4_K_M 1,43 GB) |

Otros datos: vocabulario de 65.536 tokens (BPE, mismo tokenizador que la serie 1.2B), plantilla de chat inexistente (formato de texto plano `Korisnik: …\nAsistent: …`), tamano del repo 8,5 GB, modelo base BH-Language-AI/bs-chat-1.2b-v4.

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only denso de 34 capas y dimension oculta 2304, con 18 cabezas de atención de 128 dimensiones, activación SwiGLU, normalización RMSNorm, RoPE con theta 10000 y embeddings atados entre entrada y salida. Se obtiene por depth growth desde el checkpoint CPT de 1,2B (17 capas): cada bloque se duplica y en la copia se anulan `attn.proj` y `mlp.down`, de modo que los bloques nuevos arrancan como identidad.

El entrenamiento consta de dos fases. La continued pretraining usa un corpus BCS de 30,6B tokens (`bos_Latn` 5-9, `hr`, `sr`) durante 6.000 pasos con 524.288 tokens por paso (3,15B tokens vistos), batch 4 x acumulación 16 x 8 GCD, LR 3e-5 con schedule WSD (warmup 2.000, mínimo 3e-6) en bf16; la validación baja de 5,3323 a 5,0660 de bpb en el paso 6.000, donde se detiene por plateau. La fase SFT emplea el conjunto `chat_v26_ground` de 274.252 ejemplos (84.868 de chat_v21_balans y 189.384 de grounded QA v2 generados programáticamente desde Wikipedia en bosnio con respuestas literales), 6.000 pasos, batch 4 x 8 GCD, secuencia 1024, LR 8e-5, 2,02 h de reloj y 8,08 GPU-h. Todo el entrenamiento se ejecutó en LUMI (AMD MI250X, nodos estándar g, proyecto 465003886).

## Capacidades

- Generación de texto en bosnio y respuesta conversacional en formato de turnos `Korisnik:` / `Asistent:`.
- Question answering anclado a contexto (grounded QA): responde extrayendo o parafraseando información del texto suministrado.
- Manejo explícito de información ausente: puntuación alta en UNKNOWN (71,4) y REFUSE (100), con preferencia por rechazar antes que inventar.
- Copia literal fiable de fragmentos del contexto (COPY 100) y listas (LIST 52,9).
- Normalización diacrítica parcial (DIACR 71,4).
- Capacidad de tool calling limitada (TOOL 40,0) y de identidad de asistente limitada (IDENT 41,7).
- No dispone de visión, audio, ni modo de razonamiento extendido. No hay soporte declarado de function calling estructurado ni de agentes multi-paso.

## Casos de uso

- RAG sobre Wikipedia o corpus documentales en bosnio: el modelo está entrenado específicamente para responder a partir de un texto pegado en el prompt (`Odgovori na osnovu teksta.`), con 86,0 de micro y 97,8 de macro en la evaluación grounded, por lo que encaja como generador final de un pipeline de recuperación con fragmentos de hasta 1024 tokens.
- Atención al cliente en bosnio con base de conocimiento cerrada: la puntuación de REFUSE 100 y UNKNOWN 71,4 reduce el riesgo de respuestas inventadas cuando la consulta queda fuera del contexto suministrado.
- Extracción de fechas y cifras de artículos: date_mention 85,1 y number_mention 82,3 en la evaluación grounded lo hacen adecuado para tareas de extracción literal en documentos estructurados débilmente.
- Generación de definiciones y fichas breves: definition 100 en la evaluación grounded, útil para glosarios y resúmenes de entradas enciclopédicas.
- Prototipado de asistentes locales en bosnio con llama.cpp u Ollama: los GGUF Q4_K_M (1,43 GB) y Q8_0 (2,46 GB) permiten ejecución en portátiles y equipos sin GPU dedicada.
- Investigación en modelos de bajo recurso: publicación de pesos, conjuntos de evaluación (418 sellados, 452 held-out, 300 grounded) y receta de depth growth permiten reproducir y comparar experimentos sobre lenguas eslavas del sur.
- Clasificación o normalización de texto bosnio con diacríticos: DIACR 71,4 lo hace utilizable como paso previo de normalización, aunque con revisión humana.

## Benchmarks y rendimiento

Evaluación sellada (418 ítems, mismo conjunto que la serie 1.2B; usado como dev set, IC 95 % Wilson ≈ ±4,5 pp):

| Modelo | FACT 66 | UNKNOWN 70 | FACT_CTX 62 | COPY 42 | LIST 34 | DIACR 42 | REFUSE 50 | BIZ 20 | IDENT 12 | TOOL 20 | total | micro | macro |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| bs-chat-1.2b-v3 | 39,4 | 7,1 | 93,5 | 100 | 44,1 | 85,7 | 100 | 75,0 | 58,3 | 55,0 | 265/418 | 63,4 | 65,8 |
| bs-chat-1.2b-v4 | 19,7 | 64,3 | 91,9 | 95,2 | 44,1 | 85,7 | 100 | 70,0 | 58,3 | 60,0 | 289/418 | 69,1 | 68,9 |
| bs-chat-1.2b-v4-grounded | 12,1 | 70,0 | 93,5 | 97,6 | 52,9 | 71,4 | 94,0 | 20,0 | 41,7 | 35,0 | 274/418 | 65,6 | 63,5 |
| bs-chat-2.4b-v1 | 10,6 | 71,4 | 96,8 | 100 | 52,9 | 71,4 | 100 | 40,0 | 41,7 | 40,0 | 278/418 | 66,5 | 62,5 |

Evaluación grounded (300 preguntas retenidas de 3.465 artículos no vistos; prompt `Odgovori na osnovu teksta.\nPitanje: <q>\nTekst: <article>`, decodificación greedy, acierto si la respuesta dorada aparece en la salida):

| Modelo | micro | macro | date_mention (188) | number_mention (79) | definition (14) |
|---|---|---|---|---|---|
| bs-chat-1.2b-v4 | 62,3 | 73,3 | 59,0 | 62,0 | 78,6 |
| bs-chat-1.2b-v4-grounded | 83,7 | 97,5 | 82,4 | 79,7 | 100 |
| bs-chat-2.4b-v1 | 86,0 | 97,8 | 85,1 | 82,3 | 100 |

## Requisitos de hardware

- VRAM estimada en bfloat16: alrededor de 4,6 GB solo para pesos, más overhead de activaciones y KV cache; con contexto de 1024 tokens el KV cache es reducido.
- GGUF Q8_0: 2,46 GB de pesos, ejecutable en GPU consumer de 6-8 GB o en CPU con llama.cpp.
- GGUF Q4_K_M: 1,43 GB de pesos, cabe en GPUs consumer de 4 GB o en portátiles modernos con CPU.
- GPUs recomendadas: cualquier RTX 3060/4060 o superior para Q4_K_M y Q8_0; A100, H100 o MI250X para bfloat16 y lotes grandes.
- Opciones de despliegue: transformers (con `trust_remote_code=True`), llama.cpp y Ollama mediante el `Modelfile` incluido; vLLM y TGI no están documentados en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Grounded QA | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bs-chat-2.4b-v1 | 2,4B | 1024 | 86,0 micro / 97,8 macro | CC-BY-SA-4.0 | safetensors + GGUF |
| bs-chat-1.2b-v4-grounded | 1,2B | no disponible | 83,7 micro / 97,5 macro | no disponible | safetensors + GGUF |
| bs-chat-1.2b-v4 | 1,2B | no disponible | 62,3 micro / 73,3 macro | no disponible | safetensors + GGUF |
| bs-chat-1.2b-v3 | 1,2B | no disponible | no disponible | no disponible | safetensors + GGUF |

No se dispone de comparación con modelos de otros autores en la información proporcionada.

## Limitaciones y advertencias

- Contexto muy corto (1024 tokens): no admite documentos largos ni conversaciones multi-turno extensas sin truncado.
- FACT cerrado muy bajo (10,6): el modelo no es fiable para preguntas de conocimiento sin contexto; para chat general el autor recomienda bs-chat-1.2b-v4 y para recuerdo cerrado bs-chat-1.2b-v3.
- Debilidad en tool calling (40,0), identidad (41,7) y tareas de negocio (40,0), consecuencia de un mix de SFT centrado en grounded QA.
- Macro en evaluación sellada (62,5) ligeramente inferior a bs-chat-1.2b-v4-grounded (63,5).
- El conjunto sellado de 418 ítems se ha usado para decisiones de desarrollo en toda la serie; debe tratarse como dev set, con IC 95 % de aproximadamente ±4,5 pp.
- Licencia CC-BY-SA-4.0: obliga a atribución y a compartir derivados bajo la misma licencia, lo que puede limitar su integración en productos propietarios.
- Plantilla de chat inexistente: requiere formatear manualmente los turnos como `Korisnik:` / `Asistent:`.
- Cobertura lingüística limitada al bosnio (con hr y sr en el corpus); el rendimiento en otros idiomas no está documentado.
- Riesgo de alucinación en preguntas fuera de contexto, mitigado parcialmente por REFUSE 100 y UNKNOWN 71,4, pero no eliminado.
- Requiere `trust_remote_code=True` por el código personalizado `BsLlmForCausalLM`, con la revisión de seguridad que ello implica.
- Sin datos de sesgo publicados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BH-Language-AI/bs-chat-2.4b-v1
- Modelo base: https://huggingface.co/BH-Language-AI/bs-chat-1.2b-v4
- Repositorio de la organizacion: https://huggingface.co/BH-Language-AI
- Infraestructura de entrenamiento (LUMI): https://www.lumi-supercomputer.eu/
- No se han encontrado otros enlaces (papers, blogs, demos) en la información disponible.
