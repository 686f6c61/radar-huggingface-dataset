# Nairod785/Confucius4-R2T2-1.7B-GGUF

## Resumen

Confucius4-R2T2-1.7B-GGUF es una distribucion cuantizada en formato GGUF del modelo de reconocimiento automatico del habla (ASR) netease-youdao/Confucius4-R2T2, con 1.7B de parametros y arquitectura derivada de Qwen3-ASR. La publica el usuario Nairod785 y su proposito es ofrecer una version ligera y ejecutable en local del modelo original, calibrada con una matriz de importancia (imatrix) especifica de audio de 93 clips multilingues sin fuga de datos, lo que permite mantener una precision cercana a F16 con una reduccion de tamano del 67-71%.

El modelo resuelve transcripcion de voz multilingue (ingles, chino, aleman, frances, espanol, italiano, ruso, japones y coreano) tanto en modo streaming en tiempo real con fragmentos de 80 a 2000 ms como en modo offline. Se distribuye en dos variantes equivalentes sin perdida: un GGUF de archivo unico con los sidecars de tokenizer y configuracion embebidos para transcribe.cpp y audio.cpp, y un par separado LM + mmproj para llama.cpp (llama-mtmd-cli y llama-server).

Es relevante ahora porque demuestra que un modelo ASR de 1.7B puede ejecutarse en CPU y CUDA con un peso de 1,19-1,32 GB y un WER del 4,37-4,52% en FLEURS de 6 idiomas, superando en mas de 2,4 puntos porcentuales a la variante 0.6B cuantizada, lo que lo hace viable para despliegues en produccion con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Derivada de Qwen3-ASR (transformer multimodal con proyector de audio tipo clip) |
| Parametros totales | 1.7B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M, Q3_K_M (con embeddings atados en Q5_1); F16 y Q8_0 como referencia del modelo base |
| Idiomas soportados | Multilingue: en, zh, de, fr, es, it, ru, ja, ko |
| Licencia | netease-youdao-model-use-license-agreement (other) |
| Formato de pesos | GGUF (single-file streaming audiocpp y split llama.cpp LM + mmproj) |

## Arquitectura y entrenamiento

El modelo base Confucius4-R2T2 emplea una arquitectura de reconocimiento de voz derivada de Qwen3-ASR, con un codificador de audio acoplado a un modelo de lenguaje mediante un proyector multimodal (mmproj de tipo clip). En esta distribucion GGUF los tensores se cuantizan con una matriz de importancia (imatrix) calibrada especificamente sobre 93 clips de audio multilingues sin fuga, cubriendo mas de 10 idiomas. Las capas criticas para la precision acustica se protegen: en Q3_K_M se usan Q3_K para gate/up, se preservan outliers en L2 y L24-27, v_proj en Q6_K y el puente de audio en F16. Los embeddings atados se almacenan en Q5_1 para compatibilidad con el kernel GET_ROWS de CUDA en audio.cpp.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO en el modelo base. La innovacion tecnica destacable de esta version es la cuantizacion guiada por imatrix de audio, que reduce el WER respecto a cuantizaciones estaticas: Q4_K_M pasa de 5,24% a 4,37% en FLEURS de 6 idiomas y Q3_K_M llega a 4,52% con 1.194,4 MB, quedando a +0,13 y +0,28 puntos porcentuales de F16 respectivamente.

## Capacidades

- Reconocimiento automatico del habla multilingue en 9 idiomas (en, zh, de, fr, es, it, ru, ja, ko) con deteccion automatica de idioma sin pistas.
- Transcripcion en streaming en tiempo real con fragmentos de 80 a 2000 ms mediante transcribe.cpp y audio.cpp.
- Transcripcion offline mediante llama-mtmd-cli y llama-server con --jinja.
- Cuantizacion con imatrix especifica de audio que mantiene precision casi sin perdida respecto a F16.
- Ejecucion en CPU y CUDA, con correccion especifica para el kernel GET_ROWS de CUDA.
- No dispone de tool calling, function calling, modo de razonamiento ni capacidades de vision o generacion de texto general: es exclusivamente un modelo ASR.

## Casos de uso

- Transcripcion de reuniones y llamadas en tiempo real: el modelo procesa fragmentos de 80 a 2000 ms en streaming con deteccion automatica de idioma, adecuado para actas automaticas multilingues en entornos corporativos.
- Subtitulado en directo de video o retransmisiones: la latencia baja del modo streaming y el soporte de 9 idiomas permiten generar subtitulos sincronizados sin indicar el idioma de origen.
- Atencion al cliente por voz: integrado en pipelines de ASR sobre CPU, transcribe llamadas en espanol, ingles, aleman, frances, italiano, ruso, japones, coreano y chino con un peso de 1,3 GB.
- Transcripcion offline de archivos de audio en servidores sin GPU: el par llama.cpp (LM + mmproj) se ejecuta con llama-mtmd-cli en CPU con -ngl 0, util para procesar lotes de grabaciones.
- Sistemas embebidos y edge computing: la variante Q3_K_M de 1.194 MB cabe en dispositivos con poca memoria y mantiene un WER del 4,52% en FLEURS, viable para asistentes de voz locales.
- Pipelines de analisis de contenido multilingue: transcripcion de podcasts, entrevistas o archivos de archivo en varios idiomas con deteccion automatica, para posterior indexacion o busqueda.
- Evaluacion comparativa de modelos ASR: los logs de benchmark y la imatrix precalculada (.timx) permiten reproducir y comparar cuantizaciones en investigacion.

## Benchmarks y rendimiento

Resultados medidos en modo de deteccion automatica de idioma, sin pistas de idioma y decodificacion greedy, sobre FLEURS de 6 idiomas (4.733 enunciados) y eval600 (N=600):

| Modelo | Tamano (MB) | FLEURS 6 idiomas | eval600 | Diferencia vs F16 |
|---|---:|---:|---:|---:|
| F16 (referencia) | 4.090 | 4,24% (0,13 pp por encima de Q4_K_M) | 4,24% | — |
| Q4_K_M | 1.318,2 | 4,37% | 4,06% | +0,13 pp |
| Q3_K_M | 1.194,4 | 4,52% | 4,41% | +0,28 pp |
| Q4_K_M anterior (septiembre 2026) | 1.186,9 | 5,24% | no disponible | +1,00 pp |
| 0.6B F16 | 1.580,9 | 7,02% | no disponible | — |
| 0.6B Q8_0 | 997,4 | 7,01% | no disponible | — |

Desglose por idioma de FLEURS (en 647, de 862, fr 676, es 908, it 865, ru 775): los datos completos por idioma no estan disponibles en la informacion proporcionada; la model card indica una mejora de -2,31 pp en ruso para Q4_K_M respecto a la version anterior.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,3 GB para Q4_K_M y 1,2 GB para Q3_K_M, mas el overhead del runtime (audio.cpp o llama.cpp) y los buffers de audio.
- GPU recomendadas: cualquier GPU CUDA con al menos 2 GB de VRAM; funciona en RTX 4090, A100, H100 y GPUs de gama media como RTX 3060. El kernel GET_ROWS de CUDA requiere embeddings en Q5_1, ya corregido en ambos archivos.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna con 2 GB o mas de VRAM.
- Opciones de despliegue: transcribe.cpp y audio.cpp para streaming en tiempo real (CPU y CUDA); llama.cpp con llama-mtmd-cli y llama-server (--jinja) para modo offline; la variante Q3_K_M requiere el PR #1727 de audio.cpp para los tipos de peso Q3_K/Q5_1/IQ4_XS.
- Latencia y throughput: no disponibles en la informacion proporcionada; el modo streaming admite fragmentos de 80 a 2000 ms.

## Comparativa con modelos similares

| Modelo | Parametros | Tamano | FLEURS 6 idiomas | Idiomas | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|---|
| Confucius4-R2T2-1.7B Q4_K_M | 1.7B | 1.318,2 MB | 4,37% | 9 | netease-youdao-model-use-license-agreement | Hugging Face (Nairod785) |
| Confucius4-R2T2-1.7B Q3_K_M | 1.7B | 1.194,4 MB | 4,52% | 9 | netease-youdao-model-use-license-agreement | Hugging Face (Nairod785) |
| Confucius4-R2T2-0.6B Q8_0 | 0.6B | 997,4 MB | 7,01% | 9 | netease-youdao-model-use-license-agreement | Hugging Face (Nairod785) |
| Confucius4-R2T2-0.6B F16 | 0.6B | 1.580,9 MB | 7,02% | 9 | netease-youdao-model-use-license-agreement | Hugging Face (Nairod785) |

No se dispone de comparativas con otros modelos ASR de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia restrictiva: netease-youdao-model-use-license-agreement (other); es necesario revisar los terminos para uso comercial. La seccion 4.1(a) declara que las modificaciones de esta obra derivada no estan respaldadas ni garantizadas por el titular original.
- La cuantizacion introduce una degradacion minima pero medible: +0,13 pp en Q4_K_M y +0,28 pp en Q3_K_M frente a F16 en FLEURS.
- La variante Q3_K_M requiere audio.cpp PR #1727 para los tipos de peso Q3_K/Q5_1/IQ4_XS; sin el, solo Q4_K_M es plenamente compatible con todas las herramientas.
- El modelo es exclusivamente ASR: no genera texto libre, no soporta tool calling ni razonamiento multi-paso.
- Riesgo de alucinacion en transcripcion: como todo modelo ASR, puede producir texto plausible en audio ruidoso o silencios; no se han publicado tasas de alucinacion.
- La longitud de contexto no esta documentada, lo que limita planificar audios muy largos sin segmentacion.
- La informacion por idioma de FLEURS no esta completa en la model card; la cobertura reportada se centra en 6 idiomas aunque se declaran 9.
- Los archivos subidos el 15-16 de diciembre de 2026 antes de la revision con embeddings Q5_1 deben descargarse de nuevo para funcionar en CUDA con audio.cpp.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Nairod785/Confucius4-R2T2-1.7B-GGUF
- Modelo base: https://huggingface.co/netease-youdao/Confucius4-R2T2
- Repositorio hermano 0.6B: https://huggingface.co/Nairod785/Confucius4-R2T2-0.6B-GGUF
- audio.cpp: https://github.com/0xShug0/audio.cpp
- PR de audio.cpp #1727: https://github.com/0xShug0/audio.cpp/pull/1727
- Benchmarks completos: BENCHMARKS.md dentro del repositorio de Hugging Face
- Licencia: LICENSE dentro del repositorio de Hugging Face
