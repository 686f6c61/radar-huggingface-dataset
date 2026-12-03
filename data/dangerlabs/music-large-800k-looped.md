# DangerLabs/music-large-800k-looped

## Resumen

`DangerLabs/music-large-800k-looped` es una conversion arquitectonica del modelo `stanford-crfm/music-large-800k` (Thickstun et al., TMLR 2024) que implementa un diseno de transformer con bucles (looped transformer) sobre la base del Anticipatory Music Transformer original. El modelo lo publica DangerLabs y mantiene intactos los pesos preentrenados del modelo base, anadiendo unicamente 7.681 parametros nuevos correspondientes a las compuertas de estabilizacion entre pasadas (`LoopGate`). La arquitectura se inspira en el esquema prelude/core/coda descrito por David Louapre en su trabajo sobre transformers con bucles y en las tecnicas de compuertas por token de GLM-5.4 e Inkling 2 Mini.

El modelo resuelve un problema de eficiencia computacional: permite aumentar la profundidad efectiva de la red sin incrementar el numero de parametros almacenados. Los 36 bloques GPT-2 originales se particionan en 9 capas de prelude, 18 de core y 9 de coda. Las capas core se ejecutan de forma iterativa `num_passes` veces, de modo que con `num_passes=2` se obtienen 54 capas efectivas y con `num_passes=4` se alcanzan 90 capas efectivas, todo ello con la misma huella de pesos en VRAM.

Es relevante porque demuestra que es posible anadir computacion en tiempo de inferencia (test-time compute) a un modelo musical simbolico ya entrenado sin reentrenar desde cero. En `num_passes=1` el modelo es bit a bit identico al original, lo que garantiza compatibilidad total con el modelo base y lo convierte en un punto de partida solido para entrenamiento continuado con pasadas fijas o variables sobre corpus de musica simbolica MIDI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoopedGPT2LMHeadModel (looped_gpt2), transformer GPT-2 con particion prelude/core/coda y compuertas inter-pasada |
| Parametros totales | 780.147.201 |
| Parametros activos | No aplica (no es MoE); 7.681 parametros anadidos por LoopGate |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | No disponible (pesos en safetensors, presumiblemente bfloat16; no se documentan cuantizaciones GGUF/INT8) |
| Idiomas soportados | No disponible (modelo de musica simbolica, no de lenguaje natural) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `stanford-crfm/music-large-800k`, un Anticipatory Music Transformer de 36 capas GPT-2 con tamano oculto 1.280, 20 cabezas de atencion y vocabulario de 55.030 tokens especifico para musica simbolica (tiempo de llegada, duracion, nota y tokens de anticipacion). La conversion reorganiza esos 36 bloques en tres segmentos: un prelude de 9 capas que se ejecuta una sola vez para mapear las embeddings de control musical a representaciones internas, un core de 18 capas cuyos pesos se comparten y se ejecutan `num_passes` veces, y una coda de 9 capas que proyecta las representaciones refinadas a logits. La profundidad efectiva resultante es `18 + 18 × num_passes`.

La innovacion principal es el `LoopGate`, una compuerta escalar por token que estabiliza las activaciones entre pasadas mediante `h ← h + g · (core(h) - h)`. Existen tres modos: `gated` (por defecto, con `gate_init_bias=-2.0`), `inject` y `plain`. El modo `gated` evita el colapso de normas que sufre el bucle ingenuo: segun la model card, a lo largo de 8 pasadas el modo `plain` multiplica por 3,82 las normas ocultas (de 25,1 a 95,9, con KL de 2,25 y top-1 del 65,8%), mientras que `gated` las mantiene acotadas (33,1, KL de 0,042, top-1 del 98,1%) e `inject` converge a un punto fijo (27,3, KL de 0,0038, top-1 del 98,8%). La cache KV se gestiona con ranuras virtuales aisladas por pasada (`9 + 18 × num_passes + 9` capas), lo que garantiza que la generacion autoregresiva con cache coincida con las pasadas completas de secuencia (`max_abs_diff < 2e-5` con `num_passes=2`). El escalado de atencion por indice de capa inverso del modelo original se preserva en cada bloque preentrenado.

No se ha ejecutado entrenamiento continuado: el checkpoint es una conversion que preserva pesos, inicializada directamente desde el modelo base con los parametros de `LoopGate` recien inicializados. En `num_passes=1` el modelo es bit a bit identico al original (`max_abs_diff = 0.0`, `KL = 0.0`). No se documentan datos de entrenamiento adicionales, numero de tokens, ni procesos de RLHF o DPO.

## Capacidades

- Generacion de musica simbolica en formato MIDI: produce secuencias de tripletas (tiempo de llegada, duracion, nota) con gramatica musical valida.
- Modelado anticipatorio: la arquitectura del modelo base incorpora tokens de anticipacion que permiten condicionar la generacion sobre eventos musicales futuros, util para acompanamiento e improvisacion.
- Generacion autoregresiva con cache KV compatible con el pipeline `text-generation` de transformers.
- Profundidad efectiva variable en tiempo de inferencia: `num_passes` ajustable por llamada a `forward()` (1, 2, 3, 4, ...) para intercambiar calidad por velocidad.
- Estabilizacion configurable entre pasadas mediante tres modos de compuerta (`gated`, `inject`, `plain`).
- Soporte de entrenamiento continuado con pasadas fijas o variables sobre corpus de musica simbolica.
- No dispone de tool calling, function calling, capacidades de agente, vision, audio ni modo de razonamiento explicito.
- Capacidades multilingues no aplicables: opera sobre un vocabulario musical, no sobre lenguaje natural.

## Casos de uso

- Generacion de acompanamiento musical interactivo: el modelo puede producir pistas de acompanamiento condicionadas por eventos de anticipacion, aprovechando la arquitectura anticipatoria del modelo base para generar partes que responden a una melodia dada en tiempo real.
- Composicion asistida por ordenador: con `num_passes=2` o superior se obtiene mayor profundidad efectiva (54 capas) para generar fragmentos musicales mas coherentes estructuralmente, manteniendo la misma huella de pesos que el modelo original.
- Investigacion sobre test-time compute en musica: el modelo permite estudiar como afecta el numero de pasadas del core a la calidad musical, la coherencia armonica y la diversidad de las generaciones, con la ventaja de partir de un modelo bit a bit identico al original en `num_passes=1`.
- Generacion musical en tiempo real: segun la model card, con contexto completo de 1.024 tokens y `num_passes=2` se alcanzan 56,3 tok/s (1,88x tiempo real) y con `num_passes=4` se mantienen 34,4 tok/s (1,15x tiempo real), asumiendo unos 10 eventos MIDI por segundo (30 tok/s), lo que habilita aplicaciones de streaming musical.
- Entrenamiento continuado sobre corpus MIDI propios: el checkpoint sirve como inicializacion para fine-tuning con pasadas fijas o variables, con un coste de VRAM de entrenamiento plano de aproximadamente 6,8 GB con gradient checkpointing, lo que lo hace viable en GPUs de gama alta para consumidor.
- Prototipado de sistemas de generacion musical con presupuesto de VRAM fijo: al mantener constante la memoria de pesos entre pasadas (4.730 MB con `bs=1, seq=1024`), permite desplegar mayor profundidad efectiva en hardware limitado sin cambiar el modelo residente.
- Benchmarking de arquitecturas looped frente a transformers estandar en el dominio musical: la equivalencia exacta en `num_passes=1` y la paridad de rollouts greedy al 100% facilitan comparaciones controladas.

## Benchmarks y rendimiento

Los datos disponibles en la model card (medidos en una GPU NVIDIA GB10 con PyTorch 2.14.1+cu130 y transformers 5.5.0) son los siguientes:

| Metrica | num_passes=1 | num_passes=2 | num_passes=4 |
|---|---|---|---|
| Capas efectivas | 36 | 54 | 90 |
| Throughput generacion (bs=1, seq=1024) | No disponible | 56,3 tok/s (1,88x tiempo real) | 34,4 tok/s (1,15x tiempo real) |
| VRAM pico prefill (bs=1, seq=1024) | 4.730 MB | 4.730 MB | 4.730 MB |
| VRAM pico prefill (bs=8, seq=1024) | 5.515 MB | 5.515 MB | 5.515 MB |
| Diferencia de logits vs original | 0,00e+00 | < 2e-5 | No disponible |
| Rollout greedy exacto vs original | 100,00% | No disponible | No disponible |
| VRAM entrenamiento (bs=2, seq=1024, sin checkpointing) | 14,1 GB | No disponible | 25,8 GB |
| VRAM entrenamiento (con gradient checkpointing) | 6,84 GB | No disponible | 6,95 GB |
| Norma oculta tras 8 pasadas (modo gated) | No aplica | No aplica | 33,1 (KL 0,042, top-1 98,1%) |
| Norma oculta tras 8 pasadas (modo plain) | No aplica | No aplica | 95,9 (KL 2,25, top-1 65,8%) |

La model card indica ademas que la sobrecarga del wrapper a `num_passes=1` es del 0-2% en prefill, decode y throughput de entrenamiento respecto al `GPT2LMHeadModel` original, y que se preserva el 100% de tripletas `(tiempo, duracion, nota)` validas y el 100% de tiempos de llegada monotonos en rollouts de 126 tokens (42 eventos) para todos los valores de `p=1..4`.

No se han publicado resultados de benchmarks estandar de musica (por ejemplo, MMLU, HumanEval o GSM8K no aplican a este dominio) en la informacion disponible.

## Requisitos de hardware

- VRAM de inferencia: aproximadamente 4,7 GB en prefill con `bs=1, seq=1024` en bfloat16, constante entre `num_passes=1` y `num_passes=4`; unos 5,5 GB con `bs=8, seq=1024`.
- VRAM de entrenamiento: 14,1 GB con `bs=2, seq=1024` sin checkpointing a `p=1`, escalando a 25,8 GB a `p=4`; con gradient checkpointing se mantiene plana en 6,84-6,95 GB para `p=1..4`.
- GPU recomendadas: NVIDIA GB10 (usada en los benchmarks del autor); por huella de memoria, cabe en GPUs consumer con 8 GB o mas (por ejemplo, RTX 3060 Ti, RTX 4060 Ti, RTX 4070) para inferencia, y en GPUs con 16 GB o mas (RTX 4080, RTX 4090, A100 40 GB, H100) para entrenamiento continuado comodo.
- Cabe en GPU consumer: si, con cuantizacion o en bfloat16 para inferencia; el entrenamiento con gradient checkpointing cabe en GPUs de 8 GB.
- Opciones de despliegue: transformers con `trust_remote_code=True` (requiere el codigo personalizado `looped_gpt2`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 56,3 tok/s a `p=2` y 34,4 tok/s a `p=4` con contexto completo en `bs=1`, segun la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Profundidad efectiva | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DangerLabs/music-large-800k-looped | 780.147.201 | 1.024 | 18 + 18 × num_passes (36-90+) | Apache 2.0 | Hugging Face |
| stanford-crfm/music-large-800k | 780.139.520 | 1.024 | 36 fija | No disponible en la informacion | Hugging Face |
| Anticipatory Music Transformer (Thickstun et al.) | No disponible | No disponible | No disponible | No disponible | arXiv:2306.08620 |

La comparativa se limita al modelo base y a la publicacion original del Anticipatory Music Transformer, ya que no se dispone de datos de otros modelos looped de musica simbolica en la informacion proporcionada. Frente al modelo base, la diferencia clave es la profundidad efectiva variable con huella de pesos identica y una sobrecarga de parametros del 0,00098%.

## Limitaciones y advertencias

- El checkpoint no ha sido entrenado: es una conversion que preserva pesos con `LoopGate` recien inicializado. El rendimiento a `num_passes >= 2` esta disenado para alinearse con el modelo base, pero no se ha optimizado con entrenamiento continuado.
- En `num_passes=1` el modelo es identico al original, por lo que hereda todas sus limitaciones musicales y de sesgo.
- El modo `plain` de bucle sin compuerta provoca colapso de normas ocultas a partir de varias pasadas (3,82x a 8 pasadas, top-1 del 65,8%); debe usarse `gated` o `inject` en produccion.
- La ventana de contexto esta limitada a 1.024 tokens, lo que restringe la duracion de las piezas generadas en una sola pasada.
- No se documentan sesgos conocidos, riesgos de alucinacion musical ni evaluaciones de calidad subjetiva (por ejemplo, juicios humanos o metricas de musica como FAD) en la informacion disponible.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda verificar las condiciones del modelo base `stanford-crfm/music-large-800k`, cuya licencia no se detalla en la informacion disponible.
- Requiere `trust_remote_code=True` y la implementacion personalizada `looped_gpt2`; no hay soporte documentado en runners de inferencia estandar (vLLM, llama.cpp, Ollama, TGI), lo que limita el despliegue en produccion.
- El modelo opera sobre un vocabulario musical especifico de 55.030 tokens; no es un modelo de lenguaje natural y no debe usarse para tareas de texto, codigo o razonamiento general.
- La fecha de creacion del repositorio (2026-12-01) y las referencias a modelos como GLM-5.4 e Inkling 2 Mini deben tomarse como parte de la documentacion del autor; no se dispone de verificacion independiente de los benchmarks.

## Enlaces

- Hugging Face: https://huggingface.co/DangerLabs/music-large-800k-looped
- Modelo base: https://huggingface.co/stanford-crfm/music-large-800k
- Paper del Anticipatory Music Transformer: https://arxiv.org/abs/2306.08620
- Articulo de David Louapre sobre transformers con bucles: https://huggingface.co/spaces/dlouapre/looped-transformers
- Resultados de benchmarks completos: https://huggingface.co/DangerLabs/music-large-800k-looped/blob/main/benchmark_results.json
