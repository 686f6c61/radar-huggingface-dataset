# BH-Language-AI/bs-chat-1.2b-v3

## Resumen

`bs-chat-1.2b-v3` es un modelo conversacional de 1.234B parámetros entrenado desde cero para el idioma bosnio por BH-Language-AI. Es la tercera iteración de una saga de modelos pequeños especializados en BCS (bosnio, croata, serbio), construidos sobre el modelo base `bs-base-1.2b-t20b`, un transformer de 20B tokens de entrenamiento en bosnio/croata/serbio con una perplejidad de validación (val_bpb) de 0.9323.

La relevancia de este modelo radica en su enfoque metodológico: todo el pipeline de SFT (supervised fine-tuning) se basa en extracción programática de QA desde Wikipedia en bosnio (72.902 artículos, 62.000 de entrenamiento y 5.371 reservados), sin modelos maestros (teacher models) ni datos sintéticos generados por LLM. Cada respuesta factual es una subcadena literal de su artículo fuente, verificado por una invariante de construcción. Esto lo convierte en un caso de estudio interesante para investigadores que trabajan en modelos de bajo recurso con garantías de trazabilidad factual.

El modelo tiene una ventana de contexto de 1.024 tokens, un vocabulario BPE de 65.536 tokens y se distribuye en safetensors (bfloat16) y GGUF (Q8_0 y Q4_K_M). Su licencia CC-BY-SA-4.0 permite uso comercial con atribución y share-alike.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BsLlmForCausalLM (estilo Llama: 17 capas, hidden 2304, 18 cabezas × 128, SwiGLU, RMSNorm, RoPE θ=10000, embeddings atados) |
| Parametros totales | 1.233.992.448 (1.2B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | bfloat16 (HF), Q8_0 y Q4_K_M (GGUF) |
| Idiomas soportados | Bosnio (bs) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer decoder-only de estilo Llama con 17 capas, dimensión oculta de 2.304, 18 cabezas de atención de 128 dimensiones cada una, activación SwiGLU, normalización RMSNorm, rotary positional embeddings (RoPE) con θ=10.000 y embeddings de entrada/salida atados. El vocabulario BPE tiene 65.536 tokens. El modelo base se entrenó desde cero sobre 20B tokens de bosnio/croata/serbio, alcanzando un val_bpb de 0.9323.

El pipeline de SFT se ejecutó íntegramente en el superordenador LUMI (AMD MI250X, proyecto 465003886). Los datos de entrenamiento son extractivos: 72.902 artículos de Wikipedia en bosnio (62.000 para entrenamiento, 5.371 reservados para evaluación). Cada respuesta factual es una subcadena literal del artículo fuente, y una invariante de construcción rechaza cualquier muestra que no cumpla esta condición. No se utilizó ningún modelo maestro. La versión v3 añadió QA programático con 12 plantillas regex sobre oraciones limpias, generando variantes con contexto (grounded QA) y sin contexto (closed-book). También incluyó una pasada de continued-pretraining de 65M tokens que degradó el formato de chat (COPY pasó de 100 a 26) y requirió una recuperación posterior con 2.000 pasos de SFT. El resultado neto en el conjunto sellado fue una macro media de 61.0 a 65.8.

## Capacidades

- Generación de texto conversacional en bosnio con formato de prompt plano (`Korisnik:` / `Asistent:`), sin plantilla de chat formal.
- QA extractivo con contexto: responde preguntas cuya respuesta es una subcadena literal del texto proporcionado en el prompt (FACT_CTX: 93.5%).
- QA closed-book sobre entidades vistas en entrenamiento (FACT: 39.4%).
- Resumen extractivo: "Sažmi u jednoj rečenici" produce una subcadena literal del párrafo (COPY: 100%).
- Generación de listas de 3 hechos en viñetas, cada uno una oración fuente (LIST: 44.1%).
- Restauración de diacríticos bosnios (č/ć/ž/š/đ) (DIACR: 85.7%).
- Rechazo de campos imposibles de conocer para entidades ficticias (REFUSE: 100%).
- Generación de mensajes comerciales (BIZ: 75.0%).
- Identidad y límites del asistente (IDENT: 58.3%).
- Tool calling con formato `<tool_call>{"name": ..., "arguments": {...}}</tool_call>` (TOOL: 55.0%).
- No soporta visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Atención al cliente en bosnio: el modelo puede gestionar conversaciones multi-turno dentro de su ventana de 1.024 tokens, con un formato de prompt simple (`Korisnik:` / `Asistent:`) que facilita la integración en sistemas de chat existentes. Su entrenamiento extractivo reduce el riesgo de inventar información cuando se le proporciona el texto fuente en el prompt.
- QA sobre documentos con evidencia en contexto: para aplicaciones de recuperación aumentada (RAG) donde se inyecta el artículo o fragmento en el prompt, el modelo alcanza un 93.5% de acierto en respuestas que son subcadenas literales del texto. Es adecuado para consultas sobre normativa, artículos enciclopédicos o documentación interna en bosnio.
- Generación de resúmenes extractivos: con una instrucción como "Sažmi u jednoj rečenici", el modelo produce una subcadena literal del párrafo (100% en evaluación), lo que lo hace útil para resúmenes verificables donde no se toleran paráfrasis inventadas.
- Restauración de diacríticos en textos bosnios: el modelo corrige textos escritos sin č/ć/ž/š/đ (85.7% de acierto), una tarea común en digitalización de documentos y normalización de corpus.
- Automatización de mensajes comerciales: para generar correos, notificaciones o respuestas comerciales en bosnio (75.0% en evaluación), el modelo puede integrarse en flujos de CRM o sistemas de ticketing.
- Tool calling en asistentes de calendario o gestión de tareas: el modelo emite JSON válido con el formato `<tool_call>` (55.0% de acierto) cuando se le proporciona una línea de sistema con la sintaxis de herramientas. Es adecuado para prototipos de agentes simples en bosnio, aunque la tasa de acierto no es apta para producción sin validación adicional.
- Evaluación de modelos de bajo recurso: investigadores pueden usar el conjunto sellado de 418 ítems (`eval/eval_sealed.jsonl`) y el conjunto de regresión de 452 ítems (`eval/eval_heldout.jsonl`) como referencia para comparar modelos en bosnio con métricas binarias y reproducibles.

## Benchmarks y rendimiento

Evaluación sellada de 418 ítems (nunca vista durante el desarrollo), decodificación greedy, comprobaciones binarias automáticas, sin penalizaciones de repetición. Macro media = promedio de categorías con igual peso.

| Modelo | FACT 66 | UNKNOWN 70 | FACT_CTX 62 | COPY 42 | LIST 34 | DIACR 42 | REFUSE 50 | BIZ 20 | IDENT 12 | TOOL 20 | Total | Micro | Macro |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| base (sin SFT) | 1.5 | 1.4 | 0.0 | 2.4 | 0.0 | 0.0 | 4.0 | 65.0 | 16.7 | 0.0 | 20/418 | 4.8 | 9.1 |
| v2 (v9) | 16.7 | 15.7 | 95.2 | 100 | 23.5 | 85.7 | 100 | 65.0 | 58.3 | 50.0 | 247/418 | 59.1 | 61.0 |
| v11 (solo QA) | 40.9 | 5.7 | 98.4 | 100 | 38.2 | 85.7 | 100 | 65.0 | 58.3 | 50.0 | 263/418 | 62.9 | 64.2 |
| v3 (v17, este) | 39.4 | 7.1 | 93.5 | 100 | 44.1 | 85.7 | 100 | 75.0 | 58.3 | 55.0 | 265/418 | 63.4 | 65.8 |

Notas del autor sobre los números:
- La prueba de McNemar emparejada entre v17 y v11 (el mejor checkpoint anterior) da 14 vs 12 discordantes, p = 0.85, por lo que no son estadísticamente distinguibles. v3 elige distintos compromisos (LIST, BIZ y TOOL suben; FACT_CTX y FACT bajan ligeramente) en lugar de superar claramente a v11.
- El conjunto antiguo de 452 ítems se usó para decisiones de desarrollo; v11 obtuvo 60.8 de macro en él. Ese conjunto permanece como puerta de regresión en el repositorio (`eval/eval_heldout.jsonl`); el conjunto de 418 ítems es `eval/eval_sealed.jsonl`.
- Existen otros candidatos del mismo run: v13 (DPO) obtiene UNKNOWN 37.1 pero FACT 24.2 (macro 65.0); v11 tiene FACT_CTX 98.4 (macro 64.2). v3 se eligió para equilibrar todas las categorías.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2.5 GB en bfloat16 (1.234B parámetros × 2 bytes), unos 1.3 GB en Q8_0 y unos 0.8 GB en Q4_K_M, más overhead de KV cache para 1.024 tokens de contexto (despreciable en comparación).
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM puede ejecutar el modelo en Q4_K_M o Q8_0. Para bfloat16 se recomienda una GPU con 6 GB o más (RTX 3060, RTX 4060, RTX 4090). En entornos de servidor, A100, H100 o MI250X son sobradamente suficientes; el modelo se entrenó en AMD MI250X.
- Cabe en GPU consumer: sí, en RTX 3060, RTX 4060, RTX 4090 y GPUs integradas con 8 GB o más en cuantización Q4_K_M.
- Opciones de despliegue: transformers (safetensors, bfloat16), llama.cpp y Ollama (GGUF Q8_0 / Q4_K_M). El tag `endpoints_compatible` sugiere compatibilidad con endpoints de Hugging Face. No se menciona soporte explícito para vLLM o TGI en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Rendimiento relevante |
|---|---|---|---|---|---|
| bs-chat-1.2b-v3 | 1.234B | 1.024 | bs | CC-BY-SA-4.0 | Macro 65.8 en eval sellada de 418 ítems |
| bs-chat-1.2b-v2 | 1.234B | 1.024 | bs | CC-BY-SA-4.0 | Macro 61.0 en la misma eval |
| bs-chat-1.2b-v11 | 1.234B | 1.024 | bs | CC-BY-SA-4.0 | Macro 64.2 en la misma eval |
| bs-base-1.2b-t20b | 1.234B | 1.024 | bs/cs/sr | no disponible | Base sin SFT; macro 9.1 en la misma eval |

No se dispone de datos de modelos comparables de otros autores en la información proporcionada. Los únicos puntos de comparación son versiones anteriores del mismo proyecto.

## Limitaciones y advertencias

- Alucinación en preguntas closed-book sobre entidades no vistas: la categoría UNKNOWN obtiene un 7.1%, lo que significa que el modelo tiende a inventar una respuesta en lugar de rechazar cuando no conoce la entidad. Es la propiedad más débil según el propio autor.
- Ventana de contexto muy limitada (1.024 tokens): no es adecuado para conversaciones largas, documentos extensos ni tareas que requieran mantener estado más allá de unos pocos turnos.
- Sin plantilla de chat formal: el formato de prompt es texto plano (`Korisnik:` / `Asistent:`), lo que requiere adaptación manual en frameworks que esperan plantillas estructuradas.
- Tool calling con tasa de acierto del 55.0%: no es fiable para producción sin validación del JSON generado ni reintentos.
- Identidad y límites del asistente con 58.3%: el modelo no siempre responde correctamente sobre quién es o qué puede hacer.
- Sesgos conocidos: no disponible. El entrenamiento se basa en Wikipedia en bosnio, lo que puede introducir sesgos de cobertura enciclopédica y de representación geográfica.
- Restricciones de licencia: CC-BY-SA-4.0 permite uso comercial con atribución y obligación de compartir bajo la misma licencia las obras derivadas. Es necesario revisar el cumplimiento en productos propietarios.
- El modelo solo soporta bosnio; no se ha evaluado en croata, serbio ni otros idiomas aunque el modelo base se entrenó en BCS.
- Los resultados de v3 no son estadísticamente distinguibles de v11 (p = 0.85); la elección de v3 responde a un equilibrio de categorías, no a una mejora clara.
- La pasada de continued-pretraining de 65M tokens degradó el formato de chat y requirió recuperación; esto sugiere fragilidad en el pipeline de entrenamiento que conviene tener en cuenta si se planean fine-tunings posteriores.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BH-Language-AI/bs-chat-1.2b-v3
- Versión anterior v2: https://huggingface.co/BH-Language-AI/bs-chat-1.2b-v2
- Modelo base: https://huggingface.co/BH-Language-AI/bs-base-1.2b-t20b
- Conjunto de evaluación sellada: `eval/eval_sealed.jsonl` (en el repositorio del modelo)
- Conjunto de regresión: `eval/eval_heldout.jsonl` (en el repositorio del modelo)
