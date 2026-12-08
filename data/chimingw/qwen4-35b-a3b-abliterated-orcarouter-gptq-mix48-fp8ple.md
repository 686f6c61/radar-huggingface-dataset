# chimingw/Qwen4-35B-A3B-Abliterated-OrcaRouter-GPTQ-MIX48-FP8PLE

## Resumen

Qwen4-35B-A3B-Abliterated-OrcaRouter-GPTQ-MIX48-FP8PLE es una cuantizacion mixta calibrada (INT4/INT8, ~5,47 bits efectivos por experto) del modelo `orcarouter/Qwen4-35B-A3B-abliterated`, que a su vez deriva del `Qwen/Qwen4-35B-A3B` oficial. El autor es `chimingw`, y el artefacto esta pensado para ejecutarse en dos GPUs Ampere de 24 GB (RTX 3090, `sm_86`) mediante tensor parallelism `TP=2` en vLLM, con soporte de vision y decodificacion especulativa DFlash2.

La arquitectura es un transformer MoE multimodal (`Qwen4MoeForConditionalGeneration`) de 40 capas, con 256 expertos enrutados (8 activos por token mas 1 compartido), atencion hibrida lineal/completa y una capa MTP. El modelo declara ~35B parametros totales y ~3B activos por token, mas una tabla PLE de n-gramas de ~20,5B parametros en FP8 E4M3. La longitud de contexto nativa es de 1.048.576 tokens.

La relevancia de esta ficha radica en que demuestra una via practica para servir un modelo MoE de gran contexto y capacidad multimodal en hardware de consumo profesional, manteniendo en BF16 las partes sensibles (atencion, embeddings, encoder visual, expertos compartidos) y cuantizando solo los expertos enrutados y la cabeza MTP. La variante "abliterated" elimina los mecanismos de rechazo del modelo base, lo que tiene implicaciones directas para su uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `Qwen4MoeForConditionalGeneration` (MoE multimodal, 40 capas, atencion hibrida lineal/completa, 1 capa MTP) |
| Parametros totales | ~35B segun model card; 45.146.319.507 segun safetensors (incluye tabla PLE) |
| Parametros activos | ~3B por token (8 de 256 expertos enrutados + 1 compartido) |
| Longitud de contexto | 1.048.576 tokens nativos; 873.216 verificados en 2x RTX 3090 con vision y DFlash2 |
| Tipos de cuantizacion | GPTQ INT4 (`group_size=32`, simetrico) en expertos enrutados; INT8 por canal con MSE-clipping en 11 capas; FP8 E4M3 en tabla PLE; BF16 en resto de pesos; ~5,47 bits efectivos por experto |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (`compressed-tensors`, `pack-quantized`), 34 shards |

## Arquitectura y entrenamiento

El modelo base es un MoE multimodal de Qwen con 40 capas, 256 expertos enrutados y 8 activos por token, mas un experto compartido y una capa MTP (multi-token prediction) para decodificacion especulativa. La atencion es hibrida, combinando capas lineales y de atencion completa, lo que reduce el coste de memoria del KV cache en contextos largos. Incluye un encoder visual (`visual`) que se preserva integro en BF16, y una tabla PLE de n-gramas de aproximadamente 20,5B parametros en FP8 E4M3 (11 shards, 19,07 GiB) que se puede offloadear a RAM de host o disco.

Este artefacto concreto no ha sido entrenado ni afinado: solo cuantiza los pesos de expertos enrutados y la cabeza MTP del release BF16 de OrcaRouter (revision `4ef6fe6da5a1543b5b8f41de884a17c3ce3430fc`) y los empareja con la tabla PLE FP8 oficial de Qwen. La receta GPTQ-MIX48 aplica GPTQ INT4 calibrado (Hessian sobre 96 secuencias de 2048 tokens mixtas de prosa, codigo y chat de razonamiento, con `damp=0.01`) a 29 capas de expertos y mantiene 11 capas criticas en INT8 por canal con MSE-clipping (capas 15, 16, 23, 24, 27, 28, 31, 32, 35, 36 y 39). El resto de pesos (embeddings, `lm_head`, atencion, expertos compartidos, routers `mlp.gate`, hyper-connections y encoder visual) se conserva en BF16. La integridad se verifico con 0 discrepancias en 95.849 tensores y SHA-256 en 38/38 ficheros transferidos. La variante "abliterated" procede del modelo base de OrcaRouter y elimina los comportamientos de rechazo.

## Capacidades

- Generacion de texto y razonamiento multi-turno con contexto de hasta 1.048.576 tokens.
- Procesamiento de imagen y texto (pipeline `image-text-to-text`), con encoder visual en BF16; el video esta deshabilitado o no probado en el perfil por defecto para 3090.
- Razonamiento multi-paso y modo de decodificacion especulativa DFlash2 (`k=7`) para acelerar la generacion.
- Soporte de tool calling y function calling (heredado del modelo base Qwen4; no detallado explicitamente en la model card de esta cuantizacion).
- Capacidades multilingues limitadas a ingles y chino segun los metadatos del repositorio.
- Capacidad de "uncensored" o abliterated: el modelo no aplica los filtros de rechazo del modelo original.
- Compatible con vLLM en tensor parallelism `TP=2` y KV cache en FP8.

## Casos de uso

- Despliegue en estaciones de trabajo con 2x RTX 3090: el modelo cabe en 48 GB de VRAM combinada con `UTIL=0.95`, lo que permite servir un MoE de ~35B con vision y contexto de hasta 873.216 tokens en hardware de consumo profesional.
- Analisis de documentos largos con imagenes: gracias al contexto de ~873k tokens verificados, se pueden procesar manuales, informes o expedientes completos junto con sus figuras en una sola pasada, sin trocear el contenido.
- Asistencia tecnica y atencion al cliente multi-turno: la ventana de contexto permite mantener historiales extensos y adjuntar capturas o diagramas, manteniendo coherencia a lo largo de conversaciones largas.
- Generacion de codigo en pipelines de CI/CD: al conservar en BF16 la atencion y los expertos compartidos, el modelo mantiene calidad en tareas de codigo; su integracion via vLLM permite exponerlo como endpoint compatible con OpenAI para herramientas de revision automatica.
- Investigacion sobre alineacion y seguridad: la variante abliterated permite estudiar el comportamiento del modelo sin mecanismos de rechazo, util para analisis de sesgos, robustez y evaluacion de riesgos.
- Prototipado multimodal en local: con el encoder visual en BF16 y soporte de hasta 4 imagenes en el perfil de 3090, sirve para experimentar con tareas de imagen-texto sin depender de APIs externas.
- Evaluacion de tecnicas de cuantizacion: la receta GPTQ-MIX48 con capas mixtas INT4/INT8 y tabla PLE FP8 es un caso de estudio reproducible para medir el impacto de la cuantizacion selectiva en MoE.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card unicamente reporta metricas de despliegue medidas en 2x RTX 3090 con vLLM `TP=2`, DFlash2 (`k=7`), KV cache FP8, `MAXLEN=873216`, `MAXSEQS=8` y `UTIL=0.95`: contexto verificado de 873.216 tokens, pool KV de 875.265 tokens y concurrencia de ventana completa `1.00x`. No se aportan cifras de MMLU, HumanEval, GSM8K ni latencia/throughput en tokens por segundo.

## Requisitos de hardware

- VRAM estimada: el checkpoint completo ocupa 49,65 GB (46,24 GiB) en disco; en ejecucion se reparte entre 2 GPUs de 24 GB con `UTIL=0.95`. Los shards de modelo en GPU suman 27,13 GiB y la tabla PLE FP8 (19,07 GiB) se puede offloadear a RAM de host o disco.
- GPU recomendadas: 2x NVIDIA RTX 3090 (24 GB, `sm_86`, configuracion probada), 2x RTX 4090, A100 40/80 GB, H100. Cualquier GPU Ampere o superior con al menos 24 GB por unidad en configuracion `TP=2`.
- Cabe en consumer GPU: si, en 2x RTX 3090 FE con 32 GB de RAM de host; no cabe en una unica GPU de 24 GB.
- Opciones de despliegue: vLLM con `TP=2` mediante el repositorio `lulakien/qwen4-35b-a3b-2x3090`; el formato `compressed-tensors` es compatible con vLLM. No se documenta soporte para llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Este modelo (Abliterated OrcaRouter GPTQ-MIX48) | ~35B (+~20,5B PLE) | ~3B | 1.048.576 | apache-2.0 | Cuantizacion INT4/INT8 para 2x3090, abliterated, vision |
| `Qwen/Qwen4-35B-A3B` | ~35B | ~3B | 1.048.576 | no disponible en la informacion | Modelo base oficial, sin cuantizar, con filtros de rechazo |
| `orcarouter/Qwen4-35B-A3B-abliterated` | ~35B | ~3B | 1.048.576 | apache-2.0 | Base BF16 abliterated de este artefacto, repo gated |
| `chimingw/Qwen4-35B-A3B-GPTQ-MIX48-FP8PLE` | ~35B | ~3B | 1.048.576 | apache-2.0 | Misma receta de cuantizacion sobre el modelo normal |

No se dispone de datos de rendimiento comparativo (benchmarks) entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- La variante abliterated elimina los mecanismos de rechazo del modelo original; puede generar contenido danino, ofensivo o inseguro sin filtros, lo que desaconseja su uso directo en produccion orientada al publico sin moderacion adicional.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado evaluaciones de fidelidad ni de tasas de alucinacion para esta cuantizacion.
- La cuantizacion INT4/INT8 de los expertos enrutados puede degradar la calidad respecto al BF16 original; no se aportan metricas que cuantifiquen esa perdida.
- Idiomas soportados limitados a ingles y chino; el rendimiento en castellano no esta documentado.
- El video esta deshabilitado o no probado en el perfil por defecto para 2x RTX 3090.
- La inferencia alojada esta deshabilitada (`inference: false`); requiere despliegue propio.
- El modelo base directo (`orcarouter/...`) es un repositorio gated, lo que puede afectar a la trazabilidad y a la reproducibilidad del artefacto.
- El contexto verificado en 2x3090 (873.216 tokens) es inferior al contexto nativo (1.048.576); planificar en consecuencia.
- La licencia apache-2.0 se hereda del modelo base, pero el uso comercial de una variante abliterated puede conllevar riesgos legales y reputacionales adicionales segun la jurisdiccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/chimingw/Qwen4-35B-A3B-Abliterated-OrcaRouter-GPTQ-MIX48-FP8PLE
- Modelo base directo: https://huggingface.co/orcarouter/Qwen4-35B-A3B-abliterated
- Modelo upstream original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante normal de la misma receta: https://huggingface.co/chimingw/Qwen4-35B-A3B-GPTQ-MIX48-FP8PLE
- Variante Uncensored: https://huggingface.co/chimingw/Qwen4-35B-A3B-Uncensored-GPTQ-MIX48-FP8PLE
- Variante Cyber-Frost: https://huggingface.co/chimingw/Cyber-Frost-35B-GPTQ-MIX48-FP8PLE
- Modelo OpenUncensored base: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Modelo Cyber-Frost base: https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B
- Repositorio de despliegue vLLM para 2x3090: https://github.com/lulakien/qwen4-35b-a3b-2x3090
