# augen6/Qwen4-35B-A3B-LookAtMyQuant-5.3-17.5GB

## Resumen

Qwen4-35B-A3B-LookAtMyQuant-5.3-17.5GB es una cuantizacion extrema del modelo Qwen4-35B-A3B de Alibaba (arquitectura Mixture of Experts con 35.000 millones de parametros totales y 3.000 millones activos), empaquetada por el usuario augen6 mediante la herramienta LookAtMyQuant en su version 0.6.2. El objetivo es permitir la inferencia de un modelo de 35B en dispositivos con solo 5,3 GB de RAM pico, manteniendo los pesos "calientes" (capas densas, cabeza de salida, routers y 1.956 expertos enrutados mas usados) residentes en memoria y transmitiendo por streaming desde disco los 8.284 expertos frios restantes y la tabla n-grama de 6,88 GB.

La innovacion principal es el esquema de split checkpoint con lectura por `os.pread` de alineacion a 4.096 bytes, que permite alcanzar 85,07% de precision agregada en el benchmark interno del autor (AIME 2025, GPQA Diamond y LiveCodeBench v6) con solo 5,3 GB de RAM, frente a los 11,88 GB que requieren cuantizaciones IQ2_S o UD-IQ2_XXS. El checkpoint esta pensado para moviles con 12 GB de RAM y portatiles con 8-16 GB, con soporte para Apple Silicon (MLX) y NVIDIA CUDA.

El modelo base Qwen4-35B-A3B es un MoE de la familia Qwen4, con capacidades multimodales (vision) y decodificacion especulativa nativa (MTP), aunque esta ficha se centra en la version cuantizada. Es relevante ahora porque demuestra que un modelo de 35B puede ejecutarse en hardware de consumo con latencias aceptables (10-13 tokens/s en M5 Max) mediante tecnicas de streaming desde flash y cache LRU de expertos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) transformer, base Qwen4-35B-A3B |
| Parametros totales | 35.000 millones (modelo base) |
| Parametros activos | 3.000 millones (modelo base) |
| Longitud de contexto | no disponible (el benchmark usa max_tokens=128.000) |
| Tipos de cuantizacion | LookAtMyQuant split: 5,3 GB RAM pico + 17,5 GB flash; tabla n-grama v2 comprimida de 6,88 GB (16-bit completa: 40,96 GB) |
| Idiomas soportados | en |
| Licencia | no disponible |
| Formato de pesos | safetensors (`steering.safetensors`), ficheros `layer_XX_cold.bin` alineados a 4.096 bytes, libreria trellis |
| Tamano del repo | 22,1 GB |
| Modelo base | Qwen/Qwen4-35B-A3B |
| Herramienta de cuantizacion | LookAtMyQuant >= 0.6.2 (MLX y CUDA) |
| Modos de router | `stock`, `balanced`, `fast` |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con arquitectura Mixture of Experts: 35.000 millones de parametros totales de los cuales 3.000 millones se activan por token. La cuantizacion LookAtMyQuant reorganiza el checkpoint en dos niveles: por un lado, los pesos "calientes" (capas densas, cabeza de salida, routers conmutables y 1.956 expertos enrutados mas frecuentes) que suman 4,59 GB y residen en memoria; por otro, los 8.284 expertos "frios" restantes (9,57 GB) que se almacenan en ficheros `layer_XX_cold.bin` alineados a 4.096 bytes y se transmiten bajo demanda mediante `os.pread`.

El esquema incluye tres modos de router conmutables empaquetados en `steering.safetensors`: `stock` (por defecto, maxima fidelidad), `balanced` (compromiso) y `fast` (reduce lecturas de disco 1,81x a costa de 2,42 puntos de precision). La tabla n-grama v2 de capa 1 (6,88 GB comprimida, 40,96 GB en 16-bit completa) y el embedding de entrada BF16 (1,02 GB) se transmiten tambien desde disco con 0 MB de RAM. No se dispone de informacion sobre el dataset de entrenamiento del modelo base ni sobre si hubo RLHF o DPO; esos datos corresponden a Qwen y no se detallan en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento de largo alcance (el benchmark interno usa `max_tokens=128.000` en modo `xhigh`).
- Razonamiento matematico: AIME 2025 con 95,33% en modo `stock`.
- Razonamiento cientifico de posgrado: GPQA Diamond con 87,88% en modo `stock`.
- Generacion de codigo: LiveCodeBench v6 con 72,00% en modo `stock`.
- Vision multimodal mediante el repositorio companion `Qwen4-35B-A3B-LookAtMyQuant-vision` (tier por defecto 2,5 bpw, 139,6 MB), activable con `--image`.
- Decodificacion especulativa nativa (MTP) opcional mediante `--mtp` y el companion de 373,6 MB en 3 bits (3,054 tokens por paso de verificacion).
- Tres modos de router conmutables en tiempo de ejecucion (`stock`, `balanced`, `fast`).
- Soporte de streaming desde flash con cache LRU de 256 MB para expertos frios.
- Soporte de Apple Silicon (MLX) y NVIDIA CUDA.
- No se documenta soporte explicito de tool calling ni de function calling en la informacion disponible.
- Capacidad multilingue limitada al ingles segun la model card.

## Casos de uso

- Inferencia de un modelo de 35B en portatiles de 8-16 GB: el checkpoint cabe en 5,3 GB de RAM pico, por lo que puede ejecutarse en equipos consumer sin GPU dedicada de gran VRAM, usando el disco como almacenamiento de expertos frios.
- Razonamiento matematico en movil: con 95,33% en AIME 2025 en modo `stock`, es adecuado para asistentes de resolucion de problemas paso a paso en dispositivos con 12 GB de RAM.
- Analisis de codigo en entornos con recursos limitados: los 72,00% en LiveCodeBench v6 permiten su uso como asistente de programacion local en portatiles, con streaming de expertos desde SSD.
- Procesamiento de documentos largos con vision: mediante `--image` y el repositorio companion de vision, puede analizar graficos, capturas y diagramas junto con texto en un unico flujo, con 0 MB de memoria residente durante la decodificacion de texto en modos `offload` y `stream`.
- Despliegue en Apple Silicon para prototipado rapido: 10,3-12,8 tokens/s en M5 Max con carga en caliente de 1,0-1,6 s, adecuado para iteracion de prompts y evaluacion de agentes.
- Evaluacion de cuantizaciones y routers: los tres modos conmutables permiten comparar fidelidad frente a velocidad en el mismo checkpoint, util para investigacion sobre compresion de MoE.
- Inferencia en H100 para servir a un usuario con requisitos de memoria estrictos: 5,19 GB de VRAM y 3,4-3,7 tokens/s, util cuando la VRAM es el recurso escaso y no el throughput.
- Educacion e investigacion en hardware modesto: permite estudiar el comportamiento de un MoE de 35B sin acceso a clusters, con la limitacion de throughput.

## Benchmarks y rendimiento

Resultados del benchmark interno `GSQ-RCO-eval` en modo `xhigh` (1.419 completaciones, `max_tokens=128.000`):

| Router Mode | RAM+LRU Hit Rate (%) | Cold Flash Read per Token (MB) | Held-Out Thinking KL (nats/tok) | AIME 2025 (%) | GPQA Diamond (%) | LiveCodeBench v6 (%) | Media 3 tareas (%) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `stock` (por defecto) | 62,9 | 144,7 | 0,0128 | 95,33 | 87,88 | 72,00 | **85,07** |
| `balanced` | 68,7 | 121,8 | 0,0372 | — | — | — | — |
| `fast` | 80,1 | 79,0 | 0,0386 | 92,67 | 86,53 | 68,76 | **82,65** |

Comparativa de memoria y velocidad medida por el autor:

| Hardware | Router Mode | Active Metal Memory (GB) | Peak Memory (GB) | Warm Load (s) | Decode Speed (tok/s) |
| --- | --- | ---: | ---: | ---: | ---: |
| Apple M5 Max (MLX) | `stock` | 4,45 | 4,94 Metal (5,33 RSS) | 1,61 | 10,3 |
| Apple M5 Max (MLX) | `balanced` | 4,45 | 4,92 Metal | 1,04 | 10,9 |
| Apple M5 Max (MLX) | `fast` | 4,45 | 4,95 Metal | 0,99 | 12,8 |
| NVIDIA H100 (CUDA) | `stock` | — | 5,19 VRAM | — | 3,4 |
| NVIDIA H100 (CUDA) | `balanced` | — | 5,19 VRAM | — | 3,5 |
| NVIDIA H100 (CUDA) | `fast` | — | 5,20 VRAM | — | 3,7 |

Segun el autor, el modo `stock` es bit-exacto con el checkpoint LookAtMyQuant de 14,0 GB y alcanza el 99,75% del BF16 de 16 bits sin tocar. El modo `fast` supera a IQ2_S (82,25%) y UD-IQ2_XXS (79,12%) de ISTA-DASLab y Unsloth respectivamente, con menos de la mitad de memoria.

## Requisitos de hardware

- VRAM/RAM pico: 5,3 GB (4,59 GB de pesos calientes + 256 MB de cache LRU + ~0,45 GB de KV cache y overhead de runtime).
- Almacenamiento: 17,5 GB en flash para el checkpoint; 22,1 GB de tamano total del repo.
- GPU recomendadas: Apple M5 Max (medido, 10-13 tok/s), NVIDIA H100 (medido, 3,4-3,7 tok/s). No se documentan mediciones en RTX 4090, A100 u otras GPU consumer.
- Cabe en consumer: si, en portatiles de 8-16 GB de RAM y moviles de 12 GB, segun el autor.
- Opciones de despliegue: `lookatmyquant >= 0.6.2` con backends `runtime_mlx` (Apple Silicon) y `runtime_cuda` (NVIDIA). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: carga en caliente de 0,99-1,61 s en M5 Max; decodificacion de 10,3 tok/s (`stock`) a 12,8 tok/s (`fast`) en M5 Max; 3,4-3,7 tok/s en H100.
- Lecturas de flash por token: 144,7 MB (`stock`), 121,8 MB (`balanced`), 79,0 MB (`fast`).
- Vision: tier por defecto 2,5 bpw (139,6 MB), con 0 MB residentes en decodificacion de texto en modos `offload` y `stream`.
- MTP: companion de 373,6 MB en 3 bits, opcional con `--mtp` en `lookatmyquant >= 0.7.0`.

## Comparativa con modelos similares

| Modelo | Parametros | Memoria | AIME 2025 (%) | GPQA Diamond (%) | LiveCodeBench v6 (%) | Licencia |
| --- | --- | --- | ---: | ---: | ---: | --- |
| Qwen4-35B-A3B LookAtMyQuant 5,3 GB (este) | 35B totales / 3B activos | 5,3 GB RAM + 17,5 GB flash | 95,33 (`stock`) | 87,88 (`stock`) | 72,00 (`stock`) | no disponible |
| ISTA-DASLab IQ2_S | no disponible | 11,88 GB GPU | no disponible | no disponible | no disponible | no disponible |
| Unsloth UD-IQ2_XXS | no disponible | 11,88 GB GPU | no disponible | no disponible | no disponible | no disponible |
| LookAtMyQuant 14,0 GB (referencia del autor) | 35B totales / 3B activos | 14,0 GB | mismo que `stock` (bit-exacto) | mismo que `stock` | mismo que `stock` | no disponible |

El autor solo proporciona la media agregada (82,25% para IQ2_S y 79,12% para UD-IQ2_XXS) sin desglose por tarea; no se dispone de datos adicionales de estos competidores en la informacion proporcionada.

## Limitaciones y advertencias

- Solo idioma ingles declarado en la model card; el rendimiento en castellano no esta documentado.
- Licencia no disponible: no se puede confirmar el uso comercial del checkpoint cuantizado. La licencia del modelo base Qwen4-35B-A3B tampoco se detalla en la informacion proporcionada.
- El checkpoint depende de la herramienta `lookatmyquant >= 0.6.2` (y `>= 0.7.0` para MTP y vision); no es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Throughput bajo en CUDA (3,4-3,7 tok/s en H100) comparado con MLX (10-13 tok/s en M5 Max); el streaming desde flash penaliza la latencia en GPU.
- El modo `fast` reduce la precision en 2,42 puntos agregados respecto a `stock`; el modo `balanced` no publica resultados por tarea.
- La decodificacion especulativa MTP esta desactivada por defecto para no romper el techo de 5,3 GB de RAM.
- Riesgo de alucinacion: no se documenta ninguna mitigacion especifica ni evaluacion de veracidad en la informacion disponible.
- Sesgos: no se documentan sesgos conocidos del modelo base ni de la cuantizacion.
- El checkpoint es una cuantizacion de terceros (augen6) sobre pesos de otro tercero (shinmegamiboson), no una publicacion oficial de Qwen; conviene validar la fidelidad con `stock` antes de usar `fast` en produccion.
- El benchmark `GSQ-RCO-eval` es interno del autor; los resultados no son directamente comparables con evaluaciones estandar externas.
- Repo con 0 descargas y 0 likes en el momento de la consulta; no hay validacion independiente de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/augen6/Qwen4-35B-A3B-LookAtMyQuant-5.3-17.5GB
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint de referencia 14,0 GB: https://huggingface.co/shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-14.0GB
- Variante con tabla completa 16-bit: https://huggingface.co/shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-5.3-51.6GB-FullTable
- Companion MTP (decodificacion especulativa): https://huggingface.co/shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-mtp
- Companion de vision: https://huggingface.co/shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-vision
- Repositorio de la herramienta LookAtMyQuant: https://github.com/ShinMegamiBoson/lookatmyquant
