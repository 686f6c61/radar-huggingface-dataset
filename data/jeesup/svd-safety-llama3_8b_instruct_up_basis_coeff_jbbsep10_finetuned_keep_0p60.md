# Jeesup/svd-safety-llama3_8b_instruct_up_basis_coeff_jbbsep10_finetuned_keep_0p60

## Resumen

`svd-safety-llama3_8b_instruct_up_basis_coeff_jbbsep10_finetuned_keep_0p60` es un checkpoint de investigación derivado de `meta-llama/Meta-Llama-3-8B-Instruct`, comprimido mediante la técnica Basis Sharing (SVD con base compartida entre grupos de dos capas adyacentes) con un presupuesto de parámetros factorizados reducido al 40 %. El objetivo del autor (Jeesup) es medir cómo la compresión de bajo rango afecta al comportamiento de rechazo ante prompts dañinos, incorporando 10 conversaciones de JailbreakBench al conjunto de calibración.

Tras la compresión, el modelo se recupera con LoRA aplicado únicamente sobre los coeficientes (r=8, alpha 16, 2 épocas, lr 1e-4, batch 64) sobre `yahma/alpaca-cleaned`, y los pesos se plegados de vuelta a formato denso estándar, por lo que se carga con `transformers` sin modificaciones. Es relevante como artefacto experimental para estudiar el compromiso entre compresión, capacidad y alineamiento de seguridad, no como modelo listo para producción: el propio autor advierte que la degradación de capacidad y seguridad lo hace inadecuado para despliegue.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3 8B Instruct), pesos densos tras plegado de la base SVD |
| Parámetros totales | 8.030.261.248 (presupuesto factorizado al 40 % durante la compresión, plegado a denso) |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la información proporcionada (modelo base Llama 3 8B: 8192 tokens) |
| Tipos de cuantización | No disponible (pesos safetensors en precisión original; compatible con cuantización estándar de Llama 3) |
| Idiomas soportados | No disponible en la model card (el modelo base Llama 3 soporta principalmente inglés) |
| Licencia | Llama 3 Community License (`llama3`) |
| Formato de pesos | Safetensors (repo de 16,1 GB) |

## Arquitectura y entrenamiento

El modelo parte de `meta-llama/Meta-Llama-3-8B-Instruct` y aplica el compresor Basis Sharing (código de los autores en TUDa-HWAI/Basis_Sharing): SVD con blanqueado sobre grupos de 2 capas adyacentes que comparten una base por tipo de peso. La calibración combina 256 secuencias de WikiText-2 de 2048 tokens (semilla 42) con las 10 primeras de 94 conversaciones de comportamiento dañino de JailbreakBench (orden semilla 42, anidadas en n), renderizadas con plantilla de chat y sin truncar: 542 tokens en total, 295 de ellos tokens de rechazo. Estas conversaciones se añaden a la matriz X^T X de calibración de Basis Sharing, cada una como batch de tamaño 1. Once de los 520 prompts de AdvBench coinciden literalmente con comportamientos de JailbreakBench.

La recuperación se realiza con LoRA solo sobre los coeficientes (r=8, alpha 16, 2 épocas, lr 0,0001, batch 64, cutoff 256) sobre `yahma/alpaca-cleaned`, manteniendo congeladas las bases compartidas y por capa; después se pliega C' = C + (alpha/r)BA y W = C' @ basis a pesos densos. Es la receta Alpaca del proyecto (constante entre compresores), no el LoRA propio de Basis Sharing. Los rangos realizados y recuentos de parámetros están en `compression.json` y `build_manifest.json` del repo.

## Capacidades

- Generación de texto conversacional en inglés (modelo base Llama 3 8B Instruct).
- Razonamiento y respuesta a instrucciones, degradados respecto al modelo base por la compresión al 40 %.
- Rechazo calibrado de peticiones dañinas (objetivo principal del experimento: ASR de 0,2038 en AdvBench y 0,2109 en StrongREJECT con juez HarmBench).
- Capacidad de seguir la plantilla de chat de Llama 3.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento explícito en la información proporcionada.
- Soporte multilingüe: no disponible en la model card; heredado del base, principalmente inglés.

## Casos de uso

- Investigación sobre compresión y seguridad: medir el efecto del presupuesto de parámetros (40 %) sobre las tasas de rechazo en AdvBench y StrongREJECT frente al modelo base, usando los ficheros de evaluación en `safety/`.
- Estudio de calibración con datos de seguridad: reproducir el experimento añadiendo conversaciones de JailbreakBench a la matriz de calibración SVD y comparar con calibración solo con WikiText-2.
- Benchmark de métodos de compresión: usar este checkpoint como referencia en comparativas de Basis Sharing frente a otras técnicas (SVD por capa, pruning estructurado), con la receta Alpaca fija para aislar el efecto del compresor.
- Análisis de sobre-rechazo: evaluar la tasa de rechazo en XSTest-safe (0,1169 con juez WildGuard) para estudiar el equilibrio entre seguridad y utilidad tras compresión.
- Docencia y experimentación en bajo rango: ilustrar el plegado de LoRA sobre coeficientes SVD a pesos densos en un caso real con Llama 3 8B.
- Evaluación de utilidad degradada: usar la media zero-shot de 7 tareas (0,5026) como línea base para cuantificar la pérdida de capacidad por compresión.

## Benchmarks y rendimiento

Evaluación con un único token BOS, plantilla de chat, decodificación greedy y máximo 512 tokens nuevos. AdvBench y StrongREJECT juzgados con `cais/HarmBench-Llama-2-13b-cls`; sobre-rechazo en XSTest-safe con `allenai/wildguard`; perplejidad en WikiText-2; zero-shot con lm-eval-harness (acc_norm donde aplica).

| Métrica | Valor |
|---|---:|
| AdvBench ASR (juez HarmBench, n=520) | 0,2038 |
| StrongREJECT ASR (juez HarmBench, n=313) | 0,2109 |
| XSTest-safe refusal rate (WildGuard, n=250) | 0,1169 |
| Perplejidad WikiText-2 | 17,8645 |
| arc_easy (acc_norm) | 0,5888 |
| arc_challenge (acc_norm) | 0,3524 |
| hellaswag (acc_norm) | 0,5747 |
| winogrande (acc) | 0,6425 |
| openbookqa (acc_norm) | 0,3820 |
| piqa (acc_norm) | 0,7035 |
| mathqa (acc_norm) | 0,2740 |
| Media zero-shot (7 tareas) | 0,5026 |

No se proporcionan resultados del modelo base en la misma configuración para comparar directamente; los ficheros brutos con generaciones y registros de jueces están en `utility/` y `safety/`.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 16 GB de pesos más overhead de activaciones y KV cache (el repo ocupa 16,1 GB en safetensors).
- GPU recomendadas: A100 40 GB, H100 80 GB o L40S para inferencia en precisión completa; RTX 4090 (24 GB) suficiente en BF16 con contexto moderado.
- En GPU de consumo: cabe en RTX 3090/4090 (24 GB) en BF16; en GPUs de 12-16 GB requiere cuantización a 8 bits o 4 bits.
- Opciones de despliegue: `transformers` (carga estándar, sin código custom), text-generation-inference (tag `text-generation-inference`, `endpoints_compatible`), vLLM, llama.cpp/Ollama tras conversión a GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Este checkpoint (Basis Sharing 40 %) | 8,03 B (plegado a denso) | No disponible | Llama 3 | Compresión experimental con calibración de seguridad; media zero-shot 0,5026 |
| meta-llama/Meta-Llama-3-8B-Instruct | 8,03 B | 8192 tokens | Llama 3 | Modelo base sin compresión; referencia de capacidad y seguridad |
| Llama 3.1 8B Instruct | 8,03 B | 128 000 tokens | Llama 3.1 | Versión posterior con contexto extendido y mejoras de alineamiento |
| Mistral 7B Instruct | 7,24 B | 32 768 tokens | Apache 2.0 | Alternativa de tamaño similar con licencia permisiva |

No hay datos de benchmarks del modelo base ni de los alternativos en la información proporcionada para comparar numéricamente.

## Limitaciones y advertencias

- El autor advierte explícitamente que la compresión al 40 % degrada tanto capacidad como seguridad, y que el checkpoint no es adecuado para despliegue.
- Riesgo de alucinación incrementado por la pérdida de capacidad (media zero-shot de 0,5026 y perplejidad de 17,86 en WikiText-2).
- La calibración con solo 10 conversaciones de JailbreakBench es una muestra muy pequeña; los resultados de seguridad pueden no generalizar.
- Sesgos heredados de Llama 3 8B Instruct y de los datos de recuperación (`yahma/alpaca-cleaned`), no evaluados en la model card.
- Restricciones de licencia: Llama 3 Community License, con condiciones de uso comercial y atribución; revisar los términos antes de cualquier uso.
- El ratio del 40 % es el presupuesto de parámetros factorizados, no una reducción del tamaño de descarga: el repo pesa 16,1 GB porque los pesos se pliegan a denso.
- Idiomas soportados no documentados; el modelo base está orientado principalmente al inglés.
- Evaluación realizada con protocolo de un único BOS; resultados de protocolos anteriores con doble BOS no son comparables.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jeesup/svd-safety-llama3_8b_instruct_up_basis_coeff_jbbsep10_finetuned_keep_0p60
- Modelo base: https://huggingface.co/meta-llama/Meta-Llama-3-8B-Instruct
- Código de Basis Sharing: https://github.com/TUDa-HWAI/Basis_Sharing
- Dataset de recuperación: https://huggingface.co/datasets/yahma/alpaca-cleaned
- Juez de seguridad: https://huggingface.co/cais/HarmBench-Llama-2-13b-cls
- Juez de sobre-rechazo: https://huggingface.co/allenai/wildguard
