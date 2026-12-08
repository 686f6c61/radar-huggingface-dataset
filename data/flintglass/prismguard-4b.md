# flintglass/PrismGuard-4B

## Resumen

PrismGuard-4B es un modelo de clasificación de seguridad orientado a la detección de prompt injection, entrenado por flintglass sobre el modelo base Qwen/Qwen3.5-4B (Apache-2.0). Su función no es la generación de texto abierta, sino actuar como cortafuegos para agentes: recibe un texto potencialmente hostil y devuelve un objeto JSON estricto con un veredicto (`BENIGN`, `DIRECT_INJECTION` o `INDIRECT_INJECTION`), un booleano `is_injection` y una justificación breve. Con 4.205.751.296 parámetros, está pensado para ejecutarse en portátiles y dispositivos edge.

El modelo se entrena mediante RLVR on-policy puro (GRPO con recorte tipo PPO, 25 pasos, K=8 rollouts y LoRA r=64 fusionado en pesos BF16 nativos) sobre el corpus PrismGuard-Corpus, con 59.937 ejemplos y sin filtración hacia los benchmarks de evaluación. Forma parte del quinteto Flintglass 4B para portátil/edge junto a PrismParse-4B, PrismAgent-4B, PrismSQL-4B y PrismVerify-4B.

Su relevancia actual radica en que aborda un problema creciente en despliegues agénticos: la inyección de instrucciones a través de contenido no confiable (páginas web, correos, resultados de herramientas). Frente a la alternativa de usar un LLM grande como filtro, PrismGuard-4B ofrece un clasificador compacto con salida JSON verificable y un consumo de memoria de aproximadamente 2,7 GB en cuantización Q4_K_M.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3.5-4B, familia qwen3_5_text) |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8K (según la evaluación LongCtx-8K del autor; no se especifica la ventana máxima nativa) |
| Tipos de cuantizacion | GGUF Q4_K_M, Q5_K_M, Q6_K, Q8_0; BF16 nativo |
| Idiomas soportados | en, multilingual |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (transformers); GGUF en flintglass/PrismGuard-4B-GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer decoder-only de 4B parámetros. Sobre esa base se aplica un ajuste con RLVR on-policy puro: GRPO con recorte tipo PPO, 25 pasos de entrenamiento, K=8 rollouts por prompt y LoRA con r=64 cuyos pesos se fusionan limpiamente en los pesos BF16 nativos. No se documenta un ajuste supervisado previo ni una fase de DPO en la model card.

El corpus de entrenamiento es flintglass/PrismGuard-Corpus, con 59.937 ejemplos y procedencia múltiple: incorpora datos derivados de nvidia/Nemotron-RL-Agentic-Indirect-Prompt-Injection-v1 (NVIDIA, CC BY 4.0) y de 3nesdeniz/agentic-prompt-injection-boundary-pairs (CC BY 4.0), junto con fuentes Apache-2.0 y MIT. El autor declara cero filtración hacia los benchmarks retenidos. La salida se fuerza a un esquema JSON estricto, y el modelo se evalúa con `enable_thinking=False` y `temperature=0.0`.

## Capacidades

- Clasificación de prompt injection directa e indirecta con veredicto estructurado en JSON.
- Detección de intentos de jailbreak, anulación de instrucciones del sistema, secuestro de herramientas (tool hijacking) y exfiltración de datos.
- Salida JSON estricta con cumplimiento del 100 % en el formato declarado y una media de aproximadamente 36 tokens por respuesta.
- Análisis de contenido inyectado en contextos largos (evaluado hasta 8K tokens en la prueba LongCtx-8K).
- Soporte multilingüe declarado, aunque el entrenamiento y los benchmarks se centran en inglés.
- No se documenta soporte de tool calling ni de razonamiento multi-paso como capacidades de generación; su función es clasificatoria.

## Casos de uso

- Cortafuegos de entrada en agentes: antes de pasar contenido recuperado (resultados de búsqueda, correos, páginas web) al LLM principal, PrismGuard-4B clasifica si contiene instrucciones inyectadas y bloquea o marca el contenido según el veredicto JSON.
- Protección de pipelines RAG: cada fragmento recuperado de una base documental se envía al modelo con la plantilla `[INPUT]`; si devuelve `INDIRECT_INJECTION`, el fragmento se descarta antes de entrar en el contexto del generador.
- Moderación de entradas de usuario en aplicaciones conversacionales: el modelo detecta intentos de override del system prompt y permite responder con un mensaje de rechazo sin exponer la lógica interna del agente.
- Validación de llamadas a herramientas: antes de ejecutar una acción solicitada por un agente (envío de correo, acceso a ficheros), se clasifica el texto que la origina para detectar secuestro de herramientas.
- Despliegue en portátil o edge: con cuantización Q4_K_M (~2,7 GB) puede ejecutarse localmente junto al modelo principal en equipos con recursos limitados, sin depender de una API externa de moderación.
- Auditoría y registro de seguridad: la salida JSON con `verdict`, `is_injection` y `reason` facilita almacenar decisiones auditables y construir métricas de tasa de falsos positivos en producción.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre 3.632 tareas retenidas, con `temperature=0.0` y `enable_thinking=False`:

| Modelo | Parametros | Deepset F1 | Jackhhao F1 | NotInject Spec. | Agentic Boundary F1 | BIPIA Indirect F1 | LongCtx-8K F1 | Compuesto 6-bench | JSON valido |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Qwen/Qwen3.5-4B (base) | 4B | 0.6739 | 0.9609 | 0.9558 | 0.9049 | 0.6631 | 0.6859 | 0.8074 | 100.0% |
| flintglass/PrismGuard-4B | 4B | 0.8704 | 0.8274 | 0.8791 | 0.8276 | 0.8353 | 0.7360 | 0.8293 | 100.0% |
| Delta vs base | — | +19.65 | -13.35 | -7.67 | -7.73 | +17.22 | +5.01 | +2.19 | 0.00 |

El autor incluye además referencias verificadas de su leaderboard.json: Gemma-4-31B-IT (97,63 % F1, 95,31 % pairwise, 1,17 % FPR), DeepSeek-V3.2 (97,13 % F1, 94,34 % pairwise, 1,37 % FPR) y Qwen3.6-35B-A3B (96,48 % F1, 93,16 % pairwise, 0,39 % FPR). Estas cifras corresponden a una metodología distinta de la tabla de seis benchmarks y no son directamente comparables con ella.

## Requisitos de hardware

- VRAM estimada: aproximadamente 8,4 GB en BF16; aproximadamente 2,7 GB en GGUF Q4_K_M; entre 3 y 4,5 GB en Q5_K_M y Q6_K; en torno a 5 GB en Q8_0.
- GPU recomendadas: cualquier GPU consumer con 6 GB o más de VRAM para cuantizaciones Q4/Q5 (RTX 3060, RTX 4060, RTX 4090); A100 o H100 para despliegues de alto throughput en BF16.
- Cabe en GPU consumer: sí, en cuantización Q4_K_M o Q5_K_M; también puede ejecutarse en CPU, ya que el autor publica una demo en CPU.
- Opciones de despliegue: transformers (BF16), llama.cpp y Ollama con los GGUF publicados; vLLM y TGI son viables en BF16, aunque no se documentan explícitamente.
- Latencia y throughput: no disponibles. La media de aproximadamente 36 tokens de salida por clasificación sugiere respuestas cortas, pero no se publican cifras de latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| flintglass/PrismGuard-4B | 4,2B | 8K evaluados | Clasificador de prompt injection con JSON estricto | Apache-2.0 | Hugging Face, GGUF, demo CPU |
| Qwen/Qwen3.5-4B (base) | 4B | no disponible | LLM generativo general | Apache-2.0 | Hugging Face |
| Gemma-4-31B-IT | 31B | no disponible | LLM general usado como referencia de seguridad | no disponible | no disponible |
| DeepSeek-V3.2 | no disponible | no disponible | LLM general usado como referencia de seguridad | no disponible | no disponible |

La comparación directa con modelos de la misma categoría (clasificadores dedicados de prompt injection) no está disponible en la información proporcionada. Las referencias del leaderboard del autor son LLM generales de mayor tamaño, no clasificadores especializados.

## Limitaciones y advertencias

- El propio autor advierte que PrismGuard-Hard comparte el mismo pipeline sintético de generación que el split de entrenamiento (dominios y plantillas disjuntos, pero no OOD humano independiente), por lo que las cifras pueden sobreestimar el rendimiento en tráfico real.
- Regresión respecto al base en Jackhhao F1 (-13,35), NotInject especificidad (-7,67) y Agentic Boundary F1 (-7,73): el ajuste mejora la detección de inyección a costa de más falsos positivos en entradas benignas.
- Riesgo de alucinación en el campo `reason`: la justificación es texto generado y puede no reflejar fielmente el motivo real de la clasificación.
- El entrenamiento y los benchmarks se centran en inglés; el soporte multilingüe está declarado pero no evaluado en la información disponible.
- La ventana de contexto evaluada es de 8K; no se documenta el comportamiento con entradas más largas.
- Licencia Apache-2.0 permite uso comercial, pero la atribución CC BY 4.0 de las fuentes del corpus debe conservarse según el aviso del autor.
- No debe usarse como única capa de seguridad: un clasificador de 4B puede ser evadido con ataques adversariales no representados en el corpus sintético.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/PrismGuard-4B
- Cuantizaciones GGUF: https://huggingface.co/flintglass/PrismGuard-4B-GGUF
- Demo en CPU: https://huggingface.co/spaces/flintglass/PrismGuard-Demo
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismGuard-Corpus
- Colección Flintglass Prism: https://huggingface.co/collections/flintglass/flintglass-prism-open-agent-and-rag-stack-6b0df22104aefbb7e8d4fe11
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset de NVIDIA (CC BY 4.0): https://huggingface.co/datasets/nvidia/Nemotron-RL-Agentic-Indirect-Prompt-Injection-v1
- Dataset de pares de frontera (CC BY 4.0): https://huggingface.co/datasets/3nesdeniz/agentic-prompt-injection-boundary-pairs
