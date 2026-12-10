# agurung/cobalt-seeded-rl-base-ramp25-stoppen-gen4k-ep2-ncp10-q4v3-iid16

## Resumen

El modelo `agurung/cobalt-seeded-rl-base-ramp25-stoppen-gen4k-ep2-ncp10-q4v3-iid16` es un checkpoint de aprendizaje por refuerzo (RL) construido sobre Qwen3-4B-Instruct-2507 mediante OpenRLHF y el algoritmo GRPO. Lo desarrolla el usuario agurung como parte de una línea de experimentos de RL aplicada directamente sobre el modelo base de Qwen3-4B, sin una fase previa de SFT (supervised fine-tuning). El checkpoint se guarda en el paso global 16 del run y se identifica como el mejor hasta la fecha según la métrica pass@8.

El problema que aborda es la mejora de la corrección de código generado: la señal de recompensa es binaria, 1.0 si el programa generado pasa los tests del problema y 0.0 en caso contrario. El entrenamiento se centra en un subconjunto específico denominado "cobalt-train ≤2/64 frontier", formado por problemas que el modelo base resolvía como máximo en 2 de 64 muestras, es decir, casos de dificultad alta para el modelo de partida.

Con 4.411.424.256 parámetros y una arquitectura transformer heredada de Qwen3-4B, el modelo mantiene el contexto y las capacidades del modelo base, pero incorpora ajustes de política orientados a la generación de código correcto. Es relevante para quienes investigan RL aplicado a modelos pequeños con señales de recompensa verificables, y para quienes necesitan un checkpoint de referencia con receta reproducible y métricas de evaluación detalladas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-4B-Instruct-2507) |
| Parametros totales | 4.411.424.256 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (la model card solo indica max new tokens por rollout de 4096) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (repositorio de 26.5 GB) |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura transformer decoder-only de Qwen3-4B-Instruct-2507, con 4.411.424.256 parámetros. Sobre esa base se aplica un proceso de RL con OpenRLHF y GRPO, con normalización de ventajas por grupo y sin penalización KL. El entrenamiento se realiza directamente sobre el modelo base, sin semilla de SFT. La señal de recompensa es binaria y se basa en la corrección del código: 1.0 si el programa generado supera los tests del problema, 0.0 en caso contrario.

La receta incluye dos mecanismos de shaping destacables. Por un lado, una penalización estilo ProRL para muestras truncadas, cuyo reward se fija en -1.0. Por otro, una penalización DAPO sobrelong: las respuestas que caen en los últimos 1024 tokens antes del límite reciben una penalización aditiva que escala hasta -0.25. Se muestrean 8 respuestas por prompt, con batch de rollout y de entrenamiento de 128, un máximo de 4096 tokens nuevos por rollout, 2 episodios y una tasa de aprendizaje del actor de 1e-06 con schedule constante. El conjunto de entrenamiento son 1833 problemas y el de validación 112 problemas retenidos, todos dentro de la frontera de dificultad "cobalt-train ≤2/64", definida por el hecho de que el modelo base resolvía como máximo 2 de 64 muestras en el escaneo de dureza iid_canonical@64.

## Capacidades

- Generación de texto y código, heredadas de Qwen3-4B-Instruct-2507.
- Generación de programas con verificación mediante tests, optimizada explícitamente por la señal de recompensa binaria de corrección de código.
- Razonamiento multi-paso en el dominio de resolución de problemas de programación.
- No se ha confirmado en la información disponible soporte de tool calling o function calling específico para este checkpoint.
- No se ha confirmado en la información disponible soporte de agentes ni de modo thinking.
- Capacidades multilingües: no disponible (la model card no detalla idiomas).
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Generación de código en pipelines de evaluación automática: el modelo está entrenado con recompensa binaria de corrección y puede integrarse en sistemas que ejecutan tests sobre el código generado para filtrar candidatos antes de la revisión humana.
- Investigación en RL con recompensas verificables: sirve como checkpoint de referencia para reproducir o comparar recetas GRPO con penalizaciones de truncamiento y sobrelong sobre modelos de 4B.
- Resolución de problemas de programación de dificultad alta: el entrenamiento se centra en problemas que el modelo base resolvía raramente (≤2 de 64 muestras), por lo que es adecuado para escenarios donde se busca mejorar en casos difíciles más que en tareas triviales.
- Generación de múltiples candidatos y selección por pass@k: con 8 muestras por prompt en entrenamiento, el modelo está alineado con flujos de muestreo múltiple y selección por tests.
- Fine-tuning posterior como punto de partida: al ser un checkpoint intermedio de un run de RL, puede usarse como inicialización para continuar el entrenamiento con otras señales de recompensa.
- Experimentación académica en entornos controlados: la receta, las métricas y los logs en Weights & Biases permiten auditar el proceso y comparar variantes del run.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| pass@1 (insesgado; fracción media de aciertos por problema) | -0.4173 |
| pass@8 (problema resuelto si alguna muestra es correcta) | 0.1614 |

Los valores corresponden a la validación retenida (112 problemas) con 8 muestras por problema y temperatura 1.0. El valor negativo de pass@1 es llamativo y no se explica en la model card; conviene tratarlo con cautela. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp16/bf16): aproximadamente 8.8 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica, alrededor de 10-12 GB para contextos moderados.
- VRAM estimada en cuantización de 8 bits: aproximadamente 4.4 GB para pesos.
- VRAM estimada en cuantización de 4 bits: aproximadamente 2.2-2.5 GB para pesos.
- GPU recomendadas: A100, H100 o L40S para serving en producción; RTX 4090, RTX 3090 o RTX 4080 para inferencia local en fp16.
- Cabe en GPU de consumo: sí, en tarjetas con 12 GB o más en fp16, y en tarjetas con 8 GB o más si se cuantiza.
- Opciones de despliegue: transformers (carga directa con revision="main"), vLLM (`vllm serve ... --revision main`), y previsiblemente llama.cpp u Ollama si se generan pesos GGUF, aunque no se confirma en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| agurung/cobalt-seeded-rl-base-ramp25-stoppen-gen4k-ep2-ncp10-q4v3-iid16 | 4.411.424.256 | No disponible | RL GRPO sobre Qwen3-4B para corrección de código | No disponible | Hugging Face (17 descargas) |
| Qwen/Qwen3-4B-Instruct-2507 | Aproximadamente 4B | No disponible en esta ficha | Modelo instructivo generalista | No disponible en esta ficha | Hugging Face |
| Qwen3-4B base | Aproximadamente 4B | No disponible en esta ficha | Modelo base sin instrucciones | No disponible en esta ficha | Hugging Face |

La comparación con alternativas de la misma categoría (checkpoints de RL para código sobre modelos de 4B) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- El checkpoint es el paso global 16 de un run de RL; no es un modelo final ni pulido, y su rendimiento es limitado (pass@8 de 0.1614 en validación).
- El valor de pass@1 es negativo (-0.4173), lo que sugiere un problema de cómputo o de definición de la métrica; no debe interpretarse como una tasa de acierto.
- El entrenamiento se limita a 1833 problemas de un dominio específico (frontera de dificultad ≤2/64), por lo que la generalización fuera de ese dominio no está garantizada.
- La licencia no está indicada, lo que impide confirmar si se permite uso comercial.
- No se detallan los idiomas soportados ni sesgos conocidos.
- Riesgo de alucinación: no evaluado en la información disponible; al ser un modelo de 4B, es esperable en tareas fuera de distribución.
- El uso de temperatura 1.0 en evaluación implica alta varianza en los resultados; conviene replicar las evaluaciones antes de sacar conclusiones.
- No se confirma soporte de tool calling ni de modo thinking, pese a heredar de Qwen3-4B-Instruct-2507.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/agurung/cobalt-seeded-rl-base-ramp25-stoppen-gen4k-ep2-ncp10-q4v3-iid16
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Weights & Biases: proyecto `eaiexp-paper-final`, run `seeded_rl_base_ramp25_stoppen_gen4k-ep2_ncp10_q4v3_iid16` (no se proporciona URL directa)
- OpenRLHF: no se proporciona enlace en la información disponible
- GRPO: no se proporciona enlace en la información disponible
