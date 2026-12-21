# beamster/NemoChonk-Nano-95B-A7B-Preview-Sushi

## Resumen

NemoChonk-Nano-95B-A7B-Preview-Sushi es un empaquetado cuantizado del modelo multimodal mistralai/NemoChonk-Nano-95B-A7B-Preview, publicado por el usuario beamster en Hugging Face. No es un modelo entrenado desde cero, sino una redistribucion en formatos propietarios (MXFP4, FAST6-G1 y FAST8) disenada especificamente para el motor de inferencia nativo de Apple Silicon llamado sushi, desarrollado por beamivalice. El objetivo es permitir ejecutar un modelo MoE de 95.000 millones de parametros totales y aproximadamente 7.000 millones activos en un Mac de 64 GB de RAM unificada.

El empaquetado ocupa 49,05 GiB (52,67 GB) en disco y combina cuantizacion MXFP4 para los expertos enrutados de las 28 capas MoE, FAST6-G1 (6,125 bits por peso) para el tronco y FAST8 (8,125 bpw) para el cabezal de salida, los embeddings y la torre de vision Pixtral de 30 capas. El contexto maximo declarado es de 1.048.576 tokens mediante cache KV DSA en FP8. La licencia heredada del modelo base es Apache 2.0.

Su relevancia radica en que demuestra una via practica para llevar modelos MoE de gran escala a hardware de consumo Apple con perdida de calidad medida y acotada (KLD medio de 0,007993 frente al modelo sin cuantizar), algo poco habitual en el ecosistema de cuantizacion para Mac.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (32 capas GDP + 8 capas DSA, torre de vision Pixtral de 30 capas, cabezal MTP especulativo) |
| Parametros totales | 95B (segun el nombre del modelo base) |
| Parametros activos | A7B, aproximadamente 7B activos (top-10 sobre 512 expertos en 28 capas MoE) |
| Longitud de contexto | Hasta 1.048.576 tokens (cache KV DSA en FP8 + indexador en FP8) |
| Tipos de cuantizacion | MXFP4 (expertos enrutados), FAST6-G1 a 6,125 bpw (tronco y proyecciones MTP), FAST8 a 8,125 bpw (lm_head, embeddings y torre de vision), BF16/F32 (routers, indexadores DSA, normas y convoluciones) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Formato propietario de sushi (MXFP4, FAST6-G1, FAST8); no se distribuye en safetensors ni GGUF |
| Tamano en disco | 49,05 GiB (52,67 GB) |
| Entrada multimodal | Imagen y texto (pipeline image-text-to-text) |
| Motor de inferencia | sushi 1.11+ sobre Apple Silicon con macOS 26.2 o superior |

## Arquitectura y entrenamiento

El modelo base es una arquitectura MoE multimodal de Mistral AI con dos tipos de capas de atencion o procesamiento: 32 capas GDP y 8 capas DSA (DeepSeek Sparse Attention, segun la nomenclatura de los indexadores DSA mencionados). El bloque MoE consta de 28 capas con 512 expertos enrutados cada una y seleccion top-10, lo que explica la relacion 95B totales / 7B activos. Incluye un cabezal MTP (multi-token prediction) pensado para decodificacion especulativa, y una torre de vision Pixtral de 30 capas con 213 capas lineales.

Esta ficha corresponde a una cuantizacion, no a un entrenamiento nuevo: no se dispone de informacion sobre el dataset, el numero de tokens de preentrenamiento ni si hubo RLHF o DPO en el modelo base. La innovacion tecnica del empaquetado es la asignacion diferenciada de precision por modulo: los expertos, que dominan el peso total (44,90 GB), se comprimen a MXFP4; el tronco usa FAST6-G1; y las capas mas sensibles (embeddings, lm_head y vision) se mantienen en FAST8. El autor reporta que el resultado es "practicamente sin perdida, no bit-exacto", con un KLD medio de 0,007993 y una coincidencia top-1 del 96,73% frente al modelo sin cuantizar en 4.096 posiciones.

## Capacidades

- Generacion de texto y razonamiento multimodal: acepta imagenes y texto como entrada (pipeline image-text-to-text).
- Razonamiento y matematicas: el autor reporta KLD de 0,00273 y coincidencia top-1 del 98,83% en la categoria math frente al modelo original.
- Generacion de codigo: categoria code evaluada con KLD de 0,00774 y top-1 del 96,88%.
- Capacidad multilingue: existe una categoria multilingual en la evaluacion de calidad, aunque la lista de idiomas soportados no esta disponible.
- Decodificacion especulativa mediante cabezal MTP incluido en el empaquetado (activable o desactivable con --no-mtp).
- Vision: torre Pixtral de 30 capas incluida, con resolucion maxima de 1540x1540 y pico transitorio de codificacion de hasta 2,44 GiB.
- Contexto largo: hasta 1.048.576 tokens con cache KV DSA en FP8 (5.280 B/token, 6.436 B/token con MTP).
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente multimodal local en Mac de 64 GB: el modelo cabe 100% en RAM con vision y MTP activados (50,5 GiB de factura estatica), lo que permite procesar imagenes y texto sin conexion a la nube en un equipo de escritorio Apple Silicon.
- Analisis de documentos largos: con hasta 1.048.576 tokens de contexto y un coste de solo 805 MiB adicionales por cada 128k tokens de KV, es adecuado para resumir o consultar repositorios completos, expedientes o libros tecnicos en una sola pasada.
- Generacion de codigo asistida en local: la categoria code mantiene un 96,88% de coincidencia top-1 con el modelo original, suficiente para autocompletado y refactorizacion en entornos donde no se permite enviar codigo a servicios externos.
- Razonamiento matematico y STEM: las categorias math (98,83% top-1) y stem (97,66% top-1) son las de mayor fidelidad tras la cuantizacion, por lo que el modelo es apto para resolucion de problemas tecnicos y tutorizacion.
- Prototipado de agentes con decodificacion especulativa: el cabezal MTP incluido acelera la generacion en el motor sushi y permite experimentar con flujos multi-paso en un solo equipo.
- Investigacion sobre cuantizacion MoE: el empaquetado y sus metricas de KLD por categoria sirven como referencia reproducible para estudiar el impacto de MXFP4 en expertos y FAST6/FAST8 en el tronco.
- Despliegue con vision desactivada en Mac de 64 GB sin ajustes de sistema: con --no-vision --no-mtp la factura baja a 47,2 GiB, lo que permite ejecucion 100% residente con la configuracion por defecto de macOS.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor publica unicamente metricas de fidelidad de la cuantizacion frente al modelo base sin cuantizar, sobre 16 prompts y 4.096 posiciones:

| Metrica global | Valor |
|---|---|
| KLD medio (4.096 posiciones) | 0,007993 |
| Coincidencia top-1 | 96,73% |
| NLL | 0,270591 |
| Similitud coseno | 0,997098 |
| KLD en posiciones confiadas (3.969/4.096) | 0,006996 |
| Top-1 en posiciones confiadas | 96,93% |

| Categoria | KLD medio | Top-1 | Similitud coseno |
|---|---:|---:|---:|
| code | 0,00774 | 96,88% | 0,99714 |
| math | 0,00273 | 98,83% | 0,99817 |
| reasoning | 0,00916 | 95,90% | 0,99508 |
| design | 0,01022 | 96,88% | 0,99722 |
| wikitext | 0,00752 | 95,90% | 0,99715 |
| multilingual | 0,00693 | 97,27% | 0,99737 |
| story | 0,01236 | 94,53% | 0,99706 |
| stem | 0,00728 | 97,66% | 0,99760 |

## Requisitos de hardware

- VRAM/RAM unificada: 48,98 GiB de pesos residentes (vision y MTP activados); factura estatica total de 50,5 GiB con warmup, estado GDP, rollback MTP y scratch de prefill. Con --no-vision baja a 48,9 GiB y con --no-vision --no-mtp a 47,2 GiB.
- Memoria por contexto: 128k tokens anaden 805 MiB con MTP (660 MiB sin MTP); 256k anaden 1,57 GiB (1,29 GiB sin MTP). Pico transitorio de codificacion de imagen de hasta 2,44 GiB a 1540x1540.
- Mac de 64 GB: ejecucion 100% residente con vision, MTP y 128k de contexto requiere `sudo sysctl iogpu.wired_limit_mb=57344` (limite de 56 GiB cableados). Sin ese ajuste, con el tope de GPU de 48 GiB de macOS, funciona mediante la cache de expertos Cooler (aproximadamente 89% de expertos residentes) o con --no-vision --no-mtp.
- Mac de 96 GB o superior: ejecucion 100% residente sin ajustes, con margen para alta concurrencia y cache de prefijos en RAM.
- GPU no Apple: no soportado. El empaquetado depende del motor sushi, que requiere Apple Silicon y macOS 26.2 o superior.
- Opciones de despliegue: exclusivamente sushi 1.11+ (motor nativo de Apple Silicon). No hay soporte para vLLM, llama.cpp, Ollama ni TGI con estos pesos.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-Sushi | 95B totales / ~7B activos | 1.048.576 tokens | Propietario sushi (MXFP4/FAST6/FAST8) | Apache 2.0 | Hugging Face, solo Apple Silicon |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95B totales / ~7B activos | No disponible | Pesos originales de Mistral AI | Apache 2.0 | Hugging Face, modelo base sin cuantizar |
| Alternativas cuantizadas para Mac de otros MoE de ~100B | No disponible | No disponible | No disponible | No disponible | No disponible |

La unica comparacion directa documentada es con el modelo base sin cuantizar: el empaquetado Sushi reduce el peso a 49,05 GiB con un KLD medio de 0,007993. No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion es "practicamente sin perdida", no bit-exacta: se pierde aproximadamente un 3,27% de coincidencia top-1 frente al modelo original, con el peor resultado en la categoria story (94,53% top-1, KLD 0,01236).
- Dependencia total del motor sushi 1.11+ y de macOS 26.2 o superior sobre Apple Silicon; los pesos no son utilizables en CUDA, ROCm ni en herramientas estandar como llama.cpp o vLLM.
- En un Mac de 64 GB sin ajustar el limite de memoria cableada, parte de los expertos no residen en RAM y se sirven desde la cache Cooler, lo que puede afectar a la latencia.
- El contexto maximo de 1.048.576 tokens implica un consumo de KV de 5.280 B/token (6.436 B/token con MTP); a maxima longitud el coste de memoria crece de forma significativa.
- La codificacion de imagenes a resolucion maxima (1540x1540) requiere hasta 2,44 GiB transitorios, lo que puede provocar presion de memoria en Mac de 64 GB con contexto largo activo.
- No se dispone de informacion sobre sesgos, tasas de alucinacion, idiomas soportados ni comportamiento en tool calling; deben evaluarse antes de usar el modelo en produccion.
- Licencia Apache 2.0 heredada del modelo base: permite uso comercial, pero conviene conservar el archivo LICENSE y las atribuciones a Mistral AI, beamivalice y ddalcu.
- El modelo base es una version "Preview", por lo que su comportamiento puede cambiar en versiones posteriores.

## Enlaces

- Hugging Face: https://huggingface.co/beamster/NemoChonk-Nano-95B-A7B-Preview-Sushi
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Motor sushi: https://github.com/beamivalice/sushi
- Documentacion de uso de sushi: https://github.com/beamivalice/sushi/blob/main/docs/usage.md
- mlx-serve: https://github.com/ddalcu/mlx-serve
