# amphora/rlmath-agentic-grpo-checkpoints

## Resumen

`rlmath-agentic-grpo-checkpoints` es una colección de checkpoints intermedios publicada por el usuario amphora en Hugging Face, resultante de ejecutar GRPO agéntico sobre la familia de modelos Qwen3 (4B-Thinking-2507, 30B-A3B-Thinking-2507 y Qwen3.5-4B). No es un modelo único, sino un repositorio de directorios independientes, cada uno con pesos en safetensors, configuración, tokenizador y plantilla de chat, cargables mediante `from_pretrained` con el parámetro `subfolder`. El repositorio ocupa 7910,6 GB y no incluye estados del optimizador.

El problema que aborda es el entrenamiento por refuerzo de agentes que resuelven tareas matemáticas de construcción y optimización. El entorno, denominado rlmath, empaqueta dichas tareas como tareas de Harbor con verificadores deterministas y sin juez LLM. El agente es Terminus-2, que opera en una terminal aislada: escribe y ejecuta código y finalmente envía una construcción que un evaluador programático puntúa. Esto permite obtener recompensas verificables y reproducibles, sin depender de un modelo evaluador.

La relevancia actual reside en que documenta con detalle el proceso de entrenamiento (receta verl, GRPO, ajustes de entropía, validación contaminada frente a reservada) y expone resultados de validación paso a paso, incluyendo un caso de colapso por entropía en la variante `jupiter_v1`. Es material útil para investigadores que estudien RL agéntico, estabilidad del entrenamiento y escalado de contextos largos en tareas matemáticas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3-4B-Thinking-2507, Qwen3-30B-A3B-Thinking-2507); híbrida Gated-DeltaNet / attention en Qwen3.5-4B |
| Parametros totales | 4B (Qwen3-4B-Thinking-2507 y Qwen3.5-4B); 30B (Qwen3-30B-A3B-Thinking-2507) |
| Parametros activos | 3B en Qwen3-30B-A3B-Thinking-2507 (MoE); no aplica en los modelos de 4B |
| Longitud de contexto | 32k tokens por llamada y 128k tokens por trayectoria en la receta v2; 8k/32k y 16k/64k en configuraciones anteriores |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Los checkpoints se obtienen mediante GRPO sobre tres modelos base. El entrenador es verl con política totalmente asíncrona y rollout parcial, siguiendo la receta agéntica de Alibaba (bucle de agente remoto y proxy LLM). Los rollouts se generan con vLLM y el entrenamiento usa FSDP. La configuración común incluye tasa de aprendizaje de 1e-6 constante, clip de 0,2/0,28, sin pérdida KL, agregación de pérdida por media de tokens, temperatura 1,0 y un paso de optimizador por paso de entrenamiento. Las recompensas son deterministas: las tareas de construcción otorgan 1 o 0, y las de optimización otorgan 0 si el envío es inválido o 0,1 + 0,9 · progreso recortado hacia el objetivo.

La receta v2 emplea 1.024 tareas de entrenamiento, 16 prompts × 32 rollouts por paso, hasta 12 turnos, 32k tokens por llamada y 128k por trayectoria, con 192 pasos planificados. Las trayectorias truncadas por límite de longitud se descartan de la pérdida. Se aplica muestreo de importancia truncado a nivel de token (tope 2,0) para corregir el desajuste entre vLLM y el entrenador, y cada turno posterior al primero se promptea con exactamente la secuencia de tokens sobre la que entrena el modelo. Los pesos son bf16 con torchao AdamW (redondeo estocástico bf16) bajo FSDP1. La validación v1 (139 tareas) está contaminada: 93 de sus tareas pertenecen al conjunto de entrenamiento de 1.145 tareas. La validación v2 (121 tareas, 48 familias) está reservada y sin solapamiento con `tasks_train_v2`.

Qwen3.5 es un modelo híbrido Gated-DeltaNet / attention y nativamente multimodal; el entrenamiento fue solo de texto y la torre de visión, incluida en los directorios, nunca se actualizó. Los micro-lotes contienen una sola secuencia porque la implementación de Gated-DeltaNet en transformers no respeta los límites de secuencias empaquetadas.

## Capacidades

- Generación de texto y razonamiento matemático orientado a construcción y optimización de objetos matemáticos.
- Ejecución de código en terminal aislada: escritura, ejecución y depuración de scripts como parte del bucle agéntico.
- Razonamiento multi-paso con hasta 12 turnos por trayectoria y presupuesto de 128k tokens.
- Resolución de problemas de nivel investigación en la variante `researchmath2` (construct, optimize y respuesta corta derivados de artículos de arXiv).
- Uso de herramientas matemáticas en el sandbox de researchmath2: SageMath, GAP, Singular, Macaulay2, PARI/GP, nauty y resolutores SAT/SMT.
- Etiquetas think heredadas de los modelos base Qwen3-Thinking.
- Capacidades multimodales en los checkpoints de Qwen3.5-4B (torre de visión presente pero no entrenada).
- No se documenta soporte de tool calling genérico, function calling ni agentes fuera del bucle Terminus-2.

## Casos de uso

- Investigación en RL agéntico: los checkpoints intermedios permiten analizar la evolución de la política paso a paso y comparar recetas (v1 frente a v2) sin reentrenar desde cero.
- Estudio de estabilidad del entrenamiento: la serie `rlmath_q35_4b_jupiter_v1` documenta el aumento monotónico de entropía (de 0,66 en el paso 6 a 1,82 en el paso 20) y sirve como caso de referencia para diagnosticar colapsos.
- Evaluación de entornos verificables: las tareas rlmath con verificadores deterministas permiten medir la calidad de un agente sin juez LLM, útil para construir pipelines de evaluación reproducibles.
- Generación de construcciones matemáticas verificables: el modelo escribe código que produce una construcción puntuada por un evaluador programático, aplicable a la generación de datos sintéticos con validación automática.
- Problemas de nivel investigación: la variante researchmath2, con herramientas como SageMath o PARI/GP, se puede usar para explorar demostraciones y construcciones asistidas por ordenador en entornos académicos.
- Análisis de decodificación con contextos largos: los presupuestos de 128k tokens por trayectoria permiten estudiar el comportamiento del agente cuando el contexto se agota y las trayectorias se truncan.
- Reproducción de recetas asíncronas: la documentación de staleness, muestreo de importancia truncado y sincronización vLLM/entrenador facilita replicar configuraciones de RL asíncrono en clústeres multi-GPU.

## Benchmarks y rendimiento

Los datos disponibles son puntuaciones de validación del propio entorno rlmath, no benchmarks estándar (MMLU, HumanEval, GSM8K).

| Checkpoint | Base | Validación | Pasos y puntuación |
|---|---|---|---|
| `rlmath_q4bthink_async_v1/step_25` | Qwen3-4B-Thinking-2507 | v1 (contaminada) | paso 25: 0,235 |
| `rlmath_async_v2/step_25` | v1 step 25 | v1 (contaminada) | paso 0: 0,235 → paso 25: 0,134 |
| `rlmath_4b_kt_v1` | Qwen3-4B-Thinking-2507 | v1 (contaminada) | 0,054 / 0,227 / 0,294 / 0,299 / 0,306 en pasos 0 / 12 / 24 / 36 / 48 |
| `rlmath_30b_v1/step_6` | Qwen3-30B-A3B-Thinking-2507 | v1 (contaminada) | paso 0: 0,341 |
| `rlmath_30b_mlxp_v1` | Qwen3-30B-A3B-Thinking-2507 | v1 (contaminada) | 0,331 / 0,372 / 0,447 / 0,521 / 0,503 en pasos 0 / 12 / 24 / 36 / 48 |
| `rlmath_30b_mlxp_v2` | Qwen3-30B-A3B-Thinking-2507 | v2 (reservada) | 0,427 / 0,479 / 0,548 / 0,536 / 0,539 en pasos 0 / 12 / 24 / 36 / 48 |
| `rlmath_q35_4b_kt_v1` | Qwen3.5-4B | v2 (reservada) | 0,599 en el paso 156 (mejor); 0,547 en el paso 168 |
| `rlmath_q35_4b_jupiter_v1` | Qwen3.5-4B | v2 (reservada) | 0,343 en paso 0; 0,511 en paso 12 |

No se han publicado resultados de benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Como referencia, los pesos se publican en bf16, lo que implica aproximadamente 8 GB para los modelos de 4B y 60 GB para el MoE de 30B con 3B activos, sin contar caché KV ni el sandbox.
- GPU empleadas en el entrenamiento: configuraciones de 4 vLLM + 4 GPUs de entrenador, 5 vLLM + 2 de entrenador y un nodo de 4×GH200 (2 vLLM + 2 de entrenador). No se especifica el modelo exacto de GPU salvo GH200 en la variante JUPITER.
- Cabe en GPU de consumo: no confirmado en la información disponible; los modelos de 4B en bf16 son plausibles en GPUs de 24 GB, pero no se documenta.
- Opciones de despliegue: los checkpoints están pensados para cargarse con `transformers` mediante `from_pretrained` con `subfolder`; el entrenamiento usa vLLM y FSDP. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Validación rlmath v2 |
|---|---|---|---|---|---|
| rlmath Qwen3-30B-A3B (`mlxp_v2`) | 30B totales, 3B activos | 128k por trayectoria | Apache 2.0 | Hugging Face | 0,548 en paso 24 |
| rlmath Qwen3.5-4B (`kt_v1`) | 4B | 128k por trayectoria | Apache 2.0 | Hugging Face | 0,599 en paso 156 |
| rlmath Qwen3-4B-Thinking (`kt_v1`) | 4B | 64k por trayectoria | Apache 2.0 | Hugging Face | 0,306 en paso 48 (validación v1) |
| Qwen3-30B-A3B-Thinking-2507 (base) | 30B totales, 3B activos | no disponible | Apache 2.0 | Hugging Face | 0,427 en paso 0 |

La comparación se limita a los propios checkpoints y sus bases, ya que no se aportan datos frente a modelos externos de la misma categoría.

## Limitaciones y advertencias

- La validación v1 está contaminada: 93 de sus 139 tareas pertenecen al conjunto de entrenamiento, por lo que sus puntuaciones miden en parte tareas vistas.
- Los checkpoints `step_14` a `step_20` de `rlmath_q35_4b_jupiter_v1` no se recomiendan: la entropía creció de 0,66 a 1,82 y las respuestas alcanzaron 30-51k tokens. Un run de Qwen3.5-9B con el mismo bonus colapsó (entropía 3,6, recompensa de entrenamiento reducida a la mitad en el paso 32).
- `rlmath_q35_4b_kt_v1` se detuvo en el paso ~171 de 192 por una caída del sandbox; el mejor checkpoint es el 156.
- La torre de visión de Qwen3.5-4B está incluida pero no fue entrenada; no debe esperarse rendimiento multimodal.
- El repositorio no incluye estados del optimizador, por lo que no permite reanudar el entrenamiento tal cual.
- El tamaño del repositorio (7910,6 GB) hace inviable su descarga completa en la mayoría de entornos; conviene descargar solo el subdirectorio necesario.
- No se documentan idiomas soportados ni sesgos; al ser ajustes sobre Qwen3, heredan los sesgos de los modelos base, no evaluados aquí.
- Riesgo de alucinación en el razonamiento libre, mitigado parcialmente por verificadores deterministas en las tareas de entrenamiento, pero no garantizado fuera de ellas.
- La licencia Apache 2.0 permite uso comercial, pero los modelos base Qwen3 tienen sus propias condiciones que deben revisarse.

## Enlaces

- Hugging Face: https://huggingface.co/amphora/rlmath-agentic-grpo-checkpoints
- Harbor: https://github.com/laude-institute/harbor
- Modelo base Qwen3-4B-Thinking-2507: https://huggingface.co/Qwen/Qwen3-4B-Thinking-2507
- Modelo base Qwen3-30B-A3B-Thinking-2507: https://huggingface.co/Qwen/Qwen3-30B-A3B-Thinking-2507
- Modelo base Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
