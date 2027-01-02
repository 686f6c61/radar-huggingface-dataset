# Firworks/Qwen4-35B-A3B-W8A16

## Resumen

Qwen4-35B-A3B-W8A16 es una cuantización de precisión mixta del modelo multimodal Qwen/Qwen4-35B-A3B, publicada por el usuario Firworks. Se trata de un transformer de tipo Mixture-of-Experts (MoE) con 32.664.070.803 parámetros en sus pesos completos, de los cuales 32,21B corresponden a expertos enrutados cuantizados y el resto se mantiene íntegro en BF16. El problema que resuelve es reducir la huella de memoria del modelo base (70,08 GB en BF16 para el tronco de texto) a 38,37 GB en GPU, una reducción del 45,3 %, sin degradar apreciablemente la calidad de generación.

La cuantización emplea el esquema W8A16 en formato nativo Humming para vLLM: los 40 niveles de expertos enrutados (10.240 expertos) se cuantizan a enteros simétricos de 8 bits con `group_size=128` y escalas BF16 por grupo, mientras que las activaciones permanecen en BF16. El tronco denso se deja sin tocar en BF16, incluyendo las 30 capas Gated DeltaNet, las 10 capas QSA con sus indexadores, los 40 expertos compartidos, las hyper-connections de 4 flujos, los routers, el tokenizer (`embed_tokens`/`lm_head`), el codificador visual de 27 capas y una capa MTP. También se conserva en BF16 con offload a CPU una tabla PLE/Engram de n-gramas de 40,96 GB.

El modelo es relevante ahora porque demuestra una cuantización de expertos MoE con calibración Hessiana por experto y por grupo que cabe en una sola GPU de 48 GB (o en 2×24 GB con TP2) en vLLM 0.36.0, con una velocidad medida de 1.064,8 tokens/s, un 1,37× más rápido que BF16 según los datos del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con backbone híbrido: 30 capas recurrente Gated DeltaNet (`linear_attn`), 10 capas QSA (`self_attn`) con indexadores y MoE de 256 expertos enrutados por nivel más 40 expertos compartidos, hyper-connections de 4 flujos, capa MTP y codificador visual ViT de 27 capas |
| Parametros totales | 32.664.070.803 (metadatos del Hub); 32,21B en expertos enrutados cuantizados y ~70,08 GB equivalentes en BF16 para el tronco de texto |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (los datos del autor evalúan un escenario denominado Long-Context 4K con 16.380 tokens) |
| Tipos de cuantizacion | W8A16 simétrico (`uint8`, `group_size=128`, `imatrix_mse`) en formato Humming para expertos enrutados; resto de componentes en BF16 intacto (tronco denso, routers, embeddings, lm_head, visión, MTP, tabla PLE) |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (21 shards, 42.346 tensores, 81,94 GB; formato de pesos Humming para expertos int8 interpretado por kernels de vLLM) |

## Arquitectura y entrenamiento

El modelo base combina 30 capas recurrentes Gated DeltaNet dentro del bloque `linear_attn` con 10 capas QSA (`self_attn`) provistas de indexadores, además de un sistema MoE con 40 niveles, 256 expertos enrutados y un experto compartido por nivel, un backbone de hyper-connections de 4 flujos, una capa de Multi-Token Prediction (MTP) y un codificador visual de 27 capas ViT. El vocabulario declarado en `embed_tokens`/`lm_head` es de 248.320 tokens. Como anexo, incorpora una tabla PLE/Engram de n-gramas por capa, de 40,96 GB, que opera con offload a CPU (`EngramConfig(cpu_offload=True)`).

La cuantización se generó sobre una NVIDIA RTX PRO 6000 Blackwell de 96 GB, con calibración sobre 262.144 tokens (128 × 2.048). De ellos, 90.112 tokens (34 %) proceden de trazas disjoint de razonamiento y código generadas por el propio Qwen4-35B-A3B en BF16, y 172.032 tokens (66 %) provienen de datos equilibrados de `inference-optimization/RazorCal` en siete dominios (código, matemáticas, ciencia STEM, STEM en chino, seguimiento de instrucciones, tool calling y conocimiento general). Cada capa calcula 256 Hessianas por experto y aplica contracción Empirical-Bayes hacia la covarianza de entrada para los expertos de baja frecuencia, además de un recorte `imatrix_mse` consciente de las escalas BF16 por grupo. Como resultado, el autor reporta una reducción de la divergencia KL frente a W8A8 FP8 RTN del 22,8 % en WikiText-2, del 25,9 % en Code+Math y del 15,4 % en Long-Context 4K, a igual huella de GPU. No se especifica si hubo fases adicionales de RLHF o DPO; los datos disponibles no lo indican.

## Capacidades

- Generación de texto y razonamiento multilingüe en inglés y chino.
- Comprensión de imagen y texto (pipeline `image-text-to-text`) mediante un codificador visual ViT de 27 capas.
- Generación de código y matemáticas: el autor reporta 16/16 (100 %) en un test de matemáticas Pass@1 en vLLM 0.36.0.
- MoE con activación condicional eficiente: los expertos enrutados se cuantizan y el backbone denso se mantiene en BF16.
- Optimización específica para vLLM con kernels `HummingIndexedExperts` / `HummingGroupedExperts` sobre Turing (`sm_75`), Ampere (`sm_80`/`sm_86`), Ada (`sm_89`), Hopper (`sm_90`) y Blackwell (`sm_100`/`sm_120`).
- Soporte de decodificación especulativa mediante capa MTP (cargada solo cuando se activa MTP).
- Soporte de offload a CPU de la tabla PLE/Engram de 40,96 GB, liberando memoria GPU.
- Datos de evaluación del autor con un ratio de token medio de 1,083× respecto a BF16, 0 truncamientos y 0 bucles en la prueba ejecutada.

## Casos de uso

- Atención al cliente automatizada: el modelo puede mantener conversaciones multiturno con contexto largo gracias al backbone híbrido Gated DeltaNet + QSA y a la tabla PLE/Engram de n-gramas, que le aporta memoria léxica de largo alcance sin consumir memoria GPU, en entornos de inglés y chino.
- Generación de código en producción: encaja en pipelines de CI/CD y asistentes de código en vLLM, porque el autor reporta 97,42 % de top-1 frente a BF16 y un ratio de tokens de 1,083×, lo que mantiene la calidad de generación con 1,83× menos memoria que BF16.
- Asistente multimodal en aplicaciones web: el codificador visual integrado le permite analizar capturas de pantalla, documentos o diagramas y responder en inglés o chino, con un coste adicional de 0,89 GB de VRAM en el codificador.
- On-premise en una sola GPU de 48 GB: su huella de 36,74 GiB cargada en vLLM (incluyendo visión) lo hace apto para proveedores de servicios que quieran desplegar un MoE de 32B con cuantización int8 en un solo acelerador tipo RTX 6000 Ada o L40S.
- Despliegue distribuido en 2×24 GB con TP2: permite levantar el modelo en clústeres de tarjetas de 24 GB (RTX 4090 o L4) cuando no se dispone de un acelerador de 48 GB o más.
- Evaluación de modelos cuantizados en investigación: la cadena de cuantización documentada (Hessianas por experto, Empirical-Bayes shrinkage, `imatrix_mse`) sirve como caso de estudio reproducible para estudiar el impacto del offload de tablas PLE/Engram y la degradación de la KL en modelos MoE híbridos.
- Servicios de razonamiento con decodificación especulativa: activar la capa MTP aporta un mecanismo de propuesta de tokens alineado con la arquitectura del modelo base, útil para reducir latencia en tareas de generación de secuencias largas (4K y superiores, según los puntos de evaluación del autor).

## Benchmarks y rendimiento

La información disponible incluye evaluaciones del autor sobre la cuantización frente al BF16 original. No hay resultados de benchmarks públicos estándar (MMLU, HumanEval, GSM8K) en la información proporcionada.

| Métrica (según el autor) | W8A16 (este modelo) | BF16 (base) | Top-1 vs. BF16 |
|---|---|---|---|
| Perplejidad WikiText-2 (16.376 tokens) | 6,0082 | 6,0138 | 93,72 % |
| Perplejidad Code+Math held-out (8.188 tokens) | 1,6266 | 1,6295 | 97,42 % |
| Perplejidad Long-Context 4K (16.380 tokens) | 3,3768 | 3,3878 | 96,41 % |
| KL WikiText-2 | 0,02652 (frente a 0,03433 para W8A8 FP8 RTN) | — | — |
| KL Code+Math | 0,01987 (frente a 0,02680 para W8A8 FP8 RTN) | — | — |
| KL Long-Context 4K | 0,03876 (frente a 0,04583 para W8A8 FP8 RTN) | — | — |
| Pass@1 matemáticas | 16/16 (100 %) | — | — |
| Ratio de tokens medio / mediano | 1,083× / 1,037× | — | — |
| Velocidad de decodificación | 1.064,8 tok/s (1,37× más rápido) | — | — |

Diseño de la cuantización frente a la alternativa: el autor compara `imatrix_mse` con GPTQ de 8 bits en Long-Context 4K, con KL 0,03876 frente a 0,04058 y top-1 de 96,41 % frente a 96,26 %, sin sobreajuste en expertos fríos.

## Requisitos de hardware

- VRAM estimada para inferencia: 36,74 GiB cargada en vLLM 0.36.0 con visión incluida (38,37 GB de pesos de texto en GPU, más 0,89 GB de visión). Es una reducción del 45,3 % frente a los 70,08 GB en BF16 del tronco de texto.
- GPU recomendadas: RTX PRO 6000 Blackwell (96 GB, usada para cuantizar), H100 (80 GB), A100 (80 GB) o cualquier GPU con 48 GB o más para el modelo completo con visión.
- Cabe en consumer GPU: sí, en configuraciones de 2×24 GB (p. ej., RTX 4090 o L4) con tensor parallelism TP2, o en una RTX 4090 de 24 GB si se renuncia a visión y se reduce aún más el modelo (no se aportan datos concretos para ese caso).
- Opciones de despliegue: vLLM >= 0.34.0 con kernels Humming (`HummingIndexedExperts` / `HummingGroupedExperts`); la verificación del autor se realizó en vLLM 0.36.0. Llama.cpp, Ollama y TGI no se mencionan en la información disponible.
- Latencia y throughput: 1.064,8 tok/s, 1,37× más rápido que BF16, en la prueba del autor. No se ofrecen datos adicionales de latencia por petición ni de throughput en batch.
- Requisito de memoria del sistema: la tabla PLE/Engram de n-gramas ocupa 40,96 GB en RAM de CPU (pinned) por el offload; debe dimensionarse la memoria del host en consecuencia. La capa MTP añade 1,72 GB en GPU solo si se activa la decodificación especulativa.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-W8A16 (este modelo) | 32,66B (32,21B en expertos enrutados int8), 38,37 GB en GPU | no disponible | Apache-2.0 | Hugging Face, vLLM >= 0.34.0 | Cuantización W8A16 con backbone BF16, offload de tabla PLE de 40,96 GB |
| Qwen/Qwen4-35B-A3B (base) | 35B nominales; 70,08 GB de tronco en BF16 | no disponible | Apache-2.0 | Hugging Face | Necesita 70,08 GB de VRAM en BF16; 1,37× más lento según el autor |
| W8A8 FP8 RTN (cuantización comparada por el autor) | mismo base | no disponible | Apache-2.0 | no disponible | Mayor KL en todos los dominios: +22,8 % WikiText-2, +25,9 % Code+Math, +15,4 % Long-Context 4K respecto a este W8A16 |
| GPTQ 8-bit (comparado por el autor) | mismo base | no disponible | no disponible | no disponible | KL 0,04058 en Long-Context 4K frente a 0,03876 de este modelo; top-1 96,26 % frente a 96,41 % |

No se proporcionan comparaciones con otros modelos de la misma categoría (p. ej., otros MoE de ~35B de terceros).

## Limitaciones y advertencias

- Sesgos: no se documentan sesgos específicos en la información disponible; el modelo base es de Qwen y la model card remite a la del original (`Qwen/Qwen4-35B-A3B`) para detalles de seguridad y uso.
- Riesgo de alucinación: no se aportan análisis específicos; como modelo de lenguaje generativo, mantiene el riesgo inherente del base, sin que la cuantización lo mitigue o empeore de forma documentada.
- Idiomas: solo se declaran inglés y chino; el rendimiento en castellano u otras lenguas no está verificado.
- Contexto: la longitud máxima de contexto no aparece en la información; los puntos de evaluación del autor solo llegan a 4K (16.380 tokens), por lo que el comportamiento en ventanas más largas no está validado.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero los términos concretos del modelo base deben consultarse en su model card.
- Caveats de producción: se exige vLLM >= 0.34.0 y kernels Humming; la tabla PLE/Engram de 40,96 GB debe permanecer en RAM de CPU pinned, lo que impone requisitos de memoria del host; la capa MTP, que ocupa 1,72 GB en GPU, solo se carga al activar la decodificación especulativa; el encargado del despliegue debe verificar que su versión de vLLM y su driver de GPU (Turing o posterior) soportan los kernels.
- La cuantización fue calibrada con datos de dominios específicos (código, matemáticas, STEM, tool calling, conversación), por lo que otros dominios podrían sufrir mayor degradación que la medida en los benchmarks del autor.
- El repositorio ocupa 81,94 GB en disco, muy superior a la huella en GPU, por la tabla PLE/Engram y los shards en BF16; hay que prever espacio de almacenamiento al descargar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Firworks/Qwen4-35B-A3B-W8A16
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Dataset de calibración citado (RazorCal): https://huggingface.co/datasets/inference-optimization/RazorCal (según la model card)
- No se han encontrado en la información disponible otros enlaces a papers, blogs, repositorios o demos.
