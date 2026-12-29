# BZHYW/Muse-Glimmer-1.5-30B-Uncensored-gptq3.5bpw-a1-radiance

## Resumen

Muse-Glimmer-1.5-30B-Uncensored-gptq3.5bpw-a1-radiance es una requantizacion GPTQ con codificacion trellis (TCQ) a 3.5 bits por peso del modelo OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored, que a su vez es una version con "abliteration" (eliminacion direccional de rechazos) del Muse-Glimmer-1.5-30B de meta-models, publicado bajo licencia Apache-2.0. El autor de la ficha es el usuario BZHYW, que empaqueta los pesos en un contenedor Radiance `.rad` (formato RAD2) junto con el drafter DFlash2 para decodificacion especulativa.

El modelo tiene 30.000 millones de parametros nominales y ocupa un unico fichero de 17.916.980.128 bytes (16,69 GiB) con 1.261 tensores, tokenizer y plantilla de chat embebidos (202.048 tokens). No se uso nuevo entrenamiento: los pesos BF16 de OpenUncensored se recalibraron y cuantizaron con un corpus de calibracion de 1.243 documentos (~12,9 millones de caracteres) y gram matrices de activacion RADGRAM2.

Su relevancia practica es que permite ejecutar un modelo de 30B con ventana de 131.072 tokens en una GPU consumer de 16 GB (el autor lo prueba en una RX 9070 XT, gfx1201), sacrificando compatibilidad: el fichero `.rad` no lo cargan transformers, vLLM ni llama.cpp, solo la pila Radiance 2.13.0 compilada para la arquitectura destino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con torre de vision y drafter especulativo DFlash2 (arquitectura detallada del base: no disponible) |
| Parametros totales | 30B nominales (base Muse-Glimmer-1.5-30B) |
| Parametros activos | no disponible |
| Longitud de contexto | 131.072 tokens (configuracion de evaluacion; no se especifica la max nativa) |
| Tipos de cuantizacion | GPTQ + TCQ (u3/u4) para pesos del trunk; RTN i8 group=128 para output, vision tower y algunos drafter; RTN u2 con zero=u8 para draft_head |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Radiance `.rad` (contenedor RAD2), 1 fichero, 1.261 tensores, tokenizer y plantilla embebidos |

## Arquitectura y entrenamiento

El modelo base es un transformer de 30B con 52 capas (blk 0–51) y bloques de atencion con proyecciones `attn_q`, `attn_gate`, `attn_k`, `attn_v` y `attn_output`, y FFN con `ffn_gate_up` y `ffn_down`. Ademas incluye una torre de vision (`v.*`) y un asistente/drafter especulativo DFlash2 (`dflash.fc`, `dflash.blk.*`, `dflash.draft_head`) que permite decodificacion especulativa con profundidad de arbol 15. La linea de ascendencia es: meta-models/Muse-Glimmer-1.5-30B (Apache-2.0) -> OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored (abliteracion direccional sobre 104 tensores `o_proj`/`down_proj` en capas 0–51) -> esta requantizacion (alpha = 1.0, sin mezcla con pesos originales de Meta).

Esta variante no reentrena el modelo: aplica GPTQ con codificacion trellis (`tcq=16`, `tcq_code=mad`, `tcq_order=1`, `damp=0.01`) con transformada FWHT-128 y escalas per-row en f32. La calibracion usa gram matrices de activacion RADGRAM2 (una por capa y proyeccion, TP rank 0) generadas con un corpus de 1.243 documentos (~12,9 M de caracteres) compuesto por HuggingFaceH4/ultrachat_200k, ise-uiuc/Magicoder-OSS-Instruct-75K, meta-math/MetaMathQA y 10 documentos de retencion de trazas largas. Los tcz_rows son: q/gate 1024, k/v 128, o 256, gate_up 512, down 256; tcq_gain 1,12 para u4 y 1,08 para u3. Las capas 0, 1, 50 y 51 usan u4 en `ffn_down` para preservar calidad en los extremos. La construccion se hizo en 5 pasadas (0: 689 pesos no-trunk; luego 4 pasadas in-place de 13 capas cada una).

## Capacidades

- Generacion de texto con modo de razonamiento configurable via `reasoning_effort` (`low`, `medium`, `high`, `xhigh`), segun la configuracion recomendada por el autor.
- Capacidades de vision identificadas por la presencia de torre de vision (`v.*`) y parametros `mm-max-patches` (4096) en la configuracion de despliegue.
- Decodificacion especulativa integrada mediante el drafter DFlash2 con profundidad de arbol 15 (no requiere configuracion separada en la pila Radiance).
- Multilingue: no disponible (el campo de idiomas no esta declarado en la ficha).
- Tool calling y function calling: no disponible; la informacion no lo confirma.
- Soporte de agentes y razonamiento multi-paso: no disponible explicitamente, aunque el modo de razonamiento y la ventana de 131k facilitan trazas largas.
- Variante "uncensored/abliterated": los pesos provienen de una version con ablacion direccional de rechazos en 104 tensores, lo que reduce las negativas del modelo base.

## Casos de uso

- Analisis de documentos extensos con VM: con 131.072 tokens de ventana y torre de vision, se pueden procesar informes con graficos y anexos en una sola pasada sobre GPU de 16 GB.
- Inspeccion y analisis de codigo en local: el modelo base se calibro, entre otros, con Magicoder-OSS-Instruct-75K, por lo que es adecuado para revisar repositorios completos en un entorno sin nube, importante en contextos con codigo propietario.
- Prototipos de investigacion en IA con modelos sin censura: el ajuste abliterated permite estudiar el comportamiento del modelo sobre tematicas sensibles sin filtros de rechazo, bajo la responsabilidad del operador.
- Evaluacion y benchmarking local en hardware RDNA4: permite reproducir pruebas tipo GPQA o HLE en una RX 9070 XT con ~117 tok/s de decodificacion, util para comparar cuantizaciones o recipes de GPTQ.
- Razonamiento de alto esfuerzo en consultas complejas: el perfil `reasoning_effort=xhigh` con `max_tokens=131072` esta pensado para problemas matematicos y cientificos duros, como los del benchmark GPQA Diamond evaluado.
- Despliegue de un asistente personal o interno con latencia controlada: dos slots concurrentes con KV-cache i4r y decodificacion especulativa permiten atender dos sesiones interactivas en una sola GPU consumer.
- Ajuste fino y experimentacion posterior: al ser licencia Apache-2.0 y pesos abiertos, se puede usar como punto de partida en proyectos de investigacion, siempre que se respete el contenedor `.rad` o se requantice.

## Benchmarks y rendimiento

Resultados autoinformados por el autor sobre esta cuantizacion concreta (no comparables a los oficiales del modelo base):

| Test | Resultado | Condiciones |
|---|---|---|
| HLE texto, opcion multiple (100 preguntas) | 40/100 | Muestra uniforme (seed 42) de un banco de 560 preguntas MCQ (`macabdul9/hle_text_only`), `reasoning_effort=xhigh`, `temperature=0`, `max_tokens=131072`. 3 preguntas agotaron el limite y se contaron como fallos |
| GPQA Diamond | 88/101 = 87,1% (evaluacion interrumpida en 101/198) | `temperature=1.0`, `top_p=0.95`, `top_k=64`, `xhigh`, `max_tokens=24576`. 5 preguntas agotaron el limite y se contaron como fallos |
| Throughput de decodificacion | Media 117,2 tok/s; mediana 109,1; p90 145,6 | Por peticion, durante la ejecucion HLE-100; arbol DFlash2 profundidad 15, 2 slots, KV i4r, RX 9070 XT 16 GB |

Referencia: la ficha del modelo base cita HLE-Diamond 24,7% (Artificial Analysis, subconjunto de 1.000 preguntas).

## Requisitos de hardware

- VRAM minima aproximada: el fichero de pesos ocupa 16,69 GiB en disco; la configuracion probada por el autor necesita una GPU de 16 GB (RX 9070 XT) con `gpu-headroom-mib: 96`, embedding y torre de vision en RAM, KV-cache i4r y como maximo 2 secuencias concurrentes.
- GPU recomendadas: AMD RDNA4 (gfx1201) es el objetivo de compilacion oficial de esta build. Otras GPU no estan validadas por el autor.
- GPU consumer: si cabe en 16 GB, pero solo con las reducciones de memoria descritas (embedding/vision en RAM, KV i4r, 2 slots). No hay datos para GPUs de 12 GB o menos.
- Opciones de despliegue: unicamente la pila Radiance 2.13.0 (`rad-convert`, `libquant`, servidor Radiance). transformers, vLLM y llama.cpp no cargan el formato `.rad`. El despliegue del autor usa Windows 11 + WSL2 Ubuntu 24.04 + podman con imagen `localhost/radiance-wsl:2.13.0-glimmer`.
- Latencia y throughput: ~117 tok/s de media en decodificacion con la configuracion del autor (el tiempo hasta el primer token no se publica).
- Parametros relevantes de la configuracion: `tp: 1`, `max-num-seqs: 2`, `num-speculative-tokens: 15`, `max-num-batched-tokens: 1024`, `mm-max-patches: 4096`, `prefix-cache-mib: 0`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion / formato | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| BZHYW/Muse-Glimmer-1.5-30B-Uncensored-gptq3.5bpw-a1-radiance | 30B | 131.072 (config. probada) | GPTQ+TCQ 3.5 bpw, `.rad` | GPQA Diamond 87,1% (n=101); HLE MCQ 40%; ~117 tok/s en RX 9070 XT | Apache-2.0 | 0 descargas, Radiance unicamente |
| OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored | 30B | no disponible | BF16 | GPQA Diamond 87,1–88,0% (vLLM, GB200/GB300/MI355X, segun el autor) | Apache-2.0 | Disponible en Hugging Face |
| meta-models/Muse-Glimmer-1.5-30B | 30B | no disponible | BF16 | HLE-Diamond 24,7% (Artificial Analysis) | Apache-2.0 | Disponible en Hugging Face |

## Limitaciones y advertencias

- El fichero `.rad` no es cargable por transformers, vLLM ni llama.cpp; requiere una build especifica de Radiance 2.13.0.
- La build esta compilada para gfx1201 (RDNA4); ejecutarla en otra arquitectura de GPU no esta soportada en esta ficha.
- Las cifras de rendimiento publicadas son autoinformadas por el autor, con muestras parciales (101 de 198 en GPQA Diamond) y sin juez LLM; no equivalen a los benchmarks oficiales del modelo base.
- La cuantizacion a 3,5 bpw introduce perdida de precision respecto a BF16, aunque las capas 0, 1, 50 y 51 se dejan en u4 para mitigar el efecto en los extremos.
- El modelo es una version "abliterated" sobre 104 tensores de capas 0–51; esto reduce el rechazo del modelo base, lo que puede generar contenido inadecuado sin filtros por defecto y hace imprescindible el control de contenido por parte del operador.
- El modelo base es una "uncensored" no oficial: ni Meta ni OpenUncensored avalan o patrocinan este repositorio.
- La cuantizacion sensible al contexto (GPTQ-TCQ) usa calibracion con gram matrices; el comportamiento fuera de distribucion del corpus de calibracion puede degradar.
- Idiomas soportados: no declarados; no hay garantia de rendimiento en castellano.
- La licencia Apache-2.0 permite uso comercial, pero no incluye garantia ni indemnizacion; para produccion revisar las responsabilidades legales del uso de contenido generado.
- El objetivo con `gpu-headroom-mib: 96` deja un margen muy ajustado en 16 GB; cambios de configuracion (mas slots, contexto mayor, cuantizacion peor de KV) pueden provocar OOM.
- No hay resultados publicados de seguridad, sesgo ni toxicidad para este checkpoint.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BZHYW/Muse-Glimmer-1.5-30B-Uncensored-gptq3.5bpw-a1-radiance
- Base OpenUncensored: https://huggingface.co/OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored
- Dataset de calibracion: https://huggingface.co/datasets/gostar77/muse-glimmer-1.5-30b-iq6r-v4-calibration
- Toolkit Radiance para WSL: https://github.com/bruns20/radiance-wsl
- Banco de preguntas HLE usados: `macabdul9/hle_text_only` (referenciado en la ficha del autor, sin URL directa)
- Corpus de calibracion citados: `HuggingFaceH4/ultrachat_200k`, `ise-uiuc/Magicoder-OSS-Instruct-75K`, `meta-math/MetaMathQA`
