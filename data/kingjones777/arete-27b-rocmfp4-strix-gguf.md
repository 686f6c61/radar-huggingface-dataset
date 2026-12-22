# kingjones777/Arete-27B-ROCmFP4-STRIX-GGUF

## Resumen

Arete-27B-ROCmFP4-STRIX-GGUF es una cuantizacion de 4 bits en formato GGUF del modelo NousResearch/Arete-27B (un fine-tune de Qwen3.8-27B, con 26.895.998.464 parametros y 64 capas), publicada por el usuario kingjones777. Su proposito no es generar un modelo nuevo, sino ofrecer una version optimizada para ejecutarse en GPUs AMD mediante el formato ROCmFP4 (tipos ggml 100-106) y el runtime Super ROC, con especial atencion al chip Strix Halo (Ryzen AI Max+ 395, Radeon 8060S, gfx1151).

El paquete incluye el GGUF principal cuantizado a 4,50 bits por peso (14.416,30 MiB, frente a los 51.305,09 MiB del BF16 original) mas dos ficheros de rutas de prefill de 4 bits (`.a4w` y `.a4r`) que aceleran el procesamiento de prompts en el motor Super ROC. La capa de salida y los embeddings de tokens se mantienen en Q6_K para preservar calidad, y la cuantizacion se ha guiado con una importance matrix de 531 chunks x 512 tokens.

Es relevante ahora porque demuestra que un modelo de ~27B puede ejecutarse en hardware AMD de consumo con memoria unificada (128 GB en el caso de Strix Halo) a velocidades utiles (hasta 840 tok/s de prefill y 35 tok/s de generacion en los datos publicados), algo que hasta hace poco requeria GPUs de datacenter. La licencia Apache-2.0 del modelo base facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso basado en Qwen3.8-27B (tipo ggml `qwen35`), 64 bloques, vocabulario 248.320, 851 tensores |
| Parametros totales | 26.895.998.464 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 131.072 tokens (segun el comando de servicio publicado) |
| Tipos de cuantizacion | Q4_0_ROCMFP4_STRIX (tipo ggml 105, 4,50 BPW) con output y token embedding en Q6_K; rutas de prefill int4 en `.a4w` y `.a4r` |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (requiere runtime compatible con ROCmFP4, tipos ggml 100-106) |

## Arquitectura y entrenamiento

El modelo base es NousResearch/Arete-27B, presentado en la model card como un fine-tune de Qwen3.8-27B con arquitectura transformer densa de 64 capas y sin tensores `nextn`/MTP en el fichero. El proceso de cuantizacion parte de los safetensors BF16 del modelo base, convertidos a un GGUF BF16 unico de 26.895.998.464 parametros y 851 tensores. La cuantizacion se realizo con `llama-quantize` usando una importance matrix calculada sobre 531 chunks de 512 tokens de texto de calibracion agentico (497 entradas de imatrix), con `output.weight` y `token_embd.weight` en Q6_K.

La innovacion tecnica principal es el formato ROCmFP4 y las rutas de prefill de 4 bits del runtime Super ROC. Los ficheros `.a4w` y `.a4r` contienen escalas de columna y escalas rotadas para `ffn_down` (bloque 256), generadas a partir de los propios pesos BF16 del modelo. El autor advierte que estas rutas pertenecen exclusivamente a este GGUF: el motor comprueba numero de capas y anchura, pero usarlas con otro fichero de 27B cargaria y produciria respuestas incorrectas. Para decodificacion especulativa se recomienda el drafter `Qwen3.8-27B-DFlash2-Q4_K_M.gguf` (no incluido en el repositorio).

## Capacidades

- Generacion de texto conversacional en ingles (el smoke test de la model card muestra respuestas correctas a preguntas factuales como la capital de Australia).
- Tool calling / function calling: la prueba publicada devuelve `get_weather({"city":"Paris"})` con `finish_reason=tool_calls`.
- Razonamiento de multiples pasos y flujos agenticos, segun el texto de calibracion agentico usado para la imatrix y las etiquetas del modelo (`conversational`, `endpoints_compatible`).
- Reutilizacion de cache de prompt: en el smoke test se reutilizaron 1.513/1.513 tokens en un prefijo de 1.513 tokens y 1.572/1.592 en el turno siguiente.
- Decodificacion especulativa mediante el drafter DFlash2 (hasta 286/646 tokens aceptados en el prompt de 1.566 tokens).
- Capacidades multilingues: no disponible.
- Vision, audio u otras modalidades: no disponibles.

## Casos de uso

- Asistente conversacional local en estaciones de trabajo AMD: el modelo puede mantener conversaciones multi-turno con contexto de hasta 131.072 tokens y reutilizacion de cache de prompt, lo que reduce el coste de los turnos sucesivos en un asistente de escritorio.
- Agentes con tool calling en entornos de desarrollo: la capacidad demostrada de emitir llamadas a funciones estructuradas (`get_weather`) permite integrarlo en flujos agenticos que consulten APIs o ejecuten herramientas locales.
- Generacion de codigo en local: el autor publica 56,87 tok/s en generacion de codigo sobre Strix Halo, adecuado para autocompletado y generacion de fragmentos en IDE sin depender de la nube.
- Procesamiento de documentos largos: con 131.072 tokens de contexto y 840 tok/s de prefill en prompts de 13.384 tokens, es viable resumir o extraer informacion de contratos, informes o bases de codigo extensas.
- Inferencia privada en hardware de consumo AMD: al ejecutarse en un Ryzen AI Max+ 395 con 128 GB de memoria unificada, permite desplegar un modelo de 27B sin GPU de datacenter, util para entornos con requisitos de soberania de datos.
- Evaluacion y prototipado de cuantizaciones ROCmFP4: el paquete incluye rutas de prefill y datos de perplejidad que sirven para validar el runtime Super ROC y comparar calidad frente a Q8_0.
- Servicio compatible con endpoints: la etiqueta `endpoints_compatible` y el comando `superroc serve llm` permiten exponer el modelo como API compatible con clientes de chat.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor publica datos de perplejidad y velocidad:

| Metrica | Resultado |
|---|---|
| Perplejidad Q8_0 de referencia (no distribuido) | 4,79726 (1,000x) |
| Perplejidad STRIX, ruta desactivada | 4,87744 (1,0167x) |
| Perplejidad STRIX, ruta de cinco tensores activada | 4,88189 (1,0176x) |
| Perplejidad STRIX, ruta + down rotado + attention VW plegada | 4,90393 (1,0222x) |
| Umbral de calidad 1,02x Q8_0 | 4,89321 |

| Medicion de velocidad (Ryzen AI Max+ 395, 128 GB, ROCm 7.2.4) | Resultado |
|---|---|
| Prefill, prompt de 1.566 tokens | 457,0 tok/s |
| Generacion tras ese prompt (hasta 256 tokens) | 35,0 tok/s |
| Tokens de draft aceptados (prompt de 1.566) | 286 / 646 |
| Prefill, prompt de 13.384 tokens | 840,05 tok/s |
| Generacion tras ese prompt | 26,1 tok/s |
| Tokens de draft aceptados (prompt de 13.384) | 230 / 638 |
| Prefill, prompt de 26.821 tokens | 775,8 tok/s |
| Generacion tras ese prompt | 21,4 tok/s |
| Tokens de draft aceptados (prompt de 26.821) | 220 / 676 |
| Generacion de codigo, 6 prompts, hasta 256 tokens | 56,87 tok/s |

## Requisitos de hardware

- VRAM/memoria: el GGUF principal ocupa 15.127.583.872 bytes (~14,1 GiB); con las rutas `.a4w` (8,04 GiB) y `.a4r` (2,68 GiB) el conjunto completo ronda los 25 GiB. En Strix Halo se usa memoria unificada de 128 GB.
- GPU objetivo principal: AMD Ryzen AI Max+ 395 con Radeon 8060S (gfx1151), chip para el que Super ROC esta ajustado.
- GPUs AMD adicionales (vista previa): RDNA 3 (gfx1100, gfx1101, gfx1102, gfx1103), otras RDNA 3.5 (gfx1150, gfx1152) y RDNA 4 (gfx1200, gfx1201) mediante el build AMD Preview 1; sin velocidades publicadas.
- Si la GPU tiene menos memoria que el modelo, el motor puede mantener algunas capas en memoria de sistema a menor velocidad.
- No se menciona compatibilidad con GPUs NVIDIA ni con llama.cpp estandar: el autor indica explicitamente que llama.cpp de serie rechaza estos tipos de tensor.
- Despliegue: runtime Super ROC (`superroc serve llm`) con ROCm 7.2.4 y `LD_LIBRARY_PATH` apuntando a las librerias de ROCm; decodificacion especulativa con drafter DFlash2 y `--prompt-lookup`.
- Configuracion recomendada: `--context 131072 --think off -t 0 --presence-penalty 0`, con las variables `SUPERROC_ATTN_FOLDED=1`, `SUPERROC_ATTN_VW=1`, `SUPERROC_INT4_WEIGHTS`, `SUPERROC_INT4_TENSORS=ffn_gate,ffn_up,attn_gate,attn_q,attn_qkv`, `SUPERROC_INT4_DOWN_WEIGHTS` y `SUPERROC_INT4_DOWN_ROT=256`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Arete-27B-ROCmFP4-STRIX-GGUF | 26,9B | 131.072 | GGUF ROCmFP4 4,50 BPW + rutas int4 | Apache-2.0 | Hugging Face (545 descargas) |
| NousResearch/Arete-27B (base) | 26,9B | no disponible | safetensors BF16 | Apache-2.0 | Hugging Face |
| Qwen3.8-27B (modelo origen) | ~27B | no disponible | safetensors / GGUF | no disponible | Hugging Face |
| Qwen3.8-27B-DFlash2-Q4_K_M (drafter) | no disponible | no disponible | GGUF Q4_K_M | no disponible | Hugging Face (z-lab) |

## Limitaciones y advertencias

- Requiere un runtime que cargue ROCmFP4 (tipos ggml 100-106). llama.cpp estandar rechaza estos tensores, por lo que no es un GGUF portable a cualquier herramienta.
- Las rutas `.a4w` y `.a4r` solo son validas para este GGUF concreto; usarlas con otro modelo de 27B cargara pero producira respuestas incorrectas.
- El modelo base tiene 64 capas y no incluye tensores `nextn`/MTP; la decodificacion especulativa depende de un drafter externo (DFlash2) que no esta en el repositorio.
- La perplejidad empeora un 2,22% frente a Q8_0 con el stack completo activado; la ruta de cinco tensores sola se queda en 1,0176x.
- Las velocidades publicadas corresponden exclusivamente a Strix Halo (gfx1151); para otras GPUs AMD no hay datos y el rendimiento puede ser menor, especialmente si parte del modelo reside en memoria de sistema.
- El modelo esta orientado a texto; no se documentan capacidades de vision, audio ni idiomas distintos del ingles.
- La calibracion de la imatrix procede de texto agentico, por lo que la calidad en otros dominios (por ejemplo, literatura o matematicas avanzadas) no esta verificada.
- La configuracion de servicio desactiva el modo de razonamiento (`--think off`) y fija `--presence-penalty 0`; otros ajustes no han sido evaluados por el autor.
- Riesgo de alucinacion y sesgos: no se han publicado evaluaciones especificas; son los heredados del modelo base y del corpus de entrenamiento de Qwen3.8-27B.
- No se publican datos de idiomas soportados ni de evaluaciones de seguridad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kingjones777/Arete-27B-ROCmFP4-STRIX-GGUF
- Modelo base: https://huggingface.co/NousResearch/Arete-27B
- Drafter DFlash2: https://huggingface.co/z-lab/Qwen3.8-27B-DFlash2-GGUF
- Runtime Super ROC (release AMD Preview 1): https://github.com/kingjones30/superroc/releases/tag/amd-preview-1
- Repositorio Super ROC: https://github.com/kingjones30/superroc
- Issue de compatibilidad AMD: https://github.com/kingjones30/superroc/issues/4
