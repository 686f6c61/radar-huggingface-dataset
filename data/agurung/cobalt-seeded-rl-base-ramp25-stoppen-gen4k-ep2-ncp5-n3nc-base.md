# agurung/cobalt-seeded-rl-base-ramp25-stoppen-gen4k-ep2-ncp5-n3nc-base

## Resumen

`cobalt-seeded-rl-base-ramp25-stoppen-gen4k-ep2-ncp5-n3nc-base` es un checkpoint de aprendizaje por refuerzo (RL) publicado por el usuario agurung sobre el modelo base Qwen3-4B-Instruct-2507. No se trata de un modelo entrenado desde cero ni de un fine-tuning supervisado convencional: el autor aplica GRPO directamente sobre el modelo base, sin semilla SFT, para especializarlo en generación de código. El checkpoint corresponde al paso global 110 de la ejecución de RL homónima y se selecciona como el mejor del run según la métrica pass@8.

El modelo conserva la arquitectura transformer densa del Qwen3-4B original, con 3.973.556.832 parámetros y pesos en safetensors. La innovación no está en la arquitectura, sino en el pipeline de entrenamiento: recompensa binaria de corrección de código, penalización anti-truncamiento estilo ProRL y penalización DAPO para respuestas excesivamente largas. El entrenamiento se valida sobre un conjunto específico de problemas de código denominado "cobalt-train", con 1833 problemas de entrenamiento y 112 de validación.

Es relevante para quienes investigan RL aplicado a código y quieren reproducir o inspeccionar un checkpoint intermedio de un run GRPO con receta detallada. Su utilidad práctica en producción es limitada: es un artefacto de investigación con muy pocas descargas, sin licencia declarada y sin evaluación publicada más allá del criterio de selección interno.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3, tag `nemotron_h` en Hugging Face) |
| Parametros totales | 3.973.556.832 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del Qwen3-4B-Instruct-2507, un transformer denso de aproximadamente 4.000 millones de parámetros. Sobre esa base, el autor aplica un entrenamiento de RL con el algoritmo GRPO (Group Relative Policy Optimization) mediante OpenRLHF, sin fase de SFT previa: el RL se aplica directamente al modelo base. La recompensa es binaria y verifica corrección de código (1.0 si el programa generado pasa los tests del problema, 0.0 en caso contrario).

La receta incluye varias modificaciones destacables. Primero, una penalización por truncamiento estilo ProRL: las muestras truncadas reciben recompensa de -1.0 para evitar que el modelo aprenda a cortar respuestas. Segundo, una penalización DAPO sobrelong: las respuestas que caen en los últimos 1024 tokens antes del límite reciben una penalización aditiva que escala hasta -0.25. Los hiperparámetros son 8 muestras por prompt, batch de rollout y de entrenamiento de 128, máximo de 4096 tokens nuevos por rollout, 2 episodios, learning rate del actor de 1e-06 con schedule constante y sin penalización KL. La validación se hace a temperatura 1.0 sobre el conjunto "cobalt-train ≤2/64", formado por problemas que el modelo base resolvía como máximo en 2 de 64 muestras.

## Capacidades

- Generación de texto y código en el estilo del Qwen3-4B-Instruct-2507 subyacente.
- Resolución de problemas de programación con verificación contra tests, que es el objetivo directo del entrenamiento RL.
- Razonamiento multi-paso orientado a código, reforzado por la receta GRPO con muestreo múltiple por prompt.
- Generación de hasta 4096 tokens nuevos por respuesta, según el límite configurado en el entrenamiento.
- Soporte de tool calling y function calling: heredado del modelo base Qwen3, aunque no se documenta explícitamente en la model card.
- Capacidades multilingües: no documentadas en la información disponible; dependen del modelo base.
- Modo thinking: no documentado en la model card de este checkpoint.

## Casos de uso

- Investigación en RL para código: el checkpoint sirve para estudiar el efecto de GRPO sin SFT previo y de las penalizaciones ProRL/DAPO sobre un modelo de 4B, comparando contra el base Qwen3-4B-Instruct-2507.
- Reproducción de experimentos: la receta está detallada (hiperparámetros, recompensa, conjuntos de validación), lo que permite replicar el run o extenderlo a otros modelos base.
- Generación de código en entornos controlados: puede usarse para generar soluciones candidatas a problemas de programación que luego se validan con tests automáticos, aprovechando que fue entrenado con esa señal.
- Evaluación de robustez frente a truncamiento: útil para medir cómo afectan las penalizaciones anti-truncamiento a la longitud y calidad de las respuestas en tareas de código.
- Baseline en pipelines de comparación de checkpoints: al ser un paso intermedio (step 110) de un run, sirve como punto de referencia frente a checkpoints posteriores o anteriores.
- Fine-tuning posterior: al estar en safetensors y ser compatible con transformers, puede servir de inicialización para experimentos de RL o SFT adicionales sobre código.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que las métricas de evaluación en este checkpoint "no están disponibles en el train log" y que la única señal de selección es pass@8 sobre el conjunto de validación interno, sin cifra concreta publicada.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 8 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica, entre 10 y 12 GB según longitud de contexto.
- VRAM estimada en cuantización de 8 bits: alrededor de 4-5 GB de pesos.
- VRAM estimada en cuantización de 4 bits: alrededor de 2,5-3 GB de pesos.
- GPU recomendadas: A100, H100 o L40S para despliegue en bf16 con throughput alto; RTX 4090 y RTX 3090 suficientes para inferencia en bf16 con contexto moderado.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090, RTX 4080 y similares con al menos 12 GB de VRAM en bf16; en 4 bits, en GPUs de 8 GB.
- Opciones de despliegue: transformers (carga directa con `revision="main"`), vLLM (`vllm serve ... --revision main`), y previsiblemente llama.cpp/Ollama si se generan cuantizaciones GGUF, aunque no se publican en el repo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cobalt-seeded-rl-base (este) | 3,97 B | no disponible | GRPO sobre Qwen3-4B, sin SFT | no disponible | Hugging Face, 23 descargas |
| Qwen/Qwen3-4B-Instruct-2507 | ~4 B | no disponible | SFT + alineamiento del autor original | Apache 2.0 (según el modelo base de Qwen) | Hugging Face, ampliamente usado |
| Qwen/Qwen3-4B (base) | ~4 B | no disponible | Preentrenamiento | Apache 2.0 | Hugging Face |

La comparación directa con otros checkpoints RL de código de 4B no está disponible en la información proporcionada. Frente al Qwen3-4B-Instruct-2507, la diferencia principal es la especialización en código vía RL y la ausencia de garantías de licencia claras en este checkpoint derivado.

## Limitaciones y advertencias

- Licencia no declarada: no se puede asumir uso comercial permitido; conviene contactar con el autor o tratar el modelo como no licenciado para producción.
- Artefacto de investigación: pocas descargas (23) y un solo like, sin validación externa conocida.
- Sin métricas de evaluación publicadas: la model card no incluye cifras de pass@8 ni de benchmarks estándar, solo la afirmación de que es el mejor checkpoint del run por pass@8.
- Riesgo de sobreajuste al conjunto "cobalt-train": el entrenamiento y la validación se hacen sobre problemas filtrados por dificultad para el modelo base, lo que puede no generalizar a otros dominios de código.
- Sesgos: no documentados; hereda los del Qwen3-4B-Instruct-2507 subyacente.
- Riesgo de alucinación: presente como en cualquier LLM; la señal de recompensa binaria no elimina respuestas incorrectas en problemas fuera de distribución.
- Idiomas: no documentados; el foco del entrenamiento es código, no cobertura multilingüe.
- Contexto: no se especifica la longitud de contexto efectiva; el límite de 4096 tokens nuevos por rollout no equivale a la ventana de contexto del modelo.
- Compatibilidad: el tag `nemotron_h` en Hugging Face puede inducir a confusión sobre la arquitectura real, que es Qwen3.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/agurung/cobalt-seeded-rl-base-ramp25-stoppen-gen4k-ep2-ncp5-n3nc-base
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Repositorio OpenRLHF: https://github.com/OpenRLHF/OpenRLHF
- Weights & Biases (proyecto `eaiexp-paper-final`, run `seeded_rl_base_ramp25_stoppen_gen4k_ep2_ncp5_n3nc_base`): https://wandb.ai (ruta exacta no disponible en la información proporcionada)
- Paper de GRPO (DeepSeekMath): https://arxiv.org/abs/2402.03300
- Paper de DAPO: https://arxiv.org/abs/2503.14476
- Paper de ProRL: https://arxiv.org/abs/2504.13837
