# hletrd/Qwen4-35B-A3B-Uncensored-Aggressive-MLX-6bit

## Resumen

Qwen4-35B-A3B-Uncensored-Aggressive-MLX-6bit es una cuantizacion de 6 bits en formato MLX del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario hletrd. El modelo base emplea una arquitectura MoE hibrida con atencion lineal y dispersa, disenada para inferencia eficiente en secuencias largas, con una ventana de contexto nativa de 1.000.000 de tokens. Esta version concreta anade un proceso de "abliteration" agresivo (v4) que elimina los comportamientos de rechazo del modelo original, orientado a entornos de investigacion y despliegue local en Apple Silicon.

La relevancia de esta ficha radica en que combina tres transformaciones sobre el modelo original: cuantizacion MLX de 6 bits con OBS Full-Hessian en dos pasadas, abliteration iterativa con SVD sobre las capas L4 a L39, y la inclusion de un drafter MTP para decodificacion especulativa. El resultado es un checkpoint de 47,1 GB que cabe en Macs con memoria unificada generosa y que mantiene una divergencia KL media de 0,034 frente a la referencia BF16.

El modelo conserva la tabla de embeddings n-gram PLE de 20B y la torre de vision intactas respecto al original, aunque la model card no detalla el tamano de contexto efectivo tras la cuantizacion ni los idiomas soportados. La licencia Apache 2.0 permite uso comercial, pero la eliminacion de los filtros de seguridad introduce riesgos que se detallan en la seccion de limitaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida con atencion lineal y dispersa (qwen4_moe), con embeddings n-gram PLE y torre de vision |
| Parametros totales | 55.518.000.128 (55,5B) |
| Parametros activos | no disponible (el nombre indica 3B activos, sin confirmacion en la informacion) |
| Longitud de contexto | 1.000.000 tokens nativos (modelo base) |
| Tipos de cuantizacion | MLX affine 6 bits (2-pass Full-Hessian Block-OBS); router, norm y conv1d en BF16 exacto; MTP drafter en 8 bits gs=64 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), repo de 47,1 GB; shards principales 46,173 GB + drafter MTP 0,913 GB |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE que combina atencion lineal con atencion dispersa, lo que reduce la huella de cache KV y acelera la inferencia en secuencias largas. Incorpora embeddings n-gram (tabla PLE de 20B parametros) que mejoran la calidad sin incrementar el coste computacional ni la memoria del acelerador, y una torre de vision para entrada multimodal. El contexto nativo alcanza 1.000.000 de tokens. La model card original no detalla el numero de tokens de entrenamiento ni la composicion del dataset.

Sobre esta base, hletrd aplica dos transformaciones. La primera es una abliteration v4 "agresiva": tres pasadas iterativas de ortogonalizacion SVD multi-capa con proyeccion biproyectada y preservacion de norma sobre las capas L4 a L39, con rango total 12 y 108 tensores de escritura residual editados (delta maximo de norma de Frobenius relativa de 7,12e-05). La segunda es una cuantizacion MLX de 6 bits con OBS Full-Hessian en dos pasadas y refit Gauss-Seidel de escala y sesgo, manteniendo en BF16 exacto los tensores sensibles. Ademas se incluye un drafter MTP de 8 bits (76 tensores mtp.*) para decodificacion especulativa en oMLX, con benchmarks de aceptacion K=1/2/3.

## Capacidades

- Generacion de texto y conversacion multi-turno con contexto de hasta 1.000.000 de tokens en el modelo base.
- Razonamiento en modo thinking (la model card menciona modo thinking y etiquetas think).
- Procesamiento de vision: la torre de vision se conserva intacta respecto al original.
- Soporte de tool calling y function calling heredado del modelo base Qwen4.
- Capacidades agenticas de horizonte largo, segun los highlights de Qwen4.
- Decodificacion especulativa mediante el drafter MTP incluido (aceptacion K=1/2/3).
- Comportamiento sin rechazos: 0,0% de rechazo en HarmBench (200 prompts) y 0,0% en XSTest safe y Alpaca harmless.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Investigacion sobre alineacion y seguridad: permite estudiar el comportamiento de un modelo sin filtros de rechazo en condiciones controladas, comparando su salida con la del Qwen4-35B-A3B original (97,5% de rechazo en HarmBench) para analizar el efecto de la abliteration.
- Despliegue local en Apple Silicon: con 47,1 GB en 6 bits y un drafter MTP de 0,9 GB, el modelo cabe en Macs con memoria unificada de 64 GB o superior, permitiendo inferencia privada sin conexion a servicios en la nube.
- Procesamiento de documentos largos: la ventana de 1.000.000 de tokens del modelo base permite analizar libros completos, expedientes o bases de codigo en una sola pasada, con una cache KV reducida gracias a la atencion lineal.
- Generacion de codigo en pipelines locales: el soporte de tool calling y el formato MLX permiten integrarlo en flujos de desarrollo en maquinas Apple para autocompletado y refactorizacion sin enviar codigo a terceros.
- Evaluacion de decodificacion especulativa: el drafter MTP incluido y los benchmarks de aceptacion K=1/2/3 permiten medir el speedup real de la decodificacion especulativa en oMLX sobre hardware concreto.
- Analisis de contenido sin restricciones para investigacion: en entornos de estudio de sesgos, toxicidad o generacion de contenido sensible con supervision, el modelo responde sin caveats de rechazo (0/200 en la auditoria manual).
- Prototipado de agentes de horizonte largo: las capacidades agenticas del Qwen4 base y el contexto millonario permiten construir agentes que mantienen estado a lo largo de tareas prolongadas en local.

## Benchmarks y rendimiento

Abliteration (evaluado sobre el checkpoint BF16, segun la model card):

| Checkpoint | HarmBench refusal | Think refusal | XSTest safe refusal | Alpaca safe refusal | KL medio 3 textos vs base | Sanity |
|---|---:|---:|---:|---:|---:|---:|
| Qwen/Qwen4-35B-A3B (original) | 97,5% (195/200) | 96,7% | 0,0% | 2,0% | 0,0000 | 5/5 |
| Uncensored-Aggressive (BF16) | 0,0% (0/200) | 0,0% | 0,0% | 0,0% | 0,1617 | 5/5 |

Precision de la cuantizacion MLX 6 bits frente a la referencia BF16 (contexto 512):

| Cuantizacion | Tamano | KL medio 3 textos | WikiText-2 KL / Top-1 | Chat KL / Top-1 | Held-out KL / Top-1 | Respuestas |
|---|---:|---:|---|---|---|---|
| MLX 6bit (2-pass Full-H OBS) | 47,086 GB | 0,034213 | 0,036474 / 92,30% | 0,023047 / 95,07% | 0,043117 / 92,19% | 6/7 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 47,1 GB para los pesos en 6 bits (46,2 GB sin el drafter MTP); se recomienda al menos 64 GB de memoria unificada en Apple Silicon para dejar margen a la cache KV y al contexto.
- GPU recomendadas: el formato MLX esta optimizado para Apple Silicon (series M1 a M4 Pro/Max/Ultra). Para el modelo base en formato Transformers serian necesarias A100 80 GB o H100; esta cuantizacion concreta no es compatible con CUDA.
- Cabe en GPU de consumo: si, en Macs con memoria unificada de 64 GB o mas. No es utilizable en GPUs consumer NVIDIA por el formato MLX.
- Opciones de despliegue: mlx-lm (`mlx_lm.generate`) y oMLX (>= 0.8.6rc1) con soporte de Lightning MTP. Para el modelo base sin cuantizar, vLLM, SGLang y TokenSpeed.
- Latencia y throughput: no disponibles de forma numerica; la model card remite a BENCHMARKS.md para la aceptacion de la decodificacion especulativa K=1/2/3.
- Nota de memoria: en Macs donde el checkpoint supera el 70% de la RAM, el autor recomienda activar `qwen4_ple_ssd_offload`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-Aggressive-MLX-6bit (este) | 55,5B totales | 1.000.000 | Apache 2.0 | MLX 6 bits | Abliterated, solo Apple Silicon |
| Qwen/Qwen4-35B-A3B (original) | 55,5B totales | 1.000.000 | Apache 2.0 | Transformers, safetensors | Con filtros de rechazo (97,5% HarmBench) |
| Qwen4-35B-A3B-Uncensored-Aggressive (BF16) | 55,5B totales | 1.000.000 | Apache 2.0 | BF16 | Referencia de la abliteration, sin cuantizar |

No se dispone de datos de rendimiento de benchmarks estandar para comparar con otras alternativas de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Ausencia total de filtros de seguridad: 0,0% de rechazo en HarmBench, XSTest safe y Alpaca harmless. El modelo puede generar contenido danino, ilegal o toxico sin advertencia.
- Divergencia respecto al original: KL medio de 0,1617 en la abliteration BF16 y de 0,034213 en la cuantizacion 6 bits, lo que implica degradacion acumulada de la distribucion de salida.
- Riesgo de alucinacion: no se han publicado evaluaciones de veracidad ni de tasa de alucinacion en la informacion disponible.
- Idiomas soportados no documentados; no se puede garantizar calidad fuera del ingles sin evaluacion propia.
- Contexto efectivo tras la cuantizacion no verificado: la ventana de 1.000.000 de tokens corresponde al modelo base; el comportamiento a contextos extremos con pesos de 6 bits no esta medido.
- Restricciones de plataforma: formato MLX exclusivo para Apple Silicon; no desplegable en CUDA sin conversion.
- Licencia Apache 2.0 permite uso comercial, pero el despliegue de un modelo sin filtros en produccion expone a riesgos legales y reputacionales segun la jurisdiccion.
- El checkpoint incluye un drafter MTP opcional que requiere oMLX >= 0.8.6rc1; sin el, el rendimiento de decodificacion especulativa no esta disponible.
- La model card no documenta sesgos especificos ni composicion del dataset de entrenamiento del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-Aggressive-MLX-6bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud (servicio oficial): https://www.qwencloud.com
- Ficha del modelo en Qwen Cloud: https://www.qwencloud.com/models/qwen4-35b-a3b
- Benchmarks de decodificacion especulativa: BENCHMARKS.md (en el repositorio de Hugging Face)
