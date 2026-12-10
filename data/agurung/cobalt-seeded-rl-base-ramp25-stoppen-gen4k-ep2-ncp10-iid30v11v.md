# agurung/cobalt-seeded-rl-base-ramp25-stoppen-gen4k-ep2-ncp10-iid30v11v

## Resumen

cobalt-seeded-rl-base-ramp25-stoppen-gen4k-ep2-ncp10-iid30v11v es un checkpoint de aprendizaje por refuerzo (RL) derivado de Qwen/Qwen3-4B-Instruct-2507, publicado por el usuario agurung en Hugging Face. No se trata de un modelo nuevo entrenado desde cero, sino del resultado de aplicar GRPO (Group Relative Policy Optimization) mediante OpenRLHF directamente sobre el modelo base, sin una fase previa de SFT adicional. El objetivo declarado es mejorar la capacidad de generacion de codigo correcto en problemas de dificultad controlada.

El checkpoint corresponde al paso global 56 de una ejecucion de RL denominada seeded_rl_base_ramp25_stoppen_gen4k_ep2_ncp10_iid30v11v, y el autor lo identifica como el mejor hasta la fecha segun la metrica pass@8 dentro de esa ejecucion. El entrenamiento se realizo sobre un subconjunto de problemas (1833 de entrenamiento y 112 de validacion) seleccionados por ser dificiles pero no imposibles para el modelo base: aquellos en los que Qwen3-4B-Instruct-2507 resolvia como maximo 2 de 64 muestras. La senal de recompensa es binaria y se basa en la correccion del codigo generado frente a los tests del problema.

Con 4.411.424.256 parametros y un repositorio de 17,7 GB, el modelo hereda la arquitectura y la ventana de contexto de Qwen3-4B-Instruct-2507. Su relevancia es fundamentalmente experimental: documenta una receta concreta de RL para codigo (penalizacion anti-truncamiento, penalizacion DAPO por respuestas excesivamente largas, GRPO sin penalizacion KL) y sirve como referencia para quienes investigan el ajuste por refuerzo en modelos de 4B. No es un modelo de proposito general validado para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-4B-Instruct-2507) |
| Parametros totales | 4.411.424.256 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen3-4B-Instruct-2507) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible en la model card (heredados del modelo base) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen3-4B-Instruct-2507 |
| Algoritmo de entrenamiento | GRPO con OpenRLHF |
| Paso global del checkpoint | 56 |
| Tamano del repositorio | 17,7 GB |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3-4B-Instruct-2507, un transformer decoder-only denso de aproximadamente 4,4 mil millones de parametros. Sobre esa base, el autor aplica RL directo sin semilla de SFT: el punto de partida es el modelo base Qwen3-4B y el ajuste se realiza integramente con GRPO, con ventajas normalizadas por grupo y sin penalizacion KL respecto a la politica de referencia. La receta incluye dos mecanismos de modelado de recompensa destacables: una penalizacion "stop-properly" que asigna recompensa de -1,0 a las muestras truncadas (estilo ProRL, para desincentivar respuestas que agotan el limite de tokens) y una penalizacion DAPO overlong que aplica un castigo aditivo creciente hasta -0,25 a las respuestas que caen en los ultimos 1024 tokens antes del limite.

Los hiperparametros documentados son: 8 muestras por prompt, batch de rollout y de entrenamiento de 128, maximo de 4096 tokens nuevos por rollout, 2 episodios, learning rate del actor de 1e-06 con schedule constante y temperatura de muestreo 1,0 en validacion. El conjunto de datos es el "cobalt-train ≤2/64 frontier": 1833 problemas de entrenamiento y 112 de validacion retenidos, seleccionados mediante un escaneo de dureza iid_canonical@64 en el que el modelo base acertaba como maximo 2 de cada 64 muestras. La recompensa es binaria: 1,0 si el programa generado pasa los tests del problema y 0,0 en caso contrario. No se documenta el numero total de tokens de entrenamiento ni la composicion linguistica del dataset.

## Capacidades

- Generacion de codigo: capacidad central del ajuste, orientada a producir programas que superen suites de tests.
- Razonamiento paso a paso en problemas de programacion de dificultad media, heredado del modelo base instruct.
- Generacion de texto general y conversacion, al partir de un modelo instruct.
- Soporte de tool calling y function calling: no documentado en la model card; probablemente heredado del modelo base, pero no verificado para este checkpoint.
- Capacidades de agente y razonamiento multi-paso: no documentadas especificamente para este checkpoint.
- Capacidades multilingues: no documentadas; dependen del modelo base.
- Modo thinking: no documentado en la model card de este checkpoint.
- Vision y audio: no soportados (modelo exclusivamente de texto).

## Casos de uso

- Investigacion en RL para generacion de codigo: el checkpoint sirve como referencia reproducible de una receta GRPO concreta (sin KL, con penalizaciones anti-truncamiento y DAPO), util para comparar configuraciones en experimentos academicos.
- Generacion de funciones y scripts en entornos controlados: puede emplearse para producir candidatos de codigo que luego se validan con tests automatizados, aprovechando que el entrenamiento optimizo exactamente esa metrica.
- Aumento de datos para entrenamiento de modelos de codigo: generar multiples soluciones candidatas por problema (8 muestras por prompt) y filtrar por ejecucion de tests para construir datasets de alta calidad.
- Evaluacion de pipelines de RL: al estar documentados los hiperparametros y las metricas de validacion, es util como punto de comparacion al disenar nuevos experimentos de ajuste por refuerzo.
- Prototipado de asistentes de programacion en local: con 4,4B de parametros puede desplegarse en hardware de gama alta de consumo para pruebas internas, siempre con validacion humana del codigo generado.
- Reproduccion de experimentos: el autor documenta la ubicacion de los logs (Weights & Biases, proyecto eaiexp-paper-final) y la receta completa, lo que facilita replicar o extender el run en entornos de investigacion.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son las metricas de validacion internas del run, medidas sobre 112 problemas retenidos con 8 muestras por problema y temperatura 1,0:

| Metrica | Valor |
|---|---|
| pass@1 (insesgado, fraccion media de aciertos por problema) | 4,2843 |
| pass@8 (problema resuelto si alguna muestra es correcta) | 7,4901 |
| eval_default_pass8 | 7,4901 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, LiveCodeBench u otros) en la informacion disponible. Las cifras anteriores corresponden a un conjunto de validacion propio y no son comparables directamente con resultados de benchmarks publicos.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16/FP16: aproximadamente 8,8 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, entre 10 y 12 GB para secuencias moderadas.
- VRAM estimada en cuantizacion de 8 bits: en torno a 4,5-5 GB de pesos; en 4 bits, alrededor de 2,5-3 GB, aunque no se publican variantes cuantizadas oficiales y habria que generarlas.
- GPU recomendadas: A100 40/80 GB o H100 para entrenamiento y evaluacion a gran escala; L40S o RTX 6000 Ada para inferencia con buena concurrencia.
- GPU de consumo: cabe en RTX 4090 (24 GB) y RTX 3090 (24 GB) en BF16; en GPUs de 12-16 GB (RTX 4070 Ti, RTX 4080) requeriria cuantizacion o secuencias cortas.
- Opciones de despliegue: transformers (carga directa con revision="main"), vLLM (vllm serve con --revision main), y en general cualquier runtime compatible con safetensors de Qwen3; no se documentan ficheros GGUF para llama.cpp u Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cobalt-seeded-rl-base-ramp25-stoppen-gen4k-ep2-ncp10-iid30v11v | 4,41B | no disponible | RL GRPO sobre Qwen3-4B para codigo | no disponible | Hugging Face (8 descargas) |
| Qwen/Qwen3-4B-Instruct-2507 | ~4,4B | no disponible en esta ficha | Instruct generalista | Apache 2.0 (segun el modelo base; verificar) | Hugging Face, ampliamente usado |
| DeepSeek-R1-Distill-Qwen-1.5B | 1,5B | no disponible en esta ficha | RL/distilacion para razonamiento | MIT (verificar) | Hugging Face |
| Qwen2.5-Coder-3B-Instruct | ~3B | no disponible en esta ficha | Codigo instruct | Apache 2.0 (verificar) | Hugging Face |

La comparacion debe tomarse con cautela: el checkpoint de agurung es un experimento de investigacion con muy poca adopcion (8 descargas, 0 likes) y sin benchmarks publicos comparables, mientras que los modelos de Qwen y DeepSeek cuentan con evaluaciones estandar y comunidades amplias. La licencia del checkpoint no esta declarada, lo que impide confirmar si hereda los terminos del modelo base.

## Limitaciones y advertencias

- Licencia no declarada: no se especifica licencia en la model card, lo que genera incertidumbre sobre el uso comercial; habria que contactar con el autor o asumir los terminos del modelo base Qwen3-4B-Instruct-2507.
- Entrenamiento muy especializado: el RL se aplico solo sobre 1833 problemas de un subconjunto de dificultad controlada, por lo que el rendimiento en otros dominios puede degradarse respecto al modelo base.
- Riesgo de sobreajuste a la metrica de tests: la recompensa binaria por pasar tests puede incentivar soluciones que superen los casos de prueba sin ser correctas en general (reward hacking), un riesgo conocido en RL para codigo.
- Sin benchmarks estandar: no hay resultados en HumanEval, LiveCodeBench ni similares, lo que impide situar el modelo frente a alternativas consolidadas.
- Idiomas no documentados: se desconoce el comportamiento multilingue especifico de este checkpoint.
- Sesgos: no documentados; al heredar el modelo base, arrastra los sesgos de sus datos de entrenamiento.
- Alucinacion: riesgo presente como en cualquier modelo de lenguaje; en codigo se manifiesta como APIs inexistentes o logica incorrecta que puede compilar.
- Adopcion minima: con 8 descargas y 0 likes, no hay evidencia comunitaria de robustez en produccion.
- Uso recomendado: investigacion y experimentacion, no despliegue en produccion sin validacion exhaustiva.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/agurung/cobalt-seeded-rl-base-ramp25-stoppen-gen4k-ep2-ncp10-iid30v11v
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- OpenRLHF (framework de entrenamiento): https://github.com/OpenRLHF/OpenRLHF
- Weights & Biases: proyecto eaiexp-paper-final, run seeded_rl_base_ramp25_stoppen_gen4k-ep2-ncp10-iid30v11v (no se proporciona URL directa en la informacion disponible)
