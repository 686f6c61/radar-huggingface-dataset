# halt95/Qwen4-35B-A3B-W4A16-Merlin

## Resumen

Qwen4-35B-A3B-W4A16-Merlin es una cuantizacion de 4 bits de los expertos enrutados del modelo Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) desarrollado por Alibaba Qwen con 35B parametros totales y 3B activos por token, al que se anaden una tabla n-gram de 20B parametros (PLE) y una cabeza MTP de 2B, ademas de torre de vision. La build la publica el usuario halt95 y esta pensada para servir el modelo completo, incluido su contexto de 1.048.576 tokens, en dos o cuatro GPU de 24 GB (RTX 3090). Resuelve el problema de desplegar un MoE de 35B con contexto de un millon de tokens en hardware de consumo Ampere.

La innovacion clave es que solo los expertos enrutados (256 por capa, 8 activos) se cuantizan a INT4 W4A16 con la receta AutoRound de Intel (group size 128, simetrico, 200 iteraciones, calibracion de 128 x 2048 tokens), mientras que la atencion lineal Gated DeltaNet, las capas de atencion, los expertos compartidos, el router, la cabeza MTP y `lm_head` permanecen en BF16. La tabla PLE n-gram (19.1 GiB) y el embedding de tokens (0.95 GiB) se mantienen en RAM del host, de modo que solo 22.3 GiB de pesos van a las GPU. El paquete total son 42.3 GiB.

El checkpoint requiere el motor Merlin 3.0.2.4 o posterior, un fork de vLLM optimizado para Ampere y Ada con cache KV en FP8. Segun el autor, alcanza 192.6 tok/s de decodificacion en cuatro RTX 3090 y 178.3 tok/s en dos, con decodificacion especulativa MTP activada y un acierto de aguja en 1M tokens en ambas configuraciones. La licencia es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido con atencion lineal Gated DeltaNet, atencion estandar, tabla n-gram PLE y cabeza MTP; torre de vision |
| Parametros totales | 56.823.261.843 (dato real de safetensors; incluye 35B del MoE, ~20B de tabla n-gram y ~2B de cabeza MTP) |
| Parametros activos | 3B por token (8 de 256 expertos enrutados por capa) |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantizacion | Expertos enrutados INT4 W4A16 (AutoRound, group size 128, simetrico); resto BF16; tabla PLE FP8 (rama `main`) o BF16 (rama `ple-bf16`); cache KV FP8 |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (layout `compressed-tensors`), 40 ficheros de expertos por capa + 33 shards del resto |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un MoE con 256 expertos enrutados por capa de los que se activan 8 por token, combinando capas de atencion lineal Gated DeltaNet con capas de atencion estandar, lo que reduce el coste de atencion en contextos largos. Incluye una tabla n-gram PLE (probablemente "parametric long-context embedding" o similar) de unos 20B parametros que actua como memoria de contexto, una cabeza MTP (multi-token prediction) de 2B usada para decodificacion especulativa, y una torre de vision que habilita el pipeline image-text-to-text. Los detalles de entrenamiento del modelo base (numero de tokens, composicion del dataset, RLHF/DPO) no estan disponibles en la informacion proporcionada.

Esta build concreta no reentrena nada: cuantiza solo los expertos enrutados a INT4 con la receta AutoRound de Intel (200 iteraciones, calibracion de 128 secuencias de 2048 tokens) y deja el resto de tensores en BF16 sin tocar. La tabla PLE se guarda en FP8 con una escala global unica (rama `main`) o en BF16 (rama `ple-bf16`), y ambas variantes comparten el resto de tensores. En tiempo de servicio, la tabla PLE y el embedding de tokens residen en RAM del host, mientras que los pesos cuantizados se reparten entre las GPU (unos 11.7 GiB por tarjeta en dos RTX 3090). La decodificacion especulativa se apoya en la cabeza MTP y la cache KV se cuantiza a FP8 con escalas calibradas incluidas en `qsa_kv_scales.json`.

## Capacidades

- Generacion de texto y razonamiento con modo de esfuerzo configurable (el valor por defecto servido es "high").
- Comprension de imagenes y texto (pipeline image-text-to-text) mediante la torre de vision en BF16.
- Contexto largo real de 1M tokens, con acierto de aguja verificado en 1M sobre dos y cuatro RTX 3090.
- Decodificacion especulativa mediante cabeza MTP, que acelera la generacion.
- Capacidades de mezcla de expertos con 8 expertos activos por token, lo que reduce el coste computacional por token frente a un denso de 35B.
- Soporte multilingue limitado al ingles segun los metadatos del repositorio.
- Tool calling y comportamiento agentico: no disponible en la informacion proporcionada.
- Capacidades de audio: no disponible.

## Casos de uso

- Analisis de documentos largos en ingles: informes, contratos o expedientes de cientos de miles de tokens que caben en la ventana de 1M sin trocear, aprovechando la tabla PLE y la atencion lineal para mantener el coste de atencion acotado.
- Procesamiento de imagenes y texto combinados: extraccion de datos de capturas, diagramas o documentos escaneados y respuesta en lenguaje natural, gracias a la torre de vision integrada.
- Despliegue en laboratorio con GPU de consumo: servir un MoE de 35B con contexto completo en dos o cuatro RTX 3090 de 24 GB, lo que permite a equipos pequenos experimentar con un modelo de escala grande sin clúster de datacenter.
- Investigacion sobre cuantizacion y decodificacion especulativa: la build separa expertos INT4 del resto BF16 y anade MTP, lo que la hace util para medir el impacto de W4A16 y de la prediccion multi-token en calidad y throughput.
- Generacion de codigo y texto tecnico en ingles: el modelo base esta orientado a tareas de razonamiento y codigo; la build mantiene `lm_head` y atencion en BF16 para preservar calidad en la salida.
- Evaluacion de contexto largo en produccion: pruebas de recuperacion de informacion (needle-in-a-haystack) a 1M tokens sobre hardware Ampere, con cache KV FP8 para reducir memoria.
- Servicio de chat multi-turno con prompts largos: el throughput medido (178-192 tok/s en decodificacion a 4K) permite interacciones fluidas con un solo flujo por GPU.

## Benchmarks y rendimiento

Datos de velocidad medidos por el autor con Merlin 3.0.2.4 en RTX 3090 a 220 W, un flujo, prompt de 4K, esfuerzo de razonamiento alto, MTP activado, una ejecucion por fila:

| Metrica | 4 x RTX 3090 | 2 x RTX 3090 |
|---|---|---|
| Decodificacion (tok/s) | 192.6 | 178.3 |
| Aguja en 1M tokens | encontrada | encontrada |
| Pesos en GPU | 22.3 GiB (reparto no indicado) | ~11.7 GiB por tarjeta |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM: 22.3 GiB de pesos en GPU en total; en dos RTX 3090 se cargan unos 11.7 GiB por tarjeta. La cache KV en FP8 anade memoria segun la longitud de contexto.
- RAM del host: 69 GiB disponibles para la build FP8 PLE por defecto (tabla PLE de ~19 GiB + embedding de 0.95 GiB); unos 88 GiB para la build BF16 PLE.
- GPU recomendadas: RTX 3090 (Ampere, sm86) validadas por el autor; otras GPU Ampere no probadas. GPU Ada mencionadas como objetivo del fork Merlin, pero sin mediciones publicadas.
- Cabe en GPU de consumo: si, en dos o cuatro RTX 3090 de 24 GB.
- Opciones de despliegue: exclusivamente el motor Merlin 3.0.2.4 o posterior (fork de vLLM); vLLM estandar y versiones anteriores de Merlin no fueron probadas.
- Latencia y throughput: 192.6 tok/s de decodificacion en cuatro RTX 3090 y 178.3 tok/s en dos, a 4K de prompt y un flujo.
- Tamano de descarga: 42.3 GiB (rama `main`, FP8 PLE); 61.4 GiB (rama `ple-bf16`).

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| halt95/Qwen4-35B-A3B-W4A16-Merlin | 56.8B (35B MoE + PLE + MTP) / 3B | 1M | Expertos INT4 W4A16, resto BF16, PLE FP8, KV FP8 | Apache-2.0 | Hugging Face, requiere Merlin |
| Qwen/Qwen4-35B-A3B (base) | 35B / 3B | 1M (segun model card de la build) | BF16 | Apache-2.0 (segun la build) | Hugging Face |
| Otras cuantizaciones de Qwen4-35B-A3B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de calidad para comparar el rendimiento frente a alternativas; la comparativa se limita a parametros, contexto, licencia y disponibilidad.

## Limitaciones y advertencias

- Solo soporta ingles segun los metadatos; el rendimiento en castellano no esta documentado.
- La build esta validada unicamente en RTX 3090 (Ampere, sm86); otras GPU, incluidas Ada y Hopper, no fueron probadas por el autor.
- Requiere Merlin 3.0.2.4 o posterior; no funciona con vLLM estandar ni con versiones anteriores de Merlin, lo que limita la portabilidad.
- La cuantizacion INT4 de los expertos puede degradar la calidad frente al modelo base BF16; no se han publicado benchmarks de calidad que lo cuantifiquen.
- La tabla PLE en FP8 usa una unica escala global, lo que puede introducir perdida de precision; existe la rama `ple-bf16` como alternativa, pero esta menos probada y sin mediciones propias de velocidad o calidad.
- El requisito de RAM del host (69 GiB u 88 GiB) es elevado y puede ser un cuello de botella en estaciones de trabajo modestas.
- Riesgo de alucinacion inherente al modelo base; no se documentan mitigaciones especificas en esta build.
- Sesgos conocidos del modelo base: no disponibles en la informacion proporcionada.
- Las cifras de velocidad y aguja son de una sola ejecucion por fila, sin repeticiones ni intervalos de confianza.
- Licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen4-35B-A3B y del motor Merlin por separado.

## Enlaces

- Hugging Face: https://huggingface.co/halt95/Qwen4-35B-A3B-W4A16-Merlin
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio del motor Merlin: https://github.com/halt95/merlin-engine
- Documentacion de Qwen4 en Merlin: https://github.com/halt95/merlin-engine/blob/merlin-v3.0.2.4/docs/merlin/qwen4.md
- Rama BF16 PLE: https://huggingface.co/halt95/Qwen4-35B-A3B-W4A16-Merlin/tree/ple-bf16
- Discord del autor: https://discord.gg/jVDYAwdGzt
- Ko-fi del autor: https://ko-fi.com/halt95
