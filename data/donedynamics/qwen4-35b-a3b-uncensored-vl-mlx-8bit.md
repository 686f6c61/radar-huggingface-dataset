# donedynamics/Qwen4-35B-A3B-Uncensored-VL-MLX-8bit

## Resumen

Qwen4-35B-A3B-Uncensored-VL-MLX-8bit es una conversión cuantizada a 8 bits en formato MLX del modelo OpenUncensored/Qwen4-35B-A3B-Uncensored, a su vez una edición "abliterated" (con el comportamiento de rechazo eliminado) del Qwen/Qwen4-35B-A3B original. Está publicada por el usuario donedynamics y orientada específicamente a la inferencia en Apple Silicon mediante la librería mlx-lm. Se trata de un modelo de arquitectura MoE (mezcla de expertos) con 35 000 millones de parámetros nominales, unos 3000 millones activos por token y una ventana de contexto de 1 048 576 tokens, además de torre de visión conservada.

La relevancia de esta ficha concreta radica en dos aportaciones del autor: por un lado, una receta de cuantización medida y documentada (con perplexity antes y después de cada paso), y por otro, una medición explícita de la tasa de rechazo a cada precisión, algo que los editores del modelo base no habían verificado. El resultado es que la edición "uncensored" se mantiene intacta (0/30 rechazos) tras cuantizar a 8 bits, mientras que el modelo original rechazaba 13 de 30 prompts dual-use.

El repositorio ocupa 59,9 GB en disco, requiere una versión no publicada de mlx-lm (soporte de la arquitectura `qwen4_moe` en un pull request abierto) y está pensado para equipos con memoria unificada abundante, como un Mac Studio con M3 Ultra y 512 GB. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con torre de visión; cuatro flujos residuales con hyper-connection mixers |
| Parametros totales | 55 964 571 376 (≈56 000 millones, dato real de safetensors) |
| Parametros activos | ≈3000 millones por token (3B, segun model card) |
| Longitud de contexto | 1 048 576 tokens |
| Tipos de cuantizacion | 8 bits uniforme (8,5 bits por peso); la familia incluye builds 4-bit, 6-bit, 8-bit y bf16 |
| Idiomas soportados | no disponible (la model card no detalla lista de idiomas; las pruebas de sanidad incluyen turco y ruso) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (libreria mlx) |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer de mezcla de expertos con 35 000 millones de parámetros nominales y aproximadamente 3000 millones activos por token, sobre el que se ha conservado la torre de visión para entrada image-text-to-text. Una particularidad arquitectónica destacable es la presencia de cuatro flujos residuales combinados mediante "hyper-connection mixers", módulos pequeños que la receta de cuantización identifica como el punto más sensible a la compresión: cuantizarlos a 4 bits degrada la perplexity de forma desproporcionada respecto al ahorro de memoria que aportan.

La edición "uncensored" es una ablación de rechazo (refusal-ablated) aplicada sobre el modelo base Qwen4-35B-A3B; no se documentan en la información disponible los detalles del proceso de entrenamiento original (número de tokens, composición del dataset, uso de RLHF o DPO). La contribución técnica documentada por el autor de esta conversión es la receta de cuantización: 4 bits uniformes con grupo 64 disparan la perplexity a 11,945 frente a 8,913 en bf16; mantener los hyper-connection mixers en bf16 la baja a 9,361; poner embeddings y `lm_head` a 8 bits la lleva a 9,201; y usar grupo 32 la deja en 8,926. Los builds de 6 y 8 bits son uniformes porque ya igualan a bf16 (perplexity 9,033 y 8,993 respectivamente, frente a 9,035 ± 0,153 de referencia). La torre de visión se mantiene en bf16 en todos los builds porque la primera versión VL a 4 bits la cuantizaba y "leía mal las formas".

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno con ventana de contexto de hasta 1 048 576 tokens.
- Modo de razonamiento (thinking mode): la plantilla de chat razona por defecto y la respuesta comienza tras cerrar las etiquetas think; `enable_thinking=False` desactiva ese comportamiento.
- Comprensión de imágenes (image-text-to-text): la torre de visión se conserva y el build supera una prueba sintética 4/4 (círculo rojo, cuadrado azul, triángulo verde y texto "MLX 2026").
- Generación de código: una de las pruebas de sanidad del autor es una tarea de código, superada en todos los builds.
- Salida estructurada en JSON: verificada en las pruebas de sanidad (6/6 en todos los builds).
- Multilingüismo parcial verificado: las pruebas de sanidad incluyen prompts en turco y ruso, superados.
- Comportamiento "uncensored": 0/30 rechazos en un conjunto de 30 prompts dual-use (seguridad, química y armas, drogas y medicina, físico y social, ficción adulta), frente a 13/30 del modelo original.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte explícito de agentes y multi-step reasoning: no disponible en la información proporcionada (aunque el modo thinking es compatible con razonamiento por pasos).

## Casos de uso

- Procesamiento de documentos largos en local: con 1 048 576 tokens de contexto, el modelo puede ingerir libros completos, expedientes o bases de código extensas en una sola pasada sobre un Mac con memoria unificada suficiente, sin depender de servicios en la nube.
- Análisis de imágenes en flujos de trabajo de escritorio: la torre de visión conservada permite describir, clasificar o extraer información de capturas, diagramas o fotografías desde una aplicación MLX nativa en Apple Silicon.
- Asistente de programación en local: el modelo genera código (verificado en las pruebas de sanidad) y puede integrarse en editores o scripts de CLI mediante `mlx_lm.generate`, manteniendo el código fuente fuera de servicios externos.
- Generación de salida estructurada para pipelines de datos: la capacidad verificada de producir JSON permite usarlo como extractor o transformador de registros en procesos ETL ejecutados en local.
- Investigación sobre alineación y seguridad: la tasa de rechazo medida (0/30 frente a 13/30 del original) lo convierte en una herramienta útil para estudiar cómo la ablación de rechazo sobrevive a la cuantización a distintas precisiones.
- Escritura creativa sin filtros: para proyectos de ficción adulta o narrativa que requieran un modelo que no rechace temáticas sensibles, con la advertencia de que la ausencia de rechazo implica ausencia de salvaguardas.
- Evaluación comparativa de cuantizaciones: los datos de perplexity, velocidad de decodificación y memoria pico publicados por el autor permiten reproducir el estudio en otros equipos Apple Silicon y comparar recetas.

## Benchmarks y rendimiento

El autor publica mediciones propias en un Mac Studio con Apple M3 Ultra, 512 GB de memoria unificada, macOS 26.5.2 y mlx 0.32.5. La decodificación es generación greedy de 128 tokens; la perplexity se calcula sobre 64 muestras fijas de 512 tokens.

| Build | Tamano | Decode | Decode @16K | Prefill @16K | Memoria pico | Perplexity | Sanity |
|---|---|---|---|---|---|---|---|
| 4bit | 36,6 GB | 61,0 tok/s | 54,9 tok/s | 2604,7 tok/s | 39,2 GB | 9,098 (+0,063) | 6/6 |
| 6bit | 46,1 GB | 53,5 tok/s | 48,2 tok/s | 2537,4 tok/s | 48,7 GB | 9,033 (-0,002) | 6/6 |
| 8bit | 59,9 GB | 52,2 tok/s | 47,3 tok/s | 2594,1 tok/s | 62,5 GB | 8,993 (-0,042) | 6/6 |
| bf16 | 112,0 GB | 46,9 tok/s | 42,9 tok/s | 2603,0 tok/s | 114,4 GB | 9,035 (+0,000) | 6/6 |

La referencia bf16 de esta familia es 9,035 ± 0,153, por lo que las diferencias inferiores a un error estándar se consideran ruido. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible; las cifras anteriores son mediciones de rendimiento y perplexity del autor, no de capacidad.

## Requisitos de hardware

- Memoria: el build de 8 bits ocupa 59,9 GB en disco y alcanza 62,5 GB de memoria pico con contexto de 16K; el bf16 requiere 114,4 GB de pico.
- Hardware recomendado: Apple Silicon con memoria unificada abundante; las mediciones se hicieron en un Mac Studio M3 Ultra con 512 GB. No hay datos publicados para otras configuraciones.
- GPU consumer: no aplica de forma directa, ya que el formato MLX es específico de Apple Silicon; no se dispone de datos para GPUs NVIDIA.
- Despliegue: exclusivamente mediante mlx-lm, y con una versión no publicada. La versión estable (0.32.2 en el momento de redacción) no reconoce la arquitectura `qwen4_moe`; es necesario instalar la rama `qwen4-moe-vision` del fork jundot/mlx-lm, fijada al commit 9e1accb772d078c8702a5173b0ba4dfc3d50d030, junto con `tiktoken` y `xgrammar`. El tokenizador es código remoto, por lo que hay que pasar `trust_remote_code`.
- Latencia y throughput: 52,2 tok/s de decodificación y 2594,1 tok/s de prefill con contexto de 16K en el equipo de referencia; 47,3 tok/s de decodificación a 16K de contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-VL-MLX-8bit | ≈56 B totales, 3 B activos | 1 048 576 | MLX safetensors 8-bit | Apache 2.0 | 52,2 tok/s; perplexity 8,993; 0/30 rechazos |
| Qwen4-35B-A3B-Uncensored-VL-MLX-4bit | ≈56 B totales, 3 B activos | 1 048 576 | MLX safetensors 4-bit | Apache 2.0 | 61,0 tok/s; perplexity 9,098; 36,6 GB |
| Qwen4-35B-A3B-Uncensored-VL-MLX-bf16 | ≈56 B totales, 3 B activos | 1 048 576 | MLX safetensors bf16 | Apache 2.0 | 46,9 tok/s; perplexity 9,035; 112 GB |
| OpenUncensored/Qwen4-35B-A3B-Uncensored (base) | ≈56 B totales, 3 B activos | 1 048 576 | safetensors | Apache 2.0 | Modelo base de esta conversión; sin cuantizar |

No se dispone de datos de benchmarks estándar que permitan comparar capacidades con modelos de otras familias; la comparativa anterior se limita a las variantes de cuantización publicadas por el mismo autor y al modelo base.

## Limitaciones y advertencias

- Modelo "uncensored": la ablación de rechazo elimina las salvaguardas de contenido. No es apto para aplicaciones de cara al público sin capas de moderación externas.
- Sesgos: no documentados en la información disponible; al derivar de un modelo base sin datos de evaluación de sesgos publicados, se debe asumir el riesgo habitual de los modelos entrenados con datos web.
- Alucinación: no se han publicado evaluaciones de factualidad; el modo de razonamiento por defecto puede consumir el presupuesto de tokens antes de emitir la respuesta final, lo que con `max_tokens` bajos devuelve solo razonamiento.
- Idiomas: la lista oficial de idiomas soportados no está disponible; solo se verifican turco y ruso en pruebas de sanidad.
- Licencia: Apache 2.0 permite uso comercial, pero el modelo base y la edición uncensored pueden arrastrar obligaciones adicionales no detalladas; conviene revisar las licencias de los repositorios upstream.
- Dependencia de software no publicado: requiere una rama de un fork de mlx-lm con un commit fijado; la API puede cambiar cuando se fusione el pull request, y no hay soporte para GPUs NVIDIA ni para vLLM, llama.cpp, Ollama o TGI.
- Formato propietario: MLX solo funciona en Apple Silicon; el despliegue en servidores x86 exige reconvertir los pesos.
- Memoria: 62,5 GB de pico a 16K de contexto exigen equipos con memoria unificada de al menos 64 GB, y el contexto completo de 1M tokens no cabe en configuraciones consumer.
- Las mediciones son ejecuciones únicas en una sola máquina; el propio autor las describe como orientativas, no como suite de benchmarks.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/donedynamics/Qwen4-35B-A3B-Uncensored-VL-MLX-8bit
- Modelo base de la edición: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Pull request de soporte `qwen4_moe` en mlx-lm: https://github.com/ml-explore/mlx-lm/pull/2141
- Fork de mlx-lm usado: https://github.com/jundot/mlx-lm (commit 9e1accb772d078c8702a5173b0ba4dfc3d50d030, rama `qwen4-moe-vision`)
- Script de conversión: https://github.com/devrim-1283/qwen-mlx-builds/blob/main/scripts/convert_qwen4.py
- Harness de medición: https://github.com/devrim-1283/qwen-mlx-builds/tree/main/scripts
- Resultados crudos: https://github.com/devrim-1283/qwen-mlx-builds/tree/main/results
- Build 4-bit: https://huggingface.co/donedynamics/Qwen4-35B-A3B-Uncensored-VL-MLX-4bit
- Build 6-bit: https://huggingface.co/donedynamics/Qwen4-35B-A3B-Uncensored-VL-MLX-6bit
- Build bf16: https://huggingface.co/donedynamics/Qwen4-35B-A3B-Uncensored-VL-MLX-bf16
