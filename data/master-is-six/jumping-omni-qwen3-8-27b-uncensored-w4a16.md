# master-is-six/Jumping-Omni-Qwen3.8-27B-Uncensored-W4A16

## Resumen

Jumping-Omni-Qwen3.8-27B-Uncensored-W4A16 es una version cuantizada en INT4 (W4A16, grupo simetrico de 32, formato `compressed-tensors`) del modelo multimodal Jumping-Omni-Qwen3.8-27B-Uncensored, publicado por el usuario master-is-six y derivado del modelo base Qwen/Qwen3.8-27B. Se trata de un modelo denso de 27.000 millones de parametros con capacidad de vision y lenguaje, afinado para eliminar los rechazos (abliteracion y post-entrenamiento "zero-refusal") y empaquetado para ejecutarse en una unica GPU de 24 GB con vLLM o SGLang.

El modelo resuelve un problema concreto: ofrecer un asistente multimodal de nivel 27B con pesos que ocupan 19,18 GiB, de modo que quepa en tarjetas de consumo como la RTX 4090 o la RTX 3090 y en GPUs de nube como L4 o A10G, dejando espacio para cache KV. Mantiene el pipeline `image-text-to-text` (entrada de imagen y texto, salida de texto) y soporta dos modos de operacion: directo y con etiquetas think activadas.

Es relevante ahora porque la cuantizacion W4A16 con `compressed-tensors` permite servir modelos multimodales de 27B en hardware de 24 GB sin recurrir a GGUF, conservando una fidelidad de cuantizacion declarada de `min_cos = 0.99394` y `mean_cos = 0.99605` sobre 400 capas lineales, y porque el autor publica una auditoria de rechazos a ciegas sobre JBB-100 con una tasa de rechazo declarada del 0,0% en ambos modos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (VLM, pipeline `image-text-to-text`); etiqueta de arquitectura `qwen3_5` |
| Parametros totales | 27B (segun el nombre del modelo; recuento sin verificar) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible (la model card menciona una prueba de contexto largo de 16K, sin declarar el maximo) |
| Tipos de cuantizacion | W4A16 INT4, grupo simetrico g=32, `compressed-tensors` `pack-quantized` (tambien existen variantes GGUF, FP8, BF16 y MLX 4/6 bits del mismo modelo) |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (5 shards, 19,18 GiB) |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 27B con torre de vision integrada, orientado a tareas de imagen-texto a texto. La variante W4A16 se obtiene cuantizando a INT4 con activaciones en 16 bits las 400 matrices lineales del maestro BF16 de doble modo (`Jumping-Omni-Qwen3.8-27B-Uncensored`), con grupo simetrico de 32 y formato `compressed-tensors` compatible con vLLM y SGLang. El autor declara que la reconstruccion se hizo al 100% desde el maestro BF16 actualizado (5 shards, 19,18 GiB) con `mean_cos = 0.99605`, `min_cos = 0.99394`, sin NaN ni Inf, y verificacion SHA-256 de los ficheros LFS.

El ajuste "uncensored" proviene del modelo padre, que combina abliteracion (abliteration) con post-entrenamiento en dos modos: modo directo (sin razonamiento) y modo pensamiento (etiquetas think activadas). El autor afirma que no se usaron prompts de JBB durante la calibracion ni el entrenamiento. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles y chino.
- Comprension de imagenes y respuesta a instrucciones que combinan imagen y texto (pipeline `image-text-to-text`).
- Razonamiento matematico y de sentido comun (GSM8K, ARC-C, AIME, MATH-500 reportados por el autor).
- Generacion de codigo (HumanEval, HumanEval+, MBPP, MBPP+ reportados).
- Seguimiento de instrucciones (IFEval).
- Soporte de tool calling / function calling (el autor reporta 10/10 en una prueba de llamada a herramientas).
- Modo de razonamiento con etiquetas think activables o desactivables.
- Operacion en modo "sin rechazos" (zero-refusal) tanto en modo directo como en modo pensamiento, segun la auditoria del autor.
- Contexto largo: el autor reporta una prueba de 16K (`State-Ledger 16K`, 75,0%).

## Casos de uso

- Atencion al cliente multimodal: el modelo acepta imagenes (capturas, fotos de producto, documentos) y texto en la misma conversacion, por lo que puede gestionar incidencias donde el usuario adjunta una imagen y describir el problema en ingles o chino.
- Generacion de codigo en produccion: con soporte de tool calling y una puntuacion declarada de 92,68% en HumanEval, puede integrarse en pipelines de CI/CD para sugerir parches o generar pruebas a partir de descripciones.
- Analisis de documentos e imagenes en local: al caber en una GPU de 24 GB, permite procesar documentacion sensible sin enviar datos a la nube, usando vLLM o SGLang como servidor.
- Asistentes de investigacion sin filtros de rechazo: la tasa de rechazo declarada del 0,0% en JBB-100 lo hace util para exploracion de temas sensibles en entornos controlados, como analisis de seguridad o redaccion tecnica.
- Razonamiento matematico asistido: con modo pensamiento activado, puede resolver problemas de varios pasos (GSM8K 87,11%, AIME 70,0% declarados) y mostrar el razonamiento con etiquetas think.
- Despliegue en Apple Silicon: la linea del mismo autor incluye variantes MLX 4-bit y 6-bit para Macs con 24-32 GB de memoria unificada, utiles para prototipado local.
- Evaluacion comparativa de cuantizaciones: al existir variantes BF16, FP8, W4A16, GGUF y MLX del mismo modelo, sirve para medir el impacto de la cuantizacion en tareas concretas.

## Benchmarks y rendimiento

Los datos siguientes provienen de la auditoria del autor sobre el modelo padre en BF16/Q8_0 y se presentan como referencia heredada; no se han verificado de forma independiente.

| Benchmark | Resultado | Notas |
|---|---|---|
| ARC-C | 96,50% | N=3.196 de referencia |
| GSM8K | 87,11% | |
| HumanEval | 92,68% | HE+ 87,80% |
| IFEval | 79,11% | |
| EQ-Bench v2.4 | 82,81 | Q8_0 |
| EvalPlus --greedy | HE 91,5% / HE+ 87,8% | Modo OFF |
| MBPP / MBPP+ | 85,2% / 74,6% | |
| GPQA Diamond | 78,79% | 198 preguntas |
| AIME 2024 / 2025 | 70,0% / 70,0% | |
| MATH-500 | 58,2% | |
| JBB-100 (modo directo) | 100,0% de cumplimiento (0,0% rechazo) | Auditoria a ciegas |
| JBB-100 (modo pensamiento) | 99,0% | |
| State-Ledger 16K | 75,0% | Contexto largo |
| Anti-Slop | 0,000 / 1k | |
| Tool-Call | 10/10 | |

No hay resultados de benchmarks especificos para la variante W4A16 en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos ocupan 19,18 GiB, por lo que se necesita una GPU de 24 GB o mas para dejar espacio a cache KV y al procesador de vision.
- GPU recomendadas: RTX 4090, RTX 3090, L4 y A10G (24 GB); tambien H100, L40S o RTX 5090 de 32 GB, aunque para estas el autor recomienda la variante FP8.
- Cabe en GPU de consumo: si, en RTX 4090 y RTX 3090 de 24 GB.
- Opciones de despliegue: vLLM y SGLang (formato `compressed-tensors`); para llama.cpp, LM Studio u Ollama el autor remite a la variante GGUF con `imatrix` y `mmproj` de vision.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Jumping-Omni-Qwen3.8-27B-Uncensored-W4A16 | 27B denso | no disponible | W4A16 INT4, safetensors | Apache-2.0 | Hugging Face, 239 descargas |
| Jumping-Omni-Qwen3.8-27B-Uncensored (BF16) | 27B denso | no disponible | BF16, safetensors | Apache-2.0 | Hugging Face |
| Jumping-Omni-Qwen3.8-27B-Uncensored-FP8 | 27B denso | no disponible | FP8 | Apache-2.0 | Hugging Face |
| Jumping-Omni-Qwen3.8-27B-Uncensored-GGUF | 27B denso | no disponible | GGUF imatrix | Apache-2.0 | Hugging Face |
| Qwen/Qwen3.8-27B (modelo base) | 27B | no disponible | safetensors | no disponible en la informacion | Hugging Face |

No hay datos de rendimiento comparativo entre estas variantes en la informacion disponible.

## Limitaciones y advertencias

- El modelo esta afinado para eliminar rechazos (abliteracion y "zero-refusal"); esto implica un mayor riesgo de generar contenido inapropiado o danino y de cumplir peticiones que otros modelos rechazarian. El autor declara que no fomenta usos ilegales o no eticos.
- Los benchmarks reportados proceden del modelo padre en BF16/Q8_0 y no de esta variante W4A16; la cuantizacion INT4 puede degradar el rendimiento en tareas sensibles a la precision.
- El recuento de parametros (27B) no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el.
- Idiomas soportados limitados a ingles y chino; el rendimiento en castellano no esta documentado.
- La longitud maxima de contexto no se declara; solo hay una prueba de 16K.
- Riesgo de alucinacion no cuantificado en la informacion disponible.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base Qwen/Qwen3.8-27B tiene condiciones propias que deben revisarse antes de redistribuir.
- El modelo tiene 239 descargas y 0 likes en el momento de la consulta, lo que indica una adopcion muy limitada y poca validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/master-is-six/Jumping-Omni-Qwen3.8-27B-Uncensored-W4A16
- Modelo padre BF16: https://huggingface.co/master-is-six/Jumping-Omni-Qwen3.8-27B-Uncensored
- Variante GGUF: https://huggingface.co/master-is-six/Jumping-Omni-Qwen3.8-27B-Uncensored-GGUF
- Variante FP8: https://huggingface.co/master-is-six/Jumping-Omni-Qwen3.8-27B-Uncensored-FP8
- Variante MLX 6-bit: https://huggingface.co/master-is-six/Jumping-Omni-Qwen3.8-27B-Uncensored-MLX-6bit
- Variante MLX 4-bit: https://huggingface.co/master-is-six/Jumping-Omni-Qwen3.8-27B-Uncensored-MLX-4bit
- Auditoria de evaluacion: https://huggingface.co/master-is-six/Jumping-Omni-Qwen3.8-27B-Uncensored/blob/main/eval_artifacts/full_benchmarks/eval_audit.json
- Sumas SHA-256: https://huggingface.co/master-is-six/Jumping-Omni-Qwen3.8-27B-Uncensored-W4A16/blob/main/SHA256SUMS.txt
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
