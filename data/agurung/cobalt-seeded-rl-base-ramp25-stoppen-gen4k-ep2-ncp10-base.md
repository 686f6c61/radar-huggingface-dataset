# agurung/cobalt-seeded-rl-base-ramp25-stoppen-gen4k-ep2-ncp10-base

## Resumen

El modelo `cobalt-seeded-rl-base-ramp25-stoppen-gen4k-ep2-ncp10-base` es un checkpoint de aprendizaje por refuerzo (RL) obtenido mediante OpenRLHF con el algoritmo GRPO sobre el modelo base `Qwen/Qwen3-4B-Instruct-2507`. Lo publica el usuario agurung en Hugging Face como parte de un experimento de investigación sobre generación de código, y representa el paso global 80 de una ejecución de RL que parte directamente del modelo base sin semilla SFT previa. Su relevancia es acotada: no es un modelo de propósito general, sino un artefacto intermedio de un pipeline de investigación orientado a la mejora de tasas de acierto en problemas de programación.

El modelo conserva la arquitectura transformer densa de Qwen3-4B, con 4.411.424.256 parámetros totales y una ventana de contexto que hereda del modelo original (no declarada explícitamente en la información disponible). El entrenamiento se realizó sobre un conjunto de 1.833 problemas de entrenamiento y 112 de validación, seleccionados por ser difíciles para el modelo base (resueltos en como máximo 2 de 64 muestras en un escaneo de dureza iid_canonical@64). La señal de recompensa es binaria: 1.0 si el programa generado pasa los tests del problema, 0.0 en caso contrario.

En el checkpoint publicado, las métricas de validación son pass@1 de 16,7068 y pass@8 de 21,3434 sobre el conjunto de validación retenido. Se trata de cifras de un subconjunto deliberadamente difícil, no comparables con benchmarks estándar como HumanEval o MBPP. El modelo tiene 11 descargas y 0 likes en el momento de redactar esta ficha, lo que refleja su carácter experimental y de nicho.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), heredada de Qwen/Qwen3-4B-Instruct-2507 |
| Parametros totales | 4.411.424.256 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Qwen3-4B) |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; cuantizaciones GGUF/AWQ no publicadas por el autor) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (libreria transformers) |
| Tamano del repositorio | 17,7 GB |
| Modelo base | Qwen/Qwen3-4B-Instruct-2507 |
| Algoritmo de entrenamiento | GRPO (OpenRLHF) |
| Revision de carga | main (modelo en la raiz del repositorio) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3-4B-Instruct-2507: un transformer denso de 4.411 millones de parámetros. El autor no modifica la arquitectura, sino que aplica un ajuste por refuerzo sobre los pesos del modelo base. El checkpoint se guarda en el paso global 80 de la ejecución de RL, identificada como `seeded_rl_base_ramp25_stoppen_gen4k_ep2_ncp10_base`, y se selecciona como el mejor del run según la métrica pass@8. Un detalle relevante es que el RL se aplica directamente al modelo base sin una semilla SFT intermedia, lo que constituye una elección de receta poco habitual y orientada a estudiar el efecto del RL puro sobre modelos instruct.

La receta de entrenamiento emplea GRPO con ventajas normalizadas por grupo y sin penalización KL. Se introducen dos mecanismos de modelado de recompensa: una penalización por truncamiento ("stop-properly") que asigna recompensa de -1.0 a las muestras truncadas, y una penalización DAPO de sobrelongitud que aplica un incremento aditivo hasta -0.25 en los últimos 1.024 tokens antes del límite. Los hiperparámetros principales son 8 muestras por prompt, batch de rollout y de entrenamiento de 128, un máximo de 4.096 tokens nuevos por rollout, 2 episodios y una tasa de aprendizaje del actor constante de 1e-06. La recompensa es puramente binaria por corrección de código contra los tests del problema, sin modelado de preferencias ni recompensa aprendida.

## Capacidades

- Generación de código: capacidad principal del ajuste, orientada a escribir programas que superen tests unitarios.
- Razonamiento de varios pasos: heredado del modelo base Qwen3-4B-Instruct-2507.
- Generación de texto general: el checkpoint conserva las capacidades del modelo instruct de partida, aunque el RL se centró en código.
- Modo thinking: el modelo base Qwen3 incorpora etiquetas think para razonamiento extendido; no se especifica si el checkpoint las preserva intactas.
- Tool calling / function calling: no documentado en la información disponible para este checkpoint; el modelo base Qwen3-4B-Instruct-2507 lo soporta, pero el ajuste RL no lo menciona.
- Soporte de agentes y multi-step reasoning: no documentado específicamente para este checkpoint.
- Capacidades multilingües: no disponibles; el autor no declara idiomas soportados.
- Visión y audio: no soportados (modelo de texto).

## Casos de uso

- Investigación en RL para código: el checkpoint sirve como punto de comparación en experimentos que estudian GRPO con recompensa binaria sobre modelos instruct, especialmente para analizar el efecto de aplicar RL sin semilla SFT. Su utilidad es reproducir o contrastar la receta descrita.
- Generación de soluciones a problemas de programación de dificultad alta: dado que se entrenó sobre el subconjunto "frontera" de problemas que el modelo base apenas resolvía, es adecuado para probar la mejora en tareas de código donde el modelo original falla sistemáticamente.
- Evaluación de estrategias anti-truncamiento: las penalizaciones stop-properly y DAPO sobrelongitud hacen del checkpoint un caso de estudio para medir cómo afectan estas técnicas a la longitud y calidad de las respuestas en generación de código.
- Baseline en pipelines de evaluación de código: puede integrarse como uno de los modelos de referencia en arneses tipo pass@k sobre conjuntos de problemas con tests, usando vLLM para servir el modelo y ejecutar las muestras.
- Estudio de la degradación o preservación de capacidades generales: al aplicar RL directo sobre el modelo instruct, resulta útil para medir si las capacidades de texto general, instrucciones y multilingüismo se mantienen o se deterioran tras el ajuste.
- Servicio experimental con vLLM: el autor documenta el despliegue mediante `vllm serve` con la revisión main, lo que permite montar un endpoint compatible con la API de OpenAI para pruebas internas de generación de código.

## Benchmarks y rendimiento

Los únicos datos publicados son las métricas de validación del propio autor sobre el conjunto retenido de 112 problemas, con 8 muestras por problema y temperatura 1.0:

| Metrica | Valor |
|---|---|
| pass@1 (insesgado, media de fraccion correcta por problema) | 16,7068 |
| pass@8 (problema resuelto si alguna muestra es correcta) | 21,3434 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, MBPP) en la información disponible, ni comparaciones con otros modelos. Las cifras anteriores corresponden a un subconjunto de problemas deliberadamente difíciles y no son comparables con evaluaciones convencionales de generación de código.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión nativa (BF16/FP16): aproximadamente 8,8 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, entre 10 y 12 GB para contextos moderados.
- Cuantización a 8 bits: alrededor de 4,5 GB de pesos, con un total estimado de 6 a 7 GB de VRAM.
- Cuantización a 4 bits: alrededor de 2,3 GB de pesos, con un total estimado de 4 a 5 GB de VRAM.
- GPU consumer: cabe en tarjetas con 12 GB o más en BF16 (RTX 3060 12 GB, RTX 4070, RTX 4080, RTX 4090); en cuantización 4 bits podría ejecutarse en GPUs de 6-8 GB, aunque no se han publicado pesos cuantizados por el autor.
- GPU de datacenter: A100, H100 y L40S son adecuadas; para servir con vLLM en producción se recomienda al menos una GPU con 16 GB o más para aprovechar el batching continuo.
- Opciones de despliegue: transformers (carga directa con `revision="main"`), vLLM (`vllm serve ... --revision main`) y TGI, dado que el repositorio incluye la etiqueta `text-generation-inference`. No se han publicado pesos GGUF, por lo que llama.cpp y Ollama requerirían conversión manual.
- Latencia y throughput: no disponibles; el autor no publica mediciones de rendimiento en inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cobalt-seeded-rl-base-ramp25-stoppen-gen4k-ep2-ncp10-base | 4,41 B | No disponible | RL GRPO para código sobre Qwen3-4B | No disponible | Hugging Face (11 descargas) |
| Qwen/Qwen3-4B-Instruct-2507 | 4,41 B | No disponible en esta ficha | Modelo instruct generalista | Apache 2.0 (según el modelo base de Qwen) | Hugging Face, ampliamente distribuido |
| Qwen/Qwen3-4B (base) | 4,41 B | No disponible en esta ficha | Modelo base sin ajuste instruct | Apache 2.0 (según el modelo base de Qwen) | Hugging Face |

La comparación con otros checkpoints de RL para código del mismo tamaño no está disponible en la información proporcionada. El modelo base Qwen3-4B-Instruct-2507 es el referente natural, ya que el checkpoint comparte arquitectura y pesos de partida; la diferencia principal es el ajuste GRPO con recompensa binaria de corrección de código.

## Limitaciones y advertencias

- Checkpoint experimental: es un artefacto intermedio de un run de investigación (paso global 80), no un modelo final pulido ni validado para producción.
- Métricas sobre un subconjunto difícil: pass@1 de 16,7 y pass@8 de 21,3 sobre 112 problemas de frontera no indican rendimiento general en generación de código ni son comparables con HumanEval o MBPP.
- Licencia no disponible: el autor no declara licencia en la información proporcionada, lo que impide confirmar si el uso comercial está permitido. El modelo base Qwen3-4B-Instruct-2507 se distribuye bajo Apache 2.0, pero la licencia del checkpoint derivado no está explicitada.
- Idiomas no declarados: no hay información sobre el soporte multilingüe tras el ajuste RL.
- Riesgo de alucinación: como todo modelo generativo de 4B parámetros, puede producir código sintácticamente plausible pero incorrecto; la recompensa binaria durante el entrenamiento no elimina este riesgo en inferencia.
- Posible degradación de capacidades generales: al aplicar RL directo sobre el modelo instruct sin semilla SFT, es plausible que capacidades ajenas a la generación de código se hayan visto afectadas; no hay evaluación publicada al respecto.
- Sin cuantizaciones oficiales: no se han publicado pesos GGUF, AWQ ni GPTQ, lo que limita el despliegue en entornos con poca VRAM sin conversión manual.
- Advertencia de truncamiento: la receta penaliza truncamientos, pero el límite de 4.096 tokens nuevos por rollout puede seguir siendo insuficiente para problemas que requieran soluciones largas.
- Trazabilidad limitada: los logs completos están en Weights & Biases (proyecto `eaiexp-paper-final`) y en rutas locales del autor, no en el repositorio de Hugging Face.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/agurung/cobalt-seeded-rl-base-ramp25-stoppen-gen4k-ep2-ncp10-base
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- OpenRLHF (framework de entrenamiento): https://github.com/OpenRLHF/OpenRLHF
- Weights & Biases: proyecto `eaiexp-paper-final`, run `seeded_rl_base_ramp25_stoppen_gen4k-ep2-ncp10_base` (enlace directo no disponible en la información proporcionada)
- vLLM (servido): https://github.com/vllm-project/vllm
