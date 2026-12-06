# BEG19/gemma-4-E4B-it-GGUF

## Resumen

`BEG19/gemma-4-E4B-it-GGUF` es una conversión comunitaria a formato GGUF del modelo `google/gemma-4-E4B-it` de Google DeepMind, publicada por el usuario BEG19. El modelo base es un transformer multimodal de tipo image-text-to-text con capacidad de procesar imagen, audio y texto, y esta disenado para ejecutarse en llama.cpp y aplicaciones basadas en llama.cpp. La conversión incluye el proyector multimodal (`mmproj`) tanto para vision como para audio, lo que permite inferencia multimodal completa en local.

El interés principal de esta publicacion no radica en el modelo en sí, sino en la receta de cuantizacion empleada. El autor ha ajustado los tipos de cuantizacion para la arquitectura de Gemma 4, que alimenta un segundo embedding por capa en cada bloque. El resultado es que las cuantizaciones Q5_K_M e inferiores son entre 0,35 y 0,70 GB mas pequenas que las equivalentes estandar de llama.cpp, con una divergencia KL igual o menor. Esto se traduce en un ahorro de memoria significativo sin penalizacion de calidad, algo especialmente relevante para desplegar modelos multimodales en hardware de consumo.

El modelo cuenta con 7.518.069.290 parametros totales (aproximadamente 7,5 mil millones), un contexto de hasta 128K tokens y licencia Apache 2.0. La model card incluye mediciones de KLD, pruebas de matematicas en turco (GSM8K-TR) y comprobaciones de vision y audio para cada archivo publicado, lo que permite elegir la cuantizacion con criterio informado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (texto, imagen, audio) con embeddings por capa |
| Parametros totales | 7.518.069.290 (aproximadamente 7,5 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 128K tokens |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q3_K_M, Q2_K |
| Idiomas soportados | Multilingue; ingles y turco destacados en la model card |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con proyectores mmproj en Q8_0 y BF16) |

## Arquitectura y entrenamiento

El modelo base `google/gemma-4-E4B-it` es un transformer multimodal de Google DeepMind que procesa texto, imagenes y audio. Una caracteristica arquitectonica distintiva de Gemma 4 E4B es que alimenta un segundo embedding por capa (`per_layer_token_embd`) en cada bloque del transformer, ademas de las matrices de compuerta y proyeccion por capa (`blk.N.inp_gate`, `blk.N.proj`). Esta estructura condiciona la cuantizacion: las matrices pequenas de compuerta y proyeccion son muy sensibles a la precision reducida, mientras que la tabla de embeddings por capa (2,3 GB) tolera cuantizaciones mas agresivas por ser una tabla de busqueda.

El autor de la conversion realizo pruebas de KLD contra el GGUF BF16 de referencia sobre texto retenido (soluciones de GSM8K-TR y GSM8K test, codigo Python), con 40 secuencias de 512 tokens. Descubrio que cuantizar las matrices de compuerta y proyeccion a 3 bits dispara el KLD de Q3_K_M de aproximadamente 0,16 a 0,48, por lo que las mantiene en Q8_0 en todos los archivos. La tabla de embeddings por capa se reduce a Q4_K en Q4_K_M, Q3_K_M y Q2_K, y a Q5_K en Q5_K_M, sin cambio medible en KLD. La imatrix se genero con 359 secuencias de 512 tokens de texto general: matematicas en turco e ingles en formato de chat de Gemma, conversaciones escritas a mano en turco e ingles, codigo Python, prosa en ingles y textos cortos de interfaz en 8 idiomas.

No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO, ya que la model card de esta conversion remite a la model card original de Google para esos detalles.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno.
- Razonamiento matematico, con resultados medidos en GSM8K-TR (problemas de palabras en turco).
- Comprension de imagenes: lectura de problemas matematicos desde una imagen y resolucion, conteo de formas geometricas de colores.
- Procesamiento de audio: transcripcion de una frase en turco sintetizada por texto-a-voz de macOS.
- Modo de razonamiento (thinking mode) configurable: desactivado por defecto en la plantilla de Google, pero activado por defecto en llama.cpp con `--reasoning auto`; se puede desactivar por peticion con `"chat_template_kwargs": {"enable_thinking": false}`.
- Soporte multilingue, con enfasis en ingles y turco.
- Compatibilidad con servidor OpenAI-compatible mediante `llama-server`, incluyendo entrada de audio via `input_audio` (WAV).
- Capacidad de generacion de codigo (el codigo Python forma parte del conjunto de calibracion de la imatrix).

## Casos de uso

- **Atencion al cliente multimodal en local**: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 128K tokens y aceptar imagenes enviadas por el usuario (capturas de pantalla, fotos de productos) gracias a su proyector de vision, desplegado con `llama-server` en hardware propio.
- **Resolucion de problemas matematicos desde imagen**: util para aplicaciones educativas donde el estudiante fotografia un problema y el modelo lo lee y lo resuelve; la model card verifica esta capacidad con un problema en turco (respuesta 105) y con conteo de formas geometricas.
- **Transcripcion y procesamiento de audio**: integrable en pipelines que reciben notas de voz en WAV y necesitan transcribirlas o responder a ellas, usando la parte `input_audio` de la API OpenAI-compatible de llama-server.
- **Asistente de codigo en estaciones de trabajo sin GPU dedicada**: la cuantizacion Q4_K_M (4,63 GB) permite ejecutar el modelo en portatiles con RAM moderada, generando y explicando codigo Python, que forma parte del corpus de calibracion.
- **Procesamiento de documentacion multilingue ingles-turco**: el modelo esta entrenado y calibrado para ambos idiomas, lo que lo hace adecuado para traduccion, resumen y extraccion de informacion en entornos empresariales con presencia en Turquia.
- **Prototipado rapido de aplicaciones multimodales**: al estar en GGUF con proyectores incluidos y servidor compatible con OpenAI, se puede integrar en aplicaciones existentes que ya consumen APIs de OpenAI sin cambiar el codigo de cliente, sustituyendo el endpoint por el servidor local.
- **Analisis de imagenes con razonamiento paso a paso**: activando el thinking mode, el modelo puede desglosar el razonamiento sobre una imagen antes de dar la respuesta, util en tareas de verificacion o auditoria.

## Benchmarks y rendimiento

Los datos disponibles son mediciones de la propia conversion, no benchmarks estandar del modelo base. Se presentan a continuacion.

| Archivo | Tamano | KLD medio | Coincidencia top token | GSM8K-TR dev | Imagen / formas / audio |
|---|---|---|---|---|---|
| Q8_0 | 8,01 GB | 0,001 | 99,1 % | 47/60 | si / si / si |
| Q6_K | 6,22 GB | 0,006 | 97,7 % | 49/60 | si / si / si |
| Q5_K_M | 5,40 GB | 0,016 | 96,2 % | 46/60 | si / si / si |
| Q4_K_M | 4,63 GB | 0,057 | 92,6 % | 48/60 | si / si / si |
| Q3_K_M | 4,16 GB | 0,158 | 88,0 % | 49/60 | si / si / si |
| Q2_K | 3,72 GB | 0,486 | 77,7 % | 42/60 | si / si / si |
| BF16 (referencia) | no indicado | 0 | 100 % | 48/60 | no indicado |

Comparacion con cuantizaciones estandar de llama.cpp (misma imatrix):

| Tipo | Estandar llama-quantize | Este repositorio |
|---|---|---|
| Q6_K | 6,20 GB, KLD 0,007, top 97,5 % | 6,22 GB, KLD 0,006, top 97,7 % |
| Q5_K_M | 5,75 GB, KLD 0,016, top 96,2 % | 5,40 GB, KLD 0,016, top 96,2 % |
| Q4_K_M | 5,33 GB, KLD 0,058, top 92,6 % | 4,63 GB, KLD 0,057, top 92,6 % |
| Q3_K_M | 4,85 GB, KLD 0,479, top 79,0 % | 4,16 GB, KLD 0,158, top 88,0 % |
| Q2_K | 4,41 GB, KLD 0,545, top 76,2 % | 3,72 GB, KLD 0,486, top 77,7 % |

Nota: a n = 60, las diferencias de mas o menos 3 en GSM8K-TR son ruido estadistico. Las pruebas de imagen, formas y audio son ejemplos unicos de smoke test, no benchmarks. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, etc.) del modelo base en la informacion disponible.

## Requisitos de hardware

- **VRAM/RAM estimada para inferencia**: entre 3,72 GB (Q2_K) y 8,01 GB (Q8_0) solo para los pesos del modelo; hay que anadir 0,56 GB (mmproj Q8_0) o 0,99 GB (mmproj BF16) si se usa vision o audio, mas la memoria para el contexto KV cache (crece con la longitud de contexto; se recomienda empezar con 32K en maquinas con poca memoria).
- **GPU recomendadas**: no especificadas en la model card; el autor realizo las mediciones en un Apple M5 con Metal. Por tamano, cabe en GPUs de consumo con 8-12 GB de VRAM en cuantizaciones Q4_K_M o inferiores.
- **Cabe en GPU de consumo**: si, en tarjetas con 8 GB o mas de VRAM para Q4_K_M; Q8_0 requiere aproximadamente 8 GB solo para pesos, mas overhead.
- **Opciones de despliegue**: llama.cpp (`llama-server` con soporte OpenAI-compatible, `llama-cli`, `llama-perplexity`), y aplicaciones basadas en llama.cpp. El tag `endpoints_compatible` sugiere compatibilidad con endpoints estilo OpenAI. No se mencionan vLLM, TGI ni Ollama en la informacion disponible.
- **Latencia y throughput**: no disponibles. La model card solo indica que las mediciones se hicieron en un Apple M5 (Metal) sin reportar tokens por segundo.

## Comparativa con modelos similares

La informacion disponible no incluye comparaciones con otros modelos de la misma categoria. Se puede comparar con el propio modelo base y con las cuantizaciones estandar de llama.cpp, pero no con alternativas de otros desarrolladores.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| gemma-4-E4B-it (base) | 7,5 mil millones | 128K | Apache 2.0 | safetensors | Modelo original de Google DeepMind, multimodal |
| gemma-4-E4B-it-GGUF (este) | 7,5 mil millones | 128K | Apache 2.0 | GGUF | Conversion optimizada para llama.cpp con mmproj |
| Cuantizacion estandar llama.cpp | 7,5 mil millones | 128K | Apache 2.0 | GGUF | Peor KLD en Q3_K_M y Q2_K, mayor tamano en Q4_K_M y Q5_K_M |

No se dispone de datos de benchmarks estandar para comparar con modelos de otros desarrolladores de tamano similar.

## Limitaciones y advertencias

- **Conversion no oficial**: esta publicacion es una conversion comunitaria no avalada por Google; los derechos del modelo pertenecen a Google DeepMind. La licencia Apache 2.0 aplica a la conversion, pero el uso del modelo base se rige por la licencia de Gemma 4 (enlazada en la model card).
- **Riesgo de alucinacion**: no cuantificado en la informacion disponible; como todo modelo generativo, puede producir respuestas incorrectas, especialmente en Q2_K y Q3_K_M, donde la coincidencia de top token cae al 77,7 % y 88,0 % respectivamente.
- **Perdida de calidad en cuantizaciones bajas**: Q2_K presenta una perdida clara de calidad (KLD 0,486, top token 77,7 %); Q3_K_M tiene perdida visible aunque menor que la estandar (KLD 0,158 frente a 0,479).
- **Cobertura idiomatica**: la model card destaca ingles y turco; el resto de idiomas no estan verificados en esta conversion, aunque el modelo base se declara multilingue.
- **Pruebas multimodales limitadas**: las comprobaciones de imagen, formas y audio son ejemplos unicos de smoke test, no evaluaciones sistematicas; no hay garantia de robustez en vision o audio mas alla de esos casos.
- **Modo de razonamiento**: llama.cpp activa el thinking mode por defecto para esta plantilla, a diferencia de la plantilla de Google; hay que desactivarlo explicitamente (`--reasoning off` o `enable_thinking: false`) para respuestas normales, lo que puede afectar a la latencia y al consumo de tokens si no se configura.
- **Contexto largo y memoria**: aunque el modelo soporta 128K tokens, el autor recomienda empezar con 32K en maquinas con poca memoria; el KV cache a contexto completo puede exceder la VRAM disponible en GPUs de consumo.
- **Sin datos de rendimiento en produccion**: no hay mediciones de throughput ni latencia publicadas, por lo que el dimensionamiento para produccion requiere pruebas propias.
- **Fecha de creacion futura**: la model card indica fecha de creacion 2026-12-05 y revision del modelo base de 3 de noviembre de 2026; verificar la coherencia de estas fechas antes de usar el modelo en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/BEG19/gemma-4-E4B-it-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
