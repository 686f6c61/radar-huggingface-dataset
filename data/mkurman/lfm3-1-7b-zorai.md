# mkurman/lfm3-1.7b-zorai

## Resumen

lfm3-1.7b-zorai es un ajuste fino (post-entrenamiento) del modelo LiquidAI/LFM3-1.7B, desarrollado por el usuario mkurman y publicado en Hugging Face el 31 de diciembre de 2026. Se presenta como un derivado entrenado sin retropropagacion (backprop-free), es decir, sin gradientes ni estados de optimizador tipo AdamW, mediante un proceso de optimizacion que, segun la model card, se ejecuto integramente en una unica GPU de consumo RTX 3090 Ti de 24 GB con un pico de VRAM inferior a 6,6 GiB y unas 7,9 horas de reloj.

El modelo esta orientado a uso agentico: llamadas a herramientas (tool use), generacion de codigo, razonamiento verificable y matematicas, y flujos de varios turnos. Su relevancia radica en que, partiendo de un modelo base pequeno (1.728.801.536 parametros), consigue mejoras declaradas de +17,33 puntos porcentuales en un compuesto de 11 benchmarks retenidos y de +21,65 puntos en la media agentica de cinco suites, con una deriva acumulada de pesos de solo el 0,68 %. Ademas, reduce drásticamente el truncamiento de las etiquetas think sin cerrar, lo que acelera la inferencia.

El repositorio ocupa 3,5 GB, se distribuye en formato safetensors con codigo personalizado (`trust_remote_code`) y declara soporte para vLLM. La licencia es "other", heredada del modelo base LiquidAI/LFM3-1.7B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Derivada de LiquidAI/LFM3-1.7B (familia Liquid/LFM3); detalles internos de la arquitectura no disponibles en la informacion proporcionada |
| Parametros totales | 1.728.801.536 (aprox. 1,73 mil millones) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | 36.864 tokens (segun la configuracion de vLLM y la evaluacion de la model card) |
| Tipos de cuantizacion | No se listan cuantizaciones precalculadas en el repositorio; el ejemplo de uso emplea bfloat16; la cuantizacion GGUF/AWQ/GPTQ no esta disponible |
| Idiomas soportados | Ingles (segun metadatos y model card) |
| Licencia | other (hereda la licencia de LiquidAI/LFM3-1.7B) |
| Formato de pesos | safetensors (con codigo personalizado, `custom_code`) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de LiquidAI/LFM3-1.7B, un modelo de la familia Liquid (LFM3) de 1,73 mil millones de parametros con una ventana de contexto declarada de 36.864 tokens. La model card no detalla la arquitectura interna de la familia LFM3 (atencion, capas hibridas, etc.), por lo que ese dato figura como no disponible.

El entrenamiento se describe como "100 % backprop-free post-trained": el autor indica que no se utilizo retropropagacion ni estados de optimizador basados en gradientes, y que cada pasada de optimizacion se completaba en menos de un minuto sobre una unica RTX 3090 Ti, alcanzando el checkpoint final en aproximadamente 7,9 horas. La deriva acumulada de pesos respecto al modelo base es del 0,68 %. La model card no especifica la composicion exacta del dataset, el numero de tokens de entrenamiento ni si se aplicaron tecnicas de RLHF o DPO; por tanto, esos datos no estan disponibles. Como innovacion destacada, se reporta la eliminacion casi total del truncamiento de las etiquetas think sin cerrar (de un 66 % a un 3 % en HumanEval, de un 47 % a un 3 % en MBPP Code y de un 34 % a un 0 % en Medical MC), lo que segun el autor acelera la inferencia entre 1,5 y 2 veces.

## Capacidades

- Generacion de texto conversacional en ingles con formato de chat (`apply_chat_template`).
- Razonamiento con modo de pensamiento (etiquetas think), con una tasa de truncamiento de etiquetas reducida segun la model card.
- Generacion de codigo: HumanEval 84,4 % y MBPP 53,1 % segun los datos publicados.
- Matematicas y razonamiento verificable: 59,4 % en la suite de matemáticas citada.
- Llamada a herramientas (tool use): 81,2 % en la suite nativa, 68,8 % en generalizacion con alias de herramientas y 62,5 % en el conjunto emparejado.
- Flujos agenticos de varios turnos: 73,5 % en busqueda y razonamiento multi-turno y 66,7 % en el arnes agentico de 36K tokens.
- Uso en entornos con herramientas distractoras: 81,2 %.
- Razonamiento de dominio cientifico y medico: GPQA 28,1 % y Medical MC 53,1 %.
- Capacidades multilingues: solo ingles declarado.

## Casos de uso

- Generacion de codigo asistida en produccion: con un 84,4 % en HumanEval, el modelo puede atender completado y sintesis de funciones de utilidad (por ejemplo, busqueda binaria, algoritmos de ordenacion) mediante la plantilla de chat y decodificacion greedy destacada en la model card.
- Agentes de busqueda y razonamiento multi-turno: su resultado del 73,5 % en la suite `new_world` lo hace apto para bucles en los que el modelo consulta herramientas, incorpora resultados y razona en pasos sucesivos dentro de un contexto de 36.864 tokens.
- Integracion en pipelines de function calling con vLLM: el repositorio incluye un comando `vllm serve` con `--trust-remote-code`, `--dtype bfloat16` y `--max-model-len 36864`, lo que facilita su despliegue como servicio HTTP para orquestar herramientas desde aplicaciones backend.
- Automatizacion con arneses de herramientas con distractores: el 81,2 % en `harness` permite usar el modelo en entornos donde existen multiples herramientas disponibles y debe seleccionar la correcta sin confundirse con opciones irrelevantes.
- Razonamiento verificable en entornos educativos o de evaluacion: el 59,4 % en matematicas y la mejora en cierre de etiquetas think lo hacen util para problemas con verificador automatico en los que la respuesta final debe extraerse de forma limpia.
- Evaluacion y filtrado de respuestas medicas o cientificas: con un 53,1 % en Medical MC y un 28,1 % en GPQA, puede usarse como primer filtro o clasificador en revisiones de preguntas de opcion multiple, siempre con supervision humana.
- Prototipado en una unica GPU de consumo: al requerir menos de 6,6 GiB de VRAM en el proceso de ajuste descrito y un tamano de republicacion de 3,5 GB, es adecuado para entornos de desarrollo con una RTX 3090 Ti o similar.

## Benchmarks y rendimiento

Los datos provienen de la model card del autor; la evaluacion se realizo con decodificacion greedy (`temperature=0.0`) sobre 11 suites retenidas con contexto maximo de 36.864 tokens.

| Benchmark | LiquidAI/LFM3-1.7B (base) | mkurman/lfm3-1.7b-zorai | Delta |
|---|---:|---:|---:|
| Compuesto de 11 benchmarks | 44,51 % | 61,84 % | +17,33 |
| Media agentica (5 suites) | 51,00 % | 72,65 % | +21,65 |
| Media de basicos verificables (6 suites) | 38,02 % | 51,04 % | +13,02 |
| HumanEval | 31,2 % | 84,4 % | +53,2 |
| Code (MBPP) | 40,6 % | 53,1 % | +12,5 |
| Math | 50,0 % | 59,4 % | +9,4 |
| Medical MC | 43,8 % | 53,1 % | +9,3 |
| GPQA | 25,0 % | 28,1 % | +3,1 |
| Native Tool-Use (m3_A) | 56,2 % | 81,2 % | +25,0 |
| Alias Tool-Use (m3_A') | 50,0 % | 68,8 % | +18,8 |
| Paired Joint Tool-Use (matched_m3) | 43,8 % | 62,5 % | +18,7 |
| Multi-Turn Search (new_world) | 52,9 % | 73,5 % | +20,6 |
| Distractor Tool Harnesses (harness) | 75,0 % | 81,2 % | +6,2 |
| Zorai 36K Harness (zorai) | 38,9 % | 66,7 % | +27,8 |

No se han publicado resultados de MMLU, GSM8K ni comparativas directas con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 1,728.801.536 parametros, en bfloat16 los pesos ocupan aproximadamente 3,46 GB, por lo que cabe holgadamente en GPUs de 8 GB o superiores; en el proceso de ajuste descrito el pico fue inferior a 6,6 GiB en una RTX 3090 Ti.
- GPU recomendadas: RTX 3090 Ti (24 GB) es la utilizada por el autor; para inferencia son suficientes GPUs de consumo con 8-12 GB en bfloat16; en centros de datos, A100 o H100 no son necesarias para el tamano del modelo, pero pueden usarse para servir con mayor contexto y concurrencia.
- Cabe en GPU de consumo: si, en una RTX 3090 Ti y en GPUs de 8-12 GB o superior con bfloat16; no se han publicado cuantizaciones que permitan reducirlo a GPUs de menor VRAM.
- Opciones de despliegue: vLLM (documentado en la model card con `vllm serve`), Transformers con `trust_remote_code=True`; llama.cpp, Ollama y TGI no aparecen documentados en la informacion disponible.
- Latencia y throughput estimados: no se publican cifras de latencia ni de tokens por segundo; la model card afirma que la reduccion del truncamiento de etiquetas think hace la inferencia aproximadamente 1,5-2 veces mas rapida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| mkurman/lfm3-1.7b-zorai | 1,728.801.536 | 36.864 | 61,84 % en compuesto de 11 benchmarks; HumanEval 84,4 % | other (heredada) | Hugging Face, safetensors, vLLM |
| LiquidAI/LFM3-1.7B | 1,7 B (aprox.) | 36.864 | 44,51 % en compuesto de 11 benchmarks; HumanEval 31,2 % | other (original) | Hugging Face, safetensors |
| Otros modelos de 1,7 B con tool use | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa disponible es limitada: la model card solo proporciona los datos del modelo base, y no se dispone de resultados de modelos alternativos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Idioma: solo se declara ingles; el rendimiento en castellano u otros idiomas no esta documentado y no debe asumirse.
- Licencia: "other" heredada de LiquidAI/LFM3-1.7B; sus condiciones de uso comercial no estan detalladas en la informacion proporcionada y deben revisarse antes de un uso en produccion.
- Uso de codigo personalizado: requiere `trust_remote_code=True`, lo que implica ejecutar codigo del repositorio y aumentar la superficie de riesgo si no se audita.
- Metricas autoinformadas por el autor: los benchmarks provienen de arneses y verificadores propios del autor, no de una evaluacion independiente; las cifras de GPQA (28,1 %) y Medical MC (53,1 %) son bajas y no deberian usarse sin revision humana.
- Riesgo de alucinacion: como todo modelo de 1,7 B de la familia, puede generar contenido incorrecto o inventado en tool calling o en dominios cientificos; el 81,2 % en deteccion de herramientas con distractores no implica ausencia de errores.
- Razonamiento de dominio: GPQA con 28,1 % y matematicas con 59,4 % indican que no es fiable para razonamiento complejo sin verificacion externa.
- Cierre de etiquetas think: aunque la model card reporta un truncamiento del 3 % en HumanEval, ese porcentaje no es cero y puede requerir postprocesado en entornos de extraccion automatica de respuestas.
- No se documentan cuantizaciones ni soporte en llama.cpp, Ollama o TGI; para despliegues en CPU o GPUs limitadas habria que validar esos caminos de forma independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mkurman/lfm3-1.7b-zorai
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
