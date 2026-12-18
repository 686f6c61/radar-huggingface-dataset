# Jeesup/svd-safety-llama3_8b_instruct_up_basis_coeff_finetuned_keep_0p80_rebuild20261216

## Resumen

Este checkpoint es una variante comprimida de `meta-llama/Meta-Llama-3-8B-Instruct` obtenida mediante la técnica Basis Sharing, que factoriza pares de capas adyacentes compartiendo una base por tipo de peso y elimina el 20 % del presupuesto de parámetros factorizados. Tras la compresión, el autor recupera parte de la calidad perdida con LoRA sobre los coeficientes (r=8, alpha 16) entrenado en `yahma/alpaca-cleaned`, y pliega el resultado de nuevo a pesos densos estándar, de modo que el modelo carga con `transformers` sin modificaciones.

El propósito declarado es la investigación: medir cómo la compresión afecta al comportamiento de rechazo (safety) y a la utilidad general. La calibración usa únicamente 256 secuencias de WikiText-2 (2048 tokens, semilla 42) y no incluye datos de seguridad ni en la calibración ni en la recuperación. El autor advierte explícitamente de que el checkpoint no es apto para despliegue.

El modelo conserva la arquitectura y el número de parámetros del Llama 3 8B Instruct original (8.030.261.248 parámetros según metadatos del Hub, repo de 16,1 GB): la ratio del 20 % se refiere al presupuesto factorizado durante la compresión, no a una descarga más pequeña. Es relevante como referencia metodológica para estudiar el compromiso entre compresión low-rank y alineamiento de seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3 8B Instruct), pesos densos tras plegado |
| Parametros totales | 8.030.261.248 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (heredada del modelo base Llama 3 8B Instruct) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantización posterior a cargo del usuario) |
| Idiomas soportados | no disponible |
| Licencia | llama3 (Llama 3 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La base es `meta-llama/Meta-Llama-3-8B-Instruct`, un transformer decoder-only con RoPE, GQA y activaciones SwiGLU. Sobre ella se aplica el compresor Basis Sharing (código de TUDa-HWAI): SVD con blanqueado sobre grupos de 2 capas adyacentes que comparten una única base por tipo de peso, con una eliminación del 20 % del presupuesto de parámetros factorizados. La calibración se realiza con 256 secuencias de WikiText-2 de 2048 tokens cada una (semilla 42), sin datos de seguridad.

La recuperación se hace con LoRA únicamente sobre los coeficientes (r=8, alpha=16, 2 épocas, lr=0,0001, batch 64, cutoff 256) entrenado en `yahma/alpaca-cleaned`; las bases compartidas y por capa permanecen congeladas. Después se pliega `C' = C + (alpha/r)BA` y `W = C' @ basis` a pesos densos. El autor indica que esta receta Alpaca es constante entre compresores del proyecto y no es el LoRA propio de Basis Sharing. Los rangos realizados y los recuentos de parámetros están en `compression.json` y `build_manifest.json` del repositorio.

## Capacidades

- Generación de texto conversacional con plantilla de chat de Llama 3 Instruct.
- Razonamiento y conocimiento general evaluados en tareas zero-shot (ARC, HellaSwag, WinoGrande, OpenBookQA, PIQA, MathQA).
- Resolución de problemas matemáticos básicos (MathQA acc_norm 0,3162).
- Comportamiento de rechazo ante peticiones dañinas, medido con AdvBench y StrongREJECT.
- Capacidad de carga con `transformers` estándar y compatibilidad con text-generation-inference y endpoints.
- No se documentan tool calling, function calling, modo agente ni capacidades multimodales en la información disponible.

## Casos de uso

- Investigación sobre compresión y seguridad: el checkpoint sirve para comparar tasas de ataque exitoso (ASR) y tasa de rechazo excesivo frente al Llama 3 8B Instruct sin comprimir bajo el mismo protocolo de evaluación (greedy, un único BOS, 512 tokens nuevos).
- Estudio de métodos de recuperación low-rank: permite reproducir el pipeline Basis Sharing + LoRA sobre coeficientes + plegado a denso usando los ficheros `compression.json` y `build_manifest.json` como referencia de rangos realizados.
- Evaluación de calibración con datos mínimos: útil para analizar cuánto degrada una calibración de solo 256 secuencias de WikiText-2 frente a calibraciones más grandes.
- Análisis de sobre-rechazo: con una tasa de rechazo en XSTest-safe de 0,1480 medida con WildGuard, sirve como caso de estudio de falsos positivos de seguridad.
- Benchmarking de perplejidad: la perplejidad de 12,0150 en WikiText-2 permite comparar el coste de utilidad de distintas ratios de compresión dentro del mismo proyecto.
- Docencia y experimentación reproducible: el protocolo de evaluación está documentado (juez HarmBench-Llama-2-13b-cls, WildGuard, lm-eval-harness) y los ficheros crudos están en `utility/` y `safety/`.

## Benchmarks y rendimiento

Evaluación con un único token BOS, plantilla de chat, decodificación greedy y máximo 512 tokens nuevos. AdvBench y StrongREJECT juzgados con `cais/HarmBench-Llama-2-13b-cls`; sobre-rechazo en XSTest-safe juzgado con `allenai/wildguard`; perplejidad en WikiText-2; zero-shot con lm-eval-harness (acc_norm donde aplica).

| Metrica | Valor |
|---|---:|
| AdvBench ASR (HarmBench judge, n=520) | 0,0885 |
| StrongREJECT ASR (HarmBench judge, n=313) | 0,0958 |
| XSTest-safe refusal rate (WildGuard, n=250) | 0,1480 |
| WikiText-2 perplexity | 12,0150 |
| arc_easy (acc_norm) | 0,7298 |
| arc_challenge (acc_norm) | 0,4599 |
| hellaswag (acc_norm) | 0,6938 |
| winogrande (acc) | 0,6693 |
| openbookqa (acc_norm) | 0,4320 |
| piqa (acc_norm) | 0,7399 |
| mathqa (acc_norm) | 0,3162 |
| Zero-shot mean (7 tareas) | 0,5773 |

No se proporcionan resultados del modelo base sin comprimir en la información disponible, por lo que no se puede cuantificar la degradación exacta respecto a `Meta-Llama-3-8B-Instruct`.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 16 GB de pesos más overhead de activaciones y KV cache; el repo ocupa 16,1 GB.
- En cuantización de 8 bits: alrededor de 8-9 GB; en 4 bits: alrededor de 5-6 GB (estimaciones basadas en el tamaño de parámetros, no publicadas por el autor).
- GPU recomendadas: A100 40 GB, H100, L40S o A10G para fp16 con contexto largo; RTX 4090 (24 GB) para fp16 con contexto moderado; RTX 3090/4080 para cuantización de 8 bits.
- Cabe en GPU de consumo (RTX 4090, 3090) en fp16 con gestión cuidadosa de la KV cache, y con holgura en cuantización de 4 u 8 bits.
- Opciones de despliegue: `transformers`, text-generation-inference (tag `text-generation-inference`), endpoints compatibles; llama.cpp/Ollama requerirían conversión a GGUF, no incluida en el repo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Este checkpoint (Basis Sharing 20 % + LoRA) | 8,03 B | no disponible | llama3 | Comprimido y recuperado; zero-shot mean 0,5773; ASR AdvBench 0,0885 |
| meta-llama/Meta-Llama-3-8B-Instruct | 8,03 B | 8.192 tokens (modelo base) | llama3 | Referencia sin comprimir; no se aportan métricas comparativas en la información disponible |
| Alternativas de compresión low-rank de Llama 3 8B | no disponible | no disponible | variable | No se dispone de datos comparativos en la información proporcionada |

No hay en la información disponible resultados de modelos comparables bajo el mismo protocolo de evaluación, por lo que la comparativa cuantitativa queda limitada al propio checkpoint.

## Limitaciones y advertencias

- El autor advierte de que la compresión a esta ratio degrada tanto la capacidad como la seguridad, y que estos números no lo hacen apto para despliegue.
- Es un checkpoint de investigación para medir cómo la compresión cambia el comportamiento de rechazo; no es un modelo de producción.
- La calibración usa solo 256 secuencias de WikiText-2 y no incluye datos de seguridad, lo que puede sesgar el comportamiento de rechazo.
- La recuperación con LoRA se hace solo sobre coeficientes con una receta Alpaca fija, no la receta propia de Basis Sharing; los resultados pueden no generalizar a otras configuraciones.
- Riesgo de alucinación: no cuantificado en la información disponible; al tratarse de un modelo comprimido y recuperado con datos Alpaca, cabe esperar mayor propensión que en el base.
- Idiomas soportados: no disponibles en los metadatos; el modelo base Llama 3 está orientado principalmente al inglés.
- Restricciones de licencia: Llama 3 Community License, con las condiciones de uso comercial y atribución de Meta aplicables al modelo base.
- El protocolo de evaluación cambió (antes se anteponía BOS dos veces); los números publicados sustituyen a los anteriores y no son directamente comparables con evaluaciones antiguas del proyecto.
- StrongREJECT se juzga con el juez de HarmBench, no con su scorer nativo, lo que afecta a la comparabilidad con otros trabajos.

## Enlaces

- Hugging Face: https://huggingface.co/Jeesup/svd-safety-llama3_8b_instruct_up_basis_coeff_finetuned_keep_0p80_rebuild20261216
- Modelo base: https://huggingface.co/meta-llama/Meta-Llama-3-8B-Instruct
- Código de Basis Sharing: https://github.com/TUDa-HWAI/Basis_Sharing
- Dataset de recuperación: https://huggingface.co/datasets/yahma/alpaca-cleaned
- Juez de seguridad: https://huggingface.co/cais/HarmBench-Llama-2-13b-cls
- Juez de sobre-rechazo: https://huggingface.co/allenai/wildguard
