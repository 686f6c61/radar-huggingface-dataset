# kakaocorp/kanana-2-audio-encoder-mediumplus

## Resumen

kanana-2-audio-encoder-mediumplus es un codificador de audio (audio encoder) desarrollado por Kakao Corp dentro de su serie Kanana-2, orientada a modelos de audio-lenguaje. Con 598,7 millones de parametros, su funcion no es generar texto ni audio, sino convertir audio mono a 16 kHz en una secuencia de caracteristicas de 960 dimensiones que alimentan tareas posteriores de comprension y reconocimiento del habla. Es, por tanto, un componente de extraccion de caracteristicas (feature extraction) pensado para integrarse en pipelines de ASR y de modelos audio-lenguaje.

El modelo combina un frontend convolucional acustico con el LLM Kanana-2-0.9B de Kakao como base arquitectonica, aunque ese LLM subyacente no esta publicado. Su rasgo diferencial es el soporte unificado de inferencia en streaming y no streaming mediante atencion block-causal, con tamano de bloque configurable que controla el contexto bidireccional dentro de cada bloque. Ademas, alterna capas de Sliding Window Attention (SWA) con capas de atencion completa.

Es relevante ahora porque la comparativa publicada por el autor situa al modelo, con solo 0,6B de parametros de encoder, a la altura o por delante de encoders mayores en reconocimiento de habla en ingles y coreano, con un rendimiento especialmente fuerte en coreano (CER de 6,11 % a 30 s frente a 11,77 % de Whisper-large-v3). Su licencia es la kanana-open-license, de tipo "other", lo que obliga a revisar terminos antes de un uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con frontend convolucional acustico, atencion block-causal, combinacion de Sliding Window Attention y capas de atencion completa; base en el LLM Kanana-2-0.9B |
| Parametros totales | 598.708.288 (598,7 M) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible como ventana de tokens; acepta clips de audio de 80 ms a 5 minutos; el contexto bidireccional se controla por bloque via attention_chunk_size |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible de forma oficial; el autor destaca capacidades fuertes en coreano y publica evaluaciones en ingles y coreano |
| Licencia | kanana-open-license (license: other) |
| Formato de pesos | safetensors (repo de 1,2 GB), con custom_code y carga via transformers |

## Arquitectura y entrenamiento

La arquitectura parte de un frontend convolucional acustico que procesa audio mono a 16 kHz y lo proyecta a una secuencia de caracteristicas de 960 dimensiones. Sobre esa representacion opera un cuerpo transformer construido a partir del LLM Kanana-2-0.9B de Kakao, que no esta publicado. La innovacion central es la atencion block-causal: permite un mismo modelo para inferencia en streaming y no streaming, con un parametro attention_chunk_size que fija el tamano de bloque y, por tanto, cuanto contexto bidireccional ve cada token dentro de su bloque. En la practica, el ejemplo de la model card usa 375 unidades para modo no streaming (bloques de 30 s) y 1 unidad para streaming (bloques de 80 ms).

El modelo intercala capas de Sliding Window Attention con capas de atencion completa, lo que reduce el coste computacional en secuencias largas manteniendo acceso a contexto global en determinadas capas. No se han publicado en la informacion disponible datos sobre volumen de tokens de entrenamiento, composicion del dataset, ni sobre si se aplicaron tecnicas de RLHF o DPO. Tampoco se detalla el proceso de alineacion entre el encoder acustico y el LLM base.

## Capacidades

- Extraccion de caracteristicas de audio: convierte audio mono a 16 kHz en secuencias de features de 960 dimensiones, listas para tareas posteriores.
- Reconocimiento del habla (ASR) como encoder: pensado para alimentar decodificadores o modelos audio-lenguaje en tareas de transcripcion.
- Rendimiento destacado en coreano: CER de 6,11 % a 30 s y 6,52 % a 80 ms en la comparativa del autor.
- Rendimiento competitivo en ingles: WER de 2,48 % a 30 s y 2,98 % a 80 ms.
- Streaming y no streaming con el mismo modelo: modo streaming con bloques de 80 ms y modo no streaming con bloques de 30 s, configurable via attention_chunk_size.
- Procesamiento de clips de 80 ms a 5 minutos en el ejemplo de despliegue.
- No incluye generacion de texto ni de audio: es exclusivamente un modelo de extraccion de caracteristicas.
- Soporte de tool calling, agentes, vision o audio generation: no disponible (fuera del alcance del modelo).

## Casos de uso

- Transcripcion de audio en tiempo real: con attention_chunk_size=1 se obtienen features en bloques de 80 ms, adecuadas para subtitulado en directo o asistentes de voz con baja latencia.
- Reconocimiento de habla en coreano en produccion: el CER de 6,11 % a 30 s lo hace adecuado para servicios de transcripcion o dictado orientados al mercado coreano, donde supera ampliamente a Whisper-large-v3 (11,77 %).
- Pipeline de ASR por lotes: en modo no streaming con bloques de 30 s se procesan grabaciones completas de hasta 5 minutos por clip, util para transcripcion de reuniones o podcasts.
- Componente de un modelo audio-lenguaje: al emitir features de 960 dimensiones, se puede conectar a un LLM para tareas de comprension de audio, resumen de llamadas o QA sobre contenido hablado.
- Analitica de centros de contacto: extraccion de representaciones de llamadas para clasificacion, deteccion de intencion o control de calidad, aprovechando el contexto de 30 s por bloque.
- Investigacion en representaciones de audio: como extractor congelado para experimentos de speech understanding, comparacion de arquitecturas de atencion o evaluacion de estrategias de streaming.
- Sistemas de voz embebidos o con restricciones de memoria: con 598,7 M de parametros y pesos en bfloat16, el modelo es manejable en GPUs de gama media para inferencia de solo encoder.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (WER en ingles, CER en coreano; negrita = mejor de la fila):

| Tarea y chunk | Whisper-large-v3 (0,6B enc.) | Nemotron-3.5-ASR-Streaming-0.6B | Voxtral-Mini-4B-Realtime-2602 (0,9B enc.) | Kanana-2-audio-encoder-large (0,9B enc.) | kanana-2-audio-encoder-mediumplus (0,6B enc.) |
|---|---|---|---|---|---|
| Ingles, 80 ms (WER %) | – | 5,95 | 7,21 | **2,75** | 2,98 |
| Ingles, 1 s (WER %) | – | 4,90 | 3,25 | **2,49** | 2,64 |
| Ingles, 30 s (WER %) | 2,74 | – | – | **2,36** | 2,48 |
| Coreano, 80 ms (CER %) | – | 20,56 | 34,41 | **6,48** | 6,52 |
| Coreano, 1 s (CER %) | – | 15,29 | 19,37 | 6,29 | **6,27** |
| Coreano, 30 s (CER %) | 11,77 | – | – | 6,24 | **6,11** |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que el modelo no es generativo.

## Requisitos de hardware

- VRAM estimada para inferencia: en bfloat16, los 598,7 M de parametros ocupan aproximadamente 1,2 GB de pesos; con activaciones y buffers de audio, un presupuesto de 3-6 GB de VRAM es realista para clips de hasta 5 minutos (estimacion, no dato oficial).
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para bfloat16; A100, H100 o L40S para despliegues de alto throughput; RTX 4090 o A10 para servicio de baja/media concurrencia.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090, siempre que se ajuste el tamano de lote y la duracion de los clips.
- Opciones de despliegue: la via oficial es transformers (>=5.5,<6) con trust_remote_code=True, junto con librosa para la carga de audio; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, y al ser un encoder con custom_code su portabilidad a esos motores no esta garantizada.
- Latencia y throughput: no disponibles de forma oficial; el modo streaming con bloques de 80 ms esta disenado para baja latencia en tiempo real, pero no se publican cifras de RTF ni de tokens de audio por segundo.

## Comparativa con modelos similares

| Modelo | Parametros (encoder) | Contexto / chunk | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kanana-2-audio-encoder-mediumplus | 598,7 M | Bloques de 80 ms a 30 s; clips de 80 ms a 5 min | Coreano 30 s: 6,11 % CER; ingles 30 s: 2,48 % WER | kanana-open-license (other) | Pesos publicos en HF |
| kanana-2-audio-encoder-tiny | no disponible | no disponible | no disponible en la informacion | kanana-open-license | Pesos publicos en HF |
| Whisper-large-v3 | 0,6B (encoder) | Ventana fija de 30 s | Coreano 30 s: 11,77 % CER; ingles 30 s: 2,74 % WER | MIT (Whisper) | Pesos publicos |
| Nemotron-3.5-ASR-Streaming-0.6B | 0,6B (encoder) | Streaming, 80 ms y 1 s | Coreano 80 ms: 20,56 % CER; ingles 80 ms: 5,95 % WER | no disponible | no disponible en la informacion |
| Voxtral-Mini-4B-Realtime-2602 | 0,9B (encoder) | Realtime, 80 ms y 1 s | Coreano 80 ms: 34,41 % CER; ingles 80 ms: 7,21 % WER | no disponible | no disponible en la informacion |

## Limitaciones y advertencias

- No es un modelo generativo: no produce transcripciones ni texto por si mismo; requiere un decodificador o un LLM acoplado para tareas de ASR completas.
- El LLM base Kanana-2-0.9B no esta publicado, lo que limita la reproducibilidad y la auditoria de la arquitectura interna.
- La licencia kanana-open-license es de tipo "other": es imprescindible revisar el archivo LICENSE antes de cualquier uso comercial o redistribucion.
- No hay informacion oficial sobre sesgos, composicion del dataset de entrenamiento ni tasas de alucinacion o error fuera de los benchmarks publicados.
- El rendimiento esta fuertemente orientado al coreano; para otros idiomas no se publican evaluaciones, por lo que el comportamiento multilingue es incierto.
- El ejemplo oficial limita los clips a un rango de 80 ms a 5 minutos; no se documenta el comportamiento fuera de ese rango.
- Requiere transformers >=5.5,<6 y trust_remote_code=True, lo que implica ejecutar codigo personalizado del repositorio y anade superficie de riesgo en produccion.
- No se documentan integraciones con motores de servicio habituales (vLLM, TGI, llama.cpp), lo que puede complicar el despliegue escalado.
- Los datos de benchmarks proceden exclusivamente de la model card del autor; no se han verificado de forma independiente en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kakaocorp/kanana-2-audio-encoder-mediumplus
- Modelo tiny de la misma serie: https://huggingface.co/kakaocorp/kanana-2-audio-encoder-tiny
- Blog tecnico de Kakao sobre la serie: https://tech.kakao.com/posts/851
- Licencia: https://huggingface.co/kakaocorp/kanana-2-audio-encoder-mediumplus/blob/main/LICENSE
