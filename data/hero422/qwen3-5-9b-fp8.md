# Hero422/qwen3.5-9b-fp8

## Resumen

Qwen3.5-9B FP8 es una conversión comunitaria del modelo multimodal Qwen/Qwen3.5-9B a un contenedor único `.rad` (10,67 GiB) para el motor de inferencia **radiance**, orientado a GPUs AMD de arquitectura RDNA4 con la pila ROCm. El modelo base lo desarrolla Alibaba Qwen y combina un *trunk* híbrido de 32 capas con atención y SSM (delta-net), una torre de visión de 27 bloques y una cabeza MTP (multi-token prediction) para decodificación especulativa.

El problema que resuelve esta conversión es práctico: permitir servir un modelo de 9B con contexto de 262.144 tokens, visión y decodificación especulativa en una única tarjeta de 16 o 32 GB dentro del ecosistema AMD, algo que los checkpoints bf16 originales no permiten sin repartir pesos entre dispositivos. La cuantización FP8 E4M3 con bloques de 128×128 reduce los pesos lineales a ~9 GB, mientras que el *embedding* (2,03 GiB) se fija en memoria del host y se lee sobre el enlace.

Es relevante ahora porque el soporte FP8 en ROCm y RDNA4 está madurando y este contenedor demuestra un flujo completo (conversión, cuantización, decodificación especulativa con MTP y servidor compatible con la API de OpenAI) sobre hardware AMD de consumo y profesional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con capas de atención y SSM (delta-net), más torre de visión y cabeza MTP |
| Parametros totales | 9B (denominación del modelo base; desglose exacto no disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 262.144 tokens entrenados |
| Tipos de cuantizacion | FP8 E4M3 con escala por bloque 128×128 (bf16 para escalas); lm_head en FP8 por bloques; draft head MTP en 2 bits (u2, grupo 128, escala f16); embedding, proyecciones a/b del delta-net, normas, fc y pre-normas del MTP y torre de visión en bf16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Contenedor `.rad` (radiance); checkpoint base en bf16 (safetensors) |

## Arquitectura y entrenamiento

El *trunk* consta de 32 capas (`blk.0` a `blk.31`) con un diseño híbrido: capas de atención con proyecciones `attn_qg`, `attn_k`, `attn_v` y `attn_output`, y capas SSM con proyecciones `ssm_inz` y `ssm_out` (delta-net). Los FFN usan `ffn_gate_up` y `ffn_down`. La cabeza MTP se declara como capa 32 (`blk.32`) y aporta un `mtp.draft_head` en 2 bits que se usa como borrador en decodificación especulativa, sustituyendo al lm_head completo durante las rondas de *draft*. La torre de visión tiene 27 bloques en bf16 para procesar imágenes y vídeo en peticiones de chat.

La cuantización se realizó con el backend de host de la imagen `stilldeadcode/radiance` mediante `rad-convert` y la receta `q35-9b-fp8.recipe`, que aplica RTN (round-to-nearest) con códigos E4M3 y bloques de 128×128 a las proyecciones lineales del *trunk* y a `output.weight`, dejando en bf16 todo lo que la receta no nombra. No se dispone de datos sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF/DPO; esa información pertenece a la model card del modelo base Qwen/Qwen3.5-9B, no incluida en la información disponible.

## Capacidades

- Generación de texto y razonamiento multi-turno con contexto largo (hasta 262.144 tokens).
- Comprensión de imágenes y vídeo en peticiones de chat (partes `image_url` y `video_url`), gracias a la torre de visión de 27 bloques.
- Decodificación especulativa con la cabeza MTP integrada; profundidad automática o ajustable con `--num-speculative-tokens N` (0 la desactiva).
- Servidor compatible con la API de OpenAI: `/v1/chat/completions` y `/v1/completions`.
- Soporte de *tool calls* y salida estructurada (structured output).
- Ejecución en una única GPU AMD RDNA4 con ROCm, con el *embedding* (2,03 GiB) fijado en RAM del host y leído sobre el enlace por defecto.
- Caché KV en FP8 (`--kv-cache-dtype fp8`).

## Casos de uso

- Atención al cliente con conversaciones multi-turno largas: el modelo mantiene hasta 262.144 tokens de contexto, lo que permite conservar historial extenso, documentación asociada y adjuntos de imagen o vídeo en una sola sesión sin truncar.
- Análisis de imágenes y vídeo en procesos de inspección: la torre de visión de 27 bloques procesa partes `image_url` y `video_url` dentro de las peticiones de chat, útil para revisión de capturas, tickets con foto o vídeos cortos.
- Despliegue en hardware AMD de consumo: con una tarjeta de 16 GB y el *embedding* en RAM del host, se puede servir una conversación de 200K o 262K tokens simultáneamente (el pool KV ronda los 6,4 GB), lo que faculta asistentes locales con contexto amplio.
- Pipelines de generación de código con salida estructurada: el servidor emite respuestas JSON o formato definido y soporta *tool calls*, lo que permite integrarlo en flujos de CI/CD o en agentes que invocan herramientas.
- Aplicaciones agenticas multi-paso en servidor propio: la API compatible con OpenAI y la decodificación especulativa MTP reducen la latencia por token en tareas con muchas llamadas consecutivas.
- Investigación y evaluación en ROCm: el contenedor `.rad` con su receta de cuantización permite reproducir flujos FP8 E4M3 con bloques 128×128 y comparar frente a bf16 en la misma tarjeta.
- Inferencia de alto volumen por lotes con `--max-num-seqs 8`: la configuración de ejemplo permite hasta 8 secuencias concurrentes en tarjetas de 32 GB.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: ~9 GB de pesos lineales en FP8 E4M3 más pool KV; el *embedding* de 2,03 GiB se fija por defecto en RAM del host (`--embedding-placement ram`).
- GPUs recomendadas: una tarjeta de 32 GB de arquitectura AMD RDNA4 con ROCm cubre el modelo completo y pool KV amplio; una de 16 GB funciona con ~6,4 GB de pool KV y una conversación de 200K o 262K tokens en un momento dado.
- Cabe en GPU de consumo: sí, en RDNA4 con 16 GB o 32 GB; no hay datos de soporte en GPUs NVIDIA en la información proporcionada.
- Despliegue: motor **radiance** (`radiance --model qwen3.5-9b-fp8.rad --max-model-len 200000 --kv-cache-dtype fp8 --max-num-seqs 8 --host 0.0.0.0 --port 8000`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en cifras; la decodificación especulativa con la cabeza MTP se activa automáticamente y su profundidad se ajusta con `--num-speculative-tokens`.
- Antes de servir, el autor recomienda verificar el grafo de ejecución en la tarjeta con `radiance --model qwen3.5-9b-fp8.rad --debug-graph`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Visión | Licencia | Motor / hardware |
|---|---|---|---|---|---|
| Hero422/qwen3.5-9b-fp8 (`.rad`) | 9B | 262.144 | Sí (27 bloques) | Apache 2.0 | radiance / AMD RDNA4 + ROCm |
| Qwen/Qwen3.5-9B (bf16) | 9B | 262.144 | Sí | Apache 2.0 | Safetensors / múltiples backends |
| Qwen FP8 oficial (formato de pesos) | 9B | 262.144 | Sí | Apache 2.0 | No disponible para RDNA4 en la información dada |

La comparación se limita al modelo base y a las referencias mencionadas en la model card. No se dispone de modelos alternativos de terceros ni de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- Es una conversión comunitaria con 36 descargas y 0 *likes* en el momento de la consulta: no hay validación externa publicada ni benchmarks que respalden la calidad frente al base en bf16.
- Los datos sobre sesgos, riesgo de alucinación, idiomas soportados y calidad multilengüe no están en la información proporcionada; deben consultarse en la model card de Qwen/Qwen3.5-9B.
- La cuantización FP8 E4M3 con RTN y bloques 128×128 introduce pérdida frente a bf16; no hay mediciones publicadas del impacto de calidad.
- El *draft head* MTP está en 2 bits (u2, grupo 128, escala f16), por lo que las rondas de borrador son aproximadas: conviene validar la tasa de aceptación y desactivar la especulación (`--num-speculative-tokens 0`) si degrada la calidad.
- Contexto largo con una tarjeta de 16 GB: solo cabe una conversación de 200K o 262K token a la vez; dos concurrentes requieren el pool KV de la tarjeta de 32 GB.
- Dependencia estricta del motor radiance y de la pila ROCm en RDNA4; no es directamente portable a vLLM, llama.cpp u otros motores.
- El *embedding* en RAM del host añade tráfico por el enlace PCIe; su impacto en latencia no está medido en la información disponible.
- Licencia Apache 2.0 (como el modelo base) permite uso comercial, con la obligación de conservar avisos y la declaración de cambios.
- El autor recomienda comprobar el grafo (`--debug-graph`) antes de servir; no existe garantía de estabilidad en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hero422/qwen3.5-9b-fp8
- Modelo base Qwen/Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Imagen de conversión: `stilldeadcode/radiance`
- Repositorio del contenedor: incluye la receta `q35-9b-fp8.recipe` y el archivo `LICENSE` (no se proporcionan URL directas en la información disponible).
