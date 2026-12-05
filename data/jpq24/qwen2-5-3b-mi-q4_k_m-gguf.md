# JPQ24/Qwen2.5-3B-MI-Q4_K_M-GGUF

## Resumen

Qwen2.5-3B-MI-Q4_K_M-GGUF es una cuantizacion selectiva del modelo Qwen/Qwen2.5-3B-Instruct, publicada por el usuario JPQ24 en Hugging Face. Se trata de un artefacto GGUF empaquetado en formato Q4_K_M para su uso con llama.cpp, en el que el autor aplica una metodologia propia de perfilado por informacion mutua (Shannon Mutual Information) a nivel de activaciones sobre tres dominios cognitivos: ciencia, sentido comun/taxonomia y despacho agentico de herramientas. La idea central es proteger las neuronas de alta MI en precision superior mientras el resto de pesos se comprime a 3 bits en PyTorch antes de exportar al contenedor GGUF.

El modelo base es un transformer decoder-only de 3.085.938.688 parametros (3B), desarrollado por Alibaba Qwen, con una ventana de contexto de 32.768 tokens y entrenamiento instructivo. Esta release concreta no modifica la arquitectura ni el entrenamiento: solo altera el esquema de cuantizacion para intentar preservar capacidades especificas (adherencia a formato, recall cientifico, plausibilidad de sentido comun) que en modelos pequenos suelen degradarse con compresion agresiva.

Su relevancia es doble. Por un lado, ofrece un GGUF de 1,93 GB, unos 170 MB mas pequeno que el Q4_K_M oficial de Qwen, lo que lo hace atractivo para despliegue en hardware modesto. Por otro, plantea una hipotesis metodologica verificable: que la cuantizacion guiada por MI permite mantener el rendimiento en dominios perfilados a costa de degradar los no perfilados, algo que el autor documenta con una caida de 12,53 puntos en WinoGrande frente a subidas o caidas minimas en los dominios protegidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 3.085.938.688 (3B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Qwen2.5-3B-Instruct soporta 32.768 tokens) |
| Tipos de cuantizacion | Q4_K_M (contenedor GGUF con mezcla Q4_K, Q6_K y F32) |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del Qwen2.5-3B-Instruct: un transformer decoder-only denso con atencion causal estandar, normalizacion RMSNorm, activacion SwiGLU, embeddings rotatorios (RoPE) y sesgos de atencion QKV. No se trata de un modelo MoE ni hibrido; todos los parametros estan activos en cada pasada. El entrenamiento original de Qwen2.5 incluyo preentrenamiento sobre un corpus multilingue de billones de tokens y un post-entrenamiento con SFT y optimizacion por preferencias (DPO), segun la documentacion publica de Qwen. Esta release no reentrena el modelo: parte de los pesos oficiales y aplica una transformacion de cuantizacion.

La innovacion tecnica de esta ficha es el esquema de cuantizacion selectiva. El autor registra informacion mutua de Shannon a nivel de activaciones en tres dominios condicionados por un system prompt de enrutamiento simbolico: Science Core (recall academico), Common Sense & Taxonomy (affordances fisicas y fronteras categoriales) y Agentic System Dispatch (despacho zero-shot de herramientas, adherencia a esquema JSON y seguimiento de restricciones negativas). Las neuronas de alta MI se agrupan y se mantienen en mayor precision, mientras el resto se comprime a 3 bits en PyTorch antes de empaquetar con Q4_K_M de llama.cpp, evitando que la cuantizacion por bloques sobrescriba la proteccion a nivel de neurona. El artefacto resultante contiene 216 tensores Q4_K (1.327,1 MB), 37 tensores Q6_K (595,9 MB) y 181 tensores F32 para normas y sesgos (1,0 MB), sumando 1.924,0 MB.

## Capacidades

- Generacion de texto conversacional multi-turno en el estilo instructivo del modelo base.
- Razonamiento cientifico de nivel academico en biologia, fisica y quimica, segun el perfilado del dominio Science Core.
- Razonamiento de sentido comun y taxonomia: distinciones culinarias, affordances fisicas y fronteras entre categorias.
- Despacho de herramientas (tool calling) zero-shot y adherencia a esquemas JSON, correspondiente al dominio Agentic System Dispatch.
- Seguimiento estricto de restricciones negativas y de formato, medido con IFEval.
- Capacidades multilingues heredadas del modelo base Qwen2.5, aunque no perfiladas ni documentadas en esta release.
- No incluye vision, audio ni modo de razonamiento explicito con etiquetas think.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con el estilo instructivo de Qwen2.5 y un coste de inferencia bajo gracias a sus 1,93 GB, adecuado para despliegue en CPU o GPU de gama baja.
- Enrutamiento de herramientas en agentes: el perfilado del dominio agentico busca preservar la adherencia a esquema JSON y el despacho zero-shot, lo que lo hace util como planificador ligero en pipelines de function calling.
- Asistencia educativa en ciencias: el dominio Science Core se diseno para mantener recall academico, por lo que puede emplearse en tutoria de biologia, fisica y quimica a nivel de secundaria y universidad.
- Generacion de respuestas con formato estricto: la preservacion de IFEval sugiere su uso en tareas donde se exige cumplir restricciones de longitud, formato o listas negativas (por ejemplo, generar fichas con campos obligatorios).
- Clasificacion y taxonomia de productos: el dominio Common Sense & Taxonomy protege las fronteras categoriales, util para etiquetado de catalogos y normalizacion de categorias.
- Prototipado en local: al caber en GPU de consumo y en CPU, sirve para iterar rapido en prototipos de agentes y chatbots antes de escalar a modelos mayores.
- Filtrado y validacion de salidas: su adherencia a restricciones negativas permite usarlo como verificador de formato en pipelines de CI/CD de contenido generado.

## Benchmarks y rendimiento

| Benchmark | Dominio objetivo | Shots | Metrica | Qwen2.5-3B-MI (3-bit + Q4_K_M) | Qwen2.5-3B-Instruct FP16 | Delta |
|---|---|---|---|---|---|---|
| MMLU High School Biology | Science Core | 5 | acc | 78,39% (±2,34%) | tinyMMLU global: 68,03% | no comparable directamente |
| MMLU College Biology | Science Core | 5 | acc | 68,06% (±3,90%) | tinyMMLU global: 68,03% | no comparable directamente |
| tinyArc (ARC-Challenge est.) | Science Core | 25 | acc_norm | 57,85% | 62,29% | -4,44 pp |
| tinyHellaswag (HellaSwag est.) | Common Sense | 10 | acc_norm | 70,68% | 73,18% | -2,50 pp |
| IFEval (N=100) | Constraints & Format | 0 | prompt_strict | 62,00% (±4,88%) | 60,07% | +1,93 pp |
| IFEval (N=100) | Constraints & Format | 0 | inst_strict | 71,17% | 69,42% | +1,75 pp |
| IFEval (N=100) | Constraints & Format | 0 | prompt_loose / inst_loose | 66,00% / 73,62% | no disponible | no disponible |
| tinyWinogrande (WinoGrande est.) | No perfilado (anafora) | 5 | acc_norm | 58,12% | 70,65% | -12,53 pp |

El autor senala que las cifras de FP16 provienen de tinyBenchmarks publicados y de la Open LLM Leaderboard (N=541), mientras que la evaluacion propia uso lm-evaluation-harness y tinyBenchmarks con llama-server. La comparacion entre MMLU Biology y tinyMMLU global no es directa porque miden subconjuntos distintos.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,5-3,5 GB con el GGUF Q4_K_M, incluyendo overhead de contexto y cache KV.
- GPU recomendadas: cualquier GPU con 6 GB o mas de VRAM (RTX 3060, RTX 4060, RTX 4070); tambien funciona en A100 o H100 para despliegues de mayor concurrencia.
- Cabe en GPU de consumo: si, en practicamente todas las GPU modernas con 6 GB o mas; tambien en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp (llama-server), Ollama, LM Studio, y servidores compatibles con la API de OpenAI mediante endpoints_compatible. vLLM y TGI no soportan GGUF de forma nativa en todas sus versiones.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| JPQ24/Qwen2.5-3B-MI-Q4_K_M-GGUF | 3B | no disponible (base: 32.768) | apache-2.0 | GGUF (1,93 GB) | Cuantizacion selectiva por MI; +1,93 pp en IFEval prompt_strict vs FP16; -12,53 pp en WinoGrande |
| Qwen/Qwen2.5-3B-Instruct-GGUF (Q4_K_M oficial) | 3B | 32.768 | apache-2.0 | GGUF (2,10 GB) | Cuantizacion uniforme; referencia de rendimiento FP16 publicada |
| Qwen/Qwen2.5-3B-Instruct | 3B | 32.768 | apache-2.0 | safetensors | Modelo base en FP16; referencia de todos los deltas |
| Meta Llama 3.2 3B Instruct | 3B | 128.000 | Llama 3.2 Community License | safetensors, GGUF | Alternativa de tamano similar con contexto mayor y licencia mas restrictiva |

## Limitaciones y advertencias

- La cuantizacion selectiva degrada deliberadamente las capacidades no perfiladas: la caida de 12,53 pp en WinoGrande evidencia perdida en resolucion de anaforas y correferencia.
- El propio autor advierte de deriva en capacidades no perfiladas, como traduccion al espanol en experimentos previos con modelos de 0,5B; no se han evaluado las capacidades multilingues de esta release.
- Los benchmarks se ejecutaron con subconjuntos reducidos (IFEval con N=100, tinyBenchmarks), con intervalos de error de hasta ±4,88 pp, por lo que las diferencias pequenas no son concluyentes.
- Riesgo de alucinacion inherente a un modelo de 3B, especialmente en dominios cientificos fuera del perfilado o en contextos largos.
- La metodologia de perfilado por MI es una propuesta del autor sin publicacion revisada por pares citada en la informacion disponible; conviene tratarla como experimental.
- Licencia apache-2.0 permite uso comercial, pero el modelo base Qwen2.5-3B-Instruct conserva sus propios terminos, que deben verificarse.
- No se documentan sesgos especificos, idiomas soportados ni limites de contexto en esta release; se heredan del modelo base sin evaluacion propia.
- El repositorio tiene 306 descargas y 0 likes en el momento de la consulta, lo que indica adopcion limitada y poca validacion externa.

## Enlaces

- Hugging Face: https://huggingface.co/JPQ24/Qwen2.5-3B-MI-Q4_K_M-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- GGUF oficial de Qwen2.5-3B-Instruct: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct-GGUF
- lm-evaluation-harness: https://github.com/EleutherAI/lm-evaluation-harness
- tinyBenchmarks: https://github.com/felipemaiapolo/tinyBenchmarks
- llama.cpp: https://github.com/ggml-org/llama.cpp
