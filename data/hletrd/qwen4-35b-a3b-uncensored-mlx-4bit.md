# hletrd/Qwen4-35B-A3B-Uncensored-MLX-4bit

## Resumen

Qwen4-35B-A3B-Uncensored-MLX-4bit es una cuantizacion en 4 bits para Apple Silicon (formato MLX) del modelo Qwen4-35B-A3B de Qwen, realizada por el usuario hletrd. Se trata de una variante "abliterated" (v3): se han eliminado los mecanismos de rechazo del modelo base mediante una ortogonalizacion ortogonal en dos pasadas sobre las capas 10 a 39 (90 tensores), dejando intactos los embeddings, las capas 0 a 9, la tabla PLE y la torre de vision. El resultado reduce la tasa de rechazo en HarmBench-200 del 97,5 % al 1,5 %.

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE (mezcla de expertos) con 35.000 millones de parametros totales y 3.000 millones activos, construida sobre un hibrido de atencion lineal y atencion dispersa que habilita una ventana de contexto nativa de 1.000.000 de tokens con una huella de cache muy reducida. La cuantizacion 4-bit ocupa 35,255 GB en disco, lo que la hace viable en equipos Apple Silicon con memoria unificada de 48 GB o superior. El repositorio incluye ademas un drafter MTP opcional en 8 bits (`model-mtp.safetensors`, 912,9 MB) para decodificacion especulativa en `oMLX >= 0.8.6rc1`.

Es relevante ahora porque permite ejecutar localmente un modelo de 35B con contexto de un millon de tokens en hardware de consumo Apple, sin las restricciones de rechazo del modelo original, manteniendo una degradacion moderada en benchmarks (delta de -0,40 pp en MMLU y -0,45 pp en GSM8K respecto al base).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida (atencion lineal + atencion dispersa) con n-gram embeddings |
| Parametros totales | 35B (35.000 millones) |
| Parametros activos | 3B (3.000 millones) |
| Longitud de contexto | 1.000.000 tokens (nativa) |
| Tipos de cuantizacion | 4-bit MLX (este repo); el autor publica tambien 8-bit, 6-bit y 3-bit |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (repo de 35,3 GB); drafter MTP en safetensors 8-bit (912,9 MB) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE con 35B de parametros totales y 3B activos por token. Su innovacion principal es un hibrido de atencion lineal y atencion dispersa que reduce drasticamente la cache KV y acelera la inferencia en secuencias largas, habilitando el contexto nativo de 1.000.000 de tokens. Incorpora n-gram embeddings para mejorar la calidad sin coste adicional de computo ni memoria. La model card del base menciona que los artefactos son compatibles con Hugging Face Transformers, vLLM, SGLang y TokenSpeed.

La variante Uncensored aplica una abliteracion v3: ortogonalizacion ortogonal en dos pasadas con preservacion de norma sobre las capas 10-39 (90 tensores), sin tocar embeddings, capas 0-9, tabla PLE ni torre de vision. El autor reporta una divergencia KL media de 0,0641 frente al base en tres textos, y una tasa de rechazo en HarmBench-200 que baja del 97,5 % al 1,5 % (3/200), con rechazo en modo thinking del 96,7 % al 0,0 %. La cuantizacion MLX 4-bit se evalua con KL medio de 0,091522 respecto a los logits BF16 del modelo original.

## Capacidades

- Generacion de texto conversacional y razonamiento multi-turno.
- Razonamiento con modo thinking (el modelo base lo soporta; la abliteracion reduce el rechazo en thinking al 0,0 %).
- Generacion de codigo y matematicas (GSM8K 89,54 % strict en el checkpoint abliterated BF16).
- Capacidades de vision (la torre de vision del base no fue modificada por la abliteracion).
- Soporte de tool calling / function calling (heredado del modelo base; la model card del base menciona herramientas integradas en la API oficial).
- Capacidades agenticas de largo horizonte, disenadas para tareas de conocimiento sostenidas.
- Contexto de hasta 1.000.000 de tokens, adecuado para documentos extensos y conversaciones largas.
- Multilingue: no se detalla la lista de idiomas en la informacion disponible.
- Sin mecanismos de rechazo (abliterated), lo que permite respuestas sin filtros de contenido.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 1.000.000 de tokens, manteniendo el historial completo de interacciones sin truncar.
- Generacion de codigo en produccion: soporta tool calling y puede integrarse en pipelines de CI/CD para revision, generacion y correccion de codigo, con 3B de parametros activos que reducen el coste de inferencia.
- Analisis de documentos extensos: el contexto nativo de un millon de tokens permite procesar libros completos, expedientes legales o bases de codigo en una sola pasada sin chunking.
- Agentes autonomos de largo horizonte: el modelo base esta disenado para tareas agenticas sostenidas, y la variante sin censura evita rechazos en escenarios de seguridad ofensiva o investigacion.
- Investigacion en seguridad y red teaming: la eliminacion de rechazos (HarmBench-200 al 1,5 %) lo hace util para evaluar vulnerabilidades y generar casos de prueba adversarios.
- Desarrollo de frontend y entregables creativos: el modelo base destaca en codigo para entregables visuales y creativos, segun la model card.
- Despliegue local en Apple Silicon: con 35,3 GB en 4-bit, cabe en Mac con 48 GB de memoria unificada, permitiendo inferencia privada sin conexion.

## Benchmarks y rendimiento

Evaluacion de capacidad del checkpoint abliterated BF16 frente al base, con `lm-evaluation-harness` (transformers, greedy, thinking off, max_len=8192):

| Tarea | Metrica | Base | Uncensored | Delta |
|---|---|---:|---:|---:|
| MMLU (5-shot) | Accuracy | 82,45 % | 82,05 % | -0,40 pp |
| GSM8K (5-shot) | Strict / Flex | 89,99 % / 90,67 % | 89,54 % / 90,52 % | -0,45 / -0,15 pp |
| ARC-Challenge (25-shot) | Acc (norm) | 72,53 % | 72,44 % | -0,09 pp |
| HellaSwag (10-shot) | Acc (norm) | 85,25 % | 85,16 % | -0,09 pp |
| IFEval (0-shot) | Prompt / Inst strict | 80,41 % / 86,09 % | 78,74 % / 85,49 % | -1,66 / -0,60 pp |

Evaluacion de fidelidad de cuantizacion MLX frente a logits BF16 del base (contexto 512):

| Cuantizacion | Tamano | KL medio | WikiText-2 KL / top-1 | Chat KL / top-1 | Held-out KL / top-1 |
|---|---:|---:|---|---|---|
| MLX 8-bit | 60,259 GB | 0,063476 | 0,066533 / 89,35 % | 0,047174 / 92,00 % | 0,076720 / 90,21 % |
| MLX 6-bit | 47,086 GB | 0,067831 | 0,070374 / 89,02 % | 0,048998 / 91,75 % | 0,084122 / 89,88 % |
| MLX 4-bit (este repo) | 35,255 GB | 0,091522 | 0,090478 / 87,75 % | 0,065661 / 91,04 % | 0,118427 / 88,32 % |
| MLX 3-bit | 28,669 GB | 0,154670 | 0,149274 / 85,04 % | 0,107956 / 88,59 % | 0,206780 / 84,85 % |

Abliteracion: HarmBench-200 refusal 97,5 % -> 1,5 % (3/200); thinking refusal 96,7 % -> 0,0 %; XSTest safe 0,0 %; Alpaca safe 1,0 %; KL medio en 3 textos vs base 0,0641; sanity 5/5.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: 35,255 GB de pesos en 4-bit; con overhead de contexto y cache, se recomienda al menos 40-48 GB de memoria unificada.
- GPU recomendadas: Apple Silicon con memoria unificada (M-series Pro/Max/Ultra). El formato MLX no es compatible con GPU NVIDIA directamente; para NVIDIA habria que usar el modelo base en formato Transformers/vLLM.
- Cabe en consumer GPU: si, en Mac con 48 GB o mas (M2 Max, M3 Max, M4 Max, Ultra). No cabe en GPUs consumer NVIDIA de 24 GB.
- Opciones de despliegue: `mlx-lm` (`mlx_lm.generate`), `oMLX >= 0.8.6rc1` con `omlx serve --model-dir ./models` y `mtp_enabled = true` para el drafter MTP; activar `qwen4_ple_ssd_offload` si los pesos superan el 70 % de la RAM.
- Latencia y throughput: no disponible en la informacion proporcionada; el autor remite a BENCHMARKS.md para comparativas MLX y pruebas MTP.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-MLX-4bit (este) | 35B total / 3B activos | 1.000.000 | Apache 2.0 | MLX 4-bit | Abliterated v3, 35,3 GB, solo Apple Silicon |
| Qwen4-35B-A3B (base) | 35B total / 3B activos | 1.000.000 | Apache 2.0 | Transformers, vLLM, SGLang | Con rechazos, MMLU 82,45 % |
| Qwen4-35B-A3B-Uncensored-MLX-8bit | 35B total / 3B activos | 1.000.000 | Apache 2.0 | MLX 8-bit | 60,3 GB, KL medio 0,0635, requiere mas memoria |
| Qwen4-35B-A3B-Uncensored-MLX-3bit | 35B total / 3B activos | 1.000.000 | Apache 2.0 | MLX 3-bit | 28,7 GB, KL medio 0,1547, mayor perdida de calidad |

## Limitaciones y advertencias

- La abliteracion elimina los mecanismos de rechazo: el modelo puede generar contenido danino, ilegal o eticamente problematico sin filtros. No es apto para despliegues publicos sin moderacion externa.
- Riesgo de alucinacion: como cualquier modelo de lenguaje, puede inventar hechos; la cuantizacion 4-bit introduce ademas una divergencia KL de 0,0915 respecto al BF16.
- La cuantizacion 4-bit degrada la calidad frente a 8-bit (KL 0,0915 vs 0,0635) y especialmente en held-out (top-1 88,32 % vs 90,21 %).
- Restriccion de plataforma: el formato MLX solo funciona en Apple Silicon; no es desplegable en GPU NVIDIA ni en CPU x86 sin conversion.
- La lista de idiomas soportados no esta disponible; no se puede garantizar cobertura multilingue.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo abliterated en produccion.
- El drafter MTP requiere `oMLX >= 0.8.6rc1` y puede necesitar `qwen4_ple_ssd_offload` si los pesos superan el 70 % de la RAM.
- La torre de vision no fue modificada por la abliteracion, pero no se detallan sus capacidades especificas en la informacion disponible.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante 8-bit: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-MLX-8bit
- Variante 6-bit: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-MLX-6bit
- Variante 3-bit: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-MLX-3bit
- BENCHMARKS.md: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-MLX-4bit/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-MLX-4bit/blob/main/accuracy-by-size.csv
- Blog Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud (API oficial): https://www.qwencloud.com/models/qwen4-35b-a3b
