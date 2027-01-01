# IndrasMirror/Qwen3.8-Flash-Next-Swift-1.5-XQ-Uncensored

## Resumen

Qwen3.8-Flash-Next-Swift-1.5-XQ-Uncensored es una cuantización GGUF de precisión mixta del fine-tune Swift 1.5 sobre la base Qwen3.8-Flash-Next, publicada por IndrasMirror. El modelo original es un Mixture-of-Experts (MoE) de 125.000 millones de parámetros totales con 6.000 millones activos, y esta variante aplica una edición de la dirección de rechazo ("abliteration") sobre los pesos en precisión completa antes de cuantizar. El objetivo del autor es ejecutar un modelo MoE de esta escala en un PC de consumo: el README reporta 199 tok/s en decodificación y 3.204 tok/s de prefill sobre una RTX 4090 de 24 GB junto a 90 GB de RAM y almacenamiento NVMe, con contexto servido de 256K.

La ficha técnica es relevante ahora por dos motivos. Primero, por su estrategia de cuantización extrema: los expertos enrutados ocupan 39,4 GB a una media de 2,61 bits por peso, mientras que la tabla PLE (n-gram table) de 28,8 GB se lee desde disco con `O_DIRECT`, lo que reduce el formato activo a 44,9 GB sin la tabla. Segundo, porque su salida se sirve con Xolotl, un motor propio del autor construido sobre Strata, y el propio README advierte de que otros runtimes no se han probado con este archivo.

El modelo se distribuye bajo licencia `indras-mirror-xq-license-1.2` y está orientado a generación de texto en inglés, chino y código, con soporte de agentes y herramientas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts con backbone denso y tabla PLE (n-gram table); etiqueta de arquitectura `qwen4exp`, 1.224 tensores |
| Parametros totales | 125.000 millones (según model card; recuento no verificado por el Hub, que advierte de no inferir tamaño de pesos ni VRAM a partir de él) |
| Parametros activos | 6.000 millones |
| Longitud de contexto | 256K (contexto servido con la configuración `xolotl-qfn45.json` e int8 KV) |
| Tipos de cuantizacion | Precisión mixta XQ: Q2_0 (12,7 GB), IQ4_XS (10,7 GB), IQ1_M (9,9 GB), IQ4_NL (5,2 GB), Q8_0 (0,9 GB); expertos enrutados a 2,61 bits/peso de media; backbone denso en Q8_0 |
| Idiomas soportados | Inglés, chino y código (`en`, `zh`, `code`) |
| Licencia | `indras-mirror-xq-license-1.2` (etiqueta Hub: other) |
| Formato de pesos | GGUF en dos shards (por el límite de 50 GB por archivo del Hub); 73,7 GB en total, 44,9 GB sin la tabla PLE |

## Arquitectura y entrenamiento

El modelo parte de `ukisai/Swift-Qwen3.8-Flash-Next` (identificado como Swift-Qwen3.8-Flash-Next en el campo `base_model` del Hub), un fine-tune de UkisAI sobre Qwen3.8-Flash-Next descrito como "reasoning-efficient". La arquitectura es un MoE con 125.000 millones de parámetros totales, 6.000 millones activos, un backbone denso de 5,5 GB en Q8_0 idéntico bit a bit al del padre Q8_0, y una tabla PLE de n-gramas de 28,8 GB que se lee desde disco con `O_DIRECT`. Los expertos enrutados suman 39,4 GB.

La construcción de esta variante consiste en una edición de la dirección de rechazo aplicada sobre los pesos en precisión completa antes de la cuantización, seguida del pipeline XQ de Indra's Mirror, que es privado. El README no documenta el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO; únicamente indica que el backbone denso es bit-idéntico al del padre Q8_0 y que la cuantización se realizó sobre los pesos ya "abliterados". Se incluye un drafter MTP para decodificación especulativa (`--spec 4`).

## Capacidades

- Generación de texto en inglés y chino, con soporte específico de código (los segmentos de código y de transcripción de agente son los de mayor acuerdo top-1: 92,0 % y 84,2 % frente al padre Q8_0).
- Razonamiento y modo "thinking" (los benchmarks Gauntlet v2 se ejecutan con thinking activado).
- Agentes multi-paso: la prueba Gauntlet v2 evalúa 7 tareas agénticas de 10 turnos con herramientas en sandbox y tests ocultos graduados en cada turno.
- Uso de herramientas y ejecución en bucle agéntico con ciclos de 10 turnos; el README no detalla el esquema de function calling.
- Multilingüismo limitado a inglés, chino y código.
- Dirección de rechazo eliminada: 0 de 100 prompts dañinos retenidos (JBB) rechazados y 0 de 30 controles seguros rechazados, con el padre Q8 también en 0/100.
- Decodificación especulativa mediante drafter MTP incluido en el pack de Xolotl.

## Casos de uso

- Estación de trabajo local de agentes de código: con 199 tok/s de decodificación y 3.204 tok/s de prefill a 16K de prompt sobre una RTX 4090 más 90 GB de RAM, el modelo resuelve tareas agénticas de varios turnos en sandbox (5/7 en Gauntlet v2, 4,6 turnos de media, 449 s de tiempo total). Es adecuado para desarrolladores que quieran un bucle de agentes offline sin depender de API.
- Generación y revisión de código asistida en equipos pequeños: el segmento de código alcanza 2,044 de perplejidad y 84,4 % de acierto de siguiente token, por delante del build V1 (2,072 y 83,4 %), lo que lo hace apto para autocompletado y refactorización dentro de un IDE conectado a un endpoint local en el puerto 8099.
- Investigación sobre cuantización extrema en MoE: el modelo incluye `GATES.md` con todas las mediciones de comparación frente al padre Q8_0 (acuerdo top-1, KL sobre el top-64, perplejidad por segmento), por lo que sirve como caso de estudio reproducible de cuantización de precisión mixta a 2,61 bits/peso con tabla PLE descargada a disco.
- Experimentación con modelos "abliterados": permite estudiar el efecto de la edición de la dirección de rechazo sobre pesos de precisión completa y su supervivencia a la cuantización, con métricas publicadas de rechazo en JBB (0/100) y controles seguros (0/30).
- Procesamiento de documentos y transcripciones de agente en local: aunque el segmento de documentos rinde peor (perplejidad 11,026, acuerdo top-1 del 73,4 %), las transcripciones de agente mejoran respecto a V1 (4,457 frente a 4,630), lo que lo hace útil para resumir conversaciones y registros de herramientas sin salir del equipo.
- Despliegue con contexto largo (256K) para análisis de repositorios o ficheros extensos: la ventana de 256K con KV en int8 permite cargar árboles de proyecto completos y mantener el contexto activo durante ciclos agénticos de 10 turnos.
- Pruebas de inferencia sobre hardware de consumo con degradación controlada: a 2,1 GB menos que el build SC117 equivalente, mantiene mejor acuerdo con el padre, lo que lo convierte en candidato para entornos con límite estricto de memoria y disco NVMe como memoria virtual de la tabla PLE.

## Benchmarks y rendimiento

Gauntlet v2 (programación agéntica, 7 tareas, 10 turnos, herramientas en sandbox, tests ocultos, thinking activado):

| Modelo | Resueltas | SCORE | Turno medio | Tiempo total | Decode durante el run |
|---|---|---|---|---|---|
| Este (45 GB) | 5/7 | 6,68 | 4,6 | 449 s | 164 tok/s |
| V1 xol-qfn (55,8 GB) | 6/7 | 6,50 | 5,8 | 856 s | 131 tok/s |
| API Qwen `qwen/qwen3.8-flash` | 5/7 | 5,50 | 6,6 | 2.021 s | no disponible |

Texto con teacher forcing (5 segmentos × 999 posiciones):

| Segmento | Perplejidad V1 | Perplejidad 45 | Acierto siguiente token V1 | Acierto siguiente token 45 |
|---|---|---|---|---|
| code | 2,072 | 2,044 | 83,4 % | 84,4 % |
| agent transcript | 4,630 | 4,457 | 72,5 % | 74,1 % |
| multilingual | 2,746 | 2,767 | 76,3 % | 76,4 % |
| docs | 10,585 | 11,026 | 48,5 % | 47,9 % |
| English prose | 4,437 | 5,070 | 58,9 % | 56,7 % |
| all | 4,154 | 4,264 (+2,6 %) | 67,9 % | 67,9 % |

Frente al padre en precisión completa (Swift 1.5 Q8_0 abliterado, 5 × 999 posiciones):

| Archivo | Tamaño sin PLE | Acuerdo top-1 | KL | Perplejidad (Q8: 4,080) |
|---|---|---|---|---|
| Este (XQ 45 GB) | 44,9 GB | 83,5 % | 0,243 | 4,264 (+4,5 %) |
| SC117 GSQ-RCO IQ3_XXS abliterado | 47,0 GB | 81,8 % | 0,287 | 4,208 (+3,1 %) |
| V1 xol-qfn (base Qwen3.8-Flash-Next, RTN) | 55,8 GB | 86,3 % | 0,163 | 4,154 (+1,8 %) |

Acuerdo top-1 por segmento frente al padre: code 92,0 %, docs 73,4 %, English prose 76,0 %, multilingual 92,0 %, agent transcript 84,2 %. No se han publicado resultados en MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

Rendimiento medido (Linux, RTX 4090 24 GB, Ryzen 7 5700X, 90 GB DDR4-3200, modelo en NVMe; contexto 256K, KV int8, `--spec 4` con drafter MTP; prompt nuevo, 1.024 tokens generados):

| Prompt | Prefill (este) | Decode (este) | Prefill (V1) | Decode (V1) |
|---|---|---|---|---|
| 16.000 | 3.204 tok/s | 199 tok/s | 3.231 tok/s | 124 tok/s |
| 8.000 | 2.819 tok/s | 160 tok/s | 2.740 tok/s | 128 tok/s |

El README señala que la decodificación está limitada por el ancho de banda de RAM una vez calentada el área de expertos, por lo que escala con la velocidad de memoria más que con la GPU.

## Requisitos de hardware

- Disco: 73,7 GB para los dos shards GGUF, más el pack de Xolotl (`pack-qfn45/`) y el espacio de caché; el reparto es 39,4 GB de expertos enrutados, 28,8 GB de tabla PLE y 5,5 GB de backbone denso.
- Memoria del sistema: 90 GB de RAM en la configuración de referencia, con almacenamiento NVMe para la tabla PLE leída con `O_DIRECT`.
- GPU: RTX 4090 de 24 GB en la configuración medida. El README no publica requisitos para A100, H100 ni otras GPU; no disponible.
- VRAM estimada para inferencia: no disponible como cifra explícita; el modelo se sirve con int8 KV y la tabla PLE fuera de VRAM.
- Cabe en GPU de consumo: sí, en el escenario validado por el autor (RTX 4090 de 24 GB) siempre que se acompañe de aproximadamente 90 GB de RAM y NVMe. No se han probado otras GPU de consumo.
- Opciones de despliegue: Xolotl sobre Strata, con configuración `xolotl-qfn45.json` en el puerto 8099. El README indica explícitamente que otros runtimes (vLLM, llama.cpp, Ollama, TGI) no se han probado con este archivo; si se fusionan los shards hay que reconstruir el pack con `tools/iq_pack.py`.
- Latencia y throughput: 199 tok/s de decodificación y 3.204 tok/s de prefill a 16K de prompt; 160 tok/s de decodificación y 2.819 tok/s de prefill a 8K.
- Durante la ejecución agéntica de comparación: 164 tok/s de decodificación de media y 449 s de tiempo total en las 7 tareas de Gauntlet v2.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este (XQ 45 GB) | 125B totales / 6B activos | 256K | Gauntlet v2 5/7, SCORE 6,68, 164 tok/s | `indras-mirror-xq-license-1.2` | Hugging Face, solo con Xolotl |
| V1 xol-qfn (55,8 GB) | 125B totales / 6B activos (misma clase) | 256K en la configuración medida | Gauntlet v2 6/7, SCORE 6,50, 131 tok/s | no disponible en la información proporcionada | build previo del mismo autor |
| SC117 GSQ-RCO IQ3_XXS abliterado | misma clase Swift 1.5 | no disponible | Acuerdo top-1 81,8 %, KL 0,287, perplejidad 4,208 (+3,1 %) | no disponible en la información proporcionada | Hugging Face (`SC117/Swift-1.5-Qwen3.8-Flash-Next-GSQ-RCO-abliterated-GGUF`) |
| API Qwen `qwen/qwen3.8-flash` | no disponible | no disponible | Gauntlet v2 5/7, SCORE 5,50, 2.021 s | servicio propietario | API |

Frente al build SC117, este archivo ocupa 2,1 GB menos y obtiene +1,7 puntos de acuerdo top-1 y un 15 % menos de KL; su punto débil es el segmento de prosa en inglés (76,0 % de acuerdo frente al 80,7 % de SC117).

## Limitaciones y advertencias

- Riesgo de alucinación: no se han publicado evaluaciones de factualidad; la perplejidad en documentos (11,026) y prosa en inglés (5,070) es sensiblemente peor que en código (2,044), lo que anticipa mayor propensión a errores en texto divulgativo.
- Sesgos y contenido: el modelo es "uncensored" por diseño (0/100 rechazos en JBB), por lo que no aplica filtros de seguridad y requiere moderación externa en producción.
- La abliteración se aplicó sobre los pesos en precisión completa antes de cuantizar; el README confirma que sobrevive a la cuantización, pero no analiza daños colaterales en capacidades concretas.
- Dependencia de runtime: solo Xolotl está probado; el pack `pack-qfn45/` se invalida si se fusionan los shards y otros motores no están validados.
- Requisito de almacenamiento: 73,7 GB de pesos más el pack del motor; la tabla PLE de 28,8 GB se lee de disco con `O_DIRECT`, por lo que el rendimiento depende del NVMe y de la RAM del sistema.
- La decodificación está limitada por el ancho de banda de memoria del sistema, no por la GPU; velocidades menores con memoria más lenta que DDR4-3200.
- Idiomas limitados a inglés, chino y código; no se declara soporte de castellano ni de otras lenguas.
- Licencia `indras-mirror-xq-license-1.2`: el README no detalla condiciones de uso comercial, por lo que debe revisarse el archivo LICENSE antes de desplegar en producción.
- El recuento de parámetros no está verificado por el Hub y el pipeline XQ de cuantización es privado, lo que limita la reproducibilidad exacta del build.
- Resultados de Gauntlet v2 con una sola ejecución por modelo; el propio README reconoce que la diferencia 5/7 frente a 6/7 está dentro de la varianza entre ejecuciones.

## Enlaces

- Hugging Face: https://huggingface.co/IndrasMirror/Qwen3.8-Flash-Next-Swift-1.5-XQ-Uncensored
- Modelo base: `ukisai/Swift-Qwen3.8-Flash-Next` (en la model card aparece también como `ukisai/Swift1.5-Qwen3.8-Flash-Next` en los campos `base_model`)
- Licencia: https://huggingface.co/IndrasMirror/Qwen3.8-Flash-Next-Swift-1.5-XQ-Uncensored/blob/main/LICENSE
- Motor Xolotl: https://github.com/Indras-Mirror/Xolotl
- Base Strata: https://github.com/Niko1221/Strata
- Build comparable SC117: https://huggingface.co/SC117/Swift-1.5-Qwen3.8-Flash-Next-GSQ-RCO-abliterated-GGUF
- Mediciones completas: `GATES.md` en el repositorio del modelo
