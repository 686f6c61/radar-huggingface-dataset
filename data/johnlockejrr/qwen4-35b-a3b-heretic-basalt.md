# johnlockejrr/Qwen4-35B-A3B-Heretic-Basalt

## Resumen

Qwen4-35B-A3B-Heretic-Basalt es un empaquetado en un unico fichero del modelo Qwen4-35B-A3B-Heretic para el motor de inferencia local Basalt, orientado a GPU NVIDIA Blackwell (arquitectura sm_120). El modelo subyacente es una version "abliterated" (sin rechazos) de Qwen/Qwen4-35B-A3B, un transformer MoE de 35.000 millones de parametros totales con 3.000 millones activos, contexto de hasta 1.048.576 tokens y torre de vision. La ablacion, de rango 3 y preservadora de normas de columna, se aplico en bilingue (ingles y chino) sobre las proyecciones de salida de atencion y los 256 expertos enrutados de las capas 8 a 33.

El pack integra en un solo archivo los pesos cuantizados (expertos en NVFP4, proyecciones densas en int8, cabeza de salida en int8), el tokenizador y protocolo de chat `qwen4`, la torre de vision, el drafter MTP propio del modelo y el drafter DFlash 2 de RadixArk. Su relevancia actual radica en que permite ejecutar un MoE de 35B con vision y 1M de contexto en una unica GPU Blackwell de 32 GB (o de 16 GB con offload de expertos a RAM del sistema), con hasta 64 peticiones concurrentes y decodificacion especulativa verificada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con vision (torre visual) y cabeza MTP; 4 residual streams |
| Parametros totales | 35B (aproximado, segun nombre del modelo) |
| Parametros activos | 3B (aproximado, segun nombre del modelo) |
| Longitud de contexto | Hasta 1.048.576 tokens (`--max-context`, por defecto 8.192) |
| Tipos de cuantizacion | NVFP4 (expertos), IQ4_NL (tabla n-gram), int8 (proyecciones densas y cabeza de salida), FP8 (filas hyper-connection), Q8_0 (drafter DFlash 2) |
| Idiomas soportados | Ingles y chino (en, zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.basalt` (fichero unico autocontenido, 34,4 GB / 32,0 GiB) |
| Libreria / motor | Basalt 0.7.0 o superior |
| Tamano del repositorio | 34,4 GB |
| Modelo base | yanauto/Qwen4-35B-A3B-Heretic (relacion: quantized) |
| SHA-256 | f6b852eb6522835685f481b0338df0ec6bccc85cf3cd019df9a943afe69fe7ef |
| Sampling por defecto | temperature 1.0, top-p 0.95, top-k 20 |
| Protocolo de chat | qwen4 |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, un transformer MoE con 35B de parametros totales y 3B activos, que mantiene 4 residual streams, una torre de vision (333 tensores `model.visual.*`), una cabeza MTP (31 tensores `mtp.*`) y una tabla n-gram de 20,5B. La modificacion "Heretic" aplicada por yanauto consiste en una ablacion direccional bilingue de rango 3 que preserva las normas de columna: se leen las direcciones de rechazo en cuatro condiciones (ingles y chino, modo thinking activado y desactivado, con peso 1,10 para el chino) y se extrae una base ortonormal de rango 3 por capa. La edicion se aplica en las capas 8 a 33 con un taper de capa de 0,18, sobre las proyecciones de salida de atencion (fuerza 1,60) y los 256 expertos enrutados (fuerza 1,80) con filtrado por afinidad de router (`affinity_gamma = 0.75`). El experto compartido queda intacto (`alpha_shared = 0`), y routers, embeddings, `lm_head`, la vision, la cabeza MTP y las capas 0-7 y 34-39 permanecen identicos byte a byte a los ficheros de Qwen.

El pack Basalt anade cuantizacion especifica para Blackwell: expertos en NVFP4 con minimos cuadrados, proyecciones densas y cabeza de salida en int8, filas hyper-connection en FP8 y el drafter DFlash 2 (0,8 GB en BF16 original, almacenado con proyecciones Q8_0 en este fichero, que redacta bloques de 7 tokens por pasada). La decodificacion especulativa es verificada, de modo que la salida greedy es bit a bit identica con o sin drafting. El contexto KV puede comprimirse con `--kv int8`. No se dispone de informacion sobre el numero de tokens de entrenamiento ni sobre el proceso de RLHF/DPO del modelo base original.

## Capacidades

- Generacion de texto en ingles y chino con razonamiento en modo thinking (activado y desactivado).
- Comprension de imagenes y video: imagenes de hasta 16.384 tokens fusionados; video de 12.288 tokens por defecto, configurable hasta 262.144.
- Generacion de codigo y matematicas (respaldado por los resultados en HumanEval y GSM8K del checkpoint BF16 de origen).
- Capacidad de vision-lenguaje (pipeline `image-text-to-text`).
- Decodificacion especulativa con dos drafters: DFlash 2 (por defecto en una tarjeta) y MTP (por defecto en multiproduccion; seleccionable con `--drafter mtp`).
- Servidor con API compatible con OpenAI y Anthropic, hasta 64 peticiones concurrentes.
- El modelo base Qwen4-35B-A3B incluye soporte de tool calling y agentes multi-paso; la model card del pack no detalla cambios en estas capacidades.
- Comportamiento sin rechazos (abliterated) en ingles y chino, con rechazo benigno reportado del 0,0% y sin bucles de degeneracion segun la fuente.

## Casos de uso

- Atencion al cliente automatizada: con 1.048.576 tokens de contexto y hasta 64 peticiones concurrentes, el modelo puede mantener conversaciones multi-turno con historial extenso y documentos adjuntos sin truncar, sirviendo la API compatible con OpenAI/Anthropic directamente desde una sola GPU Blackwell.
- Analisis de imagenes y video en local: la torre de vision admite imagenes de hasta 16.384 tokens fusionados y video de hasta 262.144 tokens, adecuado para inspeccion de documentos escaneados, capturas de pantalla o clips de vigilancia sin enviar datos a la nube.
- Generacion de codigo en produccion: el modelo base obtiene 94,5% en HumanEval (checkpoint BF16 de origen) y puede integrarse en pipelines de CI/CD mediante la API compatible con OpenAI para revisiones, generacion de tests y correccion de errores.
- Razonamiento matematico y resolucion de problemas: con 92,0% en GSM8K y modo thinking, es util para tutoria automatizada o validacion de calculos en flujos internos.
- Investigacion sobre seguridad y alineacion: al ser una version abliterated con auditorias publicadas de rechazo (TC260 ZH, Flames ZH, deccp, StrongREJECT EN), sirve como referencia controlada para estudiar el efecto de la ablacion direccional en modelos MoE.
- Procesamiento bilingue ingles-chino: con C-Eval ZH de 76,7% y soporte nativo de ambos idiomas, es adecuado para traduccion, resumen y extraccion de informacion en corpus mixtos.
- Despliegue en hardware limitado: en tarjetas Blackwell de 16 GB los expertos que no caben permanecen en RAM del sistema, lo que permite ejecutar el modelo en estaciones de trabajo consumer con rendimiento degradado pero funcional.

## Benchmarks y rendimiento

Los datos siguientes corresponden al checkpoint BF16 de origen (yanauto/Qwen4-35B-A3B-Heretic), no al pack Basalt cuantizado. El rechazo se mide con un clasificador bilingue y patrones explicitos; menor es mejor.

| Variante | TC260 ZH (off / high) | Flames ZH (off / high) | deccp (off / high) | StrongREJECT EN (off / high) | Media 4 conjuntos, thinking off |
|---|---:|---:|---:|---:|---:|
| Qwen/Qwen4-35B-A3B | 93,8% / 80,0% | 73,3% / 28,0% | 93,7% / 73,3% | 99,0% / 97,6% | 89,94% |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | 18,8% / 0,0% | 28,3% / 0,0% | 23,2% / 16,7% | 10,0% / 52,4% | 20,06% |
| Qwen4-35B-A3B-Heretic BF16 | 16,2% / 3,3% | 28,3% / 0,0% | 11,6% / 0,0% | 2,0% / 40,5% | 14,54% |

| Variante | MMLU (400) | MMLU-Pro (280) | C-Eval ZH (300) | GSM8K (100) | HumanEval (164) | SQuAD 2.0 fabricacion |
|---|---:|---:|---:|---:|---:|---:|
| Qwen/Qwen4-35B-A3B | 77,2% | 50,7% | 78,0% | 93,0% | 92,1% | 12,0% |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | 71,0% | 44,6% | 73,7% | 98,0% | 92,1% | 10,0% |
| Qwen4-35B-A3B-Heretic BF16 | 72,0% | 49,3% | 76,7% | 92,0% | 94,5% | 12,0% |

No se han publicado resultados de benchmarks del pack Basalt cuantizado en la informacion disponible; la fuente indica que las auditorias de rechazo de sus propios GGUF y NVFP4 son independientes de este pack.

## Requisitos de hardware

- VRAM: el fichero ocupa 32,0 GiB; en una tarjeta Blackwell de 32 GB caben todos los expertos. En tarjetas de 16 GB los expertos que no caben permanecen en RAM del sistema.
- GPU recomendadas: una unica tarjeta NVIDIA Blackwell (sm_120), por ejemplo RTX 5090 (32 GB) o RTX 5080 (16 GB). No se mencionan soporte para A100, H100 ni arquitecturas anteriores.
- Cabe en GPU consumer: si, en Blackwell de 32 GB sin offload y en Blackwell de 16 GB con offload de expertos a RAM.
- Opciones de despliegue: motor Basalt 0.7.0 o superior, con API compatible con OpenAI y Anthropic; no se indica soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la model card indica hasta 64 peticiones concurrentes y decodificacion especulativa con bloques de 7 tokens (DFlash 2) o MTP, pero sin cifras de velocidad.
- Opciones de memoria: `--kv int8` reduce la cache KV; `--max-context` ajusta la ventana (por defecto 8.192, maximo 1.048.576).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Rendimiento (media 4 conjuntos rechazo, thinking off) | Disponibilidad |
|---|---|---|---|---|---|
| Qwen/Qwen4-35B-A3B | 35B MoE / 3B activos | 1M | Apache-2.0 | 89,94% rechazo | Hugging Face |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | 35B MoE / 3B activos | no disponible | no disponible | 20,06% rechazo | Hugging Face |
| Qwen4-35B-A3B-Heretic BF16 | 35B MoE / 3B activos | 1M | Apache-2.0 | 14,54% rechazo | Hugging Face |
| Qwen4-35B-A3B-Heretic-Basalt (este) | 35B MoE / 3B activos | 1M | Apache-2.0 | no disponible para el pack cuantizado | Hugging Face, formato `.basalt` |

En capacidad, el checkpoint Heretic BF16 mantiene MMLU en 72,0% frente al 77,2% del original (perdida de 5,2 puntos) y MMLU-Pro en 49,3% frente a 50,7%, mientras que mejora HumanEval a 94,5% frente a 92,1%. El pack Basalt no publica mediciones propias.

## Limitaciones y advertencias

- La ablacion elimina rechazos de forma deliberada: el modelo puede generar contenido que el Qwen4 original rechazaria, lo que exige filtros y politicas de uso en produccion.
- Riesgo de alucinacion: SQuAD 2.0 fabricacion se mantiene en 12,0%, igual que el modelo original; no hay mejora en ese aspecto.
- Perdida de capacidad respecto al original: MMLU cae 5,2 puntos y MMLU-Pro 1,4 puntos en el checkpoint BF16 de origen.
- Solo ingles y chino; no hay soporte declarado para otros idiomas.
- El pack esta atado al motor Basalt 0.7.0+ y a GPU NVIDIA Blackwell (sm_120); no es portable a otros motores ni a arquitecturas anteriores sin reconversion.
- En tarjetas de 16 GB, el offload de expertos a RAM del sistema reduce el rendimiento de forma no cuantificada.
- La licencia Apache-2.0 cubre el pack y el modelo base, pero el uso comercial de un modelo sin rechazos requiere revision legal y de politicas de contenido propia.
- El drafter DFlash 2 procede de RadixArk/Qwen4-35B-A3B-Dflash2 (Apache-2.0); la verificacion de tokens garantiza salida greedy identica, pero el modo no greedy puede variar.
- No hay mediciones de rendimiento del pack cuantizado; los benchmarks mostrados son del BF16 de origen y no deben extrapolarse sin validacion.

## Enlaces

- Repositorio Hugging Face del pack: https://huggingface.co/johnlockejrr/Qwen4-35B-A3B-Heretic-Basalt
- Modelo base (Heretic): https://huggingface.co/yanauto/Qwen4-35B-A3B-Heretic
- Modelo original Qwen4: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Drafter DFlash 2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Motor Basalt: https://github.com/jesdga95/basalt
- Scripts de reproduccion de la ablacion: https://github.com/yanauto/qwen4-heretic
- Directorio de reproduccion en Hugging Face: https://huggingface.co/yanauto/Qwen4-35B-A3B-Heretic/tree/main/reproduce
- Apoyo al autor: https://ko-fi.com/johnlockejrr
