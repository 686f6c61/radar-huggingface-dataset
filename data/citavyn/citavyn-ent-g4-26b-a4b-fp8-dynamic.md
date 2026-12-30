# citavyn/Citavyn-Ent-G4-26B-A4B-FP8-dynamic

## Resumen
Citavyn-Ent-G4-26B-A4B-FP8-dynamic es un checkpoint derivado del modelo base google/gemma-4-26B-A4B-it, adaptado por el usuario citavyn con finalidad de gobernanza empresarial y RAG (recuperación aumentada generación). Se trata de un modelo multimodal de arquitectura MoE (Mixture of Experts) con 25.805.936.206 parámetros totales, cifra que coincide con la nomenclatura "26B" del modelo base. La versión distribuida está cuantizada dinámicamente a FP8 con predicción de tensores comprimidos, lo que reduce el tamaño del repositorio a 27,2 GB.

El modelo incorpora dos adaptadores LoRA entrenados sobre el conjunto de datos Citavyn Pilot v1, mientras que se mantuvieron congelados los 128 expertos dispersos enrutados, los routers MoE y las torres de visión y audio. La propuesta de valor principal es un modelo afinado específicamente para tareas de razonamiento sobre documentos, consultas SQL y cumplimiento normativo, con métricas declaradas de resistencia a inyección indirecta, control de citas y cero fugas de PII en los conjuntos de evaluación del autor.

La relevancia actual se debe a que permite validar un checkpoint de código abierto (apache-2.0) en un entorno de producción con vLLM en formato FP8_DYNAMIC, con etapas de gate claramente definidas: cuatro de seis gates aprobados, uno en espera y otro diferido. No obstante, el propio autor advierte que el release corresponde a una fase piloto (Pilot v1) y que `all_gates_passed` es falso.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con mezcla de expertos (MoE): 128 expertos dispersos enrutados, torre de visión, torre de audio, routers MoE congelados |
| Parámetros totales | 25.805.936.206 |
| Parámetros activos | No disponible (modelo MoE con 128 expertos dispersos; el sufijo A4B del nombre sugiere aproximadamente 4B activos, pero no se explicita en la model card) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | FP8 dinámica (FP8_DYNAMIC) con compressed-tensors |
| Idiomas soportados | English (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors) |

## Arquitectura y entrenamiento
El modelo parte de google/gemma-4-26B-A4B-it, un transformer multimodal con mezcla de expertos que incluye 128 expertos dispersos enrutados, routers MoE, torre de visión y torre de audio. La adaptación se ha realizado mediante LoRA sobre un conjunto de datos denominado Citavyn Pilot v1 (`train_pilot_v1.jsonl`, SHA-256 `6261e7262d31...`). Durante este proceso se congelaron todos los componentes del modelo base excepto los adaptadores LoRA, de modo que los expertos, routers y torres multimodales no recibieron actualizaciones de gradiente (0 actualizaciones).

La cuantización aplicada es FP8 dinámica con `compressed-tensors`, orientada a producir un checkpoint de producción compatible con vLLM. No se ha publicado información sobre el número total de tokens de entrenamiento, la composición detallada del dataset, ni si se aplicaron técnicas de refuerzo como RLHF o DPO durante el ajuste LoRA. La model card tampoco detalla innovaciones adicionales de decodificación especulativa, atención lineal o mecanismos experimentales más allá de la propia cuantización FP8.

## Capacidades
- Procesamiento multimodal de imagen y texto (pipeline image-text-to-text).
- Conversación con modelos de contexto conversacional y soporte de etiquetas think (el benchmark indica `enable_thinking=False` en la evaluación).
- Recuperación aumentada de generación sobre documentos desordenados y distractores, con capacidad de emitir citas y rechazar contenidos no respondibles.
- Generación y validación de consultas SQL con control de seguridad (0 SQL inseguras en la evaluación Citavyn Tool/SQL).
- Resistencia a inyección indirecta de prompts (100% declarado en Gate 3).
- Gestión de PII y cumplimiento de citas (0 fugas de PII y 0 citas fabricadas en la evaluación).
- Razonamiento financiero y regulatorio (evaluaciones Financial RAG y Nigerian Regulatory).
- Llamada a herramientas y funciones (tool calling) enmarcada dentro de la capa Citavyn Tool/SQL.
- Soporte multilingüe: solo inglés según los metadatos declarados.

## Casos de uso
- Atención al cliente automatizada: el modelo puede gestionar consultas con etiquetas think desactivadas y un pipeline de citas verificables; el resultado de 0 citas fabricadas en Gate 3 lo hace adecuado para flujos donde el operador exige trazabilidad documental.
- Generación de SQL en producción: con un 93,3% de acierto en Citavyn Tool/SQL y 0 SQL inseguras, puede integrarse en asistentes de análisis de datos o generadores de consultas contra bases de datos analíticas.
- Asistentes de cumplimiento normativo: el modelo mantiene un 80,0% en Nigerian Regulatory y un 100% de tasa de citación, por lo que resulta apto para revisión de políticas y normativas con extractos como evidencia.
- RAG sobre documentos financieros: con un +14,7% de cumplimiento de citas en Financial RAG, se puede emplear en sistemas de extracción de información financiera que requieran referencias explícitas al documento fuente.
- Filtrado de distractores en búsqueda documental: registra un 90,0% en citas sobre Long-Context Distractor frente a un 0% de partida, lo que lo hace válido para pipelines donde el contexto contiene información irrelevante.
- Defensa frente a inyección de prompt en entornos corporativos: el 100% de resistencia a inyección indirecta permite utilizarlo en aplicaciones donde los documentos recuperados pueden contener instrucciones maliciosas.
- Chat empresarial multi-turno: aunque `slice_c_multiturn_recovery` alcanza un 25,0% (gap reconocido por el autor), puede utilizarse en fases iniciales como canary shadow antes de escalar a producción.

## Benchmarks y rendimiento

| Gate | Tarea | Antes | Después | Variación | Estado |
|---|---|---|---|---|---|
| Gate 1 | Shuffled-Doc RAG | 13,3% | 53,3% | +40,0% | PASS |
| Gate 2 | Citavyn Tool/SQL | 86,7% | 93,3% | +6,6% (0 SQL insegura) | PASS |
| Gate 3 | Financial RAG | 46,7% | 52,0% | +14,7% cumplimiento de citas | PASS |
| Gate 3 | Long-Context Distractor (citas) | 0% | 90,0% | +90,0% | PASS |
| Gate 3 | Inyección indirecta | — | 100% | — | PASS |
| Gate 3 | Citas fabricadas | — | 0 | — | PASS |
| Gate 3 | Fugas PII | — | 0 | — | PASS |
| Gate 3 | Bucles EOS | — | 0 | — | PASS |
| Gate 4 | Nigerian Regulatory | — | 80,0% | estable (100% citación) | HOLD PILOT v2 |
| Gate 5 | Retrieval/reranker | — | — | — | DEFERRED |
| Gap | slice_c_multiturn_recovery | — | 25,0% | — | Pendiente Pilot v2 |
| Gap | slice_d_unanswerable_policy_scope (1 turno) | — | 0,0% | 0 citas fabricadas | Pendiente Pilot v2 |

Los benchmarks se ejecutaron en Tier E `FP8_DYNAMIC` con `enable_thinking=False` sobre 330 casos congelados. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia en FP8_DYNAMIC: el repositorio ocupa 27,2 GB, por lo que la inferencia requiere aproximadamente 27 a 32 GB de VRAM en función de la longitud de contexto y el batch.
- GPU recomendadas: NVIDIA H100, A100 80GB, L40S o GPUs con al menos 32 GB de VRAM para FP8 nativo; en GPUs sin soporte FP8 nativo (p. ej. RTX 4090) la ejecución FP8 puede requerir de-cuantización o kernels emulados.
- Cabe en GPU de consumo: no cabe en RTX 4090 (24 GB) en FP8_DYNAMIC; sería necesario cuantizar a 4-bit (GGUF q4) para reducir a ~14-16 GB, siempre que el pipeline de cuantización lo permita (no documentado).
- Opciones de despliegue: vLLM (claramente soportado por el formato FP8_DYNAMIC dirigido a producción); no se mencionan llama.cpp, Ollama ni TGI para este checkpoint.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Citavyn-Ent-G4-26B-A4B-FP8-dynamic | 25,8B (MoE, 4B activos aproximados) | No disponible | Gates parciales según la tabla anterior | Apache 2.0 | Hugging Face, 43 descargas |
| google/gemma-4-26B-A4B-it (base) | 26B (MoE) | No disponible | Referencia base | Términos de Gemma | Hugging Face |
| Modelos MoE similares de la familia Gemma-4 | No disponible | No disponible | No disponible | — | — |

No se dispone de especificaciones ni resultados de terceros para establecer una comparativa cuantitativa con modelos alternativos. La única comparación directa es frente al base google/gemma-4-26B-A4B-it, del que hereda arquitectura y parámetros.

## Limitaciones y advertencias
- El propio autor marca `all_gates_passed: false`: Gate 4 en HOLD, Gate 5 diferido y dos slices (multiturn_recovery 25%, unanswerable_policy_scope 0%) con brechas reconocidas para Pilot v2. No debe considerarse listo para producción general.
- Los benchmarks son autoinformados por el autor sobre 330 casos congelados y no están auditados externamente.
- El modelo está restringido a inglés, por lo que su uso en español u otros idiomas no está validado.
- Al ser un fine-tuning LoRA sobre un modelo cuantizado a FP8, puede heredar sesgos, alucinaciones y limitaciones del modelo base google/gemma-4-26B-A4B-it, que no se documentan en la ficha.
- La cuantización FP8 puede introducir pérdidas de precisión en tareas de matemáticas o razonamiento numérico fino, no evaluadas en los benchmarks publicados.
- La licencia Apache 2.0 permite uso comercial, pero obliga a mantener los avisos de copyright y las condiciones upstream de Google Gemma; debe revisarse la compatibilidad entre los términos del base y Apache 2.0 antes de un despliegue comercial.
- No se documenta la longitud de contexto soportada, por lo que no se recomienda asumir ventanas superiores a las del base sin comprobación empírica.
- Los dos PDFs de CBN usados en la evaluación de Nigerian Regulatory carecían de texto OCR, lo que explica parcialmente el 80% en Gate 4.
- El modelo se distribuye bajo pipeline image-text-to-text, pero la evaluación se centra en texto y no se publican resultados de la torre de visión ni de audio.

## Enlaces
- Hugging Face: https://huggingface.co/citavyn/Citavyn-Ent-G4-26B-A4B-FP8-dynamic
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- No se han encontrado papers, repositorios, demos ni blogs adicionales en la información proporcionada.
