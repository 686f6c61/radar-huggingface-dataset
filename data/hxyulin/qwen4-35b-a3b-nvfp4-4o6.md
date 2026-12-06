# hxyulin/Qwen4-35B-A3B-NVFP4-4o6

## Resumen

Qwen4-35B-A3B-NVFP4-4o6 es una cuantizacion W4A16 en formato NVFP4 del modelo Qwen/Qwen4-35B-A3B, un transformer de tipo Mixture of Experts (MoE) desarrollado originalmente por el equipo Qwen de Alibaba. La cuantizacion la firma el usuario hxyulin y esta optimizada especificamente para el motor de inferencia Siphon, tambien del mismo autor. El objetivo es reducir el peso en VRAM de los expertos enrutados del MoE manteniendo la precision numerica mediante una receta de escalado adaptativo por bloques.

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con 40 capas y 256 expertos por capa, de los cuales se activan 3B de parametros por token sobre un total de aproximadamente 42.730 millones. La cuantizacion conserva en BF16 en disco las proyecciones densas, la atencion, las hyper-connections, el `lm_head` y la cabeza MTP incluida, mientras que los expertos enrutados se almacenan en NVFP4 (E2M1 con escalas de bloque E4M3 de grupo 16 y `weight_scale_2` F32 por tensor).

La relevancia de esta ficha es doble: por un lado documenta una tecnica de cuantizacion concreta (Four-Over-Six con busqueda MSE por bloque) que mejora la relacion senal-ruido de pesos frente a checkpoints NVFP4 W4A4 convencionales; por otro, advierte de que el checkpoint no es compatible con vLLM ni SGLang en su modo W4A4, ya que omite los tensores `input_scale`. Es, por tanto, un artefacto de proposito especifico para Siphon sobre GPUs Ada (sm_89) y Blackwell (sm_120a).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe), 40 capas, 256 expertos por capa, activacion de 3B parametros |
| Parametros totales | 42.730.400.404 (42,73 B) |
| Parametros activos | 3B (aproximado, segun nomenclatura A3B del modelo base) |
| Longitud de contexto | no disponible (el modelo base soporta contexto largo con atencion QSA dispersa; se evalua a 4K en la model card) |
| Tipos de cuantizacion | NVFP4 W4A16 para expertos enrutados (E2M1 + escalas E4M3 grupo 16 + `weight_scale_2` F32); BF16 en disco para densas, atencion, hyper-connections, `lm_head` y MTP; FP8 E4M3 para la tabla PLE n-gram reutilizada |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (128 shards), 46,9 GB de repo |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 40 capas y 256 expertos enrutados por capa, con un total de 42,73 mil millones de parametros y unos 3 mil millones activos por token. Incorpora atencion QSA (sparse attention) para contexto largo, hyper-connections y una cabeza MTP (multi-token prediction) empaquetada. La model card no detalla el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO; esos datos corresponden a la ficha del modelo base Qwen/Qwen4-35B-A3B, no incluida en la informacion disponible.

La innovacion de esta version es la receta de cuantizacion. Los expertos enrutados se cuantizan directamente desde BF16 a NVFP4 usando escalado adaptativo Four-Over-Six: para cada bloque se compara `amax / 4.0` frente a `amax / 6.0` y se combina con una busqueda de recorte (clipping) MSE de 11 pasos por bloque. A diferencia de los checkpoints NVFP4 W4A4 de ModelOpt, el `weight_scale_2` se calibra solo para precision de pesos (`amax / (6 * 448)`) en lugar de reservar rango dinamico para activaciones FP4, lo que segun el autor aporta entre +0,15 y +0,61 dB de SNR de pesos por experto al mismo tamano. Las proyecciones densas y el resto de componentes se conservan en BF16 en disco y Siphon las convierte a FP8 por fila al cargar (`--fp8-dense`), resultando en 19,07 GiB de VRAM de pesos. La tabla PLE n-gram de 128 shards reutiliza la tabla FP8 E4M3 y la escala global de RadixArk/Qwen4-35B-A3B-NVFP4.

## Capacidades

- Generacion de texto y razonamiento: hereda las capacidades del modelo base Qwen4-35B-A3B, incluyendo razonamiento matematico (evaluado en el corpus `math_reasoning`).
- Generacion de codigo: el corpus de evaluacion `code` sugiere soporte para tareas de programacion, aunque no se detallan benchmarks especificos.
- Contexto largo: la atencion QSA dispersa permite evaluar a 4K tokens en la model card; el limite maximo no se especifica.
- Decodificacion especulativa: incluye cabeza MTP empaquetada, activable con `--mtp` en Siphon (recomendado en GPUs de 32 GB como la RTX 5090).
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidades especiales: cuantizacion NVFP4 con escalas de bloque de grupo 16, compatible con motor Siphon; no incluye vision ni audio segun los datos disponibles.

## Casos de uso

- Inferencia local en RTX 4090: con 19,61 GiB de VRAM a capacidad 2048 y `--fp8-dense --kv fp8`, el modelo cabe en una GPU consumer de 24 GB y permite ejecutar un MoE de 42,73 B parametros en local con decodificacion de ~217 tok/s a B=1.
- Despliegue en RTX 5090 o RTX PRO 6000: con `--mtp` activado y 32 GB de VRAM, se aprovecha la cabeza MTP para decodificacion especulativa y mayor throughput en tareas interactivas.
- Evaluacion de tecnicas de cuantizacion: sirve como referencia reproducible para comparar Four-Over-Six + MSE frente a ModelOpt NVFP4 W4A4, con metricas de PPL y SNR documentadas sobre cuatro corpus deterministas.
- Generacion de codigo en local: el corpus `code` con PPL de 3,2904 sugiere un comportamiento estable en dominios de programacion, adecuado para asistentes de codigo en entornos sin GPU de datacenter.
- Razonamiento matematico asistido: el corpus `math_reasoning` (PPL 2,2634) indica buena fidelidad en dominios de razonamiento, util para prototipos de tutoria o verificacion de pasos.
- Procesamiento de contexto medio (hasta 4K tokens): la atencion QSA dispersa y la evaluacion a 4K lo hacen apto para resumen de documentos y analisis de conversaciones de longitud moderada en hardware consumer.
- Investigacion en motores de inferencia: al ser un checkpoint nativo de Siphon, permite validar el motor en GPUs sm_89 y sm_120a y comparar latencias y uso de VRAM frente a alternativas.

## Benchmarks y rendimiento

Resultados publicados en la model card, medidos en RTX 4090 con Siphon `--fp8-dense --kv fp8` sobre 4 corpus deterministas (10.236 posiciones puntuadas, incluyendo contexto 4K con QSA dispersa):

| Metrica | RadixArk/Qwen4-35B-A3B-NVFP4 | Qwen4-35B-A3B-NVFP4-4o6 | Delta |
|---|---:|---:|---:|
| VRAM (`cap=2048`) | 19,61 GiB | 19,61 GiB | +0,00 GiB |
| Decode `B=1` (128 pasos, RTX 4090) | 216,8 tok/s | 216,9 tok/s | +0,0% |
| `wikitext2` PPL (2.048 tok) | 4,9688 | 4,9434 | -0,51% |
| `code` PPL (2.048 tok) | 3,3043 | 3,2904 | -0,42% |
| `math_reasoning` PPL (2.048 tok) | 2,2916 | 2,2634 | -1,23% |
| `long_ctx_4k` PPL (4.096 tok, QSA dispersa) | 5,1654 | 5,1582 | -0,14% |
| PPL ponderada por token (10.236 pos) | 3,9843 | 3,9648 | -0,49% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 19,61 GiB con `--fp8-dense --kv fp8` y capacidad 2048; 19,07 GiB solo de pesos tras la conversion a FP8 por fila de las capas densas.
- GPUs soportadas: sm_89 (RTX 4090) y sm_120a (RTX 5090, RTX PRO 6000). No se mencionan A100 ni H100, y el checkpoint no es compatible con vLLM ni SGLang en modo W4A4.
- Cabe en GPU consumer: si, en RTX 4090 (24 GB) y RTX 5090 (32 GB). En RTX 5090 se recomienda activar `--mtp`.
- Opciones de despliegue: Siphon es el unico motor soportado segun la model card (`qwen4 /ruta --fp8-dense --kv fp8 --capacity 4096`). llama.cpp, Ollama, vLLM y TGI no estan soportados para este checkpoint.
- Latencia y throughput: 216,9 tok/s en decodificacion B=1 sobre RTX 4090 con 128 pasos. No se publican datos de prefill ni de throughput con lotes mayores.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Motor soportado |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-NVFP4-4o6 (este) | 42,73 B (3 B activos) | no disponible (evaluado a 4K) | NVFP4 W4A16 + BF16 densas | Apache 2.0 | Siphon (sm_89, sm_120a) |
| RadixArk/Qwen4-35B-A3B-NVFP4 | 42,73 B (3 B activos) | no disponible | NVFP4 (W4A4 ModelOpt) | Apache 2.0 | vLLM, SGLang, Siphon |
| Qwen/Qwen4-35B-A3B (base) | 42,73 B (3 B activos) | no disponible | BF16 | Apache 2.0 | Multiples (vLLM, TGI, llama.cpp, etc.) |

La comparativa se limita a las variantes del mismo modelo base porque la informacion proporcionada no incluye otros modelos de la misma categoria. Frente a RadixArk, este checkpoint mejora la PPL ponderada un 0,49% al mismo uso de VRAM y throughput, pero pierde compatibilidad con vLLM y SGLang. Frente al base BF16, ofrece una reduccion sustancial de VRAM a costa de una perdida de precision no cuantificada en la model card.

## Limitaciones y advertencias

- Compatibilidad restringida: es un checkpoint W4A16 que omite intencionadamente los tensores `input_scale` de W4A4; no funciona como reemplazo directo en vLLM ni SGLang.
- Dependencia de Siphon: solo se ha validado con el motor Siphon del mismo autor; no hay garantias de funcionamiento en otros motores.
- Hardware limitado: soporte declarado unicamente para sm_89 y sm_120a; no se mencionan A100, H100 ni otras arquitecturas.
- Sesgos conocidos: no disponible en la informacion proporcionada; se heredan los del modelo base Qwen4-35B-A3B.
- Riesgo de alucinacion: no cuantificado en la model card; la evaluacion se limita a perplejidad sobre cuatro corpus, no a tasas de alucinacion.
- Limitaciones de contexto e idioma: la longitud maxima de contexto no se especifica y la evaluacion de contexto largo se limita a 4K tokens; los idiomas soportados no estan documentados.
- Perdida de precision por cuantizacion: la PPL empeora entre un 0,14% y un 1,23% segun el corpus respecto a la variante RadixArk; no hay datos frente al modelo base BF16.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta, creado y actualizado el mismo dia (2026-12-06), lo que reduce la validacion por parte de la comunidad.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y de los shards PLE reutilizados de RadixArk (ambos Apache 2.0 segun la model card).

## Enlaces

- Hugging Face del modelo: https://huggingface.co/hxyulin/Qwen4-35B-A3B-NVFP4-4o6
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint NVFP4 de referencia (RadixArk): https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- Motor Siphon: https://github.com/hxyulin/siphon-engine
