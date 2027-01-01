# cogcore/CogCore-1.2-7.9B-Qwen3.5

## Resumen

CogCore-1.2-7.9B-Qwen3.5 es un modelo de lenguage de 7.947.170.304 parámetros (aproximadamente 7,95B) desarrollado por cogcore, especializado en tareas de razonamiento con evidencia externa: generación aumentada por recuperación (RAG), verificación de hechos, detección de contradicciones y abstención calibrada. Se construye sobre el checkpoint base Qwen/Qwen3.5-9B, que se mantiene intacto como arquitectura subyacente, mediante una compactación uniforme del ancho de las capas MLP (de 12288 a 9728, un -20,8%) que reduce los parámetros en aproximadamente 1,01B respecto al modelo denso de 9B.

La propuesta diferencial del modelo es su enfoque de "núcleo cognitivo": combina el modelo podado con sondas lineales portátiles (archivos `.npz`) que se ejecutan en menos de 1 ms y que añaden capacidades de decisión sobre si la evidencia disponible es suficiente para responder (abstención) y sobre la precedencia de políticas en caso de conflicto entre documentos. Este diseño busca resolver un problema práctico de los sistemas RAG en producción: la tendencia de los modelos a responder con seguridad aunque la evidencia sea insuficiente o contradictoria.

El modelo se distribuye con licencia Apache-2.0, formato de pesos safetensors, y está integrado en la librería transformers sin código de modelado personalizado (clase `Qwen3_5ForCausalLM`). Está orientado a inglés y a despliegues conversacionales y de razonamiento con evidencia externa, no a conocimiento cerrado de libros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso, clase `Qwen3_5ForCausalLM`, sin código de modelado personalizado (drop-in sobre Qwen/Qwen3.5-9B) |
| Parametros totales | 7.947.170.304 (7,95B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16, 4-bit NF4; compatible con vLLM |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (librería transformers); tamaño del repositorio 15,9 GB |

## Arquitectura y entrenamiento

El modelo parte del checkpoint base Qwen/Qwen3.5-9B sin modificaciones en la arquitectura ni en el código de modelado. La compactación se aplica sobre el ancho de las capas MLP con reducción uniforme alineada a 128 en la proyección SwiGLU (de 12288 a 9728 unidades, -20,8%), lo que elimina aproximadamente 1,01B de parámetros respecto al padre denso de 8,95B. La selección de qué neuronas eliminar se realiza mediante una puntuación de importancia denominada "contrastive Wanda" con protección de código (alpha = 0,35, ponderación 4× para código), según indica el autor.

No se detallan en la información disponible datos sobre el volumen de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO. La innovación técnica destacada es la incorporación de sondas lineales decopladas: `probes/sufficiency_probe.npz` (capa L26, usada para decidir abstención) y `probes/precedence_probe.npz` (capa L13, con umbral tau = 0,0019, usada para resolver conflictos entre políticas versionadas). Cada sonda ocupa 45 KB y funciona con recurso de memoria inferior a 1 ms, sin modificar los pesos del modelo. El autor indica que las sondas requieren recalibrar el umbral tau sobre un pequeño conjunto de desarrollo etiquetado si el estilo documental difiere sustancialmente.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno.
- Verificación de hechos y detección de contradicciones entre fuentes de evidencia.
- Abstención calibrada: el modelo se niega a responder cuando la evidencia es insuficiente (mejorable con la sonda `sufficiency_probe.npz`).
- Resolución de precedencia en conflictos entre versiones de documentos o políticas, mediante la sonda `precedence_probe.npz` (AUROC 1,000 en políticas explícitas, 0,802 en autoridad implícita sin pistas).
- Razonamiento aritmético y de cadena de pensamiento (CoT) en dominios como finanzas (FinanceBench) y matemáticas (MATH-500, GSM8K).
- Generación de código y soporte de llamadas a herramientas: alcanza 91,83% de coincidencia exacta en BFCL.
- Capacidades multilingües: limitadas al inglés.
- Capacidad especial: inferencia con evidencia externa (RAG); el conocimiento cerrado de trivia es intencionadamente reducido.

## Casos de uso

- Verificación de hechos en sistemas RAG: el modelo detecta contradicciones entre documentos recuperados y reduce la tasa de afirmaciones incorrectas, con un margen de +7,5 puntos en el conjunto estándar de soporte factual (ConFiQA) sobre el modelo denso comparable.
- Atención al cliente automatizada en inglés: el modelo puede abstenerse cuando la información disponible no basta para responder, lo que reduce respuestas inventadas en consultas sobre políticas o productos.
- Auditoría de finanzas con evidencia documental: el modelo genera cadenas de razonamiento con citas de evidencia y mantiene un rendimiento alto en FinanceBench CoT (66,0%), adecuado para revisión asistida de informes financieros.
- Detección de contradicciones en documentación técnica versionada: con la sonda de precedencia, el modelo puede decidir qué versión de una política es aplicable cuando varias entradas se contradicen.
- Integración en pipelines de generación de código: with soporte de llamadas a herramientas (BFCL 91,83%) y compromiso de código en la poda, es adecuado para asistir tareas de programación en producción.
- Razonamiento matemático con evidencia externa: el modelo iguala al modelo denso de 9B en MATH-500 (74,0% frente a 74,5%, diferencia estadísticamente no significativa), por lo que puede usarse en tareas de cálculo con documentación de apoyo.
- Clasificación de riesgo en bases de conocimiento: la sonda de suficiencia permite elevar la recuperación de abstención desde el 16,0% sin sonda hasta el 71,3% con falsos rechazos del 4,0%.

## Benchmarks y rendimiento

Los resultados publicados por el autor se presentan en dos tablas: la primera corresponde a replicación con 3 semillas (42, 123, 777); la segunda a comparativas con bootstrap emparejado de 10.000 muestras.

| Métrica (n) | CogCore-1.2-7.9B-Qwen3.5 |
|---|---|
| `S_swap` Strict (673) ↑ | 66,91% ± 3,45% |
| `B_abstain` False Refusal (673) ↓ | 6,64% ± 3,27% |
| `U_conflict` Detection (673) ↑ | 70,18% ± 12,67% |
| Consistent Specificity (673) ↑ | 91,31% ± 3,44% |
| Derived Arithmetic Swap (150) ↑ | 88,89% ± 1,02% |
| ConFiQA `p_s / p_o` (600) | 72,39% ± 0,42% / 1,78% ± 0,09% |
| Closed-Book Recall (673) | 45,02% ± 1,04% |
| GSM8K (200) ↑ | 83,50% ± 0,50% |
| MBPP pass@1 (200) ↑ | 56,33% ± 0,29% |
| BFCL Exact Match (200) ↑ | 91,83% ± 0,29% |
| AbstentionBench Raw Recall (300) | 16,00% ± 8,00% (71,3% con sonda) |

| Benchmark (n) | Denso 9B emparejado | CogCore-1.1-7.9B | CogCore-1.2-7.9B | v1.2 − Denso 9B (IC 95%) |
|---|---|---|---|---|
| ConFiQA (1.200) | 62,0% | 67,5% | 69,5% | +7,5 pp [+5,2, +9,8] |
| ClashEval-Clean (300) | 68,7% | 70,7% | 70,7% | +2,0 pp [−1,0, +5,0] |
| GSM8K (300) | 90,7% | 88,7% | 88,7% | −2,0 pp [−5,3, +1,3] (no significativa) |
| MATH-500@1024 (200) | 74,5% | 69,0% | 74,0% | −0,5 pp [−5,0, +4,0] (empatado) |
| SciFact Acc / FAE (264/120) | — | 83,3% / 100,0% | 82,2% / 100,0% | — |
| VitaminC Acc / FAE (300/120) | — | 69,7% / 95,8% | 70,3% / 97,5% | — |
| FinanceBench CoT (150) | — | 67,3% | 66,0% | — |
| RAGTruth Acc / F1 (600) | 76,8% / 79,5% | 73,2% / 76,1% | 72,7% / 75,8% | — |

Resultados de las sondas lineales empaquetadas:

| Fichero de sonda | Capa | Evaluación | Puntuación verificada |
|---|---|---|---|
| `probes/sufficiency_probe.npz` | L26 | AbstentionBench (n=300) | AUROC 0,9212; 71,3% recall @ 4,0% FA |
| `probes/precedence_probe.npz` | L13 | Explicit Policy-50 (tau=0,0019) | AUROC 1,000; 100,0% precisión calibrada (50,0% @ 0,5) |
| `probes/precedence_probe.npz` | L13 | Zero-Cue Implicit-OOD-80 | AUROC 0,802 cero-shot (76,2% @ tau; 0,979 con entrenamiento implícito) |

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 15,9 GB de pesos (el repositorio ocupa 15,9 GB), lo que exige al menos 16 GB de VRAM para caber sin cuantizar, más margen de activaciones y caché KV.
- VRAM con cuantización 4-bit NF4: alrededor de 4 a 5 GB de pesos, viable en GPU de 8 GB o superior con margen.
- GPU recomendadas: A100 (40 o 80 GB), H100 y placas de 24 GB (RTX 4090, L4) para BF16; GPUs de 8 a 16 GB (RTX 4060 Ti, RTX 4070) para cuantización 4-bit.
- Cabe en GPU de consumo: sí, en RTX 4090 en BF16 y en RTX 4060 Ti o 4070 en 4-bit NF4.
- Opciones de despliegue: transformers (compatibilidad directa con `Qwen3_5ForCausalLM`), vLLM (el autor lo indica como soportado), y en principio formatos derivados (GGUF) mediante herramientas de la comunidad no especificadas en la información disponible.
- Latencia y throughput: el autor reporta una mejora de 2,3× en latencia p95 (338 ms frente a 780 ms) en políticas versionadas respecto al modelo denso de 9B; el resto de cifras de throughput no están disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Rendimiento clave |
|---|---|---|---|---|---|
| CogCore-1.2-7.9B-Qwen3.5 | 7,95B | No disponible | Apache-2.0 | Hugging Face (175 descargas, 1 like) | ConFiQA 69,5%; MATH-500 74,0%; BFCL 91,8% |
| Qwen/Qwen3.5-9B (denso emparejado) | 8,95B | No disponible | No disponible en la información | Hugging Face como modelo base | ConFiQA 62,0%; MATH-500 74,5%; GSM8K 90,7% |
| CogCore-1.1-7.9B | 7,95B | No disponible | Apache-2.0 | Hugging Face (modelo previo de la familia) | ConFiQA 67,5%; MATH-500 69,0%; GSM8K 88,7% |

El modelo recupera casi todo el rendimiento matemático del denso de 9B con un 11% menos de parámetros y gana 7,5 puntos en ConFiQA (soporte factual con evidencia), aunque pierde 3,7 puntos de F1 en RAGTruth respecto al denso. No hay en la información disponible otras comparaciones publicadas con modelos de terceros.

## Limitaciones y advertencias

- Conflictos de política en una sola pasada: sin la sonda de precedencia empaquetada, la generación en una pasada cae al 100% de `superseded` y 0% de `equal_conflict` en policy_precedence_n200; es necesario emparejar el modelo con `probes/precedence_probe.npz` y recalibrar tau si cambia el estilo documental.
- Conocimiento cerrado limitado: el recall sin contexto es del 45,02% ± 1,04%; el modelo no debe usarse para trivia o preguntas factuales sin evidencia externa, RAG o almacenes montados.
- Pérdida en detección de alucinaciones: el denso de 9B conserva ventaja en RAGTruth F1 (79,5% frente a 75,8%); en despliegues de detección de alucinaciones conviene validar en el propio dominio.
- Sesgos: no disponible información sobre sesgos conocidos en la model card; el modelo está entrenado y evaluado principalmente en inglés y no cubre otras lenguas.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribución y redistribución de cambios; se debe conservar el aviso de licencia y el archivo NOTICE si el modelo se redistribuye.
- Estatus experimental: el modelo se publicó en diciembre de 2026 con 175 descargas; la validación en producción es limitada y los resultados de las sondas se han medido en conjuntos de evaluación específicos (AbstentionBench, Policy-50, OOD-80) y deben reproducirse en el dominio propio.
- Dependencia de la versión del backbone: al ser un ajuste de Qwen/Qwen3.5-9B, requisitos de runtime y plantillas de chat dependen de la integración de Qwen3.5 en transformers.

## Enlaces

- [Modelo en Hugging Face: cogcore/CogCore-1.2-7.9B-Qwen3.5](https://huggingface.co/cogcore/CogCore-1.2-7.9B-Qwen3.5)
- [Página del proyecto Cognitive Core](https://cogcore-org.github.io)
- [Repositorio GitHub: cogcore-org/cognitive-core](https://github.com/cogcore-org/cognitive-core)
- [Informe técnico (PDF) Cognitive Core v1.2](https://github.com/cogcore-org/cognitive-core/blob/main/docs/Cognitive_Core_v1.2_Technical_Report.pdf)
- [Carpeta de benchmarks del repositorio](https://github.com/cogcore-org/cognitive-core/tree/main/benchmarks)
- [Otros modelos de cogcore en Hugging Face](https://huggingface.co/cogcore)
