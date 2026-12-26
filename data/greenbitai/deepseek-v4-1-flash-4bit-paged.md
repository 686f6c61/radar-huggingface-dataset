# GreenBitAI/DeepSeek-V4.1-Flash-4bit-paged

## Resumen

DeepSeek-V4.1-Flash-4bit-paged es una compilacion cuantizada a 4 bits con paginacion de expertos del modelo DeepSeek-V4.1-Flash, publicada por GreenBitAI sobre el checkpoint intermedio `pipenetwork/DeepSeek-V4.1-Flash-MLX-mixed-4_8bit`. Se trata de un modelo de mezcla de expertos (MoE) multimodal de tipo image-text-to-text, orientado a inferencia local en Apple Silicon mediante el motor propietario `gbx_lm`, y tambien en NVIDIA DGX Spark (GB10) bajo Linux arm64. Su propuesta central es separar los pesos residentes de los expertos enroutados en contenedores independientes, de modo que la maquina cargue en memoria solo lo que cabe y transmita el resto desde disco.

El repositorio ocupa 436,0 GB, con 406,10 GiB declarados en sus componentes: 10,48 GiB de pesos residentes (`model.safetensors`), 284,77 GiB de expertos enroutados (`experts.bin`), dos tablas engram de 51,50 GiB cada una (capas 1 y 14) y 7,85 GiB de cabeza draft `mtp/`, desactivada por defecto. La cuantizacion, el tokenizer, la plantilla de chat y la licencia son heredados del checkpoint intermedio y no se han modificado.

Es relevante ahora porque demuestra un patron de despliegue practico para modelos MoE de gran escala en hardware de consumo y estaciones de trabajo: en lugar de exigir que todos los expertos quepan en VRAM o memoria unificada, la arquitectura paginada permite ejecutar el modelo completo en equipos desde 64 GB, a costa de latencias dependientes de la velocidad del SSD. Ademas incluye la cabeza draft DSpark de DeepSeek para decodificacion especulativa, ausente en las compilaciones MLX publicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), tipo transformer; arquitectura `deepseek_v41` segun tags; multimodal image-text-to-text |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit mixta (heredada de `DeepSeek-V4.1-Flash-MLX-mixed-4_8bit`, combinacion 4/8 bits); tag `fp8`; formato paginado con expertos en contenedores separados |
| Idiomas soportados | no disponible |
| Licencia | MIT (los pesos derivados de DeepSeek-V4.1-Flash conservan la licencia del modelo base, no detallada) |
| Formato de pesos | safetensors (`model.safetensors`), `experts.bin`, directorios `engram-layer-1/`, `engram-layer-14/` y `mtp/`; libreria `mlx` |
| Tamano del repo | 436,0 GB (406,10 GiB en componentes declarados) |
| Runtime requerido | `gbx_lm` (binario firmado), version Linux 0.8.1 o superior |
| Plataformas soportadas | macOS 15.0+ en Apple Silicon (arm64); Linux arm64 glibc 2.39+ unicamente en NVIDIA DGX Spark (GB10) |

## Arquitectura y entrenamiento

El modelo base es DeepSeek-V4.1-Flash, un MoE multimodal de DeepSeek con capacidad de entrada de imagen y texto. Esta compilacion no reentrena el modelo: cuantiza y reorganiza los pesos del checkpoint `DeepSeek-V4.1-Flash-MLX-mixed-4_8bit`. La innovacion tecnica principal es la paginacion de expertos: los pesos que se leen de forma fraccionada se alojan en contenedores propios (`experts.bin` y las dos tablas engram), de modo que el runtime decide en tiempo de ejecucion que porcion mantiene residente y que porcion transmite desde SSD. No hay flag obligatorio para activarlo: el sistema inspecciona la memoria disponible. Existen interruptores manuales `GBX_PAGING=off` y `GBX_ENGRAM=off` para forzar residencia completa.

El repositorio incluye la cabeza draft DSpark de DeepSeek en `mtp/` (7,85 GiB), desactivada salvo con `GBX_DEEPSEEK_MTP=on`, que habilita decodificacion especulativa. El autor afirma que ninguna compilacion MLX publicada incorpora esta cabeza. En compilacion se verifico equivalencia numerica frente al checkpoint fuente: logits bit-identicos en 5 prompts hasta 160 tokens, y una prueba de 160 tokens adicionales con divergencia maxima de 15 y el mismo token greedy en todo el recorrido; tambien una comprobacion capa a capa frente a la version residente con 40 capas y 2 muestras exactas, con un pico de 377,86 GiB en esa verificacion. No se dispone de datos sobre volumen de tokens de entrenamiento, composicion del dataset ni uso de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento conversacional via API compatible con OpenAI (`/v1/chat/completions`).
- Comprension de imagenes: acepta partes `image_url` con la imagen incrustada como URL `data:` en base64; el servidor no descarga imagenes de la web.
- Procesamiento multimodal en el mismo bucle que el texto, tambien cuando se activa la decodificacion especulativa con `GBX_DEEPSEEK_MTP=on`.
- Decodificacion especulativa opcional mediante la cabeza draft DSpark (`mtp/`).
- Ejecucion con paginacion de expertos desde SSD, lo que permite servir el modelo completo en maquinas con menos memoria que el total de pesos.
- Servicio de API compatible con OpenAI en el puerto 11688 por defecto, accesible a toda la red local salvo que se restrinja con `--host 127.0.0.1`.
- Gestion de cache y descarga de pesos mediante `HF_HOME` y `HF_TOKEN`.
- No se documenta soporte de tool calling, function calling, agentes, modo thinking ni otros idiomas distintos de los del modelo base, y no hay datos disponibles al respecto.

## Casos de uso

- Asistente multimodal local en Mac Studio: servir el modelo en una estacion de trabajo Apple Silicon con 192 GB o mas (el autor reporta unos 306 GB residentes en una maquina de 512 GB) y consultar imagenes y texto mediante la API compatible con OpenAI, sin salida de datos a la nube.
- Analisis de imagenes en flujos internos: envio de fotografias en base64 desde scripts o aplicaciones internas para descripcion o preguntas sobre el contenido, aprovechando el pipeline image-text-to-text y la ausencia de peticiones salientes del servidor.
- Prototipado de inferencia MoE de gran escala en DGX Spark: en una maquina de 128 GB donde el modelo no cabe, los expertos se paginan desde SSD, lo que permite validar pipelines y prompts sobre el modelo completo antes de mover la carga a hardware con mas memoria.
- Experimentacion con decodificacion especulativa: activar `GBX_DEEPSEEK_MTP=on` para comparar latencias con y sin la cabeza draft DSpark en el mismo entorno, algo no disponible en otras compilaciones MLX publicadas.
- Evaluacion de cuantizacion 4/8 bits mixta: comparar respuestas del build paginado frente al checkpoint `pipenetwork/DeepSeek-V4.1-Flash-MLX-mixed-4_8bit` para estudiar el impacto de la cuantizacion en tareas concretas, dado que el autor reporta logits identicos en las pruebas de compilacion.
- Integracion en herramientas de desarrollo: exposicion del endpoint compatible con OpenAI en red local para conectarlo a clientes que ya hablan ese protocolo, con `--host 127.0.0.1` para limitar el acceso.
- Laboratorio de investigacion sobre memoria y E/S en MoE: medir como varia la latencia por token segun cuantos expertos caben en memoria y la velocidad del SSD, usando los interruptores `GBX_PAGING` y `GBX_ENGRAM`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Las unicas cifras de rendimiento publicadas son las comprobaciones de fidelidad numerica de la compilacion: logits bit-identicos en 5 prompts hasta 160 tokens; en un prompt mas largo, diferencia maxima de 15 y mismo token greedy en toda la generacion; y comprobacion capa a capa con 40 capas y 2 muestras exactas, con 377,86 GiB de pico de memoria en esa prueba. El autor indica explicitamente que no ha medido la penalizacion por paginacion en funcion del tamano de la maquina y no ofrece cifras de latencia ni throughput.

## Requisitos de hardware

- Memoria: 192 GB o mas en Mac; el modelo arranca en equipos de 64 GB pero resulta muy lento. En un Mac Studio de 512 GB se estabiliza en torno a 306 GB residentes.
- Apple Silicon obligatorio en macOS (arm64); no hay build para Intel. Requiere macOS 15.0 o superior.
- Linux: unicamente NVIDIA DGX Spark (GB10), con arm64, glibc 2.39 o superior (DGX OS / Ubuntu 24.04) y driver NVIDIA con soporte CUDA 13. El binario incluye las bibliotecas CUDA. En una DGX Spark de 128 GB el modelo no cabe y los expertos se paginan desde SSD.
- GPU recomendadas: no se indican modelos concretos; no hay soporte documentado para A100, H100 ni RTX 4090, y no hay build CUDA para x86.
- Opciones de despliegue: solo `gbx_lm` (binario firmado, sin `pip install` y sin Python). Los contenedores de este repositorio no los lee `mlx-lm`, y no se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- VRAM estimada: no aplica como cifra fija en un build paginado; la memoria residente depende de la maquina y el resto se transmite desde disco.
- Latencia y throughput: no medidos por el autor. La penalizacion depende de cuantos expertos queden residentes y de la velocidad del SSD; cada token enruta a unos pocos expertos, y los que no estan en memoria deben leerse antes de completar el token.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GreenBitAI/DeepSeek-V4.1-Flash-4bit-paged | no disponible (MoE) | no disponible | Contenedores paginados, `gbx_lm` para Apple Silicon | MIT | Hugging Face, 167 descargas, 1 like |
| pipenetwork/DeepSeek-V4.1-Flash-MLX-mixed-4_8bit | no disponible | no disponible | MLX estandar | no disponible | Hugging Face (fuente directa de esta compilacion) |
| deepseek-ai/DeepSeek-V4.1-Flash | no disponible | no disponible | Checkpoint original | licencia del modelo base, no detallada | Hugging Face |

La diferencia principal frente al MLX estandar es el almacenamiento de expertos en contenedores propios, que permite ejecutar en maquinas con menos memoria que el total de pesos. Frente al checkpoint original, anade cuantizacion 4/8 bits mixta y una cabeza draft DSpark convertida para decodificacion especulativa. No se dispone de datos de parametros, contexto ni rendimiento de ninguno de los tres en la informacion disponible.

## Limitaciones y advertencias

- Dependencia total de un binario propietario (`gbx_lm`): no funciona con `mlx-lm` ni con herramientas estandar de inferencia, y no hay instalacion via `pip`.
- Compatibilidad de hardware muy restringida: solo macOS 15+ en Apple Silicon y Linux arm64 en DGX Spark. No hay soporte para GPUs NVIDIA x86.
- La paginacion degrada fuertemente el rendimiento en equipos por debajo de los 192 GB recomendados; el propio autor describe el funcionamiento en 64 GB como muy lento.
- Riesgo de alucinacion: no se han publicado evaluaciones de calidad que permitan estimar la tasa de alucinacion del build cuantizado.
- Licencia: el repositorio declara MIT, pero los pesos derivan de DeepSeek-V4.1-Flash y de la cabeza DSpark, que conservan la licencia del modelo base; conviene revisar esa licencia antes de un uso comercial.
- Idiomas soportados y longitud de contexto no documentados: no se pueden planificar aplicaciones multilingues o de contexto largo sin verificacion propia.
- Las diferencias de logits reportadas en compilacion (divergencia maxima de 15 en una secuencia larga) indican que la cuantizacion no es exacta en todas las generaciones, aunque el token greedy coincida.
- Adopcion muy baja segun las metricas de Hugging Face (167 descargas, 1 like), con poca comunidad para resolver incidencias.
- En Linux solo se lista un modelo de maquina (DGX Spark); otros equipos Linux "no estan soportados todavia" segun el autor.
- El servidor de la API escucha por defecto en todas las interfaces de red; hay que usar `--host 127.0.0.1` para restringirlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GreenBitAI/DeepSeek-V4.1-Flash-4bit-paged
- Release de `gbx_lm` para macOS: https://github.com/GreenBitAI/gbx-lm/releases/latest/download/gbx_lm-darwin-arm64.tar.gz
- Release de `gbx_lm` para Linux: https://github.com/GreenBitAI/gbx-lm/releases/latest/download/gbx_lm-linux-arm64.tar.gz
- Repositorio `gbx-lm`: https://github.com/GreenBitAI/gbx-lm
- Checkpoint base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash
- Checkpoint MLX cuantizado de origen: https://huggingface.co/pipenetwork/DeepSeek-V4.1-Flash-MLX-mixed-4_8bit
