# anaaaaaa13421312/gemma-4-31B-it-abliterated-Japanese-RP-FP8-Dynamic

## Resumen

`gemma-4-31B-it-abliterated-Japanese-RP-FP8-Dynamic` es un checkpoint cuantizado en FP8 dinámico del modelo `gemma-4-31B-it-abliterated-Japanese-RP`, publicado por el usuario `anaaaaaa13421312`. Se trata de una derivación de terceros sobre una base Gemma 4 de 31B de parámetros, orientada a roleplay conversacional en japonés y con la capa de rechazo ("abliteration") eliminada. El modelo resuelve el problema de desplegar un modelo grande de rol en hardware con memoria limitada: la cuantización FP8 lo reduce a unos 31 GB en disco frente a los ~62 GB que ocuparía en BF16.

La relevancia técnica está en el método de cuantización: se ha aplicado `llmcompressor.model_free_ptq` con el esquema `FP8_DYNAMIC` de `compressed-tensors`, pesos estáticos por canal en `float8_e4m3fn` y activaciones dinámicas por token. El autor verifica el funcionamiento extremo a extremo en una TPU v6e-1 con 31,24 GiB de HBM, lo que demuestra que el checkpoint cabe en aceleradores de 32 GB si se descarta la torre de visión.

Es importante señalar que no es un modelo oficial de Google: es un derivado comunitario sin benchmarks publicados, con un sesgo de dataset declarado explícitamente por el autor (conversaciones centradas en personajes femeninos y perspectiva de usuario masculino) y con un uso previsto restringido a roleplay. La licencia declarada es Apache 2.0, aunque la base Gemma original tiene sus propios términos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 4), con capas de atención completa y atención lineal, más torre de visión multimodal |
| Parametros totales | 31.273.088.876 (~31,3 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el ejemplo de despliegue en TPU usa `--max-model-len 1536`; en GPU el autor sugiere 16384, sin confirmar el máximo nativo) |
| Tipos de cuantizacion | FP8 dinámico (`FP8_DYNAMIC`, `compressed-tensors`): pesos estáticos por canal `float8_e4m3fn` + activaciones dinámicas por token; existe edición GGUF Q4_K_M separada |
| Idiomas soportados | Japonés (ja) e inglés (en), según la model card |
| Licencia | Apache 2.0 (declarada por el autor del derivado) |
| Formato de pesos | safetensors (2 shards, 30,983 GiB / 33.268.120.256 bytes), `compressed-tensors` 0.20.1 |

## Arquitectura y entrenamiento

El checkpoint hereda la arquitectura Gemma 4: 60 capas de texto, de las cuales 10 son de atención completa (capas 5, 11, ..., 59) y el resto emplean atención lineal. Las capas de atención completa usan `attention_k_eq_v=true`, por lo que omiten `self_attn.v_proj`. En total se cuantizan 410 proyecciones lineales: 60 × 3 del MLP, 60 × 3 de `q`, `k`, `o` y 50 de `v_proj`. Permanecen en BF16 la torre de visión (355 tensores más `embed_vision`), los embeddings atados `embed_tokens`/`lm_head` y 421 tensores de normalización y `layer_scalar`, sumando 1.986.361.196 parámetros sin cuantizar.

El proceso de cuantización es PTQ sin datos (`model_free_ptq`), es decir, no requiere calibración con un corpus. Sobre el entrenamiento original del modelo base no hay información en la documentación proporcionada: no se especifican tokens de entrenamiento, composición del dataset, ni si hubo RLHF, DPO o fine-tuning supervisado en las etapas previas. El autor sí declara que el fine-tuning de rol se hizo sobre conversaciones de roleplay japonesas, con un sesgo marcado hacia personajes femeninos y perspectiva de usuario masculino (6 de 171 conversaciones multijugador con personaje masculino; 0 de 171 en formato 1-a-1 con personaje masculino).

## Capacidades

- Generación de texto conversacional multi-turno con formato de roleplay estructurado: alterna narración `@*...*` y diálogo `@NombreDePersonaje,texto`.
- Separación de persona y mantenimiento de tono/voz del personaje, verificado en turnos cortos por el autor.
- Modo thinking conmutable mediante `enable_thinking` en la plantilla de chat (verificado vía `/v1/chat/completions` en TPU v6e-1).
- Capacidades multimodales heredadas de la arquitectura Gemma 4 (torre de visión presente en el checkpoint, aunque el autor recomienda desactivarla en hardware de 32 GB).
- Soporte de japonés e inglés, con ejemplos de prompt en ambos idiomas en la model card.
- Servible mediante API compatible con OpenAI a través de vLLM.
- No se documenta soporte explícito de tool calling ni de flujos de agentes multi-paso en la información disponible.

## Casos de uso

- Roleplay conversacional en japonés: el modelo está ajustado específicamente para generar turnos alternando narración y diálogo con un formato propietario (`@*...*` / `@Nombre,...`), lo que permite construir aplicaciones de ficción interactiva con personajes consistentes en turnos cortos.
- Despliegue en hardware de 32 GB: al ocupar 30,98 GiB de pesos, cabe en una TPU v6e-1 o en GPUs de 48 GB o más, lo que permite servir un modelo de 31B en infraestructura de gama media sin recurrir a cuantizaciones de 4 bits.
- Prototipado de chatbots de personaje en inglés y japonés: la plantilla de chat compatible con Gemma 4 IT y la API de vLLM permiten integrarlo en un frontend existente sin reescribir el cliente.
- Investigación sobre abliteration: sirve como punto de comparación cuantizado para estudiar cómo afecta la eliminación de la capa de rechazo al comportamiento del modelo frente a la versión BF16 del mismo derivado.
- Evaluación de cuantización FP8 dinámica: el checkpoint es un caso práctico para medir la degradación de calidad de `FP8_DYNAMIC` con activaciones por token frente a BF16 en tareas de generación creativa.
- Generación de ficción asistida por lotes: con `--max-num-seqs` ajustado y KV cache en FP8, puede procesar múltiples conversaciones simultáneas en una sola GPU para pipelines de generación de contenido narrativo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de MMLU, HumanEval, GSM8K ni evaluaciones de calidad de rol, y el autor indica explícitamente que el rendimiento a largo plazo en roleplay con perspectiva de usuario femenino "no ha sido evaluado en profundidad".

## Requisitos de hardware

- VRAM estimada para inferencia: ~31 GB solo para pesos en FP8; con KV cache en FP8 y `max-model-len 1536` el autor lo ejecuta en 31,24 GiB de HBM con `gpu-memory-utilization 0.980`.
- GPU recomendadas por el autor: L40S, RTX 6000 Ada, A40 (con fallback Marlin W8A16), A100-80GB y H100. En Ada/Hopper se usa FP8 nativo; en Ampere se recurre a Marlin.
- ¿Cabe en GPU de consumo? No de forma holgada: el checkpoint completo requiere 48 GB o más. Una RTX 4090 de 24 GB no puede cargarlo en FP8; sería necesaria la edición GGUF Q4_K_M en llama.cpp/Ollama para hardware de 24 GB o menos.
- Opciones de despliegue: vLLM (`vllm-tpu==0.33.0` verificado en TPU v6e-1; GPU sin probar), con `--quantization compressed-tensors` y `--kv-cache-dtype fp8`. Para la variante GGUF, llama.cpp u Ollama.
- Latencia y throughput: no disponibles. El autor no publica métricas de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (FP8-Dynamic) | 31,3 B | no disponible | FP8 dinamico | Apache 2.0 | Hugging Face, 125 descargas |
| Gemma 4 31B IT abliterated Japanese RP (BF16, modelo padre) | 31,3 B | no disponible | BF16 (~62 GB) | Apache 2.0 | Hugging Face |
| Gemma 4 31B IT abliterated Japanese RP GGUF Q4_K_M | 31,3 B | no disponible | Q4_K_M | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks ni de modelos comparables de otros autores en la información proporcionada, por lo que no es posible comparar rendimiento frente a alternativas de la misma categoría.

## Limitaciones y advertencias

- Sesgo de dataset declarado: el fine-tuning se centró en personajes femeninos con perspectiva de usuario masculino; el comportamiento en roleplay con perspectiva de usuario femenino no está evaluado y puede degradarse en coherencia y ritmo a largo plazo.
- Riesgo de alucinación: no evaluado ni documentado por el autor; al ser un modelo de roleplay sin benchmarks, la fiabilidad factual no está garantizada.
- Contenido no apto para todos los públicos: la etiqueta `not-for-all-audiences` indica que el modelo puede generar contenido adulto o sensible; requiere moderación en producción.
- Abliteration: la eliminación de la capa de rechazo implica que el modelo puede responder a peticiones que los modelos alineados rechazarían; no debe desplegarse en entornos abiertos sin filtros externos.
- Licencia: el autor declara Apache 2.0, pero al derivar de Gemma 4 conviene verificar los términos de uso de la base original antes de un uso comercial.
- Cobertura de idiomas limitada a japonés e inglés; no se documenta soporte de castellano.
- Inferencia en GPU no verificada: el autor solo confirma funcionamiento en TPU v6e-1; el despliegue en L40S/H100/A100 es una recomendación sin pruebas end-to-end.
- Contexto efectivo reducido en el ejemplo verificado: `max-model-len 1536` en TPU limita las conversaciones largas; el valor de 16384 en GPU es una sugerencia no confirmada.
- Formato de salida propietario (`@*...*`, `@Nombre,...`): requiere un parser específico en el frontend; no es texto plano convencional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anaaaaaa13421312/gemma-4-31B-it-abliterated-Japanese-RP-FP8-Dynamic
- Modelo padre BF16: https://huggingface.co/anaaaaaa13421312/gemma-4-31B-it-abliterated-Japanese-RP
- Edición GGUF Q4_K_M: https://huggingface.co/anaaaaaa13421312/gemma-4-31B-it-abliterated-Japanese-RP-GGUF
- README en japonés: https://huggingface.co/anaaaaaa13421312/gemma-4-31B-it-abliterated-Japanese-RP-FP8-Dynamic/blob/main/README_ja.md
- Modelo base de la abliteration: https://huggingface.co/wangzhang/gemma-4-31B-it-abliterated
