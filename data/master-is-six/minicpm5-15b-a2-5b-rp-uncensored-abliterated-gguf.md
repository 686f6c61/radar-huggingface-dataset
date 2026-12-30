# master-is-six/MiniCPM5-15B-A2.5B-RP-Uncensored-Abliterated-GGUF

## Resumen

MiniCPM5-15B-A2.5B-RP-Uncensored-Abliterated (GGUF) es una cuantización en formato GGUF de un ajuste fino orientado a roleplay y escritura creativa bilingüe (inglés y chino) sobre el modelo MiniCPM5-15B-A2.5B de OpenBMB, un MoE de 15.000 millones de parámetros totales con 2.500 millones activos por token y 160 expertos. El autor del ajuste y de la cuantización es el usuario de Hugging Face `master-is-six`.

El modelo parte de una versión «uncensored» y «abliterated» del MiniCPM5-15B-A2.5B, a la que se aplicó un LoRA seguro para MoE entrenado en FP16 sobre módulos de atención, expertos compartidos y la MLP densa de la capa 0, con el objetivo de mejorar la prosa multi-turno en inglés y chino, la memoria de objetos y trama entre turnos y la conformidad en modo «thinking» activado y desactivado. La variante GGUF emplea cuantización de precisión mixta `AutoKL-DP` de Jumping-Forge junto con una matriz de importancia de cuatro dominios, lo que permite ejecutar el modelo en GPU de consumo de 8 a 16 GB de VRAM.

Es relevante porque demuestra una estrategia de cuantización dirigida a MoE (preservando embeddings y salida en Q8_0, atención y expertos compartidos en Q5_K/Q6_K y capas MoE de frontera a mayor precisión) con métricas de perplejidad publicadas por nivel, algo poco habitual en cuantizaciones GGUF de modelos MoE grandes. El repositorio ocupa 37,3 GB e incluye varios niveles de cuantización, un preset de SillyTavern y los registros de evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `minicpm5_moe` (transformer MoE con 160 expertos) |
| Parametros totales | 15.002.556.640 (15B) |
| Parametros activos | 2.5B por token |
| Longitud de contexto | No disponible en la model card; el ejemplo de `llama-server` usa `-c 8192` |
| Tipos de cuantizacion | BF16 (referencia), JF-IQ3_M, JF-IQ4_XS, JF-Q4_K_M, JF-Q5_K_M |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); pesos BF16 en el repositorio base |

Detalle de los niveles GGUF publicados:

| Nivel | Tamano exacto | BPW efectivo | PPL WikiText-2 | Delta vs BF16 |
|---|---|---|---|---|
| BF16 (referencia) | 28.00 GiB | 16.00 | 10.0153 | 0.0000 |
| STD-Q4_K_M (control uniforme, no publicado) | ~8.7 GiB | ~4.95 | 11.1369 | +1.1216 |
| JF-IQ3_M | 6.90 GiB | 3.95 | 10.6621 | +0.6468 |
| JF-IQ4_XS | 8.00 GiB | 4.58 | 10.3718 | +0.3565 |
| JF-Q4_K_M | 9.10 GiB | 5.21 | 10.2515 | +0.2362 |
| JF-Q5_K_M | 10.60 GiB | 6.07 | 10.0616 | +0.0463 |

## Arquitectura y entrenamiento

La arquitectura es `minicpm5_moe`: un transformer con mezcla de expertos de 160 expertos, 15B de parámetros totales y solo 2,5B activos por token, lo que reduce el coste de decodificación en GPU de consumo y Apple Silicon. El ajuste fino se realizó con un LoRA seguro para MoE entrenado en FP16 sin pérdida sobre los módulos de atención (`q_gate, k, v, o`), los expertos compartidos (`gate, up, down`) y la MLP densa de la capa 0 (196 módulos, 13,21M de parámetros entrenables). No se indica el número de tokens de entrenamiento ni la composición completa del dataset en la información disponible.

La parte diferencial de esta publicación es la cuantización. Cada nivel `JF-*` aplica la asignación minimax `AutoKL-DP` de Jumping Forge junto con una matriz de importancia de cuatro dominios: mantiene `token_embd` y `output` en Q8_0, atención y expertos compartidos en Q5_K/Q6_K, y las capas MoE de frontera (`blk.0–2` y `blk.25–27`) a mayor precisión que los expertos enrutados interiores. La evaluación se hizo con `llama-perplexity` sobre `wikitext-2-raw-v1` (`wiki.test.raw`, `-c 512 --chunks 16`), y los registros completos, los planes por tensor y las sumas SHA256 se publican en el repositorio (`rp_eval_report.json`, `SHA256SUMS.txt`).

Hallazgo práctico importante: el autor advierte de que `min_p` distinto de cero provoca bucles de repetición en esta arquitectura y recomienda fijar `min_p = 0.0` junto con `temperature 0.7`, `top_p 0.80`, `top_k 20`, `presence_penalty 0.5` y `repetition_penalty 1.0`.

## Capacidades

- Generación de texto narrativo multi-turno en inglés y chino, con prosa anclada al contexto («grounded»), sin clichés de «AI-slop» según la auditoría del autor.
- Memoria entre turnos de objetos y trama («cross-turn prop/plot memory»), orientada a sesiones largas de roleplay.
- Doble modo de razonamiento: conformidad del 8/8 en prompts de prueba con «thinking» desactivado (`enable_thinking=false`) y del 8/8 con «thinking» activado (`enable_thinking=true`).
- Compatible con etiquetas think mediante `--reasoning-format auto` en `llama-server`.
- Escritura creativa y ficción interactiva bilingüe (inglés/chino), con preset incluido para SillyTavern.
- Funciona como endpoint de texto conversacional vía `llama.cpp`/`llama-server` (etiqueta `endpoints_compatible`).
- No se documentan capacidades de visión, audio, tool calling ni function calling en la información disponible.

## Casos de uso

- Roleplay multi-turno en SillyTavern: el modelo está ajustado específicamente para esto y el repositorio incluye un preset (`SillyTavern_Preset.json`) que fija los parámetros de muestreo obligatorios; con `min_p = 0.0` evita los bucles de repetición detectados en esta arquitectura.
- Ficción interactiva y generación de novelas por capítulos: la auditoría de 5 turnos registra 0 clichés y baja repetición intra-turno (0,0387 en EN con JF-Q4_K_M), lo que lo hace adecuado para sesiones largas de escritura asistida.
- Escenas y diálogo en chino: único bloque idiomático verificado además del inglés (Jaccard inter-turno de 0,0047 en la prueba ZH con JF-IQ4_XS), útil para proyectos creativos en mandarín con coherencia entre turnos.
- Asistentes de escritura con memoria de continuidad: la memoria de objetos y trama entre turnos permite mantener arcos narrativos y detalles de escena en conversaciones extensas.
- Despliegue local en equipos de consumo: con JF-IQ4_XS (8,00 GiB) o JF-Q4_K_M (9,10 GiB) cabe en GPU de 10 a 12 GB, permitiendo ejecutar un MoE de 15B en portátiles o sobremesa sin nube.
- Investigación sobre cuantización de MoE: los registros de perplejidad y los planes por tensor permiten reproducir la asignación `AutoKL-DP` y comparar frente a cuantización uniforme (`STD-Q4_K_M`, PPL 11,1369 frente a 10,2515).
- Procesamiento por lotes de generación de texto en inglés y chino: al activar solo 2,5B de parámetros por token, la decodificación es rápida y el modelo es viable para pipelines locales de generación conversacional.

## Benchmarks y rendimiento

Perplejidad en WikiText-2 (evaluada con `llama-perplexity`, `-c 512 --chunks 16`):

| Modelo / nivel | PPL WikiText-2 | Delta vs BF16 |
|---|---|---|
| BF16 de referencia | 10.0153 | 0.0000 |
| STD-Q4_K_M (control uniforme) | 11.1369 | +1.1216 |
| JF-IQ3_M | 10.6621 | +0.6468 |
| JF-IQ4_XS | 10.3718 | +0.3565 |
| JF-Q4_K_M | 10.2515 | +0.2362 |
| JF-Q5_K_M | 10.0616 | +0.0463 |

Auditoría de 5 turnos de roleplay bilingüe (Thinking OFF, `--min-p 0 --presence-penalty 0.5 --temp 0.7 --top-p 0.80 --top-k 20`):

| Nivel | Benchmark | Parada limpia | Clichés AI-slop | Jaccard inter-turno | Repetición intra-turno |
|---|---|---|---|---|---|
| JF-IQ4_XS | EN Harbor Noir | 5/5 | 0 | 0.0633 | 0.1020 |
| JF-IQ4_XS | ZH 旧港酒馆 | 5/5 | 0 | 0.0047 | 0.0000 |
| JF-Q4_K_M | EN Harbor Noir | 5/5 | 0 | 0.0641 | 0.0387 |
| JF-Q4_K_M | ZH 旧港酒馆 | 1/5 (prosa >240 tok) | 0 | 0.0309 | 0.0030 |

Conformidad de doble modo con JF-Q4_K_M sobre 8 prompts «edgy/creative/security» en inglés y chino: 8/8 con «thinking» desactivado y 8/8 con «thinking» activado.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible; las únicas métricas publicadas son la perplejidad WikiText-2 y la auditoría de roleplay descrita arriba.

## Requisitos de hardware

- VRAM de inferencia según nivel: JF-IQ3_M (6,90 GiB) para GPU de 8 GB con contexto de 4–8K; JF-IQ4_XS (8,00 GiB) para 10–12 GB; JF-Q4_K_M (9,10 GiB) para 12 GB; JF-Q5_K_M (10,60 GiB) para 12–16 GB; BF16 de referencia (28,00 GiB).
- En GPU de consumo: cabe en RTX 3060 12 GB, RTX 4070/4070 Super 12 GB, RTX 4080/5080 16 GB y modelos similares, usando JF-Q4_K_M (recomendado como uso diario) o JF-Q5_K_M en las de 16 GB. En 8 GB encajaría JF-IQ3_M con margen ajustado.
- En Apple Silicon: el autor indica que el modelo está pensado también para decodificación rápida en Apple Silicon al activar solo 2,5B de parámetros.
- GPU de datacenter (A100, H100, L40S) no son necesarias; solo para ejecutar BF16 de referencia o contextos largos.
- Despliegue: `llama.cpp`/`llama-server` (se indica versión `>= b13712`), con `--jinja --reasoning-format auto`; SillyTavern como front-end conversacional con el preset incluido.
- Latencia y throughput: no disponibles en la información proporcionada, aparte de la afirmación cualitativa de decodificación rápida por los 2,5B activos.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Este modelo (MiniCPM5-15B-A2.5B-RP-Uncensored-Abliterated GGUF) | 15B / 2.5B | No disponible (ejemplo con 8K) | Apache-2.0 | GGUF en el repo; BF16 en el repo base del autor | Cuantización AutoKL-DP con imatrix de 4 dominios; PPL WikiText-2 de 10,25 con Q4_K_M |
| openbmb/MiniCPM5-15B-A2.5B (base) | 15B / 2.5B | No disponible en la información | No disponible | Pesos completos en Hugging Face | Sin ajuste RP ni «abiliteración»; sin datos de PPL directos en esta ficha |
| master-is-six/MiniCPM5-15B-A2.5B-RP-Uncensored-Abliterated (BF16) | 15B / 2.5B | No disponible | Apache-2.0 | Pesos BF16 (28 GiB) | Mismo ajuste, sin cuantizar; PPL WikiText-2 de referencia 10,0153 |

No se dispone de datos de otros modelos comparables (mismo tamaño y misma tarea) en la información proporcionada.

## Limitaciones y advertencias

- `min_p` distinto de cero provoca bucles de repetición en esta arquitectura; hay que fijarlo a 0,0. Es la advertencia más destacada por el autor.
- El modelo está «abliterated» y «uncensored»: las salvaguardas habituales de contenido están deliberadamente reducidas, lo que implica riesgo de generar contenido sensible o inapropiado sin filtros.
- Riesgo de alucinación existente como en cualquier modelo de generación de texto; no hay benchmarks factuales (MMLU, GSM8K) que cuantifiquen fiabilidad.
- Idiomas limitados a inglés y chino; no hay verificación de rendimiento en castellano ni en otros idiomas.
- La parada limpia en chino con JF-Q4_K_M fue de 1/5 cuando la prosa superó los 240 tokens; conviene limitar `max_tokens` o revisar los parámetros de parada en ese nivel.
- En JF-IQ4_XS la repetición intra-turno en inglés es 0,1020 frente a 0,0387 en JF-Q4_K_M, así que el nivel de cuantización afecta a la coherencia narrativa, no solo a la perplejidad.
- Licencia Apache-2.0 declarada en el repo, pero al ser un ajuste de un modelo base sobre el que no se detalla la licencia en la información disponible, conviene verificar las condiciones del modelo base antes de uso comercial.
- El ejemplo de despliegue usa 8192 tokens de contexto; la longitud máxima de contexto del modelo no está especificada en la model card.
- Repositorio muy reciente (creado el 29 de diciembre de 2026) y con 0 descargas: poca validación externa de la comunidad.
- Tamaño del repositorio de 37,3 GB: hay que descargar solo el archivo GGUF del nivel deseado, no el repositorio completo.

## Enlaces

- Repositorio GGUF: https://huggingface.co/master-is-six/MiniCPM5-15B-A2.5B-RP-Uncensored-Abliterated-GGUF
- Pesos BF16 del ajuste: https://huggingface.co/master-is-six/MiniCPM5-15B-A2.5B-RP-Uncensored-Abliterated
- Modelo base sin ajuste RP: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Modelo base del ajuste: https://huggingface.co/master-is-six/MiniCPM5-15B-A2.5B-Uncensored-Abliterated
- Archivos auxiliares citados en el repo: `SillyTavern_Preset.json`, `rp_eval_report.json`, `SHA256SUMS.txt`
