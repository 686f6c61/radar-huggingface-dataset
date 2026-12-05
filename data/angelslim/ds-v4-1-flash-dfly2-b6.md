# AngelSlim/DS-V4.1-Flash-DFly2-B6

## Resumen

DS-V4.1-Flash-DFly2-B6 es un modelo *drafter* de decodificacion especulativa (speculative decoding) para el modelo objetivo DeepSeek-V4.1-Flash, publicado por el usuario AngelSlim y entrenado con el framework AngelSpec de Tencent. No es un modelo de lenguaje autonomo: es un componente auxiliar de 14.400 millones de parametros que se despliega junto al modelo objetivo y cuya unica funcion es proponer bloques de tokens candidatos que el modelo grande verifica en paralelo, acelerando asi la generacion sin alterar la distribucion de salida.

La innovacion principal es su naturaleza DFly2: un drafter de tres capas MoE que no mantiene cache KV propia. Cada una de sus tres capas se empareja con una capa con atencion dispersa (DSA) del objetivo (capas 28, 32 y 36) y lee el KV ya cacheado por esa capa, en las posiciones que el indexer del objetivo ya ha seleccionado. Esto elimina el coste de memoria y de computo asociado a una cache propia y hace que el coste de drafting sea constante independientemente de la longitud de contexto.

El modelo se distribuye en precision FP8 (expertos enrutados en FP4, resto en BF16), con pesos en safetensors y un tamano de repositorio de 8,8 GB. Su relevancia actual radica en que aborda uno de los cuellos de botella practicos del despliegue de modelos grandes: reducir la latencia y aumentar el throughput en inferencia de alta concurrencia sin incrementar el consumo de memoria KV.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DFly2 drafter: 3 capas MoE con KV sharing e index sharing sobre capas DSA del objetivo |
| Parametros totales | 14.400.493.794 |
| Parametros activos | no disponible |
| Longitud de contexto | Entrenado a 32.768 tokens; lee contexto arbitrario mediante seleccion top-512 + ventana de 128 tokens |
| Tipos de cuantizacion | FP8 (repositorio), expertos enrutados en FP4, resto BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

DFly2 es un drafter de decodificacion especulativa por bloques de tamano 6 (un token ancla mas 5 tokens de borrador). Consta de tres capas MoE con 128 expertos enrutados cada una. Cada capa de borrador se empareja con una capa del objetivo que ejecuta su propio indexer (capas 28, 32 y 36), de modo que cada capa lee una vista distinta del contexto. La inicializacion copia la atencion de la capa emparejada y 128 de sus expertos enrutados (con sus filas de router y sesgos). El estado oculto de la ultima capa del objetivo se inyecta fusionado con el embedding del ancla y con compuerta en la ranura del ancla. La correccion intra-bloque combina una correccion oculta, una atencion de contexto y una atencion de prefijo con compuerta, ranura a ranura. El embedding y la cabeza LM se comparten con el objetivo y no se almacenan en el repositorio.

En cada paso de drafting lee las posiciones que el indexer disperso del objetivo selecciono para el token anterior al bloque (top-512) mas una ventana cercana de 128 tokens, lo que suma 646 claves por paso con el bloque de 6 tokens, con independencia de la longitud de contexto. Esta seleccion, hecha un paso antes, cubre entre 0,873 y 0,880 de la masa top-k que cada token posterior del bloque seleccionaria, frente a 0,147-0,175 de una ventana del mismo tamano. El entrenamiento usa el corpus DFly-SFT: 989.861 conversaciones y 7.420 millones de tokens de datasets publicos, en diez dominios de capacidad, con muestras limitadas a 32.768 tokens, 61,6% con traza de razonamiento explicita y 34,9% por encima de 8K tokens; el corpus esta deduplicado globalmente y descontaminado frente a doce conjuntos de evaluacion DeepSpec mediante prueba de solapamiento de n-gramas.

## Capacidades

- Generacion de tokens candidatos para decodificacion especulativa por bloques de tamano 6.
- Lectura de contexto de longitud arbitraria sin cache KV propia, mediante seleccion top-512 mas ventana de 128 tokens.
- Aprovechamiento de los aciertos de prefix-cache del objetivo: cada acierto del objetivo es tambien un acierto del drafter.
- Funcionamiento con el modo de razonamiento (thinking) del objetivo activado o desactivado, y a temperaturas 0 y 1.
- Generalizacion mas alla de su longitud de entrenamiento de 32K en conjuntos agenticos.
- No soporta tool calling, vision, audio ni generacion autonoma: su unica funcion es el drafting.
- Idiomas soportados: no disponibles.

## Casos de uso

- Servicio de inferencia de alta concurrencia: al no anadir cache KV propia, el mismo pool de KV alberga 1,73 veces mas peticiones a 32K tokens, lo que permite atender mas usuarios simultaneos con el mismo hardware.
- Despliegue con desagregacion prefill-decode: el drafter no necesita ocupar instancias de prefill, simplificando el reparto de recursos entre las dos fases.
- Aceleracion de cargas de codigo en produccion: en CodeSpan 64K entrega un 62% mas de throughput que DSpark a igual velocidad de decodificacion por usuario.
- Asistentes de ingenieria de software (SWE): en SWE 64K alcanza un 81% mas de throughput que DSpark, adecuado para tareas agenticas con prompts largos.
- Chat de texto corto con muchos usuarios: un 28% mas de throughput que DSpark en texto corto a igual velocidad por usuario.
- Razonamiento de formato largo: el 61,6% de las muestras de entrenamiento con traza de razonamiento y el 34,9% por encima de 8K tokens lo hacen adecuado para tareas de razonamiento extendido donde el objetivo genera cadenas largas.
- Reduccion de latencia en pipelines existentes: se integra via decodificacion especulativa de vLLM (soporte en progreso) sobre un despliegue de DeepSeek-V4.1-Flash ya existente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible con cifras absolutas de MMLU, HumanEval o GSM8K. La model card proporciona metricas comparativas frente a DFlash y DSpark (entrenados con la misma receta y datos), resumidas a continuacion:

| Metrica | DFly2 | DSpark | Notas |
|---|---|---|---|
| Longitud aceptada media, general (T=0 / T=1, sin thinking) | 4,12 / 3,88 | no disponible | Mayor aceptacion en todos los benchmarks |
| Longitud aceptada media, agentico (T=0 / T=1, sin thinking) | 4,06 / 3,75 | 3,35 / 3,08 | DSpark cae de 3,81 / 3,51 en general |
| Cobertura de masa top-k de la seleccion anticipada | 0,873-0,880 | 0,147-0,175 (ventana mismo tamano) | Cobertura frente a ventana equivalente |
| Coste de drafting sobre paso de decode | 4%-6% (lectura fija 128-2K) | 14%-23% a 128K (cache propia) | Coste constante en DFly2 |
| Throughput relativo, texto corto | +28% vs DSpark | linea base | A igual velocidad por usuario |
| Throughput relativo, CodeSpan 64K | +62% vs DSpark | linea base | A igual velocidad por usuario |
| Throughput relativo, SWE 64K | +81% vs DSpark | linea base | A igual velocidad por usuario |
| Peticiones en pool KV a 32K | 1,73x | linea base | Sin cache KV propia |

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 8,8 GB en FP8 con expertos en FP4; el consumo real depende del modelo objetivo DeepSeek-V4.1-Flash, que debe residir en memoria junto al drafter.
- No cabe en GPU de consumo de forma aislada como modelo autonomo: requiere el objetivo completo, por lo que el conjunto excede la VRAM de una RTX 4090.
- GPU recomendadas: no disponibles de forma explicita; por el perfil del objetivo, se orienta a aceleradores de centro de datos (A100, H100 o equivalentes) con memoria suficiente para el objetivo mas el drafter.
- Opciones de despliegue: vLLM con decodificacion especulativa (soporte en progreso segun la model card); no se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: el coste de drafting es del 4%-6% de un paso de decode a cualquier longitud de contexto; el throughput mejora entre un 28% y un 81% frente a DSpark segun carga.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| DS-V4.1-Flash-DFly2-B6 | Drafter DFly2, 3 capas MoE | 14,4B | Entrenado a 32K; lee contexto arbitrario | Apache 2.0 | Sin cache KV propia; mayor aceptacion y throughput que DSpark |
| DFlash | Drafter (misma receta y datos) | no disponible | no disponible | no disponible | Superado por DFly2 en aceptacion en todos los benchmarks |
| DSpark | Drafter (misma receta y datos) | no disponible | no disponible | no disponible | Cache KV propia; cae en agentico y a 128K (14%-23% de coste) |

No se dispone de datos de parametros, contexto ni licencia de DFlash y DSpark en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: debe desplegarse junto a DeepSeek-V4.1-Flash; no genera respuestas por si mismo.
- El soporte en vLLM esta "en progreso" segun la model card, por lo que la integracion en produccion puede requerir trabajo adicional.
- Entrenado a 32.768 tokens; aunque generaliza en conjuntos agenticos, la aceptacion puede degradarse fuera de ese regimen.
- Idiomas soportados no disponibles: no se puede garantizar cobertura multilingue.
- Depende de la estructura interna del objetivo (capas DSA 28, 32 y 36 e indexer); no es portable a otros modelos.
- Riesgo de sesgos y alucinacion: no documentado en la informacion disponible; al heredar la distribucion del objetivo, cualquier sesgo del objetivo se mantiene.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo objetivo DeepSeek-V4.1-Flash por separado.
- Las cifras de throughput y aceptacion son relativas a DSpark/DFlash con la misma receta; no se ofrecen numeros absolutos de latencia.

## Enlaces

- Hugging Face: https://huggingface.co/AngelSlim/DS-V4.1-Flash-DFly2-B6
- Modelo objetivo: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash
- Informe tecnico (arXiv): https://arxiv.org/abs/2607.25852
- Paper DFly2 (arXiv): https://arxiv.org/abs/2611.34776
- Documentacion AngelSpec: https://angelspec.readthedocs.io
- Repositorio GitHub AngelSpec: https://github.com/Tencent/AngelSpec
- Coleccion Hugging Face AngelSpec: https://huggingface.co/collections/AngelSlim/angelspec
