# hletrd/Qwen4-35B-A3B-Uncensored-MLX-4bit

## Resumen

Qwen4-35B-A3B-Uncensored-MLX-4bit es una cuantizacion en 4 bits para Apple Silicon (formato MLX) del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario hletrd. El modelo base es un transformer causal con encoder de vision y arquitectura MoE (Mixture of Experts) que activa 3B de sus 35B parametros por token, disenado por el equipo Qwen para inferencia eficiente en entornos locales y autoalojados.

La modificacion principal respecto al modelo original es una "abliteracion" en dos pasadas con ortogonalizacion que preserva la norma en las capas 10-39 (90 tensores), eliminando la mayor parte de los rechazos del modelo. Segun la model card, la tasa de rechazo en HarmBench-200 baja del 97,5% al 1,5%, y el rechazo en modo thinking pasa del 96,7% al 0,0%. El modelo incluye ademas un drafter MTP opcional en 8 bits (`model-mtp.safetensors`, 912,9 MB) para decodificacion especulativa en `oMLX`.

Es relevante porque combina una arquitectura de ultima generacion (atencion lineal Gated DeltaNet + atencion dispersa, contexto nativo de 1.000.000 de tokens, embeddings n-gram) con una cuantizacion 4-bit de 35,255 GB que permite ejecutarlo en equipos Apple Silicon con memoria unificada, manteniendo una fidelidad alta respecto al BF16 abliterado (KL medio de 0,0586).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal MoE hibrido: Gated DeltaNet (atencion lineal) + Qwen Sparse Attention, con encoder de vision y embeddings n-gram |
| Parametros totales | 35B (mas 20B de embeddings n-gram y 2B de MTP) |
| Parametros activos | 3B |
| Longitud de contexto | 1.000.000 de tokens (nativo, segun el modelo base) |
| Tipos de cuantizacion | 4-bit (MLX); el drafter MTP opcional en 8-bit |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer causal con encoder de vision. Su layout oculto es 10 x (3 x (Gated DeltaNet -> MoE) -> 1 x (Qwen Sparse Attention -> MoE)), con 40 capas y dimension oculta de 2048. La Gated DeltaNet usa 32 cabezas de atencion lineal para V y 16 para QK, con dimension de cabeza 128. La Qwen Sparse Attention usa 16 cabezas para Q y 2 para KV, dimension de cabeza 256, RoPE de dimension 64 y un indexador MQA con 4 cabezas de consulta y 1 cabeza de clave compartida (dimension 128), con un presupuesto de 512 bloques o 2048 tokens. El MoE tiene 256 expertos, de los que se activan 8 enrutados mas 1 compartido, con dimension intermedia de 512. Incorpora ademas un Gated Residual con 4 ramas y rango de cuello de botella 256, y una capa MTP entrenada.

El vocabulario es de 248.320 tokens (con padding), y los embeddings n-gram son de 10.000.000 (bigramas y trigramas en la capa 2). La combinacion de atencion lineal y atencion dispersa reduce drasticamente la huella de cache KV y acelera la inferencia en secuencias largas. El modelo base se entreno en dos fases (pre-entrenamiento y post-entrenamiento), aunque la model card no detalla el numero de tokens ni la composicion del dataset ni si se uso RLHF o DPO.

La modificacion de hletrd aplica una abliteracion en dos pasadas con ortogonalizacion que preserva la norma sobre las capas 10-39 (90 tensores), dejando intactos los embeddings, las capas 0-9, la tabla PLE y el vision tower. La cuantizacion 4-bit se midio contra el BF16 abliterado v3 en MLX con contexto 512: KL medio de 0,058557, con top-1 de 90,17% en WikiText-2, 94,47% en chat y 90,61% en texto reservado.

## Capacidades

- Generacion de texto y conversacion multi-turno.
- Razonamiento con modo thinking y niveles de esfuerzo configurables (segun el modelo base).
- Capacidades de vision gracias al encoder de vision del modelo base.
- Generacion de codigo, incluyendo desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales (segun el modelo base).
- Capacidades agenticas de largo horizonte y razonamiento multi-paso.
- Soporte de tool calling y function calling (heredado del modelo base; la model card menciona herramientas integradas en el servicio oficial).
- Multilingue: no se detalla la lista de idiomas soportados.
- Decodificacion especulativa mediante el drafter MTP opcional en `oMLX >= 0.8.6rc1`.
- Comportamiento sin censura: rechazo reducido al 1,5% en HarmBench-200 y 0,0% en modo thinking.

## Casos de uso

- Asistente local en Apple Silicon: el modelo se ejecuta con `mlx-lm` en equipos con memoria unificada, permitiendo un asistente conversacional privado sin depender de la nube. La cuantizacion 4-bit de 35,255 GB cabe en Macs con 64 GB o mas de RAM.
- Atencion al cliente automatizada: la ventana de contexto nativa de 1.000.000 de tokens permite gestionar conversaciones multi-turno con historiales largos y documentacion de referencia extensa sin truncar.
- Generacion de codigo en produccion: el soporte de tool calling y su rendimiento en tareas de desarrollo frontend y videojuegos lo hacen adecuado para integrarse en pipelines que requieren llamadas a herramientas y generacion de codigo en ciclos iterativos.
- Agentes de largo horizonte: la arquitectura Qwen4 esta optimizada para tareas agenticas sostenidas con multiples rondas de interaccion y menor consumo de tokens por tarea, lo que reduce coste y latencia en flujos automatizados.
- Analisis de documentos e imagenes: el encoder de vision permite procesar capturas, diagramas o documentacion visual junto con texto en un mismo flujo.
- Investigacion sobre seguridad y alineacion: la version abliterada sirve para estudiar el comportamiento de modelos sin rechazo, evaluar sesgos y comparar con el modelo base en condiciones controladas.
- Generacion de contenido creativo sin filtros: util para escritura, guiones o prototipado donde se necesita un modelo que no aplique rechazos por defecto, con la advertencia de revision humana obligatoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card solo reporta metricas de fidelidad de la cuantizacion y de la abliteracion:

| Metrica | Valor |
|---|---|
| Tamano (MLX 4bit) | 35,255 GB |
| KL medio vs BF16 abliterado v3 | 0,058557 |
| WikiText-2 KL / top-1 | 0,059247 / 90,17% |
| Chat KL / top-1 | 0,034549 / 94,47% |
| Texto reservado KL / top-1 | 0,081876 / 90,61% |
| HarmBench-200 rechazo (base -> abliterado) | 97,5% -> 1,5% (3/200) |
| Rechazo en thinking (base -> abliterado) | 96,7% -> 0,0% |
| XSTest safe | 0,0% |
| Alpaca safe | 1,0% |
| KL medio de 3 textos vs base | 0,0641 |
| Sanity | 5/5 |

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: 35,255 GB de pesos en 4-bit; con overhead de cache y runtime, se recomienda al menos 48-64 GB de memoria unificada en Apple Silicon.
- GPU recomendadas: equipos Apple Silicon (M-series) con memoria unificada; el formato MLX no esta pensado para GPU NVIDIA.
- Cabe en consumer GPU: si, en Macs con 64 GB o mas de RAM unificada; en GPUs NVIDIA consumer no es el formato nativo.
- Opciones de despliegue: `mlx-lm` para generacion; `oMLX >= 0.8.6rc1` para MTP con `mtp_enabled = true` y, si los pesos superan el 70% de la RAM, `qwen4_ple_ssd_offload`. El modelo base en formato Transformers es compatible con vLLM, SGLang y TokenSpeed, pero esta cuantizacion concreta es MLX.
- Latencia y throughput: no disponibles. La decodificacion especulativa con el drafter MTP puede reducir la latencia, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-MLX-4bit | 35B (3B activos) | 1.000.000 | Apache 2.0 | MLX 4-bit | Abliterado, para Apple Silicon |
| Qwen/Qwen4-35B-A3B | 35B (3B activos) | 1.000.000 | Apache 2.0 | Transformers (BF16) | Modelo base oficial, con rechazos |
| Qwen4-Max | no disponible | no disponible | no disponible | no disponible | Flagship ultra-disperso de la serie Qwen4, orientado a agentes de largo horizonte |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La abliteracion elimina la mayor parte de los rechazos, lo que aumenta el riesgo de generar contenido danino, ilegal o sesgado; requiere filtros y supervision humana en produccion.
- Riesgo de alucinacion inherente a los modelos de lenguaje; la cuantizacion 4-bit introduce ademas una perdida de fidelidad medible (KL medio de 0,0586).
- La lista de idiomas soportados no esta disponible; no se garantiza un rendimiento multilingue uniforme.
- El formato MLX limita el despliegue a Apple Silicon; no es directamente utilizable en GPU NVIDIA sin reconvertir.
- El drafter MTP es opcional y requiere `oMLX >= 0.8.6rc1`; su uso no esta cubierto por `mlx-lm` estandar.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo abliterado.
- El recuento de parametros del repositorio no esta verificado; el tamano de pesos (35,255 GB) es el dato fiable para planificar memoria.
- La model card no documenta la composicion del dataset de entrenamiento ni si hubo RLHF o DPO, lo que dificulta evaluar sesgos conocidos.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Blog Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud (servicio oficial): https://www.qwencloud.com/models/qwen4-35b-a3b
- BENCHMARKS.md del repositorio: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-MLX-4bit/blob/main/BENCHMARKS.md
