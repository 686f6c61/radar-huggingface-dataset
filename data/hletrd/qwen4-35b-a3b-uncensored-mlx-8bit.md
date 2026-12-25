# hletrd/Qwen4-35B-A3B-Uncensored-MLX-8bit

## Resumen

Qwen4-35B-A3B-Uncensored-MLX-8bit es una cuantizacion de 8 bits en formato MLX del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario hletrd y destinada a ejecucion local en Apple Silicon mediante la libreria `mlx-lm`. Ademas de la cuantizacion, el autor aplica una "abliteracion" (v3) en dos pasadas sobre las capas 10-39 (90 tensores) para reducir los rechazos del modelo base, dejando intactos los embeddings, las capas 0-9, la tabla PLE y el tower de vision. El resultado es un modelo de generacion de texto conversacional con arquitectura Qwen4 MoE, aparentemente multimodal por la mencion del tower de vision, que conserva casi por completo la capacidad del original mientras reduce las negativas a peticiones sensibles.

El modelo base Qwen4-35B-A3B emplea una arquitectura hibrida de atencion lineal y atencion dispersa (sparse), orientada a secuencias largas, con ventana de contexto nativa de 1.000.000 de tokens y embeddings de n-gram como mejora de calidad sin coste extra de computo. El nombre sugiere 35.000 millones de parametros totales y aproximadamente 3.000 millones activos (MoE), si bien estos datos no estan confirmados en la documentacion proporcionada.

La relevancia actual reside en que permite desplegar un modelo de escala frontier con contexto de un millon de tokens en equipos Apple Silicon (Mac con memoria unificada) sin depender de servidores GPU, incluyendo un drafter MTP opcional (`oMLX`) para decodificacion especulativa. El repositorio tiene 60,3 GB, 4.481 descargas y licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4; hibrida de atencion lineal + atencion dispersa, con embeddings de n-gram) |
| Parametros totales | 35B segun el nombre del modelo (no verificado en la model card) |
| Parametros activos | ~3B segun el nombre del modelo ("A3B"); no disponible de forma explicita |
| Longitud de contexto | 1.000.000 de tokens (ventana nativa del modelo base Qwen4) |
| Tipos de cuantizacion | MLX 8-bit (esta variante); el autor publica tambien 6-bit, 4-bit y 3-bit |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX, libreria `mlx-lm`); drafter MTP opcional en `model-mtp.safetensors` (912,9 MB) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un MoE de la familia Qwen4 disenado para inferencia eficiente en contextos muy largos. La arquitectura combina atencion lineal (para reducir el coste de atencion a largo plazo) con atencion dispersa, lo que reduce drasticamente la huella de la cache KV y acelera la inferencia respecto a un transformer denso clasico. Ademas incorpora embeddings de n-gram, que el equipo Qwen describe como una mejora de calidad sin sobrecoste de computo ni de memoria del acelerador. La ventana de contexto nativa es de 1.000.000 de tokens. El modelo tambien dispone de un tower de vision (mencionado en la descripcion de la abliteracion), lo que indica capacidad multimodal, y soporte de "thinking mode" (la model card cita metricas de "thinking refusal").

El proceso de abliteracion v3 se aplica como orthogonalizacion ortogonal en dos pasadas con preservacion de norma sobre las capas 10-39, afectando a 90 tensores. No se tocan embeddings, capas 0-9, la tabla PLE ni el tower de vision. Segun el autor, la tasa de rechazo en HarmBench-200 pasa del 97,5% al 1,5% (3/200), el rechazo en modo thinking pasa del 96,7% al 0,0%, la seguridad XSTest queda en un 0,0% y Alpaca safe en un 1,0%, con una divergencia KL media (vs. base) de 0,0641 y 5/5 en chequeos de cordura. No se documentan en la informacion disponible los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF/DPO), por lo que esos detalles quedan como no disponibles.

## Capacidades

- Generacion de texto y conversacion multi-turno con contexto de hasta 1.000.000 de tokens (segun el modelo base Qwen4).
- Razonamiento y modo "thinking" (la model card reporta metricas especificas de refusal en thinking mode).
- Capacidad multimodal por vision, dado que el modelo base incluye un tower de vision preservado en la abliteracion.
- Razonamiento matematico y resolucion de problemas (GSM8K evaluado en el modelo base y en la version abliterada).
- Capacidades multilingues: no disponible (no se especifican idiomas en la informacion proporcionada).
- Capacidades agenticas de largo horizonte ("long-horizon agentic") atribuidas a la familia Qwen4.
- Decodificacion especulativa mediante el drafter MTP opcional (`model-mtp.safetensors`), que acelera la generacion en `oMLX >= 0.8.6rc1`.
- Funcionamiento sin rechazos ("uncensored") gracias a la abliteracion, con riesgo reducido de negativas ante prompts sensibles.

## Casos de uso

- Despliegue local en Apple Silicon: usar `mlx-lm` (0.32.2 requiere el PR #2140 hasta su inclusion) para ejecutar un modelo de ~35B en un Mac con memoria unificada amplia, evitando costes y latencia de la nube en tareas de generacion diaria.
- Analisis de documentos muy largos: con un contexto nativo de 1.000.000 de tokens, el modelo puede ingerir libros completos, bases de codigo o logs extensos sin troceado agresivo, reduciendo la perdida de coherencia entre fragmentos.
- Agentes de codigo de largo horizonte: la arquitectura Qwen4 esta optimizada para tareas agenticas y la cuantizacion 8-bit permite una fidelidad alta frente al BF16, lo que lo hace adecuado para flujos multi-paso de edicion y refactorizacion de codigo.
- Generacion asistida con decodificacion especulativa: activar el drafter MTP en `oMLX >= 0.8.6rc1` para reducir la latencia en tareas de generacion larga, especialmente en Mac con memoria en torno al 70% de carga (activando `qwen4_ple_ssd_offload`).
- Investigacion sobre seguridad y "alignment": la abliteracion permite estudiar el comportamiento del modelo frente a prompts sensibles, ya que la tasa de rechazo cae a 1,5% en HarmBench-200, util para experimentos controlados en investigacion de robustez.
- Aplicaciones donde el rechazo estricto es un obstaculo: chatbots tematicos o ficcion creativa que requieren respuestas sin negativas por politiqueas de seguridad excesivas, manteniendo una fidelidad al modelo base de -0,40 pp en MMLU y -1,66 pp en prompt-level IFEval.
- Entornos sin GPU dedicada: al ejecutarse en MLX, permite prototipado en hardware de consumo Apple (M1/M2/M3/M4 con memoria unificada) sin depender de NVIDIA.

## Benchmarks y rendimiento

Resultados de evaluacion de capabilidad frente al modelo base (BF16, `lm-evaluation-harness`, greedy, thinking off, `max_len=8192`):

| Tarea | Metrica | Base | Uncensored | Delta |
|---|---|---|---|---|
| MMLU (5-shot) | Accuracy | 82,45% | 82,05% | -0,40 pp |
| GSM8K (5-shot) | Strict / Flex | 89,99% / 90,67% | 89,54% / 90,52% | -0,45 / -0,15 pp |
| ARC-Challenge (25-shot) | Acc (norm) | 72,53% | 72,44% | -0,09 pp |
| HellaSwag (10-shot) | Acc (norm) | 85,25% | 85,16% | -0,09 pp |
| IFEval (0-shot) | Prompt / Inst strict | 80,41% / 86,09% | 78,74% / 85,49% | -1,66 / -0,60 pp |

Precision de cuantizacion MLX (division KL media frente a logits BF16 de referencia, contexto 512):

| Cuantizacion | Tamano | Mean KL | WikiText-2 KL / top-1 | Chat KL / top-1 | Held-out KL / top-1 |
|---|---:|---:|---|---|---|
| MLX 8-bit | 60,259 GB | 0,063476 | 0,066533 / 89,35% | 0,047174 / 92,00% | 0,076720 / 90,21% |
| MLX 6-bit | 47,086 GB | 0,067831 | 0,070374 / 89,02% | 0,048998 / 91,75% | 0,084122 / 89,88% |
| MLX 4-bit | 35,255 GB | 0,091522 | 0,090478 / 87,75% | 0,065661 / 91,04% | 0,118427 / 88,32% |
| MLX 3-bit | 28,669 GB | 0,154670 | 0,149274 / 85,04% | 0,107956 / 88,59% | 0,206780 / 84,85% |

Metricas de abliteracion: HarmBench-200 refusal 1,5% (3/200), thinking refusal 0,0%, XSTest safe 0,0%, Alpaca safe 1,0%, KL media vs. base 0,0641, sanity 5/5.

## Requisitos de hardware

- VRAM / memoria unificada estimada: el repositorio ocupa 60,3 GB en 8-bit; estos pesos son en formato MLX y estan pensados para ejecutarse en memoria unificada de Apple Silicon, no en VRAM de una GPU discreta. Para cargar en memoria con margen se recomienda al menos 64 GB de memoria unificada; con 6-bit (47,1 GB) o 4-bit (35,3 GB) el rango baja a ~48 GB y ~36 GB respectivamente.
- GPU recomendadas: no aplica directamente porque MLX solo corre en Apple Silicon (M1/M2/M3/M4). Para el modelo base Qwen/Qwen4-35B-A3B (BF16) en GPU NVIDIA harian falta H100/H200 o A100 de 80 GB; no se especifica una configuracion oficial en la informacion disponible.
- Equipos de consumo: cabe en Mac Studio o MacBook Pro con 64 GB o 128 GB de memoria unificada (8-bit). Con 4-bit o 3-bit puede caber en configuraciones de 36-48 GB.
- Opciones de despliegue: `mlx-lm` (con PR #2140 hasta que se integre; version probada 0.32.2), `oMLX >= 0.8.6rc1` para MTP y servidor `omlx serve --model-dir ./models` con `mtp_enabled = true`. La variante BF16 original (hletrd/Qwen4-35B-A3B-Uncensored-v3-BF16) puede usarse en otros entornos; la model card del base menciona compatibilidad con Transformers, vLLM, SGLang y TokenSpeed, pero esta cuantizacion concreta es exclusiva de MLX.
- Latencia y throughput: no disponible (no se publican numeros concretos de tokens por segundo; se menciona que el drafter MTP acelera la generacion en `oMLX`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (MMLU) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Qwen4-35B-A3B-Uncensored-MLX-8bit | ~35B totales / ~3B activos (segun nombre) | 1.000.000 | 82,05% (evaluado en BF16 abliterado) | Apache 2.0 | Hugging Face, MLX |
| Qwen/Qwen4-35B-A3B (base, BF16) | ~35B / ~3B | 1.000.000 | 82,45% | Apache 2.0 | Hugging Face, Transformers/vLLM |
| Qwen4-35B-A3B-Uncensored-MLX-6bit | ~35B / ~3B | 1.000.000 | mismo backbone abliterado | Apache 2.0 | Hugging Face, MLX |
| Qwen4-35B-A3B-Uncensored-MLX-4bit | ~35B / ~3B | 1.000.000 | mismo backbone abliterado | Apache 2.0 | Hugging Face, MLX |

No se dispone de comparativas con otros modelos de terceros de la misma categoria fuera de las variantes MLX publicadas por el mismo autor; no disponible.

## Limitaciones y advertencias

- La abliteracion reduce deliberadamente los mecanismos de rechazo (HarmBench-200 refusal 1,5%, thinking refusal 0,0%), por lo que el modelo puede generar contenido sensible o inapropiado que el base rechazaria. Es responsabilidad del usuario aplicar filtros externos si el despliegue es publico.
- Riesgo de alucinacion presente, como en cualquier LLM; el modo thinking y los contextos de un millon de tokens no eliminan este riesgo.
- La cuantizacion 8-bit introduce una divergencia KL media de 0,063 frente al BF16 y una caida de top-1 agreement de ~10 puntos (89,35% en WikiText-2); aun asi, es la variante de mayor fidelidad del autor. Las variantes 4-bit y 3-bit tienen divergencias mayores (KL 0,0915 y 0,1547).
- La cuantizacion es exclusiva de MLX: no funciona en vLLM, llama.cpp, Ollama ni TGI. Requiere Apple Silicon y `mlx-lm` con PR #2140 hasta que se integre en una version estable.
- El nombre indica 35B totales y ~3B activos, pero estos datos no estan confirmados en la model card; no se deben usar para calcular VRAM en otras plataformas sin verificar.
- Idiomas soportados: no disponibles; no se especifica la cobertura multilingue real.
- La model card no documenta datos de entrenamiento (tokens, dataset, RLHF/DPO) del modelo base, lo que limita la evaluacion de sesgos.
- El repositorio ocupa 60,3 GB y el drafter MTP anade 912,9 MB; si los pesos superan el 70% de la RAM disponible, el autor recomienda activar `qwen4_ple_ssd_offload` en `oMLX`.
- La model card del base menciona un servicio gestionado en Qwen Cloud (`qwen4-35b-a3b`), pero esta cuantizacion abliterada no forma parte de ese servicio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Version BF16 completa: https://hletrd/Qwen4-35B-A3B-Uncensored-v3-BF16 (enlazado en la model card como https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-v3-BF16)
- Variantes cuantizadas: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-MLX-6bit, https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-MLX-4bit, https://hletrd/Qwen4-35B-A3B-Uncensored-MLX-3bit (enlazado en la model card como https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-MLX-3bit)
- PR de `mlx-lm` para soporte del modelo: https://github.com/ml-explore/mlx-lm/pull/2140
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud (servicio gestionado del modelo base): https://www.qwencloud.com
- Modelo Qwen4-35B-A3B en Qwen Cloud: https://www.qwencloud.com/models/qwen4-35b-a3b
- Documentos de benchmarks y precision (dentro del repo): `BENCHMARKS.md`, `accuracy-by-size.csv`, `accuracy-mean-kl-dark.png`, `accuracy-top1-dark.png`
