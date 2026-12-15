# brosnanyuen/clef-flash-titanvul-lora

## Resumen

`clef-flash-titanvul-lora` es un adaptador LoRA (r=16, α=32, 18,11 M de parámetros entrenables) desarrollado por el usuario brosnanyuen sobre el modelo base `Cloudflare/clef-flash`, que a su vez se construye sobre un backbone Qwen3.5-9B con una cabeza JointSchemaHead. El adaptador convierte el modelo en un clasificador binario de vulnerabilidades de código (vulnerable/fixed) evaluado sobre el conjunto BenchVul.

El entrenamiento se realizó sobre la totalidad del split de entrenamiento de TitanVul (65.802 pares) en una única AMD Radeon AI PRO R9700 (gfx1201, 31,86 GiB) con el tronco del LM en FP8 E4M3, una sola copia física de pesos, escalas de activación dinámicas por tensor en potencia de dos y la LM head también en FP8. El adaptador mejora de forma sustancial el rendimiento del modelo base en la tarea: MCC pasa de 0,3687 a 0,6360 y ROC-AUC de 0,7276 a 0,8862 sobre n=2.099.

Es relevante porque demuestra un flujo de entrenamiento LoRA en FP8 sobre hardware AMD ROCm con un pico de VRAM de solo 12,5 GB, lo que rebaja la barrera de acceso a ajuste fino de modelos de seguridad de código. No obstante, el autor advierte que el base model está publicado como *decision model* (sin generación libre de texto) y que la ruta de evaluación Yes/No empleada es off-label.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre Cloudflare/clef-flash (backbone Qwen3.5-9B + JointSchemaHead) |
| Parametros totales | 18,11 M entrenables (0,192 % del base); tamaño del repo 0,1 GB |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible; max-len de entrenamiento 1024 tokens (max-code 900) |
| Tipos de cuantizacion | Base en FP8 E4M3 (248/248 lineales del tronco + lm_head, 7,39 GiB); adaptador LoRA en safetensors |
| Idiomas soportados | code, en |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors), PEFT LoRA |

## Arquitectura y entrenamiento

El adaptador se aplica sobre las proyecciones `q_proj`, `k_proj`, `v_proj`, `o_proj`, `out_proj`, `in_proj_qkv`, `in_proj_z`, `in_proj_a` e `in_proj_b` del modelo base, con rango 16, α=32 y dropout 0,05, lo que da 18,11 M de parámetros entrenables. El base `Cloudflare/clef-flash` combina un backbone Qwen3.5-9B con una cabeza JointSchemaHead, y se distribuye como *decision model* sin generación de texto libre.

El entrenamiento usó `tv_train.jsonl` de TitanVul (65.802 pares, 1 época) con optimizador AdamW a lr 5e-5, scheduler coseno, warmup del 3 %, clip de gradiente 1,0, grad-accum 8 y batch size efectivo 8. Se realizaron 65.802 pasos (8.225 actualizaciones) en 708,9 minutos a 793 tok/s por tarjeta, con 33,7 M de tokens procesados, pico de 12,5 GB de VRAM y 0 batches descartados. La pérdida cayó de 2,348 en el paso 1k a 0,363 en el 2k y 0,3247 en el 65k. La precisión fue FP8 E4M3 con copia única de pesos (248/248 lineales del tronco y lm_head, 7,39 GiB), escala de activación dinámica por tensor en potencia de dos y acumulación en fp32. Se usó una única semilla (42), sin intervalos de confianza. El 27 % de las muestras se truncan en el percentil 95 (976 tokens).

## Capacidades

- Clasificación binaria de vulnerabilidades en código (vulnerable/fixed) mediante la ruta de verosimilitud Yes/No.
- Evaluación de parches y funciones individuales de código.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitado a código y a inglés.
- Capacidades especiales: integración con JointSchemaHead del modelo base (no usada en este adaptador); sin visión ni audio.
- Generación de texto libre: no soportada por diseño del base model.

## Casos de uso

- Revisión automática de pull requests en CI/CD: el adaptador puntúa cada función modificada con la ruta Yes/No y `p(vulnerable) = p(Yes)/(p(Yes)+p(No))`, permitiendo bloquear merges por encima de un umbral calibrado (0,4688 en la evaluación publicada).
- Triaje de hallazgos de SAST: dado un conjunto de alertas de un analizador estático, el modelo actúa como segunda opinión para reducir falsos positivos, con un MCC de 0,6360 sobre BenchVul.
- Auditoría de dependencias y código heredado: clasificación masiva de funciones de un repositorio para priorizar revisiones manuales en función de la probabilidad de vulnerabilidad.
- Detección de regresiones de seguridad en parches: comparar la puntuación antes y después de un parche para validar que la corrección reduce la probabilidad de vulnerabilidad.
- Ajuste fino posterior sobre dominios específicos (por ejemplo, CWE concretos o lenguajes particulares): la naturaleza LoRA y el bajo coste de entrenamiento (708,9 min en una tarjeta, 12,5 GB de pico) permiten iterar por dominio.
- Investigación en seguridad de código: punto de partida reproducible para comparar estrategias de cuantización FP8 y adaptadores LoRA en tareas de clasificación de vulnerabilidades.
- Despliegue en hardware de gama alta de consumo o estaciones de trabajo con GPU AMD única: el adaptador se sirve junto al base en FP8 con un pico de 12,5 GB en entrenamiento, por lo que la inferencia es viable en tarjetas con 16 GB o más.

## Benchmarks y rendimiento

Resultados en BenchVul, n=2.099, ruta Yes/No:

| Condición | MCC | Accuracy | F1 | ROC-AUC | PR-AUC |
|---|---:|---:|---:|---:|---:|
| clef-flash base (zero-shot) | 0,3687 | 0,6770 | 0,6242 | 0,7276 | 0,7563 |
| + este adaptador | 0,6360 | 0,8152 | 0,8018 | 0,8862 | 0,8848 |
| Δ vs zero-shot | +0,2673 | +0,1382 | +0,1777 | +0,1586 | +0,1286 |

Subconjunto real-world (n=379): MCC 0,5844; sintético (n=1.720): MCC 0,6584. Umbral 0,4688, ECE 0,1594.

Puntos de referencia con el mismo scorer y los mismos 2.099 prompts:

| Modelo | Pares de entrenamiento | MCC | Accuracy | F1 | ROC-AUC |
|---|---:|---:|---:|---:|---:|
| Este adaptador (fp8 single + dynamic) | 65.802 | 0,6360 | 0,8152 | 0,8018 | 0,8862 |
| gemma-4-12B bf16 (full) | 65.802 | 0,7065 | 0,8514 | 0,8586 | 0,9229 |
| gemma-4-12B fp8 single + dynamic | 2.000 | 0,6709 | 0,8337 | 0,8247 | 0,9057 |

Sonda BenchVul (n=244, semi-held-out): MCC 0,6315, Accuracy 0,8115, F1 0,8258, ROC-AUC 0,8514.

Coste de entrenamiento: 708,9 min en 1 tarjeta a 793 tok/s/card y 12,5 GB de pico, frente a gemma-4-12B bf16 con 685 min en 2 tarjetas a 435 tok/s/card y 25 GB/card. clef-flash entrena 1,82× más rápido por tarjeta a la mitad de memoria, pero puntúa 0,07 MCC por debajo.

## Requisitos de hardware

- VRAM estimada: el entrenamiento usó 12,5 GB de pico con el tronco en FP8 E4M3 y el adaptador LoRA; la inferencia con el base en FP8 debería situarse en un rango similar (no se publica una medición específica de inferencia).
- GPU recomendadas: AMD Radeon AI PRO R9700 (gfx1201, 31,86 GiB) fue la tarjeta de entrenamiento. Por el requisito de FP8 y ROCm, se recomienda hardware AMD con soporte gfx1201 o NVIDIA con FP8 nativo (H100, L40S) para reproducir el pipeline.
- GPU de consumo: el pico de 12,5 GB sugiere viabilidad en tarjetas con 16 GB o más, siempre que soporten FP8 o se use una ruta alternativa de cuantización; no hay datos publicados de despliegue en consumer GPU.
- Opciones de despliegue: PEFT + Transformers (receta oficial en la model card, con `trust_remote_code=True` y carga del `joint_schema_model.py` del repo base). No se publican recetas para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 793 tok/s por tarjeta en entrenamiento (medido con FP8 single-copy y escala dinámica). No se publica throughput de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MCC (BenchVul) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| clef-flash-titanvul-lora (este) | 18,11 M LoRA sobre base 9B | max-len 1024 en entrenamiento | 0,6360 | Apache 2.0 | Hugging Face |
| gemma-4-12B bf16 full fine-tune | 12B (full) | No disponible | 0,7065 | No disponible | No disponible |
| gemma-4-12B fp8 single + dynamic | 12B (full, 2.000 pares) | No disponible | 0,6709 | No disponible | No disponible |
| clef-flash base zero-shot | 9B backbone + JointSchemaHead | No disponible | 0,3687 | No disponible | Hugging Face |

## Limitaciones y advertencias

- Una única semilla (42) y una sola tarjeta: no hay intervalos de confianza ni validación de robustez estadística.
- El umbral 0,4688 se ajustó sobre el propio conjunto de evaluación, por lo que Accuracy y F1 son optimistas por construcción; MCC y ROC-AUC son libres de umbral.
- La ruta Yes/No de verosimilitud del LM es off-label para clef-flash, que está publicado como *decision model* sin generación libre; el autor señala esto como la causa más probable de que el adaptador quede 0,07 MCC por debajo de gemma-4-12B.
- Longitud máxima de secuencia de 1024 tokens con truncado del 27 % de muestras en el percentil 95 (976 tokens): funciones o parches largos pueden perder contexto y degradar la clasificación.
- El adaptador no genera texto: solo produce una puntuación binaria vulnerable/fixed mediante la ruta Yes/No.
- Idiomas limitados a código e inglés; no hay evaluación en otros idiomas naturales.
- Sesgos conocidos: no se documentan análisis de sesgo por lenguaje de programación, CWE o tipo de repositorio; el subconjunto real-world (n=379) obtiene un MCC 0,074 por debajo del sintético (n=1.720), lo que sugiere posible sobreajuste al dominio sintético.
- Riesgo de alucinación: no aplica en sentido generativo (el modelo no produce texto libre), pero sí existe riesgo de falsos positivos y falsos negativos en la clasificación; la ECE de 0,1594 indica calibración imperfecta de las probabilidades.
- Licencia Apache 2.0 en el adaptador; la licencia del modelo base `Cloudflare/clef-flash` debe verificarse por separado antes de uso comercial.
- Dependencia de `trust_remote_code=True` y del archivo `joint_schema_model.py` del repo base para cargar el modelo: revisar el código antes de desplegar en producción.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/brosnanyuen/clef-flash-titanvul-lora
- Modelo base: https://huggingface.co/Cloudflare/clef-flash
- Repositorio de código y parches (entrenamiento FP8): https://github.com/BrosnanYuen/pytorch_clef_flash_fp8
- Archivos de evaluación incluidos en el repo: `evals/eval_hf_full.json`, `evals/eval_hf_probe.json`, `manifest.json`, `fp8_stats.json`, `train.log`
- Paper, blog o demo adicionales: no disponible
