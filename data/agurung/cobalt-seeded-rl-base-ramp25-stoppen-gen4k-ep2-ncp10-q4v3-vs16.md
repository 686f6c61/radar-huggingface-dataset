# agurung/cobalt-seeded-rl-base-ramp25-stoppen-gen4k-ep2-ncp10-q4v3-vs16

## Resumen

El modelo `cobalt-seeded-rl-base-ramp25-stoppen-gen4k-ep2-ncp10-q4v3-vs16` es un checkpoint de aprendizaje por refuerzo (RL) publicado por el usuario agurung, derivado del modelo base Qwen3-4B-Instruct-2507 de Alibaba Qwen. No se trata de un modelo nuevo entrenado desde cero, sino de un ajuste fino mediante GRPO (Group Relative Policy Optimization) aplicado directamente sobre el modelo base, sin una fase previa de SFT, con el objetivo concreto de mejorar la capacidad de generar codigo correcto en problemas de programacion competitiva.

El checkpoint corresponde al paso global 24 de una ejecucion de RL denominada `seeded_rl_base_ramp25_stoppen_gen4k_ep2_ncp10_q4v3_vs16`, y el autor lo identifica como el mejor checkpoint de esa ejecucion segun la metrica pass@8. El entrenamiento se realizo con OpenRLHF sobre un conjunto de problemas filtrados por dificultad (la denominada frontera "cobalt-train ≤2/64"), es decir, problemas que el modelo base resolvia como maximo en 2 de 64 muestras.

Con 4.411.424.256 parametros y un repo de 17,7 GB, es un modelo de 4B de la familia Qwen3, con arquitectura transformer densa y ventana de contexto heredada del modelo base (32.768 tokens en Qwen3-4B-Instruct-2507). Su relevancia es acotada: es un artefacto de investigacion sobre RL para generacion de codigo, con metricas de validacion muy bajas, y no esta pensado como modelo de produccion generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3) |
| Parametros totales | 4.411.424.256 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens (heredada de Qwen3-4B-Instruct-2507) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; sin GGUF oficial) |
| Idiomas soportados | no disponible (heredados del modelo base, no documentados en la model card) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es la del modelo base Qwen3-4B-Instruct-2507: un transformer denso con atencion por cabezas agrupadas (GQA), embeddings rotatorios y las innovaciones propias de la familia Qwen3. El checkpoint no modifica la arquitectura, solo los pesos mediante RL. El entrenamiento se realizo con OpenRLHF aplicando GRPO con ventajas normalizadas por grupo y sin penalizacion KL, lo que permite que el modelo se aleje del base sin ancla explicita.

El conjunto de entrenamiento son 1833 problemas de codigo y 112 de validacion, seleccionados por ser dificiles pero no imposibles para el modelo base (resueltos en como maximo 2 de 64 muestras). La recompensa es binaria: 1.0 si el programa generado pasa los tests del problema, 0.0 en caso contrario. Se aplican dos tecnicas de shaping destacables: una penalizacion de "stop-properly" que asigna recompensa -1.0 a las muestras truncadas (estilo ProRL), y una penalizacion DAPO sobre los ultimos 1024 tokens antes del limite de generacion, con un incremento aditivo hasta -0.25. La configuracion usa 8 muestras por prompt, batch de rollout y de entrenamiento de 128, maximo de 4096 tokens nuevos por rollout, 2 episodios y learning rate constante de 1e-06.

## Capacidades

- Generacion de codigo en lenguajes de programacion, orientada a problemas con tests automatizados.
- Razonamiento paso a paso para resolver problemas de programacion competitiva.
- Generacion de texto general, heredada del modelo base Qwen3-4B-Instruct-2507.
- Soporte de tool calling y function calling: heredado del modelo base, aunque no validado en este checkpoint.
- Capacidades multilingues: heredadas del base, no documentadas ni evaluadas en este checkpoint.
- Modo thinking: el modelo base Qwen3 lo soporta; no se documenta si el RL preserva el comportamiento.
- No se documentan capacidades de vision ni audio.

## Casos de uso

- Investigacion en RL para generacion de codigo: sirve como punto de comparacion entre checkpoints de una misma ejecucion GRPO para estudiar la evolucion de pass@8 y el efecto del shaping de recompensas.
- Generacion de soluciones a problemas de programacion competitiva: adecuado para experimentar con problemas de dificultad media-alta donde el modelo base fallaba, aunque con tasas de exito bajas.
- Evaluacion de tecnicas anti-truncamiento: util para reproducir y analizar el efecto de las penalizaciones ProRL y DAPO sobrelong en la calidad de las respuestas.
- Baseline para ablaciones de hiperparametros de GRPO: al estar publicado el checkpoint intermedio (paso 24), permite comparar recetas con y sin penalizacion KL, con distintos batch sizes o con diferente numero de muestras por prompt.
- Generacion de codigo asistida en entornos de investigacion: integrable via vLLM o transformers para prototipos internos donde no se requiera alta fiabilidad.
- Estudio de la degradacion de modelos base tras RL: la metrica pass@1 negativa (-0.3406) lo convierte en un caso interesante para analizar como el RL con recompensa binaria puede colapsar el comportamiento del modelo.

## Benchmarks y rendimiento

Los unicos datos publicados son las metricas de validacion del propio autor en el checkpoint (112 problemas held-out, 8 muestras por problema, temperatura 1.0):

| Metrica | Valor |
|---|---|
| pass@1 (insesgado, media de fraccion correcta por problema) | -0.3406 |
| pass@8 (problema resuelto si alguna muestra es correcta) | 0.0729 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El valor negativo de pass@1 es anomalo y sugiere un problema en la metrica o en el calculo, o bien un colapso del comportamiento del modelo; no debe interpretarse como una tasa de acierto.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 9 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, 12-16 GB.
- VRAM estimada en cuantizacion 8 bits: unos 5 GB de pesos; en 4 bits, unos 3 GB, aunque no hay GGUF oficial publicado.
- GPU recomendadas: A100 40/80 GB o H100 para servicio con vLLM y lotes grandes; RTX 4090 (24 GB) o RTX 3090 (24 GB) para inferencia en bf16 con lotes pequenos.
- Cabe en GPU de consumo: si, en RTX 4090, 3090, 4080 (16 GB) y tarjetas con 12 GB o mas en cuantizacion.
- Opciones de despliegue: transformers, vLLM (comando indicado en la model card), TGI (tag `text-generation-inference`), y llama.cpp/Ollama solo si se generan conversiones GGUF propias.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cobalt-seeded-rl-base-ramp25-stoppen-gen4k-ep2-ncp10-q4v3-vs16 | 4,4B | 32.768 | RL GRPO para codigo | no disponible | Hugging Face |
| Qwen/Qwen3-4B-Instruct-2507 (base) | 4,4B | 32.768 | SFT + instruccion general | Apache 2.0 (segun el modelo base) | Hugging Face |
| Qwen/Qwen3-4B | 4,4B | 32.768 | Base preentrenado | Apache 2.0 | Hugging Face |
| DeepSeek-R1-Distill-Qwen-1.5B | 1,8B | 32.768 | Destilacion de razonamiento | MIT | Hugging Face |

La comparativa directa mas relevante es con su propio modelo base: este checkpoint sacrifica capacidades generales para intentar mejorar en un subconjunto estrecho de problemas de codigo, con resultados de validacion muy limitados. Frente a alternativas como DeepSeek-R1-Distill-Qwen, la diferencia de tamano y de proposito hace que no sean intercambiables.

## Limitaciones y advertencias

- Metricas de validacion muy bajas: pass@8 de 0.0729 sobre 112 problemas indica que el modelo resuelve menos del 8 % de los problemas dificiles en 8 intentos.
- El valor negativo de pass@1 (-0.3406) es inconsistente con una tasa de acierto y sugiere un error de calculo o un colapso del comportamiento; no debe usarse como referencia de rendimiento.
- Licencia no declarada: no se puede asumir uso comercial sin verificar la licencia del modelo base y la del autor.
- Entrenado sin SFT previo, directamente sobre el base con RL: es probable que haya degradado capacidades de instruccion y conversacion respecto al modelo Instruct original.
- Riesgo elevado de alucinacion en codigo: la recompensa binaria por tests puede favorecer soluciones que pasan casos concretos sin generalizar.
- Sesgos conocidos: no documentados; hereda los del modelo base Qwen3.
- Limitaciones de idioma: no documentadas; el entrenamiento RL se centra en problemas de codigo, probablemente en ingles.
- Es un checkpoint intermedio de investigacion (paso 24), no un modelo final pulido para produccion.
- No hay cuantizaciones oficiales publicadas; cualquier GGUF seria una conversion de terceros sin validar.
- El nombre del repo y las rutas de logs hacen referencia a experimentos internos no publicos, lo que dificulta la reproducibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/agurung/cobalt-seeded-rl-base-ramp25-stoppen-gen4k-ep2-ncp10-q4v3-vs16
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Repositorio OpenRLHF: https://github.com/OpenRLHF/OpenRLHF
- Paper de GRPO (DeepSeekMath): https://arxiv.org/abs/2402.03300
- Paper de DAPO: https://arxiv.org/abs/2503.14476
- Paper de ProRL: https://arxiv.org/abs/2505.24864
