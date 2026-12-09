# agurung/cobalt-seeded-rl-base-ramp25-stoppen-gen4k-ep2-ncp5-base-q4v3

## Resumen

`cobalt-seeded-rl-base-ramp25-stoppen-gen4k-ep2-ncp5-base-q4v3` es un checkpoint de aprendizaje por refuerzo (RL) sobre Qwen3-4B-Instruct-2507, publicado por el usuario agurung en Hugging Face. No se trata de un modelo nuevo entrenado desde cero, sino de un ajuste fino con GRPO (Group Relative Policy Optimization) mediante OpenRLHF, aplicado directamente sobre el modelo base sin una fase previa de SFT (supervised fine-tuning). El checkpoint corresponde al paso global 8 de una ejecución de RL y se presenta como el mejor de esa ejecución según la métrica pass@8.

El modelo resuelve un problema muy concreto: mejorar la capacidad de generar código correcto en problemas de programación de dificultad controlada. La señal de recompensa es binaria (1.0 si el programa generado pasa los tests del problema, 0.0 en caso contrario), por lo que el entrenamiento optimiza directamente la corrección funcional del código. El conjunto de entrenamiento se filtró a una "frontera" de dificultad: 1833 problemas de entrenamiento y 112 de validación en los que el modelo base acertaba como máximo 2 de cada 64 muestras, lo que concentra el aprendizaje en casos difíciles pero no imposibles.

Con 4.411.424.256 parámetros (aproximadamente 4,4 mil millones), el modelo hereda la arquitectura y la ventana de contexto de Qwen3-4B-Instruct-2507. Es relevante para desarrolladores e investigadores interesados en recetas de RL aplicadas a modelos pequeños para generación de código, y como ejemplo de entrenamiento con penalizaciones anti-truncamiento (estilo ProRL) y penalización DAPO por respuestas demasiado largas. Su licencia y los idiomas soportados no están declarados en la información disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-4B-Instruct-2507) |
| Parámetros totales | 4.411.424.256 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (heredada del modelo base Qwen3-4B-Instruct-2507) |
| Tipos de cuantización | no disponible (el repo contiene safetensors; el sufijo del nombre "q4v3" no se documenta como cuantización) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B-Instruct-2507, un transformer decoder-only de unos 4,4 mil millones de parámetros. Sobre esa base se aplicó RL con el algoritmo GRPO implementado en OpenRLHF, con ventajas normalizadas por grupo y sin penalización KL. Un detalle relevante es que no hubo semilla de SFT: el RL se aplicó directamente al modelo base, lo que convierte este checkpoint en un experimento de RL puro sobre un modelo ya instruido.

La receta incluye varias innovaciones de shaping de recompensa. Primero, una penalización "stop-properly": las muestras truncadas reciben recompensa -1.0 en lugar de 0.0, siguiendo el enfoque anti-truncamiento de ProRL. Segundo, una penalización DAPO "overlong": las respuestas que caen en los últimos 1024 tokens antes del límite reciben una penalización aditiva que escala hasta -0.25. Los hiperparámetros principales son 8 muestras por prompt, batch de rollout y de entrenamiento de 128, máximo de 4096 tokens nuevos por rollout, 2 épocas y learning rate del actor de 1e-06 con schedule constante. El conjunto de datos es la "frontera cobalt-train ≤2/64": problemas de código en los que el modelo base resolvía como máximo 2 de 64 muestras bajo un escaneo de dureza iid_canonical@64, con 1833 problemas de entrenamiento y 112 de validación reservados.

## Capacidades

- Generación de código: capacidad central del ajuste, optimizada para producir programas que pasan tests funcionales.
- Razonamiento de tipo chain-of-thought heredado del modelo base Qwen3 (etiquetas think).
- Generación de texto general: al derivar de un modelo instruct, conserva capacidades conversacionales básicas.
- Soporte de tool calling y function calling: heredado del modelo base, no verificado específicamente en este checkpoint.
- Capacidades de agente y razonamiento multi-paso: no documentadas para este checkpoint.
- Capacidades multilingües: no documentadas; dependen del modelo base.
- Capacidades especiales: no se documentan visión, audio ni modo thinking explícito más allá de lo heredado.

## Casos de uso

- Generación de código en problemas de competición: el modelo está entrenado específicamente sobre problemas filtrados por dificultad (≤2/64 aciertos del base), por lo que es adecuado para tareas de programación algorítmica de dificultad media-alta donde se requiere corrección funcional.
- Asistente de resolución de katas y ejercicios: puede integrarse en plataformas de evaluación automática de código, ya que su señal de entrenamiento es exactamente pasar tests.
- Generación de parches y funciones con verificación por tests: en pipelines de CI, se puede usar para proponer implementaciones que luego se validan con la suite de tests del proyecto.
- Investigación en RL para código: sirve como checkpoint de referencia para reproducir o comparar recetas GRPO con penalizaciones anti-truncamiento y DAPO.
- Fine-tuning posterior: al ser un checkpoint intermedio (paso global 8), es útil como punto de partida para continuar el entrenamiento RL o para experimentos de destilación.
- Evaluación de robustez de generación de código: permite estudiar el efecto de la penalización por truncamiento en la longitud y corrección de las respuestas.
- Despliegue ligero en entornos con recursos limitados: con 4,4 mil millones de parámetros, cabe en GPUs de consumo con cuantización adecuada (aunque la cuantización no está documentada por el autor).

## Benchmarks y rendimiento

Los únicos datos publicados en la model card son las métricas de validación del propio checkpoint, sobre 112 problemas retenidos y 8 muestras por problema:

| Métrica | Valor |
|---|---|
| pass@8 (problema resuelto si alguna muestra es correcta) | 0.5818 |
| pass@1 (no sesgado; media de fracción correcta por problema) | -0.6001 |
| eval_default_pass8 | 0.5818 |

El valor de pass@1 es negativo (-0.6001), lo que indica un problema en el cálculo o en la definición de la métrica tal como se reporta; no debe interpretarse como una tasa de acierto. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: con 4,4 mil millones de parámetros, en FP16 se requieren aproximadamente 8,8 GB solo para pesos, más overhead de activaciones y KV cache; en cuantización de 8 bits, unos 4,5 GB; en 4 bits, unos 2,5-3 GB. La cuantización no está documentada por el autor.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 para FP16 sin problemas; RTX 3090/4090 o GPUs con 12-16 GB para cuantización de 8 bits.
- Cabe en GPU de consumo: sí, en RTX 3090, RTX 4090, RTX 4080 y similares con cuantización; en FP16 requiere al menos 12-16 GB.
- Opciones de despliegue: transformers (carga directa), vLLM (`vllm serve ... --revision main`), TGI (tag text-generation-inference presente en el repo), llama.cpp/Ollama si se generan pesos GGUF (no incluidos en el repo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (cobalt-seeded-rl...) | 4,41 B | no disponible | RL GRPO sobre Qwen3-4B para código | no disponible | Hugging Face, 15 descargas |
| Qwen/Qwen3-4B-Instruct-2507 | ~4 B | no disponible | Modelo instruct general | no disponible en la información | Hugging Face, ampliamente usado |
| Qwen2.5-Coder-3B / 7B | 3 B / 7 B | no disponible | Código, SFT + RL | no disponible en la información | Hugging Face |
| DeepSeek-Coder-V2-Lite | 16 B (MoE, 2,4 B activos) | no disponible | Código | no disponible en la información | Hugging Face |

La comparación cuantitativa de rendimiento no está disponible: el autor solo reporta pass@8 = 0.5818 sobre su propio conjunto de validación de 112 problemas, sin comparación con las alternativas.

## Limitaciones y advertencias

- Checkpoint intermedio: corresponde al paso global 8 de una ejecución RL; no es un modelo final pulido y puede presentar inestabilidad en tareas fuera del dominio de código.
- pass@1 reportado como -0.6001: el valor es incoherente como tasa de acierto y sugiere un error de definición o de cálculo; no debe usarse como referencia de calidad.
- Entrenamiento sin semilla SFT: el RL aplicado directamente sobre el base puede degradar capacidades conversacionales o de instrucción fuera del dominio de código.
- Sesgo de dominio: el entrenamiento se limita a problemas de código de la frontera ≤2/64, por lo que el rendimiento en otras tareas no está garantizado.
- Licencia no declarada: no se puede confirmar el uso comercial; es imprescindible verificar la licencia del modelo base Qwen3-4B-Instruct-2507 antes de desplegar.
- Idiomas no declarados: el soporte multilingüe depende del modelo base y no está validado en este checkpoint.
- Riesgo de alucinación: como todo modelo generativo, puede producir código sintácticamente plausible pero funcionalmente incorrecto; la validación con tests es obligatoria en producción.
- Longitud de contexto no documentada en esta ficha: debe consultarse la del modelo base.
- El sufijo "q4v3" del nombre no está documentado como cuantización; no asumir que los pesos son de 4 bits.
- Solo 15 descargas y 0 likes: modelo de nicho, sin validación comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/agurung/cobalt-seeded-rl-base-ramp25-stoppen-gen4k-ep2-ncp5-base-q4v3
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- OpenRLHF (framework de entrenamiento): https://github.com/OpenRLHF/OpenRLHF
- Weights & Biases: proyecto `eaiexp-paper-final`, run `seeded_rl_base_ramp25_stoppen_gen4k-ep2-ncp5_base_q4v3` (no se proporciona URL directa)
