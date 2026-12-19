# Beached89/NemoChonk-Nano-95B-A7B-Q8-MXFP4-GGUF-loom

## Resumen

NemoChonk Nano 95B-A7B (Q8 + MXFP4 GGUF con paquete Loom) es una conversión no oficial del modelo base `mistralai/NemoChonk-Nano-95B-A7B-Preview`, publicada por el usuario Beached89. Se trata de un modelo de tipo Mixture of Experts (MoE) con 98.492.739.727 parámetros totales y aproximadamente 7B parámetros activos, cuantizado a MXFP4 para los expertos enrutados y Q8_0 para el resto de capas grandes, empaquetado como GGUF de 55,2 GB junto con un paquete Loom (`model.json`, `program/`, `tokenizer.json`) para ejecutarlo en AMD Strix Halo mediante `hrx-loom` 0.3.0.

El objetivo de esta publicación es ofrecer una vía práctica para ejecutar un modelo MoE de ~95B en un mini PC con Ryzen AI Max+ 395 y 128 GB de memoria, sin instalación de ROCm ni parámetros de kernel especiales, manteniendo los valores MXFP4 originales de Mistral en los expertos. Incluye además el head de borrador MTP (multi-token prediction) y la plantilla de chat, y expone una API compatible con OpenAI a través de `loom-serve`.

Es relevante porque demuestra la viabilidad de inferencia local de modelos MoE de gran tamaño en hardware AMD integrado (gfx1151) y documenta cifras medidas reales (lectura de prompt ~1.050 tokens/s, generación 32-35 tokens/s) frente a llama.cpp sobre Vulkan. Es un modelo solo de texto, sin capacidades de visión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transformer con atención dispersa a partir de 2.048 tokens |
| Parametros totales | 98.492.739.727 (según metadatos del Hub) |
| Parametros activos | ~7B (denominación A7B del modelo base) |
| Longitud de contexto | 131.072 tokens (preset `chat` de Loom); llama.cpp probado con `-c 32768` |
| Tipos de cuantizacion | MXFP4 (expertos, 49,6 GB), Q8_0 (5,3 GB), F32 (0,2 GB); también existe variante BF16 no subida (59,9 GB) |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (`other`) |
| Formato de pesos | GGUF (55,2 GB) + paquete Loom (`model.json`, `program/`, `tokenizer.json`) |

## Arquitectura y entrenamiento

El modelo base es Mistral 5 Nano (preview), una arquitectura Mixture of Experts con 98.492.739.727 parámetros totales y aproximadamente 7B activos por token. La atención es dispersa cuando el contexto supera los 2.048 tokens, comportamiento heredado del original y respetado en esta conversión. Incluye un head de borrador MTP (multi-token prediction) para decodificación especulativa, aunque el paquete Loom no lo aprovecha y solo llama.cpp lo usa con `--spec-type draft-mtp`.

La conversión se realizó con `convert_hf_to_gguf.py` en modo `--mistral-format --outtype q8_0` sobre la revisión del repositorio original del 17 de diciembre de 2026, usando el pull request #35025 de llama.cpp en el commit `fc3305f37`. Los expertos enrutados conservan los valores MXFP4 originales de Mistral; el resto de capas grandes se cuantizan a Q8_0. El tokenizador `tokenizer.json` se construyó a partir de `tekken.json` de Mistral con `source/mktok.py`, aplicando dos cambios necesarios para Loom 0.3.0: las etiquetas think, `[TOOL_CALLS]` y `[ARGS]` se tratan como tokens añadidos ordinarios, y la regla de agrupación de dígitos se aplica en el programa de chat en lugar del patrón del tokenizador. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto conversacional multi-turno, con contexto de hasta 131.072 tokens en el preset `chat` de Loom.
- Razonamiento con niveles de esfuerzo configurables mediante `reasoning_effort` (`low`, `high` por defecto, `max`); el contenido de razonamiento se devuelve en el campo `reasoning_content`.
- Soporte de tool calling y function calling (etiquetas `[TOOL_CALLS]` y `[ARGS]` reconocidas por el programa de chat).
- Soporte de system prompts.
- Decodificación especulativa mediante el head MTP disponible en el GGUF (solo aprovechado en llama.cpp con `--spec-type draft-mtp`).
- API compatible con OpenAI a través de `loom-serve` en `http://127.0.0.1:8090/v1`.
- Capacidades multilingües: no disponibles (la model card no las documenta).
- Sin capacidades de visión: solo texto; las imágenes no están soportadas.

## Casos de uso

- Asistente local de razonamiento en un mini PC AMD Strix Halo: el modelo puede ejecutarse íntegramente en un Ryzen AI Max+ 395 con 128 GB de memoria usando `hrx-loom`, sin ROCm, ofreciendo un endpoint compatible con OpenAI para integrarlo en aplicaciones de escritorio o scripts personales.
- Atención al cliente automatizada con conversaciones largas: el preset `chat` admite 131.072 tokens de contexto y hasta 2 chats simultáneos (24 tokens/s cada uno), lo que permite gestionar sesiones multi-turno extensas con historial completo.
- Generación de código y tareas de razonamiento con tool calling: el soporte de `[TOOL_CALLS]` y `[ARGS]` permite integrar el modelo en pipelines que requieran invocar funciones externas, aunque el rendimiento de generación (32-35 tokens/s) limita su uso a tareas interactivas más que a generación masiva.
- Procesamiento de documentos largos: la lectura de prompts largos a ~1.050 tokens/s en Loom (frente a ~540 tokens/s en llama.cpp Vulkan) lo hace adecuado para analizar documentos de decenas de miles de tokens, como contratos, informes técnicos o código fuente extenso.
- Experimentación e investigación en inferencia MoE cuantizada: el paquete incluye `source/` con los generadores, tests y un modelo de referencia en numpy para verificar la conversión, lo que facilita reproducir y auditar el proceso de cuantización.
- Servidor local multi-modelo: el directorio `extras/` incluye una unidad systemd de ejemplo para servir este modelo junto a otro desde un único servidor Loom, útil en entornos de desarrollo que necesiten alternar entre modelos.
- Evaluación de decodificación especulativa: el GGUF incluye el head MTP y puede ejecutarse en llama.cpp con `--spec-type draft-mtp --spec-draft-n-max 2`, alcanzando 36-46 tokens/s frente a 33 tokens/s sin él, lo que lo convierte en banco de pruebas para técnicas de aceleración.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye mediciones de rendimiento de inferencia en un Ryzen AI Max+ 395 con Radeon 8060S y ~112 GiB de memoria direccionable por GPU:

| Metrica | Loom (paquete) | llama.cpp Vulkan |
|---|---|---|
| Lectura de prompt largo | ~1.050 tokens/s | ~540 tokens/s |
| Generación | 32-35 tokens/s | 33 tokens/s (36-46 con `--spec-type draft-mtp`) |
| Dos chats simultáneos | 24 tokens/s cada uno | no medido |

El autor indica que las respuestas greedy coincidieron con llama.cpp en un conjunto pequeño de prompts y que se encontró una frase de paso oculta en prompts de hasta 25.000 tokens, pero señala explícitamente que son comprobaciones puntuales, no un benchmark.

## Requisitos de hardware

- VRAM/memoria necesaria: el modelo requiere aproximadamente 58 GB mientras está cargado; el GGUF pesa 55,2 GB. En Loom se configuró `--memory_bytes=72000000000` (72 GB) con `--pool_backing=elastic`.
- Hardware probado: Ryzen AI Max+ 395 con Radeon 8060S (gfx1151), 128 GB de memoria, ~112 GiB direccionables por GPU, Ubuntu 26.04.1, kernel 7.0.0-48, Python 3.12, glibc 2.39 o superior.
- GPU recomendadas: no hay datos para A100, H100 ni RTX 4090; el único hardware validado es AMD Strix Halo. No cabe en GPUs de consumo convencionales con 24 GB o menos.
- Opciones de despliegue: `hrx-loom` 0.3.0 (paquete Loom, API OpenAI en `127.0.0.1:8090`) o llama.cpp en el pull request #35025, commit `fc3305f37`, con backend Vulkan (`-DGGML_VULKAN=ON`, `-ngl 999 --fit off`). El backend ROCm/HIP no se probó.
- Latencia y throughput: ver tabla de benchmarks. El modelo se descarga tras cinco minutos de inactividad (`--parameter_idle_ms=300000`) y tarda entre 7 y 14 segundos en recargarse en la siguiente petición.
- Nota de seguridad: el servidor Loom no tiene autenticación; debe escucharse en `127.0.0.1` salvo que se confíe en la red local.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NemoChonk Nano 95B-A7B (esta ficha) | 98,5B / ~7B | 131.072 (Loom) | mistral-5-ecosystem-open-weight-license | GGUF + paquete Loom en Hugging Face |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (base) | 98,5B / ~7B | no disponible | mistral-5-ecosystem-open-weight-license | Pesos originales en Hugging Face |
| Variante BF16 del autor (no subida) | 98,5B / ~7B | igual | igual | 59,9 GB, no publicada |

No se dispone de datos de rendimiento comparativo frente a otros modelos MoE de tamaño similar (por ejemplo, familias Mixtral o DeepSeek) en la información proporcionada.

## Limitaciones y advertencias

- Conversión no oficial: no está afiliada a Mistral ni a AMD; el autor solo la probó en una máquina (Ryzen AI Max+ 395).
- Solo texto: no soporta imágenes.
- El paquete Loom no usa el head MTP, por lo que la velocidad de generación es decodificación simple (32-35 tokens/s).
- Cada turno relee toda la conversación: no hay estado retenido entre turnos, por lo que los chats largos tardan más en empezar a responder.
- Contexto superior a 25.000 tokens sin probar; a partir de 2.048 tokens se activa la atención dispersa del original.
- Solo se probó `hrx-loom` 0.3.0 en gfx1151; el backend ROCm/HIP de llama.cpp no se probó.
- El soporte de NemoChonk en llama.cpp no estaba en una release en el momento de crear el GGUF; commits posteriores del PR #35025 pueden no leer el archivo.
- El servidor Loom no tiene autenticación.
- Mistral recomienda `min_p` 0.005, que el paquete Loom no implementa.
- Licencia `mistral-5-ecosystem-open-weight-license`: es necesario revisar `LICENSE.md` antes de cualquier uso comercial.
- Riesgo de alucinación y sesgos: no documentados en la información disponible.
- Idiomas soportados: no disponibles.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Beached89/NemoChonk-Nano-95B-A7B-Q8-MXFP4-GGUF-loom
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- AMD Loom: https://rocm.github.io/hrx-system/loom/
- Pull request de llama.cpp #35025: https://github.com/ggml-org/llama.cpp/pull/35025
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
