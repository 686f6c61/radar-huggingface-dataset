# nanashix74/Qwen4-35B-A3B-UD-IQ3_XXS-Kquant-experts-GGUF

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje de tipo Mixture of Experts (MoE) desarrollado por el equipo Qwen (Alibaba). La variante aquí documentada es una cuantización GGUF derivada, publicada por el usuario nanashix74, que modifica únicamente los tensores de expertos enrutados del fichero original de Unsloth para sustituir los formatos IQ (basados en tablas de búsqueda) por K-quants (Q3_K y Q4_K), con kernels AVX2 más rápidos en x86.

El objetivo de esta modificación es muy concreto: mejorar la velocidad de decodificación cuando los expertos MoE se ejecutan en CPU (offload con `--n-cpu-moe` en llama.cpp) sobre equipos con poca VRAM, como una GPU de 8 GB. El resultado medido por el autor es un incremento de aproximadamente el 16% en velocidad de generación (de 27,9-28,9 a 32,8 tok/s) a costa de un prefill un 12% más lento y un fichero 0,8 GB más grande (29,54 GB frente a 28,74 GB).

Es relevante para desarrolladores que quieran ejecutar un modelo MoE de gran tamaño en hardware de consumo, sacrificando algo de velocidad de lectura de contexto a cambio de una escritura más ágil. No es una versión oficial de Qwen ni de Unsloth, y la licencia es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mixture of Experts) con expertos enrutados y expertos compartidos; incluye cabeza MTP y tabla n-gram `per_layer_token_embd` |
| Parametros totales | 56.376.690.560 (56,4 mil millones, segun safetensors del modelo base) |
| Parametros activos | 3B (indicado por el sufijo A3B del nombre; no verificado en la informacion disponible) |
| Longitud de contexto | 64K tokens (probado por el autor con `-c 65536` y KV `q8_0`) |
| Tipos de cuantizacion | GGUF mixta: expertos enrutados en Q3_K (48 tensores) y Q4_K (24 tensores); resto de tensores copiados sin cambios desde el UD-IQ3_XXS original (incluye IQ3_XXS, IQ3_S, IQ4_XS en atencion, expertos compartidos, cabeza MTP y tabla n-gram de 11,5 GB) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (fichero unico de 29,54 GB / 27,51 GiB) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con arquitectura Mixture of Experts: cada capa contiene expertos enrutados (los tensores `ffn_gate_exps`, `ffn_up_exps` y `ffn_down_exps`) y expertos compartidos, además de una cabeza de predicción multi-token (MTP) y una tabla de embeddings n-gram por capa de 11,5 GB. El nombre indica 35B de parámetros nominales y 3B activos por token, aunque el recuento real en safetensors asciende a 56,4 mil millones de parámetros totales.

Sobre el entrenamiento del modelo base (número de tokens, composición del dataset, RLHF/DPO) no se proporciona información en la documentación disponible. La modificación de esta ficha no altera pesos ni entrenamiento: solo recuantiza los tensores de expertos enrutados mediante `llama-quantize --allow-requantize` con la importance matrix de Unsloth (`imatrix_unsloth_qwen4.gguf`) y una lista explícita de tipos por tensor (`tensor-types-qwen4-q3k.txt`). La innovación técnica es el uso de K-quants (Q3_K/Q4_K) en lugar de formatos IQ para los expertos, ya que los K-quants se decodifican con kernels AVX2 rápidos en x86, mientras que los IQ dependen de tablas de búsqueda lentas en esa plataforma.

## Capacidades

- Generación de texto conversacional (pipeline `text-generation`).
- Razonamiento con modo "thinking" configurable: el autor prueba con thinking desactivado y con un presupuesto de 4.096 tokens.
- Generación de código: evaluado con 30 tareas Python difíciles con tests unitarios ocultos.
- Recuperación en contexto largo: needle in a haystack a 32K y 60K tokens.
- Decodificación especulativa mediante borrador n-gram (`--spec-type ngram-mod`), que acelera ediciones de código.
- Soporte de plantilla de chat Jinja (`--jinja`), lo que habilita tool calling y formato conversacional estructurado en llama.cpp.
- Capacidades multilingües: no disponible en la información proporcionada.
- No se documentan capacidades de visión ni audio.

## Casos de uso

- Asistente de código en portátil con GPU de 8 GB: el modelo puede ejecutarse con llama.cpp y `--n-cpu-moe` manteniendo los expertos en RAM, ofreciendo generación de código a 32,8 tok/s y hasta ~70 tok/s en ediciones de código con borrador n-gram.
- Edición de código iterativa: el borrador n-gram (`ngram-mod`, n-min 4, n-max 16) duplica la velocidad en tareas de modificación de código, lo que lo hace práctico para refactorizaciones guiadas.
- Análisis de documentos largos: con 64K de contexto y recall 6/6 en needle in a haystack a 32K y 60K, es adecuado para resumir o extraer información de ficheros extensos.
- Prototipado de agentes con tool calling: la plantilla Jinja y el soporte de llama-server permiten integrarlo en flujos con function calling sin infraestructura GPU dedicada.
- Evaluación de cuantizaciones en investigación: sirve como caso de estudio de cómo el formato de cuantización de expertos afecta a la velocidad de decodificación en CPU.
- Despliegue en estaciones de trabajo sin GPU de datacenter: al caber en 24 GB de RAM DDR5 más una GPU consumer, permite uso local de un MoE grande sin A100/H100.
- Pruebas de calidad de cuantización: útil para comparar perplexity y divergencia KL frente al original (KL 0,044, perplexity 2,997 frente a 2,970).

## Benchmarks y rendimiento

Datos medidos por el autor en RTX 4060 Laptop (8 GB), i7-13650HX, 24 GB DDR5-4800, Windows 11, llama.cpp b12973, contexto 64K, KV `q8_0`.

| Metrica | Original UD-IQ3_XXS | Este fichero | Cambio |
|---|---|---|---|
| Decode (escritura) | 27,9-28,9 tok/s | 32,8 tok/s | +16% |
| Prefill (prompt de 12K tokens) | 886-1.006 tok/s | 733-882 tok/s | aprox. -12% |
| Perplexity (16x512 tokens) | 2,970 | 2,997 | +0,9% |
| Divergencia KL media | referencia | 0,044 | no disponible |
| Mismo token top-1 | referencia | 92,9% | no disponible |
| Needle in a haystack (32K y 60K) | 6/6 | 6/6 | igual |
| Coding, thinking off | 76,7% | 78,9% | +2,2 pts (IC 95% [-11,1, +14,4]) |
| Coding, thinking on (4.096 tokens) | 88,9% | 85,6% | -3,3 pts (IC 95% [-11,1, +4,4]) |

Ninguna de las diferencias en coding es estadísticamente significativa. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 8 GB es suficiente para la GPU con expertos en CPU; el autor usa `--n-cpu-moe 33` con `-ub 3072` o 32 con `-ub 2048`.
- RAM del sistema: 24 GB DDR5 en la máquina de prueba; los expertos enrutados residen en RAM.
- GPU recomendadas: RTX 4060 Laptop (8 GB) verificada; cualquier GPU consumer con 8 GB o más debería funcionar, ajustando `--n-cpu-moe`.
- Cabe en GPU consumer: sí, con offload parcial de expertos a CPU. No cabe entero en 8 GB.
- Opciones de despliegue: llama.cpp / llama-server (probado); compatible con endpoints según tags. No se documenta soporte para vLLM, TGI u Ollama en la información disponible.
- Latencia y throughput: decode 32,8 tok/s; prefill 733-882 tok/s a 12K; con MTP a 32K y `--n-cpu-moe 34`, 40-45 tok/s de escritura; ediciones de código ~70 tok/s con n-gram.
- En Windows, usar `--load-mode none` para evitar page faults (25.000-48.000/s con mmap) y ganar 19-28% en lectura de prompt.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Este fichero (Qwen4-35B-A3B UD-IQ3_XXS K-quant experts) | 56,4B totales / 3B activos | 64K | GGUF unico 29,54 GB | Apache-2.0 | Expertos Q3_K/Q4_K, optimizado para CPU offload |
| unsloth/Qwen4-35B-A3B-GGUF UD-IQ3_XXS (original) | 56,4B totales / 3B activos | 64K | GGUF en 2 shards, 28,74 GB | Apache-2.0 | Expertos en IQ, prefill más rápido, decode más lento |
| Qwen/Qwen4-35B-A3B (base) | 56,4B totales / 3B activos | no disponible | safetensors | Apache-2.0 | Pesos completos, requiere hardware de datacenter |

No se dispone de datos de benchmarks estándar para comparar con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- No es una versión oficial de Qwen ni de Unsloth; es una derivada de la comunidad con 0 descargas y 0 likes en el momento de la ficha.
- El prefill es aproximadamente un 12% más lento que el original, lo que penaliza tareas con prompts largos y poca generación.
- La perplexity empeora un 0,9% y la divergencia KL media es 0,044, con solo 92,9% de coincidencia en el token top-1 frente al original.
- El fichero es 0,8 GB más grande y requiere una capa CPU adicional (`--n-cpu-moe`) respecto al original en los mismos ajustes.
- El modelo base Qwen4 muestra a veces rechazo a revelar frases secretas en pruebas de recall; conviene usar enunciados neutros.
- Riesgo de alucinación inherente al modelo base; no se documentan evaluaciones de sesgo.
- Idiomas soportados no disponibles; no se garantiza cobertura multilingüe más allá de lo que ofrezca el base.
- La licencia Apache-2.0 permite uso comercial, pero al ser una derivada no oficial conviene verificar la licencia del modelo base y de la cuantización de Unsloth.
- En Windows, el uso por defecto de mmap degrada gravemente el rendimiento; es necesario `--load-mode none`.

## Enlaces

- Hugging Face (este fichero): https://huggingface.co/nanashix74/Qwen4-35B-A3B-UD-IQ3_XXS-Kquant-experts-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantización original de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Repositorio con scripts y listas de tipos de tensor: https://github.com/adixg/qwen_laptop_tuning
