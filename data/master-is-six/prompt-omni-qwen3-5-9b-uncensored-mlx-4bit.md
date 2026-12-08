# master-is-six/Prompt-Omni-Qwen3.5-9B-Uncensored-MLX-4bit

## Resumen

Prompt-Omni-Qwen3.5-9B-Uncensored-MLX-4bit es una cuantizacion de 4 bits en formato MLX del modelo Prompt-Omni-Qwen3.5-9B-Uncensored, publicado por el usuario master-is-six. El modelo base parte de la familia Qwen3.5 (arquitectura `qwen3_5`) y ha sido sometido, segun el autor, a un proceso de "abliteration" de baja distorsion combinado con un post-entrenamiento multi-etapa, cuyo objetivo es eliminar los mecanismos de rechazo del modelo original manteniendo la calidad general. Esta version concreta traslada esos pesos a un formato optimizado para Apple Silicon.

La relevancia de esta ficha es acotada: se trata de un modelo derivado, sin benchmarks publicados, sin licencia declarada y con cero descargas en el momento de la consulta. Su interes practico reside en que permite ejecutar un modelo de aproximadamente 9.400 millones de parametros en equipos con chip de Apple mediante cuantizacion afina de 4 bits (grupo de 64), con un peso total de repositorio de unos 6 GB.

La informacion disponible es escasa: la model card se limita a describir el proceso de cuantizacion y los runtimes compatibles, sin detallar datos de entrenamiento, licencia, idiomas ni resultados de evaluacion. Todo lo que no figure en la informacion proporcionada se marca como no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only, familia `qwen3_5` |
| Parametros totales | 9.409.813.744 (9,4 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX affine 4-bit, `group_size=64` |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors en formato MLX (libreria `mlx`) |
| Tamano del repositorio | 6,0 GB (5,59 GiB segun la model card) |
| Modelo base | master-is-six/Prompt-Omni-Qwen3.5-9B-Uncensored |
| Runtimes compatibles | LM Studio (backend MLX), `mlx-vlm`, `mlx-lm`, Open WebUI, Claude Code / OpenCode / SillyTavern via servidor local compatible con OpenAI |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only de la familia Qwen3.5 con 9.409.813.744 parametros. La model card no detalla la composicion del dataset de entrenamiento, el numero de tokens utilizados ni si se emplearon tecnicas de RLHF o DPO. El autor afirma que el modelo padre ha pasado por un proceso de "abliteration" de baja distorsion seguido de un post-entrenamiento multi-etapa, y que las recetas internas de entrenamiento son propietarias. No se aportan trazas ni resultados auditables en la informacion disponible.

Esta version concreta no reentrena el modelo: es una conversion de cuantizacion a 4 bits en formato MLX con cuantizacion afina por grupos de 64. El autor indica que verifico la carga y la decodificacion con `mlx` antes de subir los pesos. No se documentan innovaciones tecnicas adicionales (atencion lineal, decodificacion especulativa, modos de razonamiento explicitos) mas alla de lo que pueda heredar del modelo base, del cual no hay ficha detallada en la informacion proporcionada.

## Capacidades

- Generacion de texto autoregresiva, heredada del modelo base Qwen3.5.
- Razonamiento y conversacion multi-turno (sin datos verificables sobre calidad).
- Generacion de codigo y matematicas: no confirmado en la informacion disponible.
- Vision: el autor menciona `mlx-vlm` como runtime, lo que sugiere soporte multimodal, pero no se detalla en la model card.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Modo "uncensored": el ajuste de abliteration reduce los rechazos del modelo, lo que constituye una capacidad diferencial declarada por el autor.
- Etiquetas think: no se mencionan en la model card.

## Casos de uso

- Prototipado local en Mac con Apple Silicon: el modelo se puede cargar con `mlx-lm` o `mlx-vlm` y servir mediante un endpoint compatible con OpenAI, lo que permite integrarlo en herramientas como Open WebUI o SillyTavern sin depender de la nube.
- Asistente personal en LM Studio: al estar empaquetado en MLX 4-bit, cabe en equipos con 16-24 GB de memoria unificada y se puede usar como chatbot de escritorio.
- Investigacion sobre alineacion y abliteration: util para estudiar el efecto de la eliminacion de rechazos sobre el comportamiento del modelo en dominios sensibles, comparando con el modelo base.
- Generacion creativa sin filtros: el ajuste "uncensored" lo hace adecuado para escritura de ficcion o roleplay donde el modelo base rechazaria contenido.
- Evaluacion de cuantizacion: sirve como caso de estudio para medir la perdida de calidad de una cuantizacion MLX 4-bit frente a los pesos originales en bf16.
- Integracion en pipelines locales de agentes: mediante el servidor compatible con OpenAI se puede conectar a Claude Code u OpenCode para tareas de codigo, aunque no hay evidencia publicada de su rendimiento en ese dominio.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse integramente en local, evita el envio de datos a servicios externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni comparaciones cuantitativas con otros modelos.

## Requisitos de hardware

- VRAM/memoria unificada estimada: unos 6 GB para los pesos en 4 bits; con overhead de contexto y cache KV, entre 8 y 12 GB en funcion de la longitud de contexto.
- Hardware objetivo: Apple Silicon (serie M1, M2, M3, M4), tanto en variantes base como Pro, Max y Ultra.
- Cabe en GPU de consumo: si, en Mac con memoria unificada de 16 GB o superior. No esta pensado para GPU NVIDIA/AMD, ya que el formato MLX es especifico de Apple.
- Opciones de despliegue: `mlx-lm` (`python -m mlx_lm.server`), `mlx-vlm`, LM Studio con backend MLX, servidor local compatible con OpenAI para Open WebUI, Claude Code, OpenCode y SillyTavern.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Prompt-Omni-Qwen3.5-9B-Uncensored-MLX-4bit | 9,4 mil millones | no disponible | MLX 4-bit | no disponible | Hugging Face |
| Prompt-Omni-Qwen3.5-9B-Uncensored (base) | 9,4 mil millones | no disponible | safetensors | no disponible | Hugging Face |
| Qwen3.5-9B (familia original) | ~9 mil millones | no disponible | safetensors, GGUF | no disponible en esta ficha | Hugging Face |

No se dispone de datos de rendimiento para establecer una comparacion cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Ausencia total de benchmarks: no hay evidencia publicada de la calidad del modelo ni del impacto de la cuantizacion 4-bit sobre el rendimiento.
- Licencia no declarada: no se puede confirmar si el uso comercial esta permitido; conviene contactar con el autor antes de usarlo en produccion.
- Modelo derivado de un ajuste "uncensored": la eliminacion de rechazos puede aumentar la probabilidad de generar contenido danino, sesgado o inexacto; requiere moderacion externa en aplicaciones publicas.
- Riesgo de alucinacion: inherente a los modelos de esta escala y agravado por la falta de evaluacion.
- Idiomas no documentados: no se puede garantizar un rendimiento adecuado en castellano.
- Cuantizacion 4-bit: puede degradar tareas de razonamiento y codigo frente a los pesos originales en bf16.
- Formato MLX: solo ejecutable en Apple Silicon; no es portable a GPU NVIDIA ni a CPU generica sin conversion.
- Repositorio sin descargas ni likes y con fecha de creacion reciente: no hay comunidad ni validacion externa.
- Contexto no especificado: no se puede planificar su uso en tareas de contexto largo sin conocer la ventana real.

## Enlaces

- Hugging Face: https://huggingface.co/master-is-six/Prompt-Omni-Qwen3.5-9B-Uncensored-MLX-4bit
- Modelo base: https://huggingface.co/master-is-six/Prompt-Omni-Qwen3.5-9B-Uncensored
