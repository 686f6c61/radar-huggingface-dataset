# litert-community/Nemotron-3-Nano-4B

## Resumen
Nemotron-3-Nano-4B (LiteRT-LM) es la conversion a formato `.litertlm` del modelo `nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16`, publicada por la comunidad `litert-community` para ejecucion en dispositivo con el runtime LiteRT-LM de Google. Se trata de un modelo de razonamiento de 4.000 millones de parametros con arquitectura hibrida de tres tipos de capa (Mamba2, MLP y atencion agrupada), pensado para inferencia local en moviles, portatiles y equipos de sobremesa sin GPU de datacenter.

El problema que resuelve es llevar un modelo con razonamiento explicito (etiquetas think) a entornos de borde manteniendo una huella de memoria casi constante respecto a la longitud de contexto: solo 4 de las 42 capas almacenan KV cache, mientras que las capas Mamba2 mantienen estado convolucional y SSM de tamano fijo. Segun la model card, es la primera conversion conocida de un Nemotron-3-Nano a LiteRT-LM.

Su relevancia actual radica en la disponibilidad de dos ficheros cuantizados: uno int8 de 4,13 GB, compatible con CPU y versiones antiguas del runtime, y uno int4 orientado a GPU de 2,62 GB, publicado en diciembre de 2026, que en un Mac Studio M4 Max decodifica 1,51 veces mas rapido y consume aproximadamente la mitad de memoria pico.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: 21 capas Mamba2 selective-scan + 17 capas MLP + 4 capas de atencion grouped-query (42 capas en total) |
| Parametros totales | 4B (segun nombre del modelo; el desglose exacto no esta disponible) |
| Parametros activos | no disponible (no es un MoE) |
| Longitud de contexto | 4096 tokens (presupuesto de KV en las 4 capas de atencion) |
| Tipos de cuantizacion | int8 dinamico en lineales y embedding (convs y scan en float); int4 en lineales por bloques de 32 con int8 en capa de salida y embedding |
| Idiomas soportados | no disponibles en los metadatos; la model card solo verifica texto en ingles en sus pruebas |
| Licencia | nvidia-nemotron-open-model-license |
| Formato de pesos | LiteRT-LM (`.litertlm`) |

Datos adicionales de geometria: hidden 3136, 40 cabezas de query y 8 de KV, Mamba con 96 cabezas de dimension 80 (estado 128, conv 4, 8 grupos), vocabulario 131.072 y embeddings no atados. El repo ocupa 23,2 GB (incluye varias versiones del fichero).

## Arquitectura y entrenamiento
La arquitectura combina tres tipos de capa en un apilado de 42: 21 capas Mamba2 de scan selectivo, 17 MLP simples y 4 de atencion con query grouping. Solo las capas de atencion conservan KV cache (con un presupuesto de 4096 tokens); las capas Mamba2 mantienen estado conv y SSM de tamano constante y las MLP no mantienen estado. En total hay 50 buffers de estado (42 de mamba, 8 de KV), lo que hace que la memoria crezca muy poco con la longitud de contexto. Es un modelo disenado para razonamiento, con etiquetas think y turnos en formato ChatML.

La model card de esta conversion no detalla el dataset de entrenamiento, el numero de tokens vistos ni si hubo RLHF o DPO; esos datos corresponden al modelo base de NVIDIA y no estan disponibles en la informacion proporcionada. La aportacion tecnica de esta ficha es la conversion y empaquetado para LiteRT-LM: cuantizacion int8 dinamica y una variante int4 para GPU con un grafo nuevo que actualiza en el propio dispositivo los estados Mamba, convolucionales y la cache de atencion en vez de escribir una copia nueva en cada paso. Tambien se corrigio el flujo de tokens eliminando el BOS inicial para alinear la inferencia en dispositivo con el flujo de entrenamiento, y se anadio `<|im_end|>` (id 11) como stop token junto al id 2 exportado.

## Capacidades
- Generacion de texto con modo de razonamiento explicito mediante etiquetas think y plantilla ChatML.
- Razonamiento aritmetico y de sentido comun: 97/100 en GSM8K (int4 con thinking) y 98/100 (int8).
- Conocimiento general medido en MMLU sin few-shot y sin thinking: 631/1000 (int4) y 646/1000 (int8).
- Traduccion en pares verificados por la prueba de sanity check de 8 preguntas.
- Copia fiel de cadenas largas: 48 digitos reproducidos correctamente 12 de 12 veces tras hasta 3676 tokens de contexto.
- Conversaciones multiturno: 3 de 3 correctas en el fichero int4 y 2 de 3 en el int8 en la prueba realizada.
- Inferencia en dispositivo en CPU y GPU, con presupuesto de contexto de 4096 tokens.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente o multi-step reasoning: no disponibles en la informacion proporcionada.
- Vision y audio: no disponibles; el pipeline es text-generation.

## Casos de uso
- Asistente de razonamiento sin conexion en moviles de gama alta: con el fichero int8 en CPU, en un Galaxy S26 la model card midio 12,9 tok/s de decodificacion y 4,06 s de TTFT, suficiente para consultas puntuales con respuesta razonada.
- Copiloto local en un Mac con GPU: el fichero int4 en un Mac Studio M4 Max alcanza 128,36 tok/s de decode y 4,14 GB de memoria pico, lo que permite usarlo como asistente interactivo en escritorio sin red.
- Procesado de documentos largos con memoria acotada: los 50 buffers de estado (42 de mamba y 8 de KV) mantienen la memoria casi constante hasta los 4096 tokens, adecuado para extraer respuestas de informes o contratos de hasta ese tamano.
- Verificacion de fidelidad de datos en el borde: la prueba de copia de un numero de 48 digitos a hasta 3676 tokens de contexto sobre un 12/12 lo hace util para transcribir identificadores, importes o codigos de barras textuales en flujos offline.
- Aplicaciones de razonamiento matematico embebidas: con 97/100 en GSM8K con thinking (int4), es usable en asistentes educativos o validadores aritmeticos que funcionen sin servidor.
- Prototipado y evaluacion en borde sin GPU de datacenter: la disponibilidad de un `.litertlm` int8 compatible desde LiteRT-LM 0.19.0 permite empaquetar el modelo en apps Android, iOS o Windows para pruebas offline.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks completos comparables con la literatura en la informacion disponible. La model card aporta pruebas propias de calidad y rendimiento con los dos ficheros cuantizados, ejecutadas en un Mac Studio M4 Max con LiteRT-LM 0.21.0, greedy, contexto 2048 y cache desactivada:

| Prueba | Fichero int4 GPU | Fichero int8 |
|---|---|---|
| Ocho preguntas cortas de verificacion | 7/8 | 8/8 |
| Detalle en texto de 1548 tokens | correcto | correcto |
| Conversacion de tres turnos | 3/3 | 2/3 |
| Copia de numero de 48 digitos | 12/12 | 12/12 |
| MMLU sin ejemplos, thinking off | 631/1000 | 646/1000 |
| GSM8K, preguntas 0-99, thinking on, max 2048 tokens nuevos | 97/100 | 98/100 |

Rendimiento medido (Mac Studio M4 Max, GPU, LiteRT-LM 0.21.0, prefill 1024 y decode 256):

| Fichero | Prefill (tok/s) | Decode (tok/s) | Memoria pico |
|---|---|---|---|
| int4 GPU | 1616,11 | 128,36 | 4,14 GB |
| int8 | 1029,73 | 84,48 | 8,02 GB |

En un Galaxy S26 (LiteRT-LM 0.16.0, CPU) con el fichero int8 se midio decode 12,9 tok/s, prefill 53 tok/s y TTFT 4,06 s. Con GPU en el mismo Galaxy S26, la ejecucion fallo con `run_error` (2026-09-05). En un Mac Studio M4 Max con la version 0.16.0 y fichero int8 se midio decode 83,3 tok/s, prefill 803 tok/s y TTFT 331 ms.

## Requisitos de hardware
- VRAM/RAM estimada: el fichero int4 ocupa 2,62 GB en disco y la memoria pico medida del proceso fue de 4,14 GB; el int8 ocupa 4,13 GB en disco y 8,02 GB de memoria pico.
- GPU recomendadas: GPU integradas de Apple Silicon (M4 Max como referencia de la model card); GPU de movil modernas (snapdragon de Galaxy S26), con la advertencia de que el run en GPU en el Galaxy S26 fallo.
- Caben en consumer GPU y en dispositivo: el int8 corre en CPU de telefonia de gama alta y el int4 esta pensado para GPU de Mac; no hay datos de NVIDIA consumer.
- Opciones de despliegue: LiteRT-LM (runtime de Google AI Edge). El fichero int4 requiere LiteRT-LM 0.20.0 o superior; el int8 funciona desde 0.19.0. No se ha verificado en Windows, Linux ni en LiteRT-LM 0.20.2.
- Latencia y throughput: segun las mediciones anteriores; en GPU de Mac, 1616 tok/s de prefill y 128 tok/s de decode con int4; en CPU de movil, 12,9 tok/s de decode y TTFT de 4,06 s con int8.
- Nota de contexto: la ejecucion en el dispositivo limita el contexto a 4096 tokens.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Nemotron-3-Nano-4B LiteRT-LM int4 | 4B | 4096 | `.litertlm` | nvidia-nemotron-open-model-license | 2,62 GB, 128,36 tok/s de decode en M4 Max |
| Nemotron-3-Nano-4B LiteRT-LM int8 | 4B | 4096 | `.litertlm` | nvidia-nemotron-open-model-license | 4,13 GB, 84,48 tok/s de decode en M4 Max |
| nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16 | 4B | no disponible | safetensors BF16 | nvidia-nemotron-open-model-license | Modelo base original; contexto y requisitos no disponibles en la informacion |
| Otras alternativas de 4B para borde | no disponible | no disponible | no disponible | no disponible | No se han encontrado comparables en la informacion proporcionada |

## Limitaciones y advertencias
- La ventana de contexto de inferencia esta limitada a 4096 tokens en esta conversion, aunque el modelo base pueda soportar mas.
- El fichero int4 ofrece peor calidad que el int8 en las pruebas realizadas: 631 frente a 646 en MMLU, 7/8 frente a 8/8 en preguntas cortas y 2/3 frente a 3/3 en conversacion multiturno; las respuestas pueden diferir entre ficheros.
- En la prueba de conversacion de tres turnos, el fichero int8 calculo la respuesta 84 dentro de su bloque de razonamiento pero no emitio respuesta visible.
- El fallo de la ejecucion en GPU en el Galaxy S26 (run_error) indica que en moviles conviene usar la ruta CPU con el fichero int8.
- No hay datos sobre sesgos, idiomas soportados ni calidad fuera del ingles; las pruebas documentadas son en ingles.
- La licencia `nvidia-nemotron-open-model-license` es una licencia de NVIDIA para modelos abiertos con condiciones propias; deben revisarse antes de uso comercial o redistribucion.
- El fichero int4 no se ha probado en moviles ni en Windows, y no se ha verificado en LiteRT-LM 0.20.2 ni en versiones anteriores a 0.20.0.
- La model card advierte de que las mediciones de diferentes secciones se obtuvieron con ficheros y versiones del runtime distintos (0.16.0 frente a 0.21.0), por lo que no son estrictamente comparables.
- Riesgo de alucinacion no cuantificado en la informacion disponible; el modelo es de razonamiento a pequena escala (4B), con las limitaciones tipicas de ese tamano.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/litert-community/Nemotron-3-Nano-4B
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16
- Licencia: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-nemotron-open-model-license/
- Runtime LiteRT-LM: https://github.com/google-ai-edge/litert-lm
- CARD de edge-compat: https://github.com/john-rocky/edge-compat/blob/main/cards/nemotron-3-nano-4b-int8/CARD.md
- Script de verificacion de calidad: https://github.com/john-rocky/hf-to-litertlm/blob/main/scripts/verify_quality.py
