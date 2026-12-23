# Ameame1002/CRAFT

## Resumen

CRAFT es una familia de checkpoints de ajuste fino (GRPO) construida sobre Qwen2.5-Instruct, publicada por el autor Ameame1002 y asociada al articulo "Does Faithfulness-Guided Alignment Hurt Accuracy? Unlocking Accurate and Faithful Post-Retrieval Reasoning" (EMNLP 2026 Main Conference, arXiv:2602.01348). El modelo aborda el razonamiento posterior a la recuperacion (post-retrieval reasoning) en preguntas de varios saltos (multi-hop QA), un escenario en el que un modelo debe razonar sobre documentos recuperados fijos y producir respuestas verificables.

La propuesta tecnica central es un marco GRPO que entrena una politica para generar trazas de razonamiento estructuradas y auditables por maquina, combinando en la recompensa el cumplimiento de formato, la correccion de la respuesta, la validez de las citas y una auditoria semantica de fidelidad evaluada por un juez. Se publican 20 checkpoints que cubren cuatro escalas de Qwen2.5-Instruct (0.5B, 1.5B, 3B y 7B) y cinco variantes de traza (v1 a v5), con distinto grado de estructura y auditabilidad.

Su relevancia radica en que expone de forma empirica el compromiso entre auditabilidad y capacidad de aprendizaje: las variantes mas estructuradas (v1, con plan, documentos oro, razonamiento y respuesta) mejoran la exactitud y la fidelidad frente al modelo base en 1.5B, 3B y 7B, mientras que en 0.5B la variante solo-respuesta (v5) obtiene el mejor EM entre las variantes GRPO. El repositorio ocupa 132,8 GB y contiene pesos en formato safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2.5-Instruct), ajustado con GRPO |
| Parametros totales | 0,5B / 1,5B / 3B / 7B (cuatro escalas publicadas) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | No disponible |
| Licencia | No disponible en la informacion proporcionada; la model card remite a los ficheros de licencia incluidos por checkpoint y a una seccion "License" con terminos por tamano |
| Formato de pesos | safetensors (junto con shard index, configuracion, tokenizer y chat template) |

## Arquitectura y entrenamiento

CRAFT no introduce una arquitectura nueva: parte de checkpoints Qwen2.5-Instruct en cuatro escalas (0.5B, 1.5B, 3B y 7B) y los ajusta mediante GRPO (Group Relative Policy Optimization) para razonamiento estructurado sobre documentos recuperados fijos. La recompensa se descompone en cuatro componentes: cumplimiento de formato, correccion de la respuesta, validez de las citas y fidelidad semantica evaluada por un juez local. Las variantes v1 y v2 incluyen recompensa de citas y juez; v3 y v4 mantienen formato, respuesta y fidelidad; v5 solo usa formato y respuesta.

Las cinco variantes de traza definen el formato de salida: v1 produce plan + gold_docs + reason + answer; v2, gold_docs + reason + answer; v3, plan + reason + answer; v4, reason + answer; y v5, unicamente answer. El marco incluye plantillas de prompt (src/templates), recompensas deterministas y basadas en juez (src/rewards), lanzadores de SFT y GRPO, servidores de inferencia y evaluacion de respuestas y fidelidad. El entorno de entrenamiento apunta a Linux, Python 3.12, CUDA 12.8 y GPUs NVIDIA compatibles, con flash-attn 2.8.3. No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO adicionales.

## Capacidades

- Razonamiento posterior a la recuperacion sobre documentos fijos en tareas de multi-hop QA.
- Generacion de trazas de razonamiento estructuradas y auditables por maquina, con cinco formatos seleccionables (v1 a v5).
- Emision de citas a documentos recuperados y verificacion de su validez (variantes v1 y v2).
- Planificacion explicita de la respuesta (variantes v1 y v3).
- Salida solo-respuesta para escenarios de baja capacidad computacional (v5).
- Evaluacion de fidelidad semantica mediante juez local durante el entrenamiento.
- Capacidades generales heredadas de Qwen2.5-Instruct (generacion de texto, codigo, matematicas) no documentadas de forma especifica en la informacion disponible.
- Soporte de tool calling, agentes y modo thinking: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Busqueda aumentada con generacion (RAG) auditable en dominios regulados: el modelo produce trazas con citas verificables (v1/v2), lo que permite a un auditor comprobar que cada afirmacion de la respuesta se apoya en un documento recuperado concreto.
- Asistentes de soporte tecnico sobre documentacion interna: con documentos recuperados fijos, el modelo responde preguntas de varios saltos y expone el plan y el razonamiento intermedio para depuracion.
- Evaluacion de sistemas de recuperacion: al fijar los documentos y medir exactitud y fidelidad de las trazas, el modelo sirve como banco de pruebas para comparar pipelines de retrieval.
- Analisis de literatura cientifica o legal: preguntas que requieren combinar informacion de varios documentos, con citas explicitas que reducen el riesgo de afirmaciones no sustentadas.
- Despliegue en entornos con recursos limitados: los checkpoints de 0.5B y 1.5B permiten ejecutar razonamiento estructurado en GPUs de consumo, usando v5 cuando la capacidad es critica y v1 cuando prima la auditabilidad.
- Generacion de conjuntos de datos de razonamiento fiel: las trazas estructuradas pueden usarse como datos de entrenamiento o evaluacion para otros modelos de RAG.
- Investigacion en alineamiento: el marco y las variantes permiten reproducir el estudio del compromiso entre fidelidad y exactitud en distintos tamanos de modelo.

## Benchmarks y rendimiento

La model card remite a las Tablas 1 y 2 del articulo publicado (EMNLP 2026) para los resultados experimentales, pero no incluye cifras concretas en la informacion proporcionada. Los unicos datos cualitativos disponibles son:

| Observacion | Detalle |
|---|---|
| Variante v1 frente al modelo base | Mejora EM y Faithfulness en los tres benchmarks a 1.5B, 3B y 7B (Tabla 1 del articulo) |
| Escala 0.5B | La variante solo-respuesta v5 obtiene el mayor EM entre las variantes GRPO (Apéndice B.7) |
| Correspondencia resultado-fichero | La lista de modelos no asigna cada resultado a un checkpoint concreto |

No se han publicado resultados numericos de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; como referencia por tamano de los checkpoints Qwen2.5-Instruct, 0.5B y 1.5B caben en GPUs de consumo, 3B requiere al menos 8-12 GB en precision completa y 7B en torno a 16 GB en fp16 (estimaciones orientativas, no confirmadas en la informacion).
- GPU recomendadas: el entorno de entrenamiento apunta a GPUs NVIDIA compatibles con CUDA 12.8; no se especifican modelos concretos (A100, H100, RTX 4090).
- Cabe en GPU de consumo: previsiblemente los checkpoints de 0.5B, 1.5B y 3B; el de 7B depende de la cuantizacion, no documentada.
- Opciones de despliegue: el repositorio incluye configuraciones para vLLM y DeepSpeed, servidores de inferencia y scripts de evaluacion; no se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CRAFT (0.5B-7B) | 0.5B / 1.5B / 3B / 7B | No disponible | GRPO para razonamiento post-retrieval auditable sobre Qwen2.5-Instruct | No disponible | Hugging Face (20 checkpoints, 132,8 GB) |
| Qwen2.5-Instruct | 0.5B / 1.5B / 3B / 7B | No disponible en esta ficha | Modelo base generalista de instrucciones | Licencia Qwen (no confirmada aqui) | Hugging Face |
| Modelos RAG con citas (genericos) | Variable | Variable | Respuestas con atribucion a documentos | Variable | Variable |

La comparativa cuantitativa con alternativas de la misma categoria no esta disponible en la informacion proporcionada; el articulo compara CRAFT con el modelo base del mismo tamano en tres benchmarks de multi-hop QA.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al heredar de Qwen2.5-Instruct, es previsible que arrastre los sesgos del modelo base.
- Riesgo de alucinacion: el marco esta disenado para reducir afirmaciones no sustentadas mediante recompensas de citas y fidelidad, pero no se documenta una tasa de alucinacion medida.
- Limitaciones de contexto o idioma: no se especifica la longitud de contexto ni los idiomas soportados; la evaluacion se realiza sobre tres benchmarks de QA, sin detalle de su composicion linguistica.
- Restricciones de licencia: la licencia no esta disponible en la informacion proporcionada; la model card indica que hay terminos por tamano de modelo y ficheros de licencia que deben mantenerse junto a los pesos, por lo que es imprescindible revisarlos antes de cualquier uso comercial.
- Caveats para produccion: los checkpoints estan especializados en razonamiento post-retrieval con documentos fijos y trazas estructuradas; su uso fuera de ese regimen (por ejemplo, generacion abierta sin documentos) no esta evaluado. La correspondencia entre resultados publicados y ficheros concretos no esta mapeada, y los modelos SFT y las ablaciones v1-v4 sin recompensa de juez no forman parte de la release.
- El repositorio es muy grande (132,8 GB) por incluir 20 checkpoints; conviene descargar solo el checkpoint necesario.

## Enlaces

- Hugging Face: https://huggingface.co/Ameame1002/CRAFT
- Articulo (arXiv): https://arxiv.org/abs/2602.01348
- ACL Anthology (EMNLP 2026 Main): https://aclanthology.org/2026.emnlp-main.1447/
- PDF del articulo: https://aclanthology.org/2026.emnlp-main.1447.pdf
- DOI: https://doi.org/10.18653/2026.emnlp-main.1447
- Pagina del proyecto: https://ameame1.github.io/CRAFT/
- Codigo: https://github.com/Ameame1/CRAFT
