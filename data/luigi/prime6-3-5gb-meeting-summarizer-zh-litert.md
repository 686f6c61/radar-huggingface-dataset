# Luigi/Prime6-3.5GB-meeting-summarizer-zh-LiteRT

## Resumen

Prime6-3.5GB es un modelo especializado en resumen de reuniones en chino tradicional (zh-TW) que funciona en dispositivo, distribuido en formato LiteRT/TFLite por el autor Luigi. Deriva de nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16, a su vez derivado de Google Gemma 4 E4B Mobile, y está optimizado para leer transcripciones largas con marcas de tiempo (hasta 32k tokens) en una sola pasada y producir actas de reunión concisas, estructuradas en 3-6 secciones temáticas con un límite de 2.000 caracteres.

El modelo destaca por su enfoque extremadamente específico de despliegue: un grafo principal de 2,66 GB (`prime6_3p5gb_main.tflite`) con arquitectura de caché dividida (`D2_S12`: 12 capas `down_proj` en INT8 y 30 capas GPTQ en INT4, caché KV INT8 por token), vocabulario reducido a 31.735 tokens y atención con ventana deslizante de 512 tokens en búfer circular. En un Galaxy Note 10+ alcanza 19,3 tok/s de prefill y 1,83 tok/s de decode con 32k de contexto, con un pico de memoria de 3,32-3,33 GB.

Es relevante como ejemplo de ingeniería de cuantización agresiva para inferencia 100 % local en móvil, con métricas de calidad publicadas (contradicciones por cada mil caracteres, tasa de afirmaciones sin fundamento, cobertura informativa). No obstante, el autor marca el modelo como **retirado**: ha sido sustituido por Prime6 v2 en la aplicación Prime Minutes desde la versión 0.59.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con caché dividida (Split-Cache) `D2_S12`: 12 capas `down_proj` INT8 + 30 capas GPTQ INT4, atención con ventana deslizante (SWA) de 512 tokens en búfer circular |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | 32.768 tokens (32k) |
| Tipos de cuantización | INT8 (12 capas `down_proj`), GPTQ INT4 (30 capas), caché KV INT8 por token y por cabeza de atención, escalas FP32 |
| Idiomas soportados | Chino tradicional (zh-TW) y inglés (en) |
| Licencia | OpenMDW-1.1 (etiqueta `license: other` con `license_name: openmdw-1.1`); el modelo base upstream Google Gemma 4 E4B usa Apache-2.0 |
| Formato de pesos | TFLite/LiteRT (`.tflite`) con grafo principal, embedders, grafo auxiliar de RoPE y máscaras, tokenizer SentencePiece e `.ids` de vocabulario reducido (31.735 tokens) |

Otros datos técnicos: tamaño del grafo principal 2,66 GB; tamaño total del repositorio 4,5 GB; versión del checkpoint `ltD2S12K8ML07Gm6NL`; salida sin listas con viñetas, con control de longitud mínima (`ML07G`) y fusión de secciones (`merge6`).

## Arquitectura y entrenamiento

La arquitectura es un transformer de atención con caché dividida (split-cache) y ventana deslizante de atención de 512 tokens implementada con búfer circular, lo que permite procesar 32k tokens con huella de memoria contenida. La cuantización combina capas `down_proj` en INT8 con el resto de capas en GPTQ INT4, y el acto de inferencia usa cuantización INT8 por token y por cabeza de atención para la caché KV, con escalas FP32. El runtime exige enlazar 104 tensores de entrada por nombre y aplicar `scatter` sobre el vocabulario reducido de 31.735 tokens; el hard cap de logits (`30 · tanh(x / 30)`) debe aplicarse en el lado de la aplicación, no en el motor.

El modelo se presenta como un fine-tune del modelo NVIDIA Nemotron 3.5 Bolt E4B (BF16), derivado de Google Gemma 4 E4B Mobile, con prompts dedicados de resumen y de generación de títulos (`prompts/summary_prompt.txt` y `prompts/title_prompt.txt`) y un perfil de muestreo con reglas de longitud mínima, guardas de sección y configuración de fusión de párrafos. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se usó RLHF o DPO.

## Capacidades

- Resumen de reuniones en chino tradicional (zh-TW) en una sola pasada sobre transcripciones de hasta 32k tokens.
- Procesamiento de transcripciones con formato de turnos y marcas de tiempo (`[m:ss] S1: contenido`).
- Generación de actas estructuradas en 3-6 secciones temáticas con un límite de 2.000 caracteres por resumen.
- Generación de títulos a partir de un esquema de secciones.
- Control de longitud de salida mediante reglas de mínimo y fusión de párrafos.
- Salida sin listas con viñetas por diseño.
- Concurrente con inglés técnico ocasional (términos de ingeniería y etiquetas de arquitectura).
- Sin soporte documentado de tool calling, función de llamada, uso de agentes, visión o audio.

## Casos de uso

- Actas automáticas en aplicaciones móviles de notas de reunión: el modelo procesa la transcripción íntegra de una reunión de hasta 32k tokens y devuelve un resumen con 3-6 secciones en una sola pasada, sin subdividir el contexto, lo que evita la pérdida de dependencias entre tramos y mantiene la coherencia semántica.
- Aplicaciones de dictado en trabajo en oficina en Taiwán: el formato de entrada `[m:ss] S1: contenido` coincide con las transcripciones producidas por motores de ASR con diarización, y el modelo produce un acta limpia orientada a envío directo.
- Integración en apps Android existentes: el formato `.tflite` y el motor `libmfa.so` para arm64 permiten desplegar el modelo en el mismo APK sin dependencias de servidor ni conexión de red.
- Flujos con requisitos de privacidad: inferencia 100 % local en un Galaxy Note 10+ con pico de memoria de 3,32-3,33 GB y contexto de 32k, sin envío de datos a ningún servicio externo.
- Cumplimiento de longitud de salida en aplicaciones con límites de exposición: la verificación de longitud del conjunto de 54 muestras obtuvo un 96,3 % de cumplimiento (52/54) del límite de 2.000 caracteres por resumen.
- Evaluación comparativa de modelos de resumen en móvil: el modelo conserva datos de calidad publicados (contradicción por cada mil caracteres de 4,63 / 2,89 / 3,16; tasa de afirmaciones sin fundamento de 0 / 0,34 / 0,25 %) y sirve como referencia histórica frente a Prime6 v2 y modelos anteriores.
- Resúmenes de entrevistas y reuniones en chino tradicional con salida orientada a títulos y secciones temáticas, usando el prompt de títulos sobre el esquema intermedio generado.
- Documentación de acompañamiento en proceso de migración: mantiene la referencia de compatibilidad para apps que todavía usan la API anterior mientras migran a Prime6 v2.

## Benchmarks y rendimiento

Evaluación de calidad sobre el conjunto de pruebas de 54 muestras (juez: Gemini Hydrogen):

| Métrica | Prime6-3.5GB | Prime4 (referencia) |
|---|---|---|
| Contradicciones por cada mil caracteres (`ali20` / `msdev` / `q12`) | 4,63 / 2,89 / 3,16 | 6,35 / 4,69 / 3,59 (−26 %, P = 1.000) |
| Media unificada Radar 2 (contradicciones/k caracteres, tasa de contradicción/unidad) | 2,23 / 7,64 % | 2,90 / 9,04 % |
| Afirmaciones sin fundamento (`ali20` / `msdev` / `q12`, media) | 0 / 0,34 / 0,25 % (0,14 %) | 0,12 % |
| Cumplimiento de longitud (≤ 2.000 caracteres) | 96,3 % (52/54) | no disponible |
| Tasa de finalización completa | 54/54 | no disponible |
| Cobertura informativa (d3 MCQ, media de tres conjuntos) | 0,698 (0,677 / 0,682 / 0,735) | 0,694 |

Velocidad y memoria en Galaxy Note 10+ (SM-N9750, Snapdragon 855, 4 hilos):

| Métrica | 4k de contexto | 32k de contexto |
|---|---|---|
| Prefill | 39,1 tok/s | 19,3 tok/s |
| Decode | 4,67 tok/s | 1,83 tok/s |
| Pico de memoria (`VmHWM`) | 3,32-3,33 GB | 3,32-3,33 GB |

Referencia histórica en Galaxy A53: 29,4 / 3,61 tok/s (4k) y 14,8 / 1,69 tok/s (32k), con `VmHWM` de 3,39 GB y 3,41 GB. Una versión anterior de 2026-12-01 obtuvo 0,692 de cobertura d3 (0,674 / 0,678 / 0,723).

## Requisitos de hardware

- VRAM/memoria: pico de proceso de 3,32-3,33 GB en Galaxy Note 10+ con 16k o 32k de contexto; el grafo principal ocupa 2,66 GB en disco; el tamaño total del repositorio es de 4,5 GB.
- GPU recomendadas: no se especifican; el despliegue objetivo es por CPU en arm64 Android.
- Compatibilidad con GPU de consumo: no se documenta soporte para RTX 4090 ni otras GPU de escritorio.
- Opciones de despliegue: exclusivamente runtime personalizado `mfa_host` / `libmfa.so` (arm64 Android) de Luigi/Prime6-mfa-engine; **no funciona con el runtime oficial LiteRT-LM ni como paquete `.litertlm`**.
- Contrato de runtime: enlazar 104 tensores por nombre; caché K `(1, 2, C, 256)` INT8; caché V `(1, 2, 256, C)` INT8; escalas `(1, 2, C)` FP32; cuantización de caché KV INT8 por token y por cabeza; `C = 32768`; SWA de 512; `scatter` sobre el vocabulario `.ids`; logit softcap (`30 · tanh(x / 30)`) en el lado de la aplicación.
- Latencia y rendimiento: 19,3 tok/s de prefill y 1,83 tok/s de decode con 32k en Snapdragon 855; 39,1 y 4,67 tok/s con 4k.
- Restricción de memoria: los modelos de la familia Prime6 v2 requieren 2,11 GiB en Note 10+, frente a los 3,32-3,33 GB de esta versión, lo que es motivo principal de su sustitución.

## Comparativa con modelos similares

| Modelo | Enfoque / arquitectura | Tamaño del grafo principal | Pico de memoria en Note 10+ | Contradicción media (por k / %) | Afirmaciones sin fundamento | Cobertura d3 | Estado |
|---|---|---|---|---|---|---|---|
| Prime6-3.5GB (este modelo) | 32k en una pasada, 3-6 secciones | 2,66 GB | 3,32-3,33 GB | 2,23 / 7,64 % | 0,14 % | 0,698 | Retirado |
| Prime6 v2 | 32k en una pasada, ~3,0 bpw | 1,90 GB | 2,11 GiB | 2,05 / 8,12 % | 0,32 % | 0,6620 | Reemplazo actual |
| Prime6-2GB v1 | 32k en una pasada, ≤ 2,5 bpw | 1,65 GB | 1,98 GB | 4,44 / 14,37 % | 0,56 % | 0,6145 | Retirado |
| Prime4 | 4k con ventanas y agente de notas | 2,26 GB | 2,65 GB (Reno7) | 2,90 / 9,04 % | 0,12 % | 0,694 | Retirado |

El modelo base `NVIDIA Nemotron 3.5 Bolt E4B` y `Google Gemma 4 E4B Mobile` no tienen en esta información disponibles métricas de resumen de reuniones comparables.

## Limitaciones y advertencias

- **Modelo retirado**: desde Prime Minutes 0.59.0 la app usa Prime6 v2; este repositorio se mantiene para versiones antiguas y comparaciones. No se recomienda para nuevos desarrollos.
- **Runtime no estándar**: no funciona con el runtime oficial LiteRT-LM ni como `.litertlm`; requiere el motor `mfa_host` / `libmfa.so` y enlazar 104 tensores por nombre; sin ese motor el modelo no es ejecutable.
- **Logit softcap obligatorio en la aplicación**: el motor no aplica `30 · tanh(x / 30)`; si se omite en la aplicación, la calidad de salida se degrada.
- **Vocabulario reducido**: solamente 31.735 tokens; el `scatter` debe implementarse correctamente o las probabilidades generadas quedan desplazadas.
- **Idiomas**: orientado a chino tradicional (zh-TW); la información no documenta calidad en otros idiomas de China ni soporte multilingüe amplio.
- **Sesgos y alucinaciones**: el modelo se midió específicamente para contradicciones y afirmaciones sin fundamento (0,14 % de media), lo que indica un riesgo controlado en el conjunto de evaluación, pero no nulo; la tasa de contradicción varía entre conjuntos (2,89-4,63 por k).
- **Especificidad de tarea**: diseñado para un solo caso de resumen de reuniones con salida sin viñetas, 3-6 secciones y límite de 2.000 caracteres; no es un modelo de propósito general.
- **Licencia**: los pesos usan OpenMDW-1.1 (etiqueta `license: other`); el modelo base NVIDIA Nemotron 3.5 Bolt E4B mantiene esa misma licencia y su upstream Google Gemma 4 E4B usa Apache-2.0; cualquier uso comercial debe revisarse a la luz del texto completo de OpenMDW-1.1.
- **Validación pendiente**: el gate `ReaderRegressionGate` (checks A/B y regresión emparejada `move`/`weiya`) no se ejecutó para este modelo y debe ejecutarse en la app real.
- **Restricciones de memoria**: 3,32-3,33 GB de pico, por encima de los 2,11 GiB de Prime6 v2 y de los 2,65 GB de Prime4 en Reno7; afecta a dispositivos con menos de 4 GB de RAM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Luigi/Prime6-3.5GB-meeting-summarizer-zh-LiteRT
- Reemplazo: https://huggingface.co/Luigi/Prime6-v2-meeting-summarizer-zh-LiteRT
- Versión ligera retirada: https://huggingface.co/Luigi/Prime6-2GB-meeting-summarizer-zh-LiteRT
- Prime4 (generación anterior): https://huggingface.co/Luigi/gemma-4-E4B-meeting-agent-zh-LiteRT
- Motor de inferencia: https://huggingface.co/Luigi/Prime6-mfa-engine
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16
- Gráfico comparativo Radar 2: https://github.com/vieenrose/meeting-summarizer/blob/1f4b497/docs/img/radar2.svg
- Especificación de integración: https://github.com/vieenrose/meeting-summarizer/blob/main/docs/voxsumdroid-integration.md
- Licencia upstream Google Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license

Nota: la búsqueda web realizada devolvió únicamente resultados sobre el personaje Luigi de la franquicia de videojuegos, sin relación con este modelo; no se han incluido.
