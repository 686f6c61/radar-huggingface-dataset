# MaxMillion404/MaxGPT-Ultra-base

## Resumen
MaxGPT-Ultra-base es un modelo de lenguaje de 1.093.434.922 parámetros (aproximadamente 1,09 mil millones) entrenado desde cero por Maxwell Brohm (usuario MaxMillion404 en Hugging Face). Incluye tokenizador propio, código de entrenamiento propio y 100.000 millones de tokens de preentrenamiento procesados entre el 4 y el 20 de diciembre de 2026 en un clúster universitario de investigación. Se publica bajo licencia Apache 2.0 y está orientado únicamente a inglés.

Este repositorio contiene el modelo base: los pesos en el último paso de preentrenamiento, sin ajuste conversacional. Su función es la continuación de texto; no dispone de formato de chat (la versión con ajuste conversacional está en MaxMillion404/MaxGPT-Ultra). La arquitectura tiene cuatro componentes que un cargador estándar de Llama no reconoce, por lo que el código del modelo se distribuye en el propio repositorio y requiere `trust_remote_code=True`.

Es relevante como registro honesto de lo que produce un único entrenamiento desde cero con este tamaño y presupuesto, con todas las métricas medidas por el propio autor mediante un único código de evaluación. El autor advierte explícitamente de que es un modelo pequeño que continúa texto con fluidez pero falla a menudo en hechos y números.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer de tipo GPT propia ("maxgpt"), con cuatro componentes no reconocidos por un cargador estándar de Llama; código en el repositorio (`ultra_model.py`, `modeling_maxgpt_ultra.py`) |
| Parámetros totales | 1.093.434.922 (metadatos del Hub) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (los pesos se distribuyen en float32, ~4,4 GB) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (float32) |

## Arquitectura y entrenamiento
Modelo transformer autorregresivo de 1,09 mil millones de parámetros entrenado desde cero con código y tokenizador propios. La arquitectura incorpora cuatro componentes que un cargador estándar de Llama no reconoce, lo que obliga a usar `trust_remote_code=True` o el código PyTorch incluido en el repositorio (`ultra_model.py`, que implementa el modelo completo en un único archivo, y `modeling_maxgpt_ultra.py`, que expone la misma implementación como clase de transformers). Los pesos se almacenan en float32 y ocupan aproximadamente 4,4 GB en memoria.

El preentrenamiento abarcó 100.000 millones de tokens procesados entre el 4 y el 20 de diciembre de 2026 en un clúster universitario de investigación. Las fuentes de datos declaradas son HuggingFaceTB/smollm-corpus, mlfoundations/dclm-baseline-1.0-parquet, nvidia/Nemotron-CC-v2, common-pile/stackv2_edu_filtered, HuggingFaceTB/finemath, HuggingFaceFW/finewiki, HuggingFaceTB/smoltalk2, OpenAssistant/oasst1 y OpenAssistant/oasst2. No se detalla en la información disponible si hubo fases de RLHF o DPO ni la composición porcentual del dataset. El modelo se presenta como versión base, sin ajuste conversacional.

Detalle operativo relevante: cada documento de entrenamiento iba precedido del token `<|endoftext|>` (id 0) y el tokenizador no lo añade por sí mismo, por lo que el texto de entrada debe comenzar siempre con ese token. El autor recomienda la ruta PyTorch directa con `tokenizers<1`, ya que la línea 1.x tiene una interfaz distinta que el código no utiliza.

## Capacidades
- Continuación de texto autoregresiva en inglés; el modelo no tiene formato de chat.
- Evaluación de tipo zero-shot mediante log-likelihood en tareas de comprensión del lenguaje (LAMBADA, PIQA, Winogrande, ARC-Challenge, HellaSwag).
- Capacidad aritmética y de problemas de palabras evaluada con un test aritmético propio y SVAMP.
- Generación de código evaluada con HumanEval (164 problemas, una respuesta greedy cada uno).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al inglés.
- Capacidades especiales (modo de razonamiento, visión, audio): no disponibles.

## Casos de uso
- Continuación de texto en inglés para prototipos: el modelo está diseñado explícitamente para continuar texto; se usaría como base para experimentos de completado de frases y párrafos con `do_sample=True`, temperatura y top-k.
- Estudio académico de modelos entrenados desde cero: permite reproducir y analizar un entrenamiento completo de 1,09 B de parámetros con 100.000 millones de tokens, con el código de entrenamiento y evaluación en el mismo repositorio.
- Punto de partida para ajuste fino: al ser un modelo base con licencia Apache 2.0, es adecuado como inicialización para fine-tuning supervisado, dado su tamaño manejable (4,4 GB en float32).
- Investigación sobre tokenizadores y arquitecturas propias: al incluir tokenizador y arquitectura no estándar, sirve para estudiar el impacto de decisiones de diseño no convencionales.
- Evaluación comparativa de bajo coste: el código `eval_suite.py` permite reejecutar las mismas 1.000 preguntas fijas en cinco pruebas de lenguaje, lo que facilita comparaciones reproducibles con modelos de tamaño similar.
- Inferencia en entornos con pocos recursos: con 1,09 B de parámetros y pesos de 4,4 GB en float32, cabe en una GPU de consumo para experimentación local, aunque las opciones de cuantización no están documentadas.
- Referencia educativa: el archivo `ultra_model.py` implementa todo el modelo en PyTorch plano, pensado para ser leído, por lo que es útil como material didáctico sobre implementación de transformadores.

## Benchmarks y rendimiento
Datos declarados por el autor en el model-index de la model card. Todas las métricas son autoevaluadas con `eval_suite.py` del propio repositorio, sobre 1.000 preguntas fijas en cada prueba, en modo zero-shot y puntuadas por log-likelihood; no son resultados de un leaderboard.

| Prueba | Métrica | Resultado | Verificado |
|---|---|---|---|
| LAMBADA (split test) | accuracy | 58,8 | No |
| PIQA (split validation) | accuracy normalizada por longitud | 74,4 | No |
| Winogrande (config winogrande_xl, split validation) | accuracy | 59,6 | No |
| ARC-Challenge (config ARC-Challenge, split test) | accuracy normalizada por longitud | 38,2 | No |
| HellaSwag (split validation) | accuracy normalizada por longitud | 59,9 | No |

El autor indica además que publica medias agregadas de lenguaje (las cinco pruebas anteriores), matemáticas (test aritmético propio y SVAMP) y código (HumanEval), pero en la información disponible no se incluyen esos valores agregados ni los resultados individuales de matemáticas y código. No se dispone de comparaciones con otros modelos en los datos proporcionados.

## Requisitos de hardware
- VRAM estimada: aproximadamente 4,4 GB solo para los pesos en float32; la memoria adicional para activaciones y caché KV no está documentada.
- GPU recomendadas: no disponible; no se han publicado requisitos de hardware en la información proporcionada.
- GPU de consumo: los pesos en float32 de 4,4 GB caben con holgura en tarjetas consumer con 8 GB o más de VRAM (por ejemplo, RTX 3060 Ti/3070/4060 Ti de 8 GB en adelante), siempre que la memoria de activación se mantenga baja; no hay datos oficiales de consumo real.
- Opciones de despliegue: la model card documenta dos rutas: (1) transformers 5.x con `trust_remote_code=True` y (2) PyTorch puro con `run.py`, `ultra_model.py`, `safetensors` y `tokenizers<1`. No se mencionan soporte de vLLM, llama.cpp, Ollama ni TGI, ni se distribuyen pesos GGUF.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares
No se han publicado comparativas con otros modelos en la información disponible. El autor indica que dispone de un código de evaluación común (mismo número de preguntas por prueba, misma metodología para todos los modelos) con el que compara, pero los resultados de esa comparación no forman parte de los datos proporcionados.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| MaxGPT-Ultra-base | 1.093.434.922 | No disponible | Apache 2.0 | Hugging Face |
| Modelos comparables | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias
- El propio autor se refiere a él como un modelo pequeño que, si bien continúa texto con fluidez, "a menudo se equivoca en hechos y números"; el riesgo de alucinación es alto en contenido factual.
- Solo admite inglés: no hay capacidades multilingües.
- Es un modelo base sin formato de chat: no sirve directamente para conversaciones; para ello existe la versión ajustada MaxGPT-Ultra.
- Requiere `trust_remote_code=True` o el código PyTorch del repositorio, porque la arquitectura no es compatible con el cargador estándar de Llama; esto incrementa el riesgo de ejecución de código de terceros.
- Es obligatorio empezar cada texto con `<|endoftext|>` (id 0); omitirlo degrada las salidas, ya que el tokenizador no lo añade.
- La ruta PyTorch puro necesita `tokenizers<1`; la línea 1.x no es compatible con el código incluido.
- Todas las métricas de benchmark son autoevaluadas y no verificadas, medidas con código propio del autor en 1.000 preguntas fijas; no equivalen a resultados de un leaderboard.
- No hay datos sobre sesgos conocidos, longitud de contexto, opciones de cuantización, requisitos de hardware ni rendimiento en producción.
- Licencia Apache 2.0, permisiva para uso comercial, pero no se detallan restricciones adicionales derivadas de los datasets de entrenamiento.

## Enlaces
- Modelo base en Hugging Face: https://huggingface.co/MaxMillion404/MaxGPT-Ultra-base
- Versión ajustada para chat: https://huggingface.co/MaxMillion404/MaxGPT-Ultra
- Código de evaluación del autor (`eval_suite.py`): https://huggingface.co/MaxMillion404/MaxGPT-Ultra-base/blob/main/eval_suite.py
- Repositorio del modelo para descarga local: `hf download MaxMillion404/MaxGPT-Ultra-base --local-dir MaxGPT-Ultra-base`
- Datasets declarados (referencias citadas en la model card): HuggingFaceTB/smollm-corpus, mlfoundations/dclm-baseline-1.0-parquet, nvidia/Nemotron-CC-v2, common-pile/stackv2_edu_filtered, HuggingFaceTB/finemath, HuggingFaceFW/finewiki, HuggingFaceTB/smoltalk2, OpenAssistant/oasst1, OpenAssistant/oasst2
- Papers, blogs, demos o repos adicionales: no disponible
