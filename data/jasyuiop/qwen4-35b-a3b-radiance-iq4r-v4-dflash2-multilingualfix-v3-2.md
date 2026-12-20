# jasyuiop/Qwen4-35B-A3B-Radiance-IQ4R-V4-DFlash2-MultilingualFix-v3.2

## Resumen

Qwen4-35B-A3B-Radiance-IQ4R-V4-DFlash2-MultilingualFix-v3.2 es una build cuantizada del modelo Qwen4-35B-A3B de Alibaba Qwen en formato Radiance (`.rad`), creada por el usuario jasyuiop. Se trata de un modelo MoE de 35B parámetros totales y aproximadamente 3B activos, con un tower de visión en BF16 y un drafter DFlash2 integrado para decodificación especulativa. La build incorpora la LoRA Multilingual-Fix v3.2 de LPFchan fusionada en `lm_head` antes de la cuantización, con el objetivo de reducir la deriva de idioma (palabras inventadas, frases invertidas, palabras en inglés sueltas y, ocasionalmente, caracteres CJK) que el modelo base muestra en respuestas en turco.

La relevancia de esta ficha es doble: por un lado, documenta una receta de cuantización mixta (int8 GPTQ con rotación Hadamard en lineales del tronco, 4-bit trellis GPTQ en expertos enrutados con 32 expertos outlier en BF16, BF16 en mezcladores hyper-connection y torre de visión, E4M3 en la tabla PLE de n-gramas) que permite ejecutar un MoE de 35B en una GPU consumer de 16 GB; por otro, muestra un caso de uso de ajuste post-entrenamiento centrado exclusivamente en la capa de salida para corregir fugas de idioma en lenguas de escritura latina, específicamente turco.

El repositorio ocupa 43,5 GB y contiene un único archivo `.rad` de 40,52 GiB. La licencia es Apache 2.0, heredada de todos sus componentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer con delta-net projections, hyper-connection mixers, PLE (n-gram table) y vision tower; drafter DFlash2 integrado |
| Parametros totales | 35B (según nombre del modelo base) |
| Parametros activos | ~3B (según nombre del modelo base) |
| Longitud de contexto | No disponible en la información proporcionada (la evaluación menciona pruebas a ~240K tokens) |
| Tipos de cuantizacion | Mixta: int8 GPTQ Hadamard-rotado (lineales del tronco), 4-bit trellis GPTQ (expertos enrutados), BF16 (32 expertos outlier, hyper-connection mixers, proyecciones PLE, vision tower), int8 (`lm_head`), E4M3 (tabla PLE de n-gramas), MXFP4 + 2-bit draft head (drafter DFlash2) |
| Idiomas soportados | Turco (`tr`) declarado; otros idiomas no probados en esta build |
| Licencia | Apache 2.0 |
| Formato de pesos | Radiance (`.rad`), archivo único de 43.512.446.976 bytes (40,52 GiB) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un MoE de 35B parámetros con ~3B activos. La build emplea la receta IQ4R-V4 + DFlash2 de StillDeadcode (84 reglas), que cuantiza de forma diferenciada cada tipo de tensor: lineales del tronco (atención, proyecciones delta-net) en int8 GPTQ con rotación Hadamard; expertos enrutados en 4-bit trellis GPTQ salvo 32 expertos outlier mantenidos en BF16; mezcladores hyper-connection, proyecciones PLE y torre de visión en BF16; `lm_head` en int8; tabla PLE de n-gramas en E4M3. El drafter DFlash2 se añade con lineales MXFP4 y una cabeza de draft de 2 bits derivada del `lm_head` fusionado; no se incluye la cabeza MTP nativa, por lo que la decodificación especulativa usa únicamente DFlash2.

El proceso de construcción parte del checkpoint BF16 oficial `Qwen/Qwen4-35B-A3B` (revisión `c93e56b8...`), fusiona la LoRA Multilingual-Fix v3.2 de LPFchan (rank 37, revisión `7aa8b663...`, solo sobre `lm_head`, fuerza 1.0) con `rad-convert --lora`, cuantiza con la receta embebida en el contenedor `-1215` de StillDeadcode usando los Hessians de calibración `gostar77/qwen4-35b-a3b-hessians` (`grams-long/`, 4,45M tokens, documentos cortos más 3 trazas agénticas largas) y finalmente fusiona el drafter `incoai/Qwen4-35B-A3B-DFlash2`. La calibración difiere de la del contenedor original de StillDeadcode (12,32M tokens no públicos), por lo que la tabla KL de ese repositorio no es aplicable a este archivo y la calidad puede diferir ligeramente, sobre todo en los expertos de 4 bits. Todo el proceso se ejecutó con `rad-convert` de `stilldeadcode/radiance:2.11.0` en una RX 9070 XT (gfx1201, 16 GB) en aproximadamente 2 horas.

## Capacidades

- Generación de texto y razonamiento en turco con menor deriva de idioma que el modelo base (supresión de palabras inventadas, frases invertidas, palabras en inglés sueltas y caracteres CJK).
- Capacidad de visión gracias a la torre de visión completa en BF16 incluida en la build.
- Decodificación especulativa mediante el drafter DFlash2 integrado (lineales MXFP4 y cabeza de draft de 2 bits).
- Soporte de contexto largo: la evaluación del autor menciona pruebas a ~240K tokens con resultados utilizables.
- Capacidades multilingües del modelo base, aunque en esta build solo el turco ha sido evaluado.
- Capacidades de código, matemáticas y razonamiento general heredadas del modelo base, no re-medidas de forma independiente en esta build.
- Compatibilidad con endpoint OpenAI a través del servidor Radiance 2.11.0.

## Casos de uso

- Atención al cliente en turco: el modelo puede gestionar conversaciones multi-turno en turco con contexto largo (hasta ~240K tokens según las pruebas del autor) sin las fugas de inglés o caracteres CJK que el modelo base presenta, lo que reduce la necesidad de post-procesado o filtros de idioma en producción.
- Generación de contenido en turco para medios o marketing: la supresión de palabras inventadas y frases invertidas permite usar el modelo para redacción de artículos, descripciones de producto o guiones con menos revisión editorial que con el contenedor stock.
- Procesamiento de documentos largos en turco: con contexto de ~240K tokens y visión integrada, es adecuado para extraer información de contratos, informes o documentos escaneados en turco en un único paso.
- Despliegue en GPU consumer: al ocupar 40,52 GiB en disco y usar cuantización mixta con expertos en 4 bits, puede ejecutarse en una GPU de 16 GB (el autor lo construyó en una RX 9070 XT) con `kv-cache-dtype: i8` y `ngram-placement: disk`, lo que permite prototipado local de un MoE de 35B.
- Asistente de código en entornos turcos: aunque las capacidades de código no se re-midieron en esta build, el modelo base las soporta y la LoRA solo afecta a `lm_head`; es utilizable para autocompletado y explicación de código con comentarios o documentación en turco.
- Evaluación de técnicas de cuantización: la build sirve como caso de estudio reproducible de receta IQ4R-V4 + DFlash2 con calibración alternativa y fusión de LoRA en la capa de salida, útil para investigadores que comparan esquemas de cuantización mixta en MoE.
- Traducción y localización asistida: el ajuste de la capa de salida reduce la mezcla de idiomas, lo que lo hace adecuado para tareas de traducción o localización hacia turco donde la pureza lingüística es crítica.

## Benchmarks y rendimiento

El autor publica una evaluación indicativa a pequeña escala (12 respuestas por configuración, 2 ejecuciones, prompts en turco, verificación manual de caracteres de scripts extranjeros, palabras en inglés sueltas y errores de significado):

| `min_p` | Fuga de script extranjero / inglés |
|---|---|
| 0 | 2 casos (una palabra en chino, una palabra malformada tipo inglés) |
| 0.05 | Ninguna, salvo un término técnico ("motor mount") |

Con `min_p` activado, temperaturas 0.6 y 0.7 no mostraron diferencias significativas. A ~240K tokens de contexto con `min_p 0.05`, el contenedor stock de StillDeadcode produjo turco roto con errores a nivel de letra y palabras en inglés, mientras que esta build se mantuvo utilizable con unos pocos errores pequeños de ortografía o significado por respuesta.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor indica que no se ejecutó medición KL frente a BF16 para este archivo y que las capacidades de código e inglés general no se re-midieron de forma independiente.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo de pesos ocupa 40,52 GiB; con cuantización mixta y caché KV en int8 (`kv-cache-dtype: i8`), el autor lo ejecutó en una GPU de 16 GB (RX 9070 XT, gfx1201) usando `ngram-placement: disk` para descargar la tabla PLE a disco.
- GPU recomendadas: RX 9070 XT (16 GB) es la plataforma de construcción y prueba declarada; para mayor margen de contexto y velocidad se recomiendan GPUs de 24 GB o más (RTX 4090, RTX 5090, A100, H100), aunque no hay datos publicados de rendimiento en esas tarjetas.
- Cabe en GPU consumer: sí, en GPUs de 16 GB con las opciones de configuración indicadas (`ngram-placement: disk`, caché KV int8).
- Opciones de despliegue: servidor Radiance 2.11.0 (probado por el autor) con endpoint compatible con OpenAI; no se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponibles. La decodificación especulativa con el drafter DFlash2 está integrada, pero no se publican cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Radiance-IQ4R-V4-DFlash2-MultilingualFix-v3.2 (esta build) | 35B totales / ~3B activos | ~240K tokens probados (no confirmado como máximo) | Apache 2.0 | Radiance `.rad` (40,52 GiB) | LoRA Multilingual-Fix v3.2 en `lm_head`, calibración `grams-long` (4,45M tokens), DFlash2 sin MTP nativo |
| StillDeadcode/qwen4-35b-a3b-iqr-v4 (`iq4r-v4-df2-1215.rad`) | 35B totales / ~3B activos | No disponible | Apache 2.0 | Radiance `.rad` (mismo tamaño) | Misma receta y tipos de tensor; sin LoRA multilingüe; calibración de 12,32M tokens no pública; en pruebas del autor produjo turco roto a ~240K tokens |
| Qwen/Qwen4-35B-A3B (modelo base) | 35B totales / ~3B activos | No disponible | Apache 2.0 | BF16 (safetensors) | Modelo oficial de Alibaba Qwen; sin corrección de deriva de idioma en turco; requiere hardware muy superior al estar en BF16 |
| Qwen4-35B-A3B-Multilingual-Fix-LoRA (LPFchan) | LoRA sobre `lm_head` (rank 37) | No aplica | Apache 2.0 | Adaptador PEFT | Componente de esta build; no es un modelo autónomo, debe fusionarse sobre el base |

## Limitaciones y advertencias

- La evaluación del autor es de muestra pequeña (12 respuestas por configuración, 2 ejecuciones) y solo en turco; los resultados deben tratarse como indicativos, no como benchmark.
- Otros idiomas distintos del turco no han sido probados en esta build, aunque el modelo base es multilingüe.
- No se ejecutó medición KL frente al modelo BF16 para este archivo; la calidad puede diferir ligeramente del contenedor stock, especialmente en los expertos de 4 bits, debido al cambio de conjunto de calibración (4,45M tokens frente a 12,32M tokens no públicos).
- Las capacidades de código e inglés general no se re-midieron de forma independiente; la LoRA solo toca `lm_head` y su autora no reporta cambios notables en benchmarks, pero conviene verificar en la carga de trabajo propia.
- Pueden aparecer errores pequeños de ortografía o significado en contextos muy largos.
- Riesgo de alucinación y sesgos heredados del modelo base Qwen4-35B-A3B, no evaluados específicamente en esta build.
- La configuración de muestreo recomendada (`temperature 0.6`, `min_p 0.05`, `presence_penalty 0`) es importante: sin `min_p` se observaron fugas de script extranjero e inglés en las pruebas del autor.
- El formato `.rad` requiere el runtime Radiance 2.11.0; no es directamente compatible con vLLM, llama.cpp, Ollama ni TGI según la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero los componentes deben mantener sus avisos de atribución (Qwen, LPFchan, StillDeadcode, incoai, gostar77).
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay validación independiente de la comunidad.

## Enlaces

- Hugging Face (esta build): https://huggingface.co/jasyuiop/Qwen4-35B-A3B-Radiance-IQ4R-V4-DFlash2-MultilingualFix-v3.2
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- LoRA Multilingual-Fix: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Herramienta Radiance: https://codeberg.org/StillDeadcode/radiance
- Contenedor de referencia de StillDeadcode: https://huggingface.co/StillDeadcode/qwen4-35b-a3b-iqr-v4
- Hessians de calibración: https://huggingface.co/gostar77/qwen4-35b-a3b-hessians
- Drafter DFlash2: https://huggingface.co/incoai/Qwen4-35B-A3B-DFlash2
