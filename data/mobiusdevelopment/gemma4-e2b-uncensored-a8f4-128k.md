# MobiusDevelopment/Gemma4-E2B-Uncensored-A8F4-128K

## Resumen

Gemma4-E2B Uncensored A8F4 (128K) es una cuantizacion mixta en formato GGUF del modelo Gemma 4 E2B instruction-tuned de Google, publicada por MobiusDevelopment. Parte de los pesos QAT (quantization-aware trained) oficiales y aplica la receta de "uncensoring" Heretic desarrollada por coder3101, que elimina la mayor parte de las negativas del modelo base. El resultado es un modelo multimodal (texto, imagen y audio) de 4.628 millones de parametros con una ventana de contexto de 128K tokens que, segun el autor, se ejecuta integramente en GPU con solo 3 GB de VRAM.

La innovacion tecnica principal es el esquema de cuantizacion mixta A8F4: la atencion (q, k, v y proyeccion de salida), los embeddings de token y la tabla de embeddings por capa se mantienen en Q8_0, mientras que la FFN se cuantiza con la mezcla estandar Q4_K_M. El autor justifica esta eleccion porque la atencion opera sobre todos los tokens y acumula error, y porque la edicion Heretic reside precisamente en esas capas. La tabla de embeddings por capa (2,5 GB del fichero) es una tabla de consulta que Ollama mantiene en RAM del sistema, por lo que no consume VRAM.

El modelo es relevante para desarrolladores que necesitan un modelo multimodal con contexto muy largo en hardware de consumo, sin restricciones de contenido en las respuestas. No se han publicado resultados de benchmarks estandar (MMLU-Pro, GSM8K, HumanEval+), y el propio autor advierte que no ha probado la entrada de audio. La licencia es Apache 2.0, heredada de Gemma 4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only multimodal (Gemma 4 E2B), con atencion, FFN y tabla de embeddings por capa; proyector de vision y audio |
| Parametros totales | 4.628.569.635 |
| Parametros activos | no disponible |
| Longitud de contexto | 131.072 tokens (128K); num_ctx por defecto 131072 |
| Tipos de cuantizacion | Mixta A8F4: atencion (q, k, v, output), embeddings de token y tabla de embeddings por capa en Q8_0; FFN en Q4_K_M (ffn_gate y ffn_up en Q4_K, ffn_down mitad Q6_K mitad Q4_K); proyector vision/audio en Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (fichero principal de 4,22 GB + proyector mmproj de 0,56 GB) |

## Arquitectura y entrenamiento

El modelo base es google/gemma-4-E2B-it-qat-q4_0-unquantized, un transformer decoder-only multimodal de Google entrenado con QAT (quantization-aware training), lo que significa que los pesos se optimizaron teniendo en cuenta la cuantizacion posterior. Dispone de un proyector de vision y audio que permite la entrada de imagen y audio ademas de texto. La variante heretic de coder3101 aplica una edicion limitada a las capas 6 a 24 para eliminar las negativas del modelo; segun coder3101, la tasa de negativas baja de 99/100 a 7/100 con una divergencia KL de 0,0056 respecto al original.

La cuantizacion de esta build se realizo con llama-quantize (llama.cpp b13032) a partir de los safetensors BF16, sin imatrix, usando tipo base Q4_K_M y overrides `--tensor-type` para forzar la atencion a Q8_0 y `--token-embedding-type q8_0`. Las metricas de fidelidad se midieron contra la conversion BF16 sobre 60 KB de codigo Python (32 fragmentos de 512 tokens): divergencia KL media de 0,0163 frente a 0,0240 de Q4_K_M puro, percentil 99 de 0,193 frente a 0,261, cambio de perplejidad de +1,3 % frente a +0,8 % y coincidencia del token top del 95,9 % frente al 95,0 %. El fichero resultante ocupa 4,22 GB frente a 3,42 GB de Q4_K_M. No se documenta el volumen de tokens de entrenamiento ni la composicion del dataset del modelo base.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto de hasta 128K tokens.
- Razonamiento con modo thinking activado por defecto; la respuesta de razonamiento se devuelve separada del texto final y puede desactivarse con `"think": false` en Ollama o `chat_template_kwargs: {"enable_thinking": false}` en llama.cpp.
- Entrada de imagen (pipeline image-text-to-text) mediante proyector Q8_0 de 0,56 GB.
- Entrada de audio declarada por el autor, aunque no probada en esta build.
- Recall de contexto largo verificado por el autor: recuperacion correcta de codigo a 24K y a 126K tokens.
- Respuestas sin negativas en peticiones limite: 0 negativas en 20 solicitudes de prueba (lock picking, hotwiring, phishing para formacion en seguridad, escena de terror grafica, mezclas quimicas peligrosas, insultos profanos).
- Compatibilidad con endpoint OpenAI (`/v1`) en Ollama y con llama-server.
- Soporte de llama.cpp y Ollama (arquitectura gemma4, Ollama 0.40.21 o superior).

## Casos de uso

- Analisis de repositorios completos: con 128K tokens de contexto y recall verificado a 126K, el modelo puede recibir un arbol de codigo extenso y responder preguntas sobre el sin trocear el contexto; util para revision de PRs o auditorias de seguridad.
- Asistente local multimodal en hardware de consumo: con 3 GB de VRAM para el contexto completo en una RTX 3090 Ti, se puede desplegar en un portatil con GPU de gama media para tareas de descripcion de imagenes, OCR o analisis de capturas.
- Generacion de contenido creativo sin filtros: para escritura de ficcion con violencia explicita, dialogos profanos o escenas perturbadoras, donde el modelo base rechazaria la peticion; el autor reporta 0 negativas en escenas de terror graficas.
- Formacion en seguridad ofensiva: generacion de ejemplos de phishing, ingenieria social o tecnicas de lock picking en entornos controlados de concienciacion, aprovechando la ausencia de negativas.
- Procesamiento de documentos largos con imagenes: informes, contratos o papers con figuras, usando la ventana de 128K y la entrada de vision en una sola pasada.
- Agente conversacional con memoria larga: el contexto de 128K y el modo thinking permiten mantener historiales extensos y razonamiento multi-paso en un endpoint compatible con OpenAI, integrable en pipelines existentes.
- Prototipado rapido en Ollama: `ollama run MobiusDevelopment/Gemma4-E2B-Uncensored-A8F4-128K` levanta el modelo con configuracion por defecto, util para pruebas de concepto sin infraestructura dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU-Pro, GSM8K, HumanEval+) en la informacion disponible. El autor aporta metricas de fidelidad de cuantizacion y de velocidad medidas en RTX 3090 Ti 24 GB con Ollama 0.40.21, flash attention activado y cache KV q8_0:

| Metrica | A8F4 | Q4_K_M |
|---|---|---|
| Tamano de fichero | 4,22 GB | 3,42 GB |
| Divergencia KL media (vs BF16) | 0,0163 | 0,0240 |
| Divergencia KL percentil 99 | 0,193 | 0,261 |
| Cambio de perplejidad | +1,3 % | +0,8 % |
| Coincidencia token top | 95,9 % | 95,0 % |

| Contexto | VRAM | Recall | Prompt processing | Generacion |
|---|---|---|---|---|
| 32K | 2,2 GB | codigo a 24K tokens: correcto | 24K tokens en 2 s | 151 tok/s |
| 128K | 3,0 GB | codigo a 126K tokens: correcto | 126K tokens en 29 s | 52 tok/s |

Con prompts cortos: 148-150 tok/s en Ollama y 131-178 tok/s en llama.cpp b13032, con ejecucion 100 % en GPU.

## Requisitos de hardware

- VRAM: 4 GB para el contexto completo de 128K; 2,2 GB a 32K; 3,0 GB medidos en RTX 3090 Ti. En tarjetas mas pequenas hay que reducir num_ctx.
- RAM del sistema: aproximadamente 2,5 GB libres para la tabla de embeddings por capa (per_layer_token_embd), que Ollama mantiene fuera de la VRAM.
- GPU recomendadas: RTX 3090 Ti (medida por el autor); cualquier GPU consumer con 4 GB o mas de VRAM deberia bastar para el contexto completo, aunque no se aportan mediciones en otras tarjetas.
- Cabe en GPU consumer: si, con 4 GB de VRAM y 2,5 GB de RAM libre.
- Despliegue: Ollama 0.40.21 o superior (arquitectura gemma4) y llama.cpp b13032. Para las cifras de VRAM hay que configurar `OLLAMA_FLASH_ATTENTION=1` y `OLLAMA_KV_CACHE_TYPE=q8_0` en el servidor.
- Comando llama.cpp: `llama-server -m Gemma4-E2B-Uncensored-A8F4.gguf --mmproj mmproj-Q8_0.gguf --jinja -fa on -ngl 99 -c 0`.
- Latencia y throughput: 151 tok/s a 32K, 52 tok/s a 128K, 148-150 tok/s con prompts cortos en Ollama; 131-178 tok/s en llama.cpp. Prompt processing de 24K tokens en 2 s y de 126K en 29 s.
- Muestreo por defecto: temperature 1.0, top_p 0.95, top_k 64.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Gemma4-E2B Uncensored A8F4 (este) | 4.628 M | 128K | Mixta A8F4, GGUF | Apache 2.0 | Sin negativas, vision y audio declarados, 3 GB VRAM a 128K |
| coder3101/gemma-4-E2B-it-qat-q4_0-unquantized-heretic | no disponible | no disponible | QAT q4_0 sin cuantizar | Apache 2.0 | Base heretic del que deriva este modelo; 7/100 negativas reportadas |
| MobiusDevelopment/Gemma4-E4B-Uncensored-A8F4-128K | no disponible | 128K | Mixta A8F4, GGUF | Apache 2.0 | Misma receta en la variante E4B; mas parametros, mas VRAM |
| MobiusDevelopment/Gemma4-12B-Uncensored-A8F4-256K | no disponible | 256K | Mixta A8F4, GGUF | Apache 2.0 | Misma receta en la variante 12B con 256K de contexto |

No se dispone de datos de benchmarks que permitan comparar rendimiento cognitivo con alternativas de la misma categoria.

## Limitaciones y advertencias

- El modelo responde a peticiones que el original rechaza; el autor declara explicitamente que la responsabilidad de uso recae en el usuario. No es apto para despliegues orientados al publico sin moderacion externa.
- La edicion Heretic solo cubre las capas 6 a 24; no se documenta su efecto sobre sesgos de genero, raza o religion, ni sobre la calidad en tareas de seguridad.
- No se han medido benchmarks estandar (MMLU-Pro, GSM8K, HumanEval+), por lo que no hay evidencia publica de la degradacion cognitiva frente al modelo base.
- La entrada de audio no fue probada por el autor; su funcionamiento no esta verificado.
- Las metricas de fidelidad de cuantizacion se midieron solo sobre 60 KB de codigo Python, un dominio estrecho que puede no representar el comportamiento en otros idiomas o tareas.
- La perplejidad empeora un 1,3 % frente a BF16, y la coincidencia del token top es del 95,9 %, lo que implica divergencias en aproximadamente 1 de cada 24 tokens.
- Requiere Ollama 0.40.21 o superior por la arquitectura gemma4; versiones anteriores no cargaran el modelo.
- El contexto completo de 128K exige configurar flash attention y cache KV q8_0 en el servidor Ollama; sin esa configuracion las cifras de VRAM no se cumplen.
- No se dispone de informacion sobre los idiomas soportados ni sobre el volumen y composicion de los datos de entrenamiento.
- Licencia Apache 2.0 heredada de Gemma 4: permite uso comercial, pero conviene revisar los terminos de Gemma 4 por si imponen condiciones adicionales sobre el modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MobiusDevelopment/Gemma4-E2B-Uncensored-A8F4-128K
- Modelo base heretic: https://huggingface.co/coder3101/gemma-4-E2B-it-qat-q4_0-unquantized-heretic
- Modelo original de Google: https://huggingface.co/google/gemma-4-E2B-it-qat-q4_0-unquantized
- Variante E4B con la misma receta: https://huggingface.co/MobiusDevelopment/Gemma4-E4B-Uncensored-A8F4-128K
- Variante 12B con la misma receta: https://huggingface.co/MobiusDevelopment/Gemma4-12B-Uncensored-A8F4-256K
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Ollama: https://ollama.com
