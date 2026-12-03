# callensxavier/jepa-quantumlm-v1

## Resumen

JEPA-QuantumLM v1 es un adaptador de especialización de dominio construido sobre el modelo base Qwen2.5-Coder-7B-Instruct, desarrollado por el autor independiente callensxavier dentro del proyecto HiveMind. Su objetivo es especializar el modelo base en computación cuántica (Qiskit, Stim, QuTiP) sin degradar las capacidades generales de prosa del modelo original, un problema habitual en el fine-tuning de dominio conocido como olvido catastrófico. El modelo se publica bajo licencia AGPL-3.0.

La propuesta técnica central es un ajuste LoRA proyectado sobre el espacio nulo ortogonal de las direcciones de referencia del modelo base. Los pesos se actualizan como Delta W = B·A·P_0, donde P_0 = I − V_0ᵀ·V_0 es el proyector ortogonal al subespacio V_0 de direcciones de prosa. De este modo, las actualizaciones de dominio quedan algebraicamente confinadas a ker(V_0) y no alteran las direcciones que gobiernan el comportamiento general. El autor reporta una intrusión máxima de 2,03e-07 en esas direcciones y una deriva mínima en pruebas de prosa (WikiTest +0,00013, LAMBADA +0,00027).

El modelo se distribuye como adaptador (repo de 0,1 GB) más un artefacto GGUF y un informe técnico en LaTeX/PDF. El entrenamiento se realizó en una NVIDIA Tesla T4 local con un mínimo de 4.300 MiB de VRAM libre, e incluye verificación formal en Lean 4 de las propiedades del proyector. La relevancia actual reside en su enfoque de composición de especialistas sin interferencia mutua, aunque el rendimiento medido en la tarea de dominio no supera al del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-Coder-7B-Instruct) con adaptador LoRA proyectado en espacio nulo (Delta W = B·A·P_0) |
| Parametros totales | 7B (modelo base); tamano del adaptador no disponible en detalle |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base, no confirmada en la model card) |
| Tipos de cuantizacion | GGUF (artefacto de release incluido); otros tipos no disponibles |
| Idiomas soportados | no disponibles |
| Licencia | AGPL-3.0 |
| Formato de pesos | Adaptador LoRA proyectado + GGUF; safetensors no confirmado |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-Coder-7B-Instruct, un transformer decoder-only de 7.000 millones de parámetros, y le superpone un adaptador LoRA de rango bajo cuya actualización de pesos se proyecta sobre el espacio nulo ortogonal de un conjunto de direcciones de referencia V_0 extraídas del modelo base. La implementación se denomina ThinProjectedLoRALinear y garantiza que Delta W = B·A·P_0 satisface ||B·A·V_0ᵀ||_F < 1e-5, es decir, que las direcciones de prosa permanecen invariantes. El autor acompaña esta construcción con 24 teoremas verificados en Lean 4 (archivo lean4/JepaLeanMMLeCunSpec.lean, sin sorry), incluido un teorema de composición lineal de especialistas de dominio mediante HiveMind Swarm Federated Fusion.

El entrenamiento combina tres componentes: GradCache con tamaño de batch 16 y una pérdida de uniformidad hiperesférica (que el autor reporta con RankMe=81,4 y recall@5 de verbos y simetría del 84,4 %), un esquema de aprendizaje por refuerzo denominado P_0-Oracle-GRPO con recompensas verificadas por oráculos reales (Qiskit 2.6.2 con Operator.equiv < 1e-6, Stim 1.16.0 para corrección de errores cuánticos y QuTiP 5.3.1 para mapas CPTP y Hamiltonianos), y un objetivo JEPA basado en vistas simétricas. Los datos de entrenamiento provienen de los conjuntos Qiskit/qiskit_humaneval, Qiskit/qiskit_humaneval_hard, SocrateAI-Scientific-QuantumComputing y triangular-universal-optimality-lean. El número total de tokens de entrenamiento no está disponible en la información proporcionada.

## Capacidades

- Generación de código de computación cuántica: circuitos en Qiskit, simulaciones en QuTiP y código de corrección de errores en Stim.
- Razonamiento sobre verificación formal: el adaptador se entrenó con datos de optimalidad triangular en Lean 4 y el autor reporta archivos Lean presentes en pruebas sobre proyectos reales.
- Aprendizaje por refuerzo con verificación por oráculo: el esquema Oracle-GRPO usa ejecutores reales de Qiskit, Stim y QuTiP como recompensa, lo que condiciona la generación hacia código ejecutable y equivalente.
- Preservación de capacidades generales: el diseño de proyección en espacio nulo busca mantener intacta la generación de prosa y las capacidades del modelo base, con deriva medida mínima en WikiTest y LAMBADA.
- Composición de especialistas: soporta fusión federada de múltiples adaptadores de dominio mediante el mecanismo HiveMind Swarm (teorema T23), lo que permite combinar especialistas sin interferencia algebraica.
- Capacidades del modelo base heredadas (no verificadas en esta ficha): tool calling, generación de código general y razonamiento multi-paso de Qwen2.5-Coder-7B-Instruct.
- Capacidades multimodales, de audio o de visión: no disponibles.

## Casos de uso

- Generación de circuitos Qiskit verificables: el adaptador produce código de circuitos cuánticos que puede validarse automáticamente con Operator.equiv de Qiskit; es adecuado porque el entrenamiento con Oracle-GRPO recompensa exactamente la equivalencia de operadores.
- Asistencia en corrección de errores cuánticos: generación de circuitos y decodificadores en Stim para experimentos de QEC, aprovechando el entrenamiento con la versión 1.16.0 de Stim y los conjuntos de datos de Qiskit HumanEval.
- Simulación de sistemas cuánticos abiertos: generación de código QuTiP para mapas CPTP, evolución de Hamiltonianos y dinámica de sistemas abiertos, alineado con el oráculo QuTiP 5.3.1 usado en entrenamiento.
- Especialización incremental sin regresión: incorporar un experto de dominio a un modelo en producción sin degradar la calidad de prosa general, gracias a la garantía de proyección en espacio nulo y a la deriva medida de +0,00013 en WikiTest.
- Construcción de enjambres de especialistas: combinar este adaptador cuántico con otros adaptadores de dominio mediante HiveMind Swarm Federated Fusion para desplegar un único modelo multi-dominio, respaldado por el teorema de composición lineal T23.
- Investigación en olvido catastrófico: usar el adaptador y su informe técnico como referencia reproducible para estudiar técnicas de proyección ortogonal en fine-tuning, dado que el repo incluye paper, manifiesto con SHA-256 y recibos de verificación JSON.
- Entornos con hardware limitado: el autor documenta entrenamiento en una Tesla T4 con 4.300 MiB de VRAM libre y un embedder compatible con CPU sin VRAM, lo que permite reproducir el pipeline en estaciones de trabajo modestas.

## Benchmarks y rendimiento

| Metrica | Valor medido |
|---|---|
| Heldout Oracle Pass@8 | 25,0 % (base: 25,0 %) |
| Heldout SelfJEPA1 vs Rand1 | 25,0 % vs 6,2 % |
| RankMe / Verb R@5 / Sym R@5 | 81,4 / 84,4 % / 84,4 % |
| Deriva WikiTest / LAMBADA | +0,00013 / +0,00027 |
| Intrusion maxima en P_0 | 2,03e-07 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El dato más relevante es que el Pass@8 en el conjunto de evaluación retenido iguala al del modelo base (25,0 %), por lo que la especialización no mejora el rendimiento medido en esa tarea, aunque sí preserva las capacidades generales.

## Requisitos de hardware

- VRAM para inferencia: el adaptador se distribuye como LoRA y GGUF; el modelo base de 7B requiere aproximadamente 14-16 GB en FP16, 8-10 GB en cuantización de 8 bits y 4-5 GB en GGUF de 4 bits (estimaciones estándar para 7B, no publicadas por el autor).
- GPU recomendadas: NVIDIA Tesla T4 (documentada por el autor para entrenamiento con 4.300 MiB libres), A100, H100 o RTX 4090 para inferencia del modelo completo.
- Cabe en GPU de consumo: sí, un 7B en GGUF de 4 bits cabe en GPUs con 6-8 GB de VRAM (RTX 3060, RTX 4060, RTX 2060).
- Opciones de despliegue: llama.cpp y Ollama para el artefacto GGUF; vLLM o TGI para el modelo base con el adaptador LoRA; el autor menciona un embedder compatible con CPU sin VRAM en el puerto 8096.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| JEPA-QuantumLM v1 | 7B (base) | no disponible | Especialización cuántica con LoRA proyectado en espacio nulo | AGPL-3.0 | Hugging Face (adaptador + GGUF) |
| Qwen2.5-Coder-7B-Instruct | 7B | 32.768 tokens (dato del modelo base, no confirmado en esta ficha) | Modelo general de código | Apache 2.0 | Hugging Face, ampliamente adoptado |
| CodeLlama-7B-Instruct | 7B | 16.384 tokens | Modelo general de código | Llama 2 Community License | Hugging Face |
| DeepSeek-Coder-6.7B-Instruct | 6,7B | 16.384 tokens | Modelo general de código | DeepSeek License | Hugging Face |

La comparación directa es limitada: JEPA-QuantumLM v1 no es un modelo autónomo sino un adaptador de especialización, y sus benchmarks de dominio no superan al modelo base. Su ventaja diferencial es la garantía algebraica de no interferencia con las capacidades generales, algo que los fine-tunes convencionales no ofrecen. Los datos de contexto de los modelos comparados no están confirmados en la información proporcionada y deben verificarse en sus respectivas model cards.

## Limitaciones y advertencias

- Rendimiento de dominio sin mejora: el Pass@8 retenido es idéntico al del modelo base (25,0 %), por lo que el adaptador no demuestra superioridad en la tarea cuántica medida; el valor principal es la preservación de capacidades, no la mejora.
- Métricas autoinformadas: todos los resultados provienen de la model card del autor, sin revisión por pares ni replicación independiente; el repo tiene 0 descargas y 0 likes en el momento de la ficha.
- Licencia AGPL-3.0: impone obligaciones de copyleft fuerte; el uso comercial en servicios de red puede requerir liberar el código fuente derivado, lo que limita su adopción en productos propietarios. El modelo base Qwen2.5-Coder-7B-Instruct tiene licencia Apache 2.0, pero el adaptador se distribuye bajo AGPL-3.0.
- Idiomas no declarados: la model card no especifica idiomas soportados; se heredan del modelo base pero no están verificados.
- Riesgo de alucinación: no evaluado en la información disponible; la generación de código cuántico puede producir circuitos sintácticamente válidos pero semánticamente incorrectos si no se valida con un oráculo.
- Sesgos: no documentados por el autor.
- Dependencia de oráculos específicos: el entrenamiento y la verificación dependen de versiones concretas (Qiskit 2.6.2, Stim 1.16.0, QuTiP 5.3.1); cambios de versión pueden alterar el comportamiento esperado.
- Madurez: modelo recién publicado (creado el 2026-12-03), sin comunidad, sin pipeline declarado y con documentación limitada a la model card y el informe técnico.

## Enlaces

- Hugging Face: https://huggingface.co/callensxavier/jepa-quantumlm-v1
- Repositorio GitHub HiveMind: https://github.com/xaviercallens/HiveMind
- Dataset de benchmark: https://huggingface.co/datasets/callensxavier/jepa-quantumlm-benchmark-v1
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct
- Dataset Qiskit HumanEval: https://huggingface.co/datasets/Qiskit/qiskit_humaneval
- Dataset Qiskit HumanEval Hard: https://huggingface.co/datasets/Qiskit/qiskit_humaneval_hard
- Dataset SocrateAI Scientific Quantum Computing: https://huggingface.co/datasets/SocrateAI-Scientific-QuantumComputing
- Dataset triangular-universal-optimality-lean: https://huggingface.co/datasets/triangular-universal-optimality-lean
