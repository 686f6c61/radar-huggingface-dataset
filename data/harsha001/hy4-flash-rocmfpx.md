# Harsha001/Hy4-flash-ROCmFPX

## Resumen

Hy4-flash-ROCmFPX es una cuantizacion de tercera parte, publicada por el usuario Harsha001, del modelo base tencent/Hy4.1-flash de Tencent, adaptada especificamente para ejecutarse en equipos AMD Strix Halo con 64, 96 o 128 GB de memoria unificada. El paquete ofrece dos recetas GGUF: una de bajos bits (`IQ2_XXS_ROCMIQ`, 43,2 GB en memoria) destinada a maquinas de 64 y 96 GB, y otra de 4 bits (`Q4_0_STRIXFAST`, 83,8 GB) para configuraciones de 128 GB.

El modelo base es una arquitectura MoE de aproximadamente 218.900 millones de parametros totales, orientada a agentes de codigo y tool calling en modo solo texto. La innovacion de esta cuantizacion es dejar la tabla Engram (unos 36 GB) en la SSD y leer solo las filas necesarias por token, lo que permite cargar un modelo de este tamano en GPU integradas AMD con memoria compartida.

La relevancia actual reside en que habilita el uso local de un MoE de >200B en hardware consumer de gama alta (Radeon 8060S), con velocidad estimada de 24-28 tokens por segundo, una alternativa practica a soluciones en la nube para flujos agenticos y generacion de codigo con privacidad total.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) con capas de atencion y capas compartidas; arquitectura del modelo base tencent/Hy4.1-flash (transformador segun tags del repo) |
| Parametros totales | 218.938.416.721 (~218,9B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la model card (los ejemplos de ejecucion usan `-c 8192` a `-c 65536`) |
| Tipos de cuantizacion | GGUF: `IQ2_XXS_ROCMIQ` (2 bits, con atencion y capas compartidas a 5-6 bits) y `Q4_0_STRIXFAST` (4 bits, atencion y capas compartidas a 5-6 bits) |
| Idiomas soportados | no disponible |
| Licencia | tencent-hy-license (licencia "other" propietaria de Tencent) |
| Formato de pesos | GGUF (multi-shard: 2 ficheros para IQ2_XXS, 3 para Q4_0); tamano total del repo 590,9 GB |

## Arquitectura y entrenamiento

La model card no detalla el entrenamiento del modelo base (composicion del dataset, numero de tokens ni uso de RLHF/DPO). La arquitectura del modelo padre es un MoE de 218,9B parametros totales, etiquetado como `hy4.1-flash`, disenado por Tencent para tareas agenticas y tool calling. Incluye una tabla Engram de aproximadamente 36 GB que en esta cuantizacion se mantiene en SSD.

Esta cuantizacion concreta aplica recetas mixtas de precision: cuantiza los expertos a 2 bits (`IQ2_XXS`) o 4 bits (`Q4_0`), mientras que las capas de atencion y las capas compartidas se mantienen a 5 y 6 bits. Se usa `imatrix` (matriz de importancia) para optimizar la cuantizacion. La carga de pesos utiliza el mecanismo `dio` releases del fork ROCmFPX de llama.cpp, con `-lm dio -lzm on` para memoria mapeada con acceso directo al SSD, y `-ot "per_layer_token_embd=CPU"` para redirigir las capas de embedding a la CPU. Se recomienda almacenar los ficheros en NVMe rapida para que la lectura incremental de filas de Engram no penalice la latencia.

## Capacidades

- Generacion de texto en modo solo texto (vision y audio no soportados, segun la model card actual).
- Agentic tool calling: el modelo esta disenado para agentes de codigo; los tags incluyen `agentic` y `tool-calling`.
- Razonamiento extendido con "thinking mode": la model card menciona etiquetas think y `reasoning_effort` como parametro (`no_think` para desactivar).
- Generacion de codigo: probado con generacion de paginas HTML/animaciones en un solo archivo, con planes de 33.000-49.000 tokens.
- Razonamiento multi-paso con cadenas de pensamiento largas.
- Multi-turno conversacional (tag `conversational`) y compatible con endpoints.
- Uso de plantilla Jinja con `--jinja` y chat-template kwargs para controlar el modo de razonamiento.

## Casos de uso

- Agentes de codigo locales con privacidad total: al ejecutarse completamente en una GPU Strix Halo con 64-128 GB, permite pipelines de generacion y revision de codigo sin enviar datos a servicios externos.
- Automatizacion de tool calling en flujos agenticos: el modelo invoca funciones y encadena llamadas a APIs/herramientas para tareas como rellenar formularios, consultar bases de datos o ejecutar scripts, gestionando el estado conversacional.
- Generacion de paginas web y frontend con un solo prompt: demostrado en el test del pelican, produce archivos HTML autocontenidos con animaciones; util para prototipado rapido de UI.
- Investigacion en cuantizacion de MoE: el repositorio expone recetas y metricas comparativas (KL divergence, perplexity) que sirven para estudiar el impacto de 2/4 bits en MoE y para validar el mecanismo de offload de Engram a SSD.
- Despliegue de asistentes tecnicos con contexto largo: soporta ventanas de 16K a 65K, util para analisis de documentacion tecnica o bases de codigo medianas en un mismo turno.
- Experimentacion con modelos frontier en hardware AMD consumer: permite estudiar comportamiento agentico de un modelo >200B en una Radeon 8060S sin GPU discreta, escenario habitual en laboratorios con presupuesto limitado.

## Benchmarks y rendimiento

Mediciones de fidelidad frente al BF16 original en chats agenticos (solo tokens del asistente, medidos en CPU, KL divergencia menor es mejor):

| Build | KL divergencia | Mismo token top-1 | Perplejidad |
|---|---|---|---|
| Referencia 8-bit (no subida) | 0,042 | 98,4 % | 1,962 |
| `Q4_0_STRIXFAST` (128 GB) | 0,081 | 97,1 % | 1,820 |
| Mismos expertos, receta 8-bit antigua | 0,061 | 97,5 % | 1,866 |
| `IQ2_XXS_ROCMIQ` (64/96 GB) | 0,207 | 94,1 % | 1,787 |
| Mismos expertos, receta 8-bit antigua | 0,185 | 93,8 % | 1,836 |

Prueba de pagina web ("pelican test", razonamiento activo, hasta 120.000 tokens):

| Build | Tokens usados | Se detuvo solo | Pagina funcional |
|---|---|---|---|
| Referencia 8-bit, intento 1 | 43.920 | si | si |
| Referencia 8-bit, intento 2 | 33.401 | si | si |
| `IQ2_XXS_ROCMIQ`, intento 1 | 48.764 | si | si (algo mas simple) |
| `IQ2_XXS_ROCMIQ`, intento 2 | 33.210 | si | si |

No hay resultados de MMLU, HumanEval, GSM8K ni similares en la informacion disponible.

## Requisitos de hardware

- Memoria para inferencia: 43,2 GB para `IQ2_XXS_ROCMIQ` (maquinas Strix Halo de 64 o 96 GB); 83,8 GB para `Q4_0_STRIXFAST` (maquinas de 128 GB). La tabla Engram (~36 GB) permanece en SSD y no cuenta contra la memoria.
- GPU objetivo: AMD Strix Halo con grafica integrada Radeon 8060S (memoria unificada); no se menciona soporte para NVIDIA ni GPUs discretas.
- Velocidad estimada (calculada a partir de tiempos de kernel en 8060S, no medida con el modelo completo): 28 tokens/s con `IQ2_XXS_ROCMIQ`, 24 tokens/s con `Q4_0_STRIXFAST`.
- Opciones de despliegue: fork ROCmFPX de llama.cpp (compilado con Vulkan o ROCm/HIP) y `llama-server`; no se indica compatibilidad con Ollama, vLLM o TGI.
- Requisito de almacenamiento: NVMe rapida, debido a la lectura bajo demanda de filas de Engram.
- Nota de memoria de contexto: el contexto consume memoria adicional; en 64 GB se recomienda `-c 8192` a `-c 16384`; en 96 GB se puede usar `-c 65536` con thinking activado.
- Comando clave: `-lm dio -lzm on` (no `-lm mmap`, que puede colgar el driver) y `-ot "per_layer_token_embd=CPU"`.

## Comparativa con modelos similares

| Aspecto | Hy4.1-flash ROCmFPX (esta release) | Q4_0_STRIXFAST (misma release, 128 GB) | IQ2_XXS_ROCMIQ (misma release, 64/96 GB) | Referencia 8-bit (no subida) |
|---|---|---|---|---|
| Parametros totales | 218,9B | 218,9B | 218,9B | 218,9B |
| Memoria en RAM/VRAM | 43,2-83,8 GB segun build | 83,8 GB | 43,2 GB | no disponible |
| Precision expertos | 2 o 4 bits | 4 bits | 2 bits | 8 bits |
| KL divergencia vs BF16 | 0,081 / 0,207 | 0,081 | 0,207 | 0,042 |
| Velocidad estimada (8060S) | 24-28 tok/s | 24 tok/s | 28 tok/s | no disponible |
| Licencia | tencent-hy-license | tencent-hy-license | tencent-hy-license | tencent-hy-license |

No se incluyen comparaciones con otros modelos oficiales en la informacion disponible.

## Limitaciones y advertencias

- Modelo solo texto: la model card explicitamente indica "text only for now"; no soporta vision ni audio.
- Licencia `tencent-hy-license`: es una licencia propietaria de Tencent, no abierta; hay que revisar terminos de uso comercial y redistribucion antes de produccion.
- Idiomas soportados no documentados en esta ficha; no se garantiza rendimiento multilingue mas alla de los datos del modelo base.
- Riesgo de alucinacion inherente a modelos de razonamiento, agravado por cuantizacion a 2 bits (KL 0,207 frente a 0,042 de la referencia 8-bit, ~15 % de tokens top-1 diferentes).
- Thinking mode consume mucha memoria de contexto: un unico HTML puede requerir 33.000-49.000 tokens; en 64 GB no cabe en ventanas de 16K, por lo que se debe usar `no_think`.
- Depende de un fork no oficial de llama.cpp (ROCmFPX) y de configuraciones especificas (`-lm dio -lzm on`); usar `-lm mmap` puede colgar el driver.
- Requiere SSD NVMe rapida para el mecanismo de offload de Engram; discos lentos degradaran gravemente la latencia.
- Receta de cuantizacion actualizada el 27 de diciembre (5-6 bits en atencion y capas compartidas): versiones antiguas del repo tienen recetas distintas y numeros de calidad no comparables.
- No se ha medido la velocidad real en el modelo completo; las cifras 24-28 tok/s son estimaciones de kernel.
- El build `Q4_0_STRIXFAST` no ha ejecutado el test del pelican; no hay evidencia publicada de calidad funcional en ese build.
- Tamano del repo 590,9 GB: requiere descarga y almacenamiento considerables; en 64 GB conviene seleccionar solo la carpeta `IQ2_XXS_ROCMIQ/` con `--include`.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Harsha001/Hy4.1-flash-ROCmFPX
- Fork ROCmFPX de llama.cpp: https://github.com/HV3002/ROCmFPX
- Tab de comunidad (reportar velocidades): https://huggingface.co/Harsha001/Hy4.1-flash-ROCmFPX/discussions
- GIF de comparativa pelican (intento 1): https://huggingface.co/Harsha001/Hy4.1-flash-ROCmFPX/resolve/main/pelican/pelican-2bit-vs-8bit.gif
- GIF de comparativa pelican (intento 2): https://huggingface.co/Harsha001/Hy4.1-flash-ROCmFPX/resolve/main/pelican/pelican-2bit-try2-vs-8bit.gif
- Modelo base: https://huggingface.co/tencent/Hy4.1-flash
