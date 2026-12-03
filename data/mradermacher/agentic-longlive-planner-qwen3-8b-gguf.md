# mradermacher/Agentic-LongLive-Planner-Qwen3-8B-GGUF

## Resumen

Agentic-LongLive-Planner-Qwen3-8B es un modelo de lenguaje de 8.190.735.360 parámetros (8,19 mil millones) desarrollado por Efficient-Large-Model y distribuido en formato GGUF por mradermacher. Se trata de un ajuste fino mediante aprendizaje por refuerzo (reinforcement learning) y LoRA sobre Qwen3-8B, orientado específicamente a tareas de planificación agéntica y gestión de memoria de largo plazo dentro del ecosistema "LongLive". El modelo está diseñado para actuar como planificador dentro de sistemas de agentes que necesitan mantener y actualizar un estado de memoria persistente entre turnos.

La relevancia de este modelo radica en su especialización: no es un modelo generalista, sino un componente de planificación entrenado para decidir qué información retener, actualizar o descartar en la memoria de un agente. Esto lo hace adecuado para pipelines agénticos de múltiples pasos donde el contexto crece de forma sostenida. El repositorio GGUF incluye cuantizaciones estáticas desde Q2_K hasta f16, lo que permite desplegarlo en hardware de consumo.

La ficha se basa en la información disponible en el repositorio de Hugging Face y en la model card del autor de las cuantizaciones; los datos no publicados se indican explícitamente como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3-8B); ajuste fino con LoRA y aprendizaje por refuerzo |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estáticas); pesos originales en safetensors en el modelo base |
| Tamano del repo | 73,4 GB |
| Modelo base | Efficient-Large-Model/Agentic-LongLive-Planner-Qwen3-8B |
| Pipeline | reinforcement-learning |
| Libreria | transformers |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-8B, un transformer decoder-only de 8,19 mil millones de parámetros, y se ajusta mediante una combinación de LoRA y aprendizaje por refuerzo (reinforcement learning). Las etiquetas del repositorio indican que el entrenamiento está orientado a "agentic-longlive", "longlive" y "memory-planner", lo que sugiere que el objetivo de optimización es la planificación de acciones y la gestión de memoria persistente en agentes de largo plazo. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni los detalles del esquema de RL (por ejemplo, si se usó PPO, DPO u otro método).

Las cuantizaciones han sido generadas por mradermacher con el pipeline estándar de llama.cpp, con `output_tensor_quantised: 1` y `convert_type: hf`. El autor indica que no ha publicado cuantizaciones con imatrix ponderada en el momento de la creación del repositorio. No se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional en inglés, heredada de la base Qwen3-8B.
- Planificación agéntica: el modelo está entrenado para descomponer tareas y decidir próximos pasos dentro de un bucle de agente.
- Gestión de memoria de largo plazo: capacidad de decidir qué información almacenar, actualizar o descartar en un estado de memoria persistente.
- Razonamiento multi-paso orientado a objetivos, según la especialización declarada en las etiquetas del repositorio.
- Integración con pipelines de agentes que requieren un componente planificador separado del ejecutor.
- Capacidades multilingües: limitadas al inglés según el campo `language` del repositorio.
- No se documentan capacidades de visión, audio ni tool calling explícito en la información disponible.

## Casos de uso

- Planificación en agentes autónomos de largo plazo: el modelo actúa como planificador que decide la siguiente acción a partir de un estado de memoria acumulado, adecuado por su entrenamiento específico en "memory-planner".
- Gestión de memoria en asistentes conversacionales: se puede usar para decidir qué fragmentos de una conversación extensa deben persistir en memoria y cuáles descartar, reduciendo el contexto efectivo necesario.
- Orquestación de tareas multi-paso en pipelines de automatización: el modelo descompone un objetivo en subtareas y las secuencia, integrándose como nodo de planificación en un sistema mayor.
- Investigación en agentes con memoria: sirve como componente de referencia para experimentos sobre retención de información y planificación a largo plazo.
- Despliegue en hardware de consumo: gracias a las cuantizaciones Q4_K_M (5,1 GB) y Q4_K_S (4,9 GB), puede ejecutarse en GPUs de gama media para prototipos de agentes.
- Evaluación comparativa de planificadores: útil como baseline especializado frente a modelos generalistas en tareas de planificación agéntica.
- Sistemas de soporte a decisiones secuenciales: donde se requiere mantener un estado de memoria entre interacciones y decidir acciones con base en él.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia según cuantización: Q2_K ~3,4 GB; Q4_K_M ~5,1 GB; Q5_K_M ~6,0 GB; Q8_0 ~8,8 GB; f16 ~16,5 GB (tamaños de fichero; la VRAM real requiere margen adicional para contexto y overhead).
- GPU recomendadas: para Q4_K_M basta una GPU consumer con 8 GB de VRAM; para Q8_0 se recomienda 12-16 GB (RTX 4070 Ti, RTX 4080, RTX 4090); para f16 se recomienda 24 GB o más (RTX 4090, A100, H100).
- Cabe en GPU consumer: sí, en configuraciones Q4 y Q5 con GPUs de 8 GB o más.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; el modelo base en safetensors es compatible con transformers.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Formato |
|---|---|---|---|---|---|
| Agentic-LongLive-Planner-Qwen3-8B (este) | 8,19 B | no disponible | Planificación agéntica y memoria | Apache 2.0 | GGUF, safetensors |
| Qwen3-8B (base) | 8,19 B | no disponible | Generalista | Apache 2.0 | safetensors, GGUF |
| Alternativas de planificación agéntica de 8B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- El modelo solo declara soporte de inglés; el rendimiento en castellano no está garantizado.
- Al ser un ajuste fino especializado en planificación y memoria, puede degradarse en tareas generalistas frente a Qwen3-8B sin ajustar.
- Riesgo de alucinación inherente a los modelos de 8B, especialmente en decisiones de planificación con contextos ambiguos.
- No se documentan sesgos específicos; se heredan los del corpus de entrenamiento de Qwen3-8B.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y de los datos de ajuste.
- Las cuantizaciones Q2_K y Q3 pueden degradar notablemente la calidad; el autor recomienda Q4_K_S o Q4_K_M para uso general.
- No hay cuantizaciones imatrix ponderadas publicadas, lo que puede limitar la calidad en tamaños pequeños.
- No se dispone de información sobre la longitud de contexto efectiva ni sobre el comportamiento en conversaciones muy largas.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, por lo que la validación comunitaria es mínima.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Agentic-LongLive-Planner-Qwen3-8B-GGUF
- Modelo base: https://huggingface.co/Efficient-Large-Model/Agentic-LongLive-Planner-Qwen3-8B
- Página de descargas del autor: https://hf.tst.eu/model#Agentic-LongLive-Planner-Qwen3-8B-GGUF
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
- Notas sobre tipos de cuantización (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
