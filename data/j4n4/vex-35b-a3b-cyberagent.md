# j4n4/Vex-35B-A3B-CyberAgent

## Resumen

Vex-35B-A3B-CyberAgent es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) con 35.107 millones de parámetros totales y aproximadamente 3.000 millones activos por token, desarrollado por el usuario j4n4 y publicado en Hugging Face. Se trata de un ajuste fino (fine-tune) orientado a ciberseguridad ofensiva y defensiva, auditoría de seguridad y tool calling autónomo, construido sobre la arquitectura `Qwen3_5MoeForConditionalGeneration` del modelo InternScience/Agents-A1, en su variante "abliterated" (sin mecanismos de rechazo) de j4n4/Huihui-Agents-A1-abliterated.

El modelo combina la base agéntica de Agents-A1 (con resultados declarados de GAIA 96.0 e IFEval 94.8) con un corpus curado de 105.426 conversaciones de ciberseguridad y tool calling (~71,80 millones de tokens de entrenamiento), tras filtrar 891 muestras de rechazo y 2.523 trayectorias de agente fallidas. La arquitectura MoE con 256 expertos enrutados y top-8 routing, junto con 40 capas híbridas de atención lineal GatedDeltaNet y atención completa, permite una inferencia sustancialmente más rápida que un modelo denso equivalente: el autor reporta 47,7–53,2 tok/s en un Apple M1 Max de 64 GB con cuantizaciones MLX.

Su relevancia actual reside en la combinación de contexto nativo largo (262K tokens), capacidades agénticas de horizonte largo y un sesgo explícito hacia dominios de seguridad (pentesting, análisis de CVE, auditoría de código, detección blue-team), lo que lo posiciona como una alternativa especializada para flujos de trabajo de seguridad automatizados que requieren tool calling fiable y razonamiento multi-paso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido (`Qwen3_5MoeForConditionalGeneration`): 256 expertos enrutados, top-8 routing, 40 capas híbridas GatedDeltaNet (atención lineal) + atención completa |
| Parametros totales | 35.107.181.936 (35,1B) |
| Parametros activos | ~3B por token (3B-A3B) |
| Longitud de contexto | 262.144 tokens (262K nativo) |
| Tipos de cuantizacion | BF16 (merged); MLX BF16 lossless; MLX OptiQ mixed 8/16-bit (9,08 bpw); MLX OptiQ mixed 6/8/16-bit (7,16 bpw) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (Transformers BF16 merged); MLX (bf16 y OptiQ) |

## Arquitectura y entrenamiento

El modelo parte de InternScience/Agents-A1, un transformer MoE con 256 expertos enrutados y top-8 routing, que alterna 40 capas híbridas de atención lineal GatedDeltaNet con capas de atención completa, y soporta 262K tokens de contexto nativo. Sobre esa base se aplicó un ajuste fino en LoRA BF16 completo (`load_in_4bit=False`, para evitar discrepancias de cuantización en las capas GatedDeltaNet y MoE dispersas), con r=16, lora_alpha=16, lora_dropout=0 y 931,1 millones de parámetros entrenables (2,58% del total), fusionados de vuelta a BF16 sin pérdida.

El entrenamiento usó 105.426 muestras de entrenamiento y 2.152 de validación (~71,80M tokens de entrenamiento), con `max_seq_len=8192`, empaquetado de secuencias en 8.772 filas y enmascaramiento de pérdida solo en respuestas (`train_on_responses_only`). El corpus proviene de tres fuentes: Vyber07/cyber-security (98.980 muestras, 62,40M tokens, con 885 rechazos filtrados), NousResearch/hermes-function-calling-v1 (8.260 muestras, 8,94M tokens, convertidas al formato XML `<tool_call>` nativo de Qwen) y cx-cmu/agent_trajectories (397 trayectorias aprobadas de swebench, terminalbench y mcpbench, con 2.523 ejecuciones fallidas eliminadas). Se realizó una época completa con LR coseno de 6e-5, warmup del 5%, `adamw_8bit`, en una NVIDIA RTX PRO 6000 Blackwell (96 GB VRAM) con Unsloth 2026.11.13, TRL 1.15.0 y Transformers 5.17.0. La pérdida de validación descendió de forma monótona en los 18 checkpoints, de 0,8223 a 0,6917, sin señales de sobreajuste.

## Capacidades

- Generación de texto y razonamiento multi-paso en dominios de ciberseguridad (ofensiva y defensiva).
- Tool calling nativo mediante el esquema XML `<tool_call><function=...><parameter=...>` de Qwen, con anclaje explícito en hermes-function-calling-v1.
- Comportamiento agéntico de horizonte largo: trayectorias de terminal, MCP y resolución de tareas tipo SWE-bench.
- Auditoría de seguridad y análisis de código: revisión de CVE, análisis de exploits, detección blue-team.
- Ejecución de tareas de pentesting asistido y razonamiento sobre hallazgos de seguridad.
- Capacidad multimodal de entrada (image-text-to-text según los tags del repositorio, heredada de la arquitectura base), aunque el ajuste se centra en texto.
- Modelo "abliterated"/uncensored: sin rechazos de seguridad preentrenados, orientado a contenido dual-use.
- Soporte de modo thinking desactivable (`enable_thinking=False` en el chat template).
- Multilingüe limitado: solo inglés declarado.

## Casos de uso

- Automatización de auditorías de seguridad: el modelo puede analizar repositorios y configuraciones, identificar CVE relevantes y proponer mitigaciones, apoyándose en su corpus de 62,40M tokens de Q&A de seguridad y su contexto de 262K tokens para procesar ficheros y trazas extensas.
- Pentesting asistido en laboratorio: generación de hipótesis de ataque, análisis de resultados de escaneos y redacción de informes, con tool calling nativo para invocar escáneres y orquestadores vía XML.
- Agentes autónomos de respuesta a incidentes: con trayectorias de terminal y MCP en el entrenamiento, puede encadenar comandos, interpretar salidas y decidir el siguiente paso en bucles de investigación de incidentes.
- Revisión de código en pipelines CI/CD: integración como paso de análisis estático asistido, invocando herramientas mediante function calling y reportando hallazgos con contexto de hasta 262K tokens.
- Detección blue-team y triaje de alertas: clasificación y enriquecimiento de eventos de seguridad, con razonamiento sobre logs largos gracias a la ventana extendida.
- Despliegue local en estaciones de trabajo Apple Silicon: las variantes MLX OptiQ (6-bit y 8-bit) permiten ejecutar el modelo en un M1 Max de 64 GB a 47–53 tok/s, útil para analistas que necesitan confidencialidad sin enviar datos a la nube.
- Investigación en seguridad ofensiva controlada: generación de PoC y análisis de exploits en entornos aislados, gracias a la ausencia de rechazos del ajuste abliterated.

## Benchmarks y rendimiento

El autor reporta mediciones locales en Apple M1 Max 64 GB con `mlx-lm 0.32.2`, `enable_thinking=False` y decodificación greedy (`temp=0.0`):

| Variante | Tamano en disco | BPW efectivo | Tiempo de carga | Velocidad de prompt | Velocidad de generacion | RAM pico | Auditoria de seguridad | `<tool_call>` nativo |
|---|---|---|---|---|---|---|---|---|
| OptiQ-8bit | 37,5 GB | 9,078 | 8,77 s | 271,94 tok/s | 47,65–49,40 tok/s | 39,49 GB | 6/6 (100%) | 7/8 (87,5%) |
| OptiQ-6bit | 29,6 GB | 7,16 | no disponible | no disponible | 52,4–53,2 tok/s | 31,2 GB | no disponible | no disponible |

Datos declarados de la base (Agents-A1): GAIA 96,0 e IFEval 94,8. No se han publicado en la información disponible resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) para este ajuste concreto.

## Requisitos de hardware

- VRAM estimada en BF16 (Transformers): ~65,42 GB de pesos, por lo que se recomienda GPU de 80–96 GB.
- GPU recomendadas: NVIDIA A100 80 GB, H100 80/96 GB, RTX PRO 6000 Blackwell 96 GB.
- Apple Silicon: MLX BF16 requiere 96 GB+ de RAM unificada; OptiQ-8bit funciona con 64 GB+ (39,5 GB de RAM pico); OptiQ-6bit con 48–64 GB (31,2 GB de RAM pico).
- No cabe en GPUs de consumo tipo RTX 4090 (24 GB) en BF16; requeriría cuantización agresiva no publicada por el autor.
- Opciones de despliegue: vLLM, SGLang (recomendados por el autor para el repo Transformers), `mlx-lm` para las variantes MLX, y Transformers estándar.
- Throughput medido: 47,7–53,2 tok/s en M1 Max 64 GB con MLX OptiQ; velocidad de prompt de 271,94 tok/s en la variante 8-bit.
- Latencia en GPU no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Vex-35B-A3B-CyberAgent | 35,1B | ~3B | 262K | Apache 2.0 | Especializado en ciberseguridad, abliterated, tool calling nativo |
| j4n4/Nyx-27B-CyberAgent | 27,4B (denso) | 27,4B | no disponible | no disponible | Hermano denso del mismo autor; el autor indica ~5× más lento en inferencia local |
| InternScience/Agents-A1 | no disponible | no disponible | 262K | no disponible | Base agéntica original (GAIA 96,0 / IFEval 94,8) |
| j4n4/Huihui-Agents-A1-abliterated | no disponible | no disponible | 262K | no disponible | Base abliterated sobre la que se ajusta Vex |

No se dispone en la información proporcionada de comparativas con modelos de ciberseguridad de otros autores ni de resultados de benchmarks cruzados.

## Limitaciones y advertencias

- Modelo "abliterated"/uncensored: no incorpora rechazos de seguridad, lo que supone un riesgo elevado de generar contenido dual-use (exploits, malware, instrucciones ofensivas) sin salvaguardas. Su uso debe restringirse a entornos controlados y con supervisión humana.
- Solo soporta inglés de forma declarada; el rendimiento en castellano u otros idiomas no está validado.
- Riesgo de alucinación en datos técnicos de seguridad (CVE, versiones, comandos), especialmente en dominios poco representados en el corpus.
- El ajuste se realizó con `max_seq_len=8192` durante el entrenamiento, aunque el contexto nativo es de 262K; el rendimiento en ventanas muy largas no está validado por el autor.
- Las métricas de tool calling (7/8) y auditoría (6/6) provienen de una muestra pequeña medida localmente por el autor, no de un benchmark estandarizado.
- Licencia Apache 2.0 permite uso comercial, pero el contenido generado en dominio de seguridad puede infringir normativas locales; la responsabilidad recae en el desplegador.
- El modelo hereda sesgos de sus datasets (Vyber07/cyber-security, hermes-function-calling-v1, cx-cmu/agent_trajectories) y de la base Agents-A1; no se han publicado evaluaciones de sesgo.
- El repositorio tiene pocas descargas (948) y likes (2), y fue creado en diciembre de 2026; la validación comunitaria es mínima.

## Enlaces

- Modelo principal: https://huggingface.co/j4n4/Vex-35B-A3B-CyberAgent
- Variante MLX BF16: https://huggingface.co/j4n4/Vex-35B-A3B-CyberAgent-MLX-bf16
- Variante MLX OptiQ-8bit: https://huggingface.co/j4n4/Vex-35B-A3B-CyberAgent-MLX-OptiQ-8bit
- Variante MLX OptiQ-6bit: https://huggingface.co/j4n4/Vex-35B-A3B-CyberAgent-MLX-OptiQ-6bit
- Modelo hermano denso: https://huggingface.co/j4n4/Nyx-27B-CyberAgent
- Base abliterated: https://huggingface.co/j4n4/Huihui-Agents-A1-abliterated
- Base original: https://huggingface.co/InternScience/Agents-A1
- Dataset de ciberseguridad: https://huggingface.co/datasets/Vyber07/cyber-security
- Dataset de trayectorias de agente: https://huggingface.co/datasets/cx-cmu/agent_trajectories
- Dataset de function calling: https://huggingface.co/datasets/NousResearch/hermes-function-calling-v1
