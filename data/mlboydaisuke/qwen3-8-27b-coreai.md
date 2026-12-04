# mlboydaisuke/Qwen3.8-27B-CoreAI

## Resumen

Qwen3.8-27B-CoreAI es la conversión a Apple Core AI del modelo denso de 27B de la generación Qwen3.8, publicada por el usuario mlboydaisuke el mismo día en que aparecieron los pesos originales. Core AI es el runtime de aprendizaje automático en dispositivo de Apple para iOS 27 y macOS 27, sucesor de Core ML: los modelos de PyTorch se exportan con `coreai-torch` a paquetes `.aimodel` que se ejecutan en la GPU o en el Neural Engine. Este repositorio distribuye el VLM completo (decodificador de texto más ruta de visión), un decodificador de texto en int4 y la propia cabeza MTP del checkpoint como par borrador para decodificación especulativa sin pérdida.

El modelo base es un transformer híbrido de 64 capas con una intercalación 3:1 entre mezcladores de atención lineal GatedDeltaNet y atención completa con puertas, cabeza de vocabulario desligada de 248 320 entradas y 262 144 tokens de contexto nativo. Es un modelo de razonamiento: la plantilla de chat abre un tramo de etiquetas think y la generación consume los primeros tokens pensando, por lo que hay que presupuestar `max-tokens` en consecuencia.

La relevancia de esta ficha es doble: por un lado documenta el primer port de la familia Qwen3.8 a Core AI, con cifras medidas de rendimiento en un M4 Max; por otro, es un caso poco habitual de despliegue en dispositivo de un modelo de 27B con visión y decodificación especulativa, algo que hasta ahora quedaba reservado a servidores con GPU dedicadas. El repositorio ocupa 134 GB y requiere macOS 27, ya que Core AI se distribuye con el sistema operativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: 64 capas con intercalación 3:1 de GatedDeltaNet (atención lineal, GVA 48v/16k) y atención completa con puertas (24 q / 4 KV, head_dim 256) |
| Parametros totales | 27B (el nombre del modelo lo indica; el desglose exacto no está disponible) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 262 144 tokens nativos |
| Tipos de cuantizacion | int8 (bloque 32 simétrico), int4 lineal, fp16 (torre de visión y decodificador VLM), bf16 (oráculo de referencia) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Paquetes `.aimodel` de Apple Core AI (exportados desde PyTorch con `coreai-torch`) |
| Cabeza de salida | Desligada, 248 320 entradas de vocabulario |
| Torre de visión | ViT de 458M parámetros |
| Cabeza MTP | 1 capa, estilo DeepSeek-V3 (`fc([emb|hidden]) → decoder layer → norm`, lm_head compartida) |
| Tamaño del repositorio | 134 GB |
| Runtime requerido | macOS 27 / iOS 27 (Core AI) |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El decodificador de texto es el grafo híbrido de Qwen3.5 ejecutado en modo denso: 64 capas que alternan mezcladores GatedDeltaNet de atención lineal con atención completa con puertas en proporción 3:1. La atención completa usa 24 cabezas de consulta y 4 de clave-valor con dimensión de cabeza 256, y la cabeza de salida está desligada del embedding con 248 320 entradas. El motor `coreai-pipelined` de Apple ejecuta la decodificación sin bucles, transportando los estados convolucionales y recurrentes del SSM como estados extra de forma fija. La ruta de visión añade una torre ViT de 458M parámetros y una variante del decodificador con entrada de embeddings que implementa mRoPE intercalado real.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni las etapas de alineación (RLHF/DPO) del modelo base Qwen3.8-27B. La innovación técnica destacable de este repositorio no está en el entrenamiento sino en el despliegue: el checkpoint incluye una cabeza MTP entrenada de una capa que aquí se reutiliza como borrador para decodificación especulativa. El bucle es sin pérdida por construcción, ya que los tokens borrador se verifican contra el grafo objetivo y el texto comprometido es idéntico byte a byte al greedy simple en todas las ejecuciones medidas. Tres paquetes cooperan: un verificador estático S=9 (1 token comprometido más 8 borradores, con logits por posición y el hidden de la última capa como salida), la cabeza MTP como borrador con estado S=1 y su propia KV de una capa, y los mismos pesos como grafo de repetición S=9.

## Capacidades

- Generación de texto y razonamiento: el modelo abre un tramo de etiquetas think en la plantilla de chat y dedica los primeros tokens a razonar antes de responder.
- Comprensión de imagen y texto: pipeline image-text-to-text con torre ViT de 458M y decodificador con mRoPE intercalado para secuencias mixtas de texto e imagen.
- Decodificación especulativa sin pérdida mediante la cabeza MTP del propio checkpoint, con salida byte-idéntica al greedy.
- Contexto largo nativo de 262 144 tokens, adecuado para documentos extensos y conversaciones multi-turno prolongadas.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Ejecución en dispositivo en Apple Silicon (GPU o Neural Engine) a través de Core AI.

## Casos de uso

- Asistente local con razonamiento en un Mac de gama alta: el paquete int4 de 18 GB cabe en la memoria unificada de un M4 Max de 128 GB y decodifica a 22,2 tok/s, lo que permite un asistente privado que no envía datos a la nube.
- Análisis de documentos largos: los 262 144 tokens de contexto nativo permiten procesar contratos, informes o bases de código completas en una sola pasada sin trocear.
- Descripción y razonamiento sobre imágenes en local: la ruta de visión procesa una imagen en 111 ms con la torre fp16 y el decodificador VLM precarga a 86,0 tok/s, adecuado para clasificar capturas, extraer datos de gráficos o responder preguntas sobre fotografías sin conexión.
- Generación de código asistida en el escritorio: con el par de decodificación especulativa se alcanzan 29,0 tok/s en código, un 31 % más que el greedy int4, lo que hace viable la autocompletación interactiva en el editor.
- Prototipado de aplicaciones iOS 27 y macOS 27: sirve como referencia para validar el pipeline de exportación `coreai.llm.export` y el motor `coreai-pipelined` antes de portar modelos propios.
- Investigación en decodificación especulativa: la combinación verificador S=9 más cabeza MTP permite reproducir y medir el comportamiento de un borrador entrenado del propio checkpoint con garantías de equivalencia byte a byte.
- Evaluación comparativa de runtimes: las cifras publicadas (15,7 tok/s int8 frente a 22,2 tok/s int4 y 29,0 tok/s con especulación) permiten contrastar Core AI con MLX bajo el mismo protocolo de medida.

## Benchmarks y rendimiento

Rendimiento medido en un M4 Max de 128 GB con macOS 27 beta (compilación 26A5353q) y `COREAI_CHUNK_THRESHOLD=1`:

| Paquete | Tamaño | Precarga (tok/s) | Decodificación (tok/s) | Numérica |
|---|---:|---:|---:|---|
| `qwen3_8_27b_decode_int8hu_block32_sym` (texto) | 28 GB | 16,2 | 15,7 | int8: 0 discrepancias confiadas frente al oráculo bf16 (control fp16 16/16) |
| `qwen3_8_27b_decode_int4lin` (texto, int4) | 18 GB | — | 22,2 | int4: 0 discrepancias confiadas; el único fallo es el mismo empate al filo de 0,061 de margen que en int8 |
| `qwen3_8_27b_verify_s9_int4lin_d4_hpost` (verificador) | 18 GB | — | 29,0 con especulación (código) | salida byte-idéntica al greedy |
| `qwen3_8_27b_mtp_s1_int8hu_block32_sym` (borrador) | 4,1 GB | — | — | cabeza MTP de 1 capa, int8 |
| `qwen3_8_27b_mtp_s9_int8hu_block32_sym` (repetición) | 4,1 GB | — | — | mismos pesos como grafo de repetición S=9 |
| `qwen3_8_27b_vision_fp16` (torre ViT) | 0,9 GB | — | 111 ms/imagen | cos ≥ 0,999996 frente a la torre fp32 de HF |
| `qwen3_8_27b_vl_decode_int8hu_block32_sym_pf16` (decodificador VLM) | 28 GB | 86,0 | 15,2 | 5/6 casos de la suite exactos a nivel de token, 140/144 tokens; el fallo es un empate de margen 0,055 |

Las puertas de cuantización eager (argmax de un solo paso forzado por profesor frente al oráculo bf16 de HF con regla de margen ≥ 0,1) dan int8 15/16 e int4 15/16, fallando solo el mismo empate al filo de 0,061; el control fp16 a plena precisión es 16/16. La suite de visión consta de 6 casos (3 imágenes COCO × 2 prompts gruesos, uno con texto antes de la imagen) contra el oráculo bf16 de HF, greedy a 24 tokens y cadena completa (preprocesado NumPy, torre, empalme de embeddings, decodificador); el control fp16 eager sobre secuencias mixtas texto+imagen es 32/32 exacto a nivel de token.

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM o memoria unificada estimada: 18 GB para el decodificador int4, 28 GB para int8 y para el decodificador VLM, más 0,9 GB de la torre de visión y 4,1 GB del borrador MTP.
- GPU recomendadas: Apple Silicon de gama alta; las cifras publicadas corresponden a un M4 Max con 128 GB de memoria unificada.
- No cabe en iPhone: 18 GB supera con holgura el techo de memoria del dispositivo. La torre de visión por sí sola cabría, pero no hay decodificador en dispositivo que la alimente, y no se han publicado cifras para iPhone porque no se midieron.
- El modelo completo se lee por cada token, por lo que el rendimiento está limitado por el ancho de banda de memoria por construcción.
- Opciones de despliegue: exclusivamente el runtime Core AI de Apple con el motor `coreai-pipelined`; requiere macOS 27 o iOS 27. No hay paquetes GGUF, safetensors ni compatibilidad con vLLM, llama.cpp, Ollama o TGI en este repositorio.
- Latencia y throughput: 15,7 tok/s en int8, 22,2 tok/s en int4 y 29,0 tok/s con especulación en código; precarga de 16,2 tok/s en texto y 86,0 tok/s en el decodificador VLM; 111 ms por imagen en la torre de visión.
- Nota sobre prefill del VLM: es 5 veces el del paquete de texto porque el decodificador VLM es un paquete multifunción `_pf16` con una función estática S=16 que trocea el prompt mientras la función principal (S=1) decodifica; los prompts de imagen rondan los 316 tokens. La primera subida fue `_pf32` (S=32) y, tras pasar la suite de 6 casos, colapsó en dos fotos reales por desbordamiento de fp16 en el escaneo GDN troceado, siendo sustituida el mismo día.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Decodificación medida | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Qwen3.8-27B-CoreAI (int4) | 27B densos | 262 144 | 22,2 tok/s (M4 Max) | Apache 2.0 | Core AI, macOS 27 |
| Qwen3.8-27B-CoreAI (int8) | 27B densos | 262 144 | 15,7 tok/s (M4 Max) | Apache 2.0 | Core AI, macOS 27 |
| Qwen3-8B 4-bit (Core AI) | 8B densos | no disponible | 94 tok/s (M4 Max GPU) | no disponible | Core AI, macOS 27 |
| Qwen3-8B 4-bit (MLX) | 8B densos | no disponible | 90 tok/s (mismo protocolo) | no disponible | MLX |
| Qwen/Qwen3.8-27B (original) | 27B densos | 262 144 | no disponible | no disponible | PyTorch/HF |

La comparación directa con el modelo base original no es posible en throughput porque no se han publicado cifras de inferencia para Qwen/Qwen3.8-27B en la información disponible. Frente a Qwen3-8B en Core AI, el modelo de 27B es aproximadamente 4,2 veces más lento en decodificación con int4 (22,2 frente a 94 tok/s), un coste coherente con su mayor tamaño y su naturaleza limitada por ancho de banda, a cambio de triplicar los parámetros y multiplicar por más de 30 la ventana de contexto.

## Limitaciones y advertencias

- Requiere macOS 27 o iOS 27: Core AI se distribuye con el sistema operativo y no hay retrocompatibilidad con versiones anteriores ni con Core ML.
- Exclusivo de Apple Silicon: no se puede desplegar en GPU NVIDIA, AMD ni en servidores x86 convencionales.
- No cabe en iPhone ni en iPad con memoria limitada; el objetivo realista son Mac de gama alta con memoria unificada abundante.
- Modelo de razonamiento: consume tokens en el tramo de etiquetas think antes de responder, lo que incrementa la latencia percibida y el coste en tokens si no se ajusta `max-tokens`.
- Riesgo de alucinación: no se han publicado evaluaciones de veracidad ni de sesgos en la información disponible.
- Idiomas soportados no documentados en esta ficha; conviene validar el comportamiento en castellano antes de usarlo en producción.
- Soporte de tool calling y de agentes no documentado; no debe asumirse sin verificación empírica.
- Cuantización con empates al filo: tanto int8 como int4 presentan un único fallo en la puerta de 16 casos con margen de 0,061, y el decodificador VLM falla un caso de la suite con margen de 0,055; son discrepancias en empates casi exactos, pero conviene tenerlas en cuenta en tareas sensibles a un solo token.
- El paquete `_pf32` original del VLM se retiró por desbordamiento de fp16 en el escaneo GDN troceado; si se reutilizan configuraciones de troceado distintas de las publicadas, hay que repetir la validación.
- Licencia Apache 2.0 en el repositorio del port, pero la licencia del modelo base Qwen/Qwen3.8-27B no se detalla en la información disponible; verificar antes de uso comercial.
- Repositorio de 134 GB: la descarga y el almacenamiento requieren planificación de disco.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/mlboydaisuke/Qwen3.8-27B-CoreAI
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Código de conversión, puertas y base de conocimiento: https://github.com/john-rocky/coreai-model-zoo
- Directorio de la ficha del modelo en el zoo (transcripción del motor): https://github.com/john-rocky/coreai-model-zoo/tree/main/models/qwen3.8-27b
- Benchmark de LLM en Apple Silicon: https://github.com/john-rocky/apple-silicon-llm-bench
- Leaderboard de LLM en dispositivo DeviceMark: https://devicemark.github.io/
