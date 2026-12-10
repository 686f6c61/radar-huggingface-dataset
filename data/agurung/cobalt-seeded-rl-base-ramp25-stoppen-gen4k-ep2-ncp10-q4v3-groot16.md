# agurung/cobalt-seeded-rl-base-ramp25-stoppen-gen4k-ep2-ncp10-q4v3-groot16

## Resumen

Este repositorio contiene un checkpoint de aprendizaje por refuerzo (RL) obtenido mediante GRPO con OpenRLHF sobre el modelo base Qwen/Qwen3-4B-Instruct-2507. Lo desarrolla el usuario agurung y su función es servir como artefacto experimental de un run de RL orientado a generación de código, sin una semilla de SFT intermedia: el RL se aplica directamente sobre el modelo base. El checkpoint corresponde al paso global 16 del run `seeded_rl_base_ramp25_stoppen_gen4k_ep2_ncp10_q4v3_groot16` y fue seleccionado como el mejor por pass@8 dentro de ese run.

El modelo conserva la arquitectura del Qwen3-4B original (transformer denso de 4.411.424.256 parámetros según los pesos en safetensors) y una ventana de contexto heredada del modelo base. Su relevancia es acotada: se trata de un checkpoint de investigación con métricas de validación muy modestas (pass@8 = 0,1244 sobre un conjunto de validación de 112 problemas de código de dificultad controlada), útil para reproducir experimentos de RL y analizar dinámicas de entrenamiento, no como modelo de propósito general.

El nombre del repositorio codifica la configuración del run: rampa de penalización, stop-properly, generación de 4096 tokens, 2 episodios, penalización de longitud, cuantización v3 y un identificador de configuración. No se dispone de información sobre licencia ni sobre idiomas declarados en los metadatos del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivada de Qwen3-4B-Instruct-2507); detalles internos no disponibles en la información proporcionada |
| Parametros totales | 4.411.424.256 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la información proporcionada (heredada del modelo base Qwen3-4B-Instruct-2507) |
| Tipos de cuantizacion | No se publican artefactos cuantizados en el repositorio; pesos en safetensors en precisión original (el run usa un identificador «q4v3», pero no se documenta como cuantización de pesos publicada) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del Qwen3-4B-Instruct-2507, un transformer denso de aproximadamente 4.400 millones de parámetros. Sobre esa base se aplicó un proceso de RL con el algoritmo GRPO implementado en OpenRLHF, con ventajas normalizadas por grupo y sin penalización KL. El entrenamiento partió directamente del modelo base, sin una fase de SFT intermedia, lo que constituye una elección metodológica deliberada del experimento.

Los datos de entrenamiento son 1.833 problemas de código del conjunto «cobalt-train ≤2/64 frontier», seleccionados porque el modelo base resolvía como máximo 2 de 64 muestras en un escaneo de dificultad iid_canonical@64. La validación se realizó sobre 112 problemas reservados. La señal de recompensa es binaria: 1,0 si el programa generado pasa los tests del problema y 0,0 en caso contrario. Se aplicaron dos mecanismos de modelado de recompensa: una penalización «stop-properly» que asigna -1,0 a las muestras truncadas, y una penalización DAPO de longitud excesiva que añade hasta -0,25 a las respuestas que caen en los últimos 1.024 tokens antes del límite. La configuración incluye 8 muestras por prompt, batch de rollout y de entrenamiento de 128, máximo de 4.096 tokens nuevos por rollout, 2 episodios y learning rate del actor de 1e-06 constante.

## Capacidades

- Generación de texto y de código en el dominio de problemas de programación competitiva o tipo test unitario.
- Razonamiento multi-paso orientado a la resolución de problemas con verificación automática.
- Aprendizaje por refuerzo con recompensa verificable (RLVR): el modelo está optimizado para producir programas que pasan tests, no para conversación general.
- Capacidades heredadas del Qwen3-4B-Instruct-2507 (instrucciones, multilingüismo, tool calling) presumiblemente presentes pero no documentadas en este checkpoint; no hay evaluación publicada al respecto.
- No se documenta soporte explícito de function calling, agentes, visión ni audio en la información del repositorio.

## Casos de uso

- Investigación en RL para código: reproducir o extender el run GRPO con OpenRLHF usando este checkpoint como punto de partida o referencia de paso 16, comparando la curva de pass@8 frente al modelo base.
- Estudio de dinámicas de recompensa: analizar el efecto de las penalizaciones stop-properly y DAPO sobrelong en el comportamiento de truncamiento y longitud de las respuestas generadas.
- Generación de código en dominios acotados: emplear el modelo para producir candidatos de solución en problemas con tests unitarios disponibles, filtrando por ejecución de tests en lugar de confiar en la salida directa.
- Evaluación de técnicas de decodificación: al ser un checkpoint intermedio con pass@1 negativo (-0,4273), sirve para estudiar cómo distintas estrategias de muestreo (temperatura, best-of-n) afectan a la tasa de acierto.
- Baseline para comparativas de RL: utilizar el checkpoint como referencia de un run que parte del modelo base sin SFT, contrastándolo con variantes con semilla SFT.
- Análisis de robustez y alucinación en código: medir la tasa de programas sintácticamente válidos pero semánticamente incorrectos, un fenómeno relevante en modelos entrenados con recompensa binaria de tests.

## Benchmarks y rendimiento

Los únicos datos publicados son las métricas de validación del propio run, sobre 112 problemas reservados y 8 muestras por problema, con temperatura 1,0:

| Metrica | Valor |
|---|---|
| pass@1 (insesgado, media de fracción correcta por problema) | -0,4273 |
| pass@8 (problema resuelto si alguna muestra es correcta) | 0,1244 |

No se han publicado resultados en benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El valor negativo de pass@1 es coherente con una recompensa media inferior a cero debido a las penalizaciones por truncamiento (-1,0) y por longitud excesiva (hasta -0,25), y no debe interpretarse como una tasa de acierto.

## Requisitos de hardware

- VRAM estimada: en FP16/BF16, los 4.411 millones de parámetros ocupan aproximadamente 8,8 GB solo en pesos; con caché KV y overhead de ejecución, se recomienda un mínimo de 12-16 GB para contexto moderado.
- Cuantización: al no publicarse artefactos GGUF/AWQ/GPTQ, sería necesario generarlos localmente; en 4 bits los pesos bajarían a unos 2,5-3 GB, permitiendo inferencia en GPUs de consumo con 8 GB.
- GPU recomendadas: A100 40/80 GB o H100 para entrenamiento y evaluación a gran escala; RTX 4090 (24 GB) para inferencia en BF16 con margen; RTX 3090/4080 (16-24 GB) para inferencia en BF16 con contexto limitado.
- Cabe en GPU de consumo: sí, en BF16 en tarjetas de 16 GB o más; en cuantización 4 bits en tarjetas de 8 GB.
- Despliegue: transformers (carga directa con revision="main"), vLLM (`vllm serve ... --revision main`) y, previsiblemente, TGI por la compatibilidad declarada con text-generation-inference; llama.cpp/Ollama requerirían conversión a GGUF.
- Latencia y throughput: no disponibles en la información proporcionada. El tamaño del repo (26,5 GB) sugiere que puede contener múltiples revisiones o artefactos adicionales, lo que conviene verificar antes de descargar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| agurung/cobalt-seeded-rl-base-ramp25-stoppen-gen4k-ep2-ncp10-q4v3-groot16 | 4,41 B | No disponible | Checkpoint RL GRPO para código, paso 16 | No disponible | Hugging Face, 16 descargas |
| Qwen/Qwen3-4B-Instruct-2507 (modelo base) | ~4 B | No disponible en esta ficha | Modelo instructivo generalista | No disponible en esta ficha | Hugging Face, ampliamente distribuido |
| Qwen/Qwen3-4B (base sin instruct) | ~4 B | No disponible en esta ficha | Modelo base para fine-tuning | No disponible en esta ficha | Hugging Face |

La comparación cuantitativa con alternativas no es posible: no hay benchmarks comunes publicados para este checkpoint ni datos de rendimiento de los comparadores en la información proporcionada.

## Limitaciones y advertencias

- Checkpoint intermedio de un run de investigación (paso global 16 de 2 episodios): no es un modelo final ni un producto listo para producción.
- Rendimiento muy bajo en la tarea objetivo: pass@8 de 0,1244 sobre 112 problemas de validación; la mayoría de problemas no se resuelven ni con 8 muestras.
- pass@1 negativo (-0,4273) por el diseño de recompensa con penalizaciones; no debe confundirse con una tasa de error ni usarse como métrica de calidad convencional.
- Entrenado sin semilla SFT: puede haber degradado capacidades instructivas del modelo base, aunque no se documenta ninguna evaluación al respecto.
- Licencia no declarada en los metadatos: riesgo legal para uso comercial; es imprescindible verificar la licencia del modelo base Qwen3-4B-Instruct-2507 y la del propio repositorio antes de cualquier despliegue.
- Idiomas no declarados: el soporte multilingüe no está verificado en este checkpoint.
- Riesgo de alucinación en código: la recompensa binaria por tests puede favorecer soluciones que pasan casos concretos sin generalizar; se recomienda validación con tests adicionales.
- Sesgos: no se documenta ninguna evaluación de sesgos; al derivar de un modelo base entrenado con datos web, hereda los sesgos de este.
- El tamaño del repositorio (26,5 GB) para 4,41 B de parámetros sugiere artefactos adicionales o múltiples revisiones; conviene revisar el contenido antes de la descarga.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/agurung/cobalt-seeded-rl-base-ramp25-stoppen-gen4k-ep2-ncp10-q4v3-groot16
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- OpenRLHF (framework de RL utilizado): https://github.com/OpenRLHF/OpenRLHF
- Logs de entrenamiento: Weights & Biases, proyecto `eaiexp-paper-final`, run `seeded_rl_base_ramp25_stoppen_gen4k_ep2_ncp10_q4v3_groot16` (no se proporciona URL directa)
- Log local de entrenamiento: ruta `experiments/cobalt_qwen3_4b_ft/rl_runs/qwen3_4b_instruct_2507_cobalt_v1/seeded_rl_base_ramp25_stoppen_gen4k_ep2_ncp10_q4v3_groot16/openrlhf_train.log` (no accesible públicamente)
