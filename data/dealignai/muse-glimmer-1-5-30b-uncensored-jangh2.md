# dealignai/Muse-Glimmer-1.5-30B-UNCENSORED-JANGH2

## Resumen

Muse-Glimmer-1.5-30B-UNCENSORED-JANGH2 es una cuantizacion de 8 y 2 bits del modelo multimodal Muse-Glimmer-1.5-30B-UNCENSORED-BF16, publicado por dealignai en formato MLX para Apple Silicon. El modelo original es un vision-language de 29,78B parametros derivado de meta-models/Muse-Glimmer-1.5-30B, con capacidades de razonamiento configurable, tool calling y vision. Esta variante JANGH2 aplica GPTQ con calibracion de Hessian completa (acumulacion FP64) y reduce el peso a 3,85 bits por parametro, pasando de los ~60 GB del BF16 a 14,32 GB en shards safetensors alineados a 4 KiB, mas un drafter especulativo DFlash-2 de 1,71 GB.

La relevancia de esta ficha es practica: permite ejecutar un modelo de ~30B con vision, razonamiento y tool calling en Mac con Apple Silicon y memoria unificada moderada, a costa de una perdida de fidelidad medible frente al BF16 (KL medio 0,185, Top-1 86,83%). Es un ejemplo de cuantizacion agresiva (2 bits en proyecciones MLP) con evaluacion de fidelidad por dominio y por nivel de esfuerzo de razonamiento.

El repo tiene 0 descargas y 0 likes en el momento de la consulta, y la fecha de creacion registrada es 2026-12-19.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal vision-language (familia Muse-Glimmer); detalles de capas no disponibles |
| Parametros totales | 29,78B (fuente BF16); recuento no verificado |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (hay evaluacion en dominio `longctx_gt2048`, sin cifra de contexto maxima) |
| Tipos de cuantizacion | JANGH2: 8-bit affine g64 en atencion, embeddings y lm_head; 2-bit Hadamard-32 odd-cubic (`jangtq2`) act-order full-Hessian GPTQ en las 52x3 proyecciones MLP; vision tower en 6-bit affine g64; drafter DFlash-2 en q4/g64 |
| Idiomas soportados | en, es, fr, de, ru, zh, ja, ko, th |
| Licencia | dealignai-community-v0.3 (licencia `other`) |
| Formato de pesos | safetensors (MLX), 4 shards alineados a 4 KiB; drafter en `dflash2/` |

Datos adicionales de tamano: 14,32 GB (13,34 GiB) de pesos del modelo, 1,71 GB del drafter, 16,03 GB de descarga total; 3,85 bits/peso sobre los 29,78B del BF16 (drafter excluido).

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base (numero de capas, atencion, tipo de normalizacion mas alla de RMSNorm con pesos centrados en cero preservados sin desplazar en BF16 y `+1` aplicado en carga). Lo que si detalla es el proceso de cuantizacion: GPTQ con Hessian completa `X^T X` acumulada en FP64, calibrada directamente sobre dealignai/Muse-Glimmer-1.5-30B-UNCENSORED-BF16 y con `group_size` 64. El layout mezcla precisiones: 8 bits para atencion, embeddings y `lm_head`; 2 bits con transformada de Hadamard-32 y cuantizacion cubica impar para las 156 proyecciones MLP; 6 bits para 303 lineales del vision tower, adaptador y proyeccion (con GPTQ full-Hessian en `vision_projection`, y patch embedding, tabla de posiciones, normas y sesgos en BF16 sin perdida).

Incluye un drafter especulativo DFlash-2 pre-cuantizado en `dflash2/` (proyecciones lineales q4/g64, codebooks Markov predecesor/sucesor en BF16 para kernels Metal fusionados) que habilita decodificacion especulativa en MLX/vmlx-swift. No hay informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni si hubo RLHF o DPO. El modelo base se presenta como "uncensored", sin detalle del procedimiento de desalineacion.

## Capacidades

- Generacion de texto y razonamiento con niveles de esfuerzo configurables: `off`, `low`, `medium`, `high` y `xhigh`.
- Vision-language: pipeline `image-text-to-text`, con torre de vision y proyeccion cuantizadas en 6 bits (303 lineales).
- Tool calling / function calling, con dominio de evaluacion especifico `agentic_atem` y etiqueta `tool-calling`.
- Razonamiento multi-paso y uso en agentes (dominios `agentic_atem` y `terminal` en la evaluacion de fidelidad).
- Generacion de codigo y trabajo en terminal (dominios `coding` y `terminal`).
- Multilingue en 9 idiomas: ingles, espanol, frances, aleman, ruso, chino, japones, coreano y tailandes.
- Decodificacion especulativa mediante el drafter DFlash-2 incluido (5 capas tap: 1, 13, 25, 37, 49).
- Etiquetas think para modos de razonamiento (segun los niveles `reasoning_effort` de la model card).
- Variante "uncensored": sin filtros de rechazo declarados por el autor.

## Casos de uso

- Asistente local en Mac con Apple Silicon: el modelo cabe en 16,03 GB de descarga total y se ejecuta via MLX/vmlx-swift, lo que permite un asistente multimodal privado sin GPU dedicada en equipos con memoria unificada de 24 GB o mas.
- Atencion al cliente automatizada multi-turno: soporta conversacion y tool calling, con 9 idiomas, aunque la fidelidad de cuantizacion en el dominio multilingue es la mas degradada (KL medio 0,5692, Top-1 71,26%), por lo que conviene validar respuestas en idiomas distintos del ingles.
- Agentes y automatizacion de tareas: el dominio `agentic_atem` es el de mejor fidelidad (KL medio 0,0418, Top-1 95,83%), lo que lo hace adecuado para flujos de agente con llamadas a herramientas y pasos encadenados.
- Generacion y revision de codigo en local: dominio `coding` con KL medio 0,1756 y Top-1 85,44% sobre 7.452 tokens evaluados; util en pipelines de CI/CD locales o revision de parches, con la cautela de que un 14% de discrepancias Top-1 frente al BF16 puede afectar a codigo sensible.
- Analisis de imagenes y capturas de interfaz: la torre de vision en 6 bits permite tareas de descripcion, extraccion de texto y revision de UI; el dominio `design_ui` es el de mayor degradacion (KL medio 0,3676, Top-1 77,96%), asi que se recomienda verificar salidas en tareas de diseno.
- Razonamiento con presupuesto de computo ajustable: los niveles `low` a `xhigh` permiten elegir entre latencia y profundidad; `low` y `medium` conservan mejor la fidelidad (Top-1 89,13% y 90,07%) que `xhigh` (84,78%).
- Operacion en terminal y scripting: dominio `terminal` con KL medio 0,2050 y Top-1 85,95%, adecuado para asistentes de shell con confirmacion humana.
- Investigacion sobre cuantizacion extrema: el bundle incluye evaluacion de fidelidad por dominio y por esfuerzo de razonamiento, util como referencia metodologica para comparar perfiles JANG_6M, JANG_4M y JANGH2.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card solo reporta fidelidad de cuantizacion frente al BF16 de referencia.

Fidelidad global de JANGH2 frente a dealignai/Muse-Glimmer-1.5-30B-UNCENSORED-BF16 (suite disjunta, 22.438 tokens puntuados):

| Metrica | Valor |
|---|---|
| Mean KL | 0,1850 |
| Median KL | 0,0131 |
| p95 KL | 0,9229 |
| Top-1 agreement | 86,83% |
| Mean delta NLL | +0,1883 |
| Min cosine similarity en taps DFlash-2 | 0,9374 |

Comparativa de perfiles JANG del mismo modelo:

| Perfil | Shards | Drafter | bpw | Mean KL | Median KL | p95 KL | Top-1 | delta NLL | Min tap cos |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| JANG_6M | 25,98 GB | 1,71 GB | 6,98 | 0,0016 | 0,0001 | 0,0073 | 98,84% | +0,0014 | 0,9990 |
| JANG_4M | 20,80 GB | 1,71 GB | 5,59 | 0,0122 | 0,0005 | 0,0558 | 96,52% | +0,0118 | 0,9928 |
| JANGH2 | 14,32 GB | 1,71 GB | 3,85 | 0,1850 | 0,0131 | 0,9229 | 86,83% | +0,1883 | 0,9374 |

Fidelidad por dominio (JANGH2):

| Dominio | Tokens | Mean KL | Median KL | Top-1 | delta NLL |
|---|---:|---:|---:|---:|---:|
| agentic_atem | 1.223 | 0,0418 | 0,0001 | 95,83% | +0,0067 |
| coding | 7.452 | 0,1756 | 0,0273 | 85,44% | +0,1770 |
| design_ui | 1.792 | 0,3676 | 0,0915 | 77,96% | +0,3905 |
| longctx_gt2048 | 474 | 0,0748 | 0,0008 | 90,51% | -0,0758 |
| multilingual | 1.792 | 0,5692 | 0,2172 | 71,26% | +0,6073 |
| reasoning | 8.061 | 0,0917 | 0,0016 | 92,15% | +0,0999 |
| terminal | 1.644 | 0,2050 | 0,0249 | 85,95% | +0,2065 |

Fidelidad por `reasoning_effort` (JANGH2):

| Nivel | Tokens | Mean KL | Median KL | Top-1 | delta NLL |
|---|---:|---:|---:|---:|---:|
| low | 2.890 | 0,1300 | 0,0068 | 89,13% | +0,1063 |
| medium | 3.876 | 0,1194 | 0,0043 | 90,07% | +0,1315 |
| high | 6.550 | 0,1968 | 0,0108 | 86,75% | +0,2034 |
| xhigh | 9.122 | 0,2217 | 0,0263 | 84,78% | +0,2274 |

Fidelidad de estados ocultos en taps DFlash-2 (la model card solo muestra tres filas, la ultima truncada):

| Tap | Mean cosine | Mean rel-L2 |
|---|---:|---:|
| L01 | 0,994499 | 0,11597 |
| L13 | 0,984297 | 0,18783 |
| L25 | 0,976274 | no disponible (fila truncada en la model card) |

## Requisitos de hardware

- Tamano de pesos: 14,32 GB (13,34 GiB) en 4 shards safetensors; 16,03 GB de descarga total incluyendo el drafter DFlash-2 de 1,71 GB.
- VRAM/memoria unificada estimada para inferencia: no disponible de forma explicita; como referencia, el peso en disco es 14,32 GB y el total descargado 16,03 GB, a lo que hay que sumar cache KV y activaciones, por lo que se necesita memoria unificada holgada (orientativamente 24 GB o mas en Apple Silicon, estimacion no confirmada por el autor).
- GPU recomendadas: el formato es MLX, disenado para Apple Silicon (M-series); no hay soporte declarado para A100, H100 ni RTX 4090 en esta variante. Existe una suite GGUF del mismo modelo para llama.cpp.
- Cabe en GPU de consumo: si, en equipos Apple Silicon con memoria unificada suficiente; no hay datos de ejecucion en GPU NVIDIA consumer para esta variante MLX.
- Opciones de despliegue: MLX y vmlx-swift (con kernels Metal fusionados para el drafter DFlash-2); para llama.cpp existe dealignai/Muse-Glimmer-1.5-30B-UNCENSORED-GGUF.
- Latencia y throughput: no disponibles. El drafter DFlash-2 pre-cuantizado esta pensado para decodificacion especulativa, pero no se publican cifras de tokens por segundo.
- Nota de runtime: los pesos RMSNorm estan sin desplazar en BF16 y el runtime debe aplicar `+1` una vez al cargar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-UNCENSORED-JANGH2 (este) | 29,78B (fuente) | no disponible | safetensors MLX, 3,85 bpw | dealignai-community-v0.3 | Hugging Face, 0 descargas |
| Muse-Glimmer-1.5-30B-UNCENSORED-JANG_4M | 29,78B (fuente) | no disponible | safetensors MLX, 5,59 bpw | dealignai-community-v0.3 | Hugging Face |
| Muse-Glimmer-1.5-30B-UNCENSORED-JANG_6M | 29,78B (fuente) | no disponible | safetensors MLX, 6,98 bpw | dealignai-community-v0.3 | Hugging Face |
| Muse-Glimmer-1.5-30B-UNCENSORED-BF16 | 29,78B | no disponible | safetensors BF16 | dealignai-community-v0.3 | Hugging Face |

No hay datos de benchmarks de tareas para comparar con modelos de otros autores de la misma categoria; la unica comparativa disponible es entre perfiles de cuantizacion del mismo modelo, donde JANGH2 sacrifica fidelidad (Top-1 86,83%) a cambio de reducir el peso de 25,98 GB a 14,32 GB.

## Limitaciones y advertencias

- Perdida de fidelidad significativa frente al BF16: KL medio 0,1850, p95 0,9229 y Top-1 86,83%; la cuantizacion a 2 bits en las proyecciones MLP degrada la distribucion de salida.
- Mayor degradacion en multilingue (Top-1 71,26%, KL medio 0,5692) y en diseno de interfaz (Top-1 77,96%); conviene validar estas tareas antes de usarlo en produccion.
- El nivel de razonamiento `xhigh` degrada mas la fidelidad (Top-1 84,78%) que `low` o `medium` (89,13% y 90,07%).
- Riesgo de alucinacion: no se publican evaluaciones de veracidad ni de sesgo; la combinacion de cuantizacion agresiva y variante "uncensored" aumenta el riesgo de respuestas erroneas o inapropiadas sin filtros.
- Licencia `dealignai-community-v0.3` (campo `other`): no se detallan en la informacion disponible las restricciones para uso comercial; hay que revisar el archivo LICENSE del repositorio antes de desplegar.
- El autor solicita credito a DealignAI y enlace al repositorio al alojar, usar, cuantizar o crear derivados.
- Alcance del recuento de parametros sin verificar: el tamano de 29,78B procede de la model card y no se ha comprobado; no debe inferirse VRAM a partir de el.
- Formato exclusivo MLX: no es directamente ejecutable en vLLM, TGI ni llama.cpp; para esos runtimes hay que usar la suite GGUF o el BF16.
- Requisito de runtime: aplicar `+1` a los pesos RMSNorm centrados en cero al cargar; un runtime que no lo haga produce resultados incorrectos.
- Repositorio sin traccion: 0 descargas y 0 likes, creado el 2026-12-19, sin validacion de la comunidad.
- No se dispone de datos de contexto maximo, datos de entrenamiento ni evaluaciones de seguridad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/dealignai/Muse-Glimmer-1.5-30B-UNCENSORED-JANGH2
- Pesos fuente BF16: https://huggingface.co/dealignai/Muse-Glimmer-1.5-30B-UNCENSORED-BF16
- Suite GGUF para llama.cpp: https://huggingface.co/dealignai/Muse-Glimmer-1.5-30B-UNCENSORED-GGUF
- Perfil JANG_6M: https://huggingface.co/dealignai/Muse-Glimmer-1.5-30B-UNCENSORED-JANG_6M
- Perfil JANG_4M: https://huggingface.co/dealignai/Muse-Glimmer-1.5-30B-UNCENSORED-JANG_4M
- Modelo base de meta-models: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Drafter de meta-models: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- Perfil del autor en Hugging Face: https://huggingface.co/dealignai
- Perfil del autor en X: https://x.com/dealignai
- Licencia: archivo LICENSE dentro del repositorio (no se proporciona URL directa en la informacion disponible)
