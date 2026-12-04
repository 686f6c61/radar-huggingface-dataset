# hstolte/LFM3-Omni-2B-HTR-SO4

## Resumen

LFM3-Omni-2B-HTR-SO4 es una versión cuantizada a 3 bits por peso del modelo multimodal LiquidAI/LFM3-Omni-2B, publicada por el usuario hstolte. Se trata de un checkpoint derivado que conserva las capacidades any-to-any del modelo original (texto, imagen, vídeo y audio de entrada; texto y voz de salida) pero empaquetado en un formato propietario denominado HTR-XDNA-SO4, diseñado específicamente para ejecutar inferencia sin GPU sobre las NPU XDNA2 de los procesadores AMD Strix Halo.

El interés de esta ficha no está en el modelo base en sí, sino en la propuesta de despliegue: un checkpoint de unos 2,15 GB que incluye el backbone del LLM cuantizado, las torres multimodales extraídas (visión, audio, proyectores y decodificador de profundidad) y un vocoder LiquidCodec a 24 kHz. El autor reporta métricas medidas en hardware Strix Halo con modo de energía por defecto, incluyendo 7.037 tok/s en prefill y 71,5 tok/s en decodificación, lo que lo sitúa como una alternativa de bajo consumo para despliegue local en equipos con NPU.

Es relevante porque demuestra una ruta de cuantización agresiva (3.000 bits por peso) aplicada a un modelo omni, con decodificación especulativa sin pérdida y caché KV INT8, todo orientado a servidores OpenAI-compatibles que corren sin GPU dedicada. La contrapartida es que depende de un runtime y un cuantizador externos, con una licencia heredada del modelo base que conviene revisar antes de usarlo en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LFM3 Omni (transformer multimodal any-to-any, base LiquidAI/LFM3-Omni-2B) |
| Parametros totales | 2B (modelo base); checkpoint cuantizado a 3.000 bits por peso |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | HTR-XDNA-SO4-3.00 (3.000 BPW, L=11, LUT vldb.4x32 de 16 KiB); caché KV INT8 paginada |
| Idiomas soportados | no disponible |
| Licencia | LFM Open License v1.0 (lfm1.0) |
| Formato de pesos | weights_so4.bin (backbone LLM), omni_mm.safetensors (torres multimodales), audio_tokenizer/ (vocoder LiquidCodec 24 kHz) |

## Arquitectura y entrenamiento

El modelo base es LFM3-Omni-2B de LiquidAI, un modelo multimodal any-to-any que combina un backbone de lenguaje con torres especializadas para visión, audio y vídeo, más un decodificador de profundidad y un vocoder para síntesis de voz. Esta versión concreta no reentrena el modelo: aplica una receta de cuantización post-entrenamiento denominada HTR v0.3.0, que incluye GPTAQ con beta=0,5, rotaciones RHT-128 en ambos lados, Block-LDLQ de 16 columnas, CurveTQ y un mecanismo de empalme QTIP tail-biting. El resultado es un checkpoint de 3.000 bits por peso con una tabla de búsqueda de 16 KiB y una losa unificada de decodificación y prefill.

La innovación principal es el formato SO4 orientado a las NPU XDNA2 de AMD Strix Halo, que permite ejecutar el modelo sin GPU. El autor reporta decodificación especulativa sin pérdida (M=8) que alcanza 154,6 tok/s, batching continuo con 269,5 tok/s agregados con B=8, y una caché KV INT8 paginada que reduce el uso de RAM un 1,91x con un delta de perplejidad de -0,0011 frente a BF16 (coseno 0,999632). No se detallan en la información disponible los datos de entrenamiento del modelo base ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento multimodal a partir de entradas de texto, imagen, vídeo (con pista de audio) y audio a 16 kHz.
- Salida de voz en WAV a 24 kHz mediante el vocoder LiquidCodec incluido.
- Soporte de tool calling y function calling, según la model card.
- Procesamiento any-to-any: el pipeline declarado es any-to-any, con modalidades de salida texto y audio.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo de razonamiento extendido (thinking): no disponible en la información proporcionada.
- Integración con servidor compatible con la API de OpenAI mediante el runtime htr-xdna-server.

## Casos de uso

- Asistente de voz local sin GPU: el checkpoint incluye entrada de audio a 16 kHz y salida de voz a 24 kHz, por lo que puede desplegarse en un equipo Strix Halo para conversaciones habladas sin tarjeta gráfica dedicada, usando el servidor OpenAI-compatible del runtime.
- Transcripción y descripción de vídeo con audio: al aceptar vídeo con pista sonora, resulta adecuado para generar descripciones o resúmenes de clips en pipelines de accesibilidad o archivística, siempre que el contexto lo permita.
- Automatización de atención al cliente en modo voz: con tool calling y salida de audio, puede integrarse en centralitas para gestionar consultas multi-turno con respuestas habladas, aunque la longitud de contexto no está documentada y debe validarse.
- Procesamiento de documentos con imagen: la torre de visión permite extraer información de capturas o fotografías en flujos de digitalización, con la ventaja de ejecutarse en hardware de bajo consumo.
- Prototipado de agentes multimodales en el borde: el formato de 3 bits y el tamaño de 2,15 GB permiten experimentar con agentes que razonan sobre imagen y audio en portátiles o mini-PC con NPU AMD.
- Servidor de inferencia de bajo coste energético: con 269,5 tok/s agregados en batching continuo B=8, puede servir cargas moderadas de texto y voz en entornos donde no se dispone de GPU, como laboratorios o despliegues educativos.
- Investigación en cuantización extrema: sirve como referencia reproducible para estudiar el impacto de 3.000 BPW en modelos omni, comparando con los checkpoints hermanos LFM3-1.7B-HTR-SO4 y d1-Omni-2B-HTR-SO4.

## Benchmarks y rendimiento

Los datos disponibles son métricas de rendimiento medidas en AMD Strix Halo con modo de energía por defecto y sin GPU, no benchmarks de calidad de tarea (MMLU, HumanEval, GSM8K no están publicados en la información disponible).

| Metrica | Valor |
|---|---|
| Formato | HTR-XDNA-SO4-3.00 (L=11, LUT 16 KiB vldb.4x32, 3.000 BPW) |
| Receta de cuantizacion | HTR v0.3.0 (GPTAQ beta=0.5, RHT-128, Block-LDLQ 16 col, CurveTQ, QTIP) |
| Tamano total del checkpoint | ~2,15 GB (1,13 GB LLM SO4 + ~876 MB omni_mm + 141 MB audio_tokenizer) |
| Prefill (M=1024) | 7.037 tok/s |
| Decodificacion (M=1) | 71,5 tok/s |
| Decodificacion especulativa sin perdida (M=8) | 154,6 tok/s |
| Batching continuo (B=8) | 269,5 tok/s agregados |
| Cache KV INT8 paginada | 1,91x menos RAM (188,7 KiB/bloque), delta PPL -0,0011 vs BF16 KV (cos 0,999632) |

No se han publicado resultados de benchmarks de calidad en la información disponible.

## Requisitos de hardware

- VRAM estimada: no aplica en el escenario objetivo (inferencia en NPU); el checkpoint completo ocupa ~2,15 GB en disco y la caché KV INT8 paginada usa 188,7 KiB por bloque.
- GPU recomendadas: el formato está pensado para NPU AMD XDNA2 (Strix Halo); no se documenta soporte para A100, H100 ni RTX 4090 en esta versión.
- ¿Cabe en GPU de consumo? El tamaño lo permitiría en términos de memoria, pero el formato SO4 requiere el runtime específico y no se indica compatibilidad con GPUs convencionales.
- Opciones de despliegue: htr-xdna-server (servidor compatible con la API de OpenAI) con el comando `python3 openai_server.py --model LFM3-Omni-2B --kv-dtype int8 --port 8098`; requiere compilar libxdna_hal.so.
- Latencia y throughput: 71,5 tok/s en decodificación simple, 154,6 tok/s con decodificación especulativa M=8, 7.037 tok/s en prefill M=1024 y 269,5 tok/s agregados con B=8.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM3-Omni-2B-HTR-SO4 (este) | 2B | no disponible | SO4 3.000 BPW para NPU XDNA2 | LFM Open License v1.0 | Hugging Face (hstolte) |
| LiquidAI/LFM3-Omni-2B (base) | 2B | no disponible | safetensors BF16 | LFM Open License v1.0 | Hugging Face (LiquidAI) |
| hstolte/LFM3-1.7B-HTR-SO4 | 1,7B | no disponible | SO4 para NPU XDNA2 | LFM Open License v1.0 | Hugging Face (hstolte) |
| hstolte/d1-Omni-2B-HTR-SO4 | 2B | no disponible | SO4 para NPU XDNA2 | LFM Open License v1.0 | Hugging Face (hstolte) |

No se dispone de datos de benchmarks comparativos de calidad entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Dependencia de hardware específico: el checkpoint está empaquetado para NPU AMD XDNA2 (Strix Halo) y requiere el runtime htr-xdna-server y la librería libxdna_hal.so; no es portable a GPUs convencionales sin conversión.
- Cuantización agresiva: 3.000 bits por peso puede degradar tareas sensibles (razonamiento fino, matemáticas, código) aunque el autor reporte pérdida mínima en perplejidad; conviene validar en el caso de uso concreto.
- Licencia LFM Open License v1.0: es una licencia "other" con posibles restricciones para uso comercial; debe revisarse el archivo LICENSE antes de desplegar en producción.
- Idiomas y contexto no documentados: la model card no especifica la lista de idiomas soportados ni la longitud de contexto, lo que limita la planificación de aplicaciones multi-turno largas.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad o tasas de alucinación en la información disponible.
- Sesgos: no se documentan análisis de sesgo del modelo base ni de esta versión cuantizada.
- Madurez: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado en diciembre de 2026; es un artefacto reciente y poco validado por la comunidad.
- El contenido de la model card es material de referencia del autor y no debe interpretarse como instrucciones de uso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hstolte/LFM3-Omni-2B-HTR-SO4
- Modelo base: https://huggingface.co/LiquidAI/LFM3-Omni-2B
- Runtime y servidor OpenAI: https://github.com/HawgAuto/htr-xdna-server
- Cuantizador y especificación del códec: https://github.com/HawgAuto/HTR
- Documentación del formato XDNA SO4: https://github.com/HawgAuto/HTR/blob/main/docs/XDNA_SO4.md
- Checkpoint hermano LFM3-1.7B-HTR-SO4: https://huggingface.co/hstolte/LFM3-1.7B-HTR-SO4
- Checkpoint hermano d1-Omni-2B-HTR-SO4: https://huggingface.co/hstolte/d1-Omni-2B-HTR-SO4
