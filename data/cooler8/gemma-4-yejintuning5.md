# cooler8/Gemma-4-yejintuning5

## Resumen

`cooler8/Gemma-4-yejintuning5` es un ajuste fino del modelo coreano `VIDraft/JGOS-31B-VID`, que a su vez deriva de `google/gemma-4-31B-it`. Lo desarrolla el usuario independiente `cooler8` y su objetivo declarado es optimizar el rendimiento en benchmarks de lengua coreana (KMMLU-Pro, CLIcK, KoBALT, IFEval-Ko) manteniendo el recuento de parámetros por debajo de los 30.000 millones. El modelo se publica con licencia Apache 2.0 y pesos en formato FP8 dinámico mediante `compressed-tensors`.

La propuesta tecnica del autor combina tres tecnicas: una fusion selectiva de vectores de tarea por capas con transicion cosenoidal (separando capas lexico-morfologicas de capas de razonamiento e instrucciones), un proceso de DPO on-policy anclado sobre datos nativos en coreano sin traduccion, y una adaptacion de anchura del MLP mediante Cholesky-Wanda en precision float64. El resultado son 29.901.352.796 parametros (29,9014B) con las 60 capas del transformer de texto intactas y una torre de vision de 2 capas.

El modelo esta pensado para tareas de texto en coreano e ingles, con pipeline declarado `image-text-to-text` aunque el ejemplo de uso de la model card desactiva explicitamente las modalidades de imagen, video y audio. Es relevante para quienes necesitan un modelo sub-30B con buen rendimiento en evaluaciones coreanas y dispuesto a desplegarse en FP8 sobre una unica GPU de gama alta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only multimodal (Gemma 4), 60 capas de texto, torre de vision de 2 capas |
| Parametros totales | 29.901.352.796 (29,9014B) |
| Parametros activos | no disponible (no es MoE segun la informacion) |
| Longitud de contexto | no disponible (el ejemplo de vLLM usa `max_model_len=8192`) |
| Tipos de cuantizacion | FP8_DYNAMIC via `compressed-tensors` (31,39 GB, 7 shards safetensors) |
| Idiomas soportados | coreano (ko), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compatible con `compressed-tensors`) |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura Gemma 4 de 31B en su variante instruct (`google/gemma-4-31B-it`) y hereda la geometria de 60 capas de transformer de texto con `text_config.intermediate_size = 20608` y una torre de vision de 2 capas. El autor aplica una adaptacion de anchura del MLP mediante regresion multi-ridge Cholesky-Wanda calculada en float64 sobre 86.302 tokens coreanos con balance de licencias, con un error relativo medio del MLP del 1,2403 %. No se elimina ninguna capa. El `lm_head.weight` esta atado (tied) y se omite del checkpoint.

El post-entrenamiento se estructura en tres tramos de capas: las capas bajas y medias (L0-L33) reciben un DPO on-policy anclado en coreano nativo con factor 1,05x (`v4R2B_dpo_r16`, 0 % de traduccion); las capas L34-L41 forman una rampa cosenoidal de transicion; y las capas altas (L42-L59) reciben un DPO on-policy con normalizacion de longitud calibrada (`v4R2A_lndpo_r32`, `beta_ln = 18.0`). El autor declara verificacion de contaminacion con cero coincidencias frente a un indice de 1.170.030 entradas de 13-gramos sobre 14 benchmarks. La plantilla de chat activa `enable_thinking=false` por defecto.

## Capacidades

- Generacion de texto en coreano e ingles con enfasis en calidad nativa coreana (sin "translationese" segun el autor).
- Razonamiento y conocimiento en dominios coreanos (KMMLU-Pro, KoBALT, HAE-RAE).
- Comprension lectora y tareas de sentido comun en coreano (CLIcK, Com2).
- Razonamiento matematico multietapa (Ko-MuSR) y STEM duro (Hard-STEM-500).
- Seguimiento de instrucciones en coreano (IFEval-Ko) y tareas de multiples marcadores (Multi-Marker-600).
- Capacidad multimodal declarada por el pipeline (`image-text-to-text`), aunque el ejemplo oficial desactiva imagen, video y audio.
- Modo thinking desactivable via plantilla de chat (`enable_thinking`).

## Casos de uso

- Atencion al cliente en coreano: el modelo puede gestionar conversaciones multi-turno con un contexto de al menos 8.192 tokens (segun el ejemplo de vLLM) y un rendimiento alto en IFEval-Ko (0,8304), lo que reduce instrucciones mal seguidas en flujos guiados.
- Asistencia legal y administrativa coreana: su puntuacion en KMMLU-Pro (0,7140) y KoBALT (0,6429) lo hace util para resumen y consulta sobre normativa, siempre con supervision humana por riesgo de alucinacion.
- Generacion de contenido editorial en coreano nativo: el entrenamiento declarado sin traduccion busca producir texto idiomatico, adecuado para redaccion de marketing o documentacion localizada.
- Tutoria STEM en coreano: con 0,7880 en Hard-STEM-500 y 0,7467 en Ko-MuSR puede apoyar explicaciones paso a paso de problemas matematicos y cientificos.
- Evaluacion y anotacion de datos coreanos: util como modelo de referencia para clasificar, etiquetar o generar pares de preferencia en pipelines de RLHF/DPO en coreano.
- Despliegue en produccion con FP8: al publicarse en `compressed-tensors` FP8_DYNAMIC y pesar 31,39 GB, cabe en una GPU de 40-48 GB y permite servir inferencia con vLLM a coste moderado.
- Investigacion en fusion de modelos: la receta de fusion selectiva por capas y DPO anclado sirve como referencia reproducible para experimentos de model merging en lenguas de bajos recursos.

## Benchmarks y rendimiento

Resultados declarados por el autor en su evaluacion local `eval8` (8.209 items), sin verificacion independiente:

| Benchmark | Items | Puntuacion |
|---|---|---|
| KMMLU-Pro | 2.822 | 0,7140 |
| CLIcK | 1.995 | 0,9850 |
| Ko-MuSR | 750 | 0,7467 |
| Com2-main (ko) | 500 | 0,7900 |
| KoBALT-700 (strict / relaxed) | 700 | 0,6429 / 0,6443 |
| IFEval-Ko (prompt_strict / mean4) | 342 | 0,8304 / 0,8559 |
| Hard-STEM-500 | 500 | 0,7880 |
| Multi-Marker-600 | 600 | 0,8083 |
| Compuesto kai7_strict / kai7_mean4 | 8.209 | 0,6811 / 0,6847 |

No se han publicado resultados comparativos con modelos de referencia en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en FP8: aproximadamente 31,4 GB solo para pesos, mas overhead de KV cache y activaciones; con `gpu_memory_utilization=0.90` el autor asume una GPU de al menos 40 GB.
- GPU recomendadas: A100 80 GB, H100 80 GB, L40S 48 GB, A6000 48 GB. En GPUs de 40 GB el margen es ajustado y depende de la longitud de contexto.
- GPU de consumo: no cabe en RTX 4090 (24 GB) ni en RTX 3090 en FP8; requeriria cuantizaciones adicionales (por ejemplo GGUF de 4-6 bits) no publicadas en el repositorio.
- Opciones de despliegue: vLLM es el unico documentado por el autor (`compressed-tensors` FP8_DYNAMIC). No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cooler8/Gemma-4-yejintuning5 | 29,9B | no disponible (ejemplo 8.192) | Ajuste fino coreano FP8 | Apache 2.0 | Hugging Face |
| google/gemma-4-31B-it | ~31B | no disponible | Base instruct multimodal | Gemma (terminos propios) | Hugging Face |
| VIDraft/JGOS-31B-VID | ~31B | no disponible | Base coreana del ajuste | no disponible | Hugging Face |

No se dispone de datos de benchmarks de los modelos alternativos en la informacion proporcionada para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- Los benchmarks son una evaluacion local del autor (`eval8`), no verificada de forma independiente; deben tomarse con cautela.
- El modelo esta especializado en coreano e ingles; su rendimiento en castellano u otras lenguas no esta documentado y previsiblemente sera inferior.
- Riesgo de alucinacion inherente a modelos de este tamano, especialmente en dominios legales, medicos o cientificos; requiere supervision humana en produccion.
- Aunque el pipeline declara `image-text-to-text`, el ejemplo oficial desactiva imagen, video y audio; la funcionalidad multimodal no esta validada en la model card.
- La cuantizacion FP8_DYNAMIC puede introducir perdida de calidad frente a BF16; no se publican pesos en precision completa en el repositorio.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion de la comunidad.
- Aunque la licencia es Apache 2.0, el modelo base `google/gemma-4-31B-it` se distribuye bajo los terminos de Gemma, que pueden imponer restricciones adicionales de uso comercial; conviene revisar la compatibilidad antes de desplegar en produccion.
- La fecha de creacion (2026-12-04) y el nombre del modelo base no son verificables de forma independiente; tratar la informacion de la model card como declaraciones del autor.

## Enlaces

- Hugging Face: https://huggingface.co/cooler8/Gemma-4-yejintuning5
- Modelo base coreano: https://huggingface.co/VIDraft/JGOS-31B-VID
- Modelo base original: https://huggingface.co/google/gemma-4-31B-it
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion disponible.
