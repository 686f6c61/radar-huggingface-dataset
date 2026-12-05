# anaaaaaa13421312/gemma-4-31B-it-abliterated-Japanese-RP-INT8-W8A8

## Resumen

El modelo `gemma-4-31B-it-abliterated-Japanese-RP-INT8-W8A8` es un checkpoint cuantizado a INT8 (esquema W8A8) del modelo `gemma-4-31B-it-abliterated-Japanese-RP`, un ajuste fino de rol japonés derivado a su vez de `wangzhang/gemma-4-31B-it-abliterated`. Lo publica el usuario de Hugging Face `anaaaaaa13421312` y está pensado para inferencia eficiente en memoria de un modelo de 31.273 millones de parámetros, reduciendo el peso de los pesos de BF16 a INT8 estático por canal.

La cuantización se ha realizado con `llmcompressor.model_free_ptq` (PTQ sin datos), usando el formato `compressed-tensors` `0.20.1` con pesos INT8 simétricos por canal y activaciones INT8 simétricas dinámicas por token. El resultado ocupa 30,983 GiB en dos shards, frente a los aproximadamente 62 GB que ocuparía el modelo padre en BF16, lo que permite desplegarlo en GPUs de 48 GB o en configuraciones multi-chip TPU.

El modelo está especializado en roleplay conversacional en japonés (con capacidad bilingüe ja/en) y se distribuye con licencia Apache 2.0. Su relevancia actual radica en que demuestra el flujo completo de cuantización INT8 sobre arquitecturas Gemma 4 multimodales con atención híbrida, un caso poco documentado y con advertencias explícitas del autor sobre falta de validación end-to-end.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Gemma 4 (60 capas de texto, 10 de ellas con `full_attention` y `attention_k_eq_v=true`; vision tower incluido) |
| Parametros totales | 31.273.088.876 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el ejemplo de servicio usa `--max-model-len 16384`) |
| Tipos de cuantizacion | INT8 W8A8 (`compressed-tensors`): pesos INT8 simetricos por canal, activaciones INT8 simetricas dinamicas por token; componentes en BF16 (vision tower, embeddings, lm_head, norms) |
| Idiomas soportados | Japones (ja) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (2 shards, 30,983 GiB / 33.268.118.200 bytes); `compressed-tensors` `format="int-quantized"` |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer Gemma 4 con 60 capas de texto. Diez de ellas (índices 5, 11, ..., 59) son capas de `full_attention` que activan `attention_k_eq_v=true` y omiten `self_attn.v_proj`, lo que reduce el número de proyecciones cuantizables: 60 × 3 para MLP, 60 × 3 para q/k/o y 50 para v_proj, totalizando 410 capas lineales cuantizadas a INT8. El modelo incluye un `vision_tower` de 355 tensores más `embed_vision`, que permanecen en BF16 junto con los embeddings atados (`embed_tokens`/`lm_head`) y 421 normas más un `layer_scalar`, sumando 1.986.361.196 parámetros en BF16. En total, 1.598 claves en dos shards.

El proceso de cuantización es PTQ sin datos (`data-free`) mediante `llmcompressor.model_free_ptq`, sin calibración con dataset. El ajuste fino de rol japonés del modelo padre se entrenó, según la model card, principalmente con conversaciones de rol en japonés centradas en personajes femeninos y perspectiva de usuario masculino (6 de 171 conversaciones multijugador con personaje masculino; 0 de 171 en 1-a-1 masculino). No se documentan en la información proporcionada detalles sobre número de tokens de entrenamiento, composición exacta del dataset ni uso de RLHF/DPO en el ajuste fino. La "abliteración" (eliminación de rechazos) se hereda del modelo base `wangzhang/gemma-4-31B-it-abliterated`.

## Capacidades

- Generación de texto conversacional multi-turno con formato de rol japonés: alterna narración `@*...*` y diálogo `@NombrePersonaje,texto`, con acciones inline `*acción*`.
- Roleplay bilingüe japonés-inglés, con plantilla de chat `chat_template.jinja` (16.934 B) compatible con la especificación Gemma 4 IT.
- Capacidad multimodal heredada del vision tower (aunque el autor no documenta su uso en este checkpoint cuantizado).
- Soporte de tool calling / function calling: no documentado en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Modelo "abliterated": no aplica rechazos por contenido sensible (con las implicaciones éticas y legales que ello conlleva).
- Capacidad de seguir system prompts estructurados con secciones (escenario, personajes, perfil de usuario, reglas de progresión y descripción).
- No se documentan capacidades de código, matemáticas avanzadas, audio ni thinking mode explícito.

## Casos de uso

- Roleplay conversacional japonés en producción: el modelo está ajustado específicamente para alternar narración y diálogo con separación de personajes, lo que permite construir frontends de rol (tipo SillyTavern o similar) con personajes consistentes y formato predecible.
- Aplicaciones de ficción interactiva en japonés: la ventana de contexto (16.384 tokens en el ejemplo de servicio) permite mantener escenas largas con múltiples personajes y continuidad narrativa.
- Despliegue en GPU de 48 GB: al ocupar 30,983 GiB, cabe en L40S, RTX 6000 Ada, A40 o A100-80GB, permitiendo servir un modelo de 31B en una sola GPU de gama profesional.
- Servicio con vLLM y API compatible con OpenAI: el autor proporciona un comando `vllm serve` con `--quantization compressed-tensors`, lo que facilita integrarlo en infraestructuras existentes basadas en la API de OpenAI.
- Investigación sobre cuantización INT8 en arquitecturas Gemma 4: sirve como referencia de flujo PTQ sin datos sobre atención híbrida con `attention_k_eq_v`, un caso poco cubierto en la literatura.
- Evaluación comparativa de calidad INT8 frente a BF16 y GGUF Q4_K_M: el autor publica las tres variantes (BF16 padre, GGUF Q4_K_M e INT8 W8A8), lo que permite estudios de degradación por cuantización en tareas de rol.
- Generación de diálogo bilingüe ja/en para prototipos de asistentes con personalidad: el ejemplo de system prompt en inglés (SFW) demuestra la capacidad de mantener el formato en ambos idiomas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye una sección de evaluación (sección 5) pero no se han proporcionado sus cifras en la información accesible; el autor tampoco reporta comparativas numéricas frente a BF16 o GGUF en el extracto disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa 30,983 GiB en disco; el autor indica que requiere GPUs de **≥ 48 GB de VRAM** (L40S, RTX 6000 Ada, A40, A100-80GB, H100).
- GPU recomendadas: L40S (48 GB), RTX 6000 Ada (48 GB), A40 (48 GB), A100-80GB, H100.
- No cabe en GPUs de consumo (RTX 4090 de 24 GB, RTX 3090 de 24 GB) en esta variante INT8; para esas GPUs el autor ofrece la edición GGUF Q4_K_M.
- TPU: requiere `TP >= 2` en TPU v5e/v6e; un solo chip `TPU v6e-1` (31,24 GiB) provoca OOM (`pjrt.OOM`) durante la disposición de pesos. En `vllm-tpu==0.33.0` es necesario `MODEL_IMPL_TYPE=vllm` (ruta Torchax) porque la ruta JAX por defecto lanza `NotImplementedError` para INT8 `compressed-tensors`.
- Opciones de despliegue: vLLM con `--quantization compressed-tensors`, `--dtype bfloat16`, `--max-model-len 16384`, `--gpu-memory-utilization 0.92`. Requiere `transformers >= 5.17.0` (`Gemma4ForConditionalGeneration`) y una versión de vLLM con soporte de `compressed-tensors`. llama.cpp/Ollama no aplican a este checkpoint INT8 (usar la edición GGUF).
- Latencia y throughput: no disponibles. El autor advierte que la inferencia end-to-end en GPU (≥ 48 GB) o TPU multi-chip sobre este checkpoint INT8 **no ha sido probada directamente**.
- Muestreo: los parámetros `DRY` son específicos de llama.cpp y vLLM los ignora; en vLLM se recomienda `repetition_penalty=1.02–1.03` y `presence_penalty=0.20–0.25`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (INT8 W8A8) | 31,27 B | No disponible (ejemplo 16.384) | INT8 W8A8 `compressed-tensors` | Apache 2.0 | HF, 125 descargas, 0 likes |
| `gemma-4-31B-it-abliterated-Japanese-RP` (padre BF16) | 31,27 B | No disponible | BF16 | Apache 2.0 | HF (repo del autor) |
| `gemma-4-31B-it-abliterated-Japanese-RP-GGUF` (Q4_K_M) | 31,27 B | No disponible | GGUF Q4_K_M | Apache 2.0 | HF (repo del autor) |
| `wangzhang/gemma-4-31B-it-abliterated` (base) | 31,27 B | No disponible | BF16 | No disponible en la informacion | HF |

No se dispone de datos de rendimiento comparativo (benchmarks) entre estas variantes en la información proporcionada. La comparativa se limita a formato, tamaño y licencia.

## Limitaciones y advertencias

- **Sesgo de dataset documentado por el autor**: el ajuste fino se entrenó mayoritariamente con conversaciones de rol centradas en personajes femeninos y perspectiva de usuario masculino (6 de 171 multijugador con personaje masculino; 0 de 171 en 1-a-1 masculino). La usabilidad a largo plazo, el flujo conversacional y la consistencia de ritmo en rol orientado a usuaria femenina **no han sido evaluados en profundidad**.
- **Inferencia end-to-end no probada**: el autor indica explícitamente que la inferencia en GPU (≥ 48 GB) y en TPU multi-chip sobre este checkpoint INT8 no se ha testeado directamente. Los comandos de vLLM y el cliente OpenAI se marcan como "untested".
- **Riesgo de alucinación**: inherente a modelos de 31B en tareas abiertas; agravado por la ausencia de benchmarks publicados que permitan calibrar la degradación respecto a BF16.
- **Contenido no apto para todo público**: la etiqueta `not-for-all-audiences` y la condición de "abliterated" implican que el modelo no aplica rechazos por contenido sensible; requiere moderación externa en cualquier despliegue público.
- **Restricciones de licencia**: Apache 2.0 permite uso comercial, pero el modelo base `wangzhang/gemma-4-31B-it-abliterated` deriva de Gemma 4, cuyos términos de uso originales pueden imponer restricciones adicionales que no se detallan en la información proporcionada; conviene verificar la licencia del linaje completo antes de producción.
- **Idiomas limitados**: solo ja y en; el rendimiento en castellano no está documentado.
- **Contexto**: la longitud máxima no se especifica en la información disponible; el ejemplo de servicio usa 16.384 tokens, pero no se confirma que sea el máximo nativo.
- **Formato de salida rígido**: el modelo espera y produce el formato `@*...*` / `@Nombre,texto`; usarlo fuera de ese esquema puede degradar la calidad.
- **Madurez del repo**: 0 likes y 125 descargas en el momento de la consulta; sin validación comunitaria.
- **Compatibilidad de tooling**: requiere `transformers >= 5.17.0` y una versión de vLLM con soporte de `compressed-tensors`; en TPU hay que forzar `MODEL_IMPL_TYPE=vllm`.

## Enlaces

- Repositorio Hugging Face (este checkpoint): https://huggingface.co/anaaaaaa13421312/gemma-4-31B-it-abliterated-Japanese-RP-INT8-W8A8
- README en japonés: https://huggingface.co/anaaaaaa13421312/gemma-4-31B-it-abliterated-Japanese-RP-INT8-W8A8/blob/main/README_ja.md
- Modelo padre BF16: https://huggingface.co/anaaaaaa13421312/gemma-4-31B-it-abliterated-Japanese-RP
- Edición GGUF Q4_K_M: https://huggingface.co/anaaaaaa13421312/gemma-4-31B-it-abliterated-Japanese-RP-GGUF
- Modelo base abliterated: https://huggingface.co/wangzhang/gemma-4-31B-it-abliterated
- Librería llm-compressor: https://github.com/vllm-project/llm-compressor
- Formato compressed-tensors: https://github.com/neuralmagic/compressed-tensors
- vLLM: https://github.com/vllm-project/vllm
