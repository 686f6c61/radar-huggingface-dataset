# Hooshaai/qwen-2.5-0.5b-padre-attention-wikitext2

## Resumen

qwen-2.5-0.5b-padre-attention-wikitext2 es un checkpoint experimental de Qwen/Qwen2.5-0.5B publicado por Hooshaai (con el autor citado como Mohammad Taha Majlesi) en el que se han sustituido quirúrgicamente los bloques de atención del decoder por el módulo `padre_attention` (Polynomial Attention with Dropout Regularization, PADRe) del registro de atención de NeuralOps. El modelo conserva el backbone de Qwen2.5-0.5B (14 cabezas de consulta, 2 cabezas KV, head_dim 64, hidden_size 896) y reemplaza 18 de sus 24 capas de atención por PADRe en un patrón híbrido 3:1, manteniendo 6 capas de atención cuadrática completa como anclas en los índices 3, 7, 11, 15, 19 y 23.

El objetivo es doble: validar que una atención subcuadrática basada en kernel polinómico centrado y numéricamente estable (1 + S/order)^order puede sustituir a softmax en un transformer preentrenado, y demostrar que la pérdida de calidad tras la cirugía se recupera mediante destilación de conocimiento en dos etapas. El resultado declarado es una perplejidad de 26,89 en el split de validación de WikiText-2, partiendo de 194,98 en el baseline cero-shot posterior a la cirugía.

Es relevante ahora porque los modelos de atención subcuadrática están ganando tracción como alternativa a la atención cuadrática en contextos largos, y este repositorio ofrece un artefacto reproducible (pesos de atención de 123,89 MB sobre el modelo base) con telemetría detallada del proceso de destilación. No obstante, se trata de un experimento de investigación de 0,5B parámetros, no de un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) con atención PADRe híbrida 3:1 en 18/24 capas y atención cuadrática completa en 6/24 capas ancla |
| Parametros totales | ~0,5B (heredados de Qwen/Qwen2.5-0.5B; el repo solo contiene pesos de atención de 123,89 MB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (seq_len de entrenamiento: 512) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (attention_weights.safetensors, 123,89 MB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-0.5B, un transformer decoder-only con 24 capas, 14 cabezas de consulta, 2 cabezas KV (GQA 14:2), head_dim de 64 y hidden_size de 896. La modificación consiste en aplicar `QwenAttentionAdapter` para sustituir la atención softmax por `PADReAttention` en 18 de las 24 capas, con un patrón híbrido 3:1 que deja intactas las capas 3, 7, 11, 15, 19 y 23 como anclas cuadráticas. PADRe sustituye softmax por un kernel polinómico centrado y numéricamente estable de la forma (1 + S/order)^order, con soporte causal, bidireccional y cross-attention, pero sin soporte nativo de GQA ni de RoPE (el adaptador resuelve la expansión 7x de cabezas KV y el contrato de Single-o_proj).

El entrenamiento es una destilación de conocimiento de dos etapas sobre WikiText-2 (Salesforce/wikitext, wikitext-2-raw-v1). La etapa 1 (alineación con backbone congelado) ejecutó 105 pasos en 54,1 s con lm_head bypassado y pérdida MSE + coseno por capa con peso 0,25. La etapa 2 (destilación de representaciones multicapa) ejecutó 244 pasos en 126,1 s con MSE + coseno por capa con peso 0,50. En total, 349 pasos y 180,5 s con seq_len=512, grad_accum=4 y topk=64, alcanzando un pico de VRAM de 18.723 MB en FP16 autocast con parámetros maestros en FP32. La perplejidad causal pasó de 194,98 (etapa 0, cero-shot tras cirugía) a 26,89 (final), una delta de -168,09.

## Capacidades

- Generación de texto autoregresiva en inglés, heredada del backbone Qwen2.5-0.5B.
- Razonamiento básico y generación de código a escala de 0,5B (capacidades del modelo base, no evaluadas específicamente en este checkpoint).
- Atención causal, bidireccional y cross-attention a nivel de módulo PADRe.
- Compatibilidad con el ecosistema NeuralOps (`load_surgeried_model`) y con el flujo estándar de transformers más `apply_qwen_attention_surgery`.
- No se documenta soporte de tool calling, function calling, modo agente, visión, audio ni modo de razonamiento extendido en la información proporcionada.
- Capacidades multilingües limitadas al inglés según la model card.

## Casos de uso

- Investigación en atención subcuadrática: banco de pruebas reproducible para comparar PADRe frente a softmax en un transformer preentrenado, con telemetría completa de perplejidad antes y después de la cirugía.
- Validación de pipelines de cirugía de atención: el patrón híbrido 3:1 y el adaptador `QwenAttentionAdapter` sirven para probar metodologías de sustitución de módulos en modelos existentes sin reentrenar desde cero.
- Experimentos de destilación de conocimiento: la configuración de dos etapas (alineación con backbone congelado y destilación multicapa) es replicable para estudiar cuánto conocimiento se recupera con pocos pasos (349 pasos, 180,5 s).
- Evaluación de perplejidad en WikiText-2: punto de referencia para medir el impacto de cambios arquitectónicos en modelos de 0,5B.
- Prototipado educativo: ejemplo didáctico de cómo integrar un módulo de atención personalizado en transformers mediante safetensors y carga con `strict=False`.
- Generación de texto en inglés de baja latencia en entornos con recursos limitados: al heredar el tamaño de 0,5B, es viable en GPU de consumo para tareas de generación simple, aunque la calidad no está evaluada fuera de WikiText-2.

## Benchmarks y rendimiento

| Benchmark | Metrica | Valor | Verificado |
|---|---|---|---|
| WikiText-2 (wikitext-2-raw-v1, validation) | Perplejidad | 26,89 | No (declarado por el autor) |

Telemetría de entrenamiento declarada:

| Etapa | Metrica | Valor |
|---|---|---|
| Stage 0 (post-cirugía, cero-shot) | Perplejidad causal | 194,98 |
| Post-KD | Perplejidad de validación | 26,89 |
| Delta | Perplejidad | -168,09 |
| Stage 1 | Pasos / tiempo | 105 / 54,1 s |
| Stage 2 | Pasos / tiempo | 244 / 126,1 s |
| Total | Pasos / tiempo | 349 / 180,5 s |
| Pico de VRAM | Memoria | 18.723 MB |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el entrenamiento alcanzó 18.723 MB de pico en FP16 autocast con parámetros maestros en FP32. Para inferencia en FP16 de un modelo de 0,5B se espera un consumo muy inferior (del orden de 1-2 GB), pero no está documentado.
- GPU recomendadas: no disponible; el entrenamiento se ejecutó en una GPU con al menos 18,7 GB de VRAM (clase RTX 4090, A10, L4 o superior).
- Cabe en GPU de consumo: sí, por tamaño (0,5B), aunque no hay cifras oficiales de VRAM de inferencia.
- Opciones de despliegue: carga mediante `neuralops.hub.load_surgeried_model` o mediante transformers con `apply_qwen_attention_surgery` y carga de `attention_weights.safetensors` con `strict=False`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad WikiText-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen-2.5-0.5b-padre-attention-wikitext2 | ~0,5B | no disponible | 26,89 (validation) | MIT | Hugging Face (59 descargas) |
| Qwen/Qwen2.5-0.5B (base) | ~0,5B | no disponible en esta ficha | no disponible | no disponible en esta ficha | Hugging Face |
| Alternativas de atención subcuadrática de 0,5B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos comparativos de otros modelos con atención subcuadrática en la información proporcionada. La comparación directa con el modelo base Qwen2.5-0.5B no es posible porque no se incluye su perplejidad en WikiText-2 en la model card.

## Limitaciones y advertencias

- Modelo experimental de investigación: es un checkpoint de atención destilado sobre WikiText-2, no un modelo afinado para instrucciones ni para uso conversacional real, pese al tag `conversational`.
- La perplejidad de 26,89 no está verificada (`verified: false`) y procede únicamente del autor.
- El repositorio contiene solo pesos de atención (123,89 MB); es necesario descargar el modelo base Qwen/Qwen2.5-0.5B y aplicar la cirugía para poder ejecutarlo.
- El módulo PADRe no soporta GQA nativo ni RoPE; el adaptador impone expansión 7x de cabezas KV y el contrato Single-o_proj, lo que puede afectar a la eficiencia y a la fidelidad respecto al modelo original.
- Entrenado únicamente en WikiText-2 con seq_len=512; el comportamiento en contextos más largos o en dominios distintos no está evaluado.
- Solo inglés; sin soporte multilingüe documentado.
- Riesgo de alucinación y sesgos heredados del backbone Qwen2.5-0.5B, no evaluados en este checkpoint.
- Licencia MIT, lo que permite uso comercial, pero la ausencia de evaluaciones de calidad fuera de WikiText-2 desaconseja su uso en producción sin validación previa.
- La model card hace referencia a un repositorio `tahamajs/qwen-2.5-0.5b-padre-attention-wikitext2` en los ejemplos de código, distinto del ID `Hooshaai/qwen-2.5-0.5b-padre-attention-wikitext2`; conviene verificar cuál es el activo.

## Enlaces

- Hugging Face: https://huggingface.co/Hooshaai/qwen-2.5-0.5b-padre-attention-wikitext2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Organización Hoosha AI: https://huggingface.co/Hooshaai
- GitHub de NeuralOps: https://github.com/tahamajs/NeuralOps
- GitHub de Hoosha AI: https://github.com/Hooshaai
- Blog de investigación: https://hooshaai.substack.com/
- Dataset de benchmarks: https://huggingface.co/Hooshaai/neuralops-results (enlace truncado en la model card)
- Dataset WikiText: https://huggingface.co/datasets/Salesforce/wikitext
