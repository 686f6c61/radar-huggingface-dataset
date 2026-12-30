# hUh63/LFM3-1.7B-Claude-Opus-Reasoning-Distilled-GGUF

## Resumen

LFM3-1.7B-Claude-Opus-Reasoning-Distilled-GGUF es una colección de cuantizaciones GGUF del modelo de razonamiento LFM3-1.7B-Claude-Opus-Reasoning-Distilled, publicado por el usuario hUh63. El modelo base, desarrollado por xtools-at sobre la arquitectura LFM3 de LiquidAI, es un modelo híbrido de 1.728.801.600 parámetros orientado a razonamiento y agentes, con soporte para inglés y chino. Esta ficha se centra en la variante GGUF, diseñada para su uso con llama.cpp.

El elemento diferencial de este repositorio es su estrategia de cuantización: en lugar de aplicar una cuantización uniforme, emplea una mezcla de precisión por tensores (imatrix con 112 ventanas de calibración) que mantiene el cuerpo en Q3_K_M pero eleva a 8 bits los bloques ffn (gate, up, down), el embedding de tokens y las proyecciones in_proj/out_proj. Según las mediciones del autor, esta receta denominada MAX-Q3K-FFN8 obtiene una perplejidad (PPL) inferior a la de Q8_0 y a la de Q6_K con un tamaño de archivo de 1,78 GiB, ligeramente menor que Q8_0.

El modelo es relevante para desarrolladores que necesitan un modelo de razonamiento compacto y desplegable en entornos con recursos limitados (incluso dispositivos con 12 GB de RAM), con una licencia abierta LFM y compatibilidad con el ecosistema llama.cpp y endpoints compatibles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida: 24 capas, mayoría con shortconv (convolución profunda) y algunas con atención (attn_q/k/v) |
| Parámetros totales | 1.728.801.600 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (los ejemplos de uso emplean -c 4096) |
| Tipos de cuantización | BF16, MAX-Q3K-FFN8 (Q3_K_M + ffn/emb/in·out_proj en 8-bit), Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q3_K_M, Q2_K |
| Idiomas soportados | en, zh |
| Licencia | lfm-open-license (other) |
| Formato de pesos | GGUF (generado desde safetensors bf16) |

## Arquitectura y entrenamiento

El modelo base es un transformer híbrido de 24 capas: la mayoría de las capas emplea shortconv (convolución profunda) y solo unas pocas usan atención estándar (attn_q/k/v). El modelo tiene `tie_word_embeddings=true`, por lo que no dispone de una matriz `output.weight` independiente. Los pesos originales en safetensors ocupan 3.457.635.448 bytes y su `model_name` interno es `LFM3-1.7B-AgentOrange-Claude-Code-2xMerge`, lo que indica un proceso de fusión (merge) de dos modelos sobre una base LFM3-1.7B.

El repositorio GGUF se genera directamente desde los safetensors en bf16 mediante `convert_hf_to_gguf.py`, sin pasar por cadenas de des-cuantización de GGUF upstream, lo que permite comparar métricas con los pesos oficiales. La cuantización utiliza una matriz de importancia (imatrix) calculada con un corpus de calibración de 5 dominios (prosa en inglés, web en chino, libros de texto, código y diálogo) de aproximadamente 22 MB de texto puro, con ventana de contexto de 2048 y 112 chunks, incluyendo `--process-output --parse-special`. La receta MAX combina Q3_K_M como base con 8 bits en ffn_gate, ffn_up, ffn_down, token_embd, in_proj y out_proj. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto y razonamiento en inglés y chino.
- Modo de razonamiento (thinking) activable mediante `chat_template_kwargs.enable_thinking=true` en llama-server con `--jinja`.
- Resolución de problemas matemáticos de tipo GSM8K (el autor reporta 77,5% en una sonda de 80 preguntas para la variante MAX).
- Capacidad de agente y fusión de modelos orientada a tareas de razonamiento (el nombre interno incluye "AgentOrange-Claude-Code-2xMerge").
- Compatibilidad con llama.cpp y con endpoints compatibles (tag `endpoints_compatible`).
- No se dispone de información sobre soporte de tool calling, visión, audio ni otras modalidades.

## Casos de uso

- Razonamiento en dispositivos con recursos limitados: la variante MAX-Q3K-FFN8 (1,78 GiB) o Q6_K (1,43 GB) permiten ejecutar un modelo de razonamiento en dispositivos con 12 GB de RAM, como móviles, según recomienda el autor.
- Evaluación de técnicas de cuantización: el repositorio documenta una receta reproducible con `llama-imatrix` y `llama-quantize`, útil para investigadores que quieran replicar o comparar estrategias de mezcla de precisión.
- Asistencia matemática y resolución de problemas paso a paso: el modo thinking y los resultados GSM8K lo hacen adecuado para tareas de aritmética y razonamiento encadenado en local.
- Prototipado de agentes conversacionales bilingües (en/zh): el soporte de ambos idiomas permite construir asistentes para usuarios anglófonos y sinófonos con un único modelo.
- Inferencia en entornos sin GPU dedicada: al ser GGUF para llama.cpp, puede ejecutarse en CPU con cuantizaciones Q4_K_M (1,27 GB) o Q3_K_M (1,12 GB) cuando la memoria es muy escasa.
- Integración en pipelines de CI/CD o servicios locales: la compatibilidad con `llama-server` y `--jinja` facilita exponer el modelo como endpoint HTTP compatible con APIs de chat.
- Investigación sobre fusión de modelos (model merging): el origen del modelo base (merge 2x de AgentOrange y Claude-Code) lo convierte en un caso de estudio para analizar el efecto de la fusión en razonamiento.

## Benchmarks y rendimiento

| Variante | Tamaño | PPL-A | PPL-B | GSM8K-80 |
|---|---|---|---|---|
| MAX-Q3K-FFN8 | 1,78 GiB | 10,1266 | 9,6905 | 77,5% |
| Q8_0 | 1,85 GB | 10,3919 | 9,9573 | 70,0% |
| Q6_K | 1,43 GB | 10,3137 | 9,8845 | 65,0% |
| BF16 | 3,47 GB | 10,3618 | — | — |
| Q5_K_M | 1,40 GB | 10,3416 | — | — |
| Q4_K_M | 1,27 GB | 10,6471 | — | — |
| Q3_K_M | 1,12 GB | 10,8114 | — | — |
| Q2_K | 0,97 GB | 15,0580 | — | — |

Las métricas PPL-A y PPL-B se obtuvieron con `llama-perplexity -c 2048 -b 2048 -ub 512 --chunks 100` sobre dos conjuntos de 5 dominios no solapados (100 ventanas cada uno en A; 900 KB del final del corpus en B). GSM8K-80 corresponde a una sonda de 80 preguntas con temperatura 0 y thinking activado. La variante MAX reduce la PPL un 2,3% respecto a BF16, un 2,5% respecto a Q8_0 y un 1,8% respecto a Q6_K en la slice A; en la slice B las cifras son 2,7%, 2,7% y 2,0% respectivamente. La velocidad de generación medida en la misma GPU es de 122,6 t/s (MAX) frente a 135,0 t/s (Q6_K), una pérdida de aproximadamente el 9%.

## Requisitos de hardware

- VRAM estimada: entre 0,97 GB (Q2_K) y 3,47 GB (BF16) solo para los pesos; con contexto de 4096 y overhead de llama.cpp se recomienda al menos 2–4 GB de memoria total.
- GPU recomendadas: no se especifican modelos concretos en la información; el autor menciona pruebas con `-ngl 99` (descarga completa a GPU) en una tarjeta no identificada.
- Cabe en GPU de consumo: sí, en cualquier GPU con 4 GB o más de VRAM usando Q4_K_M o inferiores; MAX (1,78 GiB) y Q6_K (1,43 GB) caben en GPUs de 4–6 GB.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server` con `--jinja`), y cualquier runtime compatible con GGUF.
- Latencia y throughput: 122,6 t/s (MAX) y 135,0 t/s (Q6_K) en la GPU de prueba del autor; no se dispone de datos para CPU ni para otras configuraciones.
- Dispositivos móviles: el autor recomienda MAX o Q6_K para dispositivos con 12 GB de RAM.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| LFM3-1.7B-Claude-Opus-Reasoning-Distilled-GGUF (este) | 1,73B | no disponible (ejemplos con 4096) | lfm-open-license | Hugging Face (GGUF) |
| LFM3-1.7B (LiquidAI) | 1,7B | no disponible | lfm-open-license | Hugging Face |
| xtools-at/LFM3-1.7B-Claude-Opus-Reasoning-Distilled | 1,73B | no disponible | no disponible | Hugging Face (safetensors) |

No se dispone de información sobre modelos comparables de otros autores con datos de rendimiento verificables en la información proporcionada; los únicos puntos de comparación directos son el modelo base en safetensors y la familia LFM3 de LiquidAI, de la que este modelo deriva.

## Limitaciones y advertencias

- El repositorio tiene 0 descargas y 0 likes, y fue creado el 2026-12-30; no hay validación externa de las métricas reportadas por el autor.
- Los benchmarks (PPL y GSM8K-80) son mediciones propias del autor con metodología no estándar y una sonda de solo 80 preguntas; no equivalen a evaluaciones oficiales.
- La cuantización Q2_K muestra un deterioro claro de calidad (PPL 15,0580) y el autor la desaconseja salvo en casos de almacenamiento extremadamente limitado.
- El modelo solo soporta inglés y chino; no se garantiza un buen rendimiento en castellano.
- La licencia es `lfm-open-license` con la etiqueta `other`; es necesario revisar los términos exactos en el enlace de licencia antes de un uso comercial.
- No se dispone de información sobre sesgos, riesgo de alucinación ni limitaciones de contexto del modelo base.
- El modelo base proviene de una fusión (2xMerge) de modelos, lo que puede introducir comportamientos impredecibles no documentados.
- La receta de cuantización depende de detalles específicos de llama.cpp (versión b5037) y de la configuración de imatrix; reproducirla con otras versiones puede dar resultados distintos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hUh63/LFM3-1.7B-Claude-Opus-Reasoning-Distilled-GGUF
- Modelo base: https://huggingface.co/xtools-at/LFM3-1.7B-Claude-Opus-Reasoning-Distilled
- Licencia LFM: https://huggingface.co/LiquidAI/LFM3-1.7B/blob/main/LICENSE
- Modelo LFM3-1.7B de LiquidAI: https://huggingface.co/LiquidAI/LFM3-1.7B
