# AtomicChat/ZAYA1.5-8B-Diffusion-Quantized

## Resumen

ZAYA1.5-8B-Diffusion-Quantized es una redistribución cuantizada del modelo ZAYA1.5-8B-Diffusion de Zyphra, publicada por AtomicChat. Se trata de un modelo de lenguaje de 8.000 millones de parámetros con arquitectura de mezcla de expertos (MoE) y un esquema de decodificación por difusión con cabezas de borrador (draft heads) para decodificación especulativa en un solo paso. AtomicChat ofrece dos variantes cuantizadas: FP8 (E4M3 con bloques de 128 × 128) e INT4 con granularidad de grupo de 32, ambas en formato safetensors y pensadas para servirse con vLLM.

La relevancia de esta ficha radica en que cuantiza únicamente las proyecciones de los expertos enrutados de las 40 capas del modelo, manteniendo las cabezas de borrador originales en BF16 para preservar la calidad de la decodificación especulativa. Según las mediciones del autor, INT4 g32 reduce el almacenamiento de pesos un 61 % frente a BF16 y decodifica un 46 % más rápido en una H100 PCIe, con una precisión en GSM8K idéntica a la referencia (206/256).

El modelo base resuelve el problema de generar texto con un paradigma de difusión en lugar de decodificación autorregresiva pura, lo que permite aprovechar el paralelismo de tokens y la verificación causal. La licencia Apache 2.0 facilita su adopción comercial, aunque la información sobre idiomas, contexto y datos de entrenamiento del modelo base no está disponible en la documentación proporcionada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE con decodificación por difusión y cabezas de borrador para decodificación especulativa |
| Parámetros totales | 8.000 millones (8B) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (el ejemplo de servicio usa `--max-model-len 8192`) |
| Tipos de cuantización | FP8 (E4M3, bloques 128 × 128, activaciones dinámicas) e INT4 con grupo de 32 (g32); se menciona INT4 g128 como experimento |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repositorio de 16,0 GB con subcarpetas `fp8/` e `int4g32/`) |

## Arquitectura y entrenamiento

El modelo base ZAYA1.5-8B-Diffusion emplea una arquitectura de mezcla de expertos (MoE) con 40 capas, sobre la que se aplica un esquema de decodificación por difusión. En lugar de generar tokens de forma estrictamente autorregresiva, el modelo utiliza cabezas de borrador que proponen varios tokens candidatos en un solo paso hacia adelante, y un verificador causal valida esas propuestas. El resultado es una decodificación especulativa con una media de entre 2,78 y 2,92 borradores aceptados por pasada según la variante cuantizada.

La cuantización de AtomicChat se aplica exclusivamente a las proyecciones de los expertos enrutados en las 40 capas. La variante FP8 usa pesos E4M3 con bloques de 128 × 128 y activaciones dinámicas; la variante INT4 usa grupos de 32. Ambas conservan las cabezas de borrador originales en BF16 para no degradar la ruta de propuesta. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en la documentación proporcionada.

## Capacidades

- Generación de texto con paradigma de difusión y verificación causal.
- Razonamiento matemático: obtiene 206/256 en GSM8K con las variantes BF16, FP8 e INT4 g32.
- Decodificación especulativa integrada mediante cabezas de borrador (2,78–2,92 borradores aceptados por pasada).
- Soporte de tool calling y function calling en vLLM (`--enable-auto-tool-choice --tool-call-parser zaya`).
- Soporte de parser de razonamiento (`--reasoning-parser zaya`), lo que sugiere modo de razonamiento con etiquetas think.
- Capacidades multilingües: no disponible.
- Capacidades de visión o audio: no disponible.

## Casos de uso

- Servicio de generación de texto de baja latencia: con INT4 g32 se alcanzan 569 tokens/s en decodificación de una sola petición en una H100 PCIe, adecuado para asistentes interactivos donde la latencia por token es crítica.
- Despliegue en GPU de gama alta con VRAM ajustada: FP8 requiere 15,72 GiB de VRAM lista y INT4 g32 12,51 GiB, lo que permite ejecutar el modelo en tarjetas de 16 GB o 24 GB con margen para caché KV.
- Razonamiento matemático y resolución de problemas: el rendimiento en GSM8K (206/256) lo hace apto para tutoría automática, verificación de ejercicios y generación de soluciones paso a paso.
- Integración en pipelines con tool calling: el soporte de `--tool-call-parser zaya` en vLLM permite conectar el modelo a APIs externas, bases de datos o calculadoras dentro de flujos de agentes.
- Procesamiento por lotes de alto rendimiento: con 4.251 tokens/s en modo batch (INT4 g32), es adecuado para tareas de generación masiva como resumen de documentos o clasificación a escala.
- Experimentación con decodificación por difusión: sirve como banco de pruebas para investigadores que quieran comparar decodificación especulativa frente a autorregresiva con un modelo de 8B y licencia permisiva.
- Atención al cliente automatizada: la ventana de servicio de ejemplo es de 8.192 tokens, suficiente para conversaciones multi-turno con historial moderado.

## Benchmarks y rendimiento

Mediciones del autor en una NVIDIA H100 PCIe:

| Checkpoint | Pesos (GB) | VRAM lista (GiB) | GSM8K | Δ vs BF16 (pp) | Decode tok/s | Batch tok/s | Borradores aceptados/pasada |
|---|---:|---:|---:|---:|---:|---:|---:|
| BF16 (referencia) | 19,02 | 23,20 | 206/256 | — | 391 | 3.098 | 2,87 |
| FP8 | 10,97 | 15,72 | 205/256 | -0,39 [-5,08, +4,30] | 481 | 3.712 | 2,78 |
| INT4 g32 | 7,45 | 12,51 | 206/256 | +0,00 [-4,30, +4,69] | 569 | 4.251 | 2,83 |
| INT4 g128 (experimento) | 7,07 | 12,08 | 181/256 | -9,77 [-15,23, -4,69] | 610 | 4.416 | 2,92 |
| FP8 + cabezas borrador FP8 (opción en runtime) | 10,97 | 14,91 | 200/256 | -2,34 [-7,03, +2,34] | 480 | 3.620 | 2,83 |

Métricas de logits del verificador frente a BF16 (5.748 posiciones, 32 preguntas GSM8K):

| Checkpoint | Acuerdo top-1 | KL media | KL p99 | PPL con teacher forcing |
|---|---:|---:|---:|---:|
| BF16 | 100,00 % | 0,00000 | 0,00000 | 14,41 |
| FP8 | 94,66 % | 0,02292 | 0,24933 | 14,38 |
| INT4 g32 | 90,05 % | 0,08890 | 0,84988 | 14,64 |
| INT4 g128 | 87,75 % | 0,12810 | 1,15784 | 15,63 |

## Requisitos de hardware

- VRAM estimada para inferencia: 23,20 GiB (BF16), 15,72 GiB (FP8), 12,51 GiB (INT4 g32), 12,08 GiB (INT4 g128).
- GPU recomendadas: NVIDIA H100 PCIe (plataforma de referencia del benchmark); cualquier GPU con al menos 16 GB de VRAM para FP8 y 12,5 GB para INT4 g32.
- Cabe en GPU de consumo: sí, INT4 g32 (12,51 GiB) encaja en tarjetas de 16 GB como RTX 4080/4090; FP8 requiere 16 GB o más.
- Opciones de despliegue: vLLM con imagen CUDA fijada (`vllm/vllm-openai@sha256:f217c838...`); el autor no documenta llama.cpp, Ollama ni TGI para estas variantes.
- Latencia y throughput: 569 tok/s en decodificación de una petición y 4.251 tok/s en batch con INT4 g32 en H100 PCIe; 481 y 3.712 tok/s con FP8.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | GSM8K | Licencia | Formato |
|---|---|---|---|---|---|
| ZAYA1.5-8B-Diffusion BF16 (base) | 8B MoE | no disponible | 206/256 | Apache 2.0 | safetensors |
| ZAYA1.5-8B-Diffusion FP8 (esta ficha) | 8B MoE | no disponible | 205/256 | Apache 2.0 | safetensors |
| ZAYA1.5-8B-Diffusion INT4 g32 (esta ficha) | 8B MoE | no disponible | 206/256 | Apache 2.0 | safetensors |
| INT4 g128 (experimento) | 8B MoE | no disponible | 181/256 | Apache 2.0 | safetensors |

No se dispone de datos de benchmarks de modelos alternativos de otros autores en la información proporcionada, por lo que la comparativa se limita a las variantes del propio modelo.

## Limitaciones y advertencias

- La cuantización INT4 g32 reduce el acuerdo top-1 con BF16 al 90,05 % y eleva la KL media a 0,08890, lo que puede afectar a tareas sensibles a la distribución de probabilidad.
- INT4 g128 pierde 25 problemas en GSM8K frente a g32 (181 vs 206) y no se recomienda para producción.
- La opción de cabezas de borrador en FP8 reduce la precisión en GSM8K a 200/256 (-2,34 pp), por lo que conviene mantener las cabezas en BF16.
- No se dispone de información sobre sesgos, idiomas soportados ni riesgos de alucinación específicos del modelo base.
- La longitud de contexto no está documentada; el ejemplo de servicio fija `--max-model-len 8192`, que puede no ser el máximo real del modelo.
- El despliegue requiere una imagen de vLLM fijada por hash y configuración específica (`--speculative-config '{"method":"single_forward"}'`); otras versiones pueden no soportar el método de decodificación.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base Zyphra antes de un uso comercial a gran escala.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria independiente de los resultados.

## Enlaces

- Repositorio cuantizado: https://huggingface.co/AtomicChat/ZAYA1.5-8B-Diffusion-Quantized
- Modelo base: https://huggingface.co/Zyphra/ZAYA1.5-8B-Diffusion
- Carpeta INT4 g32: https://huggingface.co/AtomicChat/ZAYA1.5-8B-Diffusion-Quantized/tree/main/int4g32
- Carpeta FP8: https://huggingface.co/AtomicChat/ZAYA1.5-8B-Diffusion-Quantized/tree/main/fp8
- Métricas completas: https://huggingface.co/AtomicChat/ZAYA1.5-8B-Diffusion-Quantized/blob/main/metrics.json
- Métricas KL: https://huggingface.co/AtomicChat/ZAYA1.5-8B-Diffusion-Quantized/blob/main/kld-metrics.json
- Atomic Chat: https://atomic.chat/
- GitHub de Atomic Chat: https://github.com/AtomicBot-ai/Atomic-Chat
- Discord: https://discord.gg/8wGSsvmg4V
- X: https://x.com/atomic_chat_hq
- Perfil de AtomicChat en Hugging Face: https://huggingface.co/AtomicChat
