# Hooshaai/qwen-2.5-0.5b-svd-attention-wikitext2

## Resumen

`qwen-2.5-0.5b-svd-attention-wikitext2` es un checkpoint experimental derivado de `Qwen/Qwen2.5-0.5B` en el que los bloques de atención del decoder han sido sustituidos quirúrgicamente por el módulo `svd_attention` (`SVDLinearAttention`) del registro de atención de NeuralOps. Lo publica la organización Hooshaai (autor: Mohammad Taha Majlesi) como parte del proyecto NeuralOps Attention Zoo, una línea de trabajo centrada en atención subcuadrática de bajo rango mediante compresión SVD.

El modelo no es un modelo de propósito general: es un artefacto de investigación que documenta si una atención lineal comprimida por SVD puede recuperar capacidad tras una cirugía de arquitectura agresiva. Tras la sustitución, la perplejidad en WikiText-2 se dispara a 7.751.147,47 y, tras dos etapas de destilación de conocimiento, baja a 7.538,02. Esa cifra sigue siendo muy alta para un modelo de 0,5B, por lo que el interés del checkpoint es metodológico y no de rendimiento final.

La relevancia actual reside en el creciente interés por mecanismos de atención subcuadráticos que reduzcan el coste de inferencia en contextos largos, y en la posibilidad de aplicar estas cirugías sobre modelos ya entrenados en lugar de reentrenar desde cero. El repositorio ocupa 0,1 GB y contiene únicamente los pesos de atención modificados (88,25 MB en safetensors), no un modelo completo autónomo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) con atención híbrida: 18 de 24 capas sustituidas por `SVDLinearAttention` y 6 capas de atención cuadrática completa como anclas (índices 3, 7, 11, 15, 19, 23; patrón `hybrid_3_1`) |
| Parametros totales | 0,5B (heredados de Qwen/Qwen2.5-0.5B; el repo solo contiene pesos de atención) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (el entrenamiento usó `seq_len=512`) |
| Tipos de cuantizacion | No disponible; los pesos se publican en FP16 (`attention_weights.safetensors`, 88,25 MB) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (`attention_weights.safetensors`), más `config.json` y `tokenizer.json` |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen2.5-0.5B`, un transformer decoder-only con 24 capas, `hidden_size=896`, 14 cabezas de consulta, 2 cabezas KV y `head_dim=64`. Sobre esa base se aplica una cirugía de atención con patrón `hybrid_3_1`: se sustituyen 18 de las 24 capas por `SVDLinearAttention`, una atención lineal de bajo rango comprimida mediante SVD, y se preservan 6 capas cuadráticas completas como anclas. El adaptador `QwenAttentionAdapter` gestiona las proyecciones de Qwen2, incluyendo una expansión automática de 7x de las cabezas KV cuando es necesaria y el contrato de bypass de `o_proj` único. El módulo declara soporte para causal, bidireccional, cross-attention y GQA nativo, y no usa RoPE (`supports_rope: N/A`).

El entrenamiento consistió en una destilación de conocimiento en dos etapas sobre WikiText-2 (`wikitext-2-raw-v1`), con `seq_len=512`, `grad_accum=4` y `topk=64`. La etapa 1 (alineación con backbone congelado) ejecutó 139 pasos en 54,2 s con `lm_head` desactivado y una pérdida de MSE y coseno por capa con peso 0,25. La etapa 2 (destilación de representaciones multicapa) ejecutó 319 pasos en 125,6 s con peso 0,50. En total, 458 pasos y 180,1 s de optimización, con un pico de VRAM de 12.969 MB en autocast FP16 con parámetros maestros en FP32. La perplejidad causal pasó de 7.751.147,47 antes de la destilación a 7.538,02 después.

## Capacidades

- Generación de texto causal autorregresiva en inglés, heredada del modelo base Qwen2.5-0.5B.
- Atención causal, bidireccional y cross-attention a nivel de módulo (`SVDLinearAttention`).
- Soporte nativo de GQA en el adaptador de Qwen2.
- Capacidad de operar como banco de pruebas para evaluar mecanismos de atención subcuadráticos sobre un backbone preentrenado.
- No se documenta soporte de tool calling, function calling, agentes, modo thinking, visión, audio ni capacidades multilingües más allá del inglés.

## Casos de uso

- Investigación en atención subcuadrática: el checkpoint permite medir cuánta perplejidad se pierde al sustituir 18 de 24 capas de atención cuadrática por una atención lineal SVD, sirviendo como referencia reproducible para comparar variantes del registro `ATTENTION_REGISTRY`.
- Validación de pipelines de cirugía de atención: el patrón `hybrid_3_1` y el adaptador `QwenAttentionAdapter` se pueden reutilizar para probar la misma receta sobre otros backbones Qwen2 y verificar la portabilidad del método.
- Experimentos de destilación de conocimiento: la telemetría de las dos etapas (alineación con backbone congelado y destilación multicapa) sirve de plantilla para diseñar esquemas de recuperación tras modificaciones estructurales.
- Prototipado de bajo coste en GPU de consumo: con 0,5B de parámetros y pesos de atención de 88,25 MB, el modelo cabe en cualquier GPU consumer moderna y permite iterar rápidamente en experimentos de atención.
- Análisis de la relación entre número de capas ancla y calidad: las 6 capas cuadráticas preservadas permiten estudiar qué proporción de atención completa es necesaria para mantener coherencia mínima.
- Benchmarking de perplejidad en WikiText-2: el valor de 7.538,02 se puede usar como línea base negativa frente a la que comparar futuras iteraciones del método (por ejemplo, con más pasos o mayor rango SVD).

## Benchmarks y rendimiento

| Tarea | Dataset | Split | Metrica | Valor | Verificado |
|---|---|---|---|---|---|
| Causal Language Modeling | Salesforce/wikitext (`wikitext-2-raw-v1`) | validation | Perplexity | 7538.02 | No |

Datos adicionales de la telemetría de entrenamiento declarados por el autor: perplejidad causal previa a la destilación de 7.751.147,47 (línea base zero-shot tras la cirugía) y delta de -7.743.609,45 tras las dos etapas de destilación. No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 0,5B en FP16 requiere aproximadamente 1-2 GB de VRAM; el pico documentado durante el entrenamiento fue de 12.969 MB, que incluye estados del optimizador y parámetros maestros en FP32.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM para inferencia en FP16; el entrenamiento documentado se ejecutó con un pico de ~13 GB, compatible con RTX 4080/4090, A10, L4 o superiores.
- Cabe en GPU consumer: sí, en cualquier GPU consumer moderna con 4 GB o más (GTX 1650, RTX 3050, RTX 4060, etc.) para inferencia.
- Opciones de despliegue: la librería nativa es `neuralops` (`neuralops.hub.load_surgeried_model`). El flujo alternativo carga el modelo base con `transformers`, aplica la cirugía con `apply_qwen_attention_surgery` y carga `attention_weights.safetensors` con `strict=False`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, y al no publicarse pesos en GGUF no hay ruta directa a llama.cpp.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hooshaai/qwen-2.5-0.5b-svd-attention-wikitext2 | 0,5B | No disponible | PPL WikiText-2: 7538.02 | MIT | Hugging Face (pesos de atención únicamente) |
| Qwen/Qwen2.5-0.5B (base) | 0,5B | 32K (según documentación del base) | No disponible en esta ficha | Apache 2.0 (según el modelo base) | Hugging Face |
| Otros modelos del Attention Zoo de NeuralOps | No disponible | No disponible | No disponible | MIT | Hugging Face / GitHub |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada, por lo que la comparación de rendimiento no puede establecerse con cifras.

## Limitaciones y advertencias

- La perplejidad de 7.538,02 en WikiText-2 es extremadamente alta para un modelo de 0,5B; el checkpoint no es apto para uso en producción como generador de texto general.
- El repositorio contiene solo pesos de atención (`attention_weights.safetensors`), no el modelo completo; es obligatorio cargar el base `Qwen/Qwen2.5-0.5B` y aplicar la cirugía antes de cargar los pesos.
- Solo se declara soporte de inglés; no hay evaluación multilingüe.
- El modelo se entrenó únicamente sobre WikiText-2 con `seq_len=512`; no hay datos sobre generalización fuera de ese dominio ni sobre contextos más largos.
- La métrica de perplejidad figura como `verified: false`, es decir, no ha sido verificada de forma independiente.
- El módulo `SVDLinearAttention` declara `supports_rope: N/A`, lo que puede afectar a la extrapolación posicional respecto al modelo base.
- Riesgo de alucinación y sesgos: no evaluados en la información disponible; dado el estado de recuperación parcial, la coherencia de las salidas es dudosa.
- Licencia MIT en el checkpoint; el modelo base Qwen2.5-0.5B tiene su propia licencia (Apache 2.0 según la documentación pública del base), que debe respetarse al redistribuir.
- El código de ejemplo de la model card referencia el repo `tahamajs/qwen-2.5-0.5b-svd-attention-wikitext2`, distinto del repo actual `Hooshaai/qwen-2.5-0.5b-svd-attention-wikitext2`; conviene verificar las rutas antes de ejecutarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hooshaai/qwen-2.5-0.5b-svd-attention-wikitext2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Organización Hoosha AI en Hugging Face: https://huggingface.co/Hooshaai
- Repositorio NeuralOps en GitHub: https://github.com/tahamajs/NeuralOps
- Licencia MIT de NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- GitHub de Hooshaai: https://github.com/Hooshaai
- Blog de investigación: https://hooshaai.substack.com/
- Dataset de resultados: https://huggingface.co/datasets/Hooshaai/neuralops-results
- Dataset WikiText-2: https://huggingface.co/datasets/Salesforce/wikitext
