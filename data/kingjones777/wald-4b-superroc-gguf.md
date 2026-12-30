# kingjones777/Wald-4B-SuperRoc-GGUF

## Resumen
Wald-4B-SuperRoc-GGUF es un conjunto de cuantizaciones GGUF del modelo Wald-4B (org2ai), un modelo abierto de decisión de 4B parámetros que devuelve una probabilidad calibrada para cada opción y se sirve mediante una API compatible con Jev. El autor de los archivos es kingjones777, quien optimiza los pesos para GPUs AMD, en particular para Strix Halo (Ryzen AI Max+ 395, gfx1151), y los ejecuta con su propio motor de inferencia, Super Roc.

La relevancia de esta publicación reside en el perfil de rendimiento en hardware de memoria unificada: según la model card, la versión LEAN alcanza hasta 4.113 tok/s en procesamiento de prompt y 212 tok/s en generación sobre el SoC citado, con un tamaño de archivo de 2,4 GB. El repositorio, de 10,5 GB, agrupa tres variantes (LEAN, FAST y COHERENT) con distintas combinaciones de precisión y coherencia respecto al modelo original en precisión completa.

Los metadatos del Hub indican 4.205.751.296 parámetros de pesos completos, licencia Apache 2.0 y librería GGUF. No hay información publicada sobre idiomas soportados, pipeline ni resultados de benchmarks académicos.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base org2ai/Wald-4B; el ejemplo de ejecución menciona el drafter DFlash2 de Qwen3.5 4B para decodificación especulativa; la model card menciona capas recurrentes, sin detallar el tipo exacto) |
| Parametros totales | 4.205.751.296 (según metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 131.072 tokens (valor usado en los comandos de ejemplo con `--context`) |
| Tipos de cuantizacion | ROCmFP4 (4,25 bits por peso), ROCmFP5, Q6_K, Q8_0, FP32; media de 4,61 bits por peso en la variante Q4_0-ROCmFP4 descrita |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF, con archivo `.recipe.json` asociado por variante |

## Arquitectura y entrenamiento
La model card no describe la arquitectura interna del modelo base org2ai/Wald-4B ni su proceso de entrenamiento: no se indican número de tokens, composición del dataset ni uso de RLHF o DPO. La descripción disponible se limita a señalarlo como un modelo abierto de decisión de 4B parámetros que devuelve una probabilidad calibrada por opción, servido mediante una API compatible con Jev, y a mencionar que el card original cita Qwen/Qwen3.5-4B como base.

La innovación técnica destacable está en el formato de cuantización: ROCmFP4 es un formato de 4 bits para GPUs AMD con una escala por cada 32 pesos y 4,25 bits por peso efectivos. La model card indica que el archivo Q4_0-ROCmFP4 contiene capas feed-forward, atención, capas recurrentes y un cabezal de borrador (draft head) integrado en ROCmFP4; embeddings de entrada en Q6_K; parte de las capas recurrentes y el draft head en Q8_0; y normas y escalas en FP32. También se documenta el uso de decodificación especulativa con el drafter oneiron-dev/Qwen3.5-4B-DFlash2-GGUF y un modo de razonamiento controlable mediante `chat_template_kwargs.enable_thinking` (etiquetas think).

## Capacidades
- Generación de texto conversacional: el repositorio está etiquetado como `conversational` y los archivos emplean `chat_template` con plantilla de conversación.
- Modo de razonamiento opcional (etiquetas think): desactivado por defecto en los comandos de ejemplo, activable por petición con `chat_template_kwargs.enable_thinking`.
- Decodificación especulativa: soportada mediante el drafter DFlash2 y el parámetro `--dflash-model` de Super Roc.
- Salida con probabilidad calibrada por opción: el modelo base Wald-4B está descrito como modelo de decisión que devuelve una probabilidad para cada alternativa.
- Generación de código: la model card mide rendimiento separado en prompts de código y textos en prosa.
- Contexto de hasta 131.072 tokens.
- Compatibilidad con endpoints: el repositorio está etiquetado como `endpoints_compatible` y el servidor expone una API compatible con Jev.
- Tool calling, uso de agentes, visión y audio: no disponible en la información consultada.

## Casos de uso
- Servicio de decisión con probabilidad calibrada: el modelo base devuelve una probabilidad por opción, por lo que puede integrarse en sistemas de scoring o clasificación de alternativas donde se necesite una confianza explícita en la elección.
- Razonamiento con contexto largo en local: permite cargar documentos técnicos de hasta 131.072 tokens y hacer preguntas sobre ellos con una sola petición, usando el modo think cuando el caso lo requiera.
- Desarrollo en máquinas Strix Halo: los archivos están cuantizados específicamente para iGPU Radeon en SoC de memoria unificada, lo que permite ejecutar un 4B sin GPU dedicada y con un consumo conjunto de alrededor de 140 W según la medición del autor.
- Procesamiento por lotes de prompts grandes: los 3.000-4.000 tok/s de prompt processing en LEAN y FAST facilitan trabajos donde se pre-procesan entradas largas y la generación es corta, como resúmenes o extracción de campos.
- Investigación de cuantización: las tres variantes (LEAN, FAST, COHERENT) permiten comparar el compromiso entre tamaño (2,4-2,9 GB), velocidad y coherencia (93,0 %, 94,8 % y 95,8 % de coincidencia del siguiente token respecto al modelo en precisión completa).
- Análisis de código asistido: la generación en prompts de código alcanza 91,7-112,4 tok/s en las variantes medidas, adecuado para autocompletado y tareas de programación puntuales en local.
- Pruebas de despliegue en RDNA 3, RDNA 3.5 y RDNA 4: la build de vista previa AMD Preview 1 permite validar el modelo en otras GPUs AMD, aunque sin velocidades publicadas todavía.

## Benchmarks y rendimiento
No hay resultados de benchmarks académicos (MMLU, HumanEval, GSM8K y similares). Los datos publicados son medidas de inferencia del autor:

| Variante | Tamano | Prompt tok/s (hasta) | Generacion tok/s (hasta) | Coincidencia con el original |
|---|---:|---:|---:|---:|
| LEAN (`Wald-4B-ROCmFP4-LEAN-w3.gguf`) | 2,4 GB | 4.113 | 212 | 93,0 % |
| FAST (`Wald-4B-ROCmFP5-FAST-w3.gguf`) | 2,7 GB | 3.673 | 178,0 | 94,8 % |
| COHERENT (`Wald-4B-ROCmFP5-COHERENT-w3.gguf`) | 2,9 GB | 3.602 | 172,0 | 95,8 % |

Medidas por contexto y tipo de texto (tok/s prompt / generación):

| Variante | Prosa 4K | Código 4K | Prosa 32K | Código 32K |
|---|---:|---:|---:|---:|
| LEAN | 4.075 / 74,3 | 4.113 / 112,4 | 3.199 / 70,0 | 2.916 / 91,7 |
| FAST | 3.638 / 78,1 | 3.673 / 108,6 | 2.899 / 65,2 | 2.669 / 87,0 |
| COHERENT | 3.602 / 77,7 | 3.578 / 102,6 | 2.846 / 67,7 | 2.628 / 70,6 |

Condiciones: Ryzen AI Max+ 395 (gfx1151), 128 GB, perfil de potencia "performance", unos 140 W; thinking desactivado, temperatura 0, una petición a la vez, caché de prompt vacía, 128 tokens generados; textos de 3.200 a 46.000 tokens.

| Medida anterior (release 0.20.0, archivo Q4_0-ROCmFP4) | Valor |
|---|---:|
| Prompt tok/s (p1k / p8k) | 3.212,1 / 3.297,6 |
| Generación tok/s (p1k / p8k) | 81,17 / 137,03 |
| Generación de código tok/s | 139,6 (media de 2 prompts) |
| Perplejidad en documento técnico de 11K tokens (contexto 4096) | 9,55 (Q4_K_M estándar del mismo modelo: 9,49) |
| Tiempo de carga | 2 s |

## Requisitos de hardware
- Memoria para inferencia: entre 2,4 GB (LEAN) y 2,9 GB (COHERENT) de pesos; a 131.072 tokens de contexto hay que añadir el coste de la caché KV, no cuantificado en la información disponible.
- GPU objetivo: Ryzen AI Max+ 395 (Strix Halo, gfx1151) con 128 GB de memoria unificada, perfil "performance", unos 140 W bajo carga.
- Otras GPUs AMD: build de vista previa para RDNA 3 (gfx1100, gfx1101, gfx1102, gfx1103), RDNA 3.5 (gfx1150, gfx1152) y RDNA 4 (gfx1200, gfx1201); sin velocidades publicadas. Si la GPU tiene menos memoria que el modelo, Super Roc mantiene capas en memoria del sistema a menor velocidad.
- GPUs NVIDIA o Apple: no disponible.
- Motor de despliegue: Super Roc 0.28.1 o posterior (`superroc serve ... llm -m ... --context ... --recipe ... --dflash-model ...`). La build anterior listada correspondiente al archivo Q4_0-ROCmFP4 usaba `--served-model-name`, `-t 0`, `--presence-penalty 0` y `--think off`.
- Drafter opcional para decodificación especulativa: `qwen3.5-4b-dflash2-Q4_K_M.gguf` de oneiron-dev.
- Formato propietario ROCmFP4: Hugging Face no reconoce estos tipos de tensor y puede mostrar un tamaño o bits por peso distintos de los reales del archivo.
- vLLM, llama.cpp, Ollama y TGI: no se mencionan como soportados en la información disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Wald-4B-SuperRoc-GGUF (esta ficha) | 4,2057 B (metadatos Hub) | 131.072 | 4.113 tok/s prompt y 212 tok/s generación en Strix Halo | Apache 2.0 | GGUF en HF, motor Super Roc |
| org2ai/Wald-4B | no disponible | no disponible | Precisión completa; referencia de coherencia | no disponible | Pesos completos en HF |
| Qwen/Qwen3.5-4B | no disponible | no disponible | no disponible | no disponible | HF; citado como base de Wald-4B |
| oneiron-dev/Qwen3.5-4B-DFlash2-GGUF | no disponible | no disponible | Drafter para decodificación especulativa (Q4_K_M) | no disponible | GGUF en HF |

No se han publicado comparativas de rendimiento frente a cuantizaciones GGUF estándar más allá de la perplejidad citada (9,55 frente a 9,49 del Q4_K_M del mismo modelo).

## Limitaciones y advertencias
- Las cifras de velocidad están medidas en un único SoC (Ryzen AI Max+ 395), con perfil de potencia "performance" y alrededor de 140 W; con un límite de potencia menor, el rendimiento baja.
- Las velocidades "hasta" son los mejores valores registrados en textos concretos o en tres tareas de programación; el rendimiento real depende del texto de entrada y la generación en prosa es más lenta que en código.
- ROCmFP4 es un formato de cuantización propio de Super Roc; Hugging Face no reconoce los tipos de tensor y puede mostrar etiquetas de tamaño o precisión incorrectas.
- La cuantización introduce pérdida de coherencia: incluso la variante COHERENT coincide en el siguiente token con el modelo en precisión completa en el 95,8 % de los casos, no en el 100 %.
- En GPUs AMD distintas de Strix Halo solo hay una build de vista previa, sin velocidades publicadas ni garantía de estabilidad; se pide reportar fallos en el issue #4 del repositorio.
- No hay información publicada sobre sesgos, idiomas soportados, tasas de alucinación ni evaluación de seguridad.
- La licencia Apache 2.0 cubre los archivos publicados según los metadatos del Hub; no se detallan términos adicionales del modelo base org2ai/Wald-4B ni de la base citada Qwen/Qwen3.5-4B.
- La model card advierte de que el servidor toma la longitud de chat más larga que quepa si no se especifica `--context`; fijar un valor menor reduce el uso de memoria.

## Enlaces
- Hugging Face (este repositorio): https://huggingface.co/kingjones777/Wald-4B-SuperRoc-GGUF
- Modelo base: https://huggingface.co/org2ai/Wald-4B
- Base citada por la model card: https://huggingface.co/Qwen/Qwen3.5-4B
- Drafter DFlash2: https://huggingface.co/oneiron-dev/Qwen3.5-4B-DFlash2-GGUF
- Motor Super Roc, release 0.28.1: https://github.com/kingjones30/superroc/releases/tag/v0.28.1
- Repositorio Super Roc: https://github.com/kingjones30/superroc
- Build de vista previa para otras GPUs AMD: https://github.com/kingjones30/superroc/releases/tag/amd-preview-1
- Issue para reportar resultados en otras GPUs: https://github.com/kingjones30/superroc/issues/4
- Textos de referencia usados en las mediciones: https://github.com/JohannesBertens/strix-benchmarks
