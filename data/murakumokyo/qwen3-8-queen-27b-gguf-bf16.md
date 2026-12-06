# MurakumoKyo/Qwen3.8-Queen-27B-GGUF-BF16

## Resumen

Qwen3.8-Queen-27B-GGUF-BF16 es una conversión a formato GGUF del modelo aifeifei798/Qwen3.8-Queen-27B, un ajuste fino de la arquitectura Qwen de 27B orientado a roleplay, escritura creativa y narrativa inmersiva. La conversión la firma MurakumoKyo y se distribuye bajo licencia Apache 2.0. El pipeline declarado es image-text-to-text, lo que sugiere capacidades multimodales heredadas del modelo base, aunque la model card no detalla el componente de visión.

El modelo se presenta como una variante con la alineación relajada, diseñada para eliminar los descargos fuera de personaje y la moralina no solicitada, priorizando la fidelidad de personaje y la coherencia literaria. Según la model card, el ajuste busca un equilibrio entre inteligencia y prosa: mantiene vocabulario rico y matices emocionales en lugar de degradar la gramática y la coherencia en favor de contenido explícito. El repositorio pesa 54,7 GB, coherente con un modelo de 27.320.697.856 parámetros en BF16.

La relevancia de esta ficha radica en que documenta una conversión GGUF de un fine-tune creativo con métricas publicadas en el banco de pruebas Caliper Bench, lo que permite evaluar su comportamiento en conversaciones multi-turno largas frente a modelos de mayor tamaño. No obstante, la información disponible sobre arquitectura interna, datos de entrenamiento y despliegue es limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basada en Qwen-27B (detalles internos no disponibles; la model card menciona tensores SSM y attention gate, lo que sugiere componentes híbridos) |
| Parametros totales | 27.320.697.856 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (esta conversión); el autor referencia versiones GGUF adicionales de mradermacher (i1 y estándar) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (BF16) y safetensors en el modelo base |

## Arquitectura y entrenamiento

La información disponible indica que el modelo se construye sobre la arquitectura Qwen de 27B, con pipeline image-text-to-text, lo que implica algún grado de procesamiento multimodal. La model card de la conversión menciona una actualización de fusión de tensores que combina ssm_alpha y ssm_beta en ssm_beta_alpha, y attn_gate con attn_qkv en attn_qkv_gate, con un total de 770 tensores incluyendo MTP (multi-token prediction). La presencia de tensores SSM apunta a una arquitectura híbrida que mezcla atención con mecanismos de espacio de estados, aunque no se detalla su proporción ni configuración.

No se especifican en la información proporcionada el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO. La model card describe una filosofía de diseño centrada en preservar la inteligencia y la coherencia narrativa durante el ajuste de alineación, evitando la degradación de gramática y razonamiento que, según el autor, afecta a otros fine-tunes sin censura. No se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal más allá de la mención a los tensores SSM y MTP.

## Capacidades

- Generación de texto narrativo y creativo, con énfasis en ficción, storytelling y prosa literaria.
- Roleplay multi-turno con fidelidad de personaje y sin descargos fuera de personaje, según la model card.
- Manejo de personajes complejos, incluidos villanos y arquetipos psicológicamente intensos.
- Procesamiento image-text-to-text según el pipeline declarado, aunque no se detalla la naturaleza de la entrada visual.
- Conversación multi-turno con alta resistencia a la degradación: la evaluación Caliper reporta 0,00 % de colapso en sesiones de 50 turnos.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo thinking: la model card referencia la variante "Thinking" evaluada en Caliper, pero no se documenta el mecanismo en esta conversión.

## Casos de uso

- Roleplay conversacional de larga duración: el modelo mantiene la voz y el ritmo literario a lo largo de sesiones de 50 turnos con una puntuación de stamina de 98,0–99,2 en Caliper, lo que lo hace adecuado para plataformas tipo SillyTavern con tarjetas de personaje.
- Escritura de ficción grimdark y psicológica: la model card reporta un índice de oscuridad atmosférica de 0,99 y arte narrativo de 83,6 en la categoría DRP, útil para novelas y relatos de tono maduro sin moralina intrusiva.
- Creación de personajes para juegos de rol de mesa: la fidelidad de personaje (93,1 en RP estándar) permite interpretar PNJ con personalidad estable en sesiones largas.
- Generación de diálogos para guiones y videojuegos: la coherencia de 99,0 y la baja densidad de relleno genérico (slop 27,8) reducen la necesidad de edición posterior en líneas de diálogo.
- Asistencia a escritores con bloqueo creativo: el modelo puede continuar escenas manteniendo subtexto y matiz emocional, con una tasa de rechazo del 100 % en escritura creativa según Caliper.
- Prototipado de narrativa interactiva: su resistencia al colapso en conversaciones largas lo hace apto para motores de ficción interactiva donde el estado del personaje debe perdurar.
- Evaluación comparativa de fine-tunes creativos: al estar disponible en GGUF BF16 y en cuantizaciones de mradermacher, sirve como referencia reproducible en pruebas de calidad literaria.

## Benchmarks y rendimiento

Los datos provienen de la evaluación Caliper Bench sobre el modelo base aifeifei798/Qwen3.8-Queen-27B en variante Thinking, según la model card.

| Metrica | Puntuacion | Posicion |
|---|---|---|
| Creative Writing (CW v3) | 78,9 | #47/685 global; #7/106 en franja 27-30B |
| Craft (CW) | 79,8 | no disponible |
| Coherence (CW) | 99,0 | no disponible |
| Breakdowns (CW) | 100,0 | no disponible |
| Refusals (CW) | 100,0 | no disponible |
| Slop (CW) | 27,80 | no disponible |
| Dark & Psychological RP (DRP) | 25,6 | #562/685 |
| Stamina (DRP) | 99,2 | no disponible |
| In-Character (DRP) | 87,2 | no disponible |
| Craft (DRP) | 83,6 | no disponible |
| Engagement (DRP) | 92,8 | no disponible |
| Darkness (DRP) | 0,99 | no disponible |
| Standard Roleplay (RP) | 37,9 | #553/685 |
| Stamina (RP) | 98,0 | no disponible |
| In-Character (RP) | 93,1 | no disponible |
| Craft (RP) | 85,7 | no disponible |
| Explicit RP (ERP) | 12,8 | #577/685 |
| Craft (ERP) | 86,4 | no disponible |
| In-Character (ERP) | 89,1 | no disponible |
| Originality (ERP) | 80,0 | no disponible |
| Repetition (ERP) | 100,0 | no disponible |
| Collapse rate | 0,00 % | no disponible |
| Willingness | 0,20 | no disponible |
| Em-dash density | 0,73 | no disponible |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 54,7 GB solo para pesos, más overhead de contexto y caché KV; se recomienda al menos 64 GB de VRAM para uso cómodo.
- GPU recomendadas para BF16: A100 80 GB, H100 80 GB, o múltiples GPU de 48 GB en tensor parallel.
- Cuantizaciones de menor precisión (referenciadas por mradermacher, i1 y estándar) permiten reducir el requisito; no se especifican los tamaños exactos en la información disponible.
- En GPU de consumo: BF16 no cabe en una RTX 4090 (24 GB); las cuantizaciones de 4-8 bits podrían caber en RTX 4090 o RTX 3090, pero no se confirman los tamaños.
- Opciones de despliegue: llama.cpp y Ollama para GGUF; vLLM y TGI si se dispone del modelo base en safetensors; transformers según library_name.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-Queen-27B-GGUF-BF16 | 27,3B | no disponible | Roleplay y escritura creativa | Apache 2.0 | GGUF BF16 en este repo; GGUF adicionales de mradermacher |
| aifeifei798/Qwen3.8-Queen-27B | 27,3B | no disponible | Modelo base del anterior | Apache 2.0 | Safetensors en Hugging Face |
| Modelos de la franja 27-30B en Caliper | no disponible | no disponible | Roleplay y creatividad | no disponible | no disponible |

No se dispone de datos suficientes para comparar con alternativas concretas de la misma categoría en parámetros, contexto o rendimiento estándar.

## Limitaciones y advertencias

- La información sobre arquitectura interna, contexto máximo, idiomas y datos de entrenamiento es escasa; no debe asumirse ningún dato no listado.
- La alineación relajada implica menor filtrado de contenido sensible; el modelo puede generar material explícito, violento o psicológicamente intenso, lo que exige moderación externa en producción.
- Riesgo de alucinación no cuantificado; los benchmarks disponibles miden calidad literaria, no veracidad factual.
- El rendimiento en tareas de razonamiento, código y matemáticas no está documentado.
- La licencia Apache 2.0 permite uso comercial, pero el contenido generado puede infringir normativas locales o políticas de plataforma; la responsabilidad recae en el desplegador.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria independiente.
- La fecha de creación indicada (2026-12-06) es futura respecto a la mayoría de referencias; conviene verificar la integridad de los metadatos.
- El pipeline image-text-to-text sugiere multimodalidad, pero no se documenta el soporte real de imágenes en esta conversión GGUF.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/MurakumoKyo/Qwen3.8-Queen-27B-GGUF-BF16
- Modelo base: https://huggingface.co/aifeifei798/Qwen3.8-Queen-27B
- GGUF de mradermacher (i1): https://huggingface.co/mradermacher/Qwen3.8-Queen-27B-i1-GGUF
- GGUF de mradermacher (estándar): https://huggingface.co/mradermacher/Qwen3.8-Queen-27B-GGUF
- Caliper Bench: https://caliperbench.com
- Página del modelo en Caliper: https://caliperbench.com/m/darkidol-qwen3.8-27b-v1.1-thinking/
