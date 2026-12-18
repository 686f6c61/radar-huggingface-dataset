# ArifiLabs/Cohere-Transcribe-2.0-GGUF

## Resumen

Cohere-Transcribe-2.0-GGUF es una cuantizacion en formato GGUF del modelo de reconocimiento automatico del habla (ASR) CohereLabs/cohere-transcribe-2.0, un sistema de 2.147 millones de parametros desarrollado originalmente por Cohere Labs. El modelo realiza transcripcion de voz a texto en 14 idiomas y ha sido convertido y empaquetado por ArifiLabs para su uso con el runtime nativo en C++20 llama-voice.cpp, basado en ggml-vulkan, sin dependencias de Python.

El artefacto principal es un unico fichero Q5_0 de 1.40 GiB (1.43 GiB segun la model card) que, segun el autor, alcanza 57,7 veces tiempo real en transcripcion por lotes con Vulkan, genera marcas de tiempo por palabra con CTC disperso a 10 ms de resolucion y presenta un 3,4% de error en nombres propios personalizados. Su relevancia actual radica en ofrecer un ASR multilingue de calidad cercana a produccion que puede ejecutarse en local sobre hardware de consumo, sin GPU de datacenter ni pila Python.

La ficha se centra en la version GGUF distribuida por ArifiLabs; los datos de arquitectura y entrenamiento del modelo original no se detallan en la informacion disponible y se indican como no disponibles cuando corresponde.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo ASR basado en transformer (detalles internos no disponibles); formato GGUF para llama-voice.cpp |
| Parametros totales | 2.147.056.119 (~2,15 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q5_0 (unico fichero publicado en el repositorio) |
| Idiomas soportados | en, fr, de, it, es, pt, el, nl, pl, ar, vi, zh, ja, ko (14 idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (1.40 GiB en disco) |

## Arquitectura y entrenamiento

El modelo base es CohereLabs/cohere-transcribe-2.0, un sistema ASR de 2B parametros y 14 idiomas. La informacion disponible no detalla la arquitectura interna (tipo de encoder/decoder, atencion, capas) ni los datos de entrenamiento (numero de tokens, composicion del corpus, uso de RLHF o DPO). La model card del GGUF unicamente indica que la conversion fue realizada por ArifiLabs mediante el script tools/convert_cohere_asr_to_gguf.py y el modulo src/models/cohere_asr.cpp de llama-voice.cpp.

La innovacion tecnica destacable de esta distribucion es el runtime nativo en C++20 sobre ggml-vulkan, que elimina el runtime Python y permite transcripcion por lotes a 57,7x tiempo real. El sistema emplea CTC disperso para producir marcas de tiempo por palabra con resolucion de 10 ms, y el autor reporta un 3,4% de error en nombres propios personalizados. No se dispone de informacion sobre tecnicas de decodificacion especulativa, atencion lineal u otras optimizaciones del modelo original.

## Capacidades

- Transcripcion de voz a texto (ASR) en 14 idiomas: ingles, frances, aleman, italiano, espanol, portugues, griego, neerlandes, polaco, arabe, vietnamita, chino, japones y coreano.
- Marcas de tiempo a nivel de palabra con resolucion de 10 ms mediante CTC disperso.
- Transcripcion por lotes con throughput de 57,7x tiempo real en Vulkan.
- Reconocimiento de nombres propios personalizados con 3,4% de error reportado.
- Ejecucion sin runtime Python (binario nativo C++20).
- No se dispone de informacion sobre soporte de tool calling, agentes, razonamiento multi-paso, vision, audio de entrada adicional o modo thinking.

## Casos de uso

- Dictado de escritorio: el modelo Q5_0 de 1,40 GiB cabe en memoria de una GPU de consumo y permite dictado en tiempo real con marcas de tiempo por palabra, adecuado para herramientas de productividad que requieren baja latencia y ejecucion local.
- Transcripcion de reuniones: con 57,7x tiempo real en modo lote y marcas de tiempo por palabra a 10 ms, un fichero de audio de una hora se procesa en aproximadamente un minuto, facilitando actas y busqueda por segmentos.
- Subtitulado multilingue: los 14 idiomas soportados permiten generar subtitulos con sincronizacion por palabra para contenido en ingles, espanol, frances, aleman, chino, japones, coreano, arabe, etc.
- Atencion al cliente con grabaciones: transcripcion local de llamadas para analitica de calidad y cumplimiento, sin enviar audio a servicios en la nube, relevante por la licencia Apache-2.0 y la ejecucion en C++.
- Servidores de hogar inteligente: el autor recomienda la variante Nano para servidores siempre activos y portatiles de 8-16 GB; la version 2B es adecuada para equipos con mas VRAM donde se prioriza la precision.
- Reconocimiento de nombres propios en dominios especificos: con 3,4% de error en nombres personalizados, es util en transcripcion de soporte tecnico, sanidad o legal donde aparecen nombres y terminos propios frecuentes.
- Pipeline de accesibilidad: generacion de transcripciones para contenido audiovisual en entornos sin conectividad o con requisitos de privacidad, al ejecutarse en local con llama-voice-cli.

## Benchmarks y rendimiento

Los unicos datos de rendimiento publicados en la informacion disponible son los reportados por el autor de la conversion:

| Metrica | Valor | Contexto |
|---|---|---|
| Throughput | 57,7x tiempo real | Transcripcion por lotes con Vulkan |
| WER | 6,5% | Reportado por el autor (conjunto no especificado) |
| Error en nombres propios | 3,4% | Nombres personalizados |
| Resolucion de timestamps | 10 ms | CTC disperso por palabra |
| Tamano del fichero | 1,40 GiB | Cuantizacion Q5_0 |

No se han publicado resultados de benchmarks estandar (p. ej. LibriSpeech, Common Voice, FLEURS) en la informacion disponible. Los valores anteriores proceden de la model card del autor y no especifican el conjunto de evaluacion ni el metodo de calculo.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,5-2 GB para el fichero Q5_0 de 1,40 GiB, mas overhead del runtime ggml-vulkan.
- GPU recomendadas: cualquier GPU con soporte Vulkan; el autor no especifica modelos concretos. Por tamano, cabe en GPU de consumo como RTX 3060, RTX 4060, RTX 4090 o integradas con Vulkan.
- Cabe en GPU de consumo: si, al ser un modelo de ~2B parametros cuantizado a Q5_0.
- Opciones de despliegue: llama-voice.cpp (runtime nativo C++20 con ggml-vulkan), mediante llama-voice-cli. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: 57,7x tiempo real en modo lote con Vulkan (dato del autor); latencia por peticion no disponible.
- Descarga y ejecucion: llama-voice-cli --download cohere-full --models-dir models y llama-voice-cli --stt models/cohere-transcribe-2.0-q5_0.gguf --in meeting.wav --word-timestamps.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Cohere-Transcribe-2.0-GGUF (este) | ~2,15B | No disponible | 14 | Apache-2.0 | GGUF Q5_0 | 57,7x RT, 6,5% WER (autor), timestamps 10 ms |
| Cohere-Transcribe-2.0-Nano-GGUF | No disponible | No disponible | No disponible | Apache-2.0 (presumible) | GGUF | Variante para portatiles 8-16 GB y servidores de hogar |
| CohereLabs/cohere-transcribe-2.0 | 2B | No disponible | 14 | Apache-2.0 | Pesos originales | Modelo base sin cuantizar |
| Whisper large-v3 (referencia) | ~1,55B | No disponible | ~99 | MIT | Multiples | No incluido en la informacion proporcionada; se cita como referencia de categoria |

No se dispone de datos comparativos de benchmarks frente a Whisper u otros sistemas ASR en la informacion proporcionada. La comparativa se limita a las variantes del propio modelo y a la referencia de categoria.

## Limitaciones y advertencias

- Los datos de WER (6,5%) y error en nombres propios (3,4%) proceden del autor y no especifican conjunto de evaluacion ni metodologia; deben tratarse como cifras no verificadas de forma independiente.
- La longitud de contexto y la arquitectura interna del modelo original no estan documentadas en la informacion disponible, lo que dificulta estimar el limite de duracion de audio por segmento.
- Solo se publica una cuantizacion (Q5_0); no hay variantes Q4, Q8 o FP16 en este repositorio, lo que limita el ajuste fino de precision frente a memoria.
- El runtime llama-voice.cpp es un proyecto de ArifiLabs; la madurez, soporte y mantenimiento del proyecto no estan documentados en la informacion disponible.
- El modelo esta orientado exclusivamente a ASR; no se documentan capacidades de traduccion, diarizacion de hablantes ni puntuacion automatica.
- Aunque la licencia Apache-2.0 permite uso comercial, conviene revisar los terminos del modelo base CohereLabs/cohere-transcribe-2.0 antes de desplegar en produccion.
- No se dispone de informacion sobre sesgos por idioma, acento o dominio; los 14 idiomas no implican el mismo rendimiento en todos ellos.
- Riesgo de alucinacion en audio con ruido, silencios largos o solapamiento de voces: no documentado por el autor.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ArifiLabs/Cohere-Transcribe-2.0-GGUF
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Runtime llama-voice.cpp: https://github.com/ArifiLabs/llama-voice.cpp
- Coleccion de GGUFs de voz: https://huggingface.co/collections/ArifiLabs/local-voice-ai-gguf-6b1a2267c1ca6f3c94fb4723
- Hub del producto: https://arifilabs.com/llama-voice-cpp/
