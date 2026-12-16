# FJ-Martinez/Qwen4-35B-A3B-VortiaxFlow-GGUF

## Resumen

Qwen4-35B-A3B-VortiaxFlow-GGUF es una redistribución del modelo Qwen4-35B-A3B de Qwen, cuantizado en formato GGUF con la variante UD-IQ2_XXS de Unsloth y adaptado por FJ-Martinez para su uso con Vortiax Flow, un fork de llama.cpp que implementa streaming de expertos MoE desde el SSD. El objetivo es ejecutar un modelo de arquitectura MoE de aproximadamente 35B de parámetros totales y unos 3B activos en un iPhone con 12 GB de memoria unificada, algo que no cabría de otro modo en la memoria que iOS concede a una aplicación.

El modelo base emplea 40 capas (30 Gated DeltaNet y 10 de atención dispersa QSA), 256 expertos con 8 activos más uno compartido, y multiplicadores de hiper-conexión ×4. Esta versión añade una tabla de embeddings n-gram de unos 20B de parámetros (11,5 GB) que se lee del SSD, y una capa de predicción multi-token (MTP) de unos 2B afinada específicamente para esta cuantización, lo que permite decodificación especulativa con ganancias de velocidad de aproximadamente el 50 % sobre la generación sin MTP.

La relevancia actual reside en que demuestra inferencia totalmente offline de un modelo de 35B en hardware móvil, con velocidades medidas de hasta ~47 tokens/s con MTP y prefill de ~865 tokens/s en un iPhone 18 Pro Max, estableciendo un precedente para despliegue on-device de modelos MoE mediante streaming de pesos desde almacenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: 40 capas (30 Gated DeltaNet, 10 atención dispersa QSA), MoE con 256 expertos, 8 activos + 1 compartido, hiper-conexiones ×4, tabla n-gram |
| Parametros totales | ~35B (base MoE) + tabla n-gram de ~20B + capa MTP de ~2B; 56.807.870.920 parámetros en metadatos del Hub |
| Parametros activos | ~3B (del MoE base) |
| Longitud de contexto | No disponible (no especificada en la información proporcionada) |
| Tipos de cuantizacion | Unsloth Dynamic UD-IQ2_XXS (solo la capa MTP se modifica respecto al original) |
| Idiomas soportados | No disponible oficialmente; el ajuste de MTP se evaluó en español, inglés y código |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (2 archivos: 12,17 GB + 11,52 GB) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B combina capas Gated DeltaNet (un mecanismo de atención lineal recurrente) con 10 capas de atención dispersa QSA, dentro de un diseño MoE con 256 expertos por capa, de los que 8 se activan más un experto compartido. Los pesos provienen de la cuantización UD-IQ2_XXS de Unsloth, sin re-cuantificación adicional por parte del autor de esta ficha: solo se reordenan los tensores, se añade una copia podada de la cabeza de salida, una tabla de embeddings n-gram de 11,5 GB y cinco pequeños predictores aprendidos.

La capa MTP (multi-token prediction) fue afinada por FJ-Martinez sobre los valores cuantizados, entrenando 52M de parámetros (todo excepto sus expertos y su indexador de atención) con ~9.800 conversaciones en español e inglés, parte de las cuales usan preguntas de OpenAssistant/oasst2 (Apache 2.0) y respuestas generadas por el propio modelo cuantizado. El resto de las 40 capas permanece intacta. Esta capa MTP permite decodificación especulativa (borrador de 2 tokens por paso y verificación posterior), lo que incrementa la velocidad de generación sin alterar la calidad de las respuestas.

## Capacidades

- Generación de texto conversacional y de código (se demuestra generando un juego de Tetris en HTML).
- Razonamiento de múltiples pasos y conversaciones multi-turno (se midió una conversación de 3 mensajes).
- Decodificación especulativa mediante capa MTP integrada, con ganancia de velocidad medible.
- Soporte multilingüe: el ajuste MTP se evaluó en español e inglés; en otros idiomas las respuestas son equivalentes (cada borrador se verifica) pero la ganancia de velocidad no está medida.
- Inferencia totalmente offline en dispositivo (iOS/iPhone) mediante streaming de expertos desde SSD.
- Compatible con endpoints (tag `endpoints_compatible`).
- Capacidades de visión, audio o tool calling: no disponibles en la información proporcionada.

## Casos de uso

- Asistente conversacional offline en iPhone: el modelo gestiona conversaciones multi-turno con prefill rápido (~865 tok/s en prompts de 2.814 tokens) y generación de ~43-47 tok/s con MTP, sin conexión a red ni servidores externos.
- Generación de código en dispositivo: con 49,9 tok/s en generación de código (medido escribiendo un Tetris en HTML), es viable para autocompletado y generación de fragmentos de código en editores móviles.
- Privacidad y cumplimiento normativo: al ejecutarse íntegramente en el dispositivo sin salida de datos, encaja en escenarios con requisitos de soberanía de datos (sanidad, legal, sector público) donde no se permite enviar prompts a la nube.
- Prototipado de agentes móviles: la capa MTP y la arquitectura MoE permiten iteraciones rápidas de razonamiento multi-paso en el propio teléfono, útil para demos y validación de flujos agénticos antes de pasar a producción.
- Evaluación de técnicas de streaming de pesos: investigadores pueden reproducir y comparar el rendimiento de Vortiax Flow frente a llama.cpp estándar con el mismo checkpoint UD-IQ2_XXS, usando los datos de velocidad publicados como referencia.
- Despliegue en entornos con memoria limitada: la combinación de residente en GPU (~1,6 GB) más caché de expertos (~4,4 GB) y lectura bajo demanda del SSD permite servir un modelo de 35B en hardware con 12 GB de memoria unificada.
- Educación y formación técnica: sirve como caso de estudio reproducible de cuantización dinámica, decodificación especulativa y arquitecturas híbridas SSM/atención dispersa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Los únicos datos de rendimiento son mediciones de velocidad en iPhone 18 Pro Max (12 GB, A20 Pro), realizadas el 2026-12-13 con decodificación greedy:

| Escenario | Prefill | TTFT | Generación |
|---|---|---|---|
| Prompt de 48 tokens (sin MTP) | 81 tok/s | 0,59 s | 31,0 tok/s |
| Prompt de 749 tokens (sin MTP) | 437 tok/s | 1,71 s | 31,2 tok/s |
| Prompt de 2.357 tokens (sin MTP) | 801 tok/s | 2,94 s | 30,9 tok/s |
| Prompt de 2.814 tokens (con MTP, capa de Qwen) | ~865 tok/s | — | 37-39 tok/s |
| Pregunta única (con MTP propio, media de 4 semillas) | — | 0,43 s (prompt de 47 tokens) | 46,6 tok/s |
| Conversación de 3 mensajes (con MTP propio) | — | — | 43,5 tok/s |
| Generación de código (con MTP propio) | — | — | 49,9 tok/s |

Comparación con cuantización de 4 bits (UD-Q4_K_XL, 24,9 GB) en el mismo teléfono: 17,3 tok/s sin MTP y 15,7 tok/s con MTP, frente a 30,9 y 39,8 tok/s de UD-IQ2_XXS, debido a que la variante de 4 bits solo admite 51 expertos por capa en caché y lee ~155 MiB por token frente a ~22 MiB.

## Requisitos de hardware

- VRAM/memoria: ~1,6 GB de pesos residentes en GPU más ~4,4 GB de caché de expertos (131 de 256 expertos por capa) en memoria compartida con GPU en iPhone 18 Pro Max; el resto (tabla n-gram y expertos no cacheados) se lee del SSD bajo demanda.
- GPU recomendadas: el caso de uso principal es iPhone 18 Pro Max (A20 Pro, 12 GB). Para escritorio no se proporcionan datos específicos.
- Cabe en GPU de consumo: sí, en el escenario móvil descrito; no se detallan requisitos para RTX 4090 u otras GPU de escritorio en la información disponible.
- Opciones de despliegue: Vortiax Flow (fork de llama.cpp con streaming de expertos desde SSD, https://github.com/FJ-Martinez/vortiax-flow). Compatible con endpoints. Otras opciones (vLLM, Ollama, TGI) no están documentadas en la información proporcionada.
- Latencia y throughput: TTFT de 0,43 s con prompt de 47 tokens y MTP; prefill de hasta ~865 tok/s; generación de 31 tok/s sin MTP y 43-50 tok/s con MTP según escenario. La generación tras prompts largos (2.814 tokens) baja a 37-39 tok/s.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-VortiaxFlow-GGUF (esta ficha) | ~35B totales / ~3B activos + 20B n-gram + 2B MTP | No disponible | 43-50 tok/s con MTP en iPhone 18 Pro Max | Apache 2.0 | Hugging Face (GGUF, 2 archivos) |
| Qwen4-35B-A3B (base) | ~35B / ~3B activos | No disponible | No disponible en la información | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-GGUF (Unsloth UD-IQ2_XXS) | ~35B / ~3B activos | No disponible | 30,9 tok/s sin MTP en iPhone 18 Pro Max | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-GGUF UD-Q4_K_XL (Unsloth) | ~35B / ~3B activos | No disponible | 17,3 tok/s sin MTP en iPhone 18 Pro Max | Apache 2.0 | Hugging Face |

No se dispone de comparativas con modelos de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al derivar de Qwen4-35B-A3B, hereda los sesgos del modelo base y del dataset de ajuste MTP (español e inglés principalmente).
- Riesgo de alucinación: no evaluado en la información proporcionada; el ajuste MTP no altera la calidad de las respuestas (cada borrador se verifica), pero no hay métricas de factualidad.
- Limitaciones de contexto o idioma: la longitud de contexto no está especificada; la ganancia de velocidad del MTP solo se midió en español, inglés y código, no en otros idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero debe verificarse el cumplimiento de las licencias de los datasets usados en el ajuste MTP (OpenAssistant/oasst2 es Apache 2.0).
- Caveats para producción: la inferencia depende de Vortiax Flow (fork de llama.cpp), no del llama.cpp estándar; los kernels GPU de este teléfono redondean de forma distinta y el texto puede diferir de la ruta de streaming simple; el rendimiento con prompts largos (2.814 tokens) baja a 37-39 tok/s con la capa MTP de Qwen, y la capa MTP propia no se ha medido en ese escenario; el modelo requiere almacenamiento SSD con ~24 GB libres para los dos archivos GGUF.
- La tabla n-gram de 20B parámetros y la capa MTP de 2B no están incluidas en el recuento de parámetros activos del MoE base; el consumo real de memoria y almacenamiento debe considerarse en conjunto.

## Enlaces

- Hugging Face: https://huggingface.co/FJ-Martinez/Qwen4-35B-A3B-VortiaxFlow-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantización Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Motor Vortiax Flow (fork de llama.cpp): https://github.com/FJ-Martinez/vortiax-flow
- Dataset OpenAssistant/oasst2: https://huggingface.co/datasets/OpenAssistant/oasst2
