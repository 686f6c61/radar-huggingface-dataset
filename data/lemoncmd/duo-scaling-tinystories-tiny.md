# lemoncmd/duo-scaling-tinystories-tiny

## Resumen

Duo tiny es una familia de cuatro modelos de lenguaje de difusión discreta (discrete diffusion) de tipo uniform-state, entrenados sobre el conjunto de datos TinyStories. Los desarrolla el usuario lemoncmd y su propósito no es el despliegue en producción, sino el estudio de leyes de escalado (scaling laws) en función de la fracción de datos empleada: los cuatro modelos son idénticos en arquitectura y configuración de entrenamiento y solo difieren en el tamaño de su conjunto de entrenamiento, que corresponde a subconjuntos anidados del 0,01 %, 1 %, 10 % y 100 % de los bloques de TinyStories.

La arquitectura es un backbone DiT (Diffusion Transformer) con configuración `tiny` de 33.789.010 parámetros, longitud de contexto de 1.024 tokens y tokenizador GPT-2 con vocabulario de 50.258 entradas. El algoritmo de entrenamiento es `duo_base`, que entrena difusión discreta de estado uniforme sobre la NELBO exacta con un schedule de ruido log-lineal, sin currículo ni destilación. El entrenamiento sigue en curso, con un objetivo de 1.000.000 de pasos, y el repositorio funciona como copia de seguridad de los checkpoints de la rejilla alcanzados hasta la fecha.

El interés actual del modelo es metodológico: publica la trayectoria completa de entrenamiento (checkpoints, métricas, normas de pesos, evaluaciones post-hoc de NELBO y experimentos de recuperación de tokens corruptos) para poder analizar el régimen limitado por datos de los subconjuntos pequeños. No es un modelo conversacional ni está pensado para tareas generativas de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer), difusión discreta de estado uniforme (Duo, `duo_base`) |
| Parametros totales | 33.789.010 (backbone) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | no disponible (checkpoints en bf16/PyTorch; no se publican versiones cuantizadas) |
| Idiomas soportados | no disponible (entrenado sobre TinyStories, corpus en inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | Checkpoints de PyTorch Lightning (`.ckpt`), con pesos raw, pesos EMA, estado del optimizador y estado del sampler |

## Arquitectura y entrenamiento

El modelo usa un backbone DiT con configuración `tiny` de 33.789.010 parámetros, embeddings no atados (untied), dropout de 0,1 y tokenizador GPT-2. El algoritmo `duo_base` entrena difusión discreta de estado uniforme sobre la NELBO exacta con un schedule de ruido log-lineal, sin currículo ni destilación. La optimización emplea AdamW con learning rate 3e-4 constante tras 2.500 pasos de warm-up, weight decay 0, gradient clipping de 1,0, EMA con decay 0,9999 y precisión mixta bf16, con batch global de 512 secuencias de 1.024 tokens y semilla 1.

Los datos proceden de TinyStories (revisión `f54c09fd`), tokenizados con GPT-2 y empaquetados en bloques de 1.024 tokens: 462.709 bloques de entrenamiento (~474 M tokens) y 4.647 de validación. La fracción *f* usa los primeros `floor(f × N + 0,5)` bloques de una permutación fija (semilla 20250927), de modo que los subconjuntos son anidados. El orden de los datos depende solo del paso del optimizador, no del layout de GPUs. En el caso de *f* = 0,0001 (46 bloques, menos de un batch global), las pasadas completas sobre el subconjunto se encadenan de extremo a extremo, de forma que cada paso contiene cada bloque entre 10 y 13 veces. El código es una versión modificada de `s-sahoo/duo` (rama de estudio de escalado).

## Capacidades

- Modelado de lenguaje sobre texto narrativo sencillo (TinyStories) mediante difusión discreta.
- Generación de texto por muestreo ancestral desde ruido uniforme.
- Recuperación de tokens corruptos (corrupt-token recovery) evaluada a tiempos t = 0,25, 0,5 y 0,75.
- Evaluación de verosimilitud (NELBO) con pesos EMA sobre el conjunto de validación.
- No dispone de tool calling ni function calling.
- No dispone de modo agente ni de razonamiento multi-paso.
- Capacidades multilingües: no disponibles; el corpus es en inglés.
- No dispone de visión, audio ni modo de razonamiento explícito (thinking mode).

## Casos de uso

- Estudio de leyes de escalado en régimen limitado por datos: los cuatro modelos permiten medir cómo evoluciona la NELBO de validación con los pasos de entrenamiento para fracciones de datos de 0,01 %, 1 %, 10 % y 100 %, manteniendo todo lo demás constante.
- Investigación en difusión discreta: los checkpoints permiten reproducir el muestreo ancestral y comparar la calidad de generación frente a modelos autorregresivos del mismo tamaño sobre TinyStories.
- Análisis de la dinámica de pesos: los ficheros `norms/*.jsonl` registran cada 500 pasos las normas agregadas de las matrices del camino de tokens y del camino de condicionamiento temporal, lo que permite estudiar la evolución de los pesos raw y EMA.
- Experimentos de recuperación de tokens: los datos de `eval/recovery_t<t>/` permiten analizar la entropía por token y las máscaras de acierto al restaurar bloques corruptos a distintos niveles de ruido.
- Reproducción exacta de entrenamientos: cada checkpoint incluye pesos raw, EMA, estado del optimizador y estado del bucle/sampler, de modo que se puede reanudar el entrenamiento de forma exacta desde cualquier paso publicado.
- Docencia y divulgación: el modelo, pequeño (33,8 M de parámetros) y con contexto de 1.024 tokens, sirve para ilustrar el funcionamiento de la difusión discreta sin requerir infraestructura grande.
- Análisis de subconjuntos anidados: la permutación publicada (`subsets/tinystories_train_perm_s20250927.npy`) permite reconstruir exactamente qué bloques vio cada modelo y comparar curvas de aprendizaje entre fracciones.

## Benchmarks y rendimiento

Los únicos datos publicados son la NELBO de validación (nats/token) con pesos EMA, calculada sobre los primeros 4.608 de los 4.647 bloques de validación de TinyStories con ruido fijo cada 500 pasos:

| Fraccion | Bloques de entrenamiento | Paso | Epocas | NELBO de validacion (nats/token) | Horas de entrenamiento |
|---|---|---|---|---|---|
| 0,0001 | 46 | 700.000 | 7.791.304 | 14,6061 | 105 |
| 0,01 | 4.627 | 200.000 | 22.131 | 2,2592 | 29 |
| 0,1 | 46.271 | 700.000 | 7.746 | 1,7455 | 92 |
| 1,0 | 462.709 | 700.000 | 775 | 1,7077 | 104 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el backbone tiene 33,8 M de parámetros; en bf16 ocupa aproximadamente 68 MB de pesos, y en fp32 unos 135 MB. El repositorio completo ocupa 68,5 GB porque incluye estado del optimizador y pesos EMA de todos los checkpoints.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente para cargar un checkpoint y ejecutar el sampler; no se requieren A100 ni H100 para inferencia.
- Cabe holgadamente en GPU de consumo (RTX 3060, RTX 4060, RTX 4090, etc.).
- Opciones de despliegue: al ser checkpoints de PyTorch Lightning, la carga se hace con `torch.load`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Duo tiny (este modelo) | 33,8 M | 1.024 | Difusión discreta (Duo, `duo_base`) sobre TinyStories | Apache 2.0 | Hugging Face (checkpoints) |
| s-sahoo/duo | no disponible | no disponible | Implementación de referencia de Duo | no disponible | GitHub |
| Modelos autorregresivos tipo TinyStories (GPT-nano y similares) | del orden de decenas de millones | 1.024 típicamente | Transformer autorregresivo sobre TinyStories | variable | Hugging Face |

La comparación cuantitativa con alternativas no está disponible en la información proporcionada.

## Limitaciones y advertencias

- El entrenamiento está en curso (objetivo de 1.000.000 de pasos); los checkpoints publicados son intermedios y las métricas pueden cambiar.
- El modelo está entrenado exclusivamente sobre TinyStories, un corpus de narrativa infantil en inglés; su dominio y vocabulario son muy limitados.
- No es un modelo conversacional ni de instrucciones: no hay RLHF, DPO ni ajuste por instrucciones.
- Riesgo elevado de generar texto incoherente o sin sentido fuera del dominio de TinyStories.
- Sesgos conocidos: no documentados en la información disponible; al entrenarse sobre narrativa infantil sintética, los sesgos serán los del corpus.
- El repositorio ocupa 68,5 GB por los checkpoints completos (optimizador y EMA incluidos); no es adecuado para despliegue ligero sin recortar los pesos.
- La licencia Apache 2.0 permite uso comercial, pero el modelo no está pensado para producción y no ofrece garantías de calidad.
- El idioma no está declarado formalmente en la model card; el corpus es en inglés.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lemoncmd/duo-scaling-tinystories-tiny
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
- Código base (Duo): https://github.com/s-sahoo/duo
