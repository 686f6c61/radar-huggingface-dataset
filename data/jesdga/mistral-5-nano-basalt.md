# jesdga/Mistral-5-Nano-Basalt

## Resumen

Mistral-5-Nano-Basalt es un fichero de pesos cuantizado del modelo Mistral 5 Nano Preview (95B parámetros totales, ~7B activos por token), publicado por el usuario jesdga para su uso con Basalt, un motor de inferencia local para GPU NVIDIA Blackwell (sm_120) con API compatible con OpenAI y Anthropic. El modelo base es mistralai/NemoChonk-Nano-95B-A7B-Preview, una arquitectura MoE híbrida de Mistral con mezcladores DeltaProduct, atención dispersa y bloques MoE.

El fichero empaqueta en un único contenedor de 59,2 GB (55,15 GiB) los pesos, el tokenizador, el formato de chat, el codificador de visión y el bloque MTP (multi-token prediction) para decodificación especulativa. Los expertos enrutados conservan los bits MXFP4 originales de Mistral sin modificar; el resto de proyecciones se redondean a MXFP8 desde BF16. Es relevante porque permite ejecutar un modelo de 95B parámetros en una sola GPU Blackwell de 32 GB (clase RTX 5090) apoyándose en RAM del sistema para los expertos no residentes en VRAM.

Soporta hasta 1.048.576 tokens de contexto, visión, tool calling y modo de razonamiento con tres niveles de esfuerzo (low, high, max). La licencia es la Mistral 5 Ecosystem Open-Weight License, una MIT modificada con condiciones comerciales para proveedores de Model-as-a-Service y organizaciones con ingresos superiores a 1.000 millones de dólares.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrida: 72 bloques (32 mixers DeltaProduct, 8 atención dispersa, 28 MoE, 4 MLP densos) más bloque MTP |
| Parametros totales | 95B |
| Parametros activos | ~7B por token (top 10 de 512 expertos por capa) |
| Longitud de contexto | Hasta 1.048.576 tokens (por defecto 32.768 en Basalt) |
| Tipos de cuantizacion | MXFP4 (expertos enrutados y bloque MTP), MXFP8 (proyecciones de atención, expertos compartidos, MLP densos, mixers, cabeza de salida), BF16 (embeddings, routers, torre de visión), F32 (norms, convoluciones cortas, sesgos) |
| Idiomas soportados | No disponible |
| Licencia | Mistral 5 Ecosystem Open-Weight License (MIT modificada) |
| Formato de pesos | `.basalt` (contenedor propio de Basalt, 59,2 GB / 55,15 GiB) |

## Arquitectura y entrenamiento

El modelo base es una arquitectura MoE híbrida de Mistral con 72 bloques: 32 mixers DeltaProduct (mecanismo de estado recurrente), 8 capas de atención dispersa, 28 capas MoE y 4 capas MLP densas, más un bloque MTP adicional. Cada capa MoE dispone de 512 expertos con top 10, dimensión oculta de 3.072, anchura de experto de 4.096 y latente de 768.

El fichero de jesdga no reentrena: es una cuantización del checkpoint oficial de Mistral (revisión `9cd610c3f4de49ebdaed5ca745acee74757713d6`). Los expertos enrutados conservan los bits MXFP4 originales empaquetados sin cambios; el resto de componentes se redondean como máximo una vez desde BF16 a MXFP8 con escalas de bloque 32. La cabeza de salida se cuantiza a MXFP8, y el drafter MTP puntúa desde una copia de 2 bits creada al cargar, verificada por el modelo principal. No se dispone de información sobre el dataset de entrenamiento, número de tokens, composición ni si hubo RLHF o DPO en la información proporcionada.

## Capacidades

- Generación de texto con modo de razonamiento obligatorio y tres niveles de esfuerzo: low, high (por defecto) y max.
- Procesamiento de imágenes mediante torre de visión y adaptador (requiere `--vision dynamic` en Basalt).
- Tool calling / function calling con respuestas completas o en streaming (`tool_calls`).
- Decodificación especulativa nativa mediante bloque MTP: el drafter propone y el modelo principal verifica, garantizando que la salida es la del modelo.
- Contexto largo de hasta 1.048.576 tokens, con caché KV opcional en int8.
- Soporte de hasta 64 peticiones concurrentes en Basalt.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Atención al cliente automatizada: el modelo puede mantener conversaciones multi-turno con contexto de hasta 1M de tokens, útil para hilos largos con historial extenso y documentación de referencia.
- Generación de código en producción: soporta tool calling con respuestas estructuradas y streaming, integrable en pipelines que requieran invocar herramientas externas o APIs.
- Análisis de documentos con imágenes: la torre de visión integrada permite procesar capturas, diagramas o documentos escaneados junto a texto en una misma conversación.
- Razonamiento multi-paso con esfuerzo configurable: el modo thinking con niveles low/high/max permite ajustar el coste computacional según la complejidad de la tarea (triaje rápido frente a análisis profundo).
- Despliegue local en estaciones de trabajo con GPU Blackwell: una RTX 5090 de 32 GB más RAM del sistema (del orden del tamaño del fichero, ~59 GB) permite servir el modelo con API compatible con OpenAI y Anthropic sin depender de la nube.
- Servicio de inferencia de alta concurrencia: hasta 64 peticiones simultáneas con decodificación especulativa MTP, adecuado para entornos de desarrollo con múltiples usuarios.
- Asistentes agénticos con contexto largo: la combinación de tool calling, ventana de 1M tokens y razonamiento permite construir agentes que mantengan estado extenso entre pasos.

## Benchmarks y rendimiento

Rendimiento de decodificación medido con `basalt-bench`, `--kv int8`, una petición a la vez, RTX 5090 a 400 W (sola y con RTX 5060 Ti como peer). Tokens por segundo (conversación / salida estructurada / prosa):

| Tarjetas | Drafter | Conversación | Estructurada | Prosa |
|---|---|---:|---:|---:|
| 5090 | off | 204 | 203 | 203 |
| 5090 | MTP | 283 | 447 | 268 |
| 5090 + 5060 Ti | MTP | 302 | 435 | 302 |

Lectura de prompt en la 5090: 11.620 tok/s con 16K tokens de entrada y 11.956 tok/s con 64K.

Calidad frente a la versión original ejecutada con el fork de vLLM de Mistral (activaciones BF16), sobre la suite de calidad v2 de Basalt con el modelo pensando: KLD 0,00601, acuerdo top-1 del 97,32 %, ratio de perplejidad 1,00529. El autor advierte que el modo thinking hace estos números no directamente comparables con las model cards de otros modelos. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM: una GPU Blackwell de 32 GB (clase RTX 5090) aloja las proyecciones, las cachés y aproximadamente 270 de los 512 expertos por capa; el resto residen en RAM paginada (page-locked).
- RAM del sistema: planificar del orden del tamaño del fichero (~59 GB) para los expertos no residentes en VRAM.
- Segunda GPU opcional: con `--gpu-mode peer` (por ejemplo, una RTX 5060 Ti) se reparte una fracción de los expertos y se mejora la decodificación; el reparto por capas no está disponible.
- GPU compatibles: NVIDIA Blackwell (sm_120). No hay información sobre soporte en otras arquitecturas.
- Despliegue: motor Basalt 0.9.0 o posterior (`basalt serve`), con API compatible con OpenAI y Anthropic. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este fichero.
- Latencia y throughput: ver tabla de benchmarks (204-302 tok/s en decodificación según configuración; 11.620-11.956 tok/s en lectura de prompt).

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Formato / motor |
|---|---|---|---|---|---|
| Mistral-5-Nano-Basalt | 95B | ~7B | Hasta 1.048.576 | Mistral 5 Ecosystem Open-Weight (MIT modificada) | `.basalt`, motor Basalt (Blackwell) |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95B | ~7B | No disponible | Mistral 5 Ecosystem Open-Weight | Checkpoint original de Mistral, ejecutable con el fork de vLLM de Mistral |

No se dispone de información sobre otros modelos comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- El fichero solo es ejecutable con Basalt 0.9.0 o posterior y requiere GPU NVIDIA Blackwell (sm_120); no hay soporte documentado para otras arquitecturas o motores.
- Requiere una GPU de 32 GB más RAM del sistema del orden del tamaño del fichero (~59 GB); no cabe íntegramente en VRAM de una sola tarjeta consumer.
- El reparto por capas entre GPUs no está disponible; solo el modo peer reparte expertos.
- La licencia exige licencia comercial de Mistral para negocios de Model-as-a-Service y para organizaciones con ingresos superiores a 1.000 millones de dólares; debe conservarse el aviso de licencia del checkpoint original.
- El modelo siempre piensa antes de responder, lo que incrementa la latencia y el consumo de tokens frente a modelos sin modo thinking; los niveles low/high/max permiten mitigarlo parcialmente.
- Los números de calidad (KLD, top-1, PPL) se midieron con el modelo pensando y no son directamente comparables con otras model cards.
- Riesgo de alucinación y sesgos: no disponible en la información proporcionada.
- Idiomas soportados: no disponible; no se puede garantizar cobertura multilingüe.
- La cuantización MXFP8 del resto de componentes introduce una desviación menor frente al BF16 original (KLD 0,00601, acuerdo top-1 97,32 %).

## Enlaces

- Hugging Face: https://huggingface.co/jesdga/Mistral-5-Nano-Basalt
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Licencia del modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/blob/main/LICENSE.md
- Repositorio de Basalt: https://github.com/jesdga95/basalt
- Documentación de precisión: https://github.com/jesdga95/basalt/blob/main/docs/precision/mistral5.md
- Web de Basalt: https://basaltllm.com
