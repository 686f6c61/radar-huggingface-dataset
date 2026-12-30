# jasperan/uno-320m

## Resumen

uno-320m es un modelo de clasificación de texto de 307,5 millones de parámetros desarrollado por el usuario jasperan, diseñado específicamente para tomar decisiones probabilísticas tipadas (lo que el autor denomina "System One" o estilo Jev). En lugar de generar texto, recibe un estado textual y un conjunto de preguntas con opciones definidas por el usuario, y devuelve una distribución de probabilidad sobre cada opción en un único forward pass.

El modelo se construye sobre el backbone jhu-clsp/mmBERT-base (MIT), completamente fine-tuneado, al que se añade una cabeza de decisión que puntúa un marcador por opción. Soporta tres tipos de pregunta: `noul` (binaria), `choice` (distribución sobre opciones) y `score` (ordinal con nivel esperado). Está orientado a memoria de agentes (store/update/forget/retrieve/ignore), control de agentes, enrutamiento y triaje de flujos de trabajo, con soporte para inglés y español.

Su relevancia radica en ofrecer una alternativa ligera y calibrada a los LLM generativos para tareas de decisión estructurada en pipelines de agentes, donde la latencia, el coste y la calibración de probabilidades importan más que la generación libre de texto. La ventana de entrada está limitada a 512 tokens.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder (jhu-clsp/mmBERT-base) + cabeza de decisión por opción |
| Parámetros totales | 307.533.313 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantización | FP16 (ONNX), INT8 (ONNX, pesos 8-bit con activaciones float, MatMulNBits) |
| Idiomas soportados | Inglés (en), español (es) |
| Licencia | Apache-2.0 (backbone MIT) |
| Formato de pesos | PyTorch (safetensors), ONNX (fp16 e int8) |

## Arquitectura y entrenamiento

El modelo parte de jhu-clsp/mmBERT-base, un encoder tipo BERT multilingüe, y lo fine-tunea por completo añadiendo una cabeza de decisión que asigna una puntuación a cada opción de una pregunta tipada. El mecanismo permite obtener una distribución de probabilidad sobre opciones arbitrarias definidas en tiempo de inferencia, sin generación autoregresiva. Las temperaturas de calibración se ajustan por tipo de pregunta únicamente sobre el split de calibración, y el orden de las opciones se aleatoriza durante el entrenamiento.

El entrenamiento se realizó sobre 237.265 decisiones procedentes del dataset `uno-decisions` más preguntas de workflow, policy, memory y factor, junto con recasts de los splits de train de WANLI, CLINC, CommonsenseQA, QASC y HelpSteer2. Se entrenó durante 2 épocas con entropía cruzada suave (soft cross-entropy), sin etapa de proper scoring. No se empleó RLHF ni DPO, al tratarse de un modelo discriminativo de clasificación.

## Capacidades

- Clasificación probabilística tipada con tres tipos de pregunta: `noul` (binaria), `choice` (distribución sobre opciones) y `score` (ordinal con nivel esperado).
- Decisión sobre memoria de agentes: store, update, forget, retrieve, ignore.
- Control de agentes y enrutamiento de flujos de trabajo (workflow triage).
- Salida calibrada: temperaturas ajustadas por tipo de pregunta para mejorar la calibración de probabilidades.
- Soporte multilingüe limitado a inglés y español.
- No genera texto: devuelve probabilidades por opción en un único forward pass.
- No dispone de tool calling, function calling ni modo de razonamiento multi-paso en el sentido de un LLM generativo.

## Casos de uso

- Gestión de memoria en agentes conversacionales: el modelo decide si una información debe almacenarse, actualizarse, olvidarse o ignorarse en la memoria a largo plazo del agente, usando preguntas `choice` y `noul` sobre el estado actual. Es adecuado por su calibración (ECE 0,028 en su test set) y su baja latencia al no generar texto.
- Enrutamiento de peticiones en pipelines multi-agente: dado un estado y un conjunto de agentes o herramientas candidatas, el modelo devuelve una distribución `choice` sobre a quién derivar la tarea, integrándose como clasificador previo a un LLM generativo.
- Triaje de tickets y flujos de trabajo: con preguntas `score` ordinales, el modelo asigna un nivel de urgencia o prioridad esperado, útil en sistemas de soporte donde se requiere una puntuación calibrada en lugar de una etiqueta dura.
- Filtrado de información en RAG: antes de recuperar o almacenar documentos, el modelo decide con preguntas `noul` si una pieza de contexto es relevante o debe descartarse, reduciendo llamadas costosas al LLM.
- Clasificación de intenciones en asistentes: con preguntas `choice` sobre opciones definidas por el usuario, el modelo puede clasificar la intención de un turno de usuario en inglés o español para dirigir la conversación.
- Control de acciones irreversibles en agentes: como capa previa de decisión, el modelo puede marcar con probabilidad si una acción requiere confirmación humana, aunque el autor advierte explícitamente que no sustituye la revisión humana.
- Evaluación de preferencias y factores: preguntas `score` y `choice` sobre factores definidos por el usuario permiten puntuar alternativas en tareas de ranking ligero.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados):

| Evaluación | n | Accuracy | Brier | ECE |
|---|---:|---:|---:|---:|
| uno-decisions test | 6.976 | 0,747 | 0,327 | 0,028 |
| uno-decisions validation | 6.218 | 0,767 | 0,300 | 0,026 |
| LocalLLaMA/typed-decisions test | 2.000 | 0,775 | 0,063 | 0,081 |

Métricas adicionales declaradas:

| Evaluación | Métrica | Valor |
|---|---|---:|
| LocalLLaMA/typed-decisions test | KL from gold | 0,1252 |
| DecideBench v2 (zero-shot, n=450) | Accuracy | 0,3933 |
| DecideBench v2 (zero-shot, n=450) | Pair accuracy | 0,1067 |
| DecideBench v2 (zero-shot, n=450) | Random accuracy | 0,251 |

Desglose de uno-decisions test por tipo de pregunta: choice 0,768, noul 0,757, score 0,698. Por idioma: EN 0,752, ES 0,736.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,2 GB en FP16 (307,5M parámetros) y unos 0,6 GB en INT8 ONNX.
- GPU recomendadas: cualquier GPU consumer con al menos 2 GB de VRAM es suficiente; RTX 3060, RTX 4090, A100 o H100 funcionan sin problema, aunque el modelo está sobredimensionado para GPUs de gama alta.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU moderna e incluso en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: PyTorch con `transformers` y `safetensors` (según el autor), ONNX Runtime (probado con 1.32) y ONNX Runtime Web (1.23). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un encoder de clasificación.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| uno-320m | 307,5M | 512 tokens | Clasificación probabilística tipada | Apache-2.0 | Hugging Face |
| uno-150m | menos de la mitad que uno-320m | no disponible | Clasificación probabilística tipada | no disponible | Hugging Face |
| jhu-clsp/mmBERT-base | no disponible | no disponible | Encoder multilingüe base | MIT | Hugging Face |

El autor indica que uno-150m es un modelo hermano con menos de la mitad de parámetros y rendimiento similar en tareas familiares. No se dispone de comparativas con otros clasificadores de decisión de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- No es un chatbot, ni un guardrail de seguridad, ni un sustituto de la revisión humana de acciones irreversibles.
- Entrenamiento mayoritariamente sintético y con estados estructurados; se espera peor rendimiento con prosa desordenada.
- La entrada superior a 512 tokens se recorta desde el final del estado.
- Rendimiento débil en políticas no vistas: 39,3% de accuracy en DecideBench v2 zero-shot frente a 25,1% de azar, y la confianza no señala de forma fiable esos errores.
- Fuentes de test más débiles: harness_supply 0,37, harness_healthcare 0,39, harness_soc 0,55, procedural 0,58; algunas etiquetas son solo débilmente predecibles a partir de los campos visibles.
- La calibración empeora fuera de distribución (ECE 0,081 en typed-decisions frente a 0,028 en su propio test set); se recomienda reajustar temperaturas con decisiones etiquetadas propias.
- Licencia Apache-2.0 para el modelo y MIT para el backbone; el autor no detalla las licencias de los datasets de entrenamiento más allá de mencionarlas.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí existe riesgo de clasificaciones erróneas con confianza alta fuera de distribución.
- El modelo está limitado a inglés y español.

## Enlaces

- Hugging Face: https://huggingface.co/jasperan/uno-320m
- Modelo hermano uno-150m: https://huggingface.co/jasperan/uno-150m
- Backbone jhu-clsp/mmBERT-base: https://huggingface.co/jhu-clsp/mmBERT-base
- Dataset jasperan/uno-decisions: https://huggingface.co/datasets/jasperan/uno-decisions
- Dataset LocalLLaMA/typed-decisions: https://huggingface.co/datasets/LocalLLaMA/typed-decisions
- Dataset choyiny/decidebench: https://huggingface.co/datasets/choyiny/decidebench
