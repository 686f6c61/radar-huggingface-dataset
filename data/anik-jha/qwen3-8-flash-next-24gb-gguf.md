# anik-jha/Qwen3.8-Flash-Next-24GB-GGUF

## Resumen

Qwen3.8-Flash-Next-24GB-GGUF es una cuantización GGUF derivada de Qwen3.8-Flash-Next, el modelo de mezcla de expertos (MoE) de Qwen, publicada por el usuario anik-jha. La propuesta central no es una cuantización convencional, sino una poda de expertos agresiva: de los 512 expertos por capa del modelo original se conservan 128, se reentrenan y reincorporan 2 adicionales por capa (130 en total) y se añade un adaptador LoRA de recuperación que corrige la degradación introducida por la poda. El objetivo declarado es hacer viable un modelo de esta categoría en una GPU de 24 GB.

El paquete se distribuye en tres ficheros: los pesos cuantizados (18,9 GB en GPU), el adaptador LoRA (1,8 GB) y una tabla n-gram de 26,8 GB que llama.cpp lee desde disco sin cargarla en VRAM. Con contexto de 32K y caché KV de 8 bits, el autor reporta 21,1 GB de memoria de GPU en una DGX Spark, con un rendimiento de 19 tokens por segundo para un usuario.

La relevancia del artefacto está en su metodología: combina poda de expertos basada en REAP, reentrenamiento parcial, adaptación LoRA y una receta de inferencia con penalizaciones de repetición y reinicio de generación. El autor publica cifras de LiveCodeBench, HumanEval+ y MBPP+ comparando contra la poda simple, lo que permite evaluar el coste real de la compresión extrema en tareas de código.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), 512 expertos por capa en el modelo base, 10 activos por token |
| Parámetros totales | no disponible (el recuento del repositorio no está verificado) |
| Parámetros activos | no disponible |
| Longitud de contexto | 32K medido por el autor; 128K probado con 22,9 GB de VRAM (caché KV de 8 bits) |
| Tipos de cuantización | GGUF de 4 bits (derivado del UD-IQ4_XS de unsloth), con poda de expertos a 130 por capa y adaptador LoRA separado |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-1.0 (etiquetada como "other" en Hugging Face) |
| Formato de pesos | GGUF (llama.cpp) más adaptador LoRA y tabla n-gram en fichero aparte |

## Arquitectura y entrenamiento

El modelo base es un MoE con 512 subredes expertas por capa, de las que se activan 10 por token. Esta publicación aplica una poda basada en REAP: conserva los 128 expertos mejor clasificados por capa a partir del GGUF de 4 bits de unsloth, reentrena y reincorpora 2 expertos adicionales por capa hasta 130, y entrena un adaptador LoRA que aproxima las capas podadas al modelo sin podar. El adaptador no se fusiona en los pesos cuantizados; llama.cpp calcula la corrección en tiempo de inferencia mediante `--lora-scaled`.

El autor no documenta el volumen de tokens de entrenamiento del adaptador ni la composición del dataset. Sí detalla la receta de inferencia, que forma parte del artefacto: penalización de presencia de 1,5, `--repeat-last-n 20480` y un cliente (`redraw.py`) que detiene una respuesta que empieza a repetirse y la vuelve a generar con otra semilla, hasta tres intentos. Además, el modelo incorpora una tabla n-gram de 26,8 GB que actúa como mecanismo de consulta: para cada token se leen 16 filas de la tabla, que permanece en disco y no consume VRAM.

## Capacidades

- Generación de texto conversacional y razonamiento de varios pasos, con modo de razonamiento explícito (etiquetas think) heredado del modelo base.
- Generación de código en Python y resolución de problemas de competición, evaluada en LiveCodeBench, HumanEval+ y MBPP+.
- Razonamiento matemático y algorítmico orientado a problemas con tests ocultos.
- Soporte de contexto largo: 32K medidos de forma estable y 128K probados con 22,9 GB de VRAM.
- Integración con llama.cpp, incluido el servidor compatible con la API de endpoints.
- Carga del adaptador LoRA en tiempo de ejecución sin fusionarlo en los pesos.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling y function calling: no documentado en la información disponible.

## Casos de uso

- Asistencia de código en estación de trabajo con GPU de 24 GB: el modelo cabe en una RTX 4090 o similar con contexto de 32K, lo que permite autocompletado y generación de funciones en local sin depender de la nube.
- Resolución de problemas de programación en pipelines de evaluación: su rendimiento medido en LiveCodeBench (109 de 130 problemas) lo hace útil para generar candidatos de solución que luego se validan con tests.
- Agente de refactorización con contexto largo: los 32K de ventana permiten cargar varios ficheros de un módulo y proponer cambios coherentes entre ellos.
- Generación de tests unitarios: el modelo produce código Python y el flujo de reinicio ante repeticiones reduce salidas degeneradas en tareas de formato repetitivo.
- Experimentación en investigación sobre poda de expertos: el repositorio sirve como referencia reproducible de la receta REAP + LoRA + reinicio, con métricas publicadas frente a la poda simple.
- Despliegue en hardware de memoria unificada: en equipos como la DGX Spark, donde CPU y GPU comparten memoria, la tabla n-gram en disco y los 21,1 GB de VRAM dejan margen para el resto del sistema.
- Servicio de código para un solo usuario o equipo pequeño: a 19 tokens por segundo en la máquina de prueba, es adecuado para uso interactivo, no para alto throughput.

## Benchmarks y rendimiento

| Benchmark | Poda simple (128 expertos, sin adaptador) | Este repositorio (130 expertos + adaptador) | Diferencia |
|---|---|---|---|
| LiveCodeBench (130 problemas, resueltos) | 63 | 109 | +35,4 puntos (IC 95%: +26,2 a +44,6) |
| LiveCodeBench (primer intento) | 59 | 98 | +30,0 puntos (IC 95%: +21,5 a +38,5) |
| LiveCodeBench fácil (63 problemas) | 45 | 61 | — |
| LiveCodeBench medio (67 problemas) | 18 | 48 | — |
| HumanEval+ (164 problemas) | 138 | 147 (89,6% con reinicio, 88,4% al primer intento) | +5,5 puntos (IC 95%: +0,6 a +10,4) |
| MBPP+ (378 problemas) | 282 | 285 (75,4% con reinicio, 74,1% al primer intento) | +0,8 puntos (IC 95%: −2,6 a +4,2) |

No se han publicado resultados frente al modelo sin podar en estos benchmarks. El autor tampoco reporta MMLU, GSM8K ni otras evaluaciones generales.

## Requisitos de hardware

- VRAM medida por el autor: 21,1 GB con contexto de 32K y caché KV de 8 bits; 21,5 GB con caché KV de 16 bits; 22,9 GB con contexto de 128K y caché KV de 8 bits.
- Desglose de memoria: 18,9 GB de pesos del modelo más 1,8 GB del adaptador cargados en GPU; la tabla n-gram de 26,8 GB permanece en disco.
- RAM del proceso servidor: 0,8 GB tras responder, más la caché de fichero del sistema operativo para las filas de la tabla ya leídas.
- GPU recomendadas: tarjetas de 24 GB (RTX 4090, RTX 3090, A10G, L4 en configuraciones ajustadas). El autor midió en una NVIDIA DGX Spark con memoria unificada; no verificó en una GPU discreta de 24 GB.
- Despliegue: llama.cpp con soporte de `--lora-scaled`, más el cliente `redraw.py` incluido. No se documenta compatibilidad con vLLM, TGI ni Ollama.
- Rendimiento: 19 tokens por segundo para un usuario en la DGX Spark; 20,4 a 20,5 tokens por segundo con la tabla en disco frente a cargada en RAM en NVMe.
- Coste de cómputo del adaptador: el test de LiveCodeBench consumió 2,5 veces el tiempo de pared de la poda simple (31.202 s frente a 12.256 s) para 1,57 veces más tokens.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento de código | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-24GB-GGUF (este) | MoE podado a 130 expertos/capa | 32K medido, 128K probado | LiveCodeBench 109/130; HumanEval+ 89,6% | qwen-community-1.0 | GGUF en Hugging Face |
| Qwen3.8-Flash-Next (base) | MoE con 512 expertos/capa | no disponible | no disponible en esta ficha | qwen-community-1.0 | Pesos originales de Qwen |
| unsloth UD-IQ4_XS de Qwen3.8-Flash-Next | MoE completo, 4 bits | no disponible | no evaluado por el autor | qwen-community-1.0 | GGUF de 87,2 GB |
| Ornith-1.5-122B-16GB-GGUF | MoE podado con la misma receta | no disponible | LiveCodeBench 116/130 | no disponible | GGUF en Hugging Face |

La comparación directa con el modelo sin podar no existe: el autor declara explícitamente que no lo ejecutó en estos benchmarks ni lo midió en su máquina.

## Limitaciones y advertencias

- La poda elimina el 75% de los expertos del modelo original; el adaptador mitiga la degradación, pero no se ha demostrado equivalencia con el modelo completo.
- Tendencia a bucles de repetición: 25 de 130 primeras respuestas en LiveCodeBench se detuvieron por repetición; tras tres intentos, 9 problemas seguían en bucle y 2 agotaron el límite de tokens.
- El adaptador no está fusionado y ralentiza la inferencia: 2,5 veces el tiempo de pared de la poda simple en la prueba del autor.
- La tabla n-gram añade 26,8 GB de descarga y depende de lectura desde disco; el rendimiento puede degradarse con almacenamiento lento.
- Las mediciones de VRAM se hicieron en una DGX Spark con memoria unificada; el comportamiento en una GPU discreta de 24 GB no está verificado por el autor.
- El recuento de parámetros del repositorio no está verificado y no debe usarse para inferir tamaño de pesos ni VRAM.
- Idiomas soportados no documentados; el sesgo lingüístico y cultural del modelo base no se analiza en la model card.
- Riesgo de alucinación en código: los problemas se validan con tests ocultos, pero no se reporta tasa de código sintácticamente inválido ni de APIs inexistentes.
- Licencia qwen-community-1.0: es necesario revisar sus términos para uso comercial, ya que no es una licencia permisiva estándar.
- Solo se evaluaron problemas fáciles y medios de LiveCodeBench; los problemas difíciles no se probaron.
- No hay datos de tool calling, function calling ni evaluación multilingüe.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/anik-jha/Qwen3.8-Flash-Next-24GB-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Repositorio previo con la misma receta: https://huggingface.co/anik-jha/Ornith-1.5-122B-16GB-GGUF
- Paper de referencia citado en los tags (arXiv:2611.20419): https://arxiv.org/abs/2611.20419
