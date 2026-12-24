# duckpage/nemochonk-nano-95b-a7b-preview-malleus

## Resumen

NemoChonk-Nano-95B-A7B-Preview en formato Malleus es una conversión del modelo multimodal de Mistral AI (Mistral 5 Nano), realizada por el usuario duckpage para su motor de inferencia Malleus, orientado a APUs AMD RDNA 3.5 (gfx1150 / gfx1151) y gfx90c. El modelo original es un transformer híbrido de 95,2 B de parámetros totales con arquitectura MoE de mezcla dispersa que activa aproximadamente 6,7 B por token, y una ventana de contexto nativa de 1 048 576 posiciones. Su relevancia radica en que permite ejecutar un modelo de casi 100 B con capacidades de visión y contexto de un millón de tokens en una APU AMD de memoria unificada, algo fuera del alcance de las cuantizaciones convencionales.

La conversión no modifica la licencia del modelo base y se distribuye como dos ficheros cuantizados en 4 y 3 bits (MXFP4 nativo para los expertos enrutados, MLS4/MLS8 para las capas densas, y una variante "banded" MLSB3 con los expertos más usados en MXFP4). El repositorio ocupa 110,3 GB y no registra descargas ni "likes" a fecha de creación (18 de diciembre de 2026), lo que indica que es una publicación muy reciente y experimental.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: 40 bloques, Gated DeltaProduct (3 pasos por token) o sparse MQA (8 capas), cada uno con MoE latente o FFN denso; 3 streams residuales anchos |
| Parámetros totales | 95,2 B |
| Parámetros activos | ~6,7 B por token |
| Longitud de contexto | 1 048 576 posiciones (nativa) |
| Tipos de cuantización | MXFP4 (expertos enrutados), MLS4/MLS8 (capas densas y cabeza), MLSB3 banded (variante gfx90c) |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license |
| Formato de pesos | `.malleus` (formato propietario del motor Malleus); repo de 110,3 GB |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura híbrida de estado recurrente y atención: de los 40 bloques, 8 usan MQA dispersa con 16 cabezas Q, 1 cabeza KV de 256 dimensiones, sin codificación posicional, un indexador de 4 × 128 y un top-2048 de claves; el resto utiliza Gated DeltaProduct con 3 pasos por token. Cada bloque incluye una FFN densa o una MoE latente con 512 expertos, top-10, dimensión latente 768, oculto de experto 4096 y 1 experto compartido. El vocabulario es de 262 144 tokens (Tekken v15) y la dimensión oculta es de 3072. El modelo incluye una torre de visión de 30 capas y una cabeza MTP de una sola capa.

La conversión a Malleus mantiene los expertos enrutados en MXFP4 nativo (sin recuantizar), cuantiza 328 capas lineales densas en MLS4 calibradas con GPTQ y añade una copia MLS8 que lee el prompt. La variante banded (MLSB3) mantiene los 128 expertos más usados de cada capa en MXFP4 y cuantiza los otros 384 a 3 bits (escala fp16 cada 128, sobre entradas rotadas por Hadamard), con calibración GPTQ por experto, logrando 3,41 bits por peso de experto y 9,5 GB menos que la variante MLS4. La conversión tiene verificación bit-exacta de la cabeza MTP frente al paso serial.

## Capacidades

- Generación de texto multimodal con entrada de imagen (`image_url`) a través de API compatible con OpenAI.
- Razonamiento siempre activo: el modelo razona en todos los casos; `reasoning_effort` acepta `low`, `high` (por defecto) o `max`, y `enable_thinking: false` no lo desactiva.
- Capacidades de agente, tareas multi-paso y razonamiento de alto esfuerzo (evaluado en el bench `famulus-reminders`).
- Visión: lectura de texto impreso, reconocimiento de formas, colores y orden en imágenes; torre de visión de 30 capas ejecutada en GPU (1,6 s para una imagen de 900×600).
- Recuperación de información en contexto largo ("needle in a haystack") a 9K, 35K y 135K tokens: 3/3 de acierto en pruebas neutrales.
- Decodificación especulativa mediante la cabeza MTP incluida (verificada bit-exacta).
- Soporte de etiquetas think (el modelo razona internamente antes de responder).

## Casos de uso

- Atención al cliente automatizada con contexto de un millón de tokens: permite mantener conversaciones e historiales extensos sin recortes, con el razonamiento siempre activo para respuestas consistentes.
- Análisis de documentos técnicos extensos con imágenes: la combinación de visión (lectura de texto impreso, formas y colores) y contexto de 1M tokens permite procesar informes, planos o capturas junto a texto largo.
- Agentes autónomos de larga duración en entornos locales con APU AMD: el bench `famulus-reminders` (98,6) iguala al modelo servido en OpenRouter, lo que lo hace viable en estaciones de trabajo con Radeon 890M y 96 GB de memoria.
- Procesamiento de código y matemáticas (no hay benchmark publicado; el tamaño activo de 6,7 B lo hace adecuado para tareas de razonamiento paso a paso).
- Aplicaciones de búsqueda semántica sobre corpus extensos: el contexto de 1M posiciones y la recuperación verificada hasta 135K tokens permiten consultar documentos completos.
- Despliegue en servidores compatibles con OpenAI API: al exponer el endpoint estándar, se integra directamente en middleware, SDK de terceros y frameworks de orquestación de agentes.
- Inferencia privada en hardware de consumo/APU sin GPU dedicada: la variante banded (`mlsb3-mls8`) está pensada para gfx90c con 61 GB de memoria, donde la MLS4 no cabe con contexto largo.

## Benchmarks y rendimiento

Datos medidos sobre `mls4-mls8` en gfx1150 (Radeon 890M, 96 GB) con Malleus v0.3.3:

| Profundidad | Prefill (tok/s) | Decode (tok/s) |
|---|---|---|
| 8K | 330 | 16,4 |
| 32K | 270 | 16,1 |
| 128K | 178 | 13,7 |

| Prueba | Resultado |
|---|---|
| Agent task (`famulus-reminders`, reasoning `high`) | 98,6 (mismo caso fallido que la versión en OpenRouter) |
| Recall at depth (`needle.py --neutral`) | 3/3 a 9K, 35K y 135K tokens |
| Visión vs referencia torch f32 | error relativo 6,0 %, coseno medio 0,998 (referencia bf16: 11,2 %, 0,995) |
| Memoria en device a 409 600 tokens | 59,7 GiB |
| Token-level (20 prompts) | top-1 última posición 20/20; argmax todas las posiciones 89,07 % prompt / 81,24 % decode |

Sobre `mlsb3-mls8` en gfx1150: agent task 98,6 (mismo resultado), top-1 20/20 en ambos caminos, all-position argmax 612/741 (prompt) y 613/741 (decode), peor KL 0,017 y 0,023. Velocidad con `--chunk 8192` (build #382): prefill 265 tok/s a 8K y 188 a 128K, decode 17,1 y 16,1 tok/s.

No se han publicado resultados de benchmarks de referencia tipo MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- GPU recomendadas: APUs AMD RDNA 3.5 (gfx1150, gfx1151) y gfx90c. `mls4-mls8` requiere Malleus ≥ v0.3.3; `mlsb3-mls8` requiere un build con soporte banded (#382), aún sin release (v0.3.4 o anteriores no lo cargan).
- VRAM/memoria unificada: ~59,7 GiB en uso vivo del dispositivo a 409 600 tokens de contexto para `mls4-mls8`. En gfx90c (~61 GB de memoria) ~57 GB de pesos no dejan margen para contexto largo: para ese hardware está pensado `mlsb3-mls8` (9,5 GB menor).
- Cabe en APU de consumo con memoria unificada grande (Radeon 890M con 96 GB (verificado); gfx1151 no medido). No cabe en GPU de consumo (RTX 4090, 24 GB) en este formato.
- Opciones de despliegue: Malleus (motor propio del conversor), con API compatible con OpenAI; no hay soporte de vLLM, llama.cpp ni Ollama en la información disponible.
- Throughput y latencia: ver tabla de benchmarks (prefill 330 tok/s a 8K, decode 16,4 tok/s en gfx1150).
- Parámetros de muestreo recomendados por Mistral: `temperature 1.0`, `top_p 1.0`, `min_p 0.005`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview (Malleus MLS4, este) | 95,2 B totales / ~6,7 B activos | 1 048 576 | Agent task 98,6 en gfx1150; decode ~16 tok/s | Mistral 5 Ecosystem Open-Weight | HF, formato `.malleus` (AMD) |
| NemoChonk-Nano-95B-A7B-Preview (servido por Mistral en OpenRouter) | 95,2 B / ~6,7 B activos | 1 048 576 | Agent task 98,6 (mismo resultado) | Mistral 5 Ecosystem Open-Weight | API OpenRouter |
| NemoChonk-Nano-95B-A7B-Preview (pesos originales MXFP4/FP8) | 95,2 B / ~6,7 B activos | 1 048 576 | Referencia base de la conversión | Mistral 5 Ecosystem Open-Weight | HF/API |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

No se proporcionan datos de otros modelos comparables en la información disponible.

## Limitaciones y advertencias

- Sesgos: no disponible (no se documentan sesgos conocidos en la información proporcionada).
- Riesgo de alucinación: inherente a modelos de lenguaje sin verificación factual; no hay datos específicos para este modelo.
- Idiomas: no disponible; la model card no lista idiomas soportados más allá del tokenizador Tekken v15.
- Limitación de hardware crítica: gfx1150/gfx1151 soportan `mls4-mls8`; gfx90c requiere la variante banded con un build de Malleus aún no liberado. gfx1151 no ha sido medido.
- Licencia: Mistral 5 Ecosystem Open-Weight License; debe conservarse la licencia y la atribución en toda copia. La model card advierte de restricciones al servir el modelo a terceros como servicio (texto truncado en la información disponible), por lo que conviene consultar el archivo LICENSE.md antes de uso comercial como servicio.
- El modelo siempre razona: no se puede desactivar el razonamiento, lo que implica consumo de tokens adicionales en cada inferencia.
- Variante banded: el band MLS2 se descartó por degradar la peor KL de 0,017 a 0,077; la variante MLSB3 en gfx1150 tiene peor prefill (265 vs 409 tok/s a 8K) que MLS4.
- Conversión experimental con 0 descargas y 0 likes; el autor indica que el build #382 no está en ningún release todavía.

## Enlaces

- Hugging Face: https://huggingface.co/duckpage/nemochonk-nano-95b-a7b-preview-malleus
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Motor Malleus: https://github.com/duckpage/malleus
- Release v0.3.3: https://github.com/duckpage/malleus/releases/tag/v0.3.3
- Issue #382 (soporte banded NemoChonk): https://github.com/duckpage/malleus/issues/382
- Licencia: LICENSE.md en el repositorio de Hugging Face
