# gostar77/qwen4-35b-a3b-iq6r-df2-radiance

## Resumen

Qwen4-35B-A3B IQ6R es una cuantización de precisión mixta del modelo Qwen4-35B-A3B de Qwen, empaquetada específicamente para el motor de inferencia radiance sobre GPUs AMD RDNA4 con ROCm. La publica el usuario gostar77 y combina dos linajes: el modelo base original y la variante DFlash2 de RadixArk, que incorpora un drafter para decodificación especulativa. El objetivo es ofrecer una versión de alta fidelidad numérica (KL media de 0.1566 frente a BF16 en contexto corto) que quepa razonablemente en memoria de GPU y host de gama alta.

El modelo es un transformer con mezcla de expertos (MoE) de 35B parámetros totales y 3B activos, con una longitud de contexto entrenada de 1M de tokens y ventana operativa declarada de 262.144 o más. La cuantización mantiene los expertos enrutados a 6 bits mediante códigos trellis (TCQ-16) y GPTQ calibrado sobre las propias generaciones del modelo, mientras que el trunk (atención, GatedDeltaNet, experto compartido y lm_head) se guarda como int8 rotado. La tabla PLE de n-gramas se conserva íntegra en BF16, lo que explica el gran tamaño de los ficheros.

Es relevante ahora porque demuestra que es posible ejecutar un MoE de 35B con contexto de hasta 1M en hardware AMD de consumo profesional (RDNA4) mediante un formato nativo del motor radiance, con decodificación especulativa integrada (MTP nativo o DFlash2) y una variante de bajo consumo de RAM para máquinas de 64 GB. La licencia Apache 2.0 facilita su uso comercial, aunque el ecosistema de herramientas está limitado al motor radiance.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con GatedDeltaNet, hiperconexiones y tabla PLE de n-gramas; drafter MTP nativo o DFlash2 |
| Parametros totales | 35B (aproximado, segun nombre del modelo base) |
| Parametros activos | 3B (aproximado, segun nombre del modelo base) |
| Longitud de contexto | 262.144+ tokens (entrenado a 1M) |
| Tipos de cuantizacion | IQ6R: expertos enrutados a 6 bits (trellis TCQ-16 + GPTQ), trunk int8 rotado, PLE en BF16 (o E4M3 en la variante `-ple8`); 38 expertos atipicos en BF16 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | `.rad` (nativo del motor radiance) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos que incorpora capas de atención lineal GatedDeltaNet, hiperconexiones (`hc_down/up/inject/norm`) y una tabla PLE de n-gramas de gran tamaño. La cuantización IQ6R aplica códigos trellis de 6 bits (TCQ-16, codebook `mad`, FWHT-128, escalas de fila en f32) con GPTQ calibrado contra Hessians por experto, con una ganancia tcq de 1.24, y deja 38 expertos atípicos en BF16. El trunk se guarda como int8 rotado con GPTQ donde existe Hessian y RTN con búsqueda de escala en el resto, con activaciones int8. Router, hiperconexiones, normas, gates y conv de GDN, embedding de tokens, tabla PLE y torre de visión permanecen en BF16.

El calibrado se realizó sobre dos corpus: uno corto de 2,44M tokens (máximo 20,8K tokens) para los ficheros `-mtp` y `-df2`, y uno mixto de 4,45M tokens (907 documentos cortos más tres trazas agénticas de 563K, 660K y 787K tokens) para `-long-mtp`. La actualización de Qwen del 7 de diciembre de 2026 (`e45bb952`, "Update MTP weights (1207)") solo modificó los tensores MTP; los pesos del modelo principal en `-mtp` y `-df2` son idénticos byte a byte, mientras que `-long-mtp` recuantiza todos los pesos GPTQ contra los Hessians mixtos. El drafter MTP nativo usa proyecciones de entrada, router, normas e hiperconexiones en BF16, atención y expertos en int8 RTN, y una copia de 2 bits de la cabeza que preselecciona 8 candidatos y los reordena contra la cabeza int8. La variante DFlash2 usa `block_size=8` y 7 tokens por pasada en int8 RTN.

## Capacidades

- Generación de texto y razonamiento multi-turno con contexto muy largo (hasta 1M de tokens entrenados, 262.144+ operativos).
- Procesamiento de imagen y texto (`image-text-to-text`), con torre de visión conservada en BF16.
- Codificación y matemáticas, heredadas del modelo base Qwen4-35B-A3B.
- Decodificación especulativa integrada mediante MTP nativo o drafter DFlash2, con 7 tokens por pasada en el caso DFlash2.
- Capacidades agénticas: el corpus de calibración `-long-mtp` incluye trazas agénticas de hasta 787K tokens, lo que sugiere soporte para razonamiento multi-paso y tool calling del modelo base (no confirmado explícitamente en la información disponible).
- Multilingüismo: no disponible en la información proporcionada.

## Casos de uso

- Procesamiento de documentos largos y agentes de contexto extenso: con 262.144+ tokens operativos y trazas agénticas de hasta 787K en calibración, el modelo puede mantener conversaciones o análisis sobre corpus de cientos de miles de tokens sin truncar, usando el fichero `-long-mtp`.
- Asistencia de código en pipelines largos: el modelo base soporta generación de código y el contexto extendido permite incluir repositorios completos o historiales de CI/CD en el prompt, integrándose en herramientas de revisión automatizada.
- Análisis de imágenes con texto (image-text-to-text): la torre de visión en BF16 permite tareas de descripción, extracción de información o respuesta a preguntas sobre imágenes en flujos documentales.
- Despliegue en estaciones de trabajo AMD RDNA4: al ser un formato nativo de radiance sobre ROCm, encaja en equipos con GPUs AMD de consumo profesional que no pueden usar CUDA, ofreciendo una alternativa viable a llama.cpp o vLLM.
- Servicio multi-stream de baja concurrencia: el modelo está medido a 1 y 8 streams desde 8K hasta 256K de contexto, por lo que es adecuado para APIs internas con pocos usuarios simultáneos y contextos largos.
- Entornos con RAM limitada: la variante `-ple8` (48,45 GiB, tabla PLE en E4M3 y ~20 GiB de RAM de host) permite ejecutar el modelo en máquinas de 64 GB, útil para laboratorios o prototipos.
- Evaluación comparativa de cuantizaciones: investigadores pueden usar los ficheros como referencia de fidelidad KL frente a BF16 para estudiar el impacto de la cuantización en MoE con contexto largo.

## Benchmarks y rendimiento

Calidad medida como KL frente a BF16 en contexto corto, sobre 223 documentos retenidos y 651.762 posiciones puntuadas:

| Ejecución | Tamaño | KL media | KL mediana | p99 | p99.9 | Top-1 | KL posición estable | PPL vs BF16 |
|---|---|---|---|---|---|---|---|---|
| IQ6R (este repo, `-mtp`) | 67,2 GiB | 0,1566 | 0,00403 | 3,23 | 11,86 | 91,15 % | 0,01386 | 1,000× |
| IQ6R-long (este repo) | 67,5 GiB | 0,1577 | 0,00408 | 3,27 | 11,52 | 91,10 % | 0,01304 | 0,995× |
| IQ6R E4M3 PLE (`-ple8`) | 48,4 GiB | 0,1593 | 0,00412 | 3,33 | 11,79 | 91,03 % | 0,01367 | 1,001× |
| IQ5R (gostar77) | 63,3 GiB | 0,1648 | 0,00470 | 3,38 | 11,83 | 90,75 % | 0,01495 | 1,002× |
| StillDeadcode IQ8R-v4 | 54,5 GiB | 0,1570 | 0,00391 | 3,28 | 11,84 | 91,19 % | 0,01181 | 0,988× |
| Unsloth UD-Q8_K_XL (GGUF) | 58,0 GiB | 0,1518 | no disponible | no disponible | no disponible | mejor top-1 | no disponible | no disponible |

En contexto de 1M, los ficheros `-mtp` y `-long-mtp` quedan dentro del rango que BF16 ocupa frente a sí mismo al variar solo el tamaño de chunk de prefill, por lo que la medición no los separa. El GGUF de Unsloth tiene la KL más baja en corto y en 1M (0,1518 / 0,757) y el mejor top-1, aunque su NLL a 1M queda ligeramente por encima del rango de BF16 en la mayoría de bandas de profundidad. El IQ8R-v4 de StillDeadcode decodifica un 13–15 % más lento en las mediciones del autor.

## Requisitos de hardware

- VRAM: los ficheros `-mtp`, `-long-mtp` y `-df2` ocupan 67,2–67,5 GiB, de los cuales 38,15 GiB son la tabla PLE en BF16 leída desde RAM de host; cada fichero coloca 29,0 GiB en las GPUs. La variante `-ple8` ocupa 48,45 GiB, con tabla PLE E4M3 de 19,07 GiB y ~20 GiB de RAM de host.
- RAM de host: ~40 GiB para los ficheros con PLE en BF16; ~20 GiB para `-ple8`, que cabe en una máquina de 64 GB.
- GPU recomendadas: hardware AMD RDNA4 con ROCm (el motor radiance está construido y medido con radiance 2.6.0 sobre ROCm). No se especifican modelos concretos de GPU en la información disponible.
- GPU de consumo: el formato está pensado para GPUs AMD RDNA4; no se indica compatibilidad con GPUs NVIDIA ni con CUDA.
- Despliegue: exclusivamente mediante el motor radiance (Codeberg, StillDeadcode/radiance). No hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: el autor reporta que `-mtp` es más rápido que DFlash2 en todas las mediciones, a 1 y 8 streams y de 8K a 256K de contexto; IQ8R-v4 decodifica un 13–15 % más lento; IQ5R es algo más rápido a 8 streams. No se publican valores absolutos de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Calidad (KL media corto) | Tamaño | Licencia | Motor |
|---|---|---|---|---|---|---|
| IQ6R (este repo) | 35B totales / 3B activos | 262.144+ (1M entrenado) | 0,1566 | 67,2 GiB | Apache 2.0 | radiance |
| IQ5R (gostar77) | 35B / 3B | 262.144+ | 0,1648 | 63,3 GiB | Apache 2.0 | radiance |
| IQ8R-v4 (StillDeadcode) | 35B / 3B | 262.144+ | 0,1570 | 54,5 GiB | Apache 2.0 | radiance |
| UD-Q8_K_XL (Unsloth, GGUF) | 35B / 3B | 262.144+ | 0,1518 | 58,0 GiB (75,3 GiB en `.rad`) | Apache 2.0 | llama.cpp / radiance tras conversión |

## Limitaciones y advertencias

- El formato `.rad` es propietario del motor radiance; no es portable a vLLM, llama.cpp, Ollama ni TGI sin conversión, y la conversión desde GGUF no incluye MTP.
- Requiere hardware AMD RDNA4 con ROCm; no hay soporte declarado para CUDA ni GPUs NVIDIA.
- La tabla PLE en BF16 consume 38,15 GiB de RAM de host en los ficheros principales; solo `-ple8` reduce esto a ~20 GiB, a costa de una KL ligeramente peor (0,1593 frente a 0,1566).
- El modelo base es una cuantización de un modelo de terceros (Qwen); los sesgos y riesgos de alucinación del modelo original se heredan y no se documentan en esta ficha.
- Los idiomas soportados no están disponibles en la información proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen4-35B-A3B y del drafter DFlash2 de RadixArk antes de producción.
- Solo 10 descargas y 7 likes en el momento de la consulta: ecosistema pequeño y poca validación comunitaria independiente.
- Las mediciones de calidad y velocidad las aporta el propio autor; no hay evaluación de terceros.
- El contexto de 1M no se puede separar de BF16 con la metodología empleada, por lo que la fidelidad a esa profundidad es incierta.
- No se publican valores absolutos de latencia ni throughput, solo comparaciones relativas.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/gostar77/qwen4-35b-a3b-iq6r-df2-radiance)
- [Modelo base Qwen/Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B)
- [Drafter RadixArk/Qwen4-35B-A3B-Dflash2](https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2)
- [Motor radiance (Codeberg)](https://codeberg.org/StillDeadcode/radiance)
- [IQ5R de gostar77](https://huggingface.co/gostar77/qwen4-35b-a3b-iq5r-radiance)
- [IQ8R-v4 de StillDeadcode](https://huggingface.co/StillDeadcode/qwen4-35b-a3b-iqr-v4)
- [GGUF UD-Q8_K_XL de Unsloth](https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF)
