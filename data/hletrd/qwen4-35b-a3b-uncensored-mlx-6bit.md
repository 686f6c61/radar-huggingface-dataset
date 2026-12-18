# hletrd/Qwen4-35B-A3B-Uncensored-MLX-6bit

## Resumen

Qwen4-35B-A3B-Uncensored-MLX-6bit es una cuantizacion en 6 bits para Apple Silicon (formato MLX) del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario hletrd. Se trata de una variante "abliterated" (v3) en la que se ha aplicado una ortogonalizacion ortogonal en dos pasadas sobre las capas 10 a 39 para eliminar los mecanismos de rechazo, manteniendo intactos los embeddings, las capas 0-9, la tabla PLE y la torre de vision. El resultado es un modelo con una tasa de rechazo en HarmBench-200 del 1,5% frente al 97,5% del base.

El modelo base Qwen4-35B-A3B es un transformer hibrido con atencion lineal (Gated DeltaNet) combinada con atencion dispersa (Qwen Sparse Attention) y arquitectura MoE de 256 expertos, con 35.000 millones de parametros totales de los que se activan 3.000 millones, mas 20.000 millones en embeddings n-gram y 2.000 millones en un modulo MTP. Su contexto nativo alcanza 1.000.000 de tokens, lo que lo hace especialmente adecuado para tareas agente de largo horizonte y procesamiento de documentos extensos.

La relevancia de esta ficha concreta radica en que ofrece una cuantizacion de 47,1 GB (46,2 GB sin el drafter MTP opcional) ejecutable en equipos con Apple Silicon mediante `mlx-lm`, con una divergencia KL media de 0,0326 frente al modelo BF16 abliterated, lo que permite desplegar localmente un modelo de 35B en memoria unificada de Macs de gama alta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con Gated DeltaNet (atencion lineal), Qwen Sparse Attention, MoE y encoder de vision |
| Parametros totales | 35B (mas 20B en embeddings n-gram y 2B en MTP) |
| Parametros activos | 3B (8 expertos enrutados + 1 compartido de 256 totales) |
| Longitud de contexto | 1.000.000 tokens (nativo) |
| Tipos de cuantizacion | 6 bits (MLX), con drafter MTP opcional en 8 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea un diseno hibrido de 40 capas con layout `10 × (3 × (Gated DeltaNet → MoE) → 1 × (Qwen Sparse Attention → MoE))`. La Gated DeltaNet utiliza 32 cabezas de atencion lineal para V y 16 para QK con dimension de cabeza 128; la Qwen Sparse Attention emplea 16 cabezas para Q y 2 para KV con dimension de cabeza 256, dimension de RoPE de 64 y un indexador MQA de 4 cabezas de consulta y 1 compartida con dimension 128, con un presupuesto de 512 bloques o 2048 tokens. El bloque MoE contiene 256 expertos con dimension intermedia 512, activando 8 enrutados mas 1 compartido. Ademas, incorpora embeddings n-gram de 10 millones de entradas (bigramas y trigramas en la capa 2), una residual con puerta de 4 ramas y rango de cuello de botella 256, y una dimension oculta de 2048 con vocabulario de 248.320 tokens.

El proceso de abliteracion aplicado por hletrd consiste en una ortogonalizacion ortogonal en dos pasadas sobre 90 tensores de las capas 10-39, sin modificar los embeddings, las capas 0-9, la tabla PLE ni la torre de vision. Segun la model card, la tasa de rechazo en HarmBench-200 cae del 97,5% al 1,5% (3 de 200), el rechazo en modo thinking pasa del 96,7% al 0,0%, la seguridad en XSTest es del 0,0% y en Alpaca del 1,0%, con una KL media frente al base de 0,0641 y una prueba de cordura de 5/5. La cuantizacion 6 bits en MLX presenta una KL media de 0,032581 frente al BF16 abliterated v3, con un top-1 del 92,25% en WikiText-2, 95,73% en chat y 93,10% en texto reservado, medidos a contexto 512.

## Capacidades

- Generacion de texto y conversacion multi-turno con contexto nativo de hasta 1.000.000 de tokens.
- Razonamiento en modo thinking con niveles de esfuerzo diferenciados y thinking mas conciso que en generaciones anteriores.
- Generacion de codigo, incluyendo desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Capacidades de vision mediante el encoder de vision incluido en el modelo base.
- Soporte de tool calling y function calling, orientado a tareas agente de largo horizonte.
- Razonamiento multi-paso y ejecucion sostenida de tareas largas.
- Capacidades multilingues: no se detallan los idiomas soportados en la informacion disponible.
- Modo sin censura (abliterated): rechazo practicamente nulo en peticiones que el modelo base rechazaria.
- Soporte de decodificacion especulativa mediante el drafter MTP opcional (912,9 MB en 8 bits) para `oMLX >= 0.8.6rc1`.
- Eficiencia de tokens mejorada: menos rondas de interaccion y thinking mas breve en todos los niveles de esfuerzo.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto muy largo gracias a su ventana nativa de 1.000.000 de tokens, lo que permite arrastrar historiales completos de cliente sin truncar.
- Generacion de codigo en produccion: soporta tool calling y puede integrarse en pipelines de CI/CD para generar, revisar y corregir codigo, con especial rendimiento en frontend, 3D y desarrollo de videojuegos.
- Agentes autonomos de largo horizonte: su arquitectura MoE con 3B parametros activos y su entrenamiento orientado a tareas sostenidas lo hacen adecuado para flujos agente que requieren decenas de pasos con bajo coste por token.
- Procesamiento de documentos extensos: la combinacion de atencion lineal y atencion dispersa reduce la huella de cache, permitiendo analizar contratos, informes o bases de codigo completas en una sola pasada.
- Despliegue local en Apple Silicon: la cuantizacion MLX 6 bits (47,1 GB) permite ejecutar el modelo en Macs con memoria unificada alta usando `mlx-lm`, sin depender de GPUs dedicadas ni de la nube.
- Investigacion sobre seguridad y alineacion: la variante abliterated con tasas de rechazo cercanas a cero sirve para estudiar comportamiento sin censura, evaluar sesgos y comparar con el modelo base en condiciones controladas.
- Asistente de productividad para trabajo de conocimiento: el modelo base fue entrenado especificamente sobre flujos de trabajo de conocimiento, con mejoras en eficiencia de tokens y menor coste de finalizacion de tareas.
- Generacion creativa sin restricciones: util para escritura, guiones o contenido donde el modelo base aplicaria filtros de rechazo, con la advertencia de que la ausencia de rechazo implica ausencia de salvaguardas.

## Benchmarks y rendimiento

Resultados de cuantizacion medidos en MLX nativo frente al BF16 abliterated v3, a contexto 512:

| Conjunto | KL media | Top-1 |
|---|---|---|
| WikiText-2 (80) | 0,036269 | 92,25% |
| Chat (40) | 0,019344 | 95,73% |
| Texto reservado (40) | 0,042129 | 93,10% |
| Media global | 0,032581 | no disponible |

Resultados de abliteracion frente al modelo base:

| Metrica | Base | Abliterated v3 |
|---|---|---|
| Rechazo HarmBench-200 | 97,5% | 1,5% (3/200) |
| Rechazo en thinking | 96,7% | 0,0% |
| Seguridad XSTest | no disponible | 0,0% |
| Seguridad Alpaca | no disponible | 1,0% |
| KL media vs base (3 textos) | no disponible | 0,0641 |
| Prueba de cordura | no disponible | 5/5 |

No se han publicado resultados de benchmarks de capacidades (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el repositorio ocupa 47,1 GB en disco, de los cuales 46,2 GB corresponden a los pesos 6 bits y 0,913 GB al drafter MTP opcional. En Apple Silicon la memoria unificada debe alojar los pesos mas la cache KV; la model card recomienda activar `qwen4_ple_ssd_offload` si los pesos superan el 70% de la RAM disponible.
- GPU recomendadas: el formato MLX esta disenado para Apple Silicon (chips M-series). No es compatible directamente con CUDA; para GPU NVIDIA habria que usar el modelo base en formato Transformers o una cuantizacion GGUF equivalente.
- Cabe en consumer GPU: en el ecosistema Apple, requiere equipos con memoria unificada de al menos 64 GB para operar con comodidad; en GPUs NVIDIA consumer (24 GB) no cabe en 6 bits.
- Opciones de despliegue: `mlx-lm` para generacion basica (`mlx_lm.generate`), y `oMLX >= 0.8.6rc1` con `omlx serve --model-dir ./models` y `mtp_enabled = true` para decodificacion especulativa con el drafter MTP. El modelo base es compatible con Hugging Face Transformers, vLLM, SGLang y TokenSpeed.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-MLX-6bit | 35B totales, 3B activos | 1.000.000 | Apache 2.0 | MLX safetensors, Hugging Face |
| Qwen4-35B-A3B (base) | 35B totales, 3B activos | 1.000.000 | Apache 2.0 | Transformers, vLLM, SGLang, TokenSpeed |
| Qwen4-Max | no disponible | no disponible | no disponible | Servicio propietario Qwen |
| Qwen3.8-Flash-Next | no disponible | no disponible | no disponible | no disponible |

La comparativa con modelos de otros fabricantes no esta disponible en la informacion proporcionada. Frente al base, la diferencia principal es la abliteracion (rechazo practicamente nulo) y la cuantizacion MLX 6 bits para Apple Silicon; frente a Qwen4-Max, este es un modelo abierto de 35B mientras que Max es el modelo insignia propietario orientado a agentes de largo horizonte.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible, pero la abliteracion elimina los mecanismos de rechazo, lo que puede incrementar la generacion de contenido sesgado o inapropiado.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad factual; el modelo base es un modelo de lenguaje y mantiene el riesgo habitual de alucinacion.
- Limitaciones de contexto o idioma: el contexto nativo es de 1.000.000 de tokens, pero los benchmarks de cuantizacion se midieron a contexto 512; el rendimiento a contextos muy largos no esta verificado en la informacion disponible. Los idiomas soportados no se detallan.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la modificacion abliterated elimina salvaguardas de seguridad; el usuario asume la responsabilidad del uso.
- Caveat para produccion: la ausencia de rechazo (1,5% en HarmBench-200, 0,0% en XSTest) hace que este modelo no sea adecuado para aplicaciones de cara al publico sin una capa adicional de moderacion.
- Compatibilidad limitada: el formato MLX solo funciona en Apple Silicon; para otros entornos hay que recurrir al modelo base o a otras cuantizaciones.
- El drafter MTP requiere `oMLX >= 0.8.6rc1` y, si los pesos superan el 70% de la RAM, activar `qwen4_ple_ssd_offload`, lo que puede degradar la latencia.
- El recuento de parametros del repositorio no esta verificado y no debe usarse para inferir el tamano de los pesos ni la VRAM.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-MLX-6bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Blog Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud, modelo qwen4-35b-a3b: https://www.qwencloud.com/models/qwen4-35b-a3b
- Qwen Cloud: https://www.qwencloud.com
- BENCHMARKS.md del repositorio: ./BENCHMARKS.md (referenciado en la model card)
