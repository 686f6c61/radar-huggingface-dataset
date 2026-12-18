# ebfio/DeepSeek-V4.1-Flash-1214-FLARE-Steered

## Resumen
DeepSeek-V4.1-Flash-1214-FLARE-Steered es un paquete de runtime preparado por el usuario `ebfio` para el modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1214`, un transformer MoE de 522B de parámetros con capacidad de texto y visión, un contexto de 1.048.576 tokens y tablas Engram de 188,8 GiB. El paquete no contiene pesos en formato estándar (safetensors o GGUF), sino núcleos de ejecución Flare con pesos preparados, kernels CUDA compilados para arquitecturas específicas y grafos de ejecución capturados.

La característica diferencial es la integración nativa de activation steering por petición: permite servir tanto el comportamiento original del modelo (`steering_scale = 0.0`) como una versión "steered" con WARMIND v1.1 (`orth4c`) a escala 1.0, o cualquier valor continuo intermedio, sin recargar el modelo y con aislamiento de caché de prefijo por escala. Está orientado a hardware NVIDIA Blackwell SM120 (RTX PRO 6000), con un paquete de 483 GiB distribuido en la rama `gb202`.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (según el modelo base DeepSeek-V4.1-Flash-1214) |
| Parámetros totales | 522B (modelo base) |
| Parámetros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantización | MXFP4 (mencionado en tags); draft head `nvfp4`, Markov head `fp8` en MTP-7 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | Núcleos Flare propietarios (no safetensors, no GGUF, no cargable por Transformers, vLLM, SGLang ni llama.cpp) |

## Arquitectura y entrenamiento
El modelo subyacente es un transformer MoE de 522B parámetros con extensión multimodal (texto y visión) y ventana de contexto de 1.048.576 tokens, complementado por tablas Engram de 188,8 GiB que residen en RAM. El paquete Flare añade sobre el modelo base una capa de steering de activaciones calculada mediante alineación de normas de fila entre checkpoints (V1b) y aplicada en tiempo de ejecución por petición mediante el parámetro `core_parameters.steering_scale` en el rango `0.0..1.0`.

El runtime emplea decodificación especulativa MTP-7 (Multi-Token Prediction con 7 tokens de borrador), con draft head en `nvfp4` y Markov head en `fp8`. El perfil de compilación para `gb202` incluye `max_concurrency = 32`, `prefill_chunk = 8192`, compresión de escala de expertos `csf`, sharding de filas en prefill y atención, muestreo con vocabulario paralelo y modo de cómputo MLA en `bf16`. No se han detallado en la información disponible los datos de entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO) del modelo base.

## Capacidades
- Generación de texto y razonamiento en modo con y sin "thinking" (controlable mediante `chat_template_kwargs.enable_thinking`).
- Procesamiento de imagen y texto (pipeline `image-text-to-text`).
- Contexto extremadamente largo de 1.048.576 tokens, apto para documentos y conversaciones extensas.
- Activation steering continuo por petición (`steering_scale` de 0.0 a 1.0) con aislamiento de caché de prefijo por escala y sin contaminación entre peticiones dentro del mismo batch.
- Decodificación especulativa MTP-7 para acelerar la generación.
- Compatibilidad con la API de OpenAI (`/v1/chat/completions`) y con el SDK de Python de OpenAI y LiteLLM mediante `extra_body`.
- Modo "abliterated" y "steered" mediante WARMIND v1.1 (`orth4c`), que modifica el comportamiento alineado del modelo base.
- Soporte de concurrencia de hasta 32 peticiones simultáneas y capacidad de KV en GPU de 22.575.104 tokens.

## Casos de uso
- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno de gran extensión gracias a su ventana de 1.048.576 tokens y a una caché KV de 22,5 millones de tokens en GPU, manteniendo contexto de historiales largos sin truncado.
- Análisis de documentos extensos: procesamiento de contratos, informes técnicos o expedientes completos en una sola pasada, con capacidad multimodal para extraer información de imágenes y tablas escaneadas.
- Generación de código en producción: integración en pipelines de CI/CD mediante la API compatible con OpenAI, con modo thinking para razonamiento complejo y modo no-thinking para respuestas rápidas.
- Investigación sobre alineación y steering: el parámetro `steering_scale` continuo permite estudiar el efecto de la intervención de activaciones sobre el comportamiento del modelo sin recargar pesos, útil para experimentos de interpretabilidad y seguridad.
- Servicio de inferencia de alto rendimiento: con 4× RTX PRO 6000 Blackwell se alcanzan 384,7 tok/s en decodificación de un solo stream sin thinking y 334,5 tok/s en modo thinking end-to-end, adecuado para despliegues con SLA estrictos.
- Evaluación comparativa de comportamientos alineados frente a "abliterated": el mismo núcleo sirve ambas variantes, permitiendo experimentos A/B en producción con aislamiento de caché por escala.
- Procesamiento de imágenes y texto combinados: descripción de imágenes, respuesta a preguntas visuales y generación de texto condicionada por contenido visual.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. Los únicos datos de rendimiento proporcionados son de inferencia:

| Métrica | Valor |
|---|---|
| Decodificación single-stream (MTP-7, n=8, sin thinking) | 384,7 ± 124,6 tok/s (rango 262,3–602,1) |
| Decodificación thinking end-to-end | 334,5 tok/s (rango 220,3–452,6) |
| Capacidad KV en GPU | 22.575.104 tokens (75,2 GiB, 176.368 páginas/GPU, 5.342 slots de snapshot) |
| Concurrencia máxima | 32 |
| Tamaño del paquete | 483 GiB (197 payloads) |

## Requisitos de hardware
- VRAM estimada: el paquete completo ocupa 483 GiB y está diseñado para 4× NVIDIA RTX PRO 6000 Blackwell (SM120, 4 × 96 GiB = 384 GiB GDDR7). Las tablas Engram de 188,8 GiB residen en RAM del sistema.
- GPU recomendadas: 4× RTX PRO 6000 Blackwell (SM120) en configuración TP4. No se ha documentado compatibilidad con A100, H100 ni otras arquitecturas.
- No cabe en GPU de consumo convencional (RTX 4090, etc.); requiere el hardware Blackwell de 96 GiB por tarjeta.
- Opciones de despliegue: runtime Flare de NVIDIA (`NVIDIA/hyperflare-inference`, main @ `9ab3c99d`), con binario Linux `x86_64` precompilado de 38,1 MiB (solo glibc, sin dependencias de Python ni CUDA toolkit). No es compatible con vLLM, SGLang, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 384,7 tok/s sin thinking y 334,5 tok/s con thinking end-to-end en TP4 con MTP-7.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato / despliegue |
|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-FLARE-Steered | 522B (base) | 1.048.576 | MIT | Núcleos Flare (runtime propietario) |
| DeepSeek-V4.1-Flash-1214 (base) | 522B | 1.048.576 | no disponible | Pesos estándar del modelo base |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible |

La única comparación directa disponible es con el modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1214`, del que este paquete es una preparación de runtime con steering añadido. No se dispone de información sobre otros modelos comparables en la documentación proporcionada.

## Limitaciones y advertencias
- El paquete Flare no es cargable por Transformers, vLLM, SGLang ni llama.cpp; requiere el runtime `hyperflare-inference` y hardware Blackwell SM120 específico.
- La variante "abliterated" y el steering WARMIND modifican el comportamiento alineado del modelo base; su uso en producción debe evaluarse con cuidado por posibles efectos en seguridad y calidad de las respuestas.
- Diferencia crítica de API: en upstream `main`, el parámetro heredado `"steering_scale": 1.0` a nivel superior se ignora silenciosamente y cae a 0.0 (comportamiento stock). Es obligatorio usar `"core_parameters": {"steering_scale": ...}`. Las cargas inválidas se rechazan con HTTP 400.
- El modelo base es de 522B parámetros con tablas Engram de 188,8 GiB; los requisitos de memoria son muy elevados y no aptos para entornos de consumo.
- No se han documentado los idiomas soportados ni los datos de entrenamiento del modelo base.
- Riesgo de alucinación inherente a modelos de lenguaje de gran escala; no se han publicado evaluaciones de benchmarks en la información disponible.
- La licencia MIT del paquete no necesariamente cubre las restricciones del modelo base subyacente; conviene verificar las condiciones del modelo `deepseek-ai/DeepSeek-V4.1-Flash-1214` antes de uso comercial.

## Enlaces
- [Hugging Face: ebfio/DeepSeek-V4.1-Flash-1214-FLARE-Steered](https://huggingface.co/ebfio/DeepSeek-V4.1-Flash-1214-FLARE-Steered)
- [Rama gb202 del paquete](https://huggingface.co/ebfio/DeepSeek-V4.1-Flash-1214-FLARE-Steered/tree/gb202)
- [Modelo base: deepseek-ai/DeepSeek-V4.1-Flash-1214](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214)
- [WARMIND-1017](https://huggingface.co/jcartu/WARMIND-1017)
- [NVIDIA/hyperflare-inference](https://github.com/NVIDIA/hyperflare-inference)
- [PR #961 de hyperflare-inference](https://github.com/NVIDIA/hyperflare-inference/pull/961)
- [PR #970 de hyperflare-inference](https://github.com/NVIDIA/hyperflare-inference/pull/970)
- [Script de reproducción](https://huggingface.co/ebfio/DeepSeek-V4.1-Flash-1214-FLARE-Steered/blob/main/recipe/REPRODUCE.md)
- [Script de recomputación del sidecar V1b](https://huggingface.co/ebfio/DeepSeek-V4.1-Flash-1214-FLARE-Steered/blob/main/recipe/recompute_v1b_sidecar.py)
- [Script de verificación del núcleo servido](https://huggingface.co/ebfio/DeepSeek-V4.1-Flash-1214-FLARE-Steered/blob/main/recipe/verify_served_core.py)
- [Binario flare Linux x86_64](https://huggingface.co/ebfio/DeepSeek-V4.1-Flash-1214-FLARE-Steered/blob/main/bin/linux-x86_64/flare)
