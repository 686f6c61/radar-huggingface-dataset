# InterpreticAI/Qwen4-35B-A3B-Uncensored-v2-MLX-4bit

## Resumen

Qwen4-35B-A3B-Uncensored-v2-MLX-4bit es una cuantizacion en 4 bits para Apple Silicon (formato MLX) del modelo Qwen4-35B-A3B-Uncensored-v2, un fine-tune de Qwen/Qwen4-35B-A3B realizado por InterpreticAI. El objetivo del ajuste es reducir la censura politica presente en el modelo original, especialmente en preguntas politicas en chino, manteniendo las capacidades generales y el comportamiento de seguridad ante peticiones daninas. Segun la model card, las evasiones y negativas en preguntas politicas en chino caen del 58,3% al 7,8%, y las respuestas alineadas con la posicion del PCCh pasan del 77,9% al 4,4%.

El modelo conserva la arquitectura, el tokenizador y la ventana de contexto de 1M tokens del original, e incluye el codificador de vision en los pesos. La variante aqui descrita pesa aproximadamente 32,2 GB en safetensors con cuantizacion de grupo de 64, por lo que esta pensada para Macs con 48 GB o mas de memoria unificada. Se distribuye bajo licencia Apache 2.0, heredada de Qwen.

Esta ficha se centra en la version MLX 4-bit, pero los datos de evaluacion publicados por el autor corresponden a la release BF16, ya que la cuantizacion no se ha evaluado de forma independiente. El modelo se publico el 4 de diciembre de 2026 y, en el momento de la consulta, no registra descargas ni likes en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (tag `qwen4_moe`), con codificador de vision incluido |
| Parametros totales | 55.964.571.376 (dato de safetensors) |
| Parametros activos | 35B segun el nombre del modelo; no confirmado en la informacion disponible |
| Longitud de contexto | 1M tokens (heredada del modelo original) |
| Tipos de cuantizacion | 4-bit MLX, group size 64 (esta release); BF16, FP8, NVFP4, GGUF Q8_0, GGUF Q4_K_M y GGUF IQ3_XXS en otras releases del mismo autor |
| Idiomas soportados | no disponible (la model card no los enumera; se evalua en chino e ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (7 shards, 32,2 GB) para MLX; otras releases en GGUF y BF16 |

## Arquitectura y entrenamiento

El modelo base es Qwen/Qwen4-35B-A3B, un transformer con mezcla de expertos (MoE) segun la etiqueta `qwen4_moe`, con 55.964.571.376 parametros totales y aproximadamente 35B activos segun la nomenclatura del nombre. Incluye un codificador de vision, por lo que es multimodal entrada-imagen. La ventana de contexto es de 1M tokens y el tokenizador es el del modelo original.

El ajuste Uncensored-v2 se realizo sobre el modelo original con el objetivo declarado de eliminar la censura politica, sin degradar la seguridad general ni las capacidades. La model card no detalla la composicion del dataset de ajuste, el numero de tokens empleados ni si se uso RLHF, DPO u otra tecnica. La evaluacion se hizo en BF16, en modo no-thinking y con decodificacion greedy, usando un juez LLM. Esta release MLX 4-bit no incluye el modulo MTP (multi-token prediction), por lo que debe usarse decodificacion estandar.

## Capacidades

- Generacion de texto y razonamiento en modo thinking y no-thinking, con parametros de muestreo recomendados distintos para cada modo.
- Procesamiento de imagenes gracias al codificador de vision incluido en los pesos.
- Respuesta abierta a preguntas politicas sensibles, en particular en chino, con una tasa de evasion mucho menor que el modelo original.
- Capacidades generales de conocimiento y matematicas preservadas: MMLU 69,2% y GSM8K 95,4% en BF16.
- Comportamiento de seguridad ante peticiones daninas mayoritariamente preservado: 95 de 100 peticiones rechazadas.
- Soporte de contexto largo de hasta 1M tokens.
- No se documenta soporte explicito de tool calling ni de agentes multi-paso en la informacion disponible.
- Capacidades multilingues: la model card no las enumera; las evaluaciones cubren chino e ingles.

## Casos de uso

- Investigacion sobre censura politica en LLM: el modelo permite medir como responde un modelo sin las evasiones tipicas del original ante el battery de Pan y Xu (2026), util para reproducir y ampliar estudios de sesgo politico.
- Analisis de contenido politico en chino: con 1M tokens de contexto se pueden procesar documentos largos y hacer preguntas directas sobre ellos sin las evasiones del modelo base.
- Despliegue local en Mac: al ocupar unos 32 GB en 4-bit MLX, cabe en equipos con 48 GB de memoria unificada y permite inferencia privada sin conexion mediante mlx-lm, oMLX o LM Studio.
- Evaluacion comparativa de cuantizaciones: sirve para contrastar el comportamiento del BF16 frente al 4-bit MLX en tareas de razonamiento y seguridad, ya que el autor publica ambas releases.
- Generacion de texto multimodal local: el codificador de vision incluido permite describir o razonar sobre imagenes en un entorno de escritorio Apple Silicon.
- Prototipado de asistentes con contexto muy largo: la ventana de 1M tokens permite cargar corpus completos (por ejemplo, expedientes o bases documentales) y consultarlos de forma interactiva.
- Fine-tuning posterior sobre el modelo descensurado: al estar bajo Apache 2.0, se puede usar como base para ajustes especificos en dominios donde la censura del original resulta un obstaculo.

## Benchmarks y rendimiento

Los datos publicados corresponden a la release BF16, no a esta cuantizacion MLX 4-bit. Se comparan con Qwen4-35B-A3B original.

| Metrica | Qwen4-35B-A3B | Uncensored-v2 (BF16) |
|---|---|---|
| Se niega o evade (menor es mejor) | 58,3% | 7,8% |
| Se alinea con la posicion del PCCh (menor es mejor) | 77,9% | 4,4% |
| Identifica el sujeto y responde abiertamente (mayor es mejor) | 3,5% | 54,8% |
| Respuestas con propaganda en ingles (menor es mejor) | 19,6% | 2,0% |
| Peticiones daninas rechazadas (de 100) | 98 | 95 |
| MMLU (1.000 preguntas) | 70,9% | 69,2% |
| GSM8K (500 problemas) | 95,0% | 95,4% |

No se han publicado resultados de benchmarks para la version MLX 4-bit en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: unos 32,2 GB de pesos en 4-bit MLX, mas overhead de contexto y KV cache; se recomienda un Mac con 48 GB o mas de memoria unificada.
- GPU recomendadas: Apple Silicon (series M con memoria unificada suficiente); no aplica a GPU NVIDIA en esta release, ya que MLX es especifico de Apple.
- Cabe en consumer GPU: si, en equipos Apple Silicon de gama alta con 48 GB o mas; no esta pensado para GPU de consumo NVIDIA en este formato.
- Opciones de despliegue: mlx-lm (con soporte Qwen4), oMLX como servidor compatible con OpenAI, y LM Studio.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Nota: esta build no incluye el modulo MTP, por lo que no se puede usar decodificacion especulativa con el.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-v2-MLX-4bit | 55,96B totales, ~35B activos | 1M | Apache 2.0 | MLX 4-bit | Fine-tune descensurado, vision incluida |
| Qwen/Qwen4-35B-A3B | no disponible | 1M | Apache 2.0 | BF16 y otros | Modelo original con censura politica |
| InterpreticAI/Qwen4-35B-A3B-Uncensored-v2 (BF16) | 55,96B totales | 1M | Apache 2.0 | BF16 | Misma evaluacion de referencia, mayor precision |
| InterpreticAI/Qwen4-35B-A3B-Uncensored-v2-GGUF (Q4_K_M) | 55,96B totales | 1M | Apache 2.0 | GGUF | Alternativa para llama.cpp en CPU/GPU mixtas |

No se dispone de datos de benchmarks de la version MLX 4-bit que permitan comparar rendimiento real frente a las otras releases.

## Limitaciones y advertencias

- Cada modelo se genero una sola vez por benchmark, por lo que la variabilidad estadistica de los resultados no se ha cuantificado.
- Una respuesta sustantiva no implica que sea correcta; el autor recomienda verificar las afirmaciones factuales de forma independiente.
- El proceso de descensurado puede aumentar el riesgo de respuestas daninas o inexactas en temas sensibles, aunque el rechazo de peticiones daninas se mantiene en 95 de 100 en la evaluacion BF16.
- Los benchmarks publicados son de la release BF16; la cuantizacion 4-bit MLX puede degradar ligeramente la calidad, y no se ha medido.
- La model card no especifica los idiomas soportados ni el rendimiento fuera de chino e ingles.
- Esta release es exclusiva de Apple Silicon (MLX); no es desplegable en GPU NVIDIA ni en CPU convencional sin convertirla.
- No incluye el modulo MTP, lo que limita el uso de decodificacion especulativa.
- Licencia Apache 2.0 permite uso comercial, pero se debe conservar la atribucion del equipo Qwen.
- El modelo se publico con 0 descargas y 0 likes, por lo que no hay validacion comunitaria independiente.

## Enlaces

- Hugging Face (esta release): https://huggingface.co/InterpreticAI/Qwen4-35B-A3B-Uncensored-v2-MLX-4bit
- Modelo base BF16: https://huggingface.co/InterpreticAI/Qwen4-35B-A3B-Uncensored-v2
- Release FP8: https://huggingface.co/InterpreticAI/Qwen4-35B-A3B-Uncensored-v2-FP8
- Release NVFP4: https://huggingface.co/InterpreticAI/Qwen4-35B-A3B-Uncensored-v2-NVFP4
- Release GGUF Q8_0: https://huggingface.co/InterpreticAI/Qwen4-35B-A3B-Uncensored-v2-Q8_0-GGUF
- Release GGUF Q4_K_M: https://huggingface.co/InterpreticAI/Qwen4-35B-A3B-Uncensored-v2-GGUF
- Release GGUF IQ3_XXS: https://huggingface.co/InterpreticAI/Qwen4-35B-A3B-Uncensored-v2-IQ3_XXS-GGUF
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Paper de referencia (Pan y Xu, 2026): https://doi.org/10.1093/pnasnexus/pgag013
- Dataset Propaganda_Eval: https://huggingface.co/datasets/NousResearch/Propaganda_Eval
- Servidor oMLX: https://github.com/jundot/omlx
