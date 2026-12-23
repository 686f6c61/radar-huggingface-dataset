# mseo3/klear8b-planswap-rl-v18-s10

## Resumen

klear8b-planswap-rl-v18-s10 es un checkpoint de un modelo de lenguaje de 8.190.735.360 parámetros (aproximadamente 8B) derivado de la familia Qwen3, publicado por el usuario mseo3 en Hugging Face. Se trata de una copia en bf16 (cast exacto desde un guardado en fp32) resultante de un entrenamiento por refuerzo (RL) de una sola etapa denominado "Plan-swap point RL v18", fechado en diciembre de 2026.

El modelo parte de mseo3/klear8b-planswap-rl-v12-s40 y aplica un esquema de RL con puntos de "plan-swap": en cada punto se fuerza una línea de plan (propia, SKIP o ajena) y se puntúa el paso forzado y la continuación mediante un juez de fin de paso, con recompensas GRPO sobre las muestras continuadas y penalizaciones específicas por repetición de planes, exceso de líneas de plan y pasos demasiado largos. La innovación principal de esta versión v18 es una penalización directa sobre los tokens que deciden el número de líneas de plan, para corregir la caída del 15-20% observada en versiones anteriores.

Es relevante como ejemplo de entrenamiento RL altamente especializado en el control de la estructura de razonamiento (planificación explícita y consistencia entre pasos) sobre un modelo base Qwen3 de 8B, con un presupuesto de respuesta de 30.463 tokens y KL de 0,001 respecto al modelo de partida. No se dispone de información sobre licencia, idiomas ni benchmarks publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de la familia Qwen3 (detalles exactos no disponibles) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el entrenamiento usa un presupuesto de respuesta de 30.463 tokens) |
| Tipos de cuantizacion | no disponible (el repo contiene pesos en bf16; tamano del repo 16,4 GB) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un checkpoint de 8B de la familia Qwen3, guardado en safetensors y en precisión bf16 (cast exacto desde un guardado fp32). No se detalla la arquitectura interna (número de capas, cabezas, atención, etc.) más allá de la etiqueta "qwen3" en los metadatos.

El entrenamiento es un RL de una sola etapa ("Plan-swap point RL v18") que parte de mseo3/klear8b-planswap-rl-v12-s40, usado también como referencia KL (KL 0,001 con low_var_kl), con optimizador nuevo y sin anclaje de token de cierre. Los puntos de entrenamiento son los puntos de entrenamiento de DAPO-Math de RL v12: en cada punto se fuerza una línea de plan (propia, SKIP o de otro problema) en posición temprana, media o tardía, con 8 muestras por punto, de las cuales 4/8 continúan hasta el final de la solución dentro de un presupuesto de 30.463 tokens. La puntuación del paso forzado usa un juez de fin de paso (DONE 1, OVER 0,5, UNDER 0,5, OFF 0) y la recompensa de resultado usa GRPO entre las muestras continuadas, con escala por longitud (min(1, 1100/n) por token). Se aplican penalizaciones por repetición de líneas de plan (token-local, hasta 1100 por muestra), por pasos largos (0,5 a partir de 4096 tokens) y, novedad en v18, por exceso o defecto de líneas de plan: 32 veces el exceso repartido sobre los marcadores de plan (máximo 6 por token), con puntos de referencia por debajo de 4 líneas excluidos. Hiperparámetros: 64 puntos por paso, lr 5e-6, paso global 10, pérdida media por token.

## Capacidades

- Generación de texto y razonamiento matemático, orientado a problemas de tipo DAPO-Math.
- Planificación explícita por pasos: el modelo escribe líneas de plan y las desarrolla en pasos sucesivos, con control del número de líneas de plan.
- Razonamiento multi-paso con consistencia entre pasos (juez de fin de paso: DONE / OVER / UNDER / OFF).
- Respuestas largas: presupuesto de hasta 30.463 tokens por respuesta en entrenamiento.
- Capacidad multilingüe: no disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes: no disponible explícitamente, aunque el control de planes por pasos es relevante para flujos multi-paso.
- Modo thinking: el modelo usa etiquetas think, mencionadas en la model card ("the step that closes the thinking").
- Visión y audio: no disponible.

## Casos de uso

- Resolución de problemas matemáticos con planificación estructurada: el modelo está entrenado específicamente para escribir planes y ejecutarlos paso a paso sobre problemas de DAPO-Math, por lo que es adecuado para pipelines de resolución matemática con verificación de pasos intermedios.
- Investigación en RL para LLM: el checkpoint v18 sirve como referencia para estudiar el efecto de penalizaciones sobre el número de líneas de plan y la consistencia entre pasos, con hiperparámetros y diseño de recompensas documentados.
- Evaluación de control de estructura de razonamiento: permite medir si el modelo mantiene un número de líneas de plan dentro de una banda (x1,30 respecto a la referencia del modelo de partida) y cómo responde a planes forzados propios o ajenos.
- Generación de soluciones largas con presupuesto amplio: su entrenamiento con respuestas de hasta 30.463 tokens lo hace útil para tareas que requieren cadenas de razonamiento extensas, como demostraciones matemáticas detalladas.
- Base para fine-tuning posterior: al ser un checkpoint bf16 de 8B en safetensors, puede cargarse en frameworks estándar (transformers, vLLM) como punto de partida para ajustes específicos.
- Estudio de alucinación y repetición: las penalizaciones por repetición de planes y por exceso de líneas de plan lo convierten en un caso de estudio para analizar cómo el RL afecta a la verbosidad y la redundancia en el razonamiento.
- Despliegue experimental en entornos de investigación: con 8B parámetros en bf16 (16,4 GB de repo), es viable en una GPU de 24 GB para pruebas de inferencia, aunque sin datos de latencia publicados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo describe el proceso de entrenamiento y las métricas internas de RL (juez de fin de paso, recompensas GRPO, penalizaciones), sin resultados de evaluaciones estándar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 16,4 GB de pesos, más overhead de activaciones y KV cache; se recomienda al menos 24 GB para contexto moderado.
- Cuantización: no se publican versiones cuantizadas; en principio sería posible generar GGUF o AWQ/GPTQ a partir de los safetensors, pero no hay datos oficiales.
- GPU recomendadas: A100 40/80 GB, H100, o GPUs consumer de 24 GB (RTX 4090) para inferencia en bf16 con contexto limitado.
- Cabe en consumer GPU: sí, en GPUs de 24 GB o superiores en bf16; en GPUs de 16 GB requeriría cuantización a 8 bits o inferior (no disponible oficialmente).
- Opciones de despliegue: al ser safetensors de arquitectura Qwen3, es compatible con transformers, vLLM y TGI; llama.cpp/Ollama requerirían conversión a GGUF no publicada.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| klear8b-planswap-rl-v18-s10 | 8,19B | no disponible | no disponible | Hugging Face (mseo3) | Checkpoint RL especializado en control de planes sobre Qwen3 8B |
| mseo3/klear8b-planswap-rl-v12-s40 | ~8B (no confirmado) | no disponible | no disponible | Hugging Face (mseo3) | Modelo de partida y referencia KL de v18 |
| Qwen3 8B (base) | ~8B | no disponible en esta ficha | no disponible en esta ficha | Hugging Face (Qwen) | Familia base sobre la que se construye el checkpoint |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; debe consultarse con el autor antes de cualquier uso en producción.
- Idiomas no disponibles: no se documenta el soporte multilingüe; el entrenamiento RL se centra en problemas matemáticos (DAPO-Math), lo que sugiere un sesgo hacia inglés y matemáticas.
- Riesgo de alucinación: no evaluado; el entrenamiento con recompensas de respuesta final boxed puede no eliminar alucinaciones en otros dominios.
- Sesgo hacia el formato de plan: el modelo está fuertemente condicionado a escribir líneas de plan y pasos; puede producir estructuras de razonamiento redundantes o inadecuadas en tareas que no requieren planificación explícita.
- Checkpoint experimental: 0 descargas y 0 likes en el momento de la consulta, paso global 10, sin benchmarks publicados; no hay evidencia de robustez en producción.
- Presupuesto de respuesta: el entrenamiento usa 30.463 tokens por respuesta; respuestas más largas o contextos mayores no están validados.
- Dependencia de la familia Qwen3: hereda las limitaciones del modelo base, no documentadas en esta ficha.
- El repositorio incluye un MANIFEST.md5 subido al final; conviene verificar la integridad de los pesos antes de usarlos.

## Enlaces

- Hugging Face: https://huggingface.co/mseo3/klear8b-planswap-rl-v18-s10
- Modelo de partida: https://huggingface.co/mseo3/klear8b-planswap-rl-v12-s40
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
