# kutup-project/Qwen4-35B-A3B-Dflash2-FP8

## Resumen

Qwen4-35B-A3B-Dflash2-FP8 es una cuantización en FP8 de un modelo derivado del Qwen4-35B-A3B de Alibaba, publicada por el usuario kutup-project. Concretamente, se trata de un checkpoint de decodificación especulativa (draft model) basado en RadixArk/Qwen4-35B-A3B-Dflash2, cuantizado con Quark en FP8 E4M3 por canal, pensado para acelerar la inferencia del modelo objetivo Qwen4-35B-A3B-Quark-MXFP4-FP8Attn mediante decodificación especulativa con K=7.

El modelo sigue una arquitectura Qwen3 con mecanismos de atención convolucional y un selector de candidatos para la generación especulativa. Aunque el nombre sugiere 35B de parámetros totales con 3B activos (MoE), el checkpoint real de safetensors contiene 395.158.784 parámetros, lo que indica que se trata únicamente de la cabeza draft del sistema especulativo, no del modelo completo. El repositorio ocupa 0,5 GB, coherente con un modelo auxiliar compacto.

La relevancia de esta ficha reside en su carácter de componente de infraestructura: no es un modelo para uso general, sino una pieza de un pipeline de inferencia optimizado para hardware AMD RDNA4 (gfx1201), con métricas de rendimiento publicadas sobre dos Radeon AI PRO R9700 en TP=2. Está licenciado bajo Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3 con atención convolucional y selector de candidatos (draft model para decodificación especulativa) |
| Parámetros totales | 395.158.784 (según safetensors del checkpoint) |
| Parámetros activos | no disponible (el nombre sugiere MoE 35B-A3B, pero el checkpoint no contiene el modelo completo) |
| Longitud de contexto | no disponible (ventana deslizante de 2048 en el draft KV cache) |
| Tipos de cuantización | FP8 E4M3 por canal (pesos estáticos) con activaciones FP8 dinámicas por token; capas convolucionales y normas en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compatible con vLLM) |

## Arquitectura y entrenamiento

El checkpoint es una cuantización Quark de RadixArk/Qwen4-35B-A3B-Dflash2, que a su vez deriva de Qwen/Qwen4-35B-A3B. La arquitectura incorpora componentes propios de la decodificación especulativa: una `attention_conv.kernel_projection`, una `mlp_conv.kernel_projection`, un `base_kernel` y un `candidate_selector` con `hidden_projection`, `predecessor_codebook` y `successor_codebook`. Estos elementos apuntan a un mecanismo de selección de tokens candidatos basado en códigos predecesores y sucesores, orientado a maximizar la longitud de aceptación (AL) del draft.

La cuantización afecta a 36 pesos lineales: la capa `fc` y las proyecciones de atención (`q_proj`, `k_proj`, `v_proj`, `o_proj`) y MLP (`gate_proj`, `up_proj`, `down_proj`) de las 5 capas. Se mantienen en BF16 exacto las proyecciones convolucionales, el `base_kernel`, el `candidate_selector` y todas las normas. El error relativo L2 medio de las activaciones cuantizadas es de 0,0264. No se dispone de información sobre el dataset de entrenamiento, número de tokens ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto como draft model en decodificación especulativa con K=7.
- Aceleración de inferencia del modelo objetivo Qwen4-35B-A3B-Quark-MXFP4-FP8Attn.
- Selección de candidatos mediante codebook de predecesores y sucesores.
- Soporte de decodificación con temperatura (T0 greedy y T1 con temp=1.0, top_p=0.95, top_k=20).
- Rendimiento destacado en dominios de matemáticas y código (387,6 tok/s y 264,6 tok/s respectivamente en T0).
- No se documentan capacidades de tool calling, agentes, visión, audio ni multilingüismo en la información disponible.

## Casos de uso

- Aceleración de servidores de inferencia para Qwen4-35B-A3B: el modelo actúa como draft en un pipeline de decodificación especulativa, logrando 221,5 tok/s en T0 sobre dos Radeon AI PRO R9700, lo que reduce la latencia en despliegues de producción con hardware AMD.
- Despliegue en hardware RDNA4 (gfx1201): es una de las pocas alternativas documentadas y verificadas para inferencia especulativa en GPUs AMD Radeon AI PRO R9700, con latencias de 13,79–14,42 ms/step en contextos de 50K–208K.
- Generación de código de alto throughput: con 264,6 tok/s en T0 para código, es adecuado para asistentes de programación o pipelines de generación masiva donde la velocidad es crítica.
- Razonamiento matemático acelerado: los 387,6 tok/s en T0 para matemáticas lo hacen viable para motores de resolución de problemas en lote.
- Investigación en decodificación especulativa: sirve como referencia reproducible para estudiar el impacto de la cuantización FP8 en la longitud de aceptación (AL=3,34 en T0, 3,06 en T1).
- Integración en kutup-inference: el repositorio proporciona un script `serve.sh` para levantar el servicio, lo que facilita su uso en entornos de evaluación y benchmarking.
- Evaluación de cuantización Quark: permite comparar el rendimiento de FP8 E4M3 por canal frente a otras cuantizaciones (MXFP4) en el mismo pipeline.

## Benchmarks y rendimiento

| Métrica | T0 (greedy) | T1 (temp=1.0, top_p=0.95, top_k=20) |
|---|---|---|
| Decodificación media (tok/s) | 221,5 | 192,1 |
| Longitud de aceptación (AL) | 3,34 | 3,06 |
| Matemáticas (tok/s) | 387,6 | 326,9 |
| Código (tok/s) | 264,6 | 252,5 |
| Latencia por step (50K–208K) | 13,79–14,42 ms/step | no disponible |

Medido sobre 2× AMD Radeon AI PRO R9700 (gfx1201) con TP=2 y el modelo objetivo Qwen4-35B-A3B-Quark-MXFP4-FP8Attn. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el checkpoint ocupa 510 MB (reducido desde 818 MB tras cuantización). El draft KV cache recomendado en BF16 consume aproximadamente 5 MB por petición y GPU con TP=2 (sliding_window=2048, 5 capas, 2 KV heads).
- GPU verificadas: 2× AMD Radeon AI PRO R9700 (gfx1201, RDNA4) en TP=2.
- No se documenta compatibilidad con GPUs NVIDIA (A100, H100, RTX 4090) en la información disponible.
- Despliegue: mediante kutup-inference (repositorio GitHub), con script `serve.sh`. La librería declarada es vLLM.
- Latencia: 13,79–14,42 ms/step en contextos de 50K–208K.
- Throughput: 221,5 tok/s en T0 y 192,1 tok/s en T1 con el modelo objetivo emparejado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Dflash2-FP8 (este) | 395M (checkpoint draft) | no disponible (ventana 2048 en draft) | 221,5 tok/s T0 (TP=2, R9700) | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-Quark-MXFP4-FP8Attn | no disponible | no disponible | modelo objetivo del pipeline | no disponible | Hugging Face |
| Qwen4-35B-A3B-Quark-MXFP4 | no disponible | no disponible | alternativa de cuantización del objetivo | no disponible | Hugging Face |

No se dispone de datos de benchmarks estándar ni de modelos comparables de otros autores en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de uso general: es un draft model para decodificación especulativa y requiere el modelo objetivo y el runtime kutup-inference para funcionar.
- El número de parámetros del checkpoint (395M) no coincide con el nombre (35B-A3B), lo que puede inducir a error sobre su naturaleza y tamaño real.
- Compatibilidad verificada únicamente con hardware AMD RDNA4 (gfx1201); no hay evidencia de funcionamiento en GPUs NVIDIA u otras arquitecturas.
- El rendimiento publicado depende del emparejamiento con un modelo objetivo concreto (Qwen4-35B-A3B-Quark-MXFP4-FP8Attn); no se garantiza con otros objetivos.
- No se documentan idiomas soportados, sesgos conocidos ni tasas de alucinación.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen4-35B-A3B debe verificarse por separado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación comunitaria.
- No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) que permitan evaluar su calidad intrínseca.

## Enlaces

- Hugging Face: https://huggingface.co/kutup-project/Qwen4-35B-A3B-Dflash2-FP8
- Modelo base (draft): https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Modelo base original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo objetivo emparejado: https://huggingface.co/kutup-project/Qwen4-35B-A3B-Quark-MXFP4-FP8Attn
- Runtime de inferencia: https://github.com/kutup-project/kutup-inference
