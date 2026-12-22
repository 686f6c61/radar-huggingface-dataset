# kingjones777/Ornith-1.5-9B-Abliterated-ROCmFP4-GGUF

## Resumen

Ornith-1.5-9B-Abliterated-ROCmFP4-GGUF es un paquete de cuantizaciones GGUF en formato ROCmFP4/ROCmFPX del modelo Ornith-1.5-9B-Abliterated, publicado por el usuario kingjones777. El modelo original es de ornith-ai, la version "abliterated" (eliminacion de rechazos) y la conversion a GGUF son obra de PocketAI Model Lab, y este repositorio anade unicamente la escalera de cuantizacion ROCmFP4/ROCmFPX, un binario de doble backend (HIP/ROCm y Vulkan) y las mediciones de rendimiento.

Se trata de un modelo denso de 8.953.803.264 parametros (unos 9B) con capacidad multimodal image-text-to-text, disenado para ejecutarse en GPUs integradas AMD Strix Halo (Ryzen AI Max+ 395, arquitectura gfx1151, Radeon 8060S). Su relevancia radica en que demuestra inferencia local de calidad con cuantizaciones de 4 bits (archivos de 4,72 a 5,19 GiB) sobre hardware de consumo sin GPU discreta, con un contexto declarado de 131.072 tokens y velocidades de generacion de hasta 42,64 tok/s.

El repositorio incluye siete ficheros GGUF (seis niveles de cuantizacion mas el proyector de vision F16) y publica mediciones de perplejidad en wikitext-2 y de velocidad por nivel, lo que permite elegir el fichero segun el compromiso calidad/velocidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Densa, multimodal image-text-to-text (familia Ornith; arquitectura interna no disponible) |
| Parametros totales | 8.953.803.264 (~9B) |
| Parametros activos | no disponible (modelo denso) |
| Longitud de contexto | 131.072 tokens (contexto cargado en las mediciones; configurado con `-c 131072` en Super Roc y `-c 32768` en el ejemplo de llama-server) |
| Tipos de cuantizacion | ROCmFP4 (Q4_0_STRIX_LEAN, Q4_0_FAST, Q4_0_COHERENT) y ROCmFPX (Q8_0_AGENT, Q8_0, Q6_0_AGENT); proyector de vision en F16 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (ftypes 102, 103, 106, 111, 114, 115) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo base Ornith-1.5-9B, mas alla de tratarse de un modelo denso de ~9B con capacidad multimodal (entrada de imagen y texto) y soporte de modo de razonamiento opcional mediante etiquetas think. El repositorio aporta el proyector de vision en F16 (`mmproj-Ornith-1.5-9B-Abliterated-F16.gguf`, 0,86 GiB), que es el componente necesario para procesar imagenes y funciona con todos los niveles de cuantizacion.

Los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF/DPO) no estan disponibles en la informacion proporcionada. La variante "Abliterated" implica una modificacion de los pesos orientada a eliminar los rechazos del modelo, realizada por PocketAI Model Lab; no se documenta el metodo exacto. La innovacion tecnica de este repositorio concreto es la escalera de cuantizacion ROCmFP4/ROCmFPX y el binario unico que soporta los backends HIP (ROCm) y Vulkan seleccionables en tiempo de ejecucion mediante el flag `-dev`, sin recompilacion.

## Capacidades

- Generacion de texto conversacional multi-turno (pipeline `conversational`, compatible con endpoints).
- Razonamiento con modo de pensamiento opcional: activable por peticion con `chat_template_kwargs.enable_thinking`; en el ejemplo de lanzamiento aparece desactivado (`--think off`).
- Generacion de codigo: la model card reporta 43,0 tok/s en una media de dos prompts de codigo.
- Tool calling / function calling: medido con 7/8 llamadas correctas en modo requerido y 7/8 en modo automatico.
- Agentes y razonamiento multi-paso: hay un nivel de cuantizacion especificamente orientado a agentes (`Q8_0_ROCMFPX_AGENT`).
- Capacidad multimodal image-text-to-text: el modelo base acepta imagenes con el proyector F16; no obstante, la model card indica que la vision no esta soportada por el build medido de Super Roc 0.20.0 ("Vision: unsupported by this build").
- Cache de prompt: en la medicion del segundo turno, 6962 de 6986 tokens de prompt se sirvieron desde cache.
- Capacidades multilingues: no disponible.

## Casos de uso

- Asistente conversacional local en un Ryzen AI Max+ 395: el modelo cabe en 4,72-5,19 GiB en sus niveles de 4 bits, dejando memoria libre para el sistema, y sostiene conversaciones multi-turno con contexto de hasta 131.072 tokens, con cache de prompt que reduce el coste del segundo turno a unos pocos cientos de tokens nuevos.
- Agente con tool calling en flujos automatizados: con 7/8 llamadas correctas en las pruebas del autor, es adecuado para agentes que invocan funciones de forma encadenada sobre hardware integrado; para maximizar calidad se recomienda el nivel `Q8_0_ROCMFPX_AGENT`.
- Asistencia a la programacion en local: genera codigo a ~43 tok/s en Strix Halo, suficiente para autocompletado y generacion de funciones en un IDE sin depender de la nube.
- Despliegue de servicio compatible con API de OpenAI: el ejemplo de Super Roc expone `superroc serve --host 127.0.0.1 --port 8080` con `--served-model-name`, y el tag `endpoints_compatible` indica compatibilidad con clientes de endpoints, lo que permite sustituir un endpoint remoto por uno local.
- Integracion en Lemonade: la model card documenta `lemonade pull` y `lemonade chat` sobre el binario ROCm de Super Roc, pensado para estaciones de trabajo con GPU AMD integrada.
- Evaluacion de cuantizaciones en investigacion: el repositorio publica perplejidad en wikitext-2 (100 chunks) y velocidades por nivel, lo que sirve como banco de pruebas para estudiar el impacto de cuantizaciones FP4/FPX en modelos densos de 9B frente a MoE.
- Inferencia multimodal con el proyector F16: cuando el runtime lo soporte, el mismo fichero GGUF puede procesar imagenes junto con texto (etiqueta `image-text-to-text`), util para clasificacion o descripcion de imagenes en local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card si publica mediciones propias de calidad (perplejidad en wikitext-2, 100 chunks) y de velocidad en Ryzen AI Max+ 395 (128 GB, Super Roc 0.20.0, una peticion a la vez, medido el 2026-11-23):

| Fichero | ftype | Tamano | PPL (wikitext-2) |
|---|---|---|---|
| Q4_0_ROCMFP4_STRIX_LEAN | 106 | 4,89 GiB | 9,4313 |
| Q4_0_ROCMFP4_FAST | 103 | 4,72 GiB | 9,4571 |
| Q4_0_ROCMFP4_COHERENT | 102 | 5,19 GiB | 9,4576 |
| Q8_0_ROCMFPX_AGENT | 115 | 8,77 GiB | 9,4163 |
| Q8_0_ROCMFPX | 111 | 8,64 GiB | 9,4559 |
| Q6_0_ROCMFPX_AGENT | 114 | 7,88 GiB | 9,5850 |

Metricas de ejecucion (nivel de referencia, Super Roc 0.20.0):

| Metrica | Valor |
|---|---|
| Tiempo de carga | 7 s |
| Prompt tok/s (p1k) | 1937,8 |
| Prompt tok/s (p8k) | 2026,9 |
| Generacion tok/s (p1k) | 42,64 |
| Generacion tok/s (p8k) | 39,35 |
| Generacion de codigo tok/s | 43,0 |
| Tool calls (requerido / automatico) | 7/8 / 7/8 |
| Cache de prompt turno 2 | 6962 / 6986 tokens |
| Contexto cargado | 131.072 tokens |
| Vision | no soportada por este build |
| Drafter | desactivado |

Observaciones del autor sobre el rendimiento: en este modelo denso de 9B los backends HIP y Vulkan estan dentro de ~1 % en los niveles de 4 bits, y la diferencia relevante esta entre niveles; el nivel Q6_0_ROCMFPX_AGENT es peor en todos los ejes (24,4 tok/s frente a ~35,5 tok/s, 7,88 GiB frente a ~4,9 GiB y peor perplejidad) y es el unico donde Vulkan pierde claramente frente a ROCm (21,1 frente a 24,4 tok/s, -13,6 %). El autor advierte explicitamente de no extrapolar rankings de backend entre arquitecturas (en su hermano MoE de 35B el backend pesaba ~10 veces mas que el nivel).

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: 4,72 GiB (Q4_0_FAST), 4,89 GiB (Q4_0_STRIX_LEAN), 5,19 GiB (Q4_0_COHERENT), 7,88 GiB (Q6_0_AGENT), 8,64 GiB (Q8_0), 8,77 GiB (Q8_0_AGENT); anadir 0,86 GiB del proyector de vision F16 si se usan imagenes. El repo completo ocupa 44,0 GB.
- GPU objetivo: AMD Strix Halo (Ryzen AI Max+ 395, gfx1151, Radeon 8060S) con 128 GB, donde se han medido los datos publicados.
- Build previo para otras GPU AMD: RDNA 3 (gfx1100, gfx1101, gfx1102, gfx1103), otras RDNA 3.5 (gfx1150, gfx1152) y RDNA 4 (gfx1200, gfx1201) mediante "AMD Preview 1"; sin velocidades publicadas para esos chips. Si la GPU tiene menos memoria que el modelo, algunas capas pueden residir en memoria del sistema a menor velocidad.
- GPU NVIDIA/consumer: no disponible; el repositorio esta orientado a ROCm y Vulkan sobre AMD.
- Opciones de despliegue: Super Roc (motor de inferencia local para Strix Halo, con servidor compatible con API OpenAI), llama.cpp/llama-server con backend ROCm o Vulkan (`-dev ROCm0` o `-dev Vulkan0`, mismo fichero), y Lemonade mediante `lemonade config set llamacpp.rocm_bin` y `lemonade pull`.
- Latencia y throughput medidos: carga en 7 s; prompt processing de 1937,8 tok/s (p1k) a 2026,9 tok/s (p8k); generacion de 42,64 tok/s (p1k) a 39,35 tok/s (p8k); codigo a 43,0 tok/s. En el nivel Q6, generacion de 24,4 tok/s en ROCm y 21,1 tok/s en Vulkan.
- Parametros de ejecucion recomendados en la card: `-fa on -ngl 999 -fit off -np 1 -ctk q8_0 -ctv q8_0 -c 32768 -b 8192 -ub 2048 -t 4 --repeat-penalty 1.05 --repeat-last-n 256`.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos en la informacion disponible. La unica comparacion interna documentada es entre los propios niveles de cuantizacion del repositorio y con el "hermano MoE de 35B" del mismo autor, del que solo se indica cualitativamente que el backend pesaba ~10 veces mas que el nivel, sin datos numericos.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Ornith-1.5-9B-Abliterated-ROCmFP4-GGUF (este) | ~9B densos | 131.072 tokens | MIT | GGUF, ROCmFP4/ROCmFPX |
| Ornith-1.5-9B-Abliterated-GGUF (base de este repo) | ~9B densos | no disponible | no disponible | GGUF |
| ornith-ai/Ornith-1.5-9B (modelo original) | ~9B densos | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La variante "Abliterated" ha sido modificada para eliminar rechazos; esto puede degradar la seguridad y la coherencia en temas sensibles, y no se documenta el metodo ni la magnitud de la modificacion.
- Riesgo de alucinacion: no hay evaluaciones de fiabilidad publicadas; como cualquier LLM de ~9B, puede generar contenido incorrecto con aparente seguridad.
- Vision no operativa en el build medido: la model card indica "Vision: unsupported by this build" para Super Roc 0.20.0, pese a que el repositorio incluye el proyector F16 y la etiqueta `image-text-to-text`.
- El nivel Q6_0_ROCMFPX_AGENT no se recomienda: es mas lento, mas grande y con peor perplejidad que los niveles de 4 bits.
- El nivel Q4_0_ROCMFP4_COHERENT tiene una advertencia sobre Vulkan (q6_K embeddings + head) que remite a una nota no incluida en la informacion disponible.
- Los datos de rendimiento son de una sola configuracion (Ryzen AI Max+ 395, 128 GB, Super Roc 0.20.0, una peticion a la vez); no hay mediciones para otras GPU AMD ni para concurrencia.
- El autor advierte de no extrapolar rankings de backend entre arquitecturas: en este modelo denso de 9B ROCm y Vulkan empatan en los niveles de 4 bits, a diferencia del MoE de 35B.
- Idiomas soportados no disponibles; no se puede garantizar calidad multilingue.
- Licencia MIT declarada en los metadatos, pero la licencia del modelo base ornith-ai/Ornith-1.5-9B y de la conversion de PocketAI Model Lab no se detalla en la informacion disponible; conviene verificarla antes de uso comercial.
- El repositorio depende de un motor especifico (Super Roc) para las funcionalidades y velocidades documentadas; en llama.cpp generico el comportamiento puede diferir.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kingjones777/Ornith-1.5-9B-Abliterated-ROCmFP4-GGUF
- Modelo base cuantizado (PocketAI Model Lab): https://huggingface.co/PocketAiHub/Ornith-1.5-9B-Abliterated-GGUF
- Modelo original: https://huggingface.co/ornith-ai/Ornith-1.5-9B
- Organizacion ornith-ai: https://huggingface.co/ornith-ai
- Motor Super Roc: https://github.com/kingjones30/superroc
- Build de vista previa para otras GPU AMD: https://github.com/kingjones30/superroc/releases/tag/amd-preview-1
- Documentacion de Lemonade: https://github.com/kingjones30/superroc/blob/main/docs/LEMONADE.md
- Issue de reportes para otras GPU AMD: https://github.com/kingjones30/superroc/issues/4
- ROCmFPX (formatos ROCm-FP4): https://github.com/charlie12345/ROCmFPX
- Perfil de Carlo Pasquale: https://github.com/charlie12345
- Perfil de Donato Capitella (builds ROCmFPX para Strix Halo): https://github.com/kyuz0
