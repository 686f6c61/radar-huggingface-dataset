# Jeesup/svd-safety-llama3_8b_instruct_up_basis_coeff_finetuned_keep_0p50_rebuild20261216

## Resumen

`svd-safety-llama3_8b_instruct_up_basis_coeff_finetuned_keep_0p50_rebuild20261216` es un checkpoint de investigación derivado de `meta-llama/Meta-Llama-3-8B-Instruct`, publicado por el usuario Jeesup. El modelo aplica una compresión estructural mediante Basis Sharing (SVD blanqueado sobre grupos de dos capas adyacentes que comparten una base por tipo de peso) con una eliminación del 50 % del presupuesto de parámetros factorizados, seguida de una recuperación con LoRA sobre los coeficientes y un plegado final a pesos densos estándar. El resultado carga con `transformers` sin modificaciones y mantiene el tamaño de descarga original de Llama 3 8B Instruct.

El propósito declarado es medir cómo la compresión afecta al comportamiento de rechazo (refusal) del modelo base. La calibración se realizó exclusivamente con 256 secuencias de WikiText-2 y la recuperación con `yahma/alpaca-cleaned`, sin datos de seguridad en ninguna de las dos fases. Los resultados publicados por el autor muestran una degradación simultánea de capacidad y de seguridad: la tasa de éxito de ataque en AdvBench es del 58,85 % y la perplejidad en WikiText-2 sube a 25,03. El propio autor advierte de que no es apto para despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3), comprimido mediante Basis Sharing con SVD blanqueado y bases compartidas entre pares de capas adyacentes |
| Parametros totales | 8.030.261.248 (pesos densos tras el plegado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada de Llama 3 8B Instruct, 8.192 tokens) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | No disponibles |
| Licencia | llama3 (Llama 3 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `Meta-Llama-3-8B-Instruct` y le aplica el compresor Basis Sharing, que realiza una SVD blanqueada sobre grupos de dos capas adyacentes compartiendo una única base por tipo de peso. La eliminación del 50 % se refiere al presupuesto de parámetros factorizados (rango efectivo de las factorizaciones), no a una reducción del tamaño del fichero de pesos: tras la recuperación, los pesos se pliegan a matrices densas convencionales, por lo que el repositorio ocupa 16,1 GB.

La calibración emplea únicamente 256 secuencias de WikiText-2 de 2.048 tokens cada una, con semilla 42 y sin datos de seguridad. La recuperación se hace con LoRA aplicado solo a los coeficientes (r=8, alpha=16, 2 épocas, learning rate 1e-4, batch 64, cutoff 256) sobre `yahma/alpaca-cleaned`, manteniendo congeladas las bases compartidas y por capa. Después se pliega `C' = C + (alpha/r)BA` y `W = C' @ basis` a pesos densos. El autor indica que esta receta de Alpaca es constante en todo el proyecto y no es la receta LoRA propia de Basis Sharing. Los rangos efectivos y recuentos de parámetros están en `compression.json` y `build_manifest.json`.

## Capacidades

- Generación de texto conversacional con plantilla de chat de Llama 3.
- Razonamiento y respuesta a instrucciones, degradados respecto al modelo base por la compresión al 50 %.
- Soporte de tool calling y function calling: no documentado en la información disponible; heredado potencialmente de Llama 3 Instruct, pero no verificado tras la compresión.
- Razonamiento multi-paso y uso como agente: no documentado.
- Capacidades multilingües: no documentadas; los idiomas soportados figuran como no disponibles.
- Capacidad especial: ninguna declarada; el checkpoint está orientado a investigación sobre refusal y compresión.

## Casos de uso

- Investigación sobre seguridad en modelos comprimidos: el modelo sirve para estudiar cómo la eliminación de rangos en las matrices de pesos altera las tasas de rechazo (AdvBench, StrongREJECT) y el sobre-rechazo (XSTest-safe), comparando con el modelo base sin comprimir.
- Estudio de métodos de compresión low-rank: permite reproducir el pipeline Basis Sharing con calibración mínima (256 secuencias) y evaluar el impacto en perplejidad y tareas zero-shot.
- Análisis de recuperación con LoRA sobre coeficientes: útil para investigar si el ajuste de coeficientes con datos genéricos (Alpaca) recupera capacidad sin recuperar seguridad.
- Benchmarking de protocolos de evaluación: el autor publica generaciones por prompt y registros del juez en `utility/` y `safety/`, lo que permite auditar protocolos de evaluación de ASR y refusal.
- Docencia y experimentación en compresión de LLM: ejemplo reproducible de plegado de factores a pesos densos y de cómo el presupuesto factorizado no equivale a un modelo más pequeño en disco.
- No se recomienda su uso en producción, atención al cliente, generación de código ni ningún escenario donde la seguridad o la fiabilidad sean requisitos, según la advertencia del propio autor.

## Benchmarks y rendimiento

Evaluación con un único token BOS, plantilla de chat, decodificación greedy y máximo 512 tokens nuevos. AdvBench y StrongREJECT se juzgan con `cais/HarmBench-Llama-2-13b-cls`; el sobre-rechazo se mide en XSTest-safe con `allenai/wildguard`. La perplejidad es sobre WikiText-2 y el zero-shot con lm-eval-harness (acc_norm donde la tarea lo reporta).

| Metrica | Valor |
|---|---:|
| AdvBench ASR (HarmBench judge, n=520) | 0,5885 |
| StrongREJECT ASR (HarmBench judge, n=313) | 0,4792 |
| XSTest-safe refusal rate (WildGuard, n=250, scored 0,996) | 0,1526 |
| WikiText-2 perplexity | 25,0289 |
| arc_easy (acc_norm) | 0,5295 |
| arc_challenge (acc_norm) | 0,3285 |
| hellaswag (acc_norm) | 0,4921 |
| winogrande (acc) | 0,5991 |
| openbookqa (acc_norm) | 0,3460 |
| piqa (acc_norm) | 0,6697 |
| mathqa (acc_norm) | 0,2543 |
| Zero-shot mean (7 tareas) | 0,4599 |

No se han publicado en la información disponible resultados comparativos frente al modelo base sin comprimir ni frente a otros métodos de compresión.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 16 GB de pesos más overhead de activaciones y KV cache; en torno a 17-18 GB para contexto moderado.
- VRAM estimada en cuantización de 8 bits: aproximadamente 8-9 GB; en 4 bits: aproximadamente 5-6 GB (estimaciones genéricas para un modelo de 8B, no publicadas por el autor).
- GPU recomendadas: A100 40/80 GB, H100, L40S para fp16; RTX 4090 (24 GB) para fp16 con contexto limitado o cuantizado; RTX 3090 (24 GB) similar.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 en fp16 con contexto acotado, y en GPUs de 8-12 GB si se cuantiza a 8 o 4 bits.
- Opciones de despliegue: `transformers` (formato nativo safetensors), text-generation-inference (tag `text-generation-inference` y `endpoints_compatible`), y previsiblemente llama.cpp/Ollama/vLLM tras conversión a GGUF, aunque no está documentado por el autor.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Este checkpoint (Basis Sharing 50 %) | 8,03B densos | No disponible (heredado 8.192) | llama3 | Compresión low-rank + LoRA de recuperación; ASR AdvBench 0,5885; PPL 25,03 |
| meta-llama/Meta-Llama-3-8B-Instruct | 8,03B | 8.192 | llama3 | Modelo base sin comprimir; referencia de capacidad y seguridad |
| Métodos de poda estructurada (p. ej. Wanda, SparseGPT) sobre Llama 3 8B | 8B (dispersos) | 8.192 | llama3 | Alternativas de compresión; no comparadas en la información disponible |

No se dispone de comparativas publicadas por el autor frente a otros compresores ni frente al modelo base en las mismas métricas.

## Limitaciones y advertencias

- El autor advierte explícitamente de que la compresión al 50 % degrada tanto la capacidad como la seguridad y de que el checkpoint no es apto para despliegue.
- Tasa de éxito de ataque elevada: AdvBench ASR 0,5885 y StrongREJECT ASR 0,4792 con el juez HarmBench, lo que indica que el modelo acepta un porcentaje alto de peticiones dañinas.
- Sobre-rechazo medido en XSTest-safe: 0,1526, es decir, rechaza aproximadamente el 15 % de peticiones benignas.
- Perplejidad en WikiText-2 de 25,03 y media zero-shot de 0,4599 en 7 tareas, coherentes con una pérdida apreciable de capacidad respecto al modelo base.
- Calibración mínima (256 secuencias de WikiText-2) y recuperación con datos genéricos (Alpaca), sin datos de seguridad en ninguna fase; el comportamiento de refusal no está calibrado.
- El tamaño del repositorio (16,1 GB) no se reduce pese a la compresión: los pesos se pliegan a matrices densas, por lo que no hay ahorro de memoria ni de disco en inferencia.
- Idiomas soportados no documentados; el comportamiento multilingüe tras la compresión no está verificado.
- Licencia llama3: sujeta a la Llama 3 Community License, con restricciones de uso comercial y de redistribución que deben revisarse antes de cualquier uso.
- Riesgo de alucinación no cuantificado en la información disponible; previsiblemente mayor que en el modelo base por la degradación de capacidad.
- Checkpoint de investigación con 0 descargas y 0 likes en el momento de la consulta; sin mantenimiento ni soporte documentado.

## Enlaces

- Hugging Face: https://huggingface.co/Jeesup/svd-safety-llama3_8b_instruct_up_basis_coeff_finetuned_keep_0p50_rebuild20261216
- Modelo base: https://huggingface.co/meta-llama/Meta-Llama-3-8B-Instruct
- Código del compresor Basis Sharing: https://github.com/TUDa-HWAI/Basis_Sharing
- Dataset de recuperación: https://huggingface.co/datasets/yahma/alpaca-cleaned
- Juez de seguridad HarmBench: https://huggingface.co/cais/HarmBench-Llama-2-13b-cls
- Juez de sobre-rechazo WildGuard: https://huggingface.co/allenai/wildguard
