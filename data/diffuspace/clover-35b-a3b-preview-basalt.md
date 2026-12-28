# Diffuspace/Clover-35B-A3B-Preview-Basalt

## Resumen

Clover-35B-A3B-Preview-Basalt es la versión cuantizada en NVFP4 de Clover-35B-A3B-Preview, un modelo de generación de texto de tipo mezcla de expertos (MoE) desarrollado por DiffuSpace. El modelo tiene 35.000 millones de parámetros totales con aproximadamente 3.000 millones activos por token y una ventana de contexto de 128K tokens. Esta variante está empaquetada en formato `.basalt` (19,77 GiB, unos 21,23 GB) para el motor de inferencia Basalt, orientado exclusivamente a GPU NVIDIA Blackwell.

Su interés técnico reside en que incluye los pesos de difusión por bloques (block diffusion), lo que permite al modelo autoconsultarse y generar borradores de siete tokens de forma especulativa sin necesitar un modelo draft independiente. El resultado medido en una DGX Spark (GB10) es una aceleración de la decodificación de hasta 2,8 veces en salida estructurada (de 61,9 a 175,3 tokens por segundo).

Es relevante ahora porque muestra cómo los modelos MoE de 35B pueden desplegarse en hardware de consumo o estaciones compactas con cuantización de 4 bits, al tiempo que incorporan técnicas de decodificación especulativa y contexto largo, un patrón predominante en la línea de trabajo de modelos abiertos de finales de 2026.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE con block diffusion para autoborrador especulativo |
| Parámetros totales | 35.000 millones |
| Parámetros activos | ~3.000 millones por token |
| Longitud de contexto | 128K tokens (128.000) |
| Tipos de cuantización | NVFP4 (expertos), capas densas en 8 bits, cabeza de salida en FP8 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.basalt` (NVFP4, 19,77 GiB) |

## Arquitectura y entrenamiento

Clover es un modelo MoE de 35B parámetros con una activación aproximada de 3B por token, derivado de Qwen3.6-35B-A3B según la model card. La capa de difusión por bloques permite que el propio modelo genere propuestas de siete tokens a la vez y las verifique con su decodificación convencional, actuando como borrador de sí mismo (self-speculative decoding) sin dependencias externas.

Esta versión concreta no vuelve a entrenar el modelo: aplica cuantización NVFP4 a los expertos, cuantiza capas densas a 8 bits y la cabeza de salida a FP8. No hay datos del proceso de entrenamiento (número de tokens, dataset, RLHF/DPO) en la información disponible.

## Capacidades

- Generación de texto y conversación multi-turno con ventana de 128K tokens.
- Razonamiento y composición textual prosaica; la model card menciona salida estructurada.
- Soporte de decodificación especulativa por autoborrador (seven tokens por iteración) activada por defecto en Basalt, desactivable con `"spec": 0`.
- Servidor compatible con la API de OpenAI (`/v1/chat/completions`).
- Penalizaciones `presence_penalty` y `repetition_penalty` disponibles a nivel de petición.
- No se documentan capacidades multimodales, visión, audio ni tool calling en la model card.

## Casos de uso

- **Generación de código y salida estructurada en producción**: la aceleración especulativa del autoborrador (hasta 175,3 tps en DGX Spark) la hace adecuada para endpoints de generación con esquemas JSON o completación de código en pipelines de CI/CD.
- **Chat multi-turno de atención al cliente**: con 128K de contexto, el modelo mantiene hilos largos con historial extenso; Basalt expone una API compatible con OpenAI que simplifica la integración con clientes existentes.
- **Procesamiento de documentos largos**: informes, contratos o repositorios completos caben en la ventana de 131.072 tokens si la memoria lo permite (el ejemplo de configuración parte de 32.768 y sugiere subir hasta 131.072).
- **Análisis y resumen en lote con vLLM-like throughput**: en Basalt, el autoborrador se desactiva por encima de 8 peticiones concurrentes, por lo que un despliegue secuencial o de baja concurrencia es donde más rinde.
- **Evaluación de cuantización en investigación**: al incluir métricas de fidelidad respecto a BF16 (KL 0,0253; 95,52% de mismo top token), sirve como caso de estudio reproducible para comparar NVFP4 frente a FP16/INT8.
- **Asistentes de razonamiento y corrección iterativa**: el modelo puede usarse en bucles de generación-verificación; no obstante, la model card advierte de los controles de longitud y "think" propios de Clover (`dllm_length_penalty`, `dllm_think_end_bias`), que no están disponibles en Basalt.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos son de velocidad y fidelidad de cuantización.

**Velocidad de decodificación en DGX Spark (GB10), una petición, KV int8:**

| Test | Plain | Drafting |
|---|---:|---:|
| Salida estructurada | 61,9 tps | 175,3 tps |
| Conversación | 63,0 tps | 76,8 tps |
| Prosa | 63,0 tps | 73,6 tps |
| 28 prompts mixtos, greedy | 62,8 tps | 114,1 tps |
| 28 prompts mixtos, con penalizaciones | 60,7 tps | 93,4 tps |

**Fidelidad de cuantización (frente a BF16, 417 conversaciones, 158.913 tokens):**

| KV cache | Divergencia KL | Mismo top token | Ratio de perplejidad |
|---|---:|---:|---:|
| fp16 | 0,0253 ± 0,0010 | 95,52% | 1,020 |
| int8 | 0,0254 ± 0,0010 | 95,51% | 1,021 |

La propia model card aclara que estos números miden cuán cerca está el archivo del original, no son puntuación de benchmark. En los 28 prompts mixtos, con borrador y sin él se generaron los mismos tokens.

## Requisitos de hardware

- **Peso del archivo**: 19,77 GiB (21,23 GB), más memoria adicional para contexto y buffers de trabajo.
- **GPU imprescindible**: NVIDIA Blackwell. La model card exige CUDA 13, GCC 13+ y CMake 3.24+ y Ninja.
- **GPU recomendadas**: DGX Spark (GB10) es el único hardware con mediciones publicadas; no hay datos para A100, H100, RTX 4090 ni otras GPU.
- **Consumo de memoria por contexto**: el ejemplo de configuración recomienda 32.768 tokens de contexto y sugiere subir hasta 131.072 si la memoria lo permite; no se dan cifras exactas de VRAM para cada ventana.
- **Despliegue**: motor Basalt (servidor con API compatible con OpenAI). Se necesita el PR #4206 (commit `5113f1fb6`) para la autodecodificación especulativa; las builds posteriores a 0.11.0 dejan esta familia de modelos fuera por defecto y hay que activarla con `-DBASALT_MODELS=qwen35moe`.
- **Alternativas de formato**: existe versión BF16 y GGUF del modelo base, pero este archivo concreto es solo `.basalt`.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Formato | Licencia |
|---|---|---|---|---|---|
| Clover-35B-A3B-Preview-Basalt | 35B | ~3B | 128K | NVFP4 `.basalt` | Apache-2.0 |
| Clover-35B-A3B-Preview (BF16) | 35B | ~3B | 128K | BF16 | Apache-2.0 |
| Qwen3.6-35B-A3B | 35B | ~3B | No disponible | No disponible | No disponible |

Los datos de benchmarks comparativos entre estos modelos no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- **Restricción de hardware severa**: solo funciona en GPU NVIDIA Blackwell; no es desplegable en A100, H100 ni RTX 4090 con el motor Basalt.
- **Versión de motor específica**: la decodificación especulativa depende del PR #4206 sin fusionar; las builds oficiales posteriores a 0.11.0 excluyen esta familia por defecto.
- **Ganancia de velocidad dependiente de concurrencia**: con más de 8 peticiones simultáneas el autoborrador se desactiva y la ventaja desaparece.
- **Penalizaciones distintas al modelo original**: Basalt incluye los últimos tokens del prompt en las penalizaciones, mientras que Clover escribe solo la respuesta; las salidas pueden diferir del original.
- **Controles no disponibles**: `dllm_length_penalty` y `dllm_think_end_bias` no están implementados en Basalt, por lo que no se puede reproducir el comportamiento de control de longitud y "think" del modelo original.
- **Idiomas no especificados** en la model card; no se puede confirmar cobertura bilingüe.
- **Dependencia de cuantización**: las métricas muestran un 95,5% de coincidencia del top token, es decir, aproximadamente un 4,5% de divergencia respecto al BF16.
- **Riesgo de alucinación**: no evaluado en la model card; como todo modelo de lenguaje, debe considerarse presente.
- **Licencia Apache-2.0**: permite uso comercial, pero proviene de Qwen3.6-35B-A3B y la model card remite a `ATTRIBUTIONS.md` y `LICENSE` para las obligaciones de atribución.
- **Solo text-only**: no hay capacidades de visión ni audio.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/Diffuspace/Clover-35B-A3B-Preview-Basalt
- Modelo base BF16: https://huggingface.co/Diffuspace/Clover-35B-A3B-Preview
- Versión GGUF: https://huggingface.co/Diffuspace/Clover-35B-A3B-Preview-GGUF
- Informe técnico (arXiv): https://arxiv.org/abs/2611.24636
- Blog de lanzamiento: https://diffuspace.ai/blog/clover-35b/
- Web de DiffuSpace: https://diffuspace.ai/
- Repositorio Basalt: https://github.com/jesdga95/basalt
- Pull request de soporte (PR #4206): https://github.com/jesdga95/basalt/pull/4206
- Commit de referencia: https://github.com/jesdga95/basalt/commit/345aee0ee
- Modelo origen (Qwen): https://huggingface.co/Qwen/Qwen3.6-35B-A3B
