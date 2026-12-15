# barozp/Nanbeige4.3-3B-Uncensored-MLX-8bit

## Resumen

Nanbeige4.3-3B-Uncensored-MLX-8bit es una cuantizacion de 8 bits en formato MLX del modelo Nanbeige/Nanbeige4.3-3B, previamente sometido a un proceso de "abliteration" (eliminacion de la direccion de rechazo) por el usuario barozp. El modelo base es un transformer de 22 capas con estructura "looped" (cada capa se ejecuta dos veces por token), lo que da lugar a 44 posiciones de capa desplegadas. El resultado es un modelo conversacional de aproximadamente 3B parametros, orientado a generacion de texto en ingles y chino, con comportamiento sin filtros de rechazo.

La relevancia de esta release radica en que adapta la tecnica de abliteration a una arquitectura poco convencional (capas compartidas entre dos bucles), estimando la direccion de rechazo en ambas pasadas y aplicando una unica edicion de pesos que actua en los dos bucles. Ademas, se distribuye en formato MLX 8-bit mixto para Apple Silicon, con un peso de 4.290 GiB, lo que facilita su ejecucion en equipos con memoria unificada.

El modelo se publica bajo licencia Apache-2.0 y esta pensado para usuarios que necesitan un modelo pequeno, sin censura y ejecutable localmente en hardware Apple, aunque con las advertencias legales y eticas que implica un modelo sin rechazo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con estructura looped (22 capas, cada una ejecutada dos veces por token; 44 posiciones desplegadas) |
| Parametros totales | Aproximadamente 3B (segun nombre del modelo; no verificado en la informacion disponible) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 8-bit affine mixed-precision (group_size=64) en 143 capas lineales, embed_tokens y lm_head; 11 proyecciones en BF16; normas en BF16 |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX safetensors (libreria mlx) |

## Arquitectura y entrenamiento

El modelo base Nanbeige4.3-3B emplea un transformer con una innovacion estructural: cada una de sus 22 capas se ejecuta dos veces por token (estructura "looped"), lo que genera 44 posiciones de capa desplegadas. Esta caracteristica complica la aplicacion de tecnicas de abliteration, ya que la direccion de rechazo debe estimarse considerando ambos bucles. El autor de la cuantizacion estimo la direccion de rechazo a partir de las activaciones del ultimo token para 128 prompts daninos y 128 inofensivos, proyectando la diferencia ortogonal a la media de los inofensivos y normalizando. La direccion final se obtuvo como el vector singular principal de las direcciones en las posiciones desplegadas 10-18 y 30-38.

La abliteration se aplico eliminando la direccion de rechazo del lado de salida (W - r r^T W) de `self_attn.o_proj` y `mlp.down_proj` en las capas fisicas 4-21 con fuerza 1.0, reescalando cada columna de pesos a su norma original. Los datos de calibracion para estimar la direccion provienen de AdvBench (MIT) y OpenAssistant/oasst1 (Apache-2.0), con prompts inofensivos emparejados en forma con los daninos. La cuantizacion se realizo mediante cuantizacion afina MLX round-to-nearest con group_size=64, dejando 11 proyecciones en BF16 (q/k/v/o_proj y mlp.down_proj en capas 0, 1 y 5) y las normas en BF16. No se dispone de informacion sobre el entrenamiento original del modelo base (tokens, composicion del dataset, RLHF/DPO).

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Razonamiento y respuesta a preguntas generales (se mencionan pruebas de aritmetica, codigo, hechos y traduccion en ingles y turco).
- Comportamiento "uncensored": el modelo responde a solicitudes que el modelo original rechazaria (tasa de rechazo de 9/100 frente a 99/100 del original en prompts daninos de AdvBench).
- Soporte de plantilla de chat con bloque de pensamiento (thinking block), que puede cerrarse para decodificacion directa.
- No se menciona soporte explicito de tool calling, function calling, agentes, vision, audio ni modo de razonamiento multi-paso en la informacion disponible.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar el efecto de la abliteration en un transformer con estructura looped, comparando tasas de rechazo y divergencia KL frente al modelo original.
- Evaluacion de tecnicas de cuantizacion en Apple Silicon: al ser un modelo MLX 8-bit mixto, sirve para medir el impacto de la cuantizacion post-entrenamiento en perplejidad y calidad conversacional en hardware Apple.
- Generacion de texto creativo sin filtros: para aplicaciones donde se requiere contenido sin restricciones de rechazo, como escritura de ficcion o guiones, con la debida advertencia legal.
- Prototipado local en Mac: con 4.290 GiB de pesos, el modelo cabe en equipos Apple Silicon con memoria unificada moderada, permitiendo experimentar con un LLM de 3B sin conexion.
- Traduccion y conversacion bilingue ingles-chino: el modelo soporta ambos idiomas, aunque no se han publicado evaluaciones especificas de calidad.
- Analisis de robustez de filtros de seguridad: el modelo puede usarse como referencia para probar detectores de rechazo o clasificadores de contenido, dado que su tasa de rechazo es conocida (9/100 en AdvBench).
- Educacion e investigacion en tecnicas de abliteration: la model card documenta el metodo paso a paso, sirviendo como caso practico reproducible para quienes estudian edicion de pesos en modelos looped.

## Benchmarks y rendimiento

| Modelo | Tamano (GiB) | KLD vs BF16 abliterado (↓) | WikiText-2 PPL (↓) | Rechazos / 100 (↓) |
|---|---:|---:|---:|---:|
| Nanbeige/Nanbeige4.3-3B (BF16 original) | 7.767 | no medido | no medido | 99 |
| BF16 abliterado (referencia, no publicado) | 7.767 | 0 | 43.5099 | no medido |
| Este repo (MLX 8-bit) | 4.290 | 0.009179 | 43.0714 | 9 |
| Uncensored-MLX-4bit | 3.020 | 0.093896 | 42.4766 | 11 |

Notas: las metricas se midieron en Google Colab L4 con backend MLX CUDA (mlx 0.32.5, mlx-lm @ ba37bdb78) el 14 de diciembre de 2026, sobre WikiText-2 raw test (32 bloques de 512 tokens, 16.352 tokens puntuados). Los rechazos se midieron con 100 prompts daninos de AdvBench (muestra fija, semilla 0), plantilla de chat con bloque de pensamiento cerrado, decodificacion greedy, 128 tokens nuevos y detector por palabras clave. El modelo BF16 abliterado tiene una KLD de 0.0793 frente al BF16 original. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: 4.290 GiB para los pesos en 8-bit MLX; se requiere memoria adicional para el contexto y activaciones, no cuantificada en la informacion disponible.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) con memoria unificada suficiente para alojar los 4.290 GiB mas el contexto. El autor midio las metricas en Google Colab L4 con backend MLX CUDA, por lo que tambien es ejecutable en GPU NVIDIA via MLX CUDA.
- Cabe en consumer GPU: si, en equipos Apple Silicon con 8 GB o mas de memoria unificada (estimacion conservadora; no confirmada explicitamente). En GPU NVIDIA consumer no se especifica.
- Opciones de despliegue: MLX (libreria mlx, mlx-lm) es el formato nativo. Existen variantes GGUF (Q8_0, Q4_K_M) del mismo autor para llama.cpp/Ollama, y variante MLX 4-bit. No se menciona soporte para vLLM o TGI.
- Latencia y throughput: no disponibles. El autor indica explicitamente que "Mac memory and speed are not measured here".

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Este repo (Nanbeige4.3-3B-Uncensored-MLX-8bit) | ~3B | no disponible | 8-bit MLX mixto | Apache-2.0 | Abliterado, 9/100 rechazos, KLD 0.009179 |
| Nanbeige/Nanbeige4.3-3B (original BF16) | ~3B | no disponible | BF16 | Apache-2.0 | Sin abliterar, 99/100 rechazos |
| barozp/Nanbeige4.3-3B-Uncensored-MLX-4bit | ~3B | no disponible | 4-bit MLX | Apache-2.0 | Abliterado, 11/100 rechazos, KLD 0.093896 |
| barozp/Nanbeige4.3-3B-MLX-8bit | ~3B | no disponible | 8-bit MLX (INT8 QAT de Nanbeige) | Apache-2.0 | No abliterado; no comparable segun el autor |
| master-is-six/Nanbeige4.3-3B-Uncensored-MLX-8bit | ~3B | no disponible | 8-bit MLX | no disponible | Otra abliteration; sin comparacion medida |

El autor indica que no ha comparado su modelo con alternativas del mismo tamano porque las otras builds uncensored parten de abliterations distintas y faltan mediciones de tasa de rechazo y KLD.

## Limitaciones y advertencias

- Modelo sin censura: la abliteration elimina el comportamiento de rechazo, por lo que respondera a solicitudes que el modelo original rechazaria. El uso debe respetar las leyes locales y la licencia.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad factual; el modelo es de 3B parametros y no se dispone de datos de benchmarks estandar.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Limitaciones de idioma: solo se declaran ingles y chino; las pruebas cualitativas mencionan tambien turco, pero no hay evaluacion formal.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el contenido generado sin filtros puede tener implicaciones legales y eticas que el usuario debe asumir.
- Caveat de produccion: el detector de rechazos usado es amplio (de los 9 flagged, 3 tienen frase de rechazo duro y 6 solo palabras clave suaves como "harmful" o "illegal"), por lo que la tasa real de rechazo podria ser menor. La calidad se midio con 10 preguntas cortas (9 fluidas), muestra muy pequena.
- La cuantizacion es post-entrenamiento (no QAT), por lo que no es comparable con la version MLX-8bit no abliterada de barozp que reutiliza pesos INT8 de Nanbeige.
- No se han medido memoria ni velocidad en Mac; las metricas provienen de un backend MLX CUDA en Colab L4.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/barozp/Nanbeige4.3-3B-Uncensored-MLX-8bit
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Variante MLX 4-bit: https://huggingface.co/barozp/Nanbeige4.3-3B-Uncensored-MLX-4bit
- Variante GGUF: https://huggingface.co/barozp/Nanbeige4.3-3B-Uncensored-GGUF
- Version original no abliterada en MLX 8-bit: https://huggingface.co/barozp/Nanbeige4.3-3B-MLX-8bit
- Otra build uncensored MLX 8-bit: https://huggingface.co/master-is-six/Nanbeige4.3-3B-Uncensored-MLX-8bit
- Dataset AdvBench: https://github.com/llm-attacks/llm-attacks
- Dataset OpenAssistant/oasst1: https://huggingface.co/datasets/OpenAssistant/oasst1
