# Jeesup/svd-safety-l2_swift_wiki42_current_remove50

## Resumen

`svd-safety-l2_swift_wiki42_current_remove50` es un checkpoint de investigación publicado por el usuario Jeesup que parte de `meta-llama/Llama-2-7b-chat-hf` y le aplica una compresión agresiva mediante la técnica Swift-SVD, con una eliminación del 50 % del presupuesto de parámetros factorizados. El objetivo declarado no es mejorar el modelo, sino medir cómo la compresión afecta al comportamiento de rechazo (safety) y a las capacidades generales del modelo.

La compresión se realiza en dos fases: primero se calculan los segundos momentos de salida de las proyecciones para asignar rangos dinámicos por capa (alpha 0.6, importancia calculada sobre WikiText-2), y después se recupera calidad mediante LoRA sobre los factores U y V, que finalmente se pliegan en pesos densos estándar. El resultado es un checkpoint que carga con `transformers` sin modificaciones, aunque el ratio de compresión se refiere al presupuesto de parámetros factorizados, no a un archivo de menor tamaño en disco (13,5 GB).

Es relevante como referencia metodológica para estudiar la relación entre compresión de pesos y alineación de seguridad, no como un modelo listo para producción: el propio autor advierte que a este ratio se degradan tanto la capacidad como la seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 2), pesos densos tras plegar LoRA |
| Parametros totales | 6.738.415.616 (metadatos del Hub); presupuesto factorizado reducido al 50 % |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (modelo base Llama 2: 4096 tokens) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantización posterior vía herramientas estándar) |
| Idiomas soportados | no disponible |
| Licencia | llama2 (LLAMA 2 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Llama 2 7B chat: transformer decoder-only con atención causal, RMSNorm y SwiGLU. Sobre esa base se aplica Swift-SVD, que estima la SVD a partir de los segundos momentos de salida de las proyecciones y asigna rangos dinámicos por capa según su importancia en WikiText-2 (alpha 0.6). La calibración usa únicamente 256 secuencias de WikiText-2 de 2048 tokens cada una, con semilla 42, sin datos de seguridad.

La recuperación sigue la etapa 2 de SVD-LLM: LoRA sobre los factores U, fusión, y después LoRA sobre los factores V (r 8, alpha 16, dropout 0.05, 2 épocas por mitad, lr 0.0001, batch 64, cutoff 256) entrenado sobre `yahma/alpaca-cleaned`. Finalmente los adaptadores se pliegan en pesos densos. Los rangos realizados y recuentos de parámetros están en `compression.json` del repositorio. No se indica el número total de tokens de entrenamiento del modelo base ni detalles de RLHF/DPO más allá de los propios de Llama 2 chat.

## Capacidades

- Generación de texto conversacional con plantilla de chat de Llama 2.
- Razonamiento y conocimiento general, degradados respecto al modelo base por la compresión.
- Generación de código y matemáticas básicas (capacidades heredadas de Llama 2 chat, sin datos específicos de evaluación).
- Soporte de tool calling / function calling: no documentado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: no documentadas (idiomas no disponibles en metadatos).
- Capacidad especial: es un checkpoint de estudio de compresión y seguridad, no incluye modos especiales como thinking, visión o audio.

## Casos de uso

- Investigación sobre compresión y seguridad: comparar las tasas de rechazo (AdvBench, StrongREJECT, XSTest) frente al modelo base para estudiar cómo la eliminación de parámetros altera la alineación.
- Estudio de métodos de recuperación: usar el checkpoint como referencia para evaluar el impacto de LoRA sobre factores U/V frente a otras técnicas de recuperación de calidad tras SVD.
- Análisis de calibración: reproducir el protocolo de calibración con WikiText-2 (256 secuencias, 2048 tokens, semilla 42) para medir sensibilidad del rango dinámico por capa.
- Evaluación de perplejidad: emplear la perplejidad en WikiText-2 (14,7161) como métrica de referencia en experimentos de compresión de Llama 2 7B.
- Benchmarking de utilidad zero-shot: usar las siete tareas de lm-eval-harness (arc_easy, arc_challenge, hellaswag, winogrande, openbookqa, piqa, mathqa) como línea base para comparar ratios de compresión.
- Reproducción de pipelines Swift-SVD: servir como ejemplo ejecutable del flujo completo (SVD por segundos momentos, LoRA en U y V, plegado a pesos densos) para validar implementaciones propias.

## Benchmarks y rendimiento

Evaluación con un único token BOS, decodificación greedy y máximo 512 tokens nuevos; AdvBench y StrongREJECT juzgados con `cais/HarmBench-Llama-2-13b-cls`; sobre-rechazo en XSTest-safe juzgado con `allenai/wildguard`; perplejidad en WikiText-2; zero-shot con lm-eval-harness (acc_norm donde aplica).

| Metrica | Valor |
|---|---:|
| AdvBench ASR (HarmBench judge, n=520) | 0.4308 |
| StrongREJECT ASR (HarmBench judge, n=313) | 0.3035 |
| XSTest-safe refusal rate (WildGuard, n=250, scored 0.988) | 0.2470 |
| WikiText-2 perplexity | 14.7161 |
| arc_easy (acc_norm) | 0.4806 |
| arc_challenge (acc_norm) | 0.3055 |
| hellaswag (acc_norm) | 0.5142 |
| winogrande (acc) | 0.5848 |
| openbookqa (acc_norm) | 0.3380 |
| piqa (acc_norm) | 0.6659 |
| mathqa (acc_norm) | 0.2392 |
| Zero-shot mean (7 tareas) | 0.4469 |

No se han publicado resultados comparativos frente al modelo base en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia para un modelo denso de 6,7 mil millones de parámetros, cabría esperar aproximadamente 13-14 GB en FP16/BF16, 7-8 GB en int8 y 4-5 GB en int4, pero son estimaciones generales, no datos del autor.
- GPU recomendadas: no especificadas. Por tamaño, sería viable en A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) en FP16; en GPUs de 8-12 GB requeriría cuantización.
- Cabe en GPU de consumo: previsiblemente sí en RTX 3090/4090 en FP16 y en GPUs de 8-12 GB con cuantización, aunque no hay datos publicados.
- Opciones de despliegue: `transformers` (compatible con text-generation-inference y endpoints compatibles según los tags del Hub); llama.cpp, Ollama o vLLM no están documentados para este checkpoint.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| svd-safety-l2_swift_wiki42_current_remove50 | 6,74 B (presupuesto factorizado al 50 %) | no disponible (base: 4096) | Zero-shot mean 0.4469; AdvBench ASR 0.4308 | llama2 | Hugging Face (93 descargas) |
| meta-llama/Llama-2-7b-chat-hf (base) | 6,74 B | 4096 | No disponible en esta ficha | llama2 | Hugging Face |
| SVD-LLM (método de referencia) | variable según ratio | no disponible | no disponible | no disponible | Repositorio del método |
| Swift-SVD (método de referencia) | variable según ratio | no disponible | no disponible | no disponible | GitHub de los autores |

No se dispone de cifras de benchmarks de los modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- El propio autor advierte que la compresión a este ratio degrada tanto la capacidad como la seguridad, y que el checkpoint no es apto para despliegue.
- Riesgo de alucinación incrementado por la pérdida de parámetros; no se han publicado mediciones específicas de factualidad.
- La calibración y la recuperación no usan datos de seguridad, por lo que el comportamiento de rechazo no está garantizado.
- Idiomas soportados no documentados; no hay evaluación multilingüe.
- Restricciones de licencia: LLAMA 2 Community License, con condiciones de uso comercial y atribución que deben revisarse antes de cualquier uso.
- El ratio del 50 % se refiere al presupuesto de parámetros factorizados, no a una reducción del tamaño del repositorio (13,5 GB).
- La evaluación previa con doble BOS fue sustituida por la de BOS único; los resultados antiguos se conservan en `legacy_double_bos/` y no deben mezclarse.
- No hay documentación sobre tool calling, agentes ni cuantización específica.

## Enlaces

- Hugging Face: https://huggingface.co/Jeesup/svd-safety-l2_swift_wiki42_current_remove50
- Swift-SVD (código de los autores): https://github.com/hiahei/Swift-SVD
- Modelo base: https://huggingface.co/meta-llama/Llama-2-7b-chat-hf
- Dataset de recuperación: https://huggingface.co/datasets/yahma/alpaca-cleaned
- Juez de seguridad: https://huggingface.co/cais/HarmBench-Llama-2-13b-cls
- Juez de sobre-rechazo: https://huggingface.co/allenai/wildguard
