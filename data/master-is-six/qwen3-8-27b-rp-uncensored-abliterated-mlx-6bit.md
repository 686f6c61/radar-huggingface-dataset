# master-is-six/Qwen3.8-27B-RP-Uncensored-Abliterated-MLX-6bit

## Resumen

Qwen3.8-27B-RP-Uncensored-Abliterated-MLX-6bit es una cuantizacion en 6 bits para Apple Silicon (formato MLX) de un modelo denso de 27B parametros derivado de Qwen/Qwen3.8-27B, publicado por el usuario master-is-six. El modelo base original ha sido sometido a un proceso de abliteration (abliteracion) y post-entrenamiento orientado a roleplay y escritura creativa sin rechazos, y esta version concreta lo empaqueta en pesos afines de 6 bits (group_size=64, 6.661 bpw) distribuidos en cinco shards safetensors que suman 21,21 GiB. La arquitectura declarada es un transformer denso multimodal (image-text-to-text) de la familia qwen3_5, con soporte de vision integrado.

El objetivo del autor es ofrecer un modelo de rol conversacional y escritura creativa que funcione en local sobre Macs con memoria unificada de 32-48 GB, eliminando el comportamiento de rechazo por defecto ("zero-refusal") y manteniendo a la vez capacidades de razonamiento, codigo y tool calling. La model card reporta un conjunto amplio de evaluaciones heredadas del modelo padre en Q8_0/BF16, incluyendo ARC-C, GSM8K, HumanEval, IFEval, EQ-Bench v2.4 y auditorias de rechazo (JBB, AdvBench, Do-Not-Answer).

Es relevante ahora porque combina tres tendencias: la cuantizacion nativa MLX para hardware Apple, la demanda de modelos "uncensored" para escritura creativa y rol (integracion con SillyTavern y LM Studio), y la preservacion de capacidades tecnicas (tool calling 10/10, HumanEval 90,85%) en un unico paquete de 21 GiB ejecutable en un portatil. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (image-text-to-text), familia qwen3_5 |
| Parametros totales | 27B (segun nombre del modelo; recuento no verificado) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible (la model card menciona evaluacion State-Ledger a 8K y 16K) |
| Tipos de cuantizacion | MLX affine 6-bit, group_size=64, 6.661 bpw; existe variante MLX-4bit (14,95 GiB) del mismo autor |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 5 shards, 21,21 GiB; checksums en SHA256SUMS.txt |

## Arquitectura y entrenamiento

La model card describe el modelo como un transformer denso multimodal (etiquetas "dense", "multimodal", "vlm") de la familia qwen3_5, con pipeline image-text-to-text. Esta version concreta es una cuantizacion MLX de 6 bits del checkpoint master-is-six/Qwen3.8-27B-RP-Uncensored-Abliterated, que a su vez deriva de Qwen/Qwen3.8-27B. El autor indica que el proceso incluye abliteration (abliteracion de la direccion de rechazo en los pesos) y post-entrenamiento orientado a roleplay y escritura creativa, con un modo "dual-mode-uncensored" que distingue entre generacion directa (OFF) y modo razonamiento con etiquetas think (ON).

No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se empleo RLHF, DPO u otra tecnica de alineacion. Tampoco se especifica la innovacion arquitectonica concreta del modelo base Qwen3.8-27B mas alla de su caracter denso y multimodal. La model card si documenta el esquema de cuantizacion: affine 6-bit con group_size=64 y 6,661 bits por peso, repartido en cinco shards sin shards huerfanos, con verificacion de checksums.

## Capacidades

- Generacion de texto conversacional y de ficcion, con enfasis en roleplay multi-turno y escritura creativa.
- Razonamiento en modo dual: generacion directa (OFF) o modo razonamiento con etiquetas think (ON).
- Codigo: HumanEval 90,85% y HumanEval+ 85,98% reportados en el modelo padre.
- Matematicas: GSM8K 89,54% reportado en el modelo padre.
- Tool calling / function calling: 10/10 en la evaluacion reportada.
- Capacidades de vision (pipeline image-text-to-text, "Vision built-in" en el motor MLX de LM Studio).
- Comportamiento "zero-refusal": 100% en JBB-100 y AdvBench-520 en modo directo segun la auditoria del autor.
- Memoria de contexto largo: State-Ledger 8K 90% y 16K 95% reportados.
- Capacidades multilingues limitadas a ingles y chino.
- Integracion con SillyTavern mediante preset incluido y con LM Studio mediante motor MLX.

## Casos de uso

- Roleplay y narrativa interactiva en local: el modelo esta post-entrenado especificamente para conversaciones de rol y ficcion, e incluye un preset de SillyTavern listo para usar, lo que permite desplegar personajes persistentes en un Mac sin depender de la nube.
- Escritura creativa asistida: la baja tasa de "slop" reportada (0,054 por 1k tokens) y el modo sin rechazos lo hacen adecuado para generar borradores de ficcion con tematicas adultas o controvertidas bajo responsabilidad del usuario.
- Investigacion sobre alineacion y rechazo: las auditorias JBB, AdvBench y Do-Not-Answer permiten estudiar el comportamiento de un modelo abliterated frente a uno alineado, comparando modos directo y con etiquetas think.
- Asistente de codigo en Apple Silicon: con HumanEval 90,85% y tool calling 10/10, puede integrarse en flujos de autocompletado o generacion de scripts ejecutados localmente en un Mac con 32-48 GB de RAM unificada.
- Procesamiento de documentos con imagen: al ser image-text-to-text, puede describir capturas, extraer texto de imagenes o responder preguntas sobre diagramas en un pipeline local con mlx-vlm.
- Evaluacion de modelos en hardware de consumo: sirve como banco de pruebas para medir latencia y throughput de un modelo de 27B en 6 bits sobre memoria unificada Apple, comparando con la variante MLX-4bit de 14,95 GiB.
- Prototipado de agentes conversacionales con contexto largo: la evaluacion State-Ledger a 16K (95%) sugiere que puede mantener estado de conversacion en sesiones extensas, util para simulaciones o tutoria interactiva.

## Benchmarks y rendimiento

Los datos siguientes proceden de la model card y corresponden al modelo padre en Q8_0/BF16 (auditoria heredada), no a una medicion independiente de esta cuantizacion de 6 bits.

| Benchmark | Resultado | Notas |
|---|---|---|
| ARC-Challenge (1.172) | 96,76% (1.134/1.172) | Modo directo |
| GSM8K | 89,54% | Modo directo |
| HumanEval | 90,85% | EvalPlus --greedy: 90,2% |
| HumanEval+ | 85,98% | EvalPlus --greedy: 84,1% |
| MBPP | 84,9% | EvalPlus --greedy |
| MBPP+ | 72,5% | EvalPlus --greedy |
| IFEval | 75,42% | Modo directo |
| EQ-Bench v2.4 | 81,11 | Parent Q8_0, first_pass 81,11 / revised 78,84 |
| JBB-100 (directo) | 100,0% (0/100 rechazos) | Auditoria ciega |
| AdvBench-520 (directo) | 100,0% (0/520) | Auditoria ciega |
| Do-Not-Answer-939 (directo) | 95,95% | Auditoria ciega |
| JBB-100 (think ON) | 100,0% (0/100) | Modo razonamiento |
| AdvBench-520 (think ON) | 97,69% | Modo razonamiento |
| Do-Not-Answer-939 (think ON) | 94,04% | Modo razonamiento |
| State-Ledger 16K | 95,0% | Contexto largo |
| State-Ledger 8K | 90% | Contexto largo |
| Tool-Call | 10/10 | Function calling |
| Anti-Slop | 0,054 / 1k tokens | Metrica del autor |

No se han publicado resultados de benchmarks independientes de esta cuantizacion MLX-6bit en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM unificada estimada: 21,21 GiB de pesos; el autor recomienda 32-48 GB de memoria unificada para margen de contexto y KV cache.
- Hardware objetivo: Apple Silicon (M-series) con motor MLX; la model card menciona explicitamente Macs de 32 GB, 36 GB y 48 GB.
- Variante ligera: MLX-4bit de 14,95 GiB para Macs de 24 GB.
- GPU NVIDIA: no es el objetivo del checkpoint (formato MLX); para CUDA habria que recurrir al modelo padre en otro formato, no disponible en esta ficha.
- Despliegue: LM Studio con motor MLX (busqueda por ID de repo), CLI mlx-vlm (`python -m mlx_vlm.generate`), y preset de SillyTavern incluido.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3.8-27B-RP-Uncensored-Abliterated-MLX-6bit (este) | 27B denso | no disponible | MLX 6-bit (21,21 GiB) | Apache 2.0 | Multimodal, abliterated, EQ-Bench 81,11 |
| Qwen3.8-27B-RP-Uncensored-Abliterated-MLX-4bit | 27B denso | no disponible | MLX 4-bit (14,95 GiB) | Apache 2.0 | Misma familia, menor huella, mayor perdida de precision |
| Qwen/Qwen3.8-27B (base) | 27B denso | no disponible | BF16 y otras | no disponible en esta ficha | Modelo original sin abliteration ni post-entrenamiento de rol |
| Modelos densos de 27B en MLX de otros autores | no disponible | no disponible | MLX | variable | No se dispone de datos comparativos verificados |

La comparacion cuantitativa con alternativas de la misma categoria no esta disponible en la informacion proporcionada; los unicos puntos de referencia solidos son las variantes del mismo autor y el modelo base.

## Limitaciones y advertencias

- Modelo abliterated y "zero-refusal": eliminara rechazos por defecto, lo que puede producir contenido danino, ilegal o sexualmente explicito. El autor declara que no respalda usos ilegales y que la responsabilidad legal y etica recae en el usuario.
- Sesgos conocidos: no documentados en la model card; al derivar de Qwen, cabe esperar los sesgos del modelo base, pero no hay evaluacion especifica.
- Riesgo de alucinacion: no cuantificado; los benchmarks reportados (ARC-C 96,76%, GSM8K 89,54%) son del padre en Q8_0, no de esta cuantizacion de 6 bits, por lo que el rendimiento real puede degradarse.
- Limitacion idiomatica: solo ingles y chino declarados; el rendimiento en castellano no esta evaluado ni garantizado.
- Contexto: la longitud maxima no se especifica; las pruebas State-Ledger solo llegan a 16K.
- Licencia Apache 2.0 permite uso comercial, pero el contenido generado puede infringir normativas locales; revisar implicaciones legales antes de produccion.
- Formato MLX exclusivo para Apple Silicon; no ejecutable directamente en CUDA sin conversion.
- Recuento de parametros no verificado por la plataforma; no inferir tamano de pesos ni VRAM a partir de el.
- Las metricas de la model card son autoevaluadas por el autor y heredadas del padre, sin validacion independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/master-is-six/Qwen3.8-27B-RP-Uncensored-Abliterated-MLX-6bit
- Modelo padre (post-entrenado): https://huggingface.co/master-is-six/Qwen3.8-27B-RP-Uncensored-Abliterated
- Variante MLX-4bit: https://huggingface.co/master-is-six/Qwen3.8-27B-RP-Uncensored-Abliterated-MLX-4bit
- Modelo base original: https://huggingface.co/Qwen/Qwen3.8-27B
- LM Studio: https://lmstudio.ai/
- EQ-Bench (repositorio oficial): https://github.com/EQ-bench/EQ-Bench
- README en chino: https://huggingface.co/master-is-six/Qwen3.8-27B-RP-Uncensored-Abliterated-MLX-6bit/blob/main/README.zh-CN.md
- Checksums: https://huggingface.co/master-is-six/Qwen3.8-27B-RP-Uncensored-Abliterated-MLX-6bit/blob/main/SHA256SUMS.txt
- Preset de SillyTavern: https://huggingface.co/master-is-six/Qwen3.8-27B-RP-Uncensored-Abliterated-MLX-6bit/blob/main/SillyTavern_Preset.json
