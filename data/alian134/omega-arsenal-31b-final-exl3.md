# Alian134/Omega-Arsenal-31B-Final-EXL3

## Resumen

Omega-Arsenal-31B-Final-EXL3 es una cuantización de precisión mixta en formato EXL3 (ExLlamaV3, con trellis QTIP) del fine-tune ReadyArt/Omega-Arsenal-31B-Final, publicada por el usuario Alian134. El objetivo declarado es permitir roleplay de contexto largo (40k-55k tokens), recuperación multi-salto y capacidades de visión en GPUs con 16 GB de VRAM, algo que el modelo base en BF16 no permite. La cuantización emplea una receta de 2,88 bits por peso de media, con la cabeza de salida a 8 bits, embeddings en BF16 sin pérdida y una torre de visión a 6,00 bpw.

El modelo base es un fine-tune de Gemma 4 de 31B (según la model card, arquitectura híbrida de atención 5:1 con 50 capas de ventana deslizante local y 10 capas de atención global), orientado a roleplay, ficción creativa y contenido sin alinear. Los pesos safetensors del repositorio suman 7.623.913.708 parámetros, cifra que no coincide con la denominación "31B" del nombre; el autor no aclara esta discrepancia en la información disponible.

La relevancia de esta ficha radica en que documenta una técnica de cuantización con bloqueo manual de capas de atención global, orientada a preservar la recuperación de contexto largo bajo compresión agresiva, y en que ofrece perfiles de despliegue medidos para GPUs de 16 GB. Es un artefacto de nicho (63 descargas, 0 likes) con licencia Apache 2.0 declarada, aunque el modelo base y los datos de entrenamiento originales no están documentados en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido (atención local de ventana deslizante + atención global), base Gemma 4 31B según model card |
| Parametros totales | 7.623.913.708 (safetensors); el nombre indica 31B, discrepancia no aclarada |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | Hasta 55k tokens en modo texto (perfil lean, 16 GB VRAM); hasta 34k con visión; contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | EXL3 2,88 bpw media; lm_head 8 bits; embeddings BF16 sin pérdida; torre de visión 6,00 bpw; capas globales entre 3,0 y 5,0 bpw |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (EXL3, librería exllamav3) |

## Arquitectura y entrenamiento

El modelo base es un fine-tune de Gemma 4 31B con arquitectura de atención híbrida 5:1: 50 capas de atención local con ventana deslizante limitada a 1.024 tokens y 10 capas de atención global (índices 5, 11, 17, 23, 29, 35, 41, 47, 53 y 59) que soportan todo el contexto de largo alcance. Incluye una torre de visión basada en SigLIP (Gemma4VisionModel). No se dispone de información sobre el número de tokens de entrenamiento del fine-tune original, la composición del dataset ni si se aplicaron RLHF o DPO.

La cuantización EXL3 emplea trellis QTIP con escalas de salida siempre activas y una receta de calibración de 360 filas × 8.192 tokens (2.949.120 tokens) mezclando roleplay multi-turno, ficción creativa, fichas de personaje, diálogo y lógica. La innovación técnica destacable es el bloqueo manual de las 10 capas de atención global: los tensores q_proj, k_proj y o_proj de esas capas se elevan a 3,0 bpw (capas 5 y 11), 3,5 bpw (17 y 23), 4,0 bpw (29 a 53) y 5,0/4,0 bpw (capa 59) para evitar la degradación de recuperación en contexto largo. La atribución de sensibilidad se basa en el trabajo de Dino0040 sobre Gemma 4 (min_k = 2.0, head_bits = 8).

## Capacidades

- Generación de texto y roleplay de contexto largo: perfiles verificados de hasta 55k tokens sin spillover en 16 GB de VRAM.
- Recuperación multi-salto: auditada con 7/7 aciertos en un contexto de 57.443 tokens (seguimiento de cadenas, rechazo de señuelos y aritmética).
- Visión: torre SigLIP cuantizada a 6,00 bpw, con similitud coseno de 0,996350 frente al BF16 original.
- Ficción creativa y diálogo multi-turno: el dataset de calibración está específicamente mezclado con estos dominios.
- Contenido sin alinear y NSFW: el modelo está etiquetado como "unaligned" y "not-for-all-audiences".
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado más allá de la auditoría multi-hop.
- Capacidades multilingües: no disponibles.
- Modo thinking: no disponible.

## Casos de uso

- Roleplay de contexto largo en GPU de consumo: con 40k-55k tokens de contexto en una RTX 4090 o similar de 16 GB, el modelo mantiene coherencia de personaje y memoria de eventos lejanos gracias al bloqueo de capas globales, sin necesidad de spillover a RAM del sistema.
- Auditoría de recuperación multi-salto: el perfil de 57.443 tokens con 7/7 aciertos lo hace adecuado para tareas de seguimiento de cadenas causales, detección de señuelos y aritmética sobre documentos extensos.
- Asistente de ficción interactiva: la calibración sobre ficción creativa y fichas de personaje reduce la deriva de estilo en sesiones largas, útil para escritura asistida de novelas por capítulos.
- Procesamiento de documentación extensa con imágenes: el modo visión a 34k tokens permite analizar manuales o informes con figuras manteniendo el hilo del documento completo.
- Despliegue en estaciones de trabajo modestas: con tabbyAPI y los perfiles de chunk_size y cache_mode documentados, se puede servir en un equipo Windows estándar reservando 800 MB-1,2 GB de VRAM para el escritorio.
- Evaluación de técnicas de cuantización: sirve como referencia práctica para estudiar el impacto del bloqueo manual de capas de atención global en la divergencia KL frente al BF16.
- Prototipado de personajes y narrativa ramificada: la ventana de 40k permite mantener árboles de decisión y estado del mundo sin truncar.

## Benchmarks y rendimiento

| Formato / cuantización | Bitrate efectivo | Pesos de texto en VRAM | KLD de 8 filas (65.528 tokens) | Encaje en 16 GB |
|---|---|---|---|---|
| Esta cuantización (EXL3 + bloqueo global) | 2,88 bpw | 12,8 GB | 0,365981 | Sí, 100 % en VRAM (40k-55k contexto) |
| i1-IQ4_XS GGUF (Imatrix) | 4,25 bpw | 15,6 GB | 0,423727 | No, requiere spillover a CPU |

| Bitrate de visión | Similitud coseno | RMSE | SQNR (dB) | Contexto con visión en 16 GB lean |
|---|---|---|---|---|
| VB4 (4,02 bpw) | 0,952367 | 0,438280 | 10,23 dB | 39.936 tokens |
| VB6 (6,00 bpw, seleccionado) | 0,996350 | 0,121885 | 21,34 dB | 34.816 tokens |
| VB8 (8,00 bpw) | 0,999677 | 0,037616 | 31,55 dB | 29.696 tokens |

Rendimiento medido en perfil lean (55k tokens, cache_mode 6,4): aproximadamente 420-465 tok/s de prefill, 16,5 tok/s de generación y 15,2-15,3 GB de VRAM dedicada en pico, sin spillover. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 12,8 GB de pesos de texto residentes en GPU; pico medido de 15,2-15,3 GB con 55k de contexto en perfil lean.
- GPU recomendadas: cualquier GPU con 16 GB (RTX 4080, RTX 4090, RTX 5070 Ti, A4000); en GPUs de 24 GB o más (RTX 4090 de 24 GB, A6000, A100, H100) sobra margen para contexto y visión simultáneos.
- Cabe en GPU de consumo: sí, en las de 16 GB con los perfiles documentados; en Windows estándar con aceleración hardware del navegador, el contexto seguro baja a 40k (texto) o 20k (visión).
- Opciones de despliegue: tabbyAPI con ExLlamaV3 es el soporte de referencia; llama.cpp, Ollama y vLLM no soportan EXL3 según la información disponible.
- Latencia y throughput: 420-465 tok/s de prefill y 16,5 tok/s de generación en el perfil lean de 55k tokens.
- Ajustes críticos: chunk_size 1536-2048 (valores menores fragmentan el allocator en WDDM), cache_mode 6,4 preferible a 4,4, y vision_offload en false (la torre de visión ocupa solo ~490 MB).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Omega-Arsenal-31B-Final-EXL3 (esta ficha) | 7,6B en safetensors (nombre 31B) | Hasta 55k en 16 GB | EXL3 2,88 bpw | Apache 2.0 | Hugging Face, 63 descargas |
| i1-IQ4_XS GGUF (mismo base) | Según base | Limitado por VRAM (no cabe en 16 GB) | GGUF 4,25 bpw | Según base | Hugging Face |
| ReadyArt/Omega-Arsenal-31B-Final (BF16) | Según base | Contexto nativo del base | safetensors BF16 | Según base | Hugging Face |
| Dino0040/gemma-4-31b-it-exl3-optimized | Gemma 4 31B | No disponible | EXL3 optimizado | Según base | Hugging Face |

No se dispone de datos de benchmarks comparativos con modelos de la misma categoría (roleplay sin alinear) en la información proporcionada.

## Limitaciones y advertencias

- Discrepancia de tamaño: los safetensors declaran 7.623.913.708 parámetros frente a la denominación "31B" del nombre y de la model card; conviene verificar la arquitectura real antes de planificar el despliegue.
- Contenido NSFW y "unaligned": el modelo está etiquetado como no apto para todas las audiencias y sin alineación de seguridad; no es adecuado para aplicaciones de cara al público sin filtros adicionales.
- Riesgo de alucinación: no se han publicado evaluaciones de veracidad; la calibración sobre ficción y roleplay puede favorecer respuestas creativas sobre factuales.
- Idiomas: no se documenta qué idiomas soporta; el uso en castellano no está verificado.
- Contexto: los 55k tokens solo se alcanzan en configuraciones lean de Windows sin aceleración hardware del navegador; en escritorios estándar el límite práctico es 40k (texto) o 20k (visión).
- Licencia: Apache 2.0 declarada en el repositorio, pero la licencia y las restricciones del modelo base y de los datos de entrenamiento originales no se detallan; conviene revisar la ficha de ReadyArt/Omega-Arsenal-31B-Final antes de uso comercial.
- Compatibilidad: EXL3 requiere ExLlamaV3/tabbyAPI; no hay soporte documentado en vLLM, llama.cpp u Ollama, lo que limita las opciones de producción.
- Madurez: 63 descargas y 0 likes; no hay evidencia de uso en producción ni informes independientes de calidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Alian134/Omega-Arsenal-31B-Final-EXL3
- Modelo base: https://huggingface.co/ReadyArt/Omega-Arsenal-31B-Final
- Motor de cuantización ExLlamaV3: https://github.com/turboderp-org/exllamav3
- Atribución de sensibilidad de referencia: https://huggingface.co/Dino0040/gemma-4-31b-it-exl3-optimized
