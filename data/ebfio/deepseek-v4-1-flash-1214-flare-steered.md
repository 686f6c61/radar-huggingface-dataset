# ebfio/DeepSeek-V4.1-Flash-1214-FLARE-Steered

## Resumen

DeepSeek-V4.1-Flash-1214-FLARE-Steered es un paquete de runtime preparado por el usuario `ebfio` para el modelo base **DeepSeek-V4.1-Flash-1214** de DeepSeek AI. No se trata de un modelo entrenado desde cero, sino de una build específica para el runtime propietario **Flare** de NVIDIA (`hyperflare-inference`), con núcleos CUDA compilados para la arquitectura `gb202` (RTX PRO 6000 Blackwell, `SM120`) y grafos de ejecución capturados. El paquete añade un mecanismo de **steering de activaciones por petición** (`core_parameters.steering_scale` en `[0.0, 1.0]`) basado en el vector WARMIND v1.1 (`orth4c`), recomputado sobre el checkpoint `1214` mediante alineación de normas de fila entre checkpoints (V1b).

El modelo base es un MoE de `522B` parámetros con `188.8 GiB` de tablas Engram, modalidad texto + visión y una ventana de contexto de `1.048.576` tokens. La build está pensada para servir, con un único core cargado, tanto el comportamiento stock (`steering_scale = 0.0`) como el comportamiento steerado completo (`steering_scale = 1.0`) o cualquier valor continuo intermedio, de forma aislada por petición dentro del mismo batch de GPU. Es relevante ahora porque demuestra un patrón de despliegue con control de comportamiento a nivel de request sin recargar pesos, aunque con dependencias muy específicas de hardware y runtime.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) con tablas Engram; multimodal texto + visión |
| Parametros totales | 522B (modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | MXFP4 (tags del repo); cabezal draft MTP-7 en NVFP4 y cabezal Markov en FP8 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | Runtime cores propietarios de Flare (pesos preparados + kernels CUDA + grafos capturados); no compatible con safetensors/GGUF estándar |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de `522B` parámetros con tablas Engram de `188.8 GiB` y soporte multimodal (texto y visión). El paquete Flare incluye un perfil de compilación concreto: `max_concurrency = 32`, `prefill_chunk = 8192`, `expert_scale_compression = csf`, `row_shard_prefill`, `row_shard_attention`, `vocabulary_parallel_sampling`, `mla_compute_mode = bf16` y decodificación especulativa MTP-7 (cabezal draft en NVFP4, cabezal Markov en FP8). El runtime se distribuye como binario `x86_64` de `38.1 MiB` (solo glibc, sin dependencias de Python ni CUDA toolkit) sobre `NVIDIA/hyperflare-inference` (`main` @ `9ab3c99d`).

La innovación principal de esta build es el **steering de activaciones por petición**: el vector WARMIND v1.1 (`orth4c`) se recomputa sobre el checkpoint `1214` mediante alineación de normas de fila V1b y se aplica en tiempo de inferencia con un escalar continuo `steering_scale` en `[0.0, 1.0]`. Esto permite mezclar peticiones con distintos valores de steering dentro del mismo batch de GPU sin contaminación cruzada entre slots y con aislamiento de la caché de prefijos por escala. No se dispone de información sobre el dataset de entrenamiento, el número de tokens ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto y razonamiento en modo thinking y no-thinking (`chat_template_kwargs.enable_thinking`).
- Comprensión de imagen y texto (`pipeline_tag: image-text-to-text`).
- Ventana de contexto de `1.048.576` tokens, apta para documentos largos y conversaciones multi-turno extensas.
- Decodificación especulativa MTP-7 con cabezal draft NVFP4 y cabezal Markov FP8.
- Steering de comportamiento por petición mediante `core_parameters.steering_scale` en `[0.0, 1.0]`, con interpolación continua entre comportamiento stock y WARMIND v1.1 (`orth4c`).
- Servicio concurrente con `max_concurrency = 32` y aislamiento de caché de prefijos por escala de steering.
- API compatible con OpenAI (`/v1/chat/completions`, `/v1/models`) y uso desde el SDK de OpenAI o LiteLLM mediante `extra_body`.
- Capacidad de cálculo aritmético básico verificable en los ejemplos de la model card (por ejemplo, `37 * 43`).
- Soporte de tool calling y agentes: no disponible en la información proporcionada.

## Casos de uso

- **Servicio de chat multimodal con control de comportamiento por usuario**: el operador puede asignar `steering_scale = 0.0` a clientes que requieren la alineación original y `1.0` a clientes que prefieren el comportamiento WARMIND, dentro del mismo batch de GPU y sin recargar el core.
- **Evaluación A/B de alineación en producción**: al permitir valores continuos en `[0.0, 1.0]`, se pueden lanzar experimentos de calidad y seguridad entre el modelo stock y el steerado con la misma infraestructura y comparar métricas por escala.
- **Análisis de documentos largos**: con `1.048.576` tokens de contexto, el modelo puede procesar contratos, informes o repositorios completos en una sola petición, algo relevante para pipelines de extracción y resumen.
- **Asistencia sobre imágenes técnicas**: el soporte `image-text-to-text` permite describir diagramas, capturas de pantalla o figuras de papers y combinar la respuesta con razonamiento textual largo.
- **Backend OpenAI-compatible para aplicaciones existentes**: al exponer `/v1/chat/completions` y `/v1/models`, se puede integrar como drop-in en clientes que ya usan el SDK de OpenAI o LiteLLM, pasando el steering mediante `extra_body`.
- **Despliegue en clúster de 4× RTX PRO 6000 Blackwell**: el perfil `gb202` con `TP4` y `384 GiB` de GDDR7 está dimensionado para servir el modelo con `22.575.104` tokens de KV en GPU y `483 GiB` de paquete, adecuado para entornos on-premise con ese hardware.
- **Generación con modo thinking para tareas de razonamiento**: el parámetro `enable_thinking` permite activar o desactivar el modo de razonamiento según la latencia aceptable (no-thinking `384.7 ± 124.6 tok/s` frente a thinking e2e `334.5 tok/s`).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos de rendimiento son de inferencia en el perfil `gb202` (4× RTX PRO 6000 Blackwell, TP4):

| Metrica | Valor |
|---|---|
| Decodificacion single-stream, no-thinking (MTP-7, n=8) | 384.7 ± 124.6 tok/s (rango 262.3–602.1) |
| Decodificacion single-stream, thinking e2e | 334.5 tok/s (rango 220.3–452.6) |
| Capacidad KV en GPU | 22.575.104 tokens (75.2 GiB, 176.368 paginas/GPU, 5.342 slots de snapshot) |
| Tamano del paquete | 483 GiB (197 payloads) |
| Concurrencia maxima | 32 |

## Requisitos de hardware

- **GPU objetivo**: 4× NVIDIA RTX PRO 6000 Blackwell (`SM120`, `gb202`), `4 × 96 GiB = 384 GiB` GDDR7, sobre `x86_64`. El paquete está compilado específicamente para esta arquitectura.
- **VRAM**: el paquete completo ocupa `483 GiB` en disco; el KV en GPU consume `75.2 GiB` con la configuración de `22.575.104` tokens. Las tablas Engram (`188.8 GiB`) residen en RAM según la tabla de la model card.
- **Consumer GPU**: no cabe en GPUs de consumo (RTX 4090, etc.); requiere el clúster de 4× RTX PRO 6000 Blackwell o hardware equivalente con `SM120`.
- **Opciones de despliegue**: únicamente el runtime Flare (`NVIDIA/hyperflare-inference`), con el binario `x86_64` incluido en `bin/linux-x86_64/flare`. **Transformers, vLLM, SGLang y llama.cpp no pueden cargar estos ficheros.**
- **Latencia y throughput**: ver tabla de benchmarks; en no-thinking `384.7 ± 124.6 tok/s` y en thinking e2e `334.5 tok/s` en single-stream con MTP-7.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Runtime | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-FLARE-Steered (esta build) | 522B MoE + 188.8 GiB Engram | 1.048.576 | MIT | Flare (`gb202`, SM120) | Repo HF con rama `gb202` |
| DeepSeek-V4.1-Flash-1214 (base) | 522B MoE + 188.8 GiB Engram | 1.048.576 | no disponible en la info | Runtime estándar del modelo base | `deepseek-ai/DeepSeek-V4.1-Flash-1214` |
| WARMIND-1017 (v1.1 `orth4c`) | no disponible | no disponible | no disponible | Vector de steering | `jcartu/WARMIND-1017` |

No se dispone de datos de benchmarks comparativos ni de otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- **Compatibilidad de runtime**: los ficheros son runtime cores de Flare con kernels CUDA compilados para `SM120` y grafos capturados. No son cargables por Transformers, vLLM, SGLang ni llama.cpp. Solo funcionan en el hardware objetivo (`gb202`, 4× RTX PRO 6000 Blackwell).
- **Cambio incompatible en la API**: en `main` de `hyperflare-inference`, el parámetro heredado `steering_scale` a nivel superior (y `chat_template_kwargs.steering_scale`) se ignora silenciosamente y cae a `0.0`. Es obligatorio usar `core_parameters.steering_scale`. Los payloads inválidos (claves no declaradas, booleanos o cadenas) se rechazan con HTTP `400`.
- **Naturaleza "abliterated"**: el tag `abliterated` y el steering WARMIND implican que el comportamiento con `steering_scale > 0` se desvía de la alineación original del modelo base. En producción conviene validar calidad y seguridad por escala antes de exponerlo a usuarios finales.
- **Sesgos y alucinaciones**: no hay información publicada sobre sesgos ni tasas de alucinación de esta build. Al ser un modelo de `522B` con contexto de más de un millón de tokens, el riesgo de alucinación en contextos muy largos debe evaluarse empíricamente.
- **Idiomas**: no se especifican los idiomas soportados; no se puede asumir cobertura multilingüe sin verificación.
- **Licencia**: MIT para el paquete, pero la licencia del modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1214` no se detalla en la información disponible; conviene revisar los términos del modelo base antes de uso comercial.
- **Tamaño y coste**: `483 GiB` de paquete y `188.8 GiB` de tablas Engram en RAM implican requisitos de almacenamiento y memoria muy elevados, no aptos para entornos pequeños.
- **Reproducibilidad**: el repo incluye scripts de reproducción y verificación (`recipe/REPRODUCE.md`, `recipe/recompute_v1b_sidecar.py`, `recipe/verify_served_core.py`) y un `publisher.json` con fingerprint, pero la build depende de una versión concreta de `hyperflare-inference` (`9ab3c99d`).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ebfio/DeepSeek-V4.1-Flash-1214-FLARE-Steered
- Rama `gb202` del runtime core: https://huggingface.co/ebfio/DeepSeek-V4.1-Flash-1214-FLARE-Steered/tree/gb202
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Vector de steering WARMIND-1017: https://huggingface.co/jcartu/WARMIND-1017
- Runtime Flare (`NVIDIA/hyperflare-inference`): https://github.com/NVIDIA/hyperflare-inference
- Sidecar de steering V1b: https://huggingface.co/ebfio/DeepSeek-V4.1-Flash-1214-FLARE-Steered/tree/main/sidecar
- Scripts de reproducción: https://huggingface.co/ebfio/DeepSeek-V4.1-Flash-1214-FLARE-Steered/tree/main/recipe
- Binario `flare` para Linux `x86_64`: https://huggingface.co/ebfio/DeepSeek-V4.1-Flash-1214-FLARE-Steered/tree/main/bin/linux-x86_64
