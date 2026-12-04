# JW-Hubs/gemma-4-E4B-it-W4A16-AutoRound-GPTQ

## Resumen

Gemma 4 E4B Instruct es un modelo multimodal de tipo mixture-of-experts (MoE) desarrollado por Google que acepta entradas de texto, imagen y audio. Esta ficha documenta la versión cuantizada a 4 bits publicada por JW-Hubs bajo el identificador `JW-Hubs/gemma-4-E4B-it-W4A16-AutoRound-GPTQ`, que reduce el peso del modelo a aproximadamente 10,1 GB manteniendo las torres de visión y audio en precisión completa (BF16/FP32).

La cuantización emplea el esquema W4A16 (pesos INT4, activaciones BF16) con group size de 128 y simetría, aplicada únicamente a las capas lineales del modelo de lenguaje. Se generó con AutoGPTQ/AutoRound en modo RTN (`iters=0`), una restricción impuesta por la arquitectura de Gemma 4. El resultado es un checkpoint de aproximadamente 4.000 millones de parámetros totales, con backbone de texto de 42 capas y dimensión oculta de 2560, pensado para despliegue en vLLM.

Su relevancia práctica radica en que permite servir un modelo multimodal con capacidades de razonamiento, visión y audio en hardware más modesto que la versión BF16 original, con integración directa en una API compatible con OpenAI y soporte de tool calling mediante el parser `gemma4` de vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (`Gemma4ForConditionalGeneration`): backbone de texto de 42 capas, torre de visión de 16 capas, torre de audio de 12 capas tipo conformer |
| Parametros totales | 3.995.833.632 (aproximadamente 4,0 B) |
| Parametros activos | no disponible |
| Longitud de contexto | 18.432 tokens en la configuración de servicio recomendada (`--max-model-len 18432`); longitud nativa no disponible |
| Tipos de cuantizacion | W4A16 INT4 (pesos 4 bits, activaciones BF16), group size 128, simétrica; torres de visión, audio y proyectores multimodales sin cuantizar (BF16/FP32) |
| Idiomas soportados | Inglés y multilingüe (según etiquetas del repositorio) |
| Licencia | Gemma (términos de licencia de Google) |
| Formato de pesos | safetensors, compatible con transformers y vLLM; cuantización GPTQ/AutoRound |

## Arquitectura y entrenamiento

El modelo base es `google/gemma-4-E4B-it`, un MoE multimodal con vocabulario de 262.144 tokens y atención mixta local/global en el backbone de texto. La versión cuantizada conserva intactas las torres de visión (768 dimensiones, 16 capas) y audio (12 capas conformer), así como los proyectores multimodales, de modo que las capacidades de percepción no se degradan por la cuantización. Solo se cuantizan las capas lineales del LM: `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`, `per_layer_input_gate` y `per_layer_projection`.

El proceso de cuantización usó 256 muestras de calibración con longitud de secuencia 2048, ejecutado en una NVIDIA A100 80GB PCIe con PyTorch 2.10.0 y CUDA 12.8. Se empleó el modo RTN (`iters=0`) de AutoRound en lugar de la optimización completa, por limitaciones de compatibilidad con la arquitectura de Gemma 4; algunas capas con formas no divisibles por 32 se omiten durante la cuantización, con impacto menor en precisión. No se dispone de información sobre el volumen de tokens de entrenamiento del modelo base ni sobre las etapas de RLHF/DPO aplicadas por Google. El modelo admite decodificación especulativa mediante el asistente oficial `google/gemma-4-E4B-it-assistant`, aunque la tasa de aceptación puede ser inferior a la del modelo sin cuantizar.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla de chat instructiva.
- Comprensión de imágenes (image-text-to-text): descripción, lectura de documentos, gráficos y diagramas, con control del presupuesto de tokens visuales por imagen (`max_soft_tokens` entre 70 y 1120).
- Comprensión de audio mediante torre conformer integrada.
- Razonamiento y matemáticas (capacidades heredadas del modelo base; sin benchmarks publicados en esta ficha).
- Tool calling / function calling nativo a través de `--enable-auto-tool-choice` y `--tool-call-parser gemma4` en vLLM.
- Modo thinking configurable mediante la plantilla de chat (`enable_thinking`), desactivado por defecto en la configuración recomendada.
- Soporte multilingüe según las etiquetas del repositorio (inglés y multilingüe).
- Compatibilidad con endpoints OpenAI (`/v1/chat/completions`).

## Casos de uso

- Atención al cliente multimodal: el modelo puede procesar capturas de pantalla o fotos enviadas por el usuario junto con texto en conversaciones multi-turno, aprovechando la ventana de 18.432 tokens para mantener historial extenso.
- Extracción de datos de documentos: con `max_soft_tokens` en 560 o 1120 se obtiene representación visual de alta densidad, adecuada para digitalizar facturas, formularios o tablas escaneadas y devolver JSON estructurado vía tool calling.
- Análisis de gráficos y dashboards: con 140 tokens visuales por imagen el modelo interpreta diagramas y gráficos de forma eficiente en coste, útil en herramientas de business intelligence.
- Transcripción y análisis de audio: la torre de audio sin cuantizar permite clasificar, resumir o extraer información de clips de voz en pipelines de soporte o moderación.
- Agente con herramientas en producción: al exponerse como endpoint compatible con OpenAI y soportar function calling, se integra en frameworks de agentes (LangChain, LlamaIndex) para orquestar búsquedas, cálculos o llamadas a APIs internas.
- Asistente de accesibilidad: descripción de imágenes en tiempo real para usuarios con discapacidad visual, con presupuesto visual ajustable según latencia requerida.
- Prototipado en investigación multimodal: al caber en una sola GPU de 80 GB en BF16 y en GPUs de consumo con cuantización, sirve para experimentar con MoE multimodal sin infraestructura de gran escala.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Peso del repositorio: 10,1 GB, lo que corresponde aproximadamente a los pesos INT4 más las torres multimodales en BF16/FP32.
- VRAM estimada para inferencia: en torno a 12-16 GB para pesos y overhead, más la caché KV; con `--max-model-len 18432` y `--max-num-batched-tokens 16384` el consumo adicional de caché KV puede ser significativo según el batch concurrente.
- GPU recomendadas: A100 80GB (usada para la cuantización), H100, L40S; en consumo, RTX 4090 (24 GB) es viable con batches moderados.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 4090 y RTX 3090 (24 GB); en GPUs de 16 GB requeriría reducir `max-model-len` y el tamaño de batch.
- Opciones de despliegue: vLLM ≥ 0.19.0 o imagen Docker `vllm/vllm-openai:gemma4` (vLLM v0.19.1 con parches para Gemma 4); para decodificación especulativa se recomienda `vllm/vllm-openai:gemma4-0505-cu129`. Compatible con transformers.
- Latencia y throughput: no disponibles en la información proporcionada. La cuantización INT4 reduce la tasa de aceptación del asistente especulativo respecto al modelo original.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Cuantizacion | Licencia |
|---|---|---|---|---|---|
| Gemma 4 E4B it W4A16 AutoRound GPTQ (esta ficha) | ~4,0 B | 18.432 configurado | Texto, imagen, audio | W4A16 INT4 | Gemma |
| google/gemma-4-E4B-it (base) | ~4,0 B | no disponible | Texto, imagen, audio | BF16 | Gemma |
| JW-Hubs/gemma-4-E4B-it-W4A16-AutoRound | ~4,0 B | 18.432 configurado | Texto, imagen, audio | W4A16 INT4 (RTN) | Gemma |

No se dispone de información sobre otros modelos comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- La cuantización RTN (`iters=0`) es menos precisa que la optimización AutoRound completa; puede haber degradación moderada en tareas sensibles a precisión numérica.
- Algunas capas con dimensiones no divisibles por 32 se omiten en la cuantización, con impacto menor pero no nulo.
- La tasa de aceptación del asistente de decodificación especulativa puede ser inferior a la del modelo sin cuantizar.
- Riesgo de alucinación inherente a los modelos generativos; no se documentan evaluaciones de fidelidad específicas para esta versión cuantizada.
- Sesgos conocidos del modelo base no documentados en la información disponible.
- La licencia Gemma impone condiciones de uso comercial definidas por Google; es necesario revisar los términos antes de un despliegue en producción.
- El modelo solo declara inglés y multilingüe de forma genérica; el rendimiento en castellano no está verificado en la información disponible.
- El despliegue requiere vLLM ≥ 0.19.0 o la imagen Docker específica; versiones anteriores no soportan Gemma 4.
- El modo thinking está desactivado por defecto en la configuración recomendada; activarlo altera latencia y consumo de tokens.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/JW-Hubs/gemma-4-E4B-it-W4A16-AutoRound-GPTQ
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Variante AutoRound RTN: https://huggingface.co/JW-Hubs/gemma-4-E4B-it-W4A16-AutoRound
- Asistente de decodificación especulativa: https://huggingface.co/google/gemma-4-E4B-it-assistant
- AutoRound (Intel): https://github.com/intel/auto-round
- AutoGPTQ: https://github.com/AutoGPTQ/AutoGPTQ
