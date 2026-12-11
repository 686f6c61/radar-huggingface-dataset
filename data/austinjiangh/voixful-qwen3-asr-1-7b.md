# AustinJiangH/voixful-qwen3-asr-1.7b

## Resumen

Voixful-qwen3-asr-1.7b es una conversión del modelo de reconocimiento automático del habla Qwen/Qwen3-ASR-1.7B al formato Apple Core AI (`.aimodel`), empaquetada para el motor Voixful y la aplicación de dictado PrivoVoice. El modelo base es un LLM aumentado con audio de 1.700 millones de parámetros que combina un codificador de audio con un decodificador Qwen3, y que upstream cubre 52 idiomas y dialectos bajo licencia Apache-2.0. Esta conversión concreta mantiene los pesos en int8 y está optimizada para inferencia on-device en hardware Apple Silicon, sin depender de la nube.

La relevancia de esta ficha es acotada: no se trata de un modelo nuevo ni de un fine-tuning, sino de un artefacto de despliegue (graph v4) que sustituye a la build int8 anterior (graph v3) del mismo repositorio. Su interés técnico está en el trabajo de cuantización y de fusión de kernels (RMSNorm y RoPE dentro del kernel de atención Metal, `lm_head` en dos etapas int4/int8) y en las cifras de paridad frente a las builds MLX de 4, 6 y 8 bits, que el autor documenta con detalle inusual.

El modelo resuelve el problema de ejecutar ASR multilingüe de calidad en local dentro del ecosistema Apple, con 2.2 GB de memoria pico y una latencia en torno a 280 ms para clips de 10 segundos. Requiere Voixful 0.7.0 o superior y está pensado para transcripción y dictado en dispositivo, no para servir peticiones concurrentes en un clúster.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LLM aumentado con audio: codificador de audio (fp16 exacto en GPU) + decodificador Qwen3, compilado como programa Apple Core AI con funciones `encode_<W>`, `prefill_q3_<W>` y `decode_q3` |
| Parametros totales | 1.700 millones (modelo base Qwen3-ASR-1.7B; el artefacto no reporta desglose por componente) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible como ventana de tokens; ventanas de audio de 12, 16, 20, 24, 27 y 30 segundos (W = 1200, 1600, 2000, 2400, 2700, 3000 en mel), decodificación greedy de hasta 400 tokens |
| Tipos de cuantizacion | int8 con una escala por cada 32 canales de entrada; `lm_head` int8 leída como dos mitades int4; codificador de audio en fp16 exacto |
| Idiomas soportados | en, zh, de, fr, es, it, pt, ru, ja, ko, ar, nl, tr, pl, id, vi, th, hi (18 en esta build); upstream declara 52 idiomas y dialectos |
| Licencia | apache-2.0 |
| Formato de pesos | Apple Core AI (`.aimodel`): `main.mlirb`, `main.hash`, `metadata.json`, `qwen3_asr.json`, `tokens.json`; no se distribuyen safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base Qwen3-ASR-1.7B es un LLM de la familia Qwen3 aumentado con un codificador de audio: las muestras a 16 kHz se convierten en ventanas mel de 12 a 30 segundos, el codificador produce embeddings de audio y el decodificador Qwen3 genera texto de forma autorregresiva con decodificación greedy. Esta conversión no reentrena pesos: transforma el grafo para Core AI y fija los pesos en int8. Los detalles de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO) no están disponibles en la información proporcionada.

La innovación técnica de esta build es de ingeniería de inferencia. El autor fusiona q/k RMSNorm y RoPE dentro del kernel de atención Metal (un kernel por capa) y sustituye operaciones separadas por un argmax exacto en dos etapas para `lm_head`: la cabeza int8 se lee como dos mitades int4, la mitad alta más una cota por fila selecciona 256 candidatos, se calculan sus logits int8 exactos y la mitad baja solo se lee si la cota no certifica el ganador, de modo que el token elegido es siempre el argmax int8. El decode greedy completo se ejecuta como una única función de bucle en el grafo (bucle externo sobre bloques de 16 pasos, bucle interno que arrastra un bloque K/V de 16 filas), con un prefill de prompt ajustado por ventana. Se probó una escala int8 más gruesa (una por 64 canales, como en el 0.6B) y se descartó porque bajaba la paridad a 41 de 49 clips.

## Capacidades

- Reconocimiento automático del habla multilingüe en 18 idiomas en esta build (inglés, chino, alemán, francés, español, italiano, portugués, ruso, japonés, coreano, árabe, neerlandés, turco, polaco, indonesio, vietnamita, tailandés e hindi).
- Transcripción con detección automática de idioma en el modelo base (la comparación de precisión se hizo con `language auto`).
- Procesamiento de clips de hasta 30 segundos por ventana, con ventanas de 12, 16, 20, 24, 27 y 30 segundos seleccionables.
- Decodificación greedy de hasta 400 tokens por pasada.
- Inferencia on-device en Apple Silicon mediante Core AI, sin llamadas a servicios externos.
- Integración con el motor Voixful (CLI `voixful transcribe`) y con la aplicación de dictado PrivoVoice.
- No soporta tool calling, function calling, agentes, visión, audio de salida ni modo de razonamiento extendido: es un modelo ASR.
- Capacidades multilingües limitadas a los 18 idiomas listados en esta build, aunque el modelo base declara 52.

## Casos de uso

- Dictado en local para aplicaciones de escritorio macOS: PrivoVoice usa este artefacto para transcribir voz a texto sin enviar audio a la nube, con 2.2 GB de memoria pico y arranque en frío de 8 segundos (1 segundo con especialización cacheada).
- Transcripción de notas de voz y reuniones cortas: las ventanas de 12 a 30 segundos y la latencia de 280 ms para 10 segundos de audio permiten transcribir fragmentos en tiempo casi real en un M5 Pro.
- Subtitulado y postproducción de clips breves: la paridad de texto con el modelo upstream en 45 de 49 clips reduce la corrección manual en material inglés, francés, griego y polaco, que son precisamente los casos donde esta build difiere.
- Procesamiento por lotes de corpus multilingües en estaciones de trabajo Apple: al ejecutarse sobre Core AI y mantener el modelo cargado, se pueden encadenar transcripciones sin coste de red ni de API.
- Investigación en ASR on-device: sirve como referencia reproducible de cuantización int8 con kernels fusionados en Metal, comparada contra builds MLX de 4, 6 y 8 bits en el propio repositorio.
- Aplicaciones de privacidad y cumplimiento: al no salir el audio del dispositivo, encaja en escenarios donde el envío a servicios cloud no es viable por normativa.
- Transcripción en 18 idiomas para soporte y documentación interna: útil cuando se necesita una única herramienta local que cubra inglés, lenguas europeas y asiáticas principales sin cambiar de modelo.

## Benchmarks y rendimiento

Latencia en Apple M5 Pro (64 GB), macOS 27, GPU vía Core AI, mediana de 10 ejecuciones en caliente tras 2 descartadas, de muestras a 16 kHz a texto. Clips FLEURS `en_us` filas 110 (10,0 s) y 300 (25,7 s).

| Clip | Esta build (int8) | MLX 4-bit | MLX 6-bit | MLX 8-bit |
|---|---|---|---|---|
| 10,0 s | 280,0–284,4 ms | 217,0–226,7 ms | 273,4–284,4 ms | 316,5–332,5 ms |
| 25,7 s | 497,2–497,7 ms | 392,6–408,6 ms | 489,2–521,3 ms | 565,3–585,6 ms |

Paridad de texto idéntico a `Qwen3ASRModel.transcribe` (fp32, CPU, idioma automático) sobre 49 clips de prueba (22 FLEURS en inglés, un fixture en inglés y 26 FLEURS en 13 idiomas):

| Build | Clips idénticos a upstream |
|---|---|
| Esta build (int8, graph v4) | 45 / 49 |
| Build anterior (int8, graph v3) | 44 / 49 |
| MLX 4-bit | 18 / 49 |
| MLX 6-bit | 33 / 49 |
| MLX 8-bit | 33 / 49 |

Mejora frente a la build anterior: aproximadamente 1,06× en el clip de 10,0 s (296,6–302,3 ms → 280,0–284,4 ms) y 1,07× en el de 25,7 s (521,0–538,8 ms → 497,2–497,7 ms). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, WER agregado) en la información disponible.

## Requisitos de hardware

- VRAM o memoria unificada: 2,2 GB de pico, idéntico a la build anterior; descarga de 2.438 MB frente a 2.399 MB de la versión previa.
- Hardware medido: Apple M5 Pro con 64 GB y macOS 27, GPU a través de Core AI. No hay datos para otros chips Apple.
- No es compatible con GPU NVIDIA ni con CUDA: el artefacto es un programa Core AI (`.aimodel`) y no se distribuyen pesos en safetensors ni GGUF.
- Cabe en equipos Apple Silicon de gama consumer con memoria unificada suficiente; el autor no especifica el mínimo, pero 2,2 GB de pico lo sitúan por debajo de los 8 GB habituales.
- Despliegue: motor Voixful 0.7.0 o superior (`voixful transcribe clip.wav --model ...`), previa descarga con `hf download AustinJiangH/voixful-qwen3-asr-1.7b --local-dir qwen3-asr-1.7b-v2.aimodel`. No hay soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia: 280,0–284,4 ms para 10,0 s de audio y 497,2–497,7 ms para 25,7 s; arranque en frío de 8,0 s y 1,0 s con especialización cacheada.
- Nota del autor: durante la medición otras aplicaciones ocupaban la GPU al 80–98 % de utilización, por lo que las cifras absolutas son altas en ambos lados; las ejecuciones de Voixful y mlx-audio se alternaron bajo la misma carga.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Paridad con upstream | Licencia | Formato y disponibilidad |
|---|---|---|---|---|---|
| voixful-qwen3-asr-1.7b (esta build) | 1,7 B | ventanas de audio de 12–30 s, decode hasta 400 tokens | 45 / 49 clips | Apache-2.0 | Core AI `.aimodel`, solo Apple Silicon, Voixful ≥ 0.7.0 |
| mlx-community/Qwen3-ASR-1.7B (8-bit) | 1,7 B | mismo modelo base | 33 / 49 clips | Apache-2.0 | MLX, ecosistema mlx-audio |
| mlx-community/Qwen3-ASR-1.7B (6-bit) | 1,7 B | mismo modelo base | 33 / 49 clips | Apache-2.0 | MLX, ecosistema mlx-audio |
| mlx-community/Qwen3-ASR-1.7B-4bit | 1,7 B | mismo modelo base | 18 / 49 clips | Apache-2.0 | MLX, ecosistema mlx-audio |

Frente a las builds MLX, esta versión prioriza fidelidad de texto sobre velocidad: es un 22–31 % más lenta que la de 4 bits, está a la par de la de 6 bits y es un 10–16 % más rápida que la de 8 bits. Una build int4 de esta misma familia de grafos resultó más rápida (202–204 ms y 354–358 ms) pero solo coincidió con upstream en 26 de 49 clips, por lo que el autor no la publica.

## Limitaciones y advertencias

- Solo funciona en el ecosistema Apple Core AI con Voixful 0.7.0 o superior; no es portable a CUDA, ROCm ni a otros runtimes sin reconversión.
- Cubre 18 idiomas en esta build frente a los 52 del modelo base; el resto de idiomas y dialectos no está disponible en el artefacto.
- Diferencias de transcripción documentadas frente a upstream: clip inglés `en_us-1929` ("6–6" escrito como "6-6"), griego `el_gr-1716`, francés `fr_fr-1765` (escribe "Asunción" donde upstream escribe "Azuñión") y polaco `pl_pl-1735`.
- La cuantización int8 con escala por 32 canales es un compromiso: una escala más gruesa (por 64 canales) bajaba la paridad a 41 de 49, de modo que reducir el tamaño de pesos adicionalmente degrada la fidelidad.
- Las cifras de latencia se midieron con la GPU ocupada al 80–98 % por otras aplicaciones; en condiciones limpias serían previsiblemente mejores, pero no hay datos publicados de ese escenario.
- No hay información sobre sesgos, tasas de alucinación en ASR, robustez ante ruido, acentos o audio de baja calidad; el conjunto de evaluación son 49 clips FLEURS más un fixture, una muestra pequeña.
- No hay datos de rendimiento en chips Apple distintos del M5 Pro ni en modelos de iPhone o iPad, pese a la orientación on-device del proyecto.
- Licencia Apache-2.0 permite uso comercial, pero la aplicación PrivoVoice y el motor Voixful son proyectos separados cuyo licenciamiento no se detalla en la información disponible.
- El repositorio tiene 8 descargas y 0 likes en el momento de la consulta: es un artefacto reciente y poco validado por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AustinJiangH/voixful-qwen3-asr-1.7b
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-1.7B
- Motor Voixful: https://github.com/AustinJiangH/voixful
- Aplicación PrivoVoice: https://github.com/AustinJiangH/PrivoVoice
- Build MLX 8 bits: https://huggingface.co/mlx-community/Qwen3-ASR-1.7B
- Build MLX 4 bits: https://huggingface.co/mlx-community/Qwen3-ASR-1.7B-4bit
- Dataset FLEURS (CC-BY-4.0): https://huggingface.co/datasets/google/fleurs
