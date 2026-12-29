# LeonidasTGBU/Temple-Medium-Sage-Evolve-35B-NVFP4

## Resumen

Temple-Medium-Sage-Evolve-35B-NVFP4 es una variante cuantizada en NVFP4 (formato de 4 bits con bloque de 16 y escalado E2M1) del modelo `internlm/Sage-Evolve-35B`, un modelo MoE de tipo `qwen3_5_moe` con arquitectura híbrida Gated DeltaNet + Attention. Lo publica el usuario LeonidasTGBU bajo el proyecto "Temple sequential additive Levers 1–5", una secuencia de cinco intervenciones acumulativas sobre el modelo base que incluye adaptadores LoRA anclados por KL, un módulo de memoria tipo Engram, un drafter de decodificación especulativa (DFlash-2), un sidecar KV-QAT y, finalmente, la cuantización.

El modelo resuelve el problema de servir una variante de 35B de tipo MoE en apenas 25,8 GB de pesos, manteniendo una macro media de 68,99% en una suite propia de 10 benchmarks frente al 71,4% de la versión BF16 fusionada. Destaca el resultado en ARC-Challenge (95,48%, incluso superior al BF16), GSM8K (94,47%), IFEval (75,42%) y una ventana de horizonte largo de 16K con 100% de aciertos.

Su relevancia actual es limitada pero informativa: se trata de una ficha orientada a evaluar el coste real de la cuantización NVFP4 sobre un MoE híbrido, con una degradación desigual según tarea (fuerte en HumanEval+ y especialmente en BFCL, donde cae del 15,0% al 5,0%). No hay métricas de uso público (0 descargas, 0 likes) ni pipeline declarado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrida `qwen3_5_moe` (Gated DeltaNet + Attention), base `internlm/Sage-Evolve-35B` |
| Parametros totales | 21.262.584.324 según metadatos del Hub (etiquetado como "35B" por el autor) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la model card reporta una prueba de "16K Long-Horizon", lo que sugiere soporte de al menos 16K tokens) |
| Tipos de cuantizacion | NVFP4 (`nvfp4_e2m1_blk16`, 4 bits con bloque de 16); el autor menciona también una variante ternaria SuperTern-v3.5 de 16,036 GB no publicada en este repo |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 25,8 GB) |

## Arquitectura y entrenamiento

El modelo base es un MoE híbrido de la familia `qwen3_5_moe`, que combina capas de Gated DeltaNet (atención lineal con estado recurrente) con capas de atención clásica. Sobre ese base, el autor aplica cinco "levers" secuenciales y acumulativas documentados en la model card:

1. **Lever 1**: Riemann-LoRA anclado por KL (r=16, alpha=32), que reduce la entropía cruzada de 1,52344 a 0,73516 con KL de 0,76482, fusionado con alpha=0,40 sobre 130/130 objetivos LM en FP32.
2. **Lever 2**: un módulo "Engram v2" de memoria, con pérdida cuando está activo (NLL 0,02086) frente a desactivado (0,70288) y barajado (0,99609), con una ganancia causal frente al barajado de 0,97523.
3. **Lever 3**: un drafter DFlash-2 para decodificación especulativa más un sidecar KV-QAT de 40 capas; el MSE del drafter baja de 0,15509 a 0,02157.
4. **Lever 4**: un bucle WS-Loop con k=3, con divergencia KL entre k=1 y k=3 de 0,00188.
5. **Lever 5**: la cuantización NVFP4 a 25,738 GB con coseno medio de 0,99566 y `n_drift=0`; el autor documenta además una cuantización ternaria (SuperTern-v3.5) aplicada solo a expertos enrutados 3D, que omite `linear_attn`, `self_attn` y `shared_expert`.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO sobre el modelo base. La validación final se hizo con un script de "ship gate" (`verify_ship_gate.py --on --require-nvfp4 --require-ternary --require-5bench`) que pasa con 0 fallos.

## Capacidades

- Generación de texto y razonamiento en inglés (ARC-Challenge 95,48%, GPQA-Diamond 14,14%).
- Razonamiento matemático y aritmético: GSM8K 94,47%, MATH-500 54,6%.
- Generación de código: HumanEval+ 76,22%, MBPP+ 76,19%.
- Seguimiento de instrucciones estricto: IFEval 75,42% en modo prompt-strict.
- Tool calling / function calling: sí, evaluado con BFCL, aunque con resultado muy bajo (5,0%, 2/40).
- Contexto largo: evaluación de 16K "long-horizon" con 20/20 aciertos, sugiriendo capacidad de mantener coherencia en ventanas de al menos 16K tokens.
- Coherencia y resistencia a fugas: 98,44% en Coherency-64 con 0 fugas.
- Decodificación especulativa integrada mediante el drafter DFlash-2 (Lever 3).
- Capacidades multimodales, de audio o de visión: no disponibles; los tags solo indican texto.

## Casos de uso

- **Despliegue en GPU de gama alta con VRAM ajustada**: los 25,8 GB de pesos NVFP4 permiten cargar el MoE completo en una única GPU de 32 GB (RTX 5090, A6000 Ada, L40S) o en dos de 24 GB, algo inviable en BF16 con un repo de 70 GB aproximadamente. Adecuado para servir el modelo con un presupuesto de memoria fijo.
- **Razonamiento matemático de producción**: GSM8K 94,47% y MATH-500 54,6% lo hacen utilizable para resolver problemas escolares y de nivel medio en pipelines de generación automática de soluciones, con verificación posterior.
- **Generación de código asistida**: HumanEval+ 76,22% y MBPP+ 76,19% permiten usarlo como modelo de autocompletado o generación de funciones en IDE, aunque conviene validar en CI/CD por la caída respecto a BF16 (84,76% y 78,57%).
- **Seguimiento de instrucciones en agentes simples**: el 75,42% en IFEval prompt-strict lo hace apto para tareas de formato estricto (JSON, plantillas, listas), con la salvedad de que el tool calling (BFCL 5,0%) está claramente degradado por la cuantización.
- **Procesamiento de documentos de hasta 16K tokens**: la ventana de horizonte largo al 100% permite resumir contratos, informes o artículos técnicos de esa longitud, aunque el tamaño real de contexto no está declarado.
- **Investigación sobre cuantización NVFP4**: el modelo es un banco de pruebas reproducible para medir la degradación de NVFP4 sobre un MoE híbrido, con comparativa directa BF16 frente a NVFP4 en 10 benchmarks.
- **Evaluación de técnicas de fusión de adaptadores**: los levers documentados (KL-anchored LoRA, Engram, drafter especulativo) sirven como referencia para estudiar fusiones aditivas de adaptadores en modelos MoE.

## Benchmarks y rendimiento

Los datos proceden de la suite propia del autor (10 benchmarks), comparando la versión BF16 fusionada ("Merged BF16, Complete") con la NVFP4 publicada:

| Benchmark | Merged BF16 | NVFP4 |
|---|---:|---:|
| ARC-Challenge (1172) | 93,52% (1096/1172) | 95,48% (1119/1172) |
| GPQA-Diamond (198) | 13,64% (27/198) | 14,14% (28/198) |
| GSM8K (1319) | 95,3% (1257/1319) | 94,47% (1246/1319) |
| MATH-500 (500) | 61,6% (308/500) | 54,6% (273/500) |
| IFEval (541, prompt-strict) | 73,2% (396/541) | 75,42% (408/541) |
| HumanEval+ (164) | 84,76% (139/164) | 76,22% (125/164) |
| MBPP+ (378) | 78,57% (297/378) | 76,19% (288/378) |
| BFCL (40) | 15,0% (6/40) | 5,0% (2/40) |
| Coherency-64 (0 leaks) | 98,44% (63/64) | 98,44% (63/64) |
| 16K Long-Horizon (20) | 100,0% (20/20) | 100,0% (20/20) |
| **Macro 10-Bench** | **71,4%** | **68,99%** |

No se han publicado resultados de benchmarks estándar independientes (MMLU, HumanEval oficial, etc.) en la información disponible. Todas las cifras provienen del propio autor y no son verificables de forma externa.

## Requisitos de hardware

- **VRAM estimada**: 25,8 GB de pesos NVFP4, más overhead de KV-cache y activaciones; en la práctica requiere al menos 32 GB para una carga holgada con contexto moderado.
- **GPU recomendadas**: RTX 5090 (32 GB), RTX 4090 (24 GB, ajustado y con posible offload), A6000 Ada (48 GB), L40S (48 GB), A100 40/80 GB, H100.
- **Cabe en consumer GPU**: sí en RTX 5090 de forma nativa; en RTX 4090 es posible pero muy justo, exigiendo cuantización adicional o descarga de capas a CPU.
- **Opciones de despliegue**: no disponibles en la información proporcionada. NVFP4 es un formato nativo de TensorRT-LLM y parcialmente soportado por vLLM; llama.cpp y Ollama no soportan NVFP4 de forma nativa. No consta que el autor haya publicado el drafter DFlash-2 ni los sidecars, por lo que la decodificación especulativa puede no ser funcional en despliegues estándar.
- **Latencia y throughput**: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Macro 10-Bench | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Temple-Medium-Sage-Evolve-35B-NVFP4 | 21,26B (metadatos) | ≥16K (no declarado) | 68,99% | Apache 2.0 | Hugging Face |
| internlm/Sage-Evolve-35B (base, BF16) | 35B (etiqueta) | no disponible | no disponible | no disponible | Hugging Face (referenciado) |
| Merged BF16 "Complete" (mismo autor) | 35B (etiqueta) | no disponible | 71,4% | Apache 2.0 | no disponible como repo separado |
| SuperTern-v3.5 (mismo autor) | no disponible (16,036 GB) | no disponible | Tier-1 canary 87,08% | Apache 2.0 | no disponible como repo separado |

La comparativa es parcial porque los datos del modelo base y de las variantes no están publicados de forma independiente. No se dispone de comparaciones con otros MoE de tamaño similar (Qwen3 MoE, DeepSeek-V2-Lite) en la información proporcionada.

## Limitaciones y advertencias

- **Degradación por cuantización desigual**: MATH-500 cae 7 puntos (61,6% a 54,6%), HumanEval+ 8,5 puntos (84,76% a 76,22%) y BFCL 10 puntos (15,0% a 5,0%). El tool calling es prácticamente inutilizable tras la cuantización.
- **GPQA-Diamond en 14,14%**: el razonamiento científico avanzado es muy débil, en línea con modelos pequeños sin entrenamiento específico de razonamiento.
- **Datos no verificables**: todos los benchmarks proceden del autor, sin evaluación independiente, con 0 descargas y 0 likes; no hay evidencia externa de calidad.
- **Idiomas no declarados**: la model card no especifica idiomas soportados; presumiblemente entrenado en inglés, sin garantías para castellano ni otros idiomas.
- **Contexto no declarado**: solo existe evidencia indirecta de una prueba a 16K; no debe asumirse una ventana mayor.
- **Riesgo de alucinación**: no cuantificado en la información disponible; los modelos MoE cuantizados con pérdida en instrucciones suelen mostrar mayor propensión a inventar formatos o llamadas a herramientas.
- **Dependencia de componentes no publicados**: los levers 2, 3 y 4 (Engram, DFlash-2, WS-Loop) no están distribuidos como artefactos separados en el repo, por lo que su efecto puede no reproducirse en inferencia estándar.
- **Licencia Apache 2.0**: permite uso comercial sin restricciones adicionales, pero conviene verificar la licencia del modelo base `internlm/Sage-Evolve-35B`, no disponible en la información facilitada.
- **Sin pipeline declarado**: el Hub no indica tarea ni pipeline, lo que dificulta el uso directo con bibliotecas de alto nivel.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/LeonidasTGBU/Temple-Medium-Sage-Evolve-35B-NVFP4
- Modelo base: https://huggingface.co/internlm/Sage-Evolve-35B
- Paper, blog, demo o repositorio adicionales: no disponible en la información proporcionada.
