# Harsha001/Drama-3-ROCmFPX-GGUF

## Resumen

Drama 3 es un modelo de texto a voz (TTS) desarrollado por Fish Audio, con arquitectura de mezcla de expertos (MoE) de 35.000 millones de parámetros totales y 3.000 millones activos. Genera voz en 83 idiomas, con soporte para un único hablante o escenas de hasta 16 hablantes, e incluye indicaciones en el texto como `[laughs]` para controlar la expresividad. Cada fichero de esta publicación contiene el modelo completo, su decodificador de audio y el códec de 44,1 kHz.

Esta ficha cubre la cuantización comunitaria **Drama-3-ROCmFPX-GGUF** de Harsha001, que convierte los pesos finales de `fishaudio/drama-3` (revisión `78e5ab7`, del 29 de octubre de 2026) a los tipos de peso ROCmFPX para su uso en `speech.cpp`. Los ficheros van desde 20,1 GB (Q4_0_ROCMFP4) hasta 37,4 GB (Q8_0_ROCMFPX), con tasas de error de caracteres (CER) entre el 1,18 % y el 1,94 %, dentro del ruido de la referencia F16 (1,44 %).

Es relevante ahora porque permite ejecutar un TTS MoE de 35B en GPUs AMD mediante kernels ROCm específicos y en CPU ARM mediante código portable, algo que las cuantizaciones estándar de ggml no ofrecen: el Q4_K de stock obtiene un CER del 2,26 % frente al 1,18 % del Q4_0_ROCMFP4 recomendado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) sobre transformer, con decodificador de audio y codec integrados a 44,1 kHz |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (3B) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | ROCmFPX (Q8_0_ROCMFPX, Q6_0_ROCMFPX), ROCmFP4 (Q4_0_ROCMFP4, Q4_0_ROCMFP4_FAST), ROCmI4 (Q4_0_ROCMI4); escalas de tensor por matriz; embeddings en Q8_0 estándar |
| Idiomas soportados | 83 idiomas (según la model card del modelo base) |
| Licencia | Fish Audio Community License 1.0 |
| Formato de pesos | GGUF (requiere fork ROCmFPX de ggml y parche `speechcpp-rocmfpx.patch`) |

## Arquitectura y entrenamiento

Drama 3 es un modelo de mezcla de expertos con 35.000 millones de parámetros totales y 3.000 millones activos por token. Cada fichero GGUF empaqueta el modelo completo, su decodificador de audio y el códec de 44,1 kHz, de modo que la inferencia TTS no requiere componentes externos. La conversión se realizó con `reference/drama3/convert.py` de speech.cpp v0.8.10, fijado a la revisión final `78e5ab7`, descomprimiendo los expertos FP8 como hace fish-speech, para producir primero un GGUF F32 de 143 GB.

La innovación técnica principal de esta cuantización son las **escalas de tensor**: los pesos de experto de Drama 3 son tan pequeños que sus bloques tocan el límite inferior de las escalas ROCmFPX, lo que costaba unos 4 bits de precisión al tipo de 8 bits en los ficheros del 20 de octubre. La versión final multiplica cada matriz de pesos (cada experto de una matriz MoE) por una potencia de dos antes de cuantizar y guarda la inversa en un tensor `<name>.scale` que speech.cpp aplica tras el producto matricial, el mismo esquema que `LLAMA_ROCMFPX_TENSOR_SCALE=1` en el fork de llama.cpp. Las tablas de búsqueda leídas por filas (embeddings de tokens y de codebook) se almacenan como Q8_0 estándar. Los detalles de entrenamiento del modelo base (tokens, composición del dataset, RLHF/DPO) no están disponibles en la información proporcionada.

## Capacidades

- Síntesis de voz (TTS) en 83 idiomas a 44,1 kHz mediante códec integrado.
- Generación de voz de un único hablante o de una escena de hasta 16 hablantes.
- Control de expresividad mediante indicaciones en el texto, como `[laughs]`.
- Modo sin voz de referencia (`--voice none`) para generación desde cero.
- Inferencia con semillas controlables (los benchmarks usan semillas 1 y 2).
- Ejecución en CPU ARM portable (tipos ROCmFPX) y en GPU AMD mediante kernels ROCm dedicados.
- No dispone de tool calling, function calling ni capacidades de agente: es un modelo exclusivamente TTS.

## Casos de uso

- **Audiolibros y narración multi-hablante**: el modelo puede generar escenas de hasta 16 hablantes distintos con un solo fichero GGUF de 20-37 GB, lo que permite producir diálogos narrados sin cambiar de modelo ni de pipeline entre personajes.
- **Doblaje y localización**: con soporte para 83 idiomas, se puede sintetizar la misma línea en varios idiomas manteniendo el códec de 44,1 kHz, adecuado para vídeo y publicidad.
- **Investigación en TTS sobre hardware AMD**: el fichero Q4_0_ROCMFP4 (21,1 GB) está pensado para GPUs AMD con kernels ROCm, lo que permite evaluar un MoE de 35B en estaciones con Radeon o aceleradores AMD sin depender de CUDA.
- **Prototipado en CPU ARM (DGX Spark y similares)**: los tipos ROCmFPX tienen código CPU portable; el Q8_0 alcanza 0,39x tiempo real en la CPU ARM de 20 núcleos de la máquina de pruebas, suficiente para generar muestras de calidad de referencia en investigación.
- **Generación expresiva con indicaciones**: el soporte de marcas como `[laughs]` en el texto permite crear contenido de entretenimiento (podcasts, vídeos cortos) con control fino de la prosodia sin modelos auxiliares.
- **Evaluación de cuantizaciones**: la tabla de CER/WER por fichero y semilla sirve como referencia reproducible para comparar tipos de cuantización ROCmFPX frente a Q4_K estándar (2,26 % CER) en tareas TTS.
- **Integración en pipelines de speech.cpp**: el parche `speechcpp-rocmfpx.patch` para speech.cpp v0.8.10 permite compilar un binario que carga estos GGUF directamente, útil para servicios de voz autoalojados en investigación.

## Benchmarks y rendimiento

Cada fichero pronunció las mismas 20 frases en inglés (unos 110 s de habla) con `--voice none` en las semillas 1 y 2. La transcripción se hizo con Qwen3-ASR 1.7B y se midió CER/WER frente al texto original (media de las dos semillas; menor es mejor). La referencia es el fichero F16, que no se publica porque el F32 no cabe en la memoria de la máquina de pruebas. Diferencias de un punto o menos entre ficheros son ruido.

| Fichero | Tamano | CER | WER | CER por semilla | Velocidad en CPU de pruebas |
|---|---:|---:|---:|---|---:|
| F16 (referencia, no publicado) | 71,6 GB | 1,44 % | 1,66 % | 1,90 / 0,98 | 0,10x tiempo real |
| `Drama-35B-A3B-v3-Q8_0_ROCMFPX.gguf` | 37,4 GB | 1,94 % | 1,85 % | 2,89 / 0,98 | 0,39x tiempo real |
| `Drama-35B-A3B-v3-Q6_K_ROCMFPX.gguf` | 29,8 GB | 1,31 % | 1,48 % | 1,64 / 0,98 | 0,02x tiempo real |
| `Drama-35B-A3B-v3-Q4_0_ROCMFP4.gguf` | 21,1 GB | 1,18 % | 1,29 % | 0,98 / 1,38 | 0,20x tiempo real |
| `Drama-35B-A3B-v3-Q4_0_ROCMFP4_FAST.gguf` | 20,1 GB | 1,84 % | 2,03 % | 1,71 / 1,97 | 0,10x tiempo real |
| `Drama-35B-A3B-v3-Q4_0_ROCMI4.gguf` | 20,1 GB | 1,50 % | 1,66 % | 0,98 / 2,03 | 0,10x tiempo real |
| Q4_K (ggml estándar, solo línea base) | 20,8 GB | 2,26 % | 2,58 % | 3,54 / 0,98 | 0,49x tiempo real |

Todos los ficheros publicados quedan dentro del ruido del F16. El recomendado para GPU AMD es `Q4_0_ROCMFP4`. La velocidad se midió en la CPU ARM de 20 núcleos de una NVIDIA DGX Spark; el tipo de 6 bits no tiene ruta ARM rápida y por eso es muy lento allí. **Los ficheros no se han probado todavía en hardware AMD**, según indica el autor. El nombre `Q6_K_ROCMFPX` es solo para que Hugging Face lo liste como cuantización de 6 bits: sus pesos son del tipo `Q6_0_ROCMFPX`, no un Q6_K estándar de llama.cpp.

## Requisitos de hardware

- **VRAM/RAM estimada**: el fichero Q4_0_ROCMFP4 ocupa 21,1 GB en disco y debe caber íntegro en memoria junto con el contexto y el decodificador de audio; el Q8_0 requiere 37,4 GB. La referencia F16 (71,6 GB) no cupo en la máquina de pruebas.
- **GPU recomendadas**: el autor apunta a GPUs AMD con kernels ROCm dedicados (etiqueta `strix-halo` en el repositorio). No hay datos de rendimiento publicados para modelos concretos de GPU.
- **GPU de consumo**: no confirmado. El Q4_0_ROCMFP4 (21,1 GB) es el candidato más plausible para GPUs de consumo con 24 GB o más, pero el autor no ha probado los ficheros en hardware AMD.
- **CPU**: los tipos ROCmFPX tienen código CPU portable; en la CPU ARM de 20 núcleos de la DGX Spark se midieron 0,02x-0,39x tiempo real según el fichero.
- **Opciones de despliegue**: exclusivamente `speech.cpp` v0.8.10 compilado contra el fork ROCmFPX de ggml con el parche `speechcpp-rocmfpx.patch` de este repositorio. llama.cpp, LM Studio, Ollama y speech.cpp sin parche no pueden cargar estos ficheros.
- **Latencia y throughput**: solo se conocen las cifras de velocidad en CPU de la tabla de benchmarks; no hay datos de latencia en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Drama 3 (ROCmFPX GGUF, esta ficha) | 35B totales / 3B activos | No disponible | CER 1,18-1,94 % en inglés (20 frases) | Fish Audio Community License 1.0 | GGUF para speech.cpp con fork ROCmFPX |
| Drama 3 original (`fishaudio/drama-3`) | 35B totales / 3B activos | No disponible | Referencia F16: CER 1,44 % | Fish Audio Community License 1.0 | Pesos originales en Hugging Face |
| Q4_K estándar de Drama 3 (línea base del autor) | 35B totales / 3B activos | No disponible | CER 2,26 %, WER 2,58 % | Fish Audio Community License 1.0 | GGUF para ggml estándar |

No se dispone de datos de otros modelos TTS comparables en la información proporcionada.

## Limitaciones y advertencias

- **Compatibilidad muy restringida**: los ficheros solo funcionan en speech.cpp compilado contra el fork ROCmFPX de ggml con el parche del repositorio; llama.cpp, LM Studio, Ollama y speech.cpp estándar no los cargan.
- **Sin probar en AMD**: el autor indica explícitamente que los ficheros no se han probado en hardware AMD; solo hay mediciones en CPU ARM.
- **Licencia restrictiva**: Fish Audio Community License 1.0 permite uso gratuito en investigación y no comercial, uso comercial solo con ingresos anuales inferiores a 500.000 USD, y prohíbe servicios alojados de voz o clonación de voz sin acuerdo separado.
- **Clonación de voz**: no se debe imitar la voz de una persona real sin su consentimiento.
- **Riesgo de alucinación**: el CER/WER medido (1,18-1,94 % en inglés) implica errores de pronunciación o transcripción ocasionales, que pueden aumentar en otros idiomas no evaluados.
- **Idiomas**: aunque el modelo base declara 83 idiomas, los benchmarks solo cubren inglés; no hay datos de calidad en el resto.
- **Calidad dependiente de la semilla**: el mismo fichero varía alrededor de un punto de CER entre semillas, por lo que diferencias pequeñas entre cuantizaciones no son significativas.
- **No es un modelo de propósito general**: no tiene tool calling, razonamiento ni capacidades de agente; es exclusivamente TTS.
- **Independencia**: el repositorio no está hecho, patrocinado ni respaldado por Fish Audio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Harsha001/Drama-3-ROCmFPX-GGUF
- Modelo base: https://huggingface.co/fishaudio/drama-3
- ROCmFPX (repositorio del autor): https://github.com/HarshaVardhan3002/ROCmFPX
- speech.cpp: https://github.com/nyosegawa/speech.cpp
- Qwen3-ASR 1.7B (transcriptor usado en los benchmarks): https://huggingface.co/Qwen/Qwen3-ASR-1.7B
- Licencia: https://huggingface.co/Harsha001/Drama-3-ROCmFPX-GGUF/blob/main/LICENSE
- Otro modelo del autor mencionado en la model card: https://huggingface.co/Harsha001/DeepSeek-V4.1-Flash-1214-Uncensored-1-DGX-StrixHalo-GGUF
