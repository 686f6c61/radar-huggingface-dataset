# kingjones777/Flint-40B-A2.5B-ROCmFP4-GGUF

## Resumen

Flint 40B-A2.5B es un modelo de lenguaje de arquitectura MoE (Mixture of Experts) desarrollado por RecursiveSI, disenado especificamente para tareas de codigo y agentes con soporte de tool calling. Con 39.785.299.488 parametros totales y aproximadamente 2.500 millones de parametros activos por token, el modelo ofrece un equilibrio entre capacidad y eficiencia computacional que lo hace adecuado para despliegue en hardware de consumo. La version aqui presentada es una cuantizacion GGUF en formato ROCmFP4 realizada por kingjones777, optimizada para GPUs AMD, especialmente el chip Strix Halo (gfx1151) del Ryzen AI Max+ 395.

Esta cuantizacion resulta relevante porque permite ejecutar un modelo de casi 40.000 millones de parametros en un sistema con memoria unificada de 128 GiB, algo impracticable con el modelo en BF16 completo (79,62 GB). El formato ROCmFP4 emplea 4,5 bits por peso con dos escalas por cada 32 pesos, manteniendo las capas de atencion, cabecera de salida, embedding de entrada, expertos compartidos y capas feed-forward en Q8_0 (8,5 bits), mientras que los routers permanecen en FP32. El repositorio incluye tres archivos: dos variantes 4-bit de 23,42 GB (una para Flint original y otra para Flint 1.1) y una conversion BF16 lossless de 79,62 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), transformer; arquitectura identificada como `flint` en Super ROC |
| Parametros totales | 39.785.299.488 (~39,8B) |
| Parametros activos | ~2,5B (segun el nombre del modelo y la model card) |
| Longitud de contexto | 65.536 tokens (configurado con `--context 65536` en el ejemplo de despliegue) |
| Tipos de cuantizacion | ROCmFP4 4-bit (4,5 bits/peso, promedio 4,71 bits/peso): expertos; Q8_0 (8,5 bits): atencion, output head, input embedding, expertos compartidos, feed-forward; routers en FP32. Tambien disponible BF16 (16 bits) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors no disponible en este repositorio) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura MoE con 39,8B parametros totales y aproximadamente 2,5B activos por token, disenada para tareas de codigo y agentes. La cuantizacion ROCmFP4 almacena los expertos en 4,5 bits por peso con dos escalas por cada 32 pesos, lo que reduce el tamano del archivo a 23,42 GB. Las capas criticas para la precision numerica (atencion, embedding de entrada, cabecera de salida, expertos compartidos y capas feed-forward) se mantienen en Q8_0, y los routers en FP32 para preservar la calidad del enrutamiento entre expertos.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO, ya que la model card del repositorio cuantizado no incluye esos detalles. La model card menciona decodificacion especulativa mediante un drafter externo (Flint-DFlash2-Q8_0.gguf, 433.467.072 bytes, del repositorio incoai/Flint-DFlash2-GGUF) que acelera la generacion entre un 0,9 % y un 36,2 % segun el caso. Cada token borrador se verifica contra el siguiente token del propio modelo, garantizando respuestas identicas en modo greedy.

## Capacidades

- Generacion de texto y codigo, orientada a tareas de programacion y agentes.
- Soporte de tool calling y function calling (segun los tags del repositorio).
- Capacidades de agente y razonamiento multi-paso (tags `agent` y `coding`).
- Modo conversacional (`conversational`, `endpoints_compatible`).
- Decodificacion especulativa con drafter DFlash2 opcional para acelerar la generacion.
- Capacidades multilingues: no disponible (no se especifican idiomas).
- Capacidades de vision, audio o thinking mode: no disponible.

## Casos de uso

- Asistente de programacion local: el modelo puede ejecutarse en un Ryzen AI Max+ 395 con memoria unificada, ofreciendo generacion de codigo y tool calling sin depender de la nube, con 65.536 tokens de contexto para manejar repositorios completos o sesiones largas.
- Agentes autonomos en pipelines de CI/CD: gracias al soporte de tool calling y su naturaleza MoE con solo ~2,5B parametros activos, puede integrarse en flujos automatizados de revision de codigo y generacion de parches con latencia controlada (70,6 tok/s sin drafter, 83,1 tok/s con DFlash2 en prompts cortos).
- Servidor de inferencia en GPU AMD de consumo: la cuantizacion ROCmFP4 permite desplegar un modelo de 40B en GPUs AMD con memoria suficiente mediante Super ROC, ideal para entornos de desarrollo con hardware Strix Halo o RDNA 3/4 (preview).
- Procesamiento de documentos largos: con 65.536 tokens de contexto, el modelo puede analizar codebases, logs extensos o documentacion tecnica completa en una sola pasada, manteniendo velocidades de prompt processing de 2.567 tok/s en prompts de ~832 tokens y 1.584 tok/s en prompts de ~32.600 tokens.
- Chat multi-turno con cache de prefijo: el runtime Super ROC soporta cache de prefijo, lo que permite conversaciones largas reutilizando contexto previo, util en atencion al cliente tecnica o soporte de desarrollo.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye tanto la variante 4-bit como la BF16 lossless, permitiendo a investigadores medir el impacto de la cuantizacion ROCmFP4 en la calidad de salida sobre un mismo modelo base.
- Generacion acelerada con decodificacion especulativa: el drafter DFlash2 proporciona incrementos de hasta el 36,2 % en generacion, adecuado para escenarios donde la latencia de respuesta es critica, como autocompletado de codigo en IDE.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card solo proporciona mediciones de velocidad en Ryzen AI Max+ 395 (ROCm 7.2.4, release 0.22.5):

| Prompt tokens | Flint 1.1 prompt (tok/s) | Flint 1.1 prompt DFlash2 (tok/s) | Flint 1.1 gen (tok/s) | Flint 1.1 gen DFlash2 (tok/s) | Flint prompt (tok/s) | Flint gen (tok/s) |
|---:|---:|---:|---:|---:|---:|---:|
| 832-857 | 2.567 | 2.401 | 70,6 | 83,1 | 2.554 | 69,9 |
| 1.859-1.884 | 2.834 | 2.655 | 70,0 | 81,8 | 2.821 | 69,3 |
| 8.213-8.238 | 2.676 | 2.531 | 64,5 | 64,1 | 2.674 | 63,9 |
| 32.601-32.626 | 1.584 | 1.537 | 51,4 | 60,1 | 1.584 | 51,1 |

## Requisitos de hardware

- VRAM/memoria para inferencia: 23,42 GB para la variante ROCmFP4 4-bit; 79,62 GB para la variante BF16. En Strix Halo se usa memoria unificada de 128 GiB.
- GPU recomendadas: AMD Ryzen AI Max+ 395 con gfx1151 (Strix Halo), objetivo principal y donde se midieron las velocidades. Preview para RDNA 3 (gfx1100, gfx1101, gfx1102, gfx1103), otras RDNA 3.5 (gfx1150, gfx1152) y RDNA 4 (gfx1200, gfx1201), sin velocidades publicadas.
- Cabe en GPU de consumo: si, en sistemas AMD con al menos 24 GB de memoria (la variante 4-bit ocupa 23,42 GB). No es compatible con CUDA/NVIDIA segun la informacion disponible.
- Opciones de despliegue: Super ROC 0.22.7 o superior (obligatorio para la cuantizacion ROCmFP4), con soporte de `--recipe tuned`, `--speculative dflash2` y `--prompt-lookup`. No se mencionan vLLM, llama.cpp, Ollama ni TGI para estas cuantizaciones.
- Latencia y throughput: prompt processing de 1.584 a 2.834 tok/s segun longitud; generacion de 51,1 a 70,6 tok/s sin drafter y hasta 83,1 tok/s con DFlash2, medido en Ryzen AI Max+ 395 con ROCm 7.2.4, una peticion a la vez, temperatura 0 y cache de prompt fria.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato disponible | Notas |
|---|---|---|---|---|---|---|
| Flint 40B-A2.5B ROCmFP4 (este) | 39,8B | ~2,5B | 65.536 | Apache 2.0 | GGUF (ROCmFP4 4-bit, BF16) | Optimizado para AMD Strix Halo |
| RecursiveSI/flint (base) | 39,8B | ~2,5B | no disponible | no disponible | safetensors (probable) | Modelo base del cuantizado |
| RecursiveSI/flint-v1.1 (base) | 39,8B | ~2,5B | no disponible | no disponible | no disponible | Version 1.1 del modelo base |
| kingjones777/Flint-1.1-40B-A2.5B-ROCmFP4-GGUF | 39,8B | ~2,5B | 65.536 | Apache 2.0 | GGUF (ROCmFP4) | Pagina hermana con la variante 1.1 |

No se dispone de datos de benchmarks para comparar el rendimiento del modelo frente a alternativas de la misma categoria. La comparativa se limita a parametros, contexto y disponibilidad.

## Limitaciones y advertencias

- La cuantizacion ROCmFP4 es un formato especifico para AMD; no funciona en GPUs NVIDIA ni en runtimes estandar como llama.cpp, vLLM u Ollama. Requiere Super ROC 0.22.7 o superior.
- Las versiones anteriores de Super ROC a 0.22.6 podian calcular parte del prompt de forma incorrecta con `--recipe tuned` si otro programa usaba la GPU simultaneamente.
- Un turno que continua desde un prefijo cacheado no es bit-identico a un servicio en frio de la conversacion completa (diferencias de redondeo por el corte del prompt). Repetir el mismo prompt si produce respuesta identica.
- El drafter DFlash2 puede ser mas lento que el servicio sin drafter tras un prompt de 32K si no se usa `--recipe tuned`.
- Los pesos estan cuantizados a 4-bit en los expertos; puede haber degradacion de calidad frente al BF16 original, aunque no se han publicado evaluaciones comparativas.
- No se especifican sesgos conocidos ni evaluaciones de alucinacion.
- Idiomas soportados no especificados; el rendimiento en idiomas distintos del ingles es desconocido.
- Los routers permanecen en FP32, lo que impide mayor compresion sin afectar el enrutamiento.
- Rendimiento fuera de Strix Halo (RDNA 3, RDNA 4) es solo preview y sin velocidades publicadas; GPUs con menos memoria pueden mantener capas en memoria del sistema con menor velocidad.
- La model card advierte que cada dato de velocidad fue medido en condiciones especificas (una peticion, temperatura 0, cache fria) y no es extrapolable a otros entornos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kingjones777/Flint-40B-A2.5B-ROCmFP4-GGUF
- Modelo base Flint: https://huggingface.co/RecursiveSI/flint
- Pagina hermana Flint 1.1: https://huggingface.co/kingjones777/Flint-1.1-40B-A2.5B-ROCmFP4-GGUF
- Drafter DFlash2: https://huggingface.co/incoai/Flint-DFlash2-GGUF
- Repositorio Super ROC: https://github.com/kingjones30/superroc
- Releases de Super ROC: https://github.com/kingjones30/superroc/releases
- Release AMD Preview 1: https://github.com/kingjones30/superroc/releases/tag/amd-preview-1
- Issue de compatibilidad otras GPUs AMD: https://github.com/kingjones30/superroc/issues/4
