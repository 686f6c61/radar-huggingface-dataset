# bearzi/Qwen3.8-Flash-Next-oQ2e

## Resumen

Qwen3.8-Flash-Next-oQ2e es una cuantización de 2 bits del modelo Qwen/Qwen3.8-Flash-Next, publicada por el usuario bearzi (yohann-bearzi) dentro del ecosistema oMLX, un fork de MLX orientado a inferencia cuantizada en Apple Silicon. El checkpoint conserva la arquitectura original del modelo base (identificada en el runtime como `qwen4_exp`, con atención causal de 3 filas y decodificación especulativa MTP) y aplica el cuantizador propio oQ en su modo oQe con refinamiento de redondeo (issue #5292). El resultado son 183.599.998.739 parámetros totales almacenados en un repositorio de 103,9 GB, con los expertos enrutados a 2 bits y el resto de matrices a 8 bits.

La relevancia de esta ficha no está en el modelo base, sino en la ingeniería de cuantización y en el runtime: la release 4 introduce verificación por lotes VFAST, recurrencia de commit parcial en GDN, atención causal corta de 3 filas, transformada de Hadamard `oQh` integrada y eliminación de sincronizaciones GPU en `left_padding` irregular. Todo ello se traduce en mejoras medibles de decodificación (hasta un 12–17% en 2 streams adaptativos) sobre el mismo checkpoint de la release 2/3.

Es, por tanto, un artefacto para Macs con memoria unificada grande (M3 Ultra de 512 GB, M5 Max de 128 GB con la tabla PLE en SSD), no un modelo pensado para GPU CUDA ni para despliegue estándar en vLLM o TGI. La licencia es `qwen-community-1.0`, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer del linaje Qwen (`qwen4_exp` en el runtime), con atención causal corta de 3 filas y decodificación especulativa MTP |
| Parametros totales | 183.599.998.739 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la información proporcionada (el runtime menciona ventanas de verificación de 256 claves y prefill medido a 2.048 y 8.192 tokens) |
| Tipos de cuantizacion | 2 bits (expertos enrutados) y 8 bits (resto de matrices), affine estándar de MLX; tabla PLE en FP8; nivel oQ2e del cuantizador oQ |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-1.0 (`license: other` en Hugging Face) |
| Formato de pesos | safetensors (librería `mlx`; requiere el fork oMLX, tag `oqel-poc-r4`) |

## Arquitectura y entrenamiento

El checkpoint es una cuantización, no un entrenamiento: no hay datos propios de preentrenamiento ni de ajuste fino. La arquitectura subyacente es la del modelo base Qwen3.8-Flash-Next, que el runtime identifica como `qwen4_exp`. Sobre ella, oMLX aplica un plan de bits fijo: todas las matrices de los expertos enrutados se almacenan a 2 bits y el resto (atención, proyecciones densas, embeddings) a 8 bits, todo con cuantización affine estándar de MLX. La tabla PLE se conserva en FP8, tomada directamente de la tabla oficial FP8 de Qwen, lo que evita recuantizarla y preserva la fidelidad del componente.

La innovación técnica de la release 4 es de runtime, no de pesos: el checkpoint es idéntico al de las releases 2 y 3. Se añaden verificación por lotes VFAST (multi-fila con `FormatLinear` y tablas DATA por chip), recurrencia de commit parcial en GDN que solo computa la recurrencia clave/valor aceptada, atención causal de 3 filas en un único lanzamiento hasta 256 claves, transformada de Hadamard `oQh` integrada con fusión de productor (`OqhFormat`, `OqhAffineFormat`, `InputTransform` versionado), eliminación de la sincronización GPU en `left_padding` irregular y un plan inmutable `hc_fused` por capa en `FormatLinear`. No se documenta en la información disponible si el modelo base usó RLHF, DPO ni el volumen de tokens de entrenamiento.

## Capacidades

- Generación de texto y razonamiento: el modelo base es de propósito general; la cuantización preserva el comportamiento del BF16 con una divergencia KL medida de 0,13686 en código y 0,24361 en prosa inglesa frente al original.
- Generación de código: evaluado explícitamente con documentos de 16.384 tokens de código, con la KL más baja de las dos métricas reportadas.
- Decodificación especulativa MTP: acepta 1,402 borradores por ciclo de verificación (intervalo [1,285, 1,533]) sobre 32 prompts fijos de código, prosa y chat en modo greedy.
- Servicio multi-stream: soporta 1, 2 y 4 streams concurrentes con métricas de tokens/s medidas en servidor.
- Prefill de contexto largo: medido a 2.048 y 8.192 tokens, con 1.319 y 1.442 tokens/s respectivamente en M3 Ultra.
- Tool calling, function calling, agentes y capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking, visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Inferencia local en Apple Silicon de gama alta: el checkpoint está diseñado para ejecutarse con `omlx serve` en un Mac Studio M3 Ultra de 512 GB o un M5 Max de 128 GB, aprovechando la memoria unificada para alojar 104 GB de pesos sin GPU dedicada.
- Servicio de chat interactivo con baja latencia: con 1,77 s de tiempo hasta el primer token en frío y 1,56 s en caliente (M3 Ultra), es adecuado para asistentes conversacionales donde el arranque en frío no es crítico.
- Procesamiento por lotes de documentos largos: el prefill a 1.442 tokens/s en 8.192 tokens permite digerir documentos extensos antes de generar resúmenes o extracciones, aunque conviene validar la ventana de contexto real del modelo base.
- Evaluación de cuantizaciones agresivas: sirve como baseline de referencia frente a la variante oQ2eL del mismo autor, permitiendo comparar KL, aceptación MTP y throughput con idéntico plan de bits y distinto esquema de redondeo.
- Decodificación especulativa en producción: el modo MTP adaptativo alcanza 98,76 tokens/s en 1 stream y 71,95 en 2 streams en M3 Ultra, útil para generación de código asistida donde prima el throughput por usuario.
- Investigación sobre runtimes MLX: la release 4 documenta cambios de kernel (VFAST, GDN, `oQh`, `left_padding`) que sirven para estudiar el impacto de cada optimización de forma aislada sobre un checkpoint congelado.
- Despliegue en entornos con restricción de VRAM: al requerir 104 GB en disco y depender de memoria unificada, encaja en estaciones de trabajo Mac con 128 GB o más, no en GPUs de consumo convencionales.

## Benchmarks y rendimiento

| Métrica | oQ2e (este) | oQ2eL |
|---|---|---|
| KL a BF16, código / prosa (M5 Max) | 0,13686 / 0,24361 | 0,10672 / 0,20079 |
| Verify vs decode KL (N1/N2, suelo 4,505e-3 / 1,336e-2) | dentro del suelo entre chips | dentro del suelo entre chips |
| Borradores MTP aceptados por ciclo (32 prompts, M3 Ultra) | 1,402 [1,285, 1,533] | 1,517 [1,399, 1,651] |
| Decode tok/s, 1 / 2 / 4 streams, MTP off, M3 Ultra | 79,59 / 65,19 / 47,98 | 79,83 / 65,70 / 48,86 |
| Decode tok/s, 1 / 2 / 4 streams, MTP adaptive, M3 Ultra | 98,76 / 71,95 / 44,23 | 97,12 / 72,20 / 45,14 |
| Prefill tok/s 2k / 8k, M3 Ultra | 1.319 / 1.442 | 1.320 / 1.446 |
| Time to first token, frío / caliente, M3 Ultra | 1,77 / 1,56 s | 1,77 / 1,56 s |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Las celdas de M5 Max para velocidad y aceptación MTP figuran como no medidas en la model card.

## Requisitos de hardware

- VRAM estimada: 104 GB de pesos en disco; en la práctica requiere memoria unificada de al menos 128 GB, con la tabla PLE en SSD mediante `"qwen4_ple_ssd_offload": true` en `model_settings.json`.
- GPU recomendadas: no aplica a CUDA; el runtime es MLX y está verificado en Apple Silicon. El autor midió en Mac Studio M3 Ultra (512 GB) y Mac Studio M5 Max (128 GB).
- GPU de consumo: no cabe en ninguna GPU de consumo convencional por tamaño y por dependencia del stack MLX.
- Opciones de despliegue: exclusivamente el fork oMLX (rama `oqel-poc-r4`, instalación con `pip install -e ./omlx` y arranque con `omlx serve --model-dir ./models`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 1,77 s / 1,56 s de TTFT frío/caliente; 98,76 / 71,95 / 44,23 tokens/s en 1/2/4 streams con MTP adaptativo; 1.319 / 1.442 tokens/s de prefill a 2k/8k (M3 Ultra).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato / runtime | Notas |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-oQ2e (este) | 183,6 B | no disponible | qwen-community-1.0 | safetensors MLX, fork oMLX | 2 bits expertos / 8 bits resto, PLE FP8 |
| Qwen3.8-Flash-Next-oQ2eL | 183,6 B | no disponible | qwen-community-1.0 | safetensors MLX, fork oMLX | Mismo plan de bits, redondeo oQeL; mejor KL (0,10672 / 0,20079) |
| Qwen/Qwen3.8-Flash-Next (BF16) | 183,6 B | no disponible | qwen-community-1.0 | safetensors | Referencia de fidelidad; sin cuantizar |

No se dispone de datos de benchmarks estándar ni de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Dependencia estricta del fork oMLX: el modelo no carga en MLX estándar ni en otros runtimes; requiere la rama `oqel-poc-r4` y, en la release 4, el plugin `omlx-oqel` 0.3.0 para las rutas `oQh`.
- Divergencia respecto a BF16: la KL de 0,13686 en código y 0,24361 en prosa indica pérdida de fidelidad no trivial, superior a la de la variante oQ2eL; conviene validar la calidad en la tarea concreta antes de producción.
- MTP adaptativo empeora a 4 streams: 44,23 tokens/s frente a 47,98 con MTP off en M3 Ultra, por lo que la configuración óptima depende del número de usuarios concurrentes.
- Gestión de memoria: en equipos de 128 GB es obligatorio mantener la tabla PLE en SSD; sin esa configuración el modelo no cabe.
- Idiomas, sesgos, riesgo de alucinación y restricciones comerciales específicas: no disponible en la información proporcionada. La licencia `qwen-community-1.0` debe revisarse en el enlace oficial antes de cualquier uso comercial.
- Ausencia de benchmarks de calidad: no hay resultados de MMLU, HumanEval ni GSM8K, por lo que la evaluación se limita a métricas de divergencia y velocidad.
- Modelo de nicho: 242 descargas y 0 likes en el momento de la consulta, sin validación comunitaria amplia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bearzi/Qwen3.8-Flash-Next-oQ2e
- Variante oQ2eL: https://huggingface.co/bearzi/Qwen3.8-Flash-Next-oQ2eL
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next/blob/main/LICENSE
- Fork oMLX (rama `oqel-poc-r4`): https://github.com/yohann-bearzi/omlx
