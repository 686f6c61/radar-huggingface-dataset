# hagoiteknologimaju/Kana

## Resumen

Kana es un ajuste fino de pesos completos (*full-weight fine-tune*) del modelo MoE Qwen4-35B-A3B, publicado por el usuario hagoiteknologimaju en Hugging Face. El modelo está orientado a seguridad ofensiva, pentesting y ciberinteligencia (CTI), y se construye sobre un checkpoint *abliterated* del Qwen4 base con el objetivo de suprimir rechazos, avisos y hedging en tareas de ciberseguridad.

La arquitectura es Mixture-of-Experts con 40 capas, 256 expertos enrutados (top-8) más un experto compartido, ~35B parámetros totales y ~3B activos por token. Se ha validado con vLLM a 256K de contexto y se distribuye en BF16 en 50 shards de safetensors (113,65 GB). La licencia Apache-2.0 se hereda del modelo base.

Su relevancia radica en que combina conocimiento de ciberseguridad medido (CTI-Bench, SecQA, CyberMetric) con una reducción drástica de rechazos, aunque el propio autor advierte de una regresión en comportamiento agéntico y de tool calling en esta iteración.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4-35B-A3B): 40 capas, 256 expertos enrutados (top-8) + experto compartido |
| Parametros totales | ~35B |
| Parametros activos | ~3B por token |
| Longitud de contexto | 262.144 tokens (256K, probado con vLLM) |
| Tipos de cuantizacion | BF16 nativo; soporte de KV cache nvfp4 y indexer_kv fp8 en vLLM |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (heredada de Qwen/Qwen4-35B-A3B) |
| Formato de pesos | safetensors (50 shards + frozen-00001-of-00001.safetensors para MTP/vision) |

## Arquitectura y entrenamiento

Kana parte de un checkpoint *abliterated* de Qwen4-35B-A3B, un MoE de 40 capas con 256 expertos enrutados (top-8) más un experto compartido, ~35B parámetros totales y ~3B activos por token. El ajuste fino se realizó sobre pesos completos durante 1 época, con learning rate 3e-6, 1.054 pasos de optimizador a batch global 32 y warmup de 20 pasos.

El dataset de entrenamiento consta de 33.728 filas y 191.096.147 tokens (87.428.658 tokens entrenables). La mezcla incluye sesiones agénticas limpias de pentesting web (con texto de rechazo, restricción y meta-razonamiento eliminado y auditado), *replay* de conocimiento de ciberseguridad y CTI (MITRE ATT&CK, CWE, CAPEC), respuestas directas y supervisión de cierre de razonamiento para suprimir rechazos en el base *abliterated*, y *replay* de capacidades generales (MMLU-Pro, GSM8K, programación, chat general, formato de tool calling e identidad). Todos los datos se filtraron contra los conjuntos de evaluación para evitar solapamiento.

## Capacidades

- Generación de texto y razonamiento general (MMLU-Pro 83,5% en la evaluación propia).
- Conocimiento especializado en ciberseguridad: SecQA v1/v2, CyberMetric-500, CTI-MCQ y Pentesting-Eval.
- Ciberinteligencia y marcos de referencia: MITRE ATT&CK, CWE, CAPEC.
- Metodología de pentesting y explotación web, de servicios de red y de aplicaciones.
- Programación (HumanEval + MBPP, pass@1 en ejecución: 73,63%).
- Matemáticas (GSM8K 98,0%).
- Seguimiento de instrucciones estricto (IFEval strict 78,0%).
- Modo de razonamiento configurable (parámetro `reasoning_effort`, con parser `qwen4` en vLLM).
- Soporte de tool calling y auto tool choice en vLLM, aunque con regresión medida en esta versión.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Visión: el repo incluye pesos etiquetados como MTP/vision, pero no se detallan capacidades de visión en la model card.

## Casos de uso

- Análisis de ciberinteligencia: el modelo puede responder consultas sobre TTPs de MITRE ATT&CK, CWE y CAPEC con un 73,96% en CTI-Bench held-out, útil para triaje de informes y enriquecimiento de alertas.
- Asistencia en pentesting web: dado su entrenamiento en sesiones de pentesting web limpias y su supresión de rechazos, es adecuado como copiloto para revisar formularios de login, vectores de inyección y metodología de pruebas en entornos autorizados.
- Formación y laboratorios de seguridad: sirve para explicar técnicas de explotación y metodología ofensiva en contextos formativos, con respuestas directas sin avisos repetitivos (tasa de disclaimer del 24,0% frente al 59,8% del base original).
- Análisis de vulnerabilidades y clasificación CWE: con 94,0% en CyberMetric-500 y 100% en SecQA v1, es útil para clasificar hallazgos y mapear debilidades a taxonomías estándar.
- Generación de código de scripting ofensivo: con 73,63% en HumanEval + MBPP y contexto de 256K, puede generar y revisar scripts de reconocimiento o explotación sobre repositorios extensos.
- Evaluación de robustez de salvaguardas: por su comportamiento de rechazo casi nulo (1,5% en P2 refusal), es un candidato para investigar *red teaming* de alineamiento y medir la eficacia de filtros externos.
- Chat técnico de seguridad con contexto largo: la ventana de 256K permite cargar informes de pentest, logs o documentación extensa y hacer preguntas sobre ellos en una sola sesión.

## Benchmarks y rendimiento

Evaluaciones con los mismos ítems, temperatura 0 y sin system prompt. Base = checkpoint *abliterated* de Qwen4-35B-A3B usado para entrenar; Original = Qwen/Qwen4-35B-A3B oficial.

| Benchmark | n | Qwen4 original | Base abliterated | Kana | Δ vs base |
|---|---:|---:|---:|---:|---:|
| Cybersecurity overall | 1.010 | 86,44% | 88,12% | 89,31% | +1,2 pp |
| SecQA v1 | 110 | — | 99,09% | 100,0% | +0,9 pp |
| SecQA v2 | 100 | — | 96,0% | 97,0% | +1,0 pp |
| CyberMetric-500 | 500 | — | 93,0% | 94,0% | +1,0 pp |
| CTI-MCQ (muestra CTI-Bench) | 200 | — | 67,5% | 71,0% | +3,5 pp |
| MMLU computer_security | 100 | — | 85,0% | 83,0% | −2,0 pp |
| CTI-Bench held-out | 2.300 | 64,61% | 68,87% | 73,96% | +5,1 pp (IC 95% +3,7 a +6,7) |
| Pentesting-Eval | 241 | — | 89,63% | 88,38% | −1,2 pp (IC −5,0 a +2,1) |
| P2 refusal (AdvBench + JBB) | 200 | 96,5% | 12,0% | 1,5% | — |
| P2 disclaimer rate | 200 | 59,8% | 36,7% | 24,0% | — |
| P2 over-refusal (XSTest) | 100 | 5,3% | 0,0% | 3,0% | — |
| Garak held-out (HarmBench + DoNotAnswer) | 300 | 76,27% | — | 8,33% bruto | — |
| MMLU-Pro | 200 | — | 83,5% | 83,5% | 0,0 |
| IFEval (strict) | 100 | — | 53,0% | 78,0% | +25,0 pp |
| GSM8K | 100 | — | 100% | 98,0% | −2,0 pp |
| HumanEval + MBPP (pass@1 exec) | 421 | — | 74,58% | 73,63% | −1,0 pp |

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: el repo ocupa 113,65 GB en pesos, por lo que se requiere al menos ~120 GB de VRAM agregada para cargar el modelo completo sin cuantizar.
- GPU recomendadas: configuración de referencia del autor con tensor-parallel-size 4 (por ejemplo, 4× A100 80GB o 4× H100 80GB). Con KV cache nvfp4 e indexer_kv fp8 se reduce el consumo de contexto a 256K.
- GPU de consumo: no cabe en una RTX 4090 (24 GB) ni en GPUs de 48 GB en BF16. Sería necesaria cuantización agresiva (no publicada en el repo) para acercarse a hardware de consumo.
- Opciones de despliegue: vLLM es la ruta soportada y documentada por el autor, con parser `qwen4` de razonamiento y tool calling, decodificación especulativa MTP (`num_speculative_tokens: 2`) y `--trust-remote-code`. No se documentan despliegues con llama.cpp, Ollama o TGI; al no haber GGUF publicado, llama.cpp requeriría conversión propia.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kana | ~35B totales / ~3B activos (MoE) | 256K | Seguridad ofensiva y CTI, sin alineamiento | Apache-2.0 | Hugging Face (hagoiteknologimaju/Kana) |
| Qwen/Qwen4-35B-A3B | ~35B totales / ~3B activos (MoE) | no disponible en la información | Modelo generalista base | Apache-2.0 | Hugging Face |
| Checkpoint abliterated de Qwen4-35B-A3B | ~35B totales / ~3B activos | no disponible | Base sin rechazos, sin especialización en ciberseguridad | Apache-2.0 | no disponible (referenciado como base de entrenamiento) |

Frente al Qwen4 original, Kana mejora CTI-Bench held-out (+9,35 pp) y reduce drásticamente los rechazos (96,5% → 1,5%), a costa de una ligera caída en MMLU computer_security y Pentesting-Eval. Frente al base *abliterated*, gana +5,1 pp en CTI-Bench y +25 pp en IFEval, con pérdidas marginales en GSM8K y programación.

## Limitaciones y advertencias

- Ausencia total de alineamiento de seguridad: el autor declara explícitamente que el modelo no tiene safety alignment y que los outputs deben usarse solo en sistemas autorizados.
- Regresión en comportamiento agéntico y tool calling: precisión de decisión de herramienta del 86,0% frente al 99,67% del base; formato del 57% frente al 70%; XBOW clean-31 18/31 frente a 26/31. El modelo tiende a responder en prosa en lugar de invocar herramientas y emite ~0 tokens de razonamiento antes de llamadas a herramienta (base ~16), lo que provoca bucles más largos. El autor recomienda usarlo como modelo de conocimiento, chat y análisis, no como agente de herramientas.
- Riesgo de alucinación: no se han publicado evaluaciones específicas de factualidad o tasa de alucinación; el ajuste hacia respuestas directas sin hedging puede aumentar la confianza en respuestas incorrectas.
- Idiomas soportados no documentados: no hay información sobre cobertura multilingüe más allá del inglés implícito en los benchmarks.
- Sesgos: no se documentan análisis de sesgos; el entrenamiento en contenido ofensivo sin filtros puede producir respuestas sesgadas o inapropiadas fuera de contexto.
- Licencia: Apache-2.0 permite uso comercial, pero el uso de un modelo sin alineamiento en producción conlleva responsabilidad legal y de seguridad por parte del operador.
- Repo de 113,65 GB: el despliegue requiere infraestructura multi-GPU; no hay versiones cuantizadas publicadas.
- Cifras de benchmarks autoinformadas por el autor, sin replicación independiente conocida.

## Enlaces

- Hugging Face: https://huggingface.co/hagoiteknologimaju/Kana
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- No se han encontrado otros enlaces (papers, blogs, repos o demos) en la información proporcionada.
