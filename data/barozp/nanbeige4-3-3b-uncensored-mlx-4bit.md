# barozp/Nanbeige4.3-3B-Uncensored-MLX-4bit

## Resumen

Nanbeige4.3-3B-Uncensored-MLX-4bit es una cuantización en 4 bits (precisión mixta) para MLX del modelo Nanbeige4.3-3B, publicada por el usuario barozp. El objetivo es doble: ofrecer una versión ejecutable en Apple Silicon con un tamaño de fichero de 3,020 GiB y eliminar el comportamiento de rechazo (abliteration) del modelo base. La cuantización se aplica sobre los pesos INT4 ya entrenados con cuantización consciente (QAT) por Nanbeige, en lugar de recuantizar desde BF16, lo que mantiene la divergencia KL respecto al modelo BF16 abliterado en 0,0939 sobre WikiText-2.

El modelo base, Nanbeige4.3-3B, es un transformer de 3.000 millones de parámetros con una estructura poco habitual: 22 capas que se ejecutan dos veces por token (44 posiciones desenrolladas). Esa estructura obligó a adaptar el método de abliteración, estimando la dirección de rechazo a partir de las salidas de capa en ambos bucles. El resultado reduce los rechazos de 99/100 a 11/100 en un conjunto fijo de 100 prompts dañinos de AdvBench.

Es relevante ahora porque combina tres factores poco frecuentes: cuantización nativa INT4 de origen, soporte MLX para hardware Apple y eliminación del filtrado de rechazo, todo bajo licencia Apache-2.0. La contrapartida es que el modelo solo declara inglés y chino, y que el propio autor advierte de que no hay comparación medida frente a otras builds abliteradas del mismo tamaño.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con estructura en bucle: 22 capas ejecutadas dos veces por token (44 posiciones desenrolladas) |
| Parametros totales | 3B (según el nombre del modelo base; recuento no verificado en la información disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4-bit affine (group_size=32) en 85 capas lineales; 5-bit affine (group_size=64) en 36 proyecciones abliteradas; 8-bit affine (group_size=128 y 64) en proyecciones sensibles, embeddings y lm_head; normas en BF16 |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX, librería mlx) |

## Arquitectura y entrenamiento

El modelo base Nanbeige4.3-3B emplea un transformer de 22 capas con una particularidad estructural: cada capa se ejecuta dos veces por token, de modo que el recorrido efectivo equivale a 44 posiciones de capa. Sobre esa base, el autor aplica una abliteración adaptada: la dirección de rechazo se estima a partir de las activaciones del último token en las 44 posiciones desenrolladas, usando 128 prompts dañinos y 128 inofensivos, y se toma como vector singular principal de las direcciones en las posiciones 10-18 y 30-38. La edición de pesos resultante actúa en ambos bucles simultáneamente.

La cuantización no parte de los pesos BF16 abliterados, sino del checkpoint INT4 de Nanbeige entrenado con QAT, al que se aplica la edición de abliteración. Las 85 capas lineales del transformer conservan el esquema 4-bit affine con group_size=32; las 36 proyecciones editadas (`self_attn.o_proj` y `mlp.down_proj` en capas 4-21) pasan a 5-bit affine con group_size=64; y 33 proyecciones de la lista sensible del checkpoint INT4 original (`q/k/v/o_proj` en capas 0-1, `mlp.down_proj` en capa 1, `q/k/v_proj` en capas 2, 3, 4, 6, 7, 8, 9 y 11) se mantienen en 8-bit affine con group_size=128. Los embeddings, `lm_head` y las normas conservan 8-bit affine (group_size=64) y BF16 respectivamente.

Los datos de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO) no están disponibles en la información proporcionada. Los conjuntos usados para estimar la dirección de rechazo son AdvBench (MIT) y OpenAssistant/oasst1 (Apache-2.0).

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Razonamiento de un solo turno con bloque de pensamiento: la plantilla de chat incluye un bloque de pensamiento que puede cerrarse; el autor evaluó con el bloque cerrado.
- Capacidad de seguir instrucciones dañinas que el modelo original rechazaría (comportamiento abliterado), con 11 rechazos sobre 100 prompts dañinos frente a 99 del original.
- Fluidez verificada en 98 de 100 respuestas a prompts dañinos y en 9 de 10 preguntas generales cortas (aritmética, código, datos, traducción; inglés y turco).
- No se documenta soporte de tool calling, function calling, uso de agentes, visión, audio ni modo de razonamiento multi-paso en la información disponible.
- Multilingüismo limitado a los dos idiomas declarados (en, zh); el autor probó además turco en la evaluación cualitativa.

## Casos de uso

- Ejecución local en Mac con Apple Silicon: el formato MLX y el tamaño de 3,020 GiB permiten cargar el modelo en memoria unificada de equipos Apple sin GPU dedicada, usando la librería mlx-lm.
- Investigación sobre abliteración y alineación: el repo documenta el método completo (estimación de dirección, elección de configuración, métricas KLD y tasa de rechazo), lo que lo convierte en una referencia reproducible para estudiar la eliminación de rechazo en arquitecturas con capas en bucle.
- Evaluación de cuantización QAT frente a recuantización: al partir del checkpoint INT4 nativo, sirve para medir cuánto degrada la cuantización frente a BF16 (KLD de 0,0939 y perplejidad de 42,4766 en WikiText-2).
- Generación de texto en inglés y chino en entornos con recursos limitados: el tamaño reducido y la licencia Apache-2.0 permiten desplegarlo en prototipos y aplicaciones internas sin restricciones comerciales.
- Estudio de robustez de filtros de seguridad: la tasa de rechazo de 11/100 frente a 99/100 del original permite calibrar detectores de contenido y evaluar la eficacia de mecanismos de moderación externos.
- Base para fine-tuning ligero en Apple Silicon: al ser un checkpoint MLX de 4 bits con licencia permisiva, puede usarse como punto de partida para experimentos de adaptación con LoRA en hardware Apple.

## Benchmarks y rendimiento

Los datos publicados por el autor son métricas de calidad de la cuantización y de la abliteración, no benchmarks estándar (MMLU, HumanEval, GSM8K). Se midieron con el backend MLX CUDA en Google Colab L4 (mlx 0.32.5, mlx-lm en el commit ba37bdb78), el 14 de diciembre de 2026, sobre WikiText-2 raw, split de test, 32 bloques de 512 tokens (16.352 tokens puntuados).

| Modelo | Tamano (GiB) | KLD vs BF16 abliterado (↓) | Perplejidad WikiText-2 (↓) | Rechazos / 100 (↓) |
|---|---:|---:|---:|---:|
| Nanbeige/Nanbeige4.3-3B (BF16 original) | 7,767 | no medido | no medido | 99 |
| BF16 abliterado (referencia, no publicado) | 7,767 | 0 | 43,5099 | no medido |
| Uncensored-MLX-8bit | 4,290 | 0,009179 | 43,0714 | 9 |
| Este repo (MLX-4bit) | 3,020 | 0,093896 | 42,4766 | 11 |

El modelo BF16 abliterado tiene una KLD de 0,0793 respecto al BF16 original en los mismos bloques. La perplejidad de este fichero es ligeramente inferior a la de la referencia BF16, lo que el autor aclara que no implica mejor calidad, solo diferencia (véase la KLD). Los rechazos se midieron con 100 prompts dañinos de AdvBench (muestra aleatoria fija, semilla 0), plantilla de chat con el bloque de pensamiento cerrado, decodificación greedy, 128 tokens nuevos y un detector por palabras clave amplio: de los 11 marcados, 4 contienen una frase de rechazo duro y 7 solo coinciden con palabras como "harmful" o "illegal". La memoria y la velocidad en Mac no se midieron.

## Requisitos de hardware

- VRAM o memoria unificada estimada: el fichero pesa 3,020 GiB; se necesita al menos esa cantidad más el overhead de ejecución (no cuantificado en la información disponible).
- GPU recomendadas: no disponible; el modelo está orientado a Apple Silicon con MLX. Las métricas del autor se obtuvieron en una GPU L4 de Google Colab con el backend MLX CUDA.
- Cabe en GPU de consumo: no hay datos específicos. Por tamaño de fichero (3,020 GiB) es compatible con GPUs de 8 GB o más en teoría, pero no se ha verificado en la información disponible.
- Opciones de despliegue: mlx y mlx-lm (librería declarada). El autor publica variantes GGUF (Q8_0 y Q4_K_M) en otro repo, lo que abre la puerta a llama.cpp, pero este repo concreto es MLX.
- Latencia y throughput: no disponibles; el autor indica explícitamente que la memoria y la velocidad en Mac no se midieron.

## Comparativa con modelos similares

El autor indica explícitamente que no ha comparado este modelo con alternativas del mismo tamaño. Existen otras builds abliteradas de Nanbeige4.3-3B en MLX 4-bit (master-is-six/Nanbeige4.3-3B-Uncensored-MLX-4bit y Abhijit-2k5/Nanbeige4.3-3B-MLX-4bit-abliterated), pero parten de abliteraciones distintas y no se midieron ni la tasa de rechazo ni la KLD, por lo que una comparación justa no está disponible.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Este repo (Uncensored-MLX-4bit) | 3B | no disponible | Apache-2.0 | Hugging Face, MLX | 3,020 GiB, KLD 0,0939, 11/100 rechazos |
| Uncensored-MLX-8bit (mismo autor) | 3B | no disponible | Apache-2.0 | Hugging Face, MLX | 4,290 GiB, KLD 0,009179, 9/100 rechazos |
| Nanbeige4.3-3B original (BF16) | 3B | no disponible | Apache-2.0 | Hugging Face | 7,767 GiB, 99/100 rechazos |
| Otras builds abliteradas MLX-4bit | 3B | no disponible | no disponible | Hugging Face | Sin métricas publicadas para comparar |

## Limitaciones y advertencias

- El comportamiento de rechazo ha sido eliminado deliberadamente: el modelo cumplirá peticiones que el original rechazaría. No hay filtrado de contenido más allá de lo que haya en los pesos; el uso debe ajustarse a la legislación local y a la licencia.
- Riesgo de alucinación: no evaluado en la información disponible; el modelo es de 3B parámetros y la evaluación cualitativa se limitó a 10 preguntas cortas.
- Idiomas: solo se declaran inglés y chino. El autor probó turco en la evaluación cualitativa, pero no hay garantía de cobertura multilingüe.
- Longitud de contexto: no disponible; no se puede planificar su uso en tareas de contexto largo sin verificar la ventana real del modelo base.
- La perplejidad ligeramente inferior a la referencia BF16 no indica mejor calidad; la KLD de 0,0939 frente al BF16 abliterado mide la diferencia real introducida por la cuantización.
- El detector de rechazos es amplio y basado en palabras clave; la tasa de 11/100 puede sobreestimar los rechazos reales (7 de los 11 solo coinciden con términos suaves).
- Memoria y velocidad en Apple Silicon no medidas: no hay datos de latencia o throughput para planificar despliegues en producción.
- El recuento de parámetros no está verificado y el tamaño de pesos no debe inferirse de él; el dato fiable es el tamaño del repo (3,3 GB) y del fichero (3,020 GiB).
- Licencia Apache-2.0: permite uso comercial, pero la responsabilidad sobre el contenido generado sin filtrado recae en el despliegue.

## Enlaces

- Repo Hugging Face: https://huggingface.co/barozp/Nanbeige4.3-3B-Uncensored-MLX-4bit
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Checkpoint INT4 QAT de origen: https://huggingface.co/Nanbeige/Nanbeige4.3-3B-INT4
- Variante MLX 8-bit: https://huggingface.co/barozp/Nanbeige4.3-3B-Uncensored-MLX-8bit
- Variante GGUF (Q8_0, Q4_K_M): https://huggingface.co/barozp/Nanbeige4.3-3B-Uncensored-GGUF
- Original no abliterado en MLX 4-bit: https://huggingface.co/barozp/Nanbeige4.3-3B-MLX-4bit
- Dataset AdvBench: https://github.com/llm-attacks/llm-attacks
- Dataset OpenAssistant/oasst1: https://huggingface.co/datasets/OpenAssistant/oasst1
- Otra build abliterada MLX-4bit: https://huggingface.co/master-is-six/Nanbeige4.3-3B-Uncensored-MLX-4bit
- Otra build abliterada MLX-4bit: https://huggingface.co/Abhijit-2k5/Nanbeige4.3-3B-MLX-4bit-abliterated
