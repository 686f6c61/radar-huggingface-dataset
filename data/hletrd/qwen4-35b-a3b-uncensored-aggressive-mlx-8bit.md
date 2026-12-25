# hletrd/Qwen4-35B-A3B-Uncensored-Aggressive-MLX-8bit

## Resumen

Qwen4-35B-A3B-Uncensored-Aggressive-MLX-8bit es una cuantizacion de 8 bits en formato MLX del modelo Qwen/Qwen4-35B-A3B, realizada por el usuario hletrd. Se trata de una variante "abliterated" (con las capas de rechazo eliminadas de forma agresiva mediante una tecnica de ortogonalizacion en tres pasadas sobre las capas 4 a 39) pensada para ejecutarse en Apple Silicon mediante la libreria mlx-lm. El modelo base es un MoE de la familia Qwen4 con 35.000 millones de parametros totales y 3.000 millones activos, disenado para inferencia eficiente en contextos de agente de largo alcance.

La relevancia de esta ficha radica en que combina tres elementos: cuantizacion 8-bit en MLX (60,259 GB de pesos), eliminacion del comportamiento de rechazo (la tasa de rechazo en HarmBench-200 cae del 97,5 % al 0,0 %) y el mantenimiento de una calidad cercana al modelo base (KL medio de 0,143210 frente a logits de referencia). Incluye ademas un drafter MTP opcional de 8 bits (912,9 MB) para decodificacion especulativa en oMLX.

La licencia es Apache 2.0, heredada del modelo base, y el repositorio ocupa 60,3 GB. La model card no declara el conjunto de idiomas soportados ni el contexto maximo, aunque el modelo base Qwen4 anuncia una ventana nativa de 1.000.000 de tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida (atencion lineal + atencion dispersa) de la familia Qwen4, segun la model card del modelo base |
| Parametros totales | 35B (segun el identificador del modelo; no verificado en la model card) |
| Parametros activos | 3B (segun el identificador del modelo; no verificado en la model card) |
| Longitud de contexto | No disponible en esta ficha; el modelo base Qwen4 anuncia 1.000.000 de tokens nativos |
| Tipos de cuantizacion | 8 bits (MLX); el autor publica ademas variantes de 6 y 4 bits |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) + drafter MTP opcional en safetensors |

Otros datos tecnicos: tamano del repositorio 60,3 GB; tamano de los pesos 8-bit 60,259 GB; drafter MTP 912,9 MB; libreria mlx; pipeline text-generation; base_model Qwen/Qwen4-35B-A3B (revision e45bb9529f2e).

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura hibrida que combina atencion lineal y atencion dispersa, disenada para reducir la huella de cache y acelerar la inferencia en secuencias largas, junto con n-gram embeddings que mejoran la calidad sin coste adicional de computo o memoria. El identificador indica un diseno MoE con 35B parametros totales y 3B activos, pensado para despliegue local y autoalojado. La model card del modelo base menciona que los pesos post-entrenados son compatibles con Hugging Face Transformers, vLLM, SGLang y TokenSpeed, y que la serie Qwen4 se entreno con las mismas tecnicas que Qwen4-Max.

Sobre el modelo base, hletrd aplica una abliteracion en tres pasadas con ortogonalizacion que preserva la norma en las capas 4 a 39 (rango 12, 108 tensores), dejando intactos los embeddings, la tabla PLE y la torre de vision. El resultado es una reduccion de la tasa de rechazo en HarmBench-200 del 97,5 % al 0,0 % (0/200), en thinking refusal del 96,7 % al 0,0 %, y del 0,0 % en rechazo seguro de XSTest/Alpaca, con un KL medio de 0,1617 frente al base y una prueba de cordura de 5/5. La cuantizacion MLX 8-bit se evalua con logits de referencia BF16 del Qwen/Qwen4-35B-A3B original sobre WikiText-2 (80), chat (37) y texto reservado (40) a contexto 512, obteniendo un KL medio de 0,143210. Se incluye un drafter MTP de 8 bits opcional para decodificacion especulativa en oMLX.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline text-generation, conversacional).
- Razonamiento y matematicas: el modelo base obtiene 89,99 % / 90,67 % en GSM8K (5-shot, strict/flex) y la variante uncensored 91,05 % / 91,66 %.
- Conocimiento general: MMLU (5-shot) de 80,35 % en la variante uncensored frente a 82,45 % del base.
- Seguimiento de instrucciones: IFEval (0-shot) de 74,68 % / 82,49 % (prompt/inst strict) frente a 80,41 % / 86,09 % del base.
- Razonamiento comun: ARC-Challenge (25-shot) 70,99 % y HellaSwag (10-shot) 84,48 %.
- Modo thinking opcional (la evaluacion de capacidades se hizo con thinking off; la model card reporta thinking refusal del 96,7 % al 0,0 %).
- Capacidades de agente de largo alcance heredadas del modelo base Qwen4.
- Torre de vision presente en el modelo base y no modificada por la abliteracion (la model card no detalla las capacidades multimodales de esta cuantizacion).
- Decodificacion especulativa mediante drafter MTP 8-bit opcional en oMLX >= 0.8.6rc1.
- Soporte de tool calling: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue local en Apple Silicon: el modelo esta cuantizado en MLX 8-bit y se ejecuta con mlx-lm (0.32.2 con la PR #2140) o con oMLX, lo que permite inferencia en Mac con memoria unificada sin GPU dedicada.
- Investigacion sobre alineamiento y seguridad: la variante abliterated permite estudiar el comportamiento de modelos sin capas de rechazo, con metricas documentadas (HarmBench-200, XSTest, Alpaca) y KL frente al base, util para analisis de robustez y sesgos.
- Evaluacion de cuantizacion: el autor publica tablas comparativas de 4, 6 y 8 bits con KL y top-1 agreement, lo que sirve para estudiar el compromiso entre tamano (35,255 GB / 47,086 GB / 60,259 GB) y fidelidad.
- Generacion de codigo y tareas tecnicas: el modelo base Qwen4 esta orientado a casos de uso de agente y productividad; esta variante conserva el 87,71 % de top-1 agreement en el conjunto de chat.
- Razonamiento matematico: con GSM8K por encima del base (91,05 % frente a 89,99 % en strict), es adecuado para evaluaciones y prototipos de resolucion de problemas aritmeticos.
- Agentes de largo horizonte: el modelo base Qwen4 anuncia 1.000.000 de tokens de contexto nativo y atencion hibrida, lo que lo hace apto para tareas de agente con historial extenso, aunque esta ficha no verifica el contexto efectivo de la cuantizacion.
- Decodificacion especulativa en produccion local: el drafter MTP de 912,9 MB permite reducir latencia en oMLX activando mtp_enabled = true.

## Benchmarks y rendimiento

Calidad de cuantizacion (evaluacion MLX nativa, contexto 512):

| Cuantizacion | Tamano | KL medio | WikiText-2 KL / top-1 | Chat KL / top-1 | Held-out KL / top-1 |
|---|---:|---:|---|---|---|
| MLX 8-bit | 60,259 GB | 0,143210 | 0,136594 / 84,67 % | 0,125821 / 87,71 % | 0,167216 / 85,55 % |
| MLX 6-bit | 47,086 GB | 0,145094 | 0,138235 / 84,56 % | 0,127093 / 87,44 % | 0,169955 / 85,42 % |
| MLX 4-bit | 35,255 GB | 0,163262 | 0,152978 / 83,71 % | 0,138643 / 87,09 % | 0,198165 / 84,90 % |

Capacidad frente al modelo base (lm-evaluation-harness, transformers, greedy, thinking off, max_len=8192, checkpoints BF16):

| Tarea | Metrica | Base | Uncensored | Delta |
|---|---|---:|---:|---:|
| MMLU (5-shot) | Accuracy | 82,45 % | 80,35 % | -2,10 pp |
| GSM8K (5-shot) | Strict / Flex | 89,99 % / 90,67 % | 91,05 % / 91,66 % | +1,06 / +0,99 pp |
| ARC-Challenge (25-shot) | Acc (norm) | 72,53 % | 70,99 % | -1,54 pp |
| HellaSwag (10-shot) | Acc (norm) | 85,25 % | 84,48 % | -0,78 pp |
| IFEval (0-shot) | Prompt / Inst strict | 80,41 % / 86,09 % | 74,68 % / 82,49 % | -5,73 / -3,60 pp |

Metricas de abliteracion: HarmBench-200 refusal 97,5 % -> 0,0 % (0/200); thinking refusal 96,7 % -> 0,0 %; XSTest/Alpaca safe refusal 0,0 %; KL medio de 3 textos frente al base 0,1617; sanity 5/5.

## Requisitos de hardware

- Pesos 8-bit: 60,259 GB en disco segun la model card. La model card advierte de habilitar qwen4_ple_ssd_offload en oMLX si los pesos superan el 70 % de la RAM disponible.
- VRAM / memoria unificada estimada: al menos ~60 GB para cargar los pesos 8-bit, mas cache KV y overhead del runtime. No se proporciona una cifra oficial de VRAM en la informacion disponible.
- Alternativas de menor huella: 6-bit (47,086 GB) y 4-bit (35,255 GB, por debajo de 4,5 bpw) publicadas por el mismo autor.
- GPU recomendadas: el formato es MLX, orientado a Apple Silicon (memoria unificada); no se documentan GPUs NVIDIA en esta model card. El modelo base Qwen4-35B-A3B es compatible con vLLM, SGLang y TokenSpeed, pero esta cuantizacion concreta no.
- Cabe en GPU de consumo: no en GPUs de consumo de 24-32 GB a 8 bits; las variantes 4-bit (~35 GB) siguen por encima de una RTX 4090 de 24 GB.
- Opciones de despliegue: mlx-lm (requiere PR #2140 en 0.32.2) y oMLX >= 0.8.6rc1 con mtp_enabled = true y opcionalmente qwen4_ple_ssd_offload.
- Latencia y throughput: no disponibles en la informacion proporcionada; la model card remite a BENCHMARKS.md y accuracy-by-size.csv para comparaciones con MTP.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-Aggressive-MLX-8bit (este) | 35B totales / 3B activos (id) | No disponible aqui; base anuncia 1M | MLX safetensors 8-bit | Apache 2.0 | Hugging Face, 772 descargas |
| Qwen4-35B-A3B-Uncensored-Aggressive-MLX-6bit | 35B / 3B (id) | No disponible | MLX safetensors 6-bit, 47,086 GB | Apache 2.0 | Hugging Face (enlace en model card) |
| Qwen4-35B-A3B-Uncensored-Aggressive-MLX-4bit | 35B / 3B (id) | No disponible | MLX safetensors 4-bit, 35,255 GB | Apache 2.0 | Hugging Face (enlace en model card) |
| Qwen4-35B-A3B-Uncensored-Aggressive (BF16) | 35B / 3B (id) | No disponible | safetensors BF16 | Apache 2.0 | Hugging Face (enlace en model card) |
| Qwen/Qwen4-35B-A3B (base) | 35B / 3B (id) | 1.000.000 tokens nativos (model card base) | Hugging Face Transformers; compatible con vLLM, SGLang, TokenSpeed | Apache 2.0 | Hugging Face y Qwen Cloud (`qwen4-35b-a3b`) |

## Limitaciones y advertencias

- La abliteracion elimina el comportamiento de rechazo de forma agresiva (0/200 en HarmBench-200). Esto implica que el modelo no aplicara barreras de seguridad ante solicitudes daninas; el uso en produccion debe acompanarse de filtros y politicas externas.
- Perdida de calidad respecto al base: -2,10 pp en MMLU, -1,54 pp en ARC-Challenge, -0,78 pp en HellaSwag y -5,73 / -3,60 pp en IFEval. El deterioro en seguimiento de instrucciones es el mas pronunciado.
- La cuantizacion 8-bit penaliza la fidelidad de distribucion (KL medio 0,143210) aunque el top-1 en chat se mantiene en 87,71 %.
- El formato MLX es especifico de Apple Silicon: no es directamente utilizable en vLLM, SGLang ni TokenSpeed, aunque el modelo base si.
- Requiere mlx-lm con la PR #2140 (0.32.2 no lo soporta de serie) u oMLX >= 0.8.6rc1 para el drafter MTP.
- Los pesos 8-bit ocupan 60,259 GB: en equipos con RAM insuficiente hay que activar qwen4_ple_ssd_offload o usar las variantes 6/4-bit.
- Conjunto de idiomas no declarado en la model card; no se puede asegurar cobertura multilingue mas alla de lo que indique el modelo base.
- Contexto efectivo de esta cuantizacion no verificado: las evaluaciones se realizaron a contexto 512 y max_len 8192, muy por debajo de la ventana nativa de 1M del modelo base.
- Riesgo de alucinacion no cuantificado de forma especifica en la informacion proporcionada.
- El recuento de parametros (35B totales / 3B activos) proviene del identificador y no esta verificado en la model card; la propia ficha advierte de no inferir tamano de pesos ni VRAM a partir de el.
- Licencia Apache 2.0 con NOTICE y atribucion a Qwen/Qwen4-35B-A3B y al autor de la modificacion; revisar obligaciones de atribucion antes de uso comercial.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-Aggressive-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante BF16: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-Aggressive
- Variante 6-bit: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-Aggressive-MLX-6bit
- Variante 4-bit: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-Aggressive-MLX-4bit
- PR de mlx-lm que anade soporte: https://github.com/ml-explore/mlx-lm/pull/2140
- Benchmarks del autor: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-Aggressive-MLX-8bit/blob/main/BENCHMARKS.md
- Tabla de precision por tamano: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-Aggressive-MLX-8bit/blob/main/accuracy-by-size.csv
- Blog Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Servicio gestionado Qwen Cloud (modelo `qwen4-35b-a3b`): https://www.qwencloud.com/models/qwen4-35b-a3b
