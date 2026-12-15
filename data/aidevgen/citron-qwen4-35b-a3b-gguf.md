# aidevgen/Citron-Qwen4-35B-A3B-GGUF

## Resumen
Citron-Qwen4-35B-A3B-GGUF es una cuantización experimental en formato GGUF del modelo Qwen4-35B-A3B, publicada por el usuario aidevgen. Se trata de una variante intermedia de investigación que parte de la receta de tensores densos de la variante Pomelo y que, además, rebaja los tensores de expertos enrutados a Q3_K en las 40 capas MoE activas. El autor la etiqueta explícitamente como `failed-quality-gate` y no la recomienda para uso en producción.

El modelo resuelve un problema de investigación concreto: medir hasta dónde se puede comprimir un MoE de 35B de parámetros (56.376.690.560 parámetros totales según los metadatos del Hub) sin salirse de un presupuesto de pérdida de calidad predefinido. El resultado es negativo: la divergencia KL media frente al fichero original `UD-Q4_K_M` es de 0,136695 ± 0,005832, por encima del umbral estricto (KL ≤ 0,024) y también del presupuesto laxo de ~0,10 aprobado por el autor.

Su relevancia ahora es metodológica: documenta de forma transparente un callejón sin salida en la cuantización agresiva de expertos MoE, con datos reproducibles y comparables con otras variantes del mismo proyecto (Lime, Mango, Pomelo, Cherry, Durian, Yuzu, Kiwi). No es un modelo para desplegar, sino una referencia para quien investigue cuantización de MoE en llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (arquitectura GGUF `qwen4exp`), con bloque MTP/next-token-prediction en el bloque 40 |
| Parametros totales | 56.376.690.560 (metadatos del Hub); el nombre comercial indica 35B-A3B |
| Parametros activos | 3B (según el sufijo A3B del nombre; no detallado en la model card) |
| Longitud de contexto | No disponible en la model card; el ejemplo de ejecución usa `-c 8192` |
| Tipos de cuantizacion | GGUF mixto: Q3_K (expertos enrutados), Q4_K (tensores densos, `ssm_beta_alpha`, hyper-connections, `output.weight`), Q5_K (`token_embd.weight`, bloque 40 MTP), Q6_K (`attn_q`, `attn_k`, `attn_v`, `attn_output`), Q8_0 (FFN de expertos compartidos) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF, dividido en dos partes (`-00001-of-00002.gguf` y `-00002-of-00002.gguf`); tamaño del repo 28,0 GB |

## Arquitectura y entrenamiento
El fichero es una cuantización, no un modelo entrenado desde cero. La arquitectura subyacente es `qwen4exp`, un transformer con mezcla de expertos (MoE) de 40 capas activas, más un bloque 40 de predicción del siguiente token (MTP) que el test de calidad no utiliza. Los tensores de expertos compartidos (`ffn_*_shexp`) se mantienen en Q8_0, lo que preserva la rama densa del MoE, mientras que los expertos enrutados (`ffn_gate_exps`, `ffn_up_exps`, `ffn_down_exps`) se degradan a Q3_K.

La receta de cuantización se construye sobre el fichero `UD-Q4_K_M` de Unsloth (`unsloth/Qwen4-35B-A3B-GGUF`, Apache-2.0), que a su vez cuantiza `Qwen/Qwen4-35B-A3B`. Los metadatos GGUF conservan `general.quantized_by = Unsloth`. La parte 1 contiene el fichero de Unsloth con los grupos de tensores indicados re-cuantizados por aidevgen; el resto de tensores (embeddings, router, cabeza MTP y expertos enrutados no listados) se copian sin cambios. La parte 2 completa el split. No hay información sobre datos de entrenamiento, tokens vistos, RLHF/DPO ni innovaciones de decodificación, porque el autor no entrenó el modelo base.

## Capacidades
- Generación de texto conversacional en inglés (`pipeline_tag: text-generation`, etiqueta `conversational`).
- Razonamiento y generación de código heredados del modelo base Qwen4-35B-A3B, aunque degradados por la cuantización Q3_K de expertos.
- Soporte de plantilla de chat mediante `--jinja` en llama.cpp.
- Compatible con endpoints (`endpoints_compatible` en los tags del Hub).
- Capacidades multilingües: limitadas al inglés según la model card.
- No se documentan capacidades de visión, audio, tool calling ni modo de razonamiento explícito en la información disponible.

## Casos de uso
- Investigación en cuantización de MoE: reproducir el protocolo de quality gate (10 chunks, `n_ctx=512`, KLD frente a `UD-Q4_K_M`) para comparar el efecto de bajar expertos enrutados a Q3_K frente a mantenerlos en Q4_K o Q5_K.
- Validación de pipelines de cuantización en llama.cpp: usar el fichero como caso de prueba para verificar que las herramientas de cuantización mixta (Q3_K/Q4_K/Q5_K/Q6_K/Q8_0) generan splits de dos partes correctamente cargables con llama.cpp b12969 o superior.
- Estudio de colas pesadas en divergencia: el max KLD de 5,14 y el percentil 95 de 0,520 permiten analizar qué tokens concretos divergen y por qué, algo útil para diseñar recetas de cuantización selectiva.
- Benchmarking de motores alternativos: comparar el comportamiento de ik_llama.cpp y del motor aidevgen frente a llama.cpp estándar con un fichero de calidad conocida y degradada.
- Docencia y divulgación técnica: ilustrar con un ejemplo real por qué la cuantización de expertos MoE a 3 bits no es gratuita, usando las métricas publicadas (same-top 85,922 %, PPL ratio 1,020078).
- Referencia negativa en selección de variantes: servir de línea base para justificar la elección de Mango (CPU), Cherry (GPU) o Durian (sin censura) en lugar de variantes `_e3`.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor indica explícitamente que no se realizaron pruebas de precisión ni mediciones de velocidad para este fichero; solo se ejecutó el quality gate de divergencia KL.

| Metrica (quality gate KLD) | Citron | Lime | Umbral estricto | Presupuesto laxo |
|---|---|---|---|---|
| Mean KLD | 0,136695 ± 0,005832 | 0,1516 | ≤ 0,024 | ≤ 0,10 |
| Same top-token | 85,922 % ± 0,689 % | 84,98 % | ≥ 93 % | No disponible |
| PPL(Q)/PPL(base) | 1,020078 ± 0,014029 | No disponible | No disponible | No disponible |
| Median KLD | 0,048 | No disponible | No disponible | No disponible |
| Percentil 95 KLD | 0,520 | No disponible | No disponible | No disponible |
| Max KLD | 5,14 | No disponible | No disponible | No disponible |

Protocolo: 10 chunks, `n_ctx=512`, comparado contra `Qwen4-35B-A3B-UD-Q4_K_M`. El resultado falla el umbral estricto por un factor de aproximadamente 5,7x y también supera el presupuesto laxo de 0,10.

## Requisitos de hardware
- VRAM/RAM estimada para inferencia: el repo ocupa 28,0 GB en dos ficheros GGUF; la carga completa requiere del orden de 28 GB de memoria más overhead de contexto KV (el ejemplo usa `-c 8192`).
- GPU recomendadas: no disponible en la información proporcionada; el autor no publica mediciones de VRAM ni de velocidad para esta variante.
- Cabe en GPU de consumo: no disponible; el tamaño de 28 GB excede la VRAM de tarjetas de consumo habituales (RTX 4090 con 24 GB), por lo que previsiblemente requiere offload parcial o CPU.
- Opciones de despliegue: llama.cpp b12969 o superior (con descarga automática de ambas partes mediante `llama-server -hf aidevgen/Citron-Qwen4-35B-A3B-GGUF`), ik_llama.cpp y el motor aidevgen (repositorio GitHub referenciado en la model card).
- Ejemplo de ejecución con offload: `llama-server -m ./Citron-Qwen4-35B-A3B-00001-of-00002.gguf -ngl 0 -ot per_layer_token_embd.weight=CPU -c 8192 --jinja`.
- Latencia y throughput: no disponibles; el autor no realizó mediciones de velocidad.

## Comparativa con modelos similares

| Variante | Receta de cuantización | Mean KLD | Same top-token | Estado | Licencia |
|---|---|---|---|---|---|
| Citron (este fichero) | Pomelo + expertos enrutados a Q3_K | 0,136695 | 85,922 % | Fallido (research) | Apache-2.0 |
| Lime | Mango + expertos enrutados a Q3_K | 0,1516 | 84,98 % | Fallido (research) | Apache-2.0 |
| Pomelo | Receta de tensores densos (base de Citron) | No disponible | No disponible | Variante publicada | Apache-2.0 |
| Mango | Finalista CPU | No disponible | No disponible | Recomendado para CPU | Apache-2.0 |
| Cherry | Finalista GPU máxima velocidad | No disponible | No disponible | Recomendado para GPU | Apache-2.0 |
| Durian | Finalista CPU sin censura | No disponible | No disponible | Recomendado (uncensored) | Apache-2.0 |
| Kiwi | Expertos 1-bit UD-IQ1_S (~21 GB) | ~3x pérdida de Mango | No disponible | Para máquinas de poca RAM | Apache-2.0 |

Todas las variantes derivan de `Qwen/Qwen4-35B-A3B` vía `unsloth/Qwen4-35B-A3B-GGUF` y comparten licencia Apache-2.0. Citron mejora ligeramente a Lime en KLD y same-top, consistente con que la receta densa de Pomelo ya era menos lossy que la de Mango antes de tocar los expertos.

## Limitaciones y advertencias
- El autor marca explícitamente el fichero como `failed-quality-gate` y no recomendado para producción.
- Falla el quality gate estricto (KL ≤ 0,024) por ~5,7x y el presupuesto laxo de 0,10 (0,137 frente a 0,10).
- Distribución de KLD con cola pesada: mediana 0,048, percentil 95 0,520 y máximo 5,14, lo que implica que una minoría de tokens diverge de forma severa.
- No se han medido precisión en tareas ni velocidad; no hay datos de MMLU, HumanEval ni similares.
- Idiomas: solo inglés según la model card; no hay soporte multilingüe documentado.
- Contexto: no se documenta la longitud máxima soportada; el ejemplo usa 8192 tokens.
- Licencia Apache-2.0: permite uso comercial, pero el estado de calidad del fichero desaconseja su uso en producción con independencia de la licencia.
- Riesgo de alucinación y sesgos: no evaluados en esta variante; el autor no realizó pruebas de precisión.
- El bloque 40 (MTP) se mantiene en Q5_K y no se usa en el test de calidad; su comportamiento en inferencia real no está validado.
- Los metadatos GGUF registran `general.quantized_by = Unsloth`, lo que puede confundir sobre el origen real de la cuantización.

## Enlaces
- Hugging Face: https://huggingface.co/aidevgen/Citron-Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Pomelo (receta densa base): https://huggingface.co/aidevgen/Pomelo-Qwen4-35B-A3B-GGUF
- Lime (misma receta `_e3` sobre Mango): https://huggingface.co/aidevgen/Lime-Qwen4-35B-A3B-GGUF
- Mango (finalista CPU): https://huggingface.co/aidevgen/Mango-Qwen4-35B-A3B-GGUF
- Cherry (finalista GPU): https://huggingface.co/aidevgen/Cherry-Qwen4-35B-A3B-GPU-GGUF
- Durian (sin censura): https://huggingface.co/aidevgen/Durian-Qwen4-35B-A3B-Uncensored-GGUF
- Lemon: https://huggingface.co/aidevgen/Lemon-Qwen4-35B-A3B-GGUF
- Yuzu: https://huggingface.co/aidevgen/Yuzu-Qwen4-35B-A3B-GGUF
- Kiwi (1-bit): https://huggingface.co/aidevgen/Kiwi-Qwen4-35B-A3B-1bit-GGUF
- Repositorio de resultados técnicos: https://github.com/aiddevgen-dev/aidevgen-findings
- Motor aidevgen: https://github.com/aiddevgen-dev/aidevgen-engine
- Sitio del autor: https://aidevgen.org
