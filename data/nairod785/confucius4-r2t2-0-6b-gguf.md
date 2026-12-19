# Nairod785/Confucius4-R2T2-0.6B-GGUF

## Resumen

Confucius4-R2T2-0.6B-GGUF es una coleccion de cuantizaciones GGUF del modelo de reconocimiento automatico del habla (ASR) netease-youdao/Confucius4-R2T2-0.6B, publicado por el usuario Nairod785 en diciembre de 2026. El modelo base lo desarrolla NetEase Youdao y esta disenado para transcripcion multilingue con soporte de streaming en tiempo real, con un tamano de 0,6B parametros y una torre de audio con dimension de modelo d_model=896.

La relevancia de esta ficha radica en que ofrece dos formatos equivalentes sin perdida: un GGUF de un solo archivo para streaming nativo en transcribe.cpp y audio.cpp (con chunks de 80 a 2.000 ms), y pares divididos para llama.cpp que permiten transcripcion offline mediante llama-mtmd-cli y llama-server. Las cuantizaciones estan calibradas con una matriz de importancia (imatrix) de 93 clips de habla multilingue sin fuga de datos, abarcando mas de 10 idiomas.

El repositorio ocupa 4,6 GB en total e incluye dos niveles de cuantizacion principales: Q6_K (680,5 MB, casi sin perdida) e IQ4_XS (560,8 MB). El modelo esta pensado para entornos con menos de 700 MB de presupuesto de memoria, donde prima el throughput y la latencia baja.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Torre de audio (d_model=896) + LM Qwen3-ASR, formato GGUF/GGML |
| Parametros totales | 0,6B (modelo base Confucius4-R2T2-0.6B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q6_K, IQ4_XS (con Q8_0 en torre de audio, Q5_1 en embedding, F16 en bridge) |
| Idiomas soportados | en, zh, de, fr, es, it, ru, ja, ko (multilingual) |
| Licencia | netease-youdao-model-use-license-agreement (other) |
| Formato de pesos | GGUF (single-file streaming y split llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es Confucius4-R2T2-0.6B de NetEase Youdao, un modelo ASR de 0,6B parametros con una torre de audio de d_model=896 y un modulo de lenguaje basado en Qwen3-ASR (tag qwen3-asr). El pipeline declarado es automatic-speech-recognition, con soporte nativo de streaming y modo tiempo real. La cuantizacion GGUF fue calibrada mediante una matriz de importancia (imatrix) de 93 clips de habla multilingue sin fuga de datos, cubriendo mas de 10 idiomas.

La receta de cuantizacion del 0.6B difiere de la del 1.7B porque d_model=896 no es divisible por 256, lo que impide usar K-quants de 256 elementos en 92 tensores lineales del encoder de audio. Por ello se emplea Q8_0 en la torre de audio de r2t2-0.6b-q6_k.gguf (sin perdida) y Q5_1 asimetrico de 32 bloques en r2t2-0.6b-iq4_xs.gguf. El embedding enlazado se almacena como Q5_1 para evitar problemas con el kernel GET_ROWS de ggml en CUDA, que no tiene ruta para K-quants. IQ4_XS calibrado con speech-imatrix supera a Q4_K en todos los grupos del LM 0.6B (attn, gate_up, down_proj) por entre 0,33 y 0,38 puntos porcentuales, con menor tamano.

## Capacidades

- Reconocimiento automatico del habla (ASR) multilingue en 9 idiomas: en, zh, de, fr, es, it, ru, ja, ko.
- Streaming nativo en tiempo real con chunks de 80 a 2.000 ms en transcribe.cpp y audio.cpp.
- Transcripcion offline mediante llama-mtmd-cli y llama-server (--jinja) con los pares divididos de llama.cpp.
- Modo de deteccion automatica de idioma sin pistas (auto-detect mode, zero language hints).
- Marcado de frontera tentativa con el caracter `|` en el modo streaming de R2T2.
- Soporte de cuantizacion con imatrix calibrada en habla multilingue.
- Compatibilidad con CPU y CUDA (corregida la ruta de embedding Q5_1 para audio.cpp en CUDA).
- No se mencionan capacidades de tool calling, agentes, vision ni generacion de texto general en la informacion disponible.

## Casos de uso

- Transcripcion en tiempo real de reuniones y llamadas: el modelo procesa chunks de 80 a 2.000 ms en transcribe.cpp, lo que permite subtitulado en directo con latencia baja en entornos con menos de 700 MB de memoria.
- Subtitulado de video multilingue: con soporte de 9 idiomas y deteccion automatica de idioma, se puede transcribir contenido en en, zh, de, fr, es, it, ru, ja y ko sin configurar pistas de idioma.
- Asistentes de voz en dispositivos con recursos limitados: el tamano de 560-680 MB permite desplegar ASR en GPUs consumer o incluso en CPU mediante llama.cpp, adecuado para aplicaciones de voz embebidas.
- Transcripcion offline por lotes: los pares divididos de llama.cpp (LM + mmproj) se integran en pipelines de procesamiento por lotes con llama-mtmd-cli para archivos de audio ya grabados.
- Sistemas de atencion al cliente con transcripcion de llamadas: el modelo puede transcribir conversaciones multilingues para su posterior analisis, con la ventaja de un footprint reducido que permite ejecutar varias instancias en una sola GPU.
- Investigacion en ASR de bajo coste: la imatrix de 93 clips y las recetas de cuantizacion documentadas (Q5_1, Q8_0, IQ4_XS) sirven como referencia reproducible para experimentos de cuantizacion de modelos ASR.
- Integracion en aplicaciones de notas de voz: el formato GGUF de un solo archivo con sidecars de tokenizer y config embebidos simplifica el despliegue en audio.cpp y transcribe.cpp.

## Benchmarks y rendimiento

Los datos de precision proceden de la evaluacion en FLEURS de 6 idiomas (4.733 enunciados) en modo auto-detect, sin pistas de idioma y con decodificacion greedy.

| Cuantizacion | Tamano | vs F16 (1,58 GB) | FLEURS 6 idiomas (N=4.733) | eval600 (N=600) |
|---|---:|---:|---:|---:|
| F16 (referencia) | 1.580,9 MB | — | 7,02% | 6,89% |
| Q8_0 | 997,4 MB | −36,9% | 7,01% | no disponible |
| Q6_K (flagship) | 680,5 MB | −57,0% | 7,10% (+0,08 pp) | 6,67% (−0,22 pp) |
| IQ4_XS (compacto) | 560,8 MB | −64,5% | 7,29% (+0,27 pp) | 7,16% (+0,27 pp) |

Comparativa con el modelo hermano de 1,7B: el 1,7B q3_k_m (1.194,4 MB) obtiene 4,52% en FLEURS completo y el q4_k_m (1.318,2 MB) obtiene 4,37%, lo que supone reducir el WER en mas de 2,4 puntos porcentuales (aproximadamente un 35% menos de errores) frente al 0.6B F16 (7,02%) o Q8_0 (7,01%).

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 700 MB para Q6_K (680,5 MB) y menos de 600 MB para IQ4_XS (560,8 MB), incluyendo pesos; la VRAM adicional depende del contexto y del buffer de audio.
- GPU recomendadas: cualquier GPU NVIDIA con CUDA (la ruta CUDA de audio.cpp esta corregida con embedding Q5_1); tambien funciona en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 1 GB de VRAM libre (GTX 1650, RTX 3050, RTX 4090, etc.).
- Opciones de despliegue: transcribe.cpp y audio.cpp (streaming nativo), llama.cpp con llama-mtmd-cli y llama-server --jinja (offline), con soporte de -ngl 0 (CPU) y -ngl 99 (CUDA).
- Latencia y throughput: no se proporcionan cifras concretas de latencia o throughput en la informacion disponible; el modelo esta orientado a streaming con chunks de 80 a 2.000 ms.
- Nota: audio.cpp acepta los tipos Q5_1 e IQ4_XS una vez se fusione el PR #1727 de audio.cpp.

## Comparativa con modelos similares

| Modelo | Parametros | Tamano cuantizado | FLEURS 6 idiomas | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Confucius4-R2T2-0.6B Q6_K (este repo) | 0,6B | 680,5 MB | 7,10% | netease-youdao-model-use-license-agreement | Hugging Face (Nairod785) |
| Confucius4-R2T2-0.6B IQ4_XS (este repo) | 0,6B | 560,8 MB | 7,29% | netease-youdao-model-use-license-agreement | Hugging Face (Nairod785) |
| Confucius4-R2T2-1.7B q3_k_m | 1,7B | 1.194,4 MB | 4,52% | netease-youdao-model-use-license-agreement | Hugging Face (Nairod785) |
| Confucius4-R2T2-1.7B q4_k_m | 1,7B | 1.318,2 MB | 4,37% | netease-youdao-model-use-license-agreement | Hugging Face (Nairod785) |
| Confucius4-R2T2-0.6B F16 (base) | 0,6B | 1.580,9 MB | 7,02% | netease-youdao-model-use-license-agreement | Hugging Face (netease-youdao) |

## Limitaciones y advertencias

- Licencia: netease-youdao-model-use-license-agreement (other). Es necesario revisar los terminos del acuerdo antes de cualquier uso comercial; la seccion 4.1(a) declara que las modificaciones de este trabajo derivado no estan avaladas ni garantizadas por el titular original.
- La cuantizacion a 3 bits del LM 0.6B o a Q2_K del embedding degrada la precision de forma severa; no se recomienda.
- En clips que terminan abruptamente a mitad de palabra sin silencio final, el modelo 0.6B puede terminar con el marcador tentativo `|` (ocurre en el 1,94% de los clips FLEURS en F16, frente a menos del 0,11% en el 1.7B). En streaming nativo se limpia al finalizar; en uso offline conviene anadir 0,3-0,5 s de silencio.
- La ruta CUDA de audio.cpp requiere las versiones con embedding Q5_1; las primeras subidas con embeddings K-quant (Q6_K/Q4_K) abortaban en CUDA.
- audio.cpp necesita el PR #1727 fusionado para aceptar los tipos Q5_1 e IQ4_XS.
- No se dispone de datos sobre sesgos, riesgo de alucinacion o limitaciones de contexto en la informacion proporcionada.
- El modelo es especificamente ASR; no se documentan capacidades de generacion de texto, razonamiento o tool calling.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Nairod785/Confucius4-R2T2-0.6B-GGUF
- Modelo base: https://huggingface.co/netease-youdao/Confucius4-R2T2-0.6B
- Repositorio hermano 1.7B: https://huggingface.co/Nairod785/Confucius4-R2T2-1.7B-GGUF
- audio.cpp: https://github.com/0xShug0/audio.cpp
- PR #1727 de audio.cpp: https://github.com/0xShug0/audio.cpp/pull/1727
- Licencia: LICENSE (en el repositorio de Hugging Face)
