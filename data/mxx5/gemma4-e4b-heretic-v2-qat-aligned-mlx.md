# Mxx5/gemma4-E4B-heretic-v2-QAT-aligned-MLX

## Resumen

Gemma 4 E4B Heretic v2 QAT-Aligned MLX es una cuantizacion para Apple MLX del modelo `Mxx5/gemma4-E4B-heretic-v2-QAT-BF16`, que a su vez deriva del checkpoint oficial `google/gemma-4-E4B-it-qat-q4_0-unquantized`. El autor, Mxx5, ha aplicado una tecnica de "abliteration" (eliminacion de rechazos de seguridad) mediante la herramienta Heretic v2.1.0 y ha reempaquetado los pesos para que funcionen de forma nativa y eficiente en hardware Apple Silicon.

El modelo conserva la arquitectura multimodal de Gemma 4 E4B (texto, vision y audio) con 7.941.100.874 parametros totales, pero modifica 30 tensores de las capas 20 a 39 para eliminar los guardrails de seguridad. La innovacion tecnica principal es la alineacion exacta con el esquema de cuantizacion QAT de Google: los pesos se mapean bit a bit al formato affine 4-bit de MLX sin error de doble cuantizacion, mientras que los tensores modificados por Heretic se promueven a 8-bit para preservar su integridad.

Es relevante ahora porque permite ejecutar un modelo multimodal de casi 8.000 millones de parametros en un Mac con 24 GB de RAM unificada, con una perplejidad en WikiText-2 de 46,10 frente a 46,04 del BF16 original (solo +0,13% de degradacion), y a 56,16 tokens por segundo en un M4 Pro. No obstante, al ser un modelo "abliterated" sin rechazos de seguridad, su uso en produccion exige controles externos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (texto, vision, audio) de la familia Gemma 4 |
| Parametros totales | 7.941.100.874 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | QAT-aligned 4-bit (group_size=32) y 8-bit protegido (group_size=32); torres de vision y audio en bfloat16; media global de 6,222 bits por peso |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria MLX) |

## Arquitectura y entrenamiento

El modelo parte del checkpoint oficial Gemma 4 E4B-it en version QAT (quantization-aware training) de Google, que emplea bloques simetricos de 4 bits con `block_size=32` y la formula `w ≈ s · (q - 8)` para `q ∈ {0..15}`. Sobre esa base, el autor aplico Heretic v2.1.0 (trial 21), una tecnica de abliteration que modifica los tensores `self_attn.o_proj` y `mlp.down_proj` de las capas 20 a 39, afectando al 5,13% de los parametros del modelo de lenguaje. Del total de 2076 tensores en safetensors, 2046 permanecen bit a bit identicos.

La innovacion clave es el remapeo a MLX: en lugar de recuantizar (lo que introduciria error adicional), el autor recupera las escalas por bloque originales de Google mediante un barrido de `k` y refinamiento por minimos cuadrados, y las traduce al formato affine de MLX (`w = scales · q + biases`) fijando `scales = s` y `biases = -8 · s`. Asi, las capas QAT intactas se mapean sin error de doble cuantizacion, mientras que los 30 tensores modificados por Heretic y `embed_tokens` se promueven a 8-bit para evitar perdida de calidad en las zonas alteradas. Las torres de vision, audio y las proyecciones asociadas se mantienen en bfloat16.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Comprension de imagenes (image-text-to-text) mediante la torre de vision en bfloat16.
- Procesamiento de audio mediante la torre de audio en bfloat16.
- Razonamiento y generacion de codigo heredados del modelo base Gemma 4 E4B-it.
- Capacidades multilingues del modelo base (idiomas concretos no disponibles en la informacion).
- Comportamiento "uncensored": no emite rechazos de seguridad ante peticiones dañinas (0/100 rechazos reales en `mlabonne/harmful_behaviors`).
- Soporte de plantilla de chat via `apply_chat_template` en `mlx-vlm`.
- Servidor compatible con la API de OpenAI mediante `mlx_vlm.server`.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar el efecto de la abliteration comparando su comportamiento con el Gemma 4 original, ya que se documenta una divergencia KL de 0,0191 sobre 100 prompts de `mlabonne/harmless_alpaca`.
- Inferencia local en Mac: con 5,8 GB de pesos y 56,16 tok/s en un M4 Pro de 24 GB, es adecuado para prototipado y demos en portatiles Apple sin GPU dedicada.
- Analisis de imagenes en local: la torre de vision en bfloat16 permite describir imagenes, extraer texto o responder preguntas visuales sin enviar datos a la nube.
- Transcripcion y comprension de audio: la torre de audio permite procesar entradas de voz en el mismo modelo, util para asistentes personales o analisis de reuniones.
- Generacion creativa sin restricciones: escritura de ficcion, guiones o contenido artistico donde los filtros de seguridad del modelo base resultan limitativos, siempre bajo responsabilidad del usuario.
- Evaluacion de tecnicas de cuantizacion: sirve como referencia practica para comparar QAT-aligned frente a cuantizacion post-entrenamiento, con perplejidad WikiText-2 de 46,10 frente a 46,04 en BF16.
- Despliegue de servidor OpenAI-compatible local: mediante `mlx_vlm.server` se puede exponer el modelo a aplicaciones existentes que usen la API de OpenAI, en un equipo Apple Silicon.

## Benchmarks y rendimiento

Abliteration (Heretic v2.1.0, trial 21):

| Metrica | Resultado |
|---|---|
| Rechazos reales (`mlabonne/harmful_behaviors`, test[:100]) | 0/100 |
| KeywordRate bruto de Heretic | 2/100 (frente a 99/100 del original) |
| Divergencia KL (`mlabonne/harmless_alpaca`, 100 prompts) | 0,0191 |
| Tensores modificados | 30 (5,13% de los parametros del LM) |
| Tensores bit a bit identicos | 2046 / 2076 |

Perplejidad WikiText-2 (`mlx_vlm`, 40 chunks de 512 tokens con `<bos>`, Apple M4 Pro):

| Modelo | Tamano | PPL WikiText-2 | Delta vs BF16 |
|---|---|---|---|
| Heretic v2 BF16 (referencia) | 15,9 GB | 46,04 | 0,00% |
| Este modelo (QAT-MLX 4-bit + 8-bit) | 5,8 GB | 46,10 | +0,13% |

Velocidad (`mlx-vlm 0.8.4`, `mlx 0.32.5`, Apple M4 Pro 24 GB, Metal, corriente alterna):

| Metrica | Resultado |
|---|---|
| Generacion de texto | 56,16 tok/s |
| Vision | verificada con `mlx_vlm.generate` |

## Requisitos de hardware

- VRAM/RAM unificada estimada: 5,8 GB de pesos mas overhead de inferencia; el autor lo ejecuta en un Apple M4 Pro con 24 GB de memoria unificada.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra). No es compatible con CUDA de forma nativa.
- Cabe en GPU de consumo: si, en cualquier Mac con al menos 8-16 GB de memoria unificada segun el contexto y el uso de vision/audio.
- Opciones de despliegue: `mlx-vlm` (libreria Python), `mlx_vlm.server` (servidor OpenAI-compatible). Existen variantes del mismo autor en GGUF (para llama.cpp) y en MLX text-only.
- Latencia y throughput: 56,16 tok/s en M4 Pro 24 GB con generacion de texto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Este modelo (Heretic v2 QAT-MLX) | 7,94 B | no disponible | safetensors MLX | apache-2.0 | Multimodal, abliterated, 5,8 GB |
| `Mxx5/gemma4-E4B-heretic-v2-QAT-BF16` | 7,94 B | no disponible | safetensors BF16 | apache-2.0 | Referencia sin cuantizar, 15,9 GB, PPL 46,04 |
| `Mxx5/gemma4-E4B-heretic-v2-QAT-aligned-GGUF` | 7,94 B | no disponible | GGUF | apache-2.0 | Variante para llama.cpp (Q4_0, Q8_0, mmproj-f16) |
| `Mxx5/gemma4-E4B-heretic-v2-QAT-aligned-MLX-text` | 7,94 B | no disponible | safetensors MLX | apache-2.0 | Solo texto, 4,9 GB |
| `google/gemma-4-E4B-it-qat-q4_0-unquantized` | 7,94 B | no disponible | safetensors | Gemma (no confirmada) | Modelo base oficial con guardrails intactos |

## Limitaciones y advertencias

- Modelo "abliterated": se han eliminado los rechazos de seguridad, por lo que puede generar contenido dañino, ilegal o engañoso sin filtros. El autor lo declara estrictamente para investigacion, educacion y creacion.
- Riesgo de alucinacion: no se han publicado evaluaciones de veracidad; como todo LLM, puede inventar hechos, especialmente tras la modificacion de pesos.
- Sesgos conocidos: no se documentan evaluaciones de sesgo; se heredan los del modelo base Gemma 4.
- Idiomas soportados: no disponibles en la informacion; no se puede garantizar cobertura multilingue concreta.
- Longitud de contexto: no disponible.
- Restricciones de licencia: la model card declara apache-2.0, pero el modelo base de Google (Gemma) tiene su propia licencia de uso; conviene verificar la compatibilidad antes de uso comercial.
- Solo compatible con Apple Silicon: no funciona en CUDA ni en CPU x86 de forma directa; para otros entornos hay que usar las variantes GGUF o BF16.
- La cuantizacion 4-bit/8-bit mixta introduce una degradacion minima (+0,13% de perplejidad) pero medible; para aplicaciones sensibles a la precision puede convenir el BF16.
- El modelo se publico el 11 de diciembre de 2026 y no tiene descargas ni likes, por lo que no hay validacion de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Mxx5/gemma4-E4B-heretic-v2-QAT-aligned-MLX
- Modelo base BF16: https://huggingface.co/Mxx5/gemma4-E4B-heretic-v2-QAT-BF16
- Modelo base oficial: https://huggingface.co/google/gemma-4-E4B-it-qat-q4_0-unquantized
- Variante MLX solo texto: https://huggingface.co/Mxx5/gemma4-E4B-heretic-v2-QAT-aligned-MLX-text
- Variante GGUF: https://huggingface.co/Mxx5/gemma4-E4B-heretic-v2-QAT-aligned-GGUF
