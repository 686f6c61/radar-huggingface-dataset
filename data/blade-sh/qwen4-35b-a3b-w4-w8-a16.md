# blade-sh/Qwen4-35B-A3B-W4-W8-A16

## Resumen

Qwen4-35B-A3B-W4-W8-A16, apodado "b4-8" por su autor, es una cuantizacion weight-only del modelo Qwen/Qwen4-35B-A3B publicada por Blade.sh. El modelo base es un transformer MoE de Qwen con 26.831.301.267 parametros reales en safetensors (el nombre comercial "35B-A3B" no coincide con el recuento del checkpoint), contexto de 262.144 tokens y soporte de vision. La cuantizacion reduce el peso en disco a unos 58,9 GiB, de los cuales 38,15 GiB corresponden a la tabla n-gram (PLE) en BF16, que vLLM mantiene en RAM de host o disco y nunca en GPU.

El objetivo declarado es servir el contexto completo de 262.144 tokens con vision activada en dos GPUs de 20 GB (2x RTX A4500 en tensor parallel 2), algo inviable con el checkpoint BF16 original. La receta combina int4 simetrico con grupo 128 para los expertos enrutados (40 capas x 256 expertos, mas los 256 expertos de la capa MTP) e int8 simetrico con grupo 128 para el resto de capas lineales (atencion, Gated DeltaNet, shared expert, proyecciones PLE y MTP). Router, gates, indexador QSA, hyper-connections, encoder de vision, lm_head, embeddings, tabla n-gram y normas permanecen en BF16 sin cambios.

La relevancia practica es doble: por un lado demuestra que un MoE de este tamano puede desplegarse en hardware consumer-profesional modesto sin recalibracion (rounding round-to-nearest, sin datos de calibracion); por otro, el autor verifica que los pesos en GPU son bit-identicos a la cuantizacion online de vLLM con las mismas reglas, lo que facilita la reproducibilidad. Requiere una build de vLLM con kernels "humming" y soporte Qwen4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion hibrida (Gated DeltaNet + QSA), vision encoder, MTP y tabla n-gram (PLE) |
| Parametros totales | 26.831.301.267 (segun safetensors del repo) |
| Parametros activos | no disponible (el nombre indica A3B, sin desglose verificado) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | int4 simetrico grupo 128 (expertos enrutados), int8 simetrico grupo 128 (resto de lineales), BF16 (router, gates, vision, lm_head, embeddings, tabla n-gram, normas) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (esquema "humming"), consumible por vLLM |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE con 40 capas y 256 expertos enrutados por capa, complementado por un shared expert y una capa MTP (multi-token prediction) con sus propios 256 expertos. Incorpora atencion hibrida: capas con Gated DeltaNet junto a un indexador QSA, ademas de hyper-connections y una tabla n-gram (PLE, "engram") que ocupa 38,15 GiB en BF16 y se mantiene fuera de la GPU. El checkpoint incluye encoder de vision y un modulo MTP que solo afecta a la velocidad de decodificacion especulativa; esta build conserva el MTP de la revision `849378c8`, anterior a la actualizacion `e45bb95` del repositorio base.

Esta ficha no documenta el entrenamiento del modelo base (numero de tokens, composicion del dataset, RLHF/DPO); esa informacion corresponde a Qwen y no se incluye en la model card de la cuantizacion. La innovacion tecnica de esta publicacion es el pipeline de cuantizacion: cada tensor BF16 pasa por `humming.utils.weight.quantize_weight` (humming-kernels 0.1.20), la misma funcion que vLLM usa para cuantizacion online en carga, con escalas BF16 (una por cada 128 pesos de entrada) y redondeo round-to-nearest sin calibracion. El autor verifica por sha256, parametro a parametro y en ambos rangos de TP, que los pesos en GPU son bit-identicos a la cuantizacion online del original BF16 con las mismas reglas. El script `quantize_b48.py` se incluye en el repositorio.

## Capacidades

- Generacion de texto y razonamiento con modo thinking desactivable (la model card cita "thinking off" en la evaluacion).
- Codigo: evaluado en HumanEval con 91,5 puntos en esta cuantizacion.
- Matematicas: evaluado en GSM8K (97,0) y MATH-500 con presupuesto de 16k tokens (95,2).
- Vision: el encoder permanece en BF16 y el autor reporta servir con vision activada en 2x RTX A4500.
- Tool calling / function calling: soportado via `--tool-call-parser qwen4 --enable-auto-tool-choice` en vLLM.
- Razonamiento multi-paso y agentes: parser de razonamiento `--reasoning-parser qwen4` y decodificacion especulativa mediante la capa MTP.
- Contexto largo: 262.144 tokens servibles con KV cache en fp8 y prefix caching.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Instrucciones: evaluado en IFEval prompt-strict (79,7).

## Casos de uso

- Atencion al cliente automatizada: con 262.144 tokens de contexto y KV cache fp8 de 501.492 tokens (1,91x el contexto maximo), el modelo puede mantener historiales de conversacion muy largos y multiples sesiones concurrentes (hasta 16 usuarios dentro del SLO declarado) en dos GPUs de 20 GB.
- Generacion de codigo en produccion: los 91,5 puntos en HumanEval y el soporte de tool calling con parser qwen4 permiten integrarlo en pipelines de CI/CD para revision, generacion de tests y parcheo automatizado.
- Razonamiento matematico asistido: MATH-500 con 95,2 y GSM8K con 97,0 lo hacen adecuado para tutoria, verificacion de calculos y generacion de problemas resueltos con presupuesto de razonamiento amplio.
- Procesamiento de documentos largos con vision: al mantener el encoder visual en BF16 y servir contexto completo, sirve para extraccion de datos de PDFs escaneados, facturas o informes multi-pagina en un unico prompt.
- Agentes autonomos multi-paso: la capa MTP acelera la decodificacion especulativa y el parser de razonamiento separa el pensamiento de la respuesta, lo que encaja en bucles de agente con tool calling.
- Despliegue on-premise con presupuesto ajustado: 10,72 GiB de pesos por GPU y 101 tok/s en decodificacion de un usuario sobre 2x RTX A4500 permiten ofrecer un modelo de contexto 256k sin infraestructura de centro de datos.
- Analisis de codigo sobre repositorios completos: la ventana de 262.144 tokens admite volcar modulos enteros o varios ficheros para revision cruzada y deteccion de dependencias.

## Benchmarks y rendimiento

Comparacion frente al checkpoint oficial FP8 de Qwen (`Qwen/Qwen4-35B-A3B-FP8` @ `96ea0a85`), con vision activada, TP=2 en 2x RTX A4500, greedy y thinking off. La puerta de calidad exige que ninguna suite empeore de forma significativa (McNemar exacto p < 0,05).

| Suite (n) | FP8 oficial | b4-8 | Delta puntos [IC 95 %] | McNemar p |
|---|---:|---:|---:|---:|
| GSM8K (100) | 97,0 | 97,0 | +0,0 [-4,8, +4,8] | 1,00 |
| IFEval prompt-strict (541) | 80,2 | 79,7 | -0,6 [-3,8, +2,7] | 0,82 |
| HumanEval (164) | 92,7 | 91,5 | -1,2 [-4,6, +2,2] | 0,73 |
| MATH-500, 16k budget (500) | 94,4 | 95,2 | +0,8 [-1,6, +3,2] | 0,62 |

Rendimiento de servicio medido con los flags de la model card en 2x RTX A4500 con ECC activado (19.190 MiB/GPU), greedy y prompts cortos:

| Metrica | 2x RTX A4500, ECC on |
|---|---:|
| Pesos por GPU | 10,72 GiB |
| KV pool (fp8) | 501.492 tokens (1,91x 262.144) |
| Decodificacion, 1 usuario | 101 tok/s |
| Usuarios dentro del SLO | 16 (limite de `--max-num-seqs`) |

SLO definido: TTFT p95 <= 3 s y decodificacion >= 20 tok/s por usuario. Advertencia del autor: la referencia FP8 corrio en otra build de vLLM y otro layout (4 GPUs, DP=2xTP=2 con expert parallelism). Una variante de 3 bits para los expertos con la misma receta fallo la puerta (IFEval -4,1, p = 0,017).

## Requisitos de hardware

- VRAM estimada: 10,72 GiB de pesos por GPU con TP=2; el pool KV fp8 de 501.492 tokens cabe en el margen restante con `--gpu-memory-utilization 0.97`.
- GPUs probadas: 2x RTX A4500 (20 GB, Ampere sm86) con ECC activado.
- Cabe en GPU consumer: si, en dos GPUs de 20 GB o mas (por ejemplo RTX 3090, 4090 o A4500) con tensor parallel 2. No se documenta un despliegue en una sola GPU.
- Memoria de host: la tabla n-gram de 38,15 GiB se mantiene en RAM o disco via `--engram-config '{"disk_offload": true}'`; conviene reservar al menos esa cantidad de RAM o almacenamiento rapido.
- Despliegue: exclusivamente vLLM con kernels humming (probado con `0.35.0rc1.dev267+g937ab3837` y humming-kernels 0.1.20). Builds sin humming no pueden cargar el formato. No se soporta llama.cpp, Ollama ni TGI.
- Flags recomendados: `--trust-remote-code --quantization humming --tensor-parallel-size 2 --max-model-len 262144 --kv-cache-dtype fp8 --enable-prefix-caching --max-num-seqs 16 --max-cudagraph-capture-size 64 --long-prefill-token-threshold 1024`. No definir `VLLM_HUMMING_ONLINE_QUANT_CONFIG`.
- Latencia y throughput: 101 tok/s en decodificacion con un usuario; hasta 16 usuarios concurrentes dentro del SLO declarado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Despliegue |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (BF16) | 26,83 B (safetensors) | 262.144 | BF16 | Apache-2.0 | Requiere mucha mas VRAM que 2x20 GB |
| Qwen4-35B-A3B-FP8 | 26,83 B (safetensors) | 262.144 | FP8 | Apache-2.0 | Referencia de calidad; probado en 4 GPUs con EP |
| Qwen4-35B-A3B-W4-W8-A16 (esta ficha) | 26,83 B (safetensors) | 262.144 | int4/int8 mixto + BF16 selectivo | Apache-2.0 | 2x RTX A4500, vLLM con humming |
| Variante 3-bit de expertos (misma receta) | no disponible | 262.144 | int3 expertos | Apache-2.0 | No supera la puerta de calidad (IFEval -4,1) |

No se dispone de datos de benchmarks de otros modelos de la misma categoria en la informacion proporcionada, por lo que la comparativa se limita a las variantes del propio Qwen4-35B-A3B.

## Limitaciones y advertencias

- Dependencia estricta de vLLM con kernels humming: cualquier build sin ese soporte no carga el checkpoint; no hay ruta a llama.cpp, Ollama ni TGI.
- La cuantizacion usa round-to-nearest sin calibracion: la calidad depende de que la receta int4/int8 sea suficiente; el autor documenta que la variante de 3 bits falla la puerta de calidad.
- La comparacion de calidad se hizo contra FP8 en otra build y otro layout (4 GPUs, DP=2xTP=2 con EP), por lo que las diferencias pueden incluir ruido de infraestructura ademas del efecto de la cuantizacion.
- El modulo MTP es el de la revision `849378c8`, anterior a la actualizacion `e45bb95` del repositorio base; solo afecta a la velocidad de decodificacion especulativa, no a la calidad.
- La tabla n-gram de 38,15 GiB exige RAM de host o disco rapido; el offload a disco puede penalizar la latencia de arranque y de ciertos accesos.
- No hay informacion sobre idiomas soportados ni sobre sesgos del modelo base en la model card de esta cuantizacion.
- Riesgo de alucinacion: inherente al modelo base; no se documentan evaluaciones de factualidad en esta ficha.
- Uso comercial permitido por Apache-2.0, pero el aviso de modificacion (seccion 4(b)) obliga a conservar la atribucion y a indicar los ficheros modificados si se redistribuye.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta: no hay validacion independiente de la comunidad, solo la del autor.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/blade-sh/Qwen4-35B-A3B-W4-W8-A16
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint FP8 de referencia: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Script de cuantizacion incluido en el repo: https://huggingface.co/blade-sh/Qwen4-35B-A3B-W4-W8-A16/blob/main/quantize_b48.py
- Listado del commit base usado: https://huggingface.co/blade-sh/Qwen4-35B-A3B-W4-W8-A16/blob/main/qwen4_35b_a3b_849378c8.tree.json
