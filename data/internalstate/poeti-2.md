# internalstate/poeti-2

## Resumen

Poeti 2 es un modelo Transformer multimodal unificado de 5.134.304 parámetros (10,27 MB en FP16) desarrollado por internalstate y entrenado desde cero sobre poesía en inglés y piano clásico de dominio público. Resuelve un problema muy concreto: generar respuestas poéticas y miniaturas musicales de piano clásico en una misma pasada de inferencia, de modo que cada nota atiende tanto al prompt del usuario como al poema recién generado.

Es la evolución de Poeti (600K) y añade "manos de piano clásico" dentro de un único archivo de pesos Apache-2.0, totalmente offline. Su vocabulario unificado de 1.144 tokens cubre texto BPE a nivel de byte, tokens de control musical y una gramática REMI-lite para piano clásico (compás, tempo, velocidad, posición, duración y notas MIDI 36-96).

Es relevante ahora por su enfoque de eficiencia extrema: un modelo de 5M parámetros con contexto de 512 tokens, paridad numérica verificada entre implementaciones JS, C y PyTorch (diferencia máxima de logits < 3,5e-5) y una demo en navegador 100% local sin servidor. Es un caso de estudio de entrenamiento multimodal desde cero con presupuesto mínimo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only, 8 capas, n_head=8, d_model=224, d_ff=608, RoPE (rope_theta=10000.0), Pre-norm RMSNorm, SwiGLU, embeddings atados, sin sesgo |
| Parámetros totales | 5.134.304 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (max_seq_len) |
| Tipos de cuantización | FP16 (poeti_2_f16.bin y poeti_2.safetensors); no se documentan otras cuantizaciones |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (FP16, 10,28 MB) y binario plano little-endian con cabecera de 40 bytes (poeti_2_f16.bin, 10,27 MB) |
| Vocabulario | 1.144 tokens: 1.024 BPE de texto, 8 de control multimodal, 107 de gramática REMI-lite de piano, 5 de padding de alineación |

## Arquitectura y entrenamiento

La arquitectura es un Transformer decoder-only de 8 capas con RoPE, RMSNorm pre-norm, SwiGLU, embeddings atados y sin sesgos. El vocabulario unificado de 1.144 tokens integra texto BPE a nivel de byte (0..1023), tokens de control como `<|reply_music|>`, `<|state_warm|>`, `<|state_quiet|>` y `<|state_fading|>` (1024..1031, con 3 slots reservados) y una gramática REMI-lite de piano clásico (1032..1138) que incluye `<BAR>`, compases `<3/4>` y `<4/4>`, tempos `BPM_[60,72,84,98,114]`, velocidades `VEL_[PP,P,MP,MF]`, posiciones `POS_0..15`, duraciones `DUR_[1..32]`, notas `NOTE_36..96` y un contador de frase autopredicho `<REM_1>..<REM_8>`.

El entrenamiento tuvo dos etapas. La etapa 1 (pretraining conjunto) usó 15,64M tokens que mezclan piano clásico de dominio público/CC0 (repertorio filtrado PDMX, 12,1M tokens, sin letras ni himnos) con un corpus de poesía inglesa curado (9.051 ejemplos de entrenamiento y 774 de validación, incluyendo poesía conversacional destilada de Qwen2.5-32B-Instruct bajo Apache-2.0). La etapa 2 (diálogo multimodal y alineación entre modalidades) usó 86.645 secuencias (10,3M tokens) que equilibran llamada-respuesta entre dos pianistas (43.000 pares), texto a poema+piano (39.445 pares alineados en 5 ejes musicales desde 19.671 frases clásicas reales de 4 compases) y miniaturas de silencio (4.200 piezas). Se aplicó una pérdida contrastiva InfoNCE simétrica en la capa 4, sin coste de inferencia, para alinear representaciones de texto y piano agrupadas por separado.

## Capacidades

- Generación de poesía en inglés: responde a prompts de texto con estrofas habitualmente de 4 líneas.
- Composición de piano clásico: emite miniaturas de 4 compases en gramática REMI-lite con compás, tempo, dinámica, posición y duración.
- Respuesta multimodal texto → poema + piano: transición nativa `<|reply_text|> → <|reply_music|>` en la misma pasada de KV-cache.
- Llamada-respuesta musical entre dos pianistas: responde a entradas de piano igualando tempo, armonía y longitud proporcional de frase.
- Miniaturas de piano a partir de silencio: genera 4 compases sin prompt.
- Tokens nativos de vitalidad (`warm`, `quiet`, `fading`) que desplazan tempo, dinámica y textura (por defecto `warm`).
- Control de longitud autopredicho mediante `<REM_1>..<REM_8>`.
- Exportación a MIDI en el CLI.
- Soporte de tool calling y agentes: no disponible.
- Visión o audio: no disponible (el piano es simbólico, MIDI/REMI, no audio).
- Multilingüe: no; solo inglés.
- Razonamiento matemático, trivia o generación de código: explícitamente no soportado.

## Casos de uso

- Demo interactiva en navegador sin servidor: el modelo se ejecuta en JS (web/poeti2.js) con pesos de 10,27 MB, adecuado para portfolios y demostraciones offline de modelos tiny.
- Generación de contenido poético y musical combinado para proyectos creativos: un prompt en inglés devuelve poema y miniatura de piano exportable a MIDI, útil para prototipado de instalaciones artísticas.
- Educación musical y de escritura: ilustrar correspondencias entre texto y música (tempo, dinámica, densidad) gracias a la alineación contrastiva en la capa 4.
- Investigación en alineación multimodal ligera: la arquitectura y la pérdida InfoNCE en capa 4 sirven como referencia reproducible con presupuesto de cómputo mínimo.
- Sistemas embebidos y edge: 10,27 MB en un único binario FP16 con implementación en C (src/poeti2_infer.c) sin dependencias de Python, factible en dispositivos con memoria muy limitada.
- Companion de utilidades de música generativa: usar los tokens de vitalidad (`warm`/`quiet`/`fading`) para controlar tempo y dinámica de acompañamientos de piano en prototipos de interfaz.
- Benchmarking de paridad entre runtimes: verificar implementaciones JS, C y PyTorch con tolerancia < 3,5e-5 de logits, útil en pipelines de portabilidad de modelos.

## Benchmarks y rendimiento

Métricas verificadas publicadas por el autor sobre prompts y melodías no vistas:

| Métrica | Resultado |
|---|---|
| Paridad entre JS, C y PyTorch (máx. diferencia absoluta de logits) | < 3,5e-5 en 512 tokens; 2,86e-6 JS vs. PyTorch en prompt de 20 tokens |
| Música → piano puro: bloqueo de BPM | 20/20 (100%) |
| Música → piano puro: bloqueo de longitud `<REM_k>` | 20/20 (100%) |
| Música → piano puro: bloqueo exacto de tonalidad y modo | 15/20 (75%) |
| Música → piano puro: finales limpios con máscara cero | 10/10 (100%), 0/10 tokens de texto filtrados |
| Texto → poema + piano: transiciones `<|reply_text|> → <|reply_music|>` | 14/14 (100%) |
| Texto → poema + piano: completados limpios con máscara cero | 6/6 (100%) |
| Vitalidad `warm` | 110,2 BPM avg, 66,7 vel, 48,8 notas |
| Vitalidad `quiet` | 83,0 BPM avg, 54,1 vel, 28,1 notas |
| Vitalidad `fading` | 60,0 BPM avg, 42,0 vel, 20,4 notas |
| Alineación multimodal retenida (capa 4) R@1 | 7,3% (4,7× azar) |
| Alineación multimodal retenida (capa 4) R@5 | 30,8% (4× azar) |
| Brecha de coseno en validación no vista | +0,311 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible; el modelo no está orientado a esas tareas.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 50 MB en FP16 (pesos de 10,27 MB más KV-cache de 512 tokens con 8 capas y d_model=224).
- GPU recomendadas: no se requieren GPU; funciona en CPU. Cualquier GPU consumer (RTX 4090, RTX 3060, incluso integradas) es sobrada.
- Cabe en cualquier GPU consumer, móvil o embebida; también en navegador vía JS.
- Opciones de despliegue: runtime JS propio (web/poeti2.js), binario C (src/poeti2_infer.c, compilado en la primera ejecución), CLI de Python (talk.py) y PyTorch (src/model.py). No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles de forma numérica; la paridad de logits entre runtimes sugiere comportamiento consistente, pero no se publican cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Poeti 2 (internalstate) | 5.134.304 | 512 | Texto inglés + piano simbólico | Apache-2.0 | Pesos, demo en Spaces, código en GitHub |
| Poeti (internalstate) | 600K | no disponible | Texto inglés (poesía) | no disponible en la información | GitHub |
| Alternativas de música simbólica | no disponible | no disponible | no disponible | no disponible | no disponible |
| Alternativas tiny-LM multimodales | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Solo inglés: el vocabulario BPE de 1.024 tokens se entrenó estrictamente en inglés; scripts no latinos (CJK, cirílico, árabe, devanagari) se fragmentan en bytes UTF-8 no vistos y degradan la salida.
- Alineación de ánimo más fuerte en tempo, dinámica y densidad (61,5 BPM triste/medianoche vs. 114,0 BPM brillante/juguetón) que en modo mayor/menor (38%-56%), porque las frases clásicas reales modulan de forma natural entre tonalidades relativas.
- Longitud poética variable: normalmente estrofas de 4 líneas y miniaturas de 4 compases, pero puntuación inusual o entradas muy cortas o sin sentido pueden producir 2-5 líneas.
- No es un asistente general: no calcula matemáticas, no responde trivia ni escribe código; responde de forma poética a prompts factuales.
- Riesgo de alucinación: al ser un modelo generativo de 5M parámetros, cualquier contenido factual es no fiable por diseño.
- Sesgos conocidos: no documentados explícitamente en la information disponible; el corpus de poesía y piano clásico de dominio público puede arrastrar sesgos históricos y culturales occidentales.
- Licencia Apache-2.0: permite uso comercial con atribución y avisos; el autor no retiene los JSONL de entrenamiento curados en bruto.
- Advertencia para producción: el repo tiene 0 descargas y 0 likes, creado y actualizado el 2026-12-26, y el tamaño reportado del repo es 0,0 GB; verificar la integridad de los archivos antes de integrarlo. No se documentan pipelines estándar de Inferencia (pipeline: no disponible).

## Enlaces

- Hugging Face: https://huggingface.co/internalstate/poeti-2
- Demo en Spaces (100% local, sin servidor): https://huggingface.co/spaces/internalstate/poeti-2
- Código fuente: https://github.com/internal-state/poeti-2
- Poeti original (600K): https://github.com/internal-state/poeti
