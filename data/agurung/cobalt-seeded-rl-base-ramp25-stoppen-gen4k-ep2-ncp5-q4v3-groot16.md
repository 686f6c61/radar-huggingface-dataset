# agurung/cobalt-seeded-rl-base-ramp25-stoppen-gen4k-ep2-ncp5-q4v3-groot16

## Resumen

`agurung/cobalt-seeded-rl-base-ramp25-stoppen-gen4k-ep2-ncp5-q4v3-groot16` es un checkpoint de aprendizaje por refuerzo (RL) derivado de Qwen3-4B-Instruct-2507, publicado por el usuario agurung. No se trata de un modelo preentrenado desde cero ni de un ajuste supervisado convencional: es el resultado de aplicar GRPO (Group Relative Policy Optimization) directamente sobre el modelo base, sin semilla SFT, con una señal de recompensa binaria basada en la corrección del código generado. El checkpoint corresponde al paso global 24 de la ejecución de RL identificada en el nombre del repositorio.

El interés del modelo es metodológico: documenta un experimento de RL sobre tareas de generación de código en un subconjunto de dificultad controlada (la denominada frontera «cobalt-train ≤2/64», con 1833 problemas de entrenamiento y 112 de validación que el modelo base resolvía como máximo en 2 de 64 muestras). El autor reporta métricas de pass@1 y pass@8 sobre validación retenida, lo que permite evaluar el efecto del RL en un régimen de baja tasa de acierto inicial.

Con 4.411.424.256 parámetros reales según los pesos en safetensors, hereda la arquitectura y la ventana de contexto de Qwen3-4B-Instruct-2507. La licencia y los idiomas soportados no están declarados en la información disponible, y el modelo acumula 17 descargas y 0 likes en el momento de la consulta, lo que lo sitúa como un artefacto de investigación más que como un modelo listo para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-4B-Instruct-2507) |
| Parámetros totales | 4.411.424.256 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (heredada de Qwen3-4B-Instruct-2507) |
| Tipos de cuantización | no disponible (pesos publicados en safetensors; el nombre del repo incluye «q4v3», que no se documenta como cuantización de pesos) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen3-4B-Instruct-2507 |
| Librería | transformers |
| Pipeline | text-generation |
| Tamaño del repo | 17,7 GB |
| Revisión principal | `main` (modelo en la raíz del repo) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3-4B-Instruct-2507, un transformer decoder-only de aproximadamente 4,4 mil millones de parámetros. El autor no modifica la arquitectura: el checkpoint es un ajuste de los pesos mediante RL. El entrenamiento se realizó con OpenRLHF y el algoritmo GRPO, con ventajas normalizadas por grupo y sin penalización KL. Se aplicaron dos mecanismos de modelado de recompensa: una penalización «stop-properly» estilo ProRL que asigna recompensa -1,0 a las muestras truncadas, y una penalización DAPO sobre longitud excesiva que añade un término aditivo creciente hasta -0,25 en los últimos 1024 tokens antes del límite.

La señal de recompensa es puramente binaria: 1,0 si el programa generado supera los tests del problema y 0,0 en caso contrario. Los hiperparámetros documentados son 8 muestras por prompt, batch de rollout y de entrenamiento de 128, un máximo de 4096 tokens nuevos por rollout, 2 épocas, learning rate del actor de 1e-06 con schedule constante y evaluación a temperatura 1,0. El checkpoint guardado corresponde al paso global 24 y fue seleccionado como el mejor de la ejecución según pass@8. No se documenta el volumen total de tokens de entrenamiento ni la composición del dataset más allá de la frontera de dificultad descrita.

## Capacidades

- Generación de código: capacidad central del ajuste, entrenada explícitamente con recompensa de corrección frente a tests.
- Razonamiento de tipo code-generation sobre problemas de dificultad controlada (frontera ≤2/64).
- Generación de texto general, heredada del modelo base Qwen3-4B-Instruct-2507.
- Soporte de tool calling y function calling: no disponible en la información proporcionada (el modelo base Qwen3-Instruct lo soporta, pero este checkpoint no lo documenta).
- Soporte de agentes y razonamiento multi-paso: no documentado específicamente para este checkpoint.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo «thinking»: no documentado para este checkpoint.
- Visión y audio: no soportados (modelo de texto).

## Casos de uso

- Investigación en RL para código: el checkpoint sirve como punto de comparación reproducible para estudiar el efecto de GRPO con recompensa binaria sobre un modelo base sin SFT previo, usando las métricas pass@1 y pass@8 reportadas.
- Generación de funciones y fragmentos de código en entornos de evaluación controlada: adecuado para experimentos donde se dispone de tests automáticos que validan la salida, ya que el modelo fue optimizado exactamente para esa señal.
- Ajuste fino posterior como punto de partida: al ser un checkpoint intermedio de RL, puede utilizarse como inicialización para continuar el entrenamiento con más pasos o con un currículo de dificultad ampliado.
- Estudio de estabilidad del entrenamiento: los mecanismos de penalización por truncamiento y por longitud excesiva documentados permiten analizar su impacto en la calidad de las muestras generadas.
- Evaluación de técnicas anti-truncation: útil para replicar o comparar el shaping de recompensa estilo ProRL y DAPO en modelos de 4B.
- Servido con vLLM para experimentos de muestreo a temperatura 1,0: el autor documenta el comando `vllm serve` con revisión `main`, lo que facilita la evaluación a gran escala con múltiples muestras por prompt.
- Prototipado de asistentes de programación en nichos de baja frecuencia de acierto: útil para medir cuánto mejora el RL en problemas que el modelo base resolvía raramente.

## Benchmarks y rendimiento

Datos reportados por el autor en la model card, sobre validación retenida (112 problemas, 8 muestras por problema, temperatura 1,0):

| Métrica | Valor |
|---|---|
| pass@1 (insesgado, media de fracción correcta por problema) | 0,2794 |
| pass@8 (problema resuelto si alguna muestra es correcta) | 1,8061 |
| eval_default_pass8 | 1,8061 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Las cifras anteriores corresponden únicamente al conjunto de validación interno del experimento y no son directamente comparables con benchmarks públicos.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 9 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica, 12-16 GB para contextos moderados.
- VRAM estimada en cuantización de 8 bits: alrededor de 5-6 GB de pesos.
- VRAM estimada en cuantización de 4 bits: alrededor de 3-4 GB de pesos.
- GPU recomendadas: A100 40/80 GB o H100 para evaluación a gran escala con muchas muestras por prompt; RTX 4090 (24 GB) para inferencia en fp16 con contexto moderado; RTX 3090/4080 (16-24 GB) para cuantización 8 bits.
- Cabe en GPU de consumo: sí, en RTX 4090, 4080, 3090 y tarjetas con 12 GB o más en cuantización de 8 bits; en 4 bits, en GPUs de 8 GB.
- Opciones de despliegue: transformers (documentado por el autor), vLLM (`vllm serve ... --revision main`), y previsiblemente llama.cpp/Ollama/TGI si se generan pesos GGUF, aunque no se documentan en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (cobalt-seeded-rl...) | 4,41B | no disponible | RL GRPO sobre código, sin SFT | no disponible | Hugging Face, 17 descargas |
| Qwen/Qwen3-4B-Instruct-2507 (base) | ~4,4B | no disponible en esta ficha | Instruct generalista | no disponible en esta ficha | Hugging Face, ampliamente usado |
| Qwen/Qwen3-4B (base sin instruct) | ~4,4B | no disponible en esta ficha | Preentrenado | no disponible en esta ficha | Hugging Face |

La comparación cuantitativa con alternativas no está disponible: el autor solo reporta métricas internas de validación y no ofrece resultados en benchmarks públicos que permitan situar el checkpoint frente a otros modelos de 4B. Cualquier comparación de rendimiento con Qwen3-4B-Instruct-2507 u otros modelos de tamaño similar requeriría evaluaciones propias.

## Limitaciones y advertencias

- Es un checkpoint intermedio (paso global 24) de una ejecución de RL, no un modelo final pulido; su comportamiento puede ser inestable fuera del dominio de entrenamiento.
- Entrenado exclusivamente con recompensa de corrección de código sobre una frontera de dificultad estrecha (≤2/64); el rendimiento en problemas fáciles o muy difíciles no está caracterizado.
- Sin SFT previo: el autor indica que el RL se aplicó directamente sobre el modelo base, lo que puede afectar a la calidad del formato de las respuestas y a la adherencia a instrucciones.
- Riesgo de alucinación: no evaluado ni documentado; al ser un modelo de 4B, es esperable en contextos de conocimiento factual.
- Sesgos conocidos: no documentados en la información proporcionada.
- Idiomas soportados: no declarados; no se garantiza un comportamiento multilingüe adecuado.
- Licencia no disponible: no se puede confirmar el uso comercial; debe consultarse con el autor antes de cualquier despliegue en producción.
- Trazabilidad limitada: las métricas provienen de un conjunto de validación interno de 112 problemas y no de benchmarks públicos, por lo que no son directamente comparables con otros modelos.
- El nombre del repositorio incluye tokens como «q4v3» y «groot16» que no se explican en la model card; no deben interpretarse como cuantización de los pesos publicados.
- Uso previsto: investigación y experimentación; no se recomienda para producción sin una evaluación independiente y sin aclarar la licencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/agurung/cobalt-seeded-rl-base-ramp25-stoppen-gen4k-ep2-ncp5-q4v3-groot16
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- OpenRLHF (framework de entrenamiento): https://github.com/OpenRLHF/OpenRLHF
- Weights & Biases: proyecto `eaiexp-paper-final`, ejecución `seeded_rl_base_ramp25_stoppen_gen4k-ep2-ncp5_q4v3-groot16` (no se proporciona URL directa)
- Log local de entrenamiento: `experiments/cobalt_qwen3_4b_ft/rl_runs/qwen3_4b_instruct_2507_cobalt_v1/seeded_rl_base_ramp25_stoppen_gen4k_ep2_ncp5_q4v3_groot16/openrlhf_train.log` (ruta del autor, no accesible públicamente)
