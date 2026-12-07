# MobiusDevelopment/Gemma4-E4B-Uncensored-A8F4-128K

## Resumen

Gemma4-E4B-Uncensored-A8F4-128K es una cuantización mixta de precisión del modelo google/gemma-4-E4B-it, publicada por MobiusDevelopment. Parte de los pesos QAT (quantization-aware training) de Google, pasa por la edición "Heretic" de coder3101 —que elimina los rechazos del modelo original— y se cuantiza con una receta propia denominada A8F4: atención, embeddings de token y tabla de embeddings por capa en Q8_0, y FFN en una mezcla Q4_K_M. El resultado es un GGUF de 6,44 GB que ejecuta los 128K de contexto completos en GPU con menos de 5 GB de VRAM.

El modelo tiene 7.463.013.674 parámetros totales (según safetensors) y es multimodal: acepta imagen y texto como entrada (pipeline image-text-to-text) y, según la model card, también audio. Su interés práctico está en combinar contexto largo real (128K tokens con recuperación verificada a 126K), huella de memoria reducida y eliminación de rechazos, todo ello bajo licencia Apache 2.0.

La edición de "uncensoring" se limita a las capas 20 a 36 y, según el autor del modelo base, reduce los rechazos de 98/100 a 5/100 con una divergencia KL de 0,0065. La build de MobiusDevelopment reporta cero rechazos en 20 peticiones límite de su propia batería de pruebas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Gemma 4, arquitectura gemma4 en Ollama); atención + FFN + tabla de embeddings por capa; proyector de visión y audio |
| Parametros totales | 7.463.013.674 |
| Parametros activos | no disponible |
| Longitud de contexto | 131.072 tokens (128K); num_ctx por defecto 131072 |
| Tipos de cuantizacion | GGUF mixta A8F4: atención (q, k, v, output), embeddings de token y tabla de embeddings por capa en Q8_0; FFN e input projections en Q4_K_M (ffn_gate y ffn_up Q4_K; ffn_down mitad Q6_K, mitad Q4_K); proyector visión/audio Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (heredada de Gemma 4) |
| Formato de pesos | GGUF (incluye mmproj Q8_0 para visión/audio); origen en safetensors BF16 |

## Arquitectura y entrenamiento

El modelo es una cuantización del Gemma 4 E4B instructivo de Google en su variante QAT. La arquitectura es un transformer multimodal con atención, FFN y una tabla de embeddings por capa (per_layer_token_embd) que ocupa 2,8 GB del archivo y funciona como tabla de búsqueda: cada token lee solo unas pocas filas, por lo que Ollama la mantiene en RAM del sistema y no consume VRAM. El proyector multimodal (visión y audio) se cuantiza a Q8_0 y pesa 0,56 GB.

El entrenamiento original corresponde a Google (datos, tokens y composición del dataset no disponibles en la información proporcionada). Sobre esa base, coder3101 aplicó la edición Heretic limitada a las capas 20 a 36 para eliminar rechazos, y MobiusDevelopment convirtió desde safetensors BF16 y cuantizó con llama-quantize (llama.cpp b13032) sin imatrix, usando overrides `--tensor-type` para fijar la atención en Q8_0 y `--token-embedding-type q8_0`. La justificación de la receta A8F4 es que la atención opera sobre todos los tokens y acumula error de cuantización, mientras que la FFN concentra el cómputo y tolera bien 4 bits.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla de chat.
- Modo de razonamiento (thinking) activado por defecto; la respuesta de razonamiento se devuelve separada del texto final. Se desactiva con `"think": false` en Ollama o `chat_template_kwargs: {"enable_thinking": false}` en llama.cpp.
- Entrada de imagen (image-text-to-text) mediante proyector Q8_0.
- Entrada de audio según la model card (no probada por el autor de la build).
- Recuperación de contexto largo: código localizado correctamente a 126K tokens de contexto.
- Ausencia de rechazos en peticiones límite según la verificación del autor (20 peticiones de prueba, cero rechazos).
- Compatibilidad con endpoint OpenAI (`http://localhost:11434/v1`).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Asistente de código sobre repositorios completos: con 128K de contexto y recuperación verificada a 126K tokens, permite cargar varios archivos o un módulo entero y responder preguntas de arquitectura o refactorización sin trocear el código.
- Procesamiento de documentos largos en local: informes, contratos o expedientes que caben en la ventana de 128K se analizan en una sola pasada en una GPU de consumo, sin enviar datos a la nube.
- Atención al cliente automatizada: conversaciones multi-turno con historial extenso y despliegue en Ollama con endpoint compatible con OpenAI, lo que simplifica la integración con backends existentes.
- Análisis de imágenes con texto: el proyector de visión permite describir o extraer información de capturas, diagramas y fotos; adecuado para tareas donde la precisión fina de visión no sea crítica (el propio autor advierte de fallos en patrones visuales ambiguos).
- Generación de contenido creativo sin filtros: escenas de ficción explícita, diálogos con lenguaje soez o material de formación en seguridad (por ejemplo, redacción de un correo de phishing simulado) que el modelo original rechazaría.
- Inferencia en hardware modesto: con 6 GB de VRAM para el contexto completo y unos 3 GB de RAM de sistema, cabe en tarjetas de gama media y en estaciones de trabajo sin GPU dedicada de gran tamaño, habilitando prototipos y demos locales.
- Procesamiento por lotes de bajo coste: a 31 tok/s con 128K de contexto y 73 tok/s a 32K en una RTX 3090 Ti, es viable para pipelines de resumen o clasificación de documentos en serie.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU-Pro, GSM8K, HumanEval+) en la información disponible; el autor indica expresamente que no se han medido. Sí se publican métricas de fidelidad de la cuantización y de velocidad.

| Metrica (vs BF16, corpus Python) | A8F4 | Q4_K_M |
|---|---|---|
| Tamano de archivo | 6,44 GB | 5,30 GB |
| Divergencia KL media | 0,0138 | 0,0206 |
| Divergencia KL percentil 99 | 0,152 | 0,228 |
| Cambio de perplejidad | +1,4% | +1,8% |
| Mismo token top-1 | 96,1% | 95,3% |

| Contexto | VRAM | Recuperacion | Prompt processing | Generacion |
|---|---|---|---|---|
| 32K | 4,0 GB | codigo a 24K tokens: correcto | 24K tokens en 4 s | 73 tok/s |
| 128K | 4,4 GB | codigo a 126K tokens: correcto | 126K tokens en 50 s | 31 tok/s |

Medido en RTX 3090 Ti 24 GB con Ollama 0.40.21, flash attention activada y caché KV q8_0. Con prompts cortos: 68-95 tok/s en Ollama y 118-121 tok/s en llama.cpp b13032.

## Requisitos de hardware

- VRAM: 6 GB para el contexto completo de 128K; 4,0-4,4 GB medidos en las pruebas del autor con caché KV q8_0.
- RAM de sistema: unos 3 GB libres para la tabla de embeddings por capa (2,8 GB), que no consume VRAM.
- GPU probada: RTX 3090 Ti 24 GB. Por huella de memoria, cabe en tarjetas consumer de 8 GB o más con contexto completo; en tarjetas menores hay que reducir num_ctx.
- Despliegue: Ollama 0.40.21 o superior (arquitectura gemma4) y llama.cpp (probado con b13032). Para las cifras de VRAM hay que configurar `OLLAMA_FLASH_ATTENTION=1` y `OLLAMA_KV_CACHE_TYPE=q8_0` en el servidor.
- Comando llama.cpp: `llama-server -m Gemma4-E4B-Uncensored-A8F4.gguf --mmproj mmproj-Q8_0.gguf --jinja -fa on -ngl 99 -c 0`.
- Throughput: 31 tok/s a 128K de contexto y 73 tok/s a 32K; 118-121 tok/s con prompts cortos en llama.cpp.
- Muestreo por defecto: temperature 1.0, top_p 0.95, top_k 64.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion / tamano | Licencia | Notas |
|---|---|---|---|---|---|
| Gemma4-E4B-Uncensored-A8F4-128K | 7,46B | 128K | GGUF A8F4, 6,44 GB | Apache 2.0 | Sin rechazos, multimodal (visión/audio) |
| coder3101/gemma-4-E4B-it-qat-q4_0-unquantized-heretic | no disponible | no disponible | safetensors QAT | Apache 2.0 | Base directa; 5/100 rechazos, KL 0,0065 |
| google/gemma-4-E4B-it-qat-q4_0-unquantized | no disponible | no disponible | safetensors QAT | Apache 2.0 | Original de Google; 98/100 rechazos |

No se dispone de datos de benchmarks estándar para comparar rendimiento entre estas variantes; las únicas métricas publicadas son las de fidelidad de cuantización y velocidad recogidas arriba.

## Limitaciones y advertencias

- El modelo responde a peticiones que el original rechaza; la responsabilidad de uso recae en el usuario y el contenido generado puede ser dañino si no se filtra en producción.
- Visión limitada a este tamaño: el autor documenta un fallo real de clasificación (un patrón griego identificado como esvástica) que también aparece en el modelo BF16, por lo que es una limitación del modelo base y no de la cuantización.
- Entrada de audio no probada por el autor de la build.
- Benchmarks estándar (MMLU-Pro, GSM8K, HumanEval+) no medidos; no hay evidencia publicada de su rendimiento en razonamiento, matemáticas o código más allá de la prueba de recuperación de contexto.
- Idiomas soportados no documentados; no se puede asumir cobertura multilingüe sin verificación.
- La cuantización introduce una divergencia KL media de 0,0138 y un aumento de perplejidad del 1,4% frente a BF16; aceptable para uso conversacional, pero a considerar en tareas de alta precisión.
- Requiere Ollama 0.40.21 o superior; versiones anteriores no soportan la arquitectura gemma4.
- Con contexto completo se necesitan unos 6 GB de VRAM más 3 GB de RAM de sistema; en tarjetas con menos VRAM hay que bajar num_ctx.
- Sin descargas ni likes en el momento de la consulta (0/0), lo que implica ausencia de validación por parte de la comunidad.
- Licencia Apache 2.0 heredada: permite uso comercial, pero conviene revisar las condiciones de la licencia Gemma 4 de la que deriva.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MobiusDevelopment/Gemma4-E4B-Uncensored-A8F4-128K
- Modelo base (Heretic): https://huggingface.co/coder3101/gemma-4-E4B-it-qat-q4_0-unquantized-heretic
- Modelo original de Google: google/gemma-4-E4B-it-qat-q4_0-unquantized (referenciado en la model card; sin URL directa en la información disponible)
- Receta hermana 12B: MobiusDevelopment/Gemma4-12B-Uncensored-A8F4-256K (referenciada en la model card; sin URL directa en la información disponible)
- llama.cpp: repositorio del runtime usado para la conversión y cuantización (b13032)
- Ollama: runtime de despliegue recomendado (versión 0.40.21 o superior)
