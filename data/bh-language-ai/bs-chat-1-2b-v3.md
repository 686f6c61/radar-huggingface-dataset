# BH-Language-AI/bs-chat-1.2b-v3

## Resumen

bs-chat-1.2b-v3 es un modelo de chat en bosnio de 1.234 millones de parámetros entrenado desde cero por BH-Language-AI, tercera iteración de la familia bs-chat. Deriva del modelo base bs-base-1.2b-t20b (20.000 millones de tokens BCS, val_bpb 0,9323) mediante un pipeline de SFT que combina instrucciones conversacionales con QA extractivo generado programáticamente a partir de 72.902 artículos de Wikipedia en bosnio, sin modelo profesor ni hechos inventados.

La arquitectura es estilo Llama (`BsLlmForCausalLM`): 17 capas, dimensión oculta 2304, 18 cabezas de 128 dimensiones, SwiGLU, RMSNorm, RoPE con theta 10000 y embeddings atados. El contexto es de 1024 tokens y el vocabulario de 65.536 tokens BPE. Su relevancia radica en ser uno de los pocos modelos conversacionales entrenados íntegramente desde cero para bosnio, con evaluación sellada de 418 ítems y resultados publicados por categoría.

El autor advierte que v3 ha sido superado por bs-chat-1.2b-v4 para uso general (macro 68,9 frente a 65,8), aunque v3 conserva mejor recuperación de hechos cerrados (FACT 39,4 frente a 19,7 en v4). El modelo se distribuye en safetensors (bfloat16) y GGUF (Q8_0, Q4_K_M), con licencia CC-BY-SA-4.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | `BsLlmForCausalLM`, estilo Llama: 17 capas, hidden 2304, 18 cabezas × 128, SwiGLU, RMSNorm, RoPE θ=10000, embeddings atados |
| Parámetros totales | 1.233.992.448 (1,2B) |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantización | bfloat16 (HF), Q8_0 y Q4_K_M (GGUF) |
| Idiomas soportados | Bosnio (bs); el autor menciona BCS en las etiquetas |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | safetensors, GGUF |

Datos adicionales: vocabulario de 65.536 tokens (BPE); plantilla de chat: ninguna (formato de texto plano `Korisnik:` / `Asistent:`); tamaño del repositorio en el Hub: 4,6 GB; modelo base: BH-Language-AI/bs-base-1.2b-t20b.

## Arquitectura y entrenamiento

El modelo es un transformer causal denso de 17 capas con atención estándar (sin variantes lineales ni decodificación especulativa documentadas), normalización RMSNorm, activación SwiGLU, RoPE con theta 10000 y embeddings atados entre entrada y salida. El modelo base se entrenó desde cero con 20.000 millones de tokens BCS, alcanzando un val_bpb de 0,9323.

El pipeline de SFT de v3 (internamente v17) añadió sobre v2 (v9) un conjunto de QA extractivo generado con 12 plantillas regex sobre frases limpias de Wikipedia en bosnio, donde la respuesta es una subcadena literal del artículo. Se generaron variantes con evidencia en el prompt (grounded QA) y variantes de libro cerrado (closed-book) de las mismas preguntas, lo que eleva las categorías FACT y LIST. Además, se realizó una etapa de continued-pretraining de 65 millones de tokens que degradó el formato de chat (COPY cayó de 100 a 26) y requirió una recuperación posterior con 2000 pasos de SFT. Todo el entrenamiento se ejecutó en LUMI (AMD MI250X, proyecto 465003886). No se documenta el uso de RLHF; sí existe una variante v13 entrenada con DPO, no seleccionada como release.

## Capacidades

- Generación de texto conversacional en bosnio con formato de texto plano (`Korisnik:` / `Asistent:`).
- QA con evidencia en contexto (grounded QA): responde con subcadenas literales del texto proporcionado (FACT_CTX 93,5 % en la evaluación sellada).
- Recuperación de hechos de libro cerrado sobre entidades vistas en entrenamiento (FACT 39,4 %).
- Resumen extractivo: produce una subcadena literal del párrafo solicitado (COPY 100 %).
- Generación de listas de tres hechos extraídos de texto fuente (LIST 44,1 %).
- Restauración de diacríticos bosnios č/ć/ž/š/đ (DIACR 85,7 %).
- Rechazo de campos inverificables en entidades ficticias, como matični broj, JIB o márgenes (REFUSE 100 %).
- Redacción de mensajes de negocio (BIZ 75,0 %).
- Identidad y límites del asistente (IDENT 58,3 %).
- Tool calling mediante etiquetas `<tool_call>` con JSON `{"name": ..., "arguments": {...}}`, activado con una línea de sistema (TOOL 55,0 %).
- No dispone de visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Asistente conversacional en bosnio para atención al cliente: el modelo mantiene el formato `Korisnik:` / `Asistent:` y puede gestionar turnos cortos dentro de su ventana de 1024 tokens, adecuado para consultas de una o dos interacciones.
- QA sobre documentos con evidencia: insertando el artículo o fragmento en el prompt bajo el formato `Pitanje:` / `Tekst:`, el modelo responde con subcadenas literales del texto (93,5 % en FACT_CTX), lo que permite construir asistentes de consulta documental verificable.
- Resumen extractivo de párrafos: la puntuación COPY del 100 % lo hace apto para tareas donde se exige una frase literal del original, como resúmenes de una sola oración en pipelines de indexación.
- Normalización de texto bosnio: la restauración de diacríticos (85,7 %) permite usarlo como paso de limpieza en pipelines de datos o en corrección de texto escrito sin č/ć/ž/š/đ.
- Integración de acciones mediante tool calling: con la línea de sistema de herramientas, genera JSON válido con el nombre de la herramienta y argumentos esperados (55,0 % en TOOL), utilizable en asistentes de calendario o formularios simples.
- Redacción de comunicaciones de negocio: la categoría BIZ (75,0 %) lo hace utilizable para borradores de mensajes comerciales o institucionales en bosnio.
- Evaluación y experimentación lingüística: al ser un modelo entrenado desde cero con datos y evaluación documentados, sirve como referencia reproducible para investigación en modelos de bajo recurso.

## Benchmarks y rendimiento

Evaluación sellada de 418 ítems (Wikipedia retenida, nunca usada en desarrollo), decodificación greedy, comprobaciones binarias automáticas, sin penalizaciones de repetición. La métrica principal es la media macro (cada categoría pesa igual).

| Modelo | FACT 66 | UNKNOWN 70 | FACT_CTX 62 | COPY 42 | LIST 34 | DIACR 42 | REFUSE 50 | BIZ 20 | IDENT 12 | TOOL 20 | Total | Micro | Macro |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| base (sin SFT) | 1,5 | 1,4 | 0,0 | 2,4 | 0,0 | 0,0 | 4,0 | 65,0 | 16,7 | 0,0 | 20/418 | 4,8 | 9,1 |
| v2 (v9) | 16,7 | 15,7 | 95,2 | 100 | 23,5 | 85,7 | 100 | 65,0 | 58,3 | 50,0 | 247/418 | 59,1 | 61,0 |
| v11 (solo QA) | 40,9 | 5,7 | 98,4 | 100 | 38,2 | 85,7 | 100 | 65,0 | 58,3 | 50,0 | 263/418 | 62,9 | 64,2 |
| v3 (v17, este) | 39,4 | 7,1 | 93,5 | 100 | 44,1 | 85,7 | 100 | 75,0 | 58,3 | 55,0 | 265/418 | 63,4 | 65,8 |

Notas del autor sobre los números:

- La prueba de McNemar emparejada entre v17 y v11 da 14 frente a 12 discordantes, p = 0,85: no son estadísticamente distinguibles.
- En el conjunto antiguo de 452 ítems (usado para decisiones de desarrollo), v3 obtiene 272/452, micro 60,2, macro 63,2 (v2/v9: 260/452, 57,5/59,8; v10: 62,2; v11: 60,8).
- Variantes alternativas de la misma ejecución: v13 (DPO) alcanza UNKNOWN 37,1 pero FACT 24,2 (macro 65,0); v11 tiene FACT_CTX 98,4 (macro 64,2).
- Según el autor, v4 supera a v3 en uso general (macro 68,9, micro 69,1, UNKNOWN 64,3, TOOL 60) pero baja FACT de 39,4 a 19,7.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,5 GB en bfloat16 (1,234B × 2 bytes más overhead de KV cache para 1024 tokens); alrededor de 1,3 GB en GGUF Q8_0 y unos 0,8-0,9 GB en Q4_K_M.
- GPU recomendadas: cualquier GPU con 4 GB o más de VRAM es suficiente en cuantización Q4_K_M o Q8_0; en bfloat16 basta con 4-6 GB. No requiere A100 ni H100, aunque funcionará en ellas con baja utilización.
- Cabe en GPU de consumo: sí, en RTX 3060, RTX 4060, RTX 4090 y similares; también en Apple Silicon vía llama.cpp.
- Opciones de despliegue: transformers (safetensors, requiere `trust_remote_code` por el código personalizado `BsLlmForCausalLM`), llama.cpp y Ollama con los GGUF publicados; compatible con endpoints del Hub. No se documenta soporte de vLLM ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Macro (eval. sellada) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bs-chat-1.2b-v3 (este) | 1,234B | 1024 | 65,8 | CC-BY-SA-4.0 | Hugging Face, safetensors y GGUF |
| bs-chat-1.2b-v4 | 1,234B (misma arquitectura) | 1024 | 68,9 | CC-BY-SA-4.0 | Hugging Face; recomendado por el autor para uso general |
| bs-chat-1.2b-v2 | 1,234B (misma arquitectura) | 1024 | 61,0 | CC-BY-SA-4.0 | Hugging Face; superado por v3 |
| bs-base-1.2b-t20b | 1,234B | 1024 | 9,1 | no disponible en la información | Hugging Face; modelo base sin SFT |

No se dispone de datos de benchmarks frente a modelos de otros autores de tamaño comparable; la comparativa se limita a los checkpoints de la propia familia.

## Limitaciones y advertencias

- Alucinación en entidades desconocidas: UNKNOWN es 7,1 %, la propiedad más débil del modelo; ante una entidad no vista tiende a inventar una respuesta en lugar de rechazar.
- Contexto muy limitado: 1024 tokens restringen conversaciones multi-turno largas y documentos extensos.
- Monolingüe: entrenado y evaluado solo en bosnio; no hay garantías de comportamiento en otros idiomas.
- Sin plantilla de chat: depende de un formato de texto plano exacto (`Korisnik:` / `Asistent:`); el uso de plantillas estándar puede degradar el formato.
- Recuperación de hechos cerrados moderada: FACT 39,4 %; para QA fiable debe usarse el modo con evidencia en el prompt.
- Tool calling imperfecto: TOOL 55,0 %; puede producir argumentos incorrectos o JSON inválido en un porcentaje significativo de casos.
- Licencia CC-BY-SA-4.0: permite uso comercial pero exige atribución y compartir obras derivadas bajo la misma licencia; revisar implicaciones para productos propietarios.
- Modelo superado: el propio autor recomienda v4 para uso general y reserva v3 para recuperación de hechos cerrados.
- Requiere código personalizado (`custom_code`, `trust_remote_code`) en transformers, lo que implica ejecutar código del repositorio.
- No se documentan sesgos específicos ni evaluación de seguridad; el entrenamiento se basa en Wikipedia en bosnio, con la cobertura y los sesgos de esa fuente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BH-Language-AI/bs-chat-1.2b-v3
- Versión recomendada por el autor (v4): https://huggingface.co/BH-Language-AI/bs-chat-1.2b-v4
- Versión anterior (v2): https://huggingface.co/BH-Language-AI/bs-chat-1.2b-v2
- Modelo base: https://huggingface.co/BH-Language-AI/bs-base-1.2b-t20b
