# darrellbest/Qwen3.8-Flash-Next-Magma-Coder-MLX

## Resumen

Qwen3.8-Flash-Next-Magma-Coder-MLX es una cuantizacion no oficial de tipo Q4-uniform en formato MLX del modelo Qwen/Qwen3.8-Flash-Next, publicada por el usuario darrellbest. No se trata de un fine-tune ni de un modelo podado: todos los pesos proceden del modelo original y se conservan los 512 expertos enrutados de las 48 capas, ademas de la cabeza MTP (multi-token prediction). El objetivo es ofrecer una version de 4 bits calibrada especificamente para programacion y uso agentico, de modo que el modelo pueda ejecutarse en hardware Apple Silicon con memoria unificada dentro de un presupuesto de ~109 GB.

La innovacion principal de esta publicacion es el proceso de calibracion: en lugar de usar texto web generico, el autor recopilo una importance matrix (imatrix) de aproximadamente 1,5 millones de tokens compuesta por trazas de agentes de codigo, issues de SWE-bench Lite con sus parches, ejemplos de tool calling de Hermes, problemas de MATH-500 y GSM8K, y una pequena porcion de conversacion general. Esa imatrix decide que pesos conservan mas precision cuando los expertos enrutados se reducen a 4 bits, mientras el resto de la red permanece en 8 bits y los parametros de normalizacion, convoluciones y SSM se mantienen en bf16.

El modelo tiene 133.195.562.899 parametros totales y un repositorio de 107,3 GB que incluye una tabla n-gram de 29,8 GiB mapeada en memoria y una torre de vision en bf16. Es relevante ahora porque demuestra que es posible llevar un modelo de esta escala a un Mac con 115 GB de limite de working set de Metal manteniendo una divergencia KL baja (0,207 de media) frente a una referencia Q8_0, con velocidades de decodificacion de 37-57 tok/s.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE) y componentes SSM; incluye cabeza MTP y torre de vision (segun los ficheros del repo) |
| Parametros totales | 133.195.562.899 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4-uniform MLX (expertos enrutados 4-bit afines, grupo 64; resto 8-bit; normas, convs y SSM en bf16); tabla n-gram 4-bit grupo 32 |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-1.0 (Qwen Community License 1.0) |
| Formato de pesos | safetensors (layout `qwen4_exp` de mlx-serve), mas `ngram_table.bin` y `model-vision.safetensors` |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-Flash-Next emplea una arquitectura de mezcla de expertos con 512 expertos enrutados por capa a lo largo de 48 capas, combinada con componentes de tipo SSM (state space model) y una cabeza MTP para decodificacion especulativa o prediccion multi-token. La model card de esta cuantizacion confirma la presencia de parametros SSM y convs que se mantienen en bf16, y de una torre de vision separada, lo que indica capacidades multimodales en el modelo original. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en el modelo base.

Esta publicacion concreta no entrena nada: es una cuantizacion post-entrenamiento. El autor recopilo una imatrix de calibracion de unos 1,5 millones de tokens, con cada documento renderizado a traves de la plantilla de chat de Qwen3.8 (tool calls en XML, bloques `<tool_response>` y etiquetas think). La composicion fue: 40% agentico (60% trazas privadas de sesiones de agente de codigo del autor, 40% trayectorias del benchmark KannaCode), 25% codigo (issues de SWE-bench Lite con parches gold y ficheros fuente de Magma y KannaCode), 15% tool calling (hermes-function-calling-v1 de NousResearch), 15% razonamiento (MATH-500 y GSM8K) y 5% general (ultrachat_200k). Se reservo un 10% por categoria para evaluacion. La imatrix y el corpus de calibracion no se distribuyen.

## Capacidades

- Generacion de texto y razonamiento general, con modo de pensamiento (etiquetas think) segun la plantilla de chat del modelo base.
- Generacion de codigo, incluyendo resolucion de issues y parches, calibrada especificamente sobre SWE-bench Lite y codigo fuente real.
- Tool calling y function calling en formato XML, con soporte de `<tool_response>`; los smoke tests del autor verifican una llamada estructurada `get_weather` correcta.
- Uso agentico multi-paso: la calibracion incluye trayectorias de agentes de codigo, lo que orienta los pesos hacia ese tipo de flujos.
- Razonamiento matematico (calibrado con MATH-500 y GSM8K).
- Capacidades de vision: el repositorio incluye `model-vision.safetensors` en bf16, lo que sugiere soporte multimodal heredado del modelo base.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Agente de codigo autonomo en local: el modelo puede ejecutar bucles de edicion, ejecucion de tests y correccion sobre repositorios, apoyandose en su calibracion agentica y en el tool calling XML para invocar herramientas del entorno.
- Asistente de programacion en un Mac de gama alta: con ~109 GB de memoria cableada y 37-57 tok/s de decodificacion en magma-mlx, es viable como asistente interactivo de codigo sin conexion a la nube.
- Resolucion de issues estilo SWE-bench: dado un issue y un repositorio, el modelo puede proponer parches, ya que la imatrix se construyo con issues y parches gold de SWE-bench Lite.
- Automatizacion de tool calling en pipelines internos: la plantilla XML y el soporte de `--jinja` en llama-server permiten integrarlo en orquestadores de agentes que necesiten llamadas estructuradas a funciones.
- Razonamiento matematico asistido: util para tareas de resolucion de problemas paso a paso con modo de pensamiento, calibrado sobre MATH-500 y GSM8K.
- Procesamiento de documentos con componente visual: la torre de vision en bf16 permite, en principio, tareas de comprension de imagenes o capturas dentro de flujos de desarrollo (por ejemplo, interpretar errores en pantallazos), aunque la informacion disponible no detalla el alcance exacto.
- Entornos de investigacion con presupuesto de GPU limitado: la variante W4A16 del mismo autor permite desplegar en vLLM, y la GGUF Q4-uniform en llama.cpp, LM Studio u Ollama, facilitando la experimentacion reproducible con un modelo de 133B en 4 bits.

## Benchmarks y rendimiento

El autor publica metricas de divergencia KL frente a una referencia Q8_0 con su propia tabla n-gram Q8_0, sobre texto mixto de codigo, tool calls, razonamiento, agente y chat (2 fragmentos de 4.096 tokens, ~4K posiciones puntuadas):

| Build | KLD media | KLD mediana | KLD p99 | Top-1 igual | RMS Δp | Ratio PPL |
|---|---|---|---|---|---|---|
| Q4-uniform | 0,207 ± 0,011 | 0,0085 | 3,24 | 86,83 ± 0,53% | 12,23% | 0,965 |
| PerExpert (experimental) | 0,221 ± 0,012 | 0,0089 | 3,49 | 86,37 ± 0,54% | 12,72% | 1,112 |
| Per-layer mix (no publicado) | 0,262 ± 0,012 | 0,0108 | 3,82 | 85,83 ± 0,55% | 14,37% | 1,082 |

El autor advierte que dos fragmentos son una muestra pequena y que diferencias de aproximadamente una sigma son ruido. La ruta de referencia es determinista: el Q8_0 puntuado contra si mismo da KLD 0,000000 y 100% de top-1. Ademas, la tabla n-gram Q8_0 por si sola, frente a la tabla BF16 sin perdida, cuesta KLD 0,171 y 13 puntos de top-1, un efecto mayor que cualquier cuantizacion de expertos probada.

Smoke tests en una RTX PRO 6000 con llama-server y `--jinja`:
- Q4-uniform: `merge_intervals` correcto con asserts de test pasando a 57 tok/s; tool call estructurado `get_weather` correcto a 55 tok/s.
- PerExpert (contenedor Q8_0, expertos parcialmente en CPU): mismas respuestas correctas a 6-9 tok/s.

En Mac con MLX Q4-uniform y magma-mlx: prefill ~1.300 tok/s, decodificacion 37-57 tok/s, ~109 GB cableados. El mismo Mac con llama.cpp Metal sobre la GGUF: prefill 140 tok/s, decodificacion 11,4 tok/s.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria: ~109 GB cableados en Mac para la variante MLX Q4-uniform, dentro del limite de 115 GB de working set de Metal.
- GPU recomendadas: RTX PRO 6000 (probada por el autor para los smoke tests); para la variante W4A16 en vLLM se requiere hardware con suficiente memoria para 133B en 4 bits, no detallado en la informacion.
- Consumer GPU: no cabe en GPU de consumo convencionales (RTX 4090 de 24 GB, etc.) dado el tamano del modelo; requiere Apple Silicon con memoria unificada muy alta o GPUs profesionales.
- Despliegue: mlx-lm y mlx-serve (stock) y Magma (magma-mlx) para MLX; llama.cpp, LM Studio y Ollama para la GGUF; vLLM para la W4A16.
- Latencia y throughput: prefill ~1.300 tok/s y decodificacion 37-57 tok/s en Mac con magma-mlx; 55-57 tok/s en RTX PRO 6000 con llama-server para la Q4-uniform; 6-9 tok/s para la PerExpert con expertos en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-Magma-Coder-MLX (este) | 133,2B | no disponible | MLX safetensors Q4-uniform | qwen-community-1.0 | Hugging Face, 238 descargas |
| Qwen/Qwen3.8-Flash-Next (base) | 133,2B (mismo) | no disponible | bf16 original | qwen-community-1.0 | Hugging Face (oficial) |
| Qwen3.8-Flash-Next-Magma-Coder-GGUF | 133,2B | no disponible | GGUF Q4-uniform | qwen-community-1.0 | Hugging Face (mismo autor) |
| Qwen3.8-Flash-Next-Magma-Coder-W4A16 | 133,2B | no disponible | compressed-tensors W4A16 | qwen-community-1.0 | Hugging Face (mismo autor) |

La comparativa con modelos de otros desarrolladores no esta disponible en la informacion proporcionada. Las alternativas mas directas son las otras variantes de formato del mismo autor y el modelo base sin cuantizar.

## Limitaciones y advertencias

- Cuantizacion no oficial: no esta afiliada ni respaldada por Qwen ni Alibaba; el soporte y la garantia de calidad recaen en el autor de la cuantizacion.
- Perdida de calidad medible: KLD media de 0,207 y 86,83% de top-1 frente a la referencia Q8_0; la tabla n-gram Q8_0 introduce por si sola KLD 0,171 y 13 puntos de top-1, un efecto mayor que la cuantizacion de expertos.
- Muestra de evaluacion pequena: solo 2 fragmentos de 4.096 tokens; el propio autor advierte que diferencias de una sigma son ruido.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; no se han publicado evaluaciones especificas de factualidad para esta cuantizacion.
- Sesgos: no disponible; no se documentan sesgos conocidos en la informacion proporcionada.
- Idiomas: no disponible; no se especifica que idiomas estan soportados ni como afecta la calibracion (centrada en ingles tecnico) a otros idiomas.
- Licencia Qwen Community License 1.0: obliga a mantener avisos de copyright; los productos con mas de 100M de usuarios activos mensuales o 20M USD de ingresos mensuales deben mostrar el nombre del modelo; el uso como Model-as-a-Service o AI Work Assistant (asistentes de codigo u oficina) requiere licencia separada de Qwen antes de cualquier uso comercial, salvo uso puramente interno.
- Sin garantia: el software y sus salidas se proporcionan "as is".
- Requisitos de memoria muy elevados (~109 GB) que excluyen GPU de consumo y la mayoria de estaciones de trabajo convencionales.
- El corpus de calibracion y la imatrix no se distribuyen, lo que dificulta reproducir la cuantizacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/darrellbest/Qwen3.8-Flash-Next-Magma-Coder-MLX
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Variante PerExpert MLX: https://huggingface.co/darrellbest/Qwen3.8-Flash-Next-Magma-Coder-MLX-PerExpert
- Variante GGUF Q4-uniform: https://huggingface.co/darrellbest/Qwen3.8-Flash-Next-Magma-Coder-GGUF
- Variante GGUF PerExpert: https://huggingface.co/darrellbest/Qwen3.8-Flash-Next-Magma-Coder-GGUF-PerExpert
- Variante W4A16 para vLLM: https://huggingface.co/darrellbest/Qwen3.8-Flash-Next-Magma-Coder-W4A16
- Base sin cuantizar (Q8_0 de Unsloth): https://huggingface.co/darrellbest/Qwen3.8-Flash-Next-Base-GGUF
