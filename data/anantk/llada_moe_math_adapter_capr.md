# anantk/llada_moe_math_adapter_capr

## Resumen

LLaDA-MoE-7B-A1B-Instruct con adaptador CAPR para MATH-500 es un adaptador LoRA de tipo PEFT publicado por el usuario anantk, diseñado para especializar el modelo base inclusionAI/LLaDA-MoE-7B-A1B-Instruct en la resolución de problemas matemáticos del conjunto de evaluación MATH-500. No se trata de un modelo independiente: requiere cargar por separado los pesos del modelo base, que es un transformer de mezcla de expertos (MoE) con capacidad de difusión para generación de texto. El adaptador implementa el método Cached-Amortized Path Refinement (CAPR), presentado en el artículo *Read the Trace, Steer the Path: Trajectory-Aware Reinforcement Learning for Diffusion Language Models*.

El interés de esta ficha radica en que ejemplifica una línea de investigación emergente: aplicar aprendizaje por refuerzo con conciencia de trayectoria a modelos de difusión para texto, en lugar de a modelos autorregresivos convencionales. El adaptador tiene rango 128 y alpha 64, se distribuye en BF16 y ocupa 2,5 GB en el repositorio, lo que refleja que incluye no solo los pesos LoRA sino también el tokenizador y estado auxiliar de CAPR (incluido un value head para el crítico). La licencia del adaptador es MIT, mientras que los pesos base conservan sus términos upstream (Apache-2.0 para LLaDA-MoE).

Es relevante ahora porque los modelos de difusión para lenguaje están empezando a mostrar resultados competitivos en tareas de razonamiento, y este checkpoint concreto reporta un pass@1 del 50,4 % en MATH-500 con 512 tokens generados bajo decodificación determinista de una sola pasada, lo que sitúa la investigación en un punto de interés para quienes exploran alternativas a la decodificación autorregresiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre modelo base MoE con difusión para texto (LLaDA-MoE) |
| Parametros totales | No disponible para el adaptador (el modelo base es 7B-A1B: 7B totales, 1B activos) |
| Parametros activos | 1B (heredado del modelo base MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en BF16; el base admite las cuantizaciones que soporte su implementación) |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT para el adaptador; Apache-2.0 para los pesos base LLaDA-MoE |
| Formato de pesos | safetensors (LoRA PEFT); estado auxiliar en JSON y PyTorch (.pt) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre inclusionAI/LLaDA-MoE-7B-A1B-Instruct, un modelo de mezcla de expertos con 7B parámetros totales y 1B activos, entrenado con un paradigma de difusión para generación de lenguaje en lugar de decodificación autorregresiva token a token. La adaptación CAPR (Cached-Amortized Path Refinement) introduce un esquema de aprendizaje por refuerzo con conciencia de trayectoria, pensado para mejorar la calidad de las trayectorias de denoising en modelos de difusión. El adaptador LoRA tiene rango 128 y alpha 64, guardado en BF16.

El entrenamiento se orienta específicamente a la tarea MATH-500. El repositorio incluye `capr_state.json` y `td_value_head.pt` para flujos de investigación compatibles con CAPR, aunque la evaluación estándar de una sola pasada utiliza únicamente la política LoRA, no el crítico. El protocolo de evaluación reportado en el artículo emplea decodificación de difusión de una sola ruta, temperatura 0, longitud de bloque 32 y un número de pasos de denoising igual a la mitad de la longitud de generación. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo fases adicionales de RLHF o DPO más allá del esquema RL de CAPR.

## Capacidades

- Resolución de problemas matemáticos: especializado en MATH-500, con resultados reportados de pass@1 del 41,6 % (256 tokens generados) y 50,4 % (512 tokens generados) en decodificación determinista de una sola pasada.
- Razonamiento multi-paso: el método CAPR está diseñado para refinar trayectorias de razonamiento en modelos de difusión, lo que implica capacidad de generar cadenas de pasos intermedios.
- Generación de texto mediante difusión: el modelo base emplea decodificación por denoising, no autorregresiva; el adaptador mantiene ese paradigma.
- No se documenta soporte de tool calling ni function calling en la información disponible.
- No se documenta soporte de agentes ni de razonamiento multi-turno con herramientas.
- Capacidades multilingües: limitadas al inglés según la etiqueta de idioma del repositorio.
- No se documentan capacidades de visión ni audio.

## Casos de uso

- Investigación en modelos de difusión para lenguaje: el adaptador sirve como punto de partida reproducible para estudiar cómo el RL con conciencia de trayectoria afecta a la calidad del denoising en tareas matemáticas, comparando con el modelo base sin adaptador.
- Evaluación comparativa en MATH-500: útil para reproducir los resultados del artículo y contrastar protocolos de decodificación (longitud de bloque, pasos de denoising, presupuesto de tokens) sobre el mismo checkpoint.
- Desarrollo de métodos de refinamiento de trayectorias: el estado auxiliar incluido (`capr_state.json`, `td_value_head.pt`) permite experimentar con el crítico y con flujos de arranque en caliente, siempre que se trate como warm start y no como reanudación exacta.
- Generación de soluciones matemáticas paso a paso en entornos de investigación: con 512 tokens de generación el modelo alcanza su mejor resultado reportado, adecuado para problemas que requieren cadenas de razonamiento de longitud media.
- Estudio de especialización vía LoRA en modelos MoE: el adaptador permite analizar cómo un rango 128 y alpha 64 afectan a un subconjunto de expertos del modelo base en una tarea concreta.
- Base para experimentos de decodificación especulativa o multi-rollout: el evaluador opcional de CAPR con múltiples rollouts y búsqueda utiliza un protocolo de inferencia distinto, lo que permite comparar estrategias de muestreo frente a la decodificación determinista.

## Benchmarks y rendimiento

Resultados reportados en el artículo para este checkpoint, bajo decodificación de difusión de una sola ruta, temperatura 0, longitud de bloque 32 y pasos de denoising iguales a la mitad de la longitud de generación:

| Protocolo | 256 tokens generados | 512 tokens generados |
|---|---:|---:|
| Pass@1 determinista zero-shot (%) | 41,6 | 50,4 |

No se han publicado en la información disponible resultados comparativos con otros modelos en MMLU, HumanEval, GSM8K ni otras suites.

## Requisitos de hardware

- El adaptador LoRA en BF16 ocupa aproximadamente 2,5 GB en disco, pero la inferencia requiere cargar el modelo base completo (7B parámetros totales, 1B activos) en BF16, lo que implica del orden de 14 GB solo para los pesos base, más el adaptador y el estado de activaciones.
- GPU recomendadas: A100 o H100 para inferencia cómoda en BF16 con el modelo base completo; una RTX 4090 (24 GB) podría ser suficiente para el base en BF16 ajustado, aunque no se documenta en la información disponible.
- No se especifica si cabe en GPU de consumo con cuantización; el adaptador se distribuye en BF16 y el base admite las cuantizaciones que soporte su implementación.
- Opciones de despliegue: el repositorio indica el uso de `transformers` con `trust_remote_code=True` y `peft.PeftModel`; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, y se advierte explícitamente que `model.generate()` autorregresivo no es el protocolo de decodificación de difusión.
- Latencia y throughput: no disponibles. El coste depende del número de pasos de denoising, que en el protocolo del artículo es la mitad de la longitud de generación.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos de benchmarks de modelos comparables bajo el mismo protocolo de decodificación de difusión, por lo que la comparación cuantitativa no está disponible. Cualitativamente:

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LLaDA-MoE-7B-A1B-Instruct + CAPR (este) | 7B totales / 1B activos | No disponible | MATH-500 | MIT (adaptador) / Apache-2.0 (base) | Hugging Face |
| LLaDA-MoE-7B-A1B-Instruct (base) | 7B totales / 1B activos | No disponible | General / instruct | Apache-2.0 | Hugging Face |
| Modelos autorregresivos de 7B comparables | ~7B | Variable | General / matemáticas | Variable | Hugging Face |

No se han publicado en la información disponible resultados de benchmarks que permitan una comparación numérica fiable con alternativas.

## Limitaciones y advertencias

- No es un modelo independiente: requiere cargar el modelo base inclusionAI/LLaDA-MoE-7B-A1B-Instruct por separado; sin él, el adaptador no funciona.
- Es un checkpoint especializado en una única tarea (MATH-500), no un checkpoint multitarea de propósito general.
- Los resultados dependen del prompt, del parser, del split del dataset, del calendario de decodificación y del presupuesto de tokens; no son directamente comparables entre protocolos.
- El modelo puede producir razonamiento incorrecto y no debe usarse como autoridad no verificada en entornos de alto riesgo.
- El idioma soportado es únicamente inglés según la etiqueta del repositorio.
- `trust_remote_code=True` ejecuta la implementación del repositorio del modelo base; conviene revisar ese código y fijar una revisión auditada antes de desplegar.
- El archivo auxiliar `td_value_head.pt` es un archivo PyTorch que solo debe cargarse desde una fuente de confianza y con un cargador weights-only adecuado.
- El estado auxiliar de CAPR no constituye una reanudación exacta del entrenamiento: se excluyen particiones del optimizador, estado del scheduler/RNG, argumentos de entrenamiento serializados, logs y el snapshot grande de competencia.
- La licencia MIT del adaptador no altera los términos upstream de los pesos base (Apache-2.0 para LLaDA-MoE); para uso comercial deben revisarse ambos.

## Enlaces

- Repositorio del adaptador en Hugging Face: https://huggingface.co/anantk/llada_moe_math_adapter_capr
- Modelo base: https://huggingface.co/inclusionAI/LLaDA-MoE-7B-A1B-Instruct
- Código y evaluación de CAPR: https://github.com/infusion-zero-edit/CAPR
- Colección de checkpoints CAPR: https://huggingface.co/collections/anantk/capr-checkpoints-6a1da89dcff89db09a7400ab
