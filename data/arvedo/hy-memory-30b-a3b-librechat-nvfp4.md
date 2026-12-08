# arvedo/Hy-Memory-30B-A3B-LibreChat-NVFP4

## Resumen

Hy-Memory-30B-A3B-LibreChat-NVFP4 es un ajuste fino especializado del modelo base tencent/Hy-Memory-30B-A3B, publicado por el usuario arvedo. No es un modelo de conversación general: está entrenado exclusivamente para realizar operaciones de memoria de LibreChat (llamadas a herramientas `set_memory` y `delete_memory`) y para generar títulos de conversación en 28 idiomas. Su propósito es actuar como modelo maestro para generar datos sintéticos destinados al dataset librememo-v2-synth-factory.

Arquitectura MoE (mezcla de expertos) de tipo HYV3ForCausalLM con 48 capas, 128 expertos enrutados con top-8 más un experto compartido, y una ventana de contexto nativa de 262.144 tokens. El checkpoint publicado contiene 17.133.424.512 parámetros reales en safetensors (el nombre comercial "30B-A3B" hace referencia al modelo base; el recuento efectivo de pesos es de aproximadamente 17,1 mil millones). Está cuantizado en NVFP4 mediante NVIDIA ModelOpt, con un tamaño de 17,67 GB repartido en 49 shards.

La relevancia actual radica en su cuantización NVFP4 con entrenamiento consciente de cuantización (QAT) a 32.768 tokens, pensada para hardware Blackwell (RTX 5090, RTX PRO, B200, DGX Spark) y con soporte de decodificación FP4 Marlin en Ampere, Ada y Hopper. Incluye un protocolo multi-esfuerzo con seis niveles de `reasoning_effort` y cinco de `memorization_effort`, y se distribuye bajo licencia Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | HYV3ForCausalLM, transformer MoE (48 capas, 128 expertos enrutados top-8 + 1 experto compartido) |
| Parámetros totales | 17.133.424.512 (dato real de safetensors) |
| Parámetros activos | ~3B (según model card, herencia del base 30B-A3B) |
| Longitud de contexto | 262.144 tokens nativos; QAT nativo a 32.768 tokens |
| Tipos de cuantización | NVFP4 (QAT, exportado con NVIDIA ModelOpt); familia con variantes GGUF Q4_K_M e MLX 4-bit |
| Idiomas soportados | 28 idiomas (generación de títulos); no se detalla la lista completa |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (NVFP4, 49 shards, 17,67 GB) |

## Arquitectura y entrenamiento

El modelo parte de tencent/Hy-Memory-30B-A3B, un transformer con mezcla de expertos de 48 capas, 128 expertos enrutados con top-8 y un experto compartido. El ajuste `v2-clean-b3` se entrenó sobre 44.443 ejemplos limpios de licencias Apache-2.0 y ODC-By en cuatro flujos, con un 87,74 % de ejemplos no vistos respecto al checkpoint `b2`. El entrenamiento se realizó con `torchrun` en DDP sobre 4 GPU NVIDIA RTX PRO 4500 Blackwell con QAT NVFP4 nativo, en tres fases: `A2` (contexto largo de 16k, 100 pasos), `A2_32k` (QAT nativo a 32.768 tokens, 120 pasos) y `Phase B` (QAT sobre pesos fusionados, 360 pasos, con intercalado de 32k cada 8 pasos).

Los objetivos de entrenamiento se centraron en los modos `DEL_PLUS_SET`, `PARTIAL_DELETE_SET` y `TOKEN_LIMIT_EVICT`, en operaciones positivas con `reasoning_effort="none"`, en conversaciones de contexto largo de 16k–32k con múltiples profundidades, en `custom_valid_keys`, en 10 idiomas con bajo rendimiento previo y en escrituras de título no latinas. Se evaluó también una rama DPO anclada en RPO (`b3-dpo`), pero el checkpoint SFT `b3-sft` ganó 6–0 en las seis puertas de validación y es el liberado. El resultado final en validación fue `val_loss = 0.4004`, `val_b3 = 0.5460` y `val_32k = 0.8165`.

## Capacidades

- Operaciones de memoria de LibreChat: emisión de llamadas `set_memory(key, value)` y `delete_memory(key)` con cuerpo de asistente vacío en turnos de memoria.
- Generación de títulos de conversación en 28 idiomas, incluidos alfabetos no latinos.
- Protocolo multi-esfuerzo de razonamiento con seis niveles (`none`, `xlow`, `low`, `medium`, `high`, `xhigh`) mediante `chat_template_kwargs`.
- Nivel de esfuerzo de memorización (`memorization_effort`) en cinco grados (`none`, `low`, `medium`, `high`, `xhigh`) pasado en el system prompt.
- Soporte de múltiples esquemas de memoria de LibreChat: `default_6`, `librechat_docs_4`, `alt_valid_keys`, `custom_valid_keys` y `open_snake_case`.
- Razonamiento con etiquetas think en la salida, controlable por nivel de esfuerzo.
- Manejo de conversaciones de contexto largo (16k–32k) con múltiples profundidades y operaciones de borrado parcial.
- No soporta conversación general, generación libre de texto, código ni simulación de chat: su uso está restringido a los endpoints de memoria y título de LibreChat.

## Casos de uso

- Generación de datos sintéticos de memoria: el modelo produce pares de operaciones `set_memory`/`delete_memory` sobre conversaciones largas para alimentar el dataset librememo-v2-synth-factory y entrenar modelos posteriores de memoria.
- Endpoint de memoria de LibreChat en producción: se sirve en vLLM con `--tool-call-parser hy_v3` y el plugin `hy_v3_v2_reasoning_parser.py` para gestionar llamadas de memoria en conversaciones multi-turno con contexto de hasta 262.144 tokens.
- Endpoint de títulos de conversación: genera títulos cortos y con formato correcto en 28 idiomas, incluidos scripts no latinos, integrándose en el flujo de titulación de LibreChat.
- Evaluación de estrategias de borrado: al cubrir `PARTIAL_DELETE_SET` y `TOKEN_LIMIT_EVICT`, permite probar políticas de expulsión de memoria cuando se alcanza el límite de tokens.
- Pruebas de robustez multilingüe: sirve para validar el comportamiento de operaciones de memoria en los 10 idiomas con bajo rendimiento previo y en escrituras no latinas.
- Validación de esquemas de memoria personalizados: con soporte de `custom_valid_keys` y `open_snake_case`, se usa para comprobar la compatibilidad de claves de memoria definidas por el usuario.
- Despliegue en hardware Blackwell de gama consumer: al ocupar 17,67 GB en NVFP4, cabe en una RTX 5090 de 32 GB y permite ejecutar el teacher model localmente para generar datos.

## Benchmarks y rendimiento

Validación limpia de la puerta 6 sobre 500 muestras estratificadas no vistas, con contexto nativo de 262.144 tokens:

| Puerta | v1 baseline | v2-clean-b2 | v2-clean-b3 final | Delta (b3 vs b2) |
|---|---|---|---|---|
| gate_6a_zero_op | 89,81 % (141/157) | 93,06 % (134/144) | 88,89 % (128/144) | -4,17 % |
| gate_6b_tool_calls (exact match) | 54,49 % (91/167) | 63,12 % (101/160) | 68,12 % (109/160) | +5,00 % |
| gate_6c_reasoning_effort (6 niveles) | 100,0 % (500/500) | 99,40 % (497/500) | 99,80 % (499/500) | +0,40 % |
| gate_6d_titles (formato + script) | 91,48 % (161/176) | 93,88 % (184/196) | 97,96 % (192/196) | +4,08 % |
| gate_6e_long_prompt_q4 | 63,49 % (80/126) | 69,05 % (87/126) | 73,02 % (92/126) | +3,97 % |
| gate_6f_multilingual_non_en | 79,57 % (374/470) | 83,66 % (389/465) | 85,81 % (399/465) | +2,15 % |

Pérdidas de validación por fase: `A2` (16k, 100 pasos) `val_loss = 0,4080`, `val_b3 = 0,7353`, `val_32k = 1,0488`; `A2_32k` (120 pasos) `val_loss = 0,4281`, `val_b3 = 0,6572`, `val_32k = 0,8715`; `Phase B` (360 pasos) `val_loss = 0,4004`, `val_b3 = 0,5460`, `val_32k = 0,8165` (mejor 0,7875). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 17,67 GB de pesos en NVFP4; con caché KV en fp8 y contexto completo de 262.144 tokens el consumo crece notablemente, por lo que se recomienda hardware de 32 GB o más para contexto largo.
- GPU recomendadas: RTX 5090 (32 GB), RTX PRO Blackwell (32–96 GB), DGX Spark GB10 (128 GB), B200, H100 y A100; también Jetson Orin (64 GB) y RTX 4090 (24 GB) según la matriz del autor.
- Cabe en GPU consumer: sí, en RTX 5090 (32 GB) y RTX 4090 (24 GB) con decodificación FP4 Marlin; en Ampere, Ada y Hopper se usa FP4 Marlin, y en Blackwell CUTLASS FP4 nativo.
- Opciones de despliegue: vLLM con `--kv-cache-dtype fp8`, `--enable-prefix-caching`, `--enable-chunked-prefill`, `--enable-auto-tool-choice` y `--tool-call-parser hy_v3` más el plugin `hy_v3_v2_reasoning_parser.py`; variantes GGUF Q4_K_M para llama.cpp (`llama-server --jinja -fa on`) y MLX 4-bit para Apple Silicon (`mlx_lm.server`).
- Latencia y throughput estimados: no disponibles.
- Advertencia de servicio: no fijar topes de `max_tokens` en las peticiones, para permitir que el razonamiento y la respuesta se completen de forma natural.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hy-Memory-30B-A3B-LibreChat-NVFP4 (este) | 17,13 B totales, ~3 B activos | 262.144 | Memoria LibreChat y títulos, NVFP4 QAT | apache-2.0 | Hugging Face |
| tencent/Hy-Memory-30B-A3B (base) | 30 B totales, ~3 B activos | no disponible en la información | Modelo base de memoria | no disponible en la información | Hugging Face |
| Hy-Memory-30B-A3B-LibreChat-GGUF | mismo base | mismo base | Misma tarea, cuantización Q4_K_M | apache-2.0 | Hugging Face |
| Hy-Memory-30B-A3B-LibreChat-MLX-4bit | mismo base | mismo base | Misma tarea, MLX 4-bit (no verificado en Metal) | apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks comparativos frente a modelos de propósito general en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de chat ni de generación general: usarlo para conversación, código o simulación de chat produce salidas fuera de distribución.
- Entrenado estrictamente para emitir razonamiento con etiquetas think más llamadas de memoria o un título corto; no se debe emplear como asistente.
- La puerta `gate_6a_zero_op` retrocede un 4,17 % respecto a `b2` (de 93,06 % a 88,89 %), lo que indica una ligera pérdida en la detección de operaciones nulas.
- El exact match en llamadas de herramienta es del 68,12 %, por lo que persisten errores en la generación exacta de llamadas.
- La cobertura multilingüe se limita a 28 idiomas y no se detalla la lista completa; el rendimiento en idiomas fuera de ese conjunto no está garantizado.
- La cuantización NVFP4 exige motores y kernels específicos; en hardware sin soporte FP4 el rendimiento puede degradarse al usar rutas de decodificación alternativas.
- El autor advierte de no fijar topes de `max_tokens`, ya que truncar el razonamiento puede producir salidas inválidas.
- La variante MLX 4-bit de la familia está marcada como no verificada en Metal.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y los datos sintéticos derivados deben revisarse por separado.
- Riesgo de alucinación en claves de memoria no contempladas por los esquemas soportados; se recomienda validar contra `custom_valid_keys`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/arvedo/Hy-Memory-30B-A3B-LibreChat-NVFP4
- Modelo base: https://huggingface.co/tencent/Hy-Memory-30B-A3B
- Dataset de datos sintéticos: https://huggingface.co/datasets/arvedo/librememo-v2-synth-factory
- Variante GGUF: https://huggingface.co/arvedo/Hy-Memory-30B-A3B-LibreChat-GGUF
- Variante MLX 4-bit: https://huggingface.co/arvedo/Hy-Memory-30B-A3B-LibreChat-MLX-4bit
