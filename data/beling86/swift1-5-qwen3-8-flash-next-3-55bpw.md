# Beling86/Swift1.5-Qwen3.8-Flash-Next-3.55BPW

## Resumen

`Beling86/Swift1.5-Qwen3.8-Flash-Next-3.55BPW` es una cuantización de precisión mixta (alrededor de 3,55 bits por peso de media) del modelo `ukisai/Swift1.5-Qwen3.8-Flash-Next`, un transformer de tipo MoE con 512 expertos enrutados y arquitectura híbrida que combina capas de atención lineal (`GatedDeltaNet`) con atención clásica (`QSA`). La publica el usuario Beling86 en Hugging Face bajo licencia Apache 2.0, y está pensada para servir el modelo en GPU de 64 GiB (Ampere `sm80`, Ada `sm89`, Hopper `sm90`) con vLLM.

El objetivo de esta variante es reducir el peso en GPU a unos 52,0 GiB de pesos no-PLE, manteniendo los shards FP8 de PLE (47,7 GiB) en SSD y con capacidad para más de tres ventanas de caché KV FP8 de 262k tokens. Para lograrlo se aplica AutoRound 0.16.1 (`SignRoundV2 + NeUQI`) con un esquema de precisión por capas: W4/W3 en los expertos enrutados, W8 en atención, expertos compartidos y capas densas, y BF16/FP8 en embeddings, `lm_head`, normas y routers.

Su relevancia práctica es que permite ejecutar un modelo MoE grande de contexto largo en hardware de 64 GiB sin perder demasiada fidelidad respecto al BF16: el autor reporta una divergencia KL media de 0,087 y una tasa de coincidencia top-1 del 92,7 % frente al profesor BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido (512 expertos enrutados, `GatedDeltaNet` / atención lineal y `QSA` / self-attention) |
| Parametros totales | No disponible (el recuento de parámetros del repo no está verificado; no se infiere del tamaño de los pesos) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible en la model card; el autor menciona capacidad para más de 3 ventanas de caché KV FP8 de 262k tokens en vLLM |
| Tipos de cuantizacion | Precisión mixta AutoRound: W4 group 128 (capas 45-47), W3 group 64 (capas 01, 03, 42-44), W3 group 128 (resto de expertos enrutados), W8 group 128 en `shared_experts`, `GatedDeltaNet` y `QSA`; BF16/FP8 preservados en `embed_tokens`, `lm_head`, normas, routers, hyper-connections y PLE FP8 |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, formato `auto_round:auto_gptq` (compatible con GPTQ/Marlin/vLLM) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 512 expertos enrutados por capa y una mezcla de mecanismos de atención: capas `GatedDeltaNet` (atención lineal) y capas `QSA` (self-attention), además de expertos compartidos (`shared_experts`) y un módulo PLE (probablemente "parallel linear experts" o similar, aunque la model card no lo desarrolla). Esta combinación híbrida busca reducir el coste de atención en contextos muy largos manteniendo capacidad expresiva en las capas de atención completa.

El proceso de cuantización usa AutoRound 0.16.1 con las técnicas `SignRoundV2` y `NeUQI`, 500 iteraciones, 256 muestras de calibración empaquetadas de 2048 tokens, tamaño de batch 8 y un `WrapperGroupedMoE` nativo en 3D. El esquema de precisión es asimétrico por tipo de capa: los expertos enrutados van en W3/W4 según la sensibilidad de la capa, mientras que atención, expertos compartidos y capas densas se mantienen en W8 para preservar calidad. Los embeddings, `lm_head`, normas, routers, hyper-connections y el módulo PLE se conservan en BF16 o FP8. El módulo PLE (47,7 GiB) se puede descargar a SSD mediante `--additional-config '{"ple_ssd_offload":true}'` en vLLM, lo que permite que los pesos residentes en GPU bajen a 52,0 GiB. La model card indica "Zero W2" (ningún tensor en 2 bits) y "No MTP" (sin multi-token prediction).

## Capacidades

- Generación de texto en dominios generales, código, matemáticas, chat y prosa (el autor evalúa fidelidad en estas cinco categorías).
- Razonamiento multi-paso y conversaciones multi-turno, aunque la model card no detalla explícitamente modos de "thinking" ni etiquetas think.
- Soporte de contexto largo: el diseño de caché KV FP8 en vLLM permite más de tres ventanas de 262k tokens.
- Capacidad MoE con 512 expertos enrutados, lo que sugiere buen rendimiento en tareas diversas sin aumentar el coste de activación.
- Compatibilidad con vLLM y con kernels GPTQ/Marlin, lo que facilita el despliegue en producción.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling / function calling: no disponible explícitamente en la model card.
- Visión, audio u otras modalidades: no disponibles.

## Casos de uso

- Despliegue en GPU de 64 GiB con contexto largo: el modelo cabe en una A100 80GB, H100 80GB o L40S 48GB (con PLE en SSD) y permite servir conversaciones de hasta 262k tokens con caché KV FP8, útil para análisis de documentos extensos o agentes con memoria larga.
- Generación de código en producción: la fidelidad reportada en código es alta (KL media 0,072, coincidencia top-1 del 96,2 % frente a BF16), lo que lo hace adecuado para asistentes de programación integrados en IDE o pipelines de CI/CD con vLLM.
- Razonamiento matemático asistido: con KL media de 0,052 y top-1 del 95,0 % en matemáticas, puede usarse en tutores o sistemas de resolución de problemas paso a paso.
- Atención al cliente automatizada: el contexto largo y la naturaleza MoE permiten gestionar conversaciones multi-turno con historial extenso y documentación de soporte adjunta.
- Análisis de repositorios y bases de código: la combinación de contexto largo y buena fidelidad en código permite resumir, revisar y explicar proyectos completos en una sola pasada.
- Investigación y evaluación de cuantizaciones: este checkpoint sirve como referencia para estudiar el impacto de AutoRound con precisión mixta W3/W4/W8 en modelos MoE grandes, comparando KL y perplejidad frente al BF16.
- Servicio de chat general con coste reducido: al mantener los pesos en GPU por debajo de 52 GiB, se puede compartir una GPU de 64 GiB entre el modelo y otros servicios, con perplejidad en chat de 7,122 a 7,543 frente a BF16.

## Benchmarks y rendimiento

La model card no incluye benchmarks estándar (MMLU, HumanEval, GSM8K), pero sí métricas de fidelidad de la cuantización frente al profesor BF16 con PLE activo:

| Dominio | KL media | KL mediana | KL P99 | Coincidencia top-1 | PPL (BF16 → cuantizado) |
|---|---:|---:|---:|---:|---:|
| Global | 0,087 ± 0,0023 | 0,0054 | 1,47 | 92,7 % | 3,331 → 3,469 |
| Código | 0,072 | 0,00012 | 1,40 | 96,2 % | 1,691 → 1,738 |
| Matemáticas | 0,052 | 0,0016 | 0,99 | 95,0 % | 2,280 → 2,307 |
| Chat | 0,079 | 0,0165 | 1,08 | 90,5 % | 7,122 → 7,543 |
| Prosa | 0,171 | 0,0044 | 2,49 | 91,1 % | 1,869 → 1,966 |

El autor indica además una reducción del 19,0 % en KL media respecto a `Qwen3.8-Flash-Next-3.55BPW-MTP`.

## Requisitos de hardware

- VRAM estimada: 52,0 GiB de pesos no-PLE en GPU; los 47,7 GiB de PLE FP8 pueden residir en SSD con `ple_ssd_offload`. La caché KV FP8 adicional depende del contexto, pero el diseño apunta a más de 3 ventanas de 262k tokens en 64 GiB.
- GPU recomendadas: Ampere `sm80` (A100 80GB), Ada `sm89` (L40S 48GB con PLE en SSD, o RTX 6000 Ada 48GB), Hopper `sm90` (H100 80GB). El autor menciona explícitamente GPU de 64 GiB.
- GPU de consumo: no cabe en RTX 4090 (24 GiB) ni en GPUs de 32 GiB; requiere al menos 48-64 GiB o descarga de PLE a SSD.
- Opciones de despliegue: vLLM con kernels GPTQ/Marlin y configuración `ple_ssd_offload`; compatible con el formato `auto_round:auto_gptq`. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Beling86/Swift1.5-Qwen3.8-Flash-Next-3.55BPW` | No disponible (MoE 512 expertos) | Más de 3×262k tokens (caché KV FP8) | KL media 0,087 vs BF16; top-1 92,7 % | Apache 2.0 | Hugging Face, safetensors |
| `ukisai/Swift1.5-Qwen3.8-Flash-Next` (BF16) | No disponible | No disponible | Referencia BF16 del cuantizado | Apache 2.0 | Hugging Face |
| `Beling86/Qwen3.8-Flash-Next-3.55BPW-MTP` | No disponible | No disponible | KL media 19,0 % superior según el autor | No disponible | Hugging Face |

No se dispone de datos de benchmarks estándar ni de parámetros para una comparación más amplia con modelos de la misma categoría.

## Limitaciones y advertencias

- La cuantización introduce pérdida de fidelidad: la KL media global es 0,087 y la perplejidad en chat sube de 7,122 a 7,543, lo que puede afectar a tareas sensibles a matices.
- La prosa es el dominio con mayor divergencia (KL media 0,171, P99 2,49), por lo que la generación literaria o creativa puede degradarse más que código o matemáticas.
- No hay datos de sesgos, alucinación ni evaluación multilingüe en la información disponible.
- El modelo requiere hardware de gama alta (64 GiB o descarga de PLE a SSD); no es apto para GPUs de consumo.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar la licencia y condiciones del modelo base `ukisai/Swift1.5-Qwen3.8-Flash-Next`.
- El recuento de parámetros del repositorio no está verificado; no se debe inferir el tamaño del modelo a partir del tamaño de los pesos.
- La model card no documenta soporte explícito de tool calling, agentes o modos de razonamiento, por lo que su uso en esos escenarios requiere validación previa.

## Enlaces

- Hugging Face: https://huggingface.co/Beling86/Swift1.5-Qwen3.8-Flash-Next-3.55BPW
- Modelo base: https://huggingface.co/ukisai/Swift1.5-Qwen3.8-Flash-Next
- Variante MTP comparada: https://huggingface.co/Beling86/Qwen3.8-Flash-Next-3.55BPW-MTP
