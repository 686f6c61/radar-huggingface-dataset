# mradermacher/Singularity-MARC-0.8B-GGUF

## Resumen

Singularity-MARC-0.8B es un modelo de decisión especializado en enrutamiento (routing), selección de herramientas y composición de flujos de trabajo para agentes. Lo desarrolla singularity-layer y esta versión concreta es una recuantización a GGUF publicada por mradermacher. El modelo base tiene 752.393.024 parámetros (aproximadamente 0,8B) y está diseñado para tareas de decisión estructurada: elegir qué servicio, herramienta o paso de workflow corresponde a una petición dada, en lugar de generar texto libre de propósito general.

Su relevancia actual radica en el auge de arquitecturas de agentes que necesitan un componente ligero y rápido que decida qué hacer antes de invocar modelos mayores. Al ser un modelo pequeño (menos de mil millones de parámetros) y con licencia Apache 2.0, puede desplegarse en entornos con recursos limitados, incluso en CPU o GPUs de consumo, como paso previo de enrutamiento en pipelines multi-agente. Los tags de la model card mencionan conceptos como x402, MCP (Model Context Protocol) y workflow-composition, lo que sitúa al modelo en el ecosistema de orquestación de agentes y servicios.

La información disponible sobre arquitectura interna, contexto y datos de entrenamiento detallados es limitada: la model card original no se incluye en esta recuantización, por lo que varios parámetros técnicos figuran como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de decisión/enrutamiento; probablemente transformer, sin confirmar) |
| Parametros totales | 752.393.024 |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, IQ4_XS, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (recuantización); el modelo base en safetensors |

## Arquitectura y entrenamiento

No se dispone de detalles sobre la arquitectura interna en la información proporcionada. El modelo base es singularity-layer/Singularity-MARC-0.8B, con 752 millones de parámetros, y esta publicación es una recuantización estática a GGUF realizada por mradermacher mediante su pipeline de conversión (convert_type: hf, quantize_version: 2). No se especifica si emplea atención lineal, decodificación especulativa u otras innovaciones.

En cuanto a los datos de entrenamiento, la model card lista los datasets: singularity-layer/MARC-train, singularity-layer/MARC-eval-unseen, MaziyarPanahi/AgentToolDecisions-180K, OpenAssistant/oasst2 y LocalLLaMA/typed-decisions. Esto sugiere un entrenamiento orientado a decisiones tipadas sobre herramientas y servicios, combinado con datos conversacionales de OASST2. No se indica el número de tokens, la composición exacta del dataset ni si hubo RLHF o DPO.

## Capacidades

- Enrutamiento de servicios: selección del servicio o endpoint adecuado para una petición.
- Selección de herramientas (tool selection): decisión de qué herramienta invocar en un contexto de agente.
- Composición de flujos de trabajo (workflow composition): encadenamiento de pasos en pipelines de agentes.
- Decisiones tipadas (typed decisions): salidas estructuradas orientadas a routing.
- Integración con MCP (Model Context Protocol) y x402, según los tags de la model card.
- Soporte conversacional básico (tag conversational; dataset OASST2).
- Compatible con endpoints y despliegue vía vLLM, MLX y Apple Silicon, según los tags.
- Capacidades multilingües: limitadas al inglés (en).
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Enrutamiento en pipelines multi-agente: usar el modelo como primer eslabón que decide a qué agente o servicio derivar cada petición, aprovechando su bajo coste computacional frente a un LLM mayor.
- Selección de herramientas en asistentes con function calling: dado un catálogo de herramientas, el modelo elige la más adecuada y devuelve una decisión estructurada que el orquestador ejecuta.
- Composición de workflows: en sistemas de automatización, decidir la secuencia de pasos o servicios necesarios para completar una tarea.
- Puerta de enlace de APIs (API gateway inteligente): clasificar peticiones entrantes y redirigirlas al microservicio correspondiente en arquitecturas x402 o MCP.
- Despliegue en el borde (edge) o en CPU: al ocupar entre 0,5 y 0,9 GB en cuantizaciones Q2 a Q8, puede ejecutarse en dispositivos con recursos limitados para tareas de clasificación de intenciones.
- Prototipado rápido de agentes: servir como router ligero en entornos de desarrollo donde no se quiere consumir presupuesto de un modelo grande para cada decisión de enrutamiento.
- Filtrado previo en sistemas RAG o de atención al cliente: decidir qué base de conocimiento o servicio consultar antes de invocar el modelo generativo principal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5 GB (Q2_K/Q3_K_S) hasta 0,9 GB (Q8_0); f16 alrededor de 1,6 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; también viable en CPU.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU moderna (GTX 1060 6 GB, RTX 3060, RTX 4090, etc.) e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: llama.cpp, Ollama, vLLM (según tags), MLX en Apple Silicon; el modelo base en safetensors para transformers.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño (menos de 1B parámetros) se espera baja latencia, pero no se aportan cifras.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables de enrutamiento en la documentación proporcionada. Como referencia de tamaño, cabría comparar con clasificadores ligeros tipo MiniLM o con routers basados en modelos de 0,5B a 1B, pero no se aportan datos de rendimiento que permitan una comparación rigurosa.

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Singularity-MARC-0.8B | 752M | no disponible | Apache 2.0 | Router/decisión especializado |
| Alternativas | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo especializado en enrutamiento y decisiones: no está pensado como LLM generativo de propósito general; su uso fuera de tareas de routing puede dar resultados pobres.
- Idiomas: solo se declara inglés; el rendimiento en castellano u otros idiomas no está documentado.
- Longitud de contexto desconocida: no se puede garantizar el manejo de conversaciones o catálogos de herramientas muy largos.
- Riesgo de alucinación en decisiones: al ser un modelo de clasificación/decisión, puede seleccionar herramientas o servicios inexistentes o incorrectos; conviene validar las salidas contra un esquema.
- Esta publicación es una recuantización de terceros (mradermacher), no la del autor original; para producción conviene verificar la model card del modelo base.
- Las cuantizaciones Q2_K y Q3 pueden degradar la calidad; se recomienda Q4_K_M o superior para uso serio.
- Licencia Apache 2.0 permite uso comercial, pero se debe conservar el aviso de licencia y atribución.
- No se documentan sesgos específicos; al entrenarse parcialmente con OASST2, puede heredar sesgos de ese corpus.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/mradermacher/Singularity-MARC-0.8B-GGUF
- Modelo base: https://huggingface.co/singularity-layer/Singularity-MARC-0.8B
- Página de descargas del cuantizador: https://hf.tst.eu/model#Singularity-MARC-0.8B-GGUF
- FAQ y peticiones del cuantizador: https://huggingface.co/mradermacher/model_requests
- Dataset MARC-train: https://huggingface.co/datasets/singularity-layer/MARC-train
- Dataset MARC-eval-unseen: https://huggingface.co/datasets/singularity-layer/MARC-eval-unseen
- Dataset AgentToolDecisions-180K: https://huggingface.co/datasets/MaziyarPanahi/AgentToolDecisions-180K
- Dataset OASST2: https://huggingface.co/datasets/OpenAssistant/oasst2
- Dataset typed-decisions: https://huggingface.co/datasets/LocalLLaMA/typed-decisions
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Análisis de tipos de cuantización (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
