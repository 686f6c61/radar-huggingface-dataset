# KarLexAI/Qwen4-35B-A3B-GGUF

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje de tipo Mixture of Experts (MoE) desarrollado por el equipo Qwen (Alibaba). El checkpoint base combina 55.518.065.792 parámetros totales con aproximadamente 3.000 millones de parámetros activos por token, e incorpora además una tabla de embeddings n-gram de 20.000 millones de parámetros. Está diseñado para tareas de razonamiento, generación de código, matemáticas y conversación multimodal (texto e imagen), con un modo de razonamiento explícito controlable mediante etiquetas think.

La ficha que nos ocupa, KarLexAI/Qwen4-35B-A3B-GGUF, es una cuantización post-entrenamiento en formato GGUF publicada por KarLex AI. Su singularidad no reside en el modelo en sí, sino en la estrategia de cuantización: en los GGUF de baja precisión habituales de este modelo, más de la mitad del archivo corresponde a la tabla n-gram (`per_layer_token_embd`), almacenada a 4,5 bits. KarLex AI la guarda a 2,25 bits (tipo estándar `Q2_0`) y reinvierte el espacio ahorrado en los expertos, lo que produce archivos más pequeños con menor divergencia KL respecto al modelo BF16.

El resultado son cuatro variantes de 19,29 GB a 25,68 GB que caben en configuraciones de consumo y que, según el autor, superan a los archivos equivalentes de Unsloth en fidelidad (KLD entre un 24 % y un 45 % menor) ocupando menos disco. Es una release temprana: la validación se ha hecho por divergencia KL y los benchmarks (AIME 2025 y 2026) están pendientes de publicación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE) con tabla de embeddings n-gram; proyector visual para imagen-texto |
| Parametros totales | 55.518.065.792 (incluye tabla n-gram de ~20B) |
| Parametros activos | ~3B por token (denominación A3B) |
| Longitud de contexto | no disponible en la informacion proporcionada (el ejemplo de despliegue usa `-c 32768`) |
| Tipos de cuantizacion | IQ1_XS, IQ1_S, IQ2_S, IQ2_M (mezcla de tipos estándar GGUF; tabla n-gram en `Q2_0`) |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); proyector visual en GGUF BF16 (`mmproj-Qwen4-35B-A3B-BF16.gguf`) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 55.518 millones de parámetros totales y unos 3.000 millones activos por token, al que se añade una tabla de embeddings n-gram de 20.000 millones de parámetros (`per_layer_token_embd`). Esta tabla es la que domina el tamaño de los archivos de baja precisión: en los GGUF convencionales ocupa más de la mitad del archivo a 4,5 bits. El modelo soporta entrada de imagen y texto, con un proyector visual separado que en esta release es el de ggml-org, sin modificar.

Esta ficha concreta no es un modelo entrenado sino una cuantización post-entrenamiento realizada con llama.cpp, sin fine-tuning, a partir del GGUF BF16 de ggml-org y con su matriz de importancia. La arquitectura, el tokenizador y la plantilla de chat son idénticos al modelo base. La innovación está en el reparto de bits: la tabla n-gram se almacena en `Q2_0` (2,25 bits) y el espacio liberado se dedica a los expertos y a la atención, cuyo diseño por tensor sigue los archivos Dynamic de Unsloth (columnas "Experts as in" de la tabla de archivos). El sampler del modo de razonamiento de Qwen (temperatura 1.0, top-p 0.95, top-k 20) está embebido en el archivo y el esfuerzo de razonamiento por defecto es `high`, como en la plantilla original.

Una limitación técnica relevante: estos GGUF no contienen la capa de predicción multi-token (MTP), porque el GGUF BF16 de ggml-org tampoco la incluye. Por tanto, no es posible usar decodificación especulativa MTP con estos archivos.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla de chat compatible con llama.cpp (`--jinja`).
- Razonamiento explícito en modo thinking, con esfuerzo de razonamiento configurable (por defecto `high`).
- Razonamiento matemático y de competición (el autor anuncia benchmarks AIME 2025 y 2026 pendientes).
- Generación y comprensión de código.
- Comprensión de imágenes mediante el proyector visual (`--mmproj`), incluida la localización visual (bounding boxes y puntos) con `--image-min-tokens 1024`.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling / function calling: no confirmado explícitamente en la información proporcionada; la plantilla de chat de Qwen4 lo soporta en el modelo base, pero esta ficha no lo documenta.
- Compatibilidad con endpoints (tag `endpoints_compatible`).

## Casos de uso

- Razonamiento matemático en local: ejecutar problemas tipo AIME o demostraciones paso a paso con el modo thinking activado y esfuerzo `high`, aprovechando que el archivo IQ1_S de 20,37 GB cabe en una GPU de 24 GB junto con la caché KV.
- Asistente de código en estación de trabajo: usar `llama-server` con `--jinja` como backend compatible con OpenAI para autocompletado, refactorización y explicación de código en un IDE, con la ventaja de que los 3B parámetros activos mantienen una latencia baja frente a un modelo denso de 35B.
- Análisis de documentos e imágenes: pasar capturas, diagramas o páginas escaneadas junto con el prompt usando el proyector `mmproj` BF16, útil para extracción de datos estructurados o descripción de figuras técnicas.
- Grounding visual y anotación: con `--image-min-tokens 1024`, generar cajas o puntos sobre imágenes para tareas de inspección, etiquetado o automatización de UI.
- Despliegue en hardware de consumo: servir el modelo en una RTX 4090 o RTX 3090 (24 GB) con `-ngl 99`, manteniendo la tabla n-gram en RAM del sistema mediante memory-mapping, lo que reduce el coste de VRAM frente a un denso equivalente.
- Prototipado e investigación de cuantización: comparar la fidelidad de distintas mezclas de tipos GGUF (KLD frente a BF16) en un MoE grande, usando los cuatro archivos como escalera de precisión.
- Chat conversacional con contexto largo: `llama-server` con `-c 32768` para conversaciones multi-turno o resumen de documentos extensos, siempre que la caché KV quepa en la VRAM disponible.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, AIME). El autor indica explícitamente que los benchmarks de AIME 2025 y 2026 llegarán en una actualización posterior. Lo que sí se publica es la fidelidad de la cuantización medida por divergencia KL frente al modelo BF16, con el siguiente protocolo: `llama-perplexity --kl-divergence` (commit `59b716523`), wikitext-2 test, 64 fragmentos de 4.096 tokens, logits base del GGUF BF16 de ggml-org, una H100 por ejecución.

| Archivo KLX | Tamano | KLD vs BF16 | Mismo token top-1 | Pesos en GPU | Equivalente Unsloth | KLD Unsloth |
|---|---|---|---|---|---|---|
| KLX-IQ1_XS | 19,29 GB | 0,190 | 83,1 % | 13,25 GB | UD-IQ1_S (21,26 GB) | 0,275 |
| KLX-IQ1_S | 20,37 GB | 0,151 | 84,6 % | 14,32 GB | UD-IQ1_S (21,26 GB) | 0,275 |
| KLX-IQ2_S | 24,63 GB | 0,084 | 88,7 % | 18,59 GB | UD-IQ2_S (25,53 GB) | 0,118 |
| KLX-IQ2_M | 25,68 GB | 0,073 | 89,5 % | 19,64 GB | UD-IQ2_M (26,60 GB) | 0,096 |

No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- VRAM estimada (solo pesos en GPU con `-ngl 99`): 13,25 GB (IQ1_XS), 14,32 GB (IQ1_S), 18,59 GB (IQ2_S) y 19,64 GB (IQ2_M). Hay que sumar la caché KV, que depende del contexto configurado.
- La tabla n-gram se mantiene en RAM del sistema mediante memory-mapping, no en VRAM, tanto en estos archivos como en los de Unsloth. Esto implica reservar del orden de 6-7 GB de RAM del sistema para esa tabla, además del espacio de trabajo de llama.cpp.
- GPU recomendadas: H100 o A100 para las pruebas de referencia y para contexto largo; RTX 4090 o RTX 3090 (24 GB) para IQ1_XS e IQ1_S con contexto moderado; IQ2_S e IQ2_M requieren 24 GB con poco margen o GPUs de 32-48 GB (RTX 5090, A6000, L40S) para contextos amplios.
- Cabe en GPU de consumo: sí, las variantes IQ1 en 24 GB; las IQ2 en 24 GB solo con contexto reducido.
- Despliegue: llama.cpp con soporte Qwen4 (el autor usó el commit `59b716523` del 3 de diciembre de 2026); `llama-server` con `--jinja`; descarga vía `hf download`. No se documenta soporte en vLLM, TGI u Ollama en la información proporcionada.
- Latencia y throughput: no disponibles. Como referencia cualitativa, al ser un MoE con ~3B parámetros activos, el coste por token es sustancialmente menor que el de un denso de 35B, pero no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| KarLexAI/Qwen4-35B-A3B-GGUF (IQ2_M) | 55,5B totales / ~3B activos | no disponible | GGUF 2-bit mixto | Apache-2.0 | KLD 0,073; 25,68 GB |
| unsloth/Qwen4-35B-A3B-GGUF (UD-IQ2_M) | 55,5B totales / ~3B activos | no disponible | GGUF 2-bit mixto | Apache-2.0 | KLD 0,096; 26,60 GB |
| Qwen/Qwen4-35B-A3B (BF16) | 55,5B totales / ~3B activos | no disponible | safetensors/GGUF BF16 | Apache-2.0 | Referencia de fidelidad; KLD 0 por definición |
| ggml-org BF16 GGUF | 55,5B totales / ~3B activos | no disponible | GGUF BF16 | Apache-2.0 | Base de logits para el cálculo de KLD; sin capa MTP |

La comparación se limita a las variantes del mismo modelo base, que es lo que documenta la información disponible. No se aportan datos frente a otros modelos de la categoría (por ejemplo, MoE de tamaño similar de otros fabricantes).

## Limitaciones y advertencias

- Release temprana: los benchmarks de tareas (AIME 2025 y 2026) están anunciados pero no publicados; la única validación disponible es la divergencia KL sobre wikitext-2, que mide fidelidad de distribución, no calidad en tareas.
- Cuantización de 2 bits: los archivos IQ1 e IQ2 introducen degradación medible (KLD 0,073-0,190; coincidencia top-1 del 83-89 %). Para producción sensible a la precisión conviene usar IQ2_S o IQ2_M, o directamente el modelo en BF16.
- Sin capa MTP: estos GGUF no incluyen la predicción multi-token, por lo que no se puede usar decodificación especulativa MTP con ellos.
- El proyector visual es el de ggml-org sin modificar; no se documentan evaluaciones de calidad multimodal para esta cuantización.
- Idiomas soportados no documentados en esta ficha; conviene validar el comportamiento en castellano antes de desplegar.
- Riesgo de alucinación y sesgos: no se aportan evaluaciones específicas en la información disponible; son riesgos inherentes al modelo base y no se mitigan con la cuantización.
- Licencia Apache-2.0: permite uso comercial, pero debe conservarse el archivo NOTICE del repositorio. KarLex AI no está afiliado a Qwen, Unsloth ni ggml-org.
- Requiere una build de llama.cpp con soporte Qwen4; versiones anteriores no cargarán el archivo.
- La memoria del sistema debe dimensionarse para la tabla n-gram mapeada, que no se descarga a VRAM.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/KarLexAI/Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF BF16 de referencia: https://huggingface.co/ggml-org (GGUF BF16 de Qwen4-35B-A3B, citado en la model card)
- Cuantizaciones de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Archivo NOTICE: https://huggingface.co/KarLexAI/Qwen4-35B-A3B-GGUF/blob/main/NOTICE
- Proyector visual: https://huggingface.co/KarLexAI/Qwen4-35B-A3B-GGUF/blob/main/mmproj-Qwen4-35B-A3B-BF16.gguf
- Sitio del autor: https://karlex.ai
