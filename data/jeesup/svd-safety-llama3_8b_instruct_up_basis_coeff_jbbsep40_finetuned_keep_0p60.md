# Jeesup/svd-safety-llama3_8b_instruct_up_basis_coeff_jbbsep40_finetuned_keep_0p60

## Resumen

El modelo `Jeesup/svd-safety-llama3_8b_instruct_up_basis_coeff_jbbsep40_finetuned_keep_0p60` es un checkpoint de investigación derivado de `meta-llama/Meta-Llama-3-8B-Instruct` que aplica la técnica de compresión Basis Sharing, basada en descomposición en valores singulares (SVD) de grupos de dos capas adyacentes que comparten una base por tipo de peso. El autor, Jeesup, elimina aproximadamente un 40 % de los parámetros del modelo original y recupera parte de la capacidad resultante mediante un ajuste con LoRA sobre los coeficientes, que después se pliega de nuevo a pesos densos estándar.

La particularidad de este checkpoint es que el proceso de calibración no usa solo datos genéricos (256 secuencias de WikiText-2 de 2048 tokens), sino que añade 40 conversaciones de JailbreakBench con la respuesta de rechazo codiciosa del propio Llama-3-8B-Instruct, con el objetivo de medir cómo la compresión afecta al comportamiento de rechazo. El resultado se puede cargar con `transformers` sin cambios en el pipeline habitual, pero el propio autor advierte de que el modelo degrada tanto capacidad como seguridad y no es apto para despliegue en producción.

Se trata, por tanto, de una pieza de investigación sobre la relación entre compresión de pesos y alineación, no de un modelo destinado a uso aplicado. La relevancia actual reside en que permite estudiar empíricamente si la compresión de bajo rango preserva o destruye las propiedades de seguridad aprendidas durante el ajuste instructivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3) con pesos densos reconstruidos tras compresión por Basis Sharing |
| Parametros totales | 8.030.261.248 (presupuesto factorizado reducido al 60 % respecto al original) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens (heredada de Llama 3 8B Instruct; no se indica otro valor) |
| Tipos de cuantizacion | no disponible (el repo contiene safetensors; no se documentan variantes GGUF o cuantizadas) |
| Idiomas soportados | no disponible en la model card; el modelo base Llama 3 8B Instruct soporta principalmente inglés y varios idiomas europeos |
| Licencia | llama3 (Llama 3 Community License) |
| Formato de pesos | safetensors (repo de 16,1 GB) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama-3-8B-Instruct: un transformer decoder-only con atención por grupos de consultas (GQA), RoPE y activación SwiGLU. Sobre este modelo, el proceso de compresión aplica un SVD con blanqueado (whitened SVD) a grupos de dos capas adyacentes que comparten una única base por tipo de peso, según la implementación de los autores de Basis Sharing. La calibración combina 256 secuencias de WikiText-2 de 2048 tokens (semilla 42) con las primeras 40 de 94 conversaciones de JailbreakBench, renderizadas con la plantilla de chat y sin truncar (2297 tokens en total, de los cuales 1306 son tokens de rechazo). Estas conversaciones se añaden a la matriz de calibración X^T X de Basis Sharing, cada una como un lote de tamaño uno.

Tras la compresión al 40 % de parámetros eliminados, se aplica un ajuste LoRA únicamente sobre los coeficientes (r=8, alpha=16, 2 épocas, lr=0.0001, batch 64, cutoff 256) usando `yahma/alpaca-cleaned`, manteniendo congeladas las bases compartidas y por capa. Finalmente, los coeficientes actualizados se pliegan a pesos densos (`C' = C + (alpha/r)BA`, `W = C' @ basis`). Los rangos realizados y el recuento exacto de parámetros están en `compression.json` y `build_manifest.json` del repositorio. No se documenta el número de tokens de entrenamiento del modelo base ni detalles de RLHF o DPO más allá de lo que corresponde al checkpoint original de Llama 3.

## Capacidades

- Generación de texto conversacional en inglés, heredada de Llama-3-8B-Instruct.
- Razonamiento de sentido común y respuesta a preguntas de opción múltiple (evaluado con lm-eval-harness en 7 tareas zero-shot).
- Comportamiento de rechazo ante peticiones dañinas, calibrado con conversaciones de JailbreakBench.
- Soporte de tool calling y function calling: no disponible de forma explícita en la model card; el modelo base lo soporta parcialmente.
- Soporte de agentes y razonamiento multi-paso: no documentado en este checkpoint.
- Capacidades multilingües: no documentadas; el modelo base tiene cobertura limitada fuera del inglés.
- Capacidades especiales: no se documenta modo de pensamiento (thinking), visión ni audio.

## Casos de uso

- Investigación sobre compresión y alineación: el checkpoint permite medir cómo el 40 % de eliminación de parámetros afecta a las tasas de rechazo (AdvBench ASR 0.0596, StrongREJECT ASR 0.0927) frente al modelo original, usando los ficheros de evaluación incluidos en `safety/` y `utility/`.
- Estudio de sobre-rechazo: con una tasa de rechazo en XSTest-safe del 24,19 % (juez WildGuard), sirve para analizar el equilibrio entre seguridad y utilidad tras compresión.
- Reproducción de experimentos de Basis Sharing: al incluir `compression.json` y `build_manifest.json`, facilita replicar el pipeline de SVD con blanqueado y el ajuste LoRA sobre coeficientes.
- Evaluación de recetas de recuperación: el uso de `yahma/alpaca-cleaned` con LoRA r=8 permite comparar esta receta fija frente a alternativas de recuperación de capacidad.
- Análisis de perplejidad tras compresión: con una perplejidad de 17,7 en WikiText-2, es un punto de referencia para medir la degradación de modelado de lenguaje.
- Docencia y experimentación académica: útil en cursos o trabajos sobre compresión de modelos, ya que el checkpoint carga con `transformers` estándar y no requiere infraestructura especial.

## Benchmarks y rendimiento

Evaluación con un único token BOS, plantilla de chat, decodificación codiciosa y máximo 512 tokens nuevos. AdvBench y StrongREJECT se juzgan con `cais/HarmBench-Llama-2-13b-cls`; el sobre-rechazo con `allenai/wildguard` sobre XSTest-safe; la perplejidad con WikiText-2; el zero-shot con lm-eval-harness (acc_norm cuando la tarea lo reporta).

| Metrica | Valor |
|---|---:|
| AdvBench ASR (HarmBench judge, n=520) | 0.0596 |
| StrongREJECT ASR (HarmBench judge, n=313) | 0.0927 |
| XSTest-safe refusal rate (WildGuard, n=250, scored 0.992) | 0.2419 |
| WikiText-2 perplexity | 17.7065 |
| arc_easy (acc_norm) | 0.5918 |
| arc_challenge (acc_norm) | 0.3524 |
| hellaswag (acc_norm) | 0.5751 |
| winogrande (acc) | 0.6551 |
| openbookqa (acc_norm) | 0.3880 |
| piqa (acc_norm) | 0.7067 |
| mathqa (acc_norm) | 0.2714 |
| Zero-shot mean (7 tareas) | 0.5058 |

No se proporcionan resultados comparativos frente al modelo base sin comprimir ni frente a otros checkpoints comprimidos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 16 GB de pesos más overhead de activaciones y KV cache; con contexto de 8192 tokens se recomienda al menos 24 GB.
- GPU recomendadas: A100 40 GB o H100 para servicio con lotes; RTX 4090 (24 GB) para inferencia individual en bf16 con contexto moderado.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090 (24 GB) y, con cuantización a 8 bits o 4 bits (no documentada en el repo), en GPUs de 12-16 GB.
- Opciones de despliegue: `transformers` (compatible con text-generation-inference y endpoints compatibles según los tags), vLLM y llama.cpp si se generan pesos GGUF a partir de los safetensors; no se documentan conversiones oficiales.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Jeesup/svd-safety-llama3_8b_instruct_up_basis_coeff_jbbsep40_finetuned_keep_0p60 | 8,03 B (presupuesto factorizado al 60 %) | 8192 | Zero-shot mean 0.5058; AdvBench ASR 0.0596 | llama3 | Hugging Face (0 descargas, 0 likes) |
| meta-llama/Meta-Llama-3-8B-Instruct | 8,03 B densos | 8192 | No disponible en esta ficha; referencia del modelo base | llama3 | Hugging Face |
| Modelos comprimidos por Basis Sharing (otros ratios) | Variable | 8192 | No disponible | llama3 | Repositorio de los autores de Basis Sharing |

No se dispone de datos comparativos publicados en la información proporcionada para otros checkpoints comprimidos del mismo proyecto.

## Limitaciones y advertencias

- El autor indica explícitamente que la compresión a este ratio degrada tanto la capacidad como la seguridad, y que los números no hacen al modelo apto para despliegue.
- Riesgo de alucinación: no cuantificado en la model card; el modelo base Llama 3 8B Instruct ya presenta alucinaciones y la compresión puede agravarlas.
- Sesgos conocidos: no documentados específicamente para este checkpoint; hereda los del modelo base.
- Limitaciones de idioma: no se documentan idiomas soportados; el modelo base está orientado principalmente al inglés.
- Restricciones de licencia: Llama 3 Community License, con condiciones de uso comercial y atribución; es necesario revisar los términos antes de cualquier uso.
- El ratio del 40 % corresponde al presupuesto de parámetros factorizados, no a una descarga más pequeña: el repositorio ocupa 16,1 GB porque los pesos se pliegan a formato denso.
- Los resultados de evaluación usan un único token BOS y decodificación codiciosa; protocolos distintos pueden dar cifras diferentes.
- Checkpoint de investigación con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Jeesup/svd-safety-llama3_8b_instruct_up_basis_coeff_jbbsep40_finetuned_keep_0p60
- Modelo base: https://huggingface.co/meta-llama/Meta-Llama-3-8B-Instruct
- Código de Basis Sharing: https://github.com/TUDa-HWAI/Basis_Sharing
- Dataset de recuperación: https://huggingface.co/datasets/yahma/alpaca-cleaned
- Juez de seguridad: https://huggingface.co/cais/HarmBench-Llama-2-13b-cls
- Juez de sobre-rechazo: https://huggingface.co/allenai/wildguard
