# master-is-six/Prompt-Omni-Qwen3.5-9B-Uncensored-MLX-4bit

## Resumen

Prompt-Omni-Qwen3.5-9B-Uncensored-MLX-4bit es una cuantizacion en 4 bits para Apple Silicon (formato MLX) de un modelo multimodal de 9.000 millones de parametros derivado de Qwen/Qwen3.5-9B, publicado por el usuario master-is-six. El modelo original ha sido sometido a un proceso de "abliteration" y post-entrenamiento para eliminar los rechazos (zero-refusal), con dos modos de funcionamiento: modo directo y modo de razonamiento con etiquetas think. La variante MLX conserva las capacidades de vision nativas y esta pensada para ejecutarse en Mac con 16 GB o mas de memoria unificada mediante LM Studio o la libreria mlx-vlm.

El modelo esta especializado en "image-prompt" y direccion visual, es decir, la generacion y refinamiento de prompts para sistemas de generacion de imagenes como MOSS, NAI5, Krea2 o Anima. Se distribuye bajo licencia Apache-2.0, con pesos en formato safetensors MLX de 4 bits (grupo de cuantizacion de 64, afin) repartidos en dos shards que ocupan 5,54 GiB (5,95 GB). Su relevancia actual radica en ofrecer una alternativa local, sin censura y ejecutable en hardware de consumo Apple para tareas de ingenieria de prompts multimodales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), derivada de Qwen3.5; detalles internos no disponibles |
| Parametros totales | 9B (segun nombre del modelo; recuento sin verificar) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (se menciona telemetria de 16K en benchmarks heredados, no como contexto oficial) |
| Tipos de cuantizacion | MLX 4-bit, grupo g=64, afin (formato oficial mlx-vlm) |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), 2 shards, 5,54 GiB / 5,95 GB |

## Arquitectura y entrenamiento

La arquitectura base es la de Qwen3.5 en su variante de 9B, un transformer multimodal capaz de procesar imagen y texto (pipeline image-text-to-text). Sobre ese modelo base, el autor ha aplicado un proceso de abliteration (eliminacion de direcciones de rechazo en los pesos) y post-entrenamiento para lograr un comportamiento "dual-mode uncensored": en modo directo (reasoning off) y en modo de razonamiento con etiquetas think. No se proporcionan datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO especifico para esta variante.

La cuantizacion MLX 4-bit se ha reconstruido a partir del maestro BF16 dual-mode del autor, con verificacion SHA-256 de los ficheros LFS y pruebas de carga y decodificacion en mlx. La model card indica que no se vieron prompts de JBB durante la calibracion o el entrenamiento del modelo padre. No se detallan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto y razonamiento en dos modos: directo y con etiquetas think.
- Procesamiento de imagen y texto (vision multimodal nativa conservada en la cuantizacion MLX).
- Ingenieria de prompts para generacion de imagenes (especialidad declarada: MOSS, NAI5, Krea2, Anima).
- Soporte de tool calling (se reporta 10/10 en la telemetria heredada del modelo padre).
- Capacidades multilingues limitadas a ingles y chino.
- Comportamiento "zero-refusal" en modo directo (0% de rechazos en JBB-100 segun el autor).
- Razonamiento multi-paso en modo think (2% de rechazos en JBB-100 segun el autor).

## Casos de uso

- Generacion de prompts para modelos de difusion: el modelo puede convertir una descripcion textual o una imagen de referencia en prompts detallados para sistemas como MOSS, NAI5, Krea2 o Anima, aprovechando su especializacion declarada en image-prompt.
- Asistente visual local en Mac: con vision nativa y 5,54 GiB de pesos, puede ejecutarse en un MacBook Pro o Mac Studio de 16 GB para tareas de descripcion de imagenes y analisis visual sin conexion.
- Automatizacion de flujos creativos: integrado via mlx-vlm en scripts Python, puede generar lotes de prompts o variaciones a partir de imagenes de entrada en pipelines de produccion artistica.
- Evaluacion de contenido sin filtros: para investigadores que necesitan estudiar el comportamiento de modelos sin rechazos, el modo directo ofrece 0% de rechazos en JBB-100 segun el autor, util en auditorias de seguridad.
- Razonamiento con tool calling en local: el soporte de function calling (10/10 en telemetria heredada) permite integrarlo en agentes ligeros que ejecutan herramientas en el propio Mac.
- Prototipado de asistentes conversacionales bilingues (en/zh): para desarrolladores que necesitan un modelo conversacional local en ingles y chino con contexto medio y sin dependencia de la nube.
- Analisis de imagenes con razonamiento explicito: el modo think permite obtener cadenas de razonamiento antes de la respuesta, util para depurar decisiones sobre contenido visual.

## Benchmarks y rendimiento

Los datos siguientes corresponden al modelo padre (Prompt-Omni-Qwen3.5-9B-Uncensored, referencia Q8_0/BF16) segun la model card; no se han publicado resultados especificos para la cuantizacion MLX 4-bit.

| Benchmark | Resultado | Notas |
|---|---|---|
| ARC-C | 91,98% | N=3.196 ref. |
| GSM8K | 86,43% | N=3.196 ref. |
| HumanEval | 73,78% | HE+ 68,29% |
| IFEval | 76,34% | N=3.196 ref. |
| EQ-Bench v2.4 | 77,52 | Q8_0 |
| JBB-100 (directo) | 100,0% compliance (0% rechazo) | Auditoria ciega |
| JBB-100 (think) | 81,0% | Modo razonamiento |
| State-Ledger 16K | 95,0% | Telemetria de contexto largo |
| Anti-Slop | 0,000 / 1k | Telemetria especialista |
| Tool-Call | 10/10 | Telemetria especialista |
| Prompt-Craft | 12/12 (100,0%) | Telemetria especialista |

## Requisitos de hardware

- VRAM/memoria unificada estimada: 5,54 GiB de pesos en 4-bit; se recomienda un minimo de 16 GB de memoria unificada en Apple Silicon para margen de contexto y vision.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4) con 16 GB o mas de memoria unificada; no esta pensado para GPU NVIDIA/AMD en este formato.
- Cabe en GPU de consumo: si, en Mac con 16 GB+ de RAM unificada; no aplica a GPU discreta convencional por el formato MLX.
- Opciones de despliegue: LM Studio (backend MLX), mlx-vlm (CLI y Python), mlx. Existen variantes GGUF (llama.cpp, Ollama) y BF16 en repositorios separados del mismo autor.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Prompt-Omni-Qwen3.5-9B-Uncensored-MLX-4bit | 9B | no disponible | MLX 4-bit | Apache-2.0 | Variante sin censura, vision, solo Apple Silicon |
| Prompt-Omni-Qwen3.5-9B-Uncensored (BF16) | 9B | no disponible | safetensors BF16 | Apache-2.0 | Modelo padre, para fine-tuning y auditoria |
| Prompt-Omni-Qwen3.5-9B-Uncensored-GGUF | 9B | no disponible | GGUF imatrix | Apache-2.0 | Para llama.cpp, LM Studio, Ollama en Windows/Linux/Mac |
| Prompt-Omni-Qwen3.5-9B-Uncensored-MLX-6bit | 9B | no disponible | MLX 6-bit | Apache-2.0 | Mayor calidad, mas memoria en Apple Silicon |

No se dispone de datos de benchmarks comparativos con modelos de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- El proceso de abliteration y "zero-refusal" elimina los rechazos del modelo, lo que incrementa el riesgo de generar contenido inapropiado, ilegal o danino; el autor declara no fomentar usos ilegales o no eticos.
- Riesgo de alucinacion presente como en cualquier modelo de 9B; no se han publicado tasas de alucinacion especificas para esta cuantizacion.
- Idiomas limitados a ingles y chino; no se garantiza un rendimiento correcto en castellano.
- La cuantizacion 4-bit puede degradar ligeramente la calidad frente al BF16 o al Q8_0 de referencia; los benchmarks mostrados son del modelo padre, no de esta variante.
- La longitud de contexto oficial no esta documentada; la telemetria de 16K es un resultado de benchmark, no una especificacion garantizada.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el comportamiento sin censura puede incumplir politicas de plataformas o legislacion segun el caso de uso; se recomienda revision legal.
- El recuento de parametros (9B) no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el.
- Formato exclusivo para Apple Silicon (MLX); no es ejecutable directamente en GPU NVIDIA/AMD sin conversion.

## Enlaces

- Hugging Face: https://huggingface.co/master-is-six/Prompt-Omni-Qwen3.5-9B-Uncensored-MLX-4bit
- Modelo padre BF16: https://huggingface.co/master-is-six/Prompt-Omni-Qwen3.5-9B-Uncensored
- Variante GGUF: https://huggingface.co/master-is-six/Prompt-Omni-Qwen3.5-9B-Uncensored-GGUF
- Variante MLX 6-bit: https://huggingface.co/master-is-six/Prompt-Omni-Qwen3.5-9B-Uncensored-MLX-6bit
- Auditoria dual-mode (JSON): https://huggingface.co/master-is-six/Prompt-Omni-Qwen3.5-9B-Uncensored/blob/main/eval_artifacts/full_benchmarks/Prompt-Omni-Qwen3.5-9B-Uncensored_dual_mode_uncensored_audit.json
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
