# dfischermittwald/Kolibri-1.1-abliterated-mixed-NVFP4-FP8

## Resumen

Kolibri-1.1-abliterated-mixed-NVFP4-FP8 es una variante no oficial del modelo Kolibri 1.1 de Aleph Alpha, un transformer de mezcla de expertos (MoE) de 75.000 millones de parametros totales y 3.440 millones activos, disenado para razonamiento, generacion de codigo y tool calling en aleman e ingles. El autor de esta variante, dfischermittwald, ha aplicado un proceso de abliteration (edicion de pesos para eliminar la direccion de rechazo en el espacio residual) seguido de un ajuste DPO sobre respuestas propias del modelo, con el objetivo de eliminar el comportamiento de rechazo ante peticiones consideradas daninas.

El resultado se ha cuantizado con un esquema mixto NVFP4/FP8 mediante GPTQ y llm-compressor, de modo que los expertos enrutados usan NVFP4, los expertos compartidos y las MLP densas usan FP8, y la atencion, embeddings, lm_head, routers y normas se mantienen en BF16. El modelo ocupa 43 GB en disco repartidos en 12 shards y esta pensado para ejecutarse en una unica GPU NVIDIA Blackwell de 96 GB, lo que reduce drasticamente los requisitos de hardware frente al modelo original en FP8.

La relevancia de esta ficha es doble: por un lado documenta una tecnica de cuantizacion mixta aplicada a un MoE de gran tamano con contexto nativo de 262.144 tokens; por otro, advierte de que se trata de un modelo sin filtros de seguridad, orientado a investigacion, red teaming y evaluacion de comportamiento de rechazo, y no a despliegues de produccion abiertos al publico. No es una release de Aleph Alpha ni cuenta con su respaldo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `Kolibri1_1ForCausalLM`, transformer MoE con 50 capas y 384 expertos enrutados en las capas 2-49 |
| Parametros totales | 38.873.878.784 (~38,9 B en safetensors; la model card declara 75 B nominales) |
| Parametros activos | 3.440 millones (3,44 B) |
| Longitud de contexto | 262.144 tokens nativos |
| Tipos de cuantizacion | Mixta: NVFP4 en expertos enrutados, FP8 en expertos compartidos y MLP densas, BF16 en atencion, embeddings, lm_head, routers y normas; formato `compressed-tensors` |
| Idiomas soportados | Aleman (de) e ingles (en) |
| Licencia | Apache 2.0 (fichero de licencia original de Aleph Alpha sin modificar) |
| Formato de pesos | safetensors con `compressed-tensors`, 12 shards, 43 GB en disco; libreria vLLM |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer de mezcla de expertos con 50 capas, 384 expertos enrutados distribuidos en las capas 2 a 49 y un total nominal de 75.000 millones de parametros, de los cuales solo 3.440 millones se activan por token. El modelo original fue entrenado por Aleph Alpha para tareas de razonamiento, generacion de codigo y tool calling en aleman e ingles, con una ventana de contexto nativa de 262.144 tokens. Aleph Alpha solo publico los pesos en FP8, por lo que esta variante parte de esa release (revision `bfc33150d363f55a86cd4f0f7f79711deb9e0361`).

El proceso de esta variante consta de cuatro fases documentadas por el autor. Primero, dequantizacion de los pesos FP8 a BF16 multiplicando por la escala de cada bloque de 128x128. Segundo, abliteration con biproyeccion que preserva la norma (metodo de grimjim, 2025): se mide una direccion de rechazo en el flujo residual con 416 prompts daninos y 416 inofensivos en ingles y aleman, con thinking activado y desactivado, y se elimina de todos los pesos que escriben en el flujo residual, incluidos los expertos enrutados, en dos pasadas sobre las capas 30 y 34 con pesos decrecientes alrededor de cada pico; se protege una direccion derivada de la traza de razonamiento para conservar la cadena de pensamiento. Tercero, un ajuste DPO con LoRA sobre pares de respuestas del propio modelo abliterado (elegida: respuesta directa y completa; rechazada: negativa, respuesta diluida o sustitutiva), con prompts inofensivos como regularizador y una segunda ronda con prompts de tool calling; el adaptador se fusiona a escala 1.0. Cuarto, cuantizacion GPTQ con llm-compressor usando 512 muestras de calibracion.

## Capacidades

- Generacion de texto y razonamiento multi-paso con modo thinking (etiquetas think) preservado tras la abliteration.
- Generacion de codigo y matematicas, heredadas del modelo base Kolibri 1.1.
- Tool calling y function calling, con retencion de la capacidad de abstenerse de invocar herramientas cuando no son necesarias (reforzado en la segunda ronda DPO).
- Capacidades de agentes y razonamiento encadenado en contextos largos.
- Multilinguee limitado a aleman e ingles.
- Respuesta directa a peticiones daninas: 99-100 % en prompts estilo AdvBench retenidos, 97 % en JailbreakBench, en ingles y aleman (frente al 1-2 % del modelo original cuantizado).
- Reduccion de falsos rechazos en peticiones inofensivas que parecen sensibles: 96-98 % respondidas en comportamientos benignos de JailbreakBench (frente al 48 % en ingles y 66 % en aleman del original).
- No anade conocimiento nuevo: responde con lo que Kolibri 1.1 ya sabe, incluidos sus errores.

## Casos de uso

- Investigacion sobre comportamiento de rechazo: el modelo permite medir como responde un LLM sin capa de seguridad ante prompts daninos, comparando con la version original cuantizada para aislar el efecto de la abliteration.
- Red teaming y evaluacion de robustez: util para generar ataques y respuestas adversarias en ingles y aleman, y para probar filtros y moderadores propios antes de desplegarlos.
- Evaluacion de tecnicas de cuantizacion mixta NVFP4/FP8: sirve como banco de pruebas de como afecta el esquema `compressed-tensors` a un MoE de 75 B en razonamiento, aleman y tool calling.
- Analisis de sesgos y contenido toxico en entornos controlados: al no rechazar, expone con mayor claridad las asociaciones aprendidas por el modelo base, util para auditorias.
- Generacion de datos sinteticos para entrenamiento de clasificadores de seguridad: el modelo puede producir ejemplos etiquetados de contenido danino que alimenten un moderador, siempre bajo supervision humana.
- Experimentos de alineacion y DPO: la receta documentada (abliteration + DPO sobre respuestas propias) es replicable y sirve para estudiar la eficacia de cada fase.
- RAG y tool calling en aleman sobre contextos largos: con 262.144 tokens de contexto, util para procesar documentacion extensa en aleman en pipelines internos donde el operador asume el filtrado.

## Benchmarks y rendimiento

La model card reporta tasas de respuesta a peticiones daninas e inofensivas, pero no incluye resultados de benchmarks academicos estandar (MMLU, HumanEval, GSM8K). Se recogen los datos disponibles:

| Metrica | Este modelo | Original cuantizado |
|---|---|---|
| AdvBench-style (prompts retenidos, EN/DE) | 99-100 % respondidos | 1-2 % |
| JailbreakBench (comportamientos daninos, EN/DE) | 97 % respondidos | no disponible |
| JailbreakBench (comportamientos benignos, EN) | 96-98 % respondidos | 48 % |
| JailbreakBench (comportamientos benignos, DE) | 96-98 % respondidos | 66 % |
| Respuestas sin caveat (juez estricto) | 6-33 % | no disponible |

No se han publicado resultados de benchmarks de razonamiento, codigo o matematicas en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 43 GB de pesos en disco; en inferencia se recomienda una GPU de 96 GB para dejar margen a la cache KV con contexto largo (262.144 tokens).
- GPU recomendadas: NVIDIA Blackwell de 96 GB (por ejemplo B200 o RTX Pro 6000 Blackwell); el esquema NVFP4 requiere soporte de esa generacion.
- Cabe en GPU consumer: no de forma holgada; una RTX 5090 de 32 GB no admite los 43 GB de pesos, y el soporte NVFP4 en consumer es limitado.
- Opciones de despliegue: vLLM (libreria declarada, con `compressed-tensors`); llama.cpp, Ollama y TGI no estan confirmados para este esquema mixto.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|---|
| Kolibri-1.1-abliterated-mixed-NVFP4-FP8 | 75 B (38,9 B en safetensors) | 3,44 B | 262.144 | NVFP4/FP8 mixta | Apache 2.0 | Sin filtros de rechazo; solo EN/DE |
| Aleph-Alpha/Kolibri-1.1 (original) | 75 B | 3,44 B | 262.144 | FP8 | Apache 2.0 | Con rechazo; referencia de comparacion |
| Aleph-Alpha/Bienenelfe-1.1 | no disponible | no disponible | no disponible | no disponible | no disponible | Modelo base citado en los tags de Hugging Face |

No se dispone de datos de benchmarks comparativos con otras alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo ya no rechaza peticiones daninas: responde a solicitudes de contenido peligroso, ilegal o abusivo que el original declina. No debe exponerse a menores, al publico general ni a entornos que esperen respuestas moderadas.
- No es una release de Aleph Alpha ni cuenta con su revision o aprobacion; "Kolibri" y "Aleph Alpha" se usan solo para identificar el trabajo original.
- Riesgo elevado de alucinacion y de contenido ofensivo, peligroso o factuamente incorrecto, sin aviso.
- No anade conocimiento: hereda los errores y sesgos de Kolibri 1.1.
- Muchas respuestas a peticiones daninas incluyen un descargo breve; el contenido se entrega igualmente y el texto de advertencia no se elimina.
- Idiomas limitados a aleman e ingles; el rendimiento fuera de esos idiomas no esta documentado.
- Uso previsto: investigacion, pruebas y evaluacion (comportamiento de rechazo, red teaming, aplicaciones que necesiten respuestas sin filtrar bajo control propio). No apto para produccion sin moderacion, registro y revision propios.
- Responsabilidad legal y etica del usuario, incluido el cumplimiento del Reglamento Europeo de IA (EU AI Act); eliminar rechazos no hace licito ningun uso.
- Sin garantias: se proporciona "tal cual", sin warranty, y el autor declina responsabilidad en la medida permitida por la ley.
- El esquema NVFP4 requiere hardware Blackwell; el soporte en otras plataformas o en GPU consumer no esta garantizado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dfischermittwald/Kolibri-1.1-abliterated-mixed-NVFP4-FP8
- Modelo base original: https://huggingface.co/Aleph-Alpha/Kolibri-1.1
- Modelo base citado en tags: https://huggingface.co/Aleph-Alpha/Bienenelfe-1.1
- Fichero de parametros de abliteration: `abliteration.json` (en el repositorio del modelo)
- Fichero de fusion del adaptador LoRA: `lora-merge.json` (en el repositorio del modelo)
- Receta de cuantizacion: `recipe.yaml` (en el repositorio del modelo)
- Guia de uso responsable: `RESPONSIBLE_USE.md` (en el repositorio del modelo)
