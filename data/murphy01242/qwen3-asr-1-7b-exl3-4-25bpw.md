# murphy01242/Qwen3-ASR-1.7B-EXL3-4.25bpw

## Resumen

Qwen3-ASR-1.7B-EXL3-4.25bpw es una cuantizacion hibrida del modelo de reconocimiento automatico del habla Qwen/Qwen3-ASR-1.7B, publicada por el usuario murphy01242. El paquete combina un decodificador de lenguaje Qwen3-1.7B cuantizado a 4,25 bits por peso con ExLlamaV3 y un codificador de audio junto con el proyector multimodal conservados intactos en BF16 nativo, de modo que la fidelidad acustica no se ve afectada por la cuantizacion.

El objetivo declarado por el autor es reducir la latencia extremo a extremo y el consumo de VRAM para sistemas de interaccion por voz en tiempo real que se ejecutan en local. Segun la model card, el paquete ocupa 2,13 GiB de VRAM frente a los 4,07 GiB de la version BF16 original (una reduccion del 47,7 %) y alcanza latencias de 123 a 148 ms en enunciados cortos y medios, con un factor de tiempo real (RTF) de hasta 0,0334 en frases completas en ingles.

El modelo base es multilingue (chino, ingles, japones, aleman, coreano, frances y espanol) y se distribuye con licencia Apache-2.0. Esta pensado para despliegues de baja latencia en una unica GPU, con mencion explicita a hardware NVIDIA GB10 y DGX Spark en las etiquetas del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (codificador de audio + proyector multimodal + decodificador de lenguaje Qwen3-1.7B), cuantizado con ExLlamaV3 |
| Parametros totales | 803.560.832 (pesos en safetensors del repositorio cuantizado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | EXL3 4,25 bpw en el decodificador (atencion 5 bpw, MLP 4 bpw, lm_head 6 bpw); embeddings y normas en BF16; codificador de audio y proyector en BF16 nativo |
| Idiomas soportados | Chino, ingles, japones, aleman, coreano, frances, espanol y multilingue |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (model.safetensors y audio_tower_bf16.safetensors), libreria exllamav3 |

## Arquitectura y entrenamiento

El paquete es una cuantizacion, no un reentrenamiento. La arquitectura subyacente corresponde al modelo Qwen3-ASR-1.7B: un codificador de audio que procesa la senal acustica, un proyector multimodal que alinea las representaciones de audio con el espacio del decodificador de lenguaje, y un decodificador Qwen3 de 1,7 mil millones de parametros que genera la transcripcion. En esta version, el decodificador se ha convertido a ExLlamaV3 con una mezcla de precisiones (5 bpw en las proyecciones de atencion, 4 bpw en las proyecciones MLP y 6 bpw en la cabeza de salida), mientras que las embeddings y las normas permanecen en BF16.

El codificador de audio (393 tensores) y el proyector multimodal (4 tensores) se conservan sin tocar en BF16 para preservar la fidelidad acustica en habla silenciosa, entornos con ruido y cambios de idioma dentro de una misma frase. La conexion entre ambos componentes se realiza mediante el mecanismo MMEmbedding de ExLlamaV3 con RoPE secuencial unidimensional. No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si el modelo base utilizo RLHF o DPO; esos datos corresponden a la model card original de Qwen, que no se incluye en la informacion proporcionada.

## Capacidades

- Transcripcion automatica del habla (ASR) en chino, ingles, japones, aleman, coreano, frances y espanol, con soporte de habla multilingue y cambios de idioma dentro de una misma locucion.
- Procesamiento de audio en una unica pasada por GPU del codificador (16-20 ms en estado caliente, segun la model card).
- Generacion de transcripciones con latencia inferior a 150 ms en enunciados de 1,5 a 3 segundos.
- Inferencia en tiempo real con factor RTF de 0,0334 a 0,0883 segun la duracion del audio.
- Carga en frio del modelo en 6,58 s, lo que facilita el arranque rapido de servicios.
- Ejecucion autonoma desde un unico repositorio mediante el modulo `qwen3_asr_exl3_inference.py`, con API Python y CLI.
- No se documentan en la informacion disponible capacidades de tool calling, razonamiento multi-paso, vision ni modo thinking; el modelo esta especializado en reconocimiento del habla.

## Casos de uso

- Asistentes de voz en tiempo real: el modelo transcribe enunciados cortos en 123-148 ms, lo que permite encadenar reconocimiento, generacion de respuesta y sintesis sin que el usuario perciba una pausa significativa.
- Subtitulado en directo: con un RTF de 0,0334 en frases completas en ingles, el modelo puede generar subtitulos casi instantaneos para retransmisiones o reuniones, procesando fragmentos de audio de forma continua.
- Dictado por voz en aplicaciones de escritorio: al ocupar solo 2,13 GiB de VRAM, puede convivir con otros modelos en la misma GPU, lo que lo hace adecuado para herramientas de productividad que corren en local.
- Transcripcion de reuniones multilingues: el soporte de siete idiomas y de cambios de codigo permite transcribir conversaciones donde los participantes alternan idiomas.
- Sistemas de atencion al cliente con voz: la baja latencia y el reducido consumo de memoria permiten desplegar el reconocimiento junto a un modelo de lenguaje y un sintetizador de voz en un unico servidor, tal como sugiere el autor al mencionar su combinacion con MOSS Live o Drama-3-EXL3.
- Investigacion en interaccion humano-maquina: el paquete autocontenido y el runner independiente facilitan la experimentacion con pipelines de voz de extremo a extremo sin depender de infraestructura en la nube.
- Despliegue en hardware compacto: las etiquetas del repositorio apuntan a NVIDIA GB10 y DGX Spark, por lo que encaja en estaciones de trabajo pequenas o dispositivos de borde con GPU.

## Benchmarks y rendimiento

Los datos disponibles son mediciones de latencia y consumo de memoria realizadas por el autor en una unica NVIDIA GB10, no resultados de benchmarks academicos (MMLU, HumanEval, GSM8K, etc.).

| Metrica | HF BF16 eager | Hibrido EXL3-4.25bpw |
|---|---:|---:|
| VRAM en GPU | 4.169 MB (4,07 GiB) | 2.180 MB (2,13 GiB) |
| Tiempo de carga en frio | 22,44 s | 6,58 s |
| Pasada del codificador de audio | No disponible | 16,1-19,6 ms (caliente) |
| Enunciado de 1,5 s (ZH) | ~146 ms (corto) | 122,9 ms (RTF 0,0819) |
| Enunciado de 1,5 s (EN) | ~146 ms (corto) | 132,5 ms (RTF 0,0883) |
| Enunciado de 3,0 s (EN) | No disponible | 147,6 ms (RTF 0,0492) |
| Frase completa de 5,0-7,9 s | 580-701 ms (RTF 0,116-0,137) | 263,4 ms (7,89 s EN, RTF 0,0334) |

Desglose de latencia en estado caliente:

| Clip | Duracion | Extraccion de rasgos | Codificador BF16 | Decodificacion EXL3 | Total | RTF |
|---|---:|---:|---:|---:|---:|---:|
| Chino corto | 1,50 s | 13,7 ms | 19,6 ms | 89,3 ms | 122,9 ms | 0,0819 |
| Ingles corto | 1,50 s | 11,2 ms | 17,9 ms | 103,1 ms | 132,5 ms | 0,0883 |
| Ingles medio | 3,00 s | 10,4 ms | 16,1 ms | 120,9 ms | 147,6 ms | 0,0492 |
| Chino frase completa | 7,48 s | 14,3 ms | 30,3 ms | 497,4 ms | 542,4 ms | 0,0725 |
| Ingles frase completa | 7,89 s | 10,7 ms | 18,5 ms | 234,0 ms | 263,4 ms | 0,0334 |

No se han publicado resultados de benchmarks de precision (WER, MMLU u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 2,13 GiB (2.180 MB) con esta cuantizacion, frente a 4,07 GiB en BF16.
- GPU de referencia en las mediciones: NVIDIA GB10 (una sola GPU).
- Al ocupar poco mas de 2 GiB, cabe en practicamente cualquier GPU de consumo actual con al menos 4 GB de VRAM, incluidas las gamas RTX 3060, 4060 y superiores; no se especifican modelos concretos probados mas alla del GB10.
- Opciones de despliegue: ExLlamaV3 (libreria nativa del paquete) y `transformers` con soporte de `qwen3_asr`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, dado que el formato es EXL3.
- Latencia: 122,9-147,6 ms en enunciados de 1,5-3,0 s; 263,4 ms en una frase de 7,89 s en ingles (RTF 0,0334).
- Throughput: no se proporcionan mediciones de transcripciones por segundo ni de procesamiento por lotes.
- Tiempo de carga en frio: 6,58 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3-ASR-1.7B-EXL3-4.25bpw (este) | 803.560.832 en safetensors | No disponible | Apache-2.0 | safetensors EXL3 | 2,13 GiB VRAM, 123-148 ms en enunciados cortos |
| Qwen/Qwen3-ASR-1.7B (BF16) | 1,7 B (nominal) | No disponible | Apache-2.0 | safetensors BF16 | 4,07 GiB VRAM, 580-701 ms en frases completas |
| Drama-3-EXL3-4.14bpw (mencionado por el autor) | No disponible | No disponible | No disponible | safetensors EXL3 | 113 ms de TTFA; es un modelo de sintesis de voz, no de ASR |

No se dispone de datos de otros modelos ASR comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Es una cuantizacion de un modelo base; no se han publicado mediciones de WER que confirmen la afirmacion del autor de "zero accuracy degradation". Conviene validar la precision en el dominio propio antes de usarlo en produccion.
- Las mediciones de latencia y VRAM provienen de una unica GPU (NVIDIA GB10) y no se han replicado en otros modelos de GPU.
- El paquete depende de ExLlamaV3 y de una version de `transformers` con soporte de `qwen3_asr`; no es compatible con otros runtimes de inferencia habituales.
- No se documenta la longitud de contexto, lo que limita la planificacion de transcripciones de audio muy largas.
- El modelo esta especializado en ASR; no ofrece tool calling, agentes ni razonamiento general.
- El repositorio tiene muy pocas descargas (38) y ningun "like", por lo que no cuenta con validacion de la comunidad.
- Riesgo de sesgos y de alucinacion inherente al modelo base Qwen3-ASR, no evaluado en la informacion disponible.
- La licencia Apache-2.0 permite uso comercial, pero se hereda del modelo base; conviene revisar los terminos originales de Qwen.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/murphy01242/Qwen3-ASR-1.7B-EXL3-4.25bpw
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-1.7B
- Drama-3-EXL3-4.14bpw (mencionado por el autor): https://huggingface.co/murphy01242/Drama-3-EXL3-4.14bpw
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
