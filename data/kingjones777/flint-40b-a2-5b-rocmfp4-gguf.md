# kingjones777/Flint-40B-A2.5B-ROCmFP4-GGUF

## Resumen

Flint-40B-A2.5B-ROCmFP4-GGUF es una cuantizacion en 4 bits con el formato propietario ROCmFP4 del modelo MoE RecursiveSI/flint (39.785.299.488 parametros totales, unos 2,5B activos), orientada a GPUs AMD con arquitectura gfx1151 (Strix Halo, Ryzen AI Max+ 395). El repositorio lo mantiene el usuario kingjones777 y distribuye tanto el archivo cuantizado ROCmFP4 como una conversion GGUF en BF16 sin perdida, ademas de conservar el archivo de Flint 1.1 (RecursiveSI/flint-v1.1) para no romper enlaces existentes.

El modelo base es un MoE de tipo coding-agent con soporte de tool calling, pensado para ejecutarse en local sobre memoria unificada de 128 GiB. Su relevancia radica en que permite servir un modelo de casi 40B de parametros con solo unos 2,5B activos por token en hardware de consumo AMD, con decodificacion especulativa mediante el drafter Flint DFlash2 y velocidades medidas de hasta 2.567 tok/s de procesamiento de prompt y 70,6 tok/s de generacion en una sola Ryzen AI Max+ 395.

La ficha se centra en el artefacto cuantizado y su runtime (Super ROC 0.22.7 o superior), ya que los datos de arquitectura interna, entrenamiento e idiomas del modelo base no se detallan en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts), arquitectura `flint` en el runtime Super ROC |
| Parametros totales | 39.785.299.488 (~39,8B) |
| Parametros activos | ~2,5B |
| Longitud de contexto | 65.536 tokens (configurado con `--context 65536`; 40.960 con receta por defecto) |
| Tipos de cuantizacion | ROCmFP4 (4 bits) y BF16 GGUF sin perdida; drafter DFlash2 en Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (ROCmFP4 y BF16) |
| Tamano del repositorio | 126,5 GB |
| Modelo base | RecursiveSI/flint y RecursiveSI/flint-v1.1 |
| Runtime requerido | Super ROC 0.22.7 o superior (ROCm 7.2.4) |
| Hardware objetivo | AMD Ryzen AI Max+ 395 (gfx1151, Strix Halo), 128 GiB de memoria unificada |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo mixture of experts con 39,8B de parametros totales y aproximadamente 2,5B activos por token, lo que reduce el coste computacional por token a pesar del tamano del checkpoint. La informacion disponible no detalla el numero de expertos, la dimension de las capas, el numero de tokens de entrenamiento ni la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se describen innovaciones de atencion mas alla del soporte de contexto largo de 65.536 tokens.

La innovacion principal documentada esta en la capa de inferencia: el formato ROCmFP4 de Super ROC, con tipos de tensor especificos para ROCm, y la decodificacion especulativa mediante el drafter Flint DFlash2 (433.467.072 bytes, cuantizado en Q8_0), publicado en incoai/Flint-DFlash2-GGUF. Cada token propuesto por el drafter se verifica contra el siguiente token del modelo principal, de modo que las respuestas con decodificacion greedy son identicas a las del servicio sin drafter (12 de 12 peticiones por archivo). El drafter se usa con `--draft-policy fixed -d 3 --prompt-lookup` y requiere `--recipe tuned` para no degradar el rendimiento con prompts largos.

## Capacidades

- Generacion de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Programacion y asistencia de codigo (tags `coding`).
- Uso como agente con razonamiento multi-paso (tags `agent`).
- Tool calling y function calling (tag `tool-calling`).
- Contexto largo de hasta 65.536 tokens, util para repositorios de codigo y conversaciones extensas.
- Decodificacion especulativa con drafter DFlash2 para acelerar la generacion.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Capacidades multilingues: no disponible.
- Vision, audio o modo de razonamiento explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente de programacion en local: el modelo puede integrarse en un IDE o CLI para autocompletar, explicar y refactorizar codigo, aprovechando sus 65.536 tokens de contexto para incluir varios archivos del repositorio en el prompt y su bajo numero de parametros activos para mantener latencias de decenas de tok/s en una sola maquina.
- Agente autonomo con tool calling: al soportar function calling, puede orquestar llamadas a herramientas (busqueda en el repositorio, ejecucion de tests, consultas a APIs) en bucles de varios pasos, con el runtime Super ROC sirviendo el modelo en local sin depender de la nube.
- Servidor de codigo para equipos pequenos: un Ryzen AI Max+ 395 con 128 GiB de memoria unificada puede servir el modelo con `superroc serve llm` y contexto de 65.536 tokens, ofreciendo un endpoint compatible con clientes de la API de OpenAI para varios desarrolladores.
- Revision de pull requests automatizada: con prompts de hasta 32K tokens el modelo mantiene unos 51 tok/s de generacion sin drafter y hasta 60 tok/s con DFlash2, suficiente para analizar diffs grandes y generar comentarios de revision en pipelines de CI.
- Prototipado de agentes de investigacion: el formato GGUF y el runtime Super ROC permiten experimentar con decodificacion especulativa y politicas de drafting (`--draft-policy fixed -d 3`, `--prompt-lookup`) para medir el impacto en latencia antes de llevar el agente a produccion.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse integramente en hardware local con licencia Apache 2.0, es adecuado para procesar codigo propietario o datos sensibles sin enviarlos a servicios externos.
- Evaluacion de hardware AMD: el repositorio incluye builds de vista previa para RDNA 3, RDNA 3.5 y RDNA 4, por lo que sirve como banco de pruebas para medir el rendimiento de ROCmFP4 en distintas GPUs AMD.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor solo publica mediciones de velocidad en una Ryzen AI Max+ 395 con ROCm 7.2.4, un request a la vez, temperatura 0 y cache de prompt en frio, con 256 tokens generados y medias de dos ejecuciones.

Release 0.22.5, `--recipe tuned`, contexto 65.536:

| Tokens de prompt | Flint 1.1 prompt sin drafter | Flint 1.1 prompt con DFlash2 | Flint 1.1 generacion sin drafter | Flint 1.1 generacion con DFlash2 | Flint prompt sin drafter | Flint prompt con DFlash2 | Flint generacion sin drafter | Flint generacion con DFlash2 |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 832-857 | 2.567 | 2.401 | 70,6 | 83,1 | 2.554 | 2.375 | 69,9 | 79,9 |
| 1.859-1.884 | 2.834 | 2.655 | 70,0 | 81,8 | 2.821 | 2.651 | 69,3 | 75,0 |
| 8.213-8.238 | 2.676 | 2.531 | 64,5 | 64,1 | 2.674 | 2.456 | 63,9 | 67,3 |
| 32.601-32.626 | 1.584 | 1.537 | 51,4 | 60,1 | 1.584 | 1.537 | 51,1 | 57,2 |

Todas las cifras en tok/s. Con el drafter, las peticiones individuales van de un 7,6 % mas lentas a un 36,2 % mas rapidas en Flint 1.1, y de un 0,9 % mas lentas a un 33,3 % mas rapidas en Flint.

Release 0.22.5 con receta por defecto (`--context 40960`), generacion en tok/s sin / con drafter:

| Archivo | 832-857 | 1.859-1.884 | 8.213-8.238 | 32.601-32.626 |
|---|---:|---:|---:|---:|
| Flint 1.1 | 66,4 / 72,5 | 64,4 / 68,1 | 53,7 / 50,2 | 35,5 / 30,4 |
| Flint | 65,7 / 71,9 | 63,8 / 70,2 | 53,1 / 57,4 | 35,1 / 30,4 |

Release 0.22.7, archivos ROCmFP4 COHERENT-PAS, `--context 65536 --recipe tuned`:

| Tokens de prompt | Flint 1.1 prompt sin drafter | Flint 1.1 prompt con DFlash2 | Flint 1.1 generacion sin drafter | Flint 1.1 generacion con DFlash2 | Flint prompt sin drafter | Flint prompt con DFlash2 | Flint generacion sin drafter | Flint generacion con DFlash2 |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 832-857 | 2.549 | 2.480 | 70,5 | 83,3 | 2.470 | 2.474 | 69,8 | 79,8 |
| 1.859-1.884 | 2.480 | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La tabla del release 0.22.7 esta truncada en la informacion disponible; solo se dispone de la primera fila completa y el inicio de la segunda.

## Requisitos de hardware

- Memoria: el repositorio completo ocupa 126,5 GB, pero cada archivo de pesos se sirve individualmente; el hardware medido es una Ryzen AI Max+ 395 con 128 GiB de memoria unificada, que aloja el modelo y el drafter en la misma memoria.
- GPU recomendada: AMD Ryzen AI Max+ 395 (gfx1151, Strix Halo), unico chip con velocidades publicadas.
- Otras GPUs AMD: build de vista previa para RDNA 3 (gfx1100, gfx1101, gfx1102, gfx1103), RDNA 3.5 (gfx1150, gfx1152) y RDNA 4 (gfx1200, gfx1201); sin velocidades publicadas. Si la GPU tiene menos memoria que el modelo, algunas capas quedan en memoria del sistema a menor velocidad.
- GPUs NVIDIA: no soportadas por el runtime Super ROC, que depende de ROCm y de los tipos de tensor ROCmFP4.
- Consumer GPU: no hay datos de ejecucion en GPUs de consumo con memoria dedicada; el objetivo es memoria unificada de gran capacidad.
- Despliegue: Super ROC 0.22.7 o superior (`superroc serve llm`), con opciones `--recipe tuned`, `--speculative dflash2`, `--dflash-model`, `--draft-policy fixed -d 3` y `--prompt-lookup`. No se menciona soporte en llama.cpp, Ollama, vLLM ni TGI para el formato ROCmFP4.
- Latencia y throughput: 2.567 tok/s de prompt y 70,6 tok/s de generacion con prompts de unos 850 tokens; 1.584 tok/s de prompt y 51,4 tok/s de generacion con prompts de unos 32K tokens (release 0.22.5, `--recipe tuned`, sin drafter).
- Variables de entorno relevantes: `GPU_MAX_HW_QUEUES=2` en el comando de servicio; `SUPERROC_DRAFT_CONTEXT_LIMIT=N` limita la posicion desde la que se deja de redactar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Flint-40B-A2.5B-ROCmFP4-GGUF (este) | 39,8B totales / ~2,5B activos | 65.536 | 70,6 tok/s gen. y 2.567 tok/s prompt en Ryzen AI Max+ 395 (release 0.22.5) | Apache 2.0 | GGUF ROCmFP4 y BF16 en Hugging Face; runtime Super ROC |
| Flint-1.1-40B-A2.5B-ROCmFP4-GGUF | 39,8B totales / ~2,5B activos | 65.536 | 70,6 tok/s gen. y 2.567 tok/s prompt en Ryzen AI Max+ 395 (release 0.22.5) | Apache 2.0 | GGUF ROCmFP4 en Hugging Face; pagina propia |
| RecursiveSI/flint (modelo base) | 39,8B totales / ~2,5B activos | no disponible | no disponible | Apache 2.0 (segun el artefacto derivado) | Hugging Face |
| RecursiveSI/flint-v1.1 (modelo base) | 39,8B totales / ~2,5B activos | no disponible | no disponible | Apache 2.0 (segun el artefacto derivado) | Hugging Face |

No se dispone de datos de benchmarks de calidad ni de otros modelos de la misma categoria en la informacion proporcionada, por lo que la comparativa se limita a las variantes de la misma familia.

## Limitaciones y advertencias

- Solo funciona con el runtime Super ROC (ROCm 7.2.4) en GPUs AMD; no hay soporte documentado para llama.cpp, Ollama, vLLM ni GPUs NVIDIA.
- Se requiere Super ROC 0.22.7 o superior: las versiones anteriores a 0.22.6 podian calcular mal parte de un prompt con `--recipe tuned` si otro programa usaba la GPU a la vez.
- En la version 0.22.7, un turno que continua desde un prefijo en cache no es bit-igual a un servicio en frio de la conversacion completa, porque el prefijo reutilizado cambia el punto de corte del prompt y el redondeo difiere; ambas respuestas son validas y repetir el mismo prompt da resultados identicos.
- El drafter DFlash2 solo aporta ventaja con `--recipe tuned`; sin el, es mas lento que el servicio simple tras un prompt de 32K (30,4 frente a 35,5 tok/s en Flint 1.1 con la receta por defecto).
- Las velocidades publicadas corresponden exclusivamente a la Ryzen AI Max+ 395; en otras GPUs AMD el rendimiento es desconocido y puede degradarse si parte de las capas se aloja en memoria del sistema.
- No hay datos publicados de sesgos, tasa de alucinacion, calidad de codigo ni evaluaciones de seguridad del modelo base.
- Idiomas soportados no disponibles; no se garantiza un buen rendimiento fuera del idioma o idiomas de entrenamiento.
- La licencia Apache 2.0 permite uso comercial, pero el runtime Super ROC es un proyecto independiente del autor del modelo base y sus condiciones deben verificarse por separado.
- La model card advierte de que las cifras de velocidad fueron medidas por el autor del repositorio y no se han reproducido de forma independiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kingjones777/Flint-40B-A2.5B-ROCmFP4-GGUF
- Pagina de Flint 1.1: https://huggingface.co/kingjones777/Flint-1.1-40B-A2.5B-ROCmFP4-GGUF
- Modelo base RecursiveSI/flint: https://huggingface.co/RecursiveSI/flint
- Modelo base RecursiveSI/flint-v1.1: https://huggingface.co/RecursiveSI/flint-v1.1
- Drafter Flint DFlash2: https://huggingface.co/incoai/Flint-DFlash2-GGUF
- Runtime Super ROC: https://github.com/kingjones30/superroc
- Releases de Super ROC: https://github.com/kingjones30/superroc/releases
- Build de vista previa para otras GPUs AMD: https://github.com/kingjones30/superroc/releases/tag/amd-preview-1
- Issue de reportes de compatibilidad AMD: https://github.com/kingjones30/superroc/issues/4
