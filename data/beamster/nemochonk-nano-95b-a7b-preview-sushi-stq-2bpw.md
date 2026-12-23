# beamster/NemoChonk-Nano-95B-A7B-Preview-Sushi-STQ-2bpw

## Resumen

NemoChonk-Nano-95B-A7B-Preview-Sushi-STQ-2bpw es una cuantizacion agresiva del modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview, publicada por el usuario beamster. Se trata de una version comprimida a 2,00 bits por peso (bpw) en el formato STQ PAIR1 para los expertos enrutados, con el tronco y el cabezal de salida en FAST6-G1 (6,125 bpw) y la torre de vision Pixtral en FAST8 (8,125 bpw). El resultado ocupa 26,99 GiB en disco (28,98 GB) y esta disenado para ejecutarse integramente en memoria en Macs de 32, 36 o 48 GB de RAM.

El modelo base es un MoE de Mistral AI con 95.000 millones de parametros totales y 7.000 millones activos, con capacidad de contexto de hasta 1.048.576 tokens mediante cache KV FP8 con DSA e indexador FP8. La cuantizacion permite ejecutar un modelo de esta escala en hardware Apple Silicon de consumo, algo inviable con los pesos en BF16 (que requeririan del orden de 190 GB). La relevancia actual radica en que demuestra que es posible mantener una fidelidad razonable (KLD medio de 0,0799 y 90,04 % de coincidencia top-1 frente a la referencia sin cuantizar) con una compresion de aproximadamente 7x.

La ficha describe la cuantizacion, no el modelo base; los datos de arquitectura y entrenamiento del original no estan detallados en la informacion disponible y se indican como tales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mezcla de Expertos) con 28 capas MoE, 512 expertos, top-10; tronco con 32 GDP + 8 DSA; torre de vision Pixtral de 30 capas |
| Parametros totales | 95B (modelo base) |
| Parametros activos | 7B (modelo base) |
| Longitud de contexto | Hasta 1.048.576 tokens (cache KV FP8 DSA + indexador FP8) |
| Tipos de cuantizacion | STQ PAIR1 a 2,00 bpw (expertos enrutados); FAST6-G1 a 6,125 bpw (tronco, lm_head, embeddings, MTP); FAST8 a 8,125 bpw (torre de vision); BF16/F32 sin tocar (routers, indexadores DSA, normas y convoluciones) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Formato propietario de sushi (no safetensors ni GGUF); tamano del repo 29,0 GB |

Desglose de almacenamiento por componente:

| Componente | Cuantizacion | Tamano |
|---|---|---|
| Expertos enrutados (28 capas MoE x 512, top-10) | PAIR1 STQ | 22,44 GB (20,90 GiB) |
| Tronco (32 GDP + 8 DSA + proyecciones compartidas/latentes) | FAST6-G1 (6,125 bpw) | 2,65 GB (2,47 GiB) |
| lm_head + tok_embeddings | FAST6-G1 (6,125 bpw) | 1,24 GB (1,15 GiB) |
| Cabezal especulativo MTP | FAST6-G1 + PAIR1 | 0,86 GB (0,80 GiB) |
| Torre de vision Pixtral 30L (213 lineales) | FAST8 (8,125 bpw) | 1,70 GB (1,58 GiB) |
| Routers, indexadores DSA, normas y convoluciones | BF16 / F32 | 0,02 GB |
| Total en disco | — | 26,99 GiB (28,98 GB) |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura de mezcla de expertos con 28 capas MoE y 512 expertos por capa, activando los 10 principales (top-10) en cada token. El tronco combina 32 capas GDP y 8 capas DSA, e incorpora proyecciones compartidas y latentes. Incluye un cabezal especulativo MTP (multi-token prediction) para decodificacion especulativa, y una torre de vision Pixtral de 30 capas con 213 capas lineales para el procesamiento de imagenes. La atencion utiliza DSA con indexador y cache KV en FP8, lo que permite alcanzar el contexto de 1.048.576 tokens con un coste de aproximadamente 5.280 bytes por token (6.436 bytes por token con MTP activado).

No se dispone de informacion sobre los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO) ni sobre innovaciones de entrenamiento mas alla de lo inferible de la arquitectura. La cuantizacion en si es una innovacion de despliegue: combina STQ PAIR1 para los expertos (donde se concentra el 77 % del almacenamiento) con FAST6-G1 y FAST8 para las partes mas sensibles, dejando routers, indexadores y normas en precision completa para preservar el enrutamiento y la estabilidad numerica.

## Capacidades

- Generacion de texto y razonamiento en el modelo base (categorias evaluadas: razonamiento, matematicas, STEM, codigo, diseno, historia, wikitext, multilingue).
- Procesamiento de imagen y texto (pipeline image-text-to-text), gracias a la torre de vision Pixtral de 30 capas.
- Capacidad multilingue, segun la categoria `multilingual` evaluada en la comparativa de calidad.
- Generacion de codigo y matematicas, con fidelidad top-1 del 91,21 % en codigo y 93,55 % en matematicas frente a la referencia.
- Decodificacion especulativa mediante cabezal MTP incluido en el paquete.
- Contexto largo de hasta 1.048.576 tokens con coste reducido por token.
- Soporte de tool calling y comportamiento de agente: no disponible en la informacion proporcionada (el modelo base no detalla estas capacidades en la ficha).

## Casos de uso

- Inferencia local en Mac de 32, 36 o 48 GB: el modelo cabe integramente en memoria (28,5 GiB estaticos con vision y MTP activos) y permite ejecutar un MoE de 95B en hardware de consumo sin GPU dedicada, usando el motor sushi nativo de Apple Silicon.
- Asistente multimodal en escritorio: con la torre de vision activa, el modelo puede procesar imagenes y texto en local, util para analisis de capturas, documentos escaneados o diagramas sin enviar datos a la nube.
- Analisis de documentos largos: el contexto de 1.048.576 tokens permite cargar libros completos, expedientes o bases de codigo extensas; a 128k el coste adicional de cache KV es de solo 805 MiB con MTP.
- Desarrollo de codigo asistido en local: la fidelidad top-1 del 91,21 % en la categoria de codigo frente al modelo sin cuantizar lo hace adecuado para autocompletado y generacion de codigo en entornos sin conexion.
- Prototipado de agentes con razonamiento multi-paso: la decodificacion especulativa MTP reduce la latencia en generaciones largas, y el contexto extenso permite mantener el historial de pasos intermedios.
- Investigacion sobre cuantizacion extrema: el paquete sirve como referencia reproducible para estudiar el compromiso entre compresion (2 bpw en expertos) y fidelidad (KLD de 0,0799), con metricas por categoria publicadas.
- Despliegue de privacidad en entornos regulados: al ejecutarse 100 % en local, es apto para procesar datos sensibles donde no se permite salida a servicios externos.

## Benchmarks y rendimiento

Evaluacion de calidad frente a la referencia sin cuantizar (mistralai/NemoChonk-Nano-95B-A7B-Preview), sobre 16 prompts y 4.096 posiciones (`8cat 16x256`):

| Metrica | Valor |
|---|---|
| KLD medio (4.096 posiciones) | 0,079859 |
| Coincidencia top-1 | 90,04 % |
| NLL | 0,356645 |
| Coseno | 0,981091 |
| KLD en posiciones confiadas (3.969 / 4.096) | 0,072941 |
| Top-1 en posiciones confiadas | 90,73 % |
| NLL en posiciones confiadas | 0,325484 |

Desglose por categoria:

| Categoria | KLD medio | Coincidencia top-1 |
|---|---:|---:|
| multilingue | 0,05232 | 92,38 % |
| matematicas | 0,06824 | 93,55 % |
| wikitext | 0,07540 | 87,50 % |
| codigo | 0,07650 | 91,21 % |
| diseno | 0,08171 | 89,84 % |
| historia | 0,09310 | 85,16 % |
| razonamiento | 0,09378 | 90,82 % |
| STEM | 0,09782 | 89,84 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible; las metricas anteriores miden fidelidad respecto al modelo base, no rendimiento absoluto en tareas.

## Requisitos de hardware

- VRAM/RAM estatica residente: 26,93 GiB (28,91 GB) con pesos, vision y MTP activos. Factura estatica total de preflight: 28,5 GiB con vision y MTP; 26,9 GiB con `--no-vision`; 26,1 GiB con `--no-vision --no-mtp`.
- Mac de 48 GB o mas: ejecucion 100 % residente sin ajustes (28,5 GiB estaticos por debajo del limite de GPU de macOS de 36,0 GiB).
- Mac de 36 GB: ejecucion 100 % residente con `sudo sysctl iogpu.wired_limit_mb=32000`, manteniendo vision y MTP.
- Mac de 32 GB: ejecucion 100 % residente con `sudo sysctl iogpu.wired_limit_mb=29000` y `--no-vision`.
- Coste de cache KV: 128k de contexto anaden 805 MiB con MTP (660 MiB sin MTP); 256k anaden 1,57 GiB (1,29 GiB sin MTP); aproximadamente 5.280 B/token en modo normal y 6.436 B/token con MTP.
- GPU dedicadas (A100, H100, RTX 4090): no disponible; el paquete esta disenado exclusivamente para Apple Silicon con el motor sushi.
- Opciones de despliegue: motor sushi v1.11.1 o superior sobre Apple Silicon con macOS 26.2 o posterior. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion / formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-Sushi-STQ-2bpw | 95B totales / 7B activos | 1.048.576 tokens | STQ PAIR1 2,00 bpw + FAST6/FAST8; formato sushi; 26,99 GiB | Apache 2.0 | Hugging Face (197 descargas) |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (referencia) | 95B totales / 7B activos | 1.048.576 tokens | Pesos sin cuantizar (BF16) | Apache 2.0 | Hugging Face |
| Alternativas de cuantizacion GGUF (Q4_K_M, etc.) | 95B totales / 7B activos | Depende del runtime | GGUF, tipicamente 4-5 bpw | Apache 2.0 (heredada) | No disponible en la informacion proporcionada |

La comparativa se limita al modelo base y a la familia de cuantizaciones; no se dispone de datos de modelos comparables de otros autores en la informacion proporcionada. Frente a la referencia sin cuantizar, esta version reduce el almacenamiento de aproximadamente 190 GB (estimacion BF16) a 26,99 GiB, con una perdida medida de 0,0799 KLD y 10 puntos porcentuales de coincidencia top-1.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al heredar del modelo base, arrastra los sesgos de este.
- Riesgo de alucinacion: la cuantizacion a 2 bpw en expertos introduce degradacion medible (KLD de 0,0799, top-1 del 90,04 %); las categorias de historia (85,16 %), STEM (89,84 %) y diseno (89,84 %) muestran la mayor divergencia.
- Limitaciones de contexto e idioma: el contexto maximo es de 1.048.576 tokens, pero el coste de cache KV crece con el uso (1,57 GiB a 256k con MTP). Los idiomas soportados no estan documentados.
- Restricciones de licencia: Apache 2.0, con atribucion a Mistral AI como autor del modelo base; uso comercial permitido segun los terminos de la licencia.
- Compatibilidad exclusiva: requiere Apple Silicon con macOS 26.2 o posterior y el motor sushi v1.11.1+; no es ejecutable en GPUs NVIDIA/AMD ni en runtimes estandar (vLLM, llama.cpp, Ollama, TGI).
- Formato propietario: los pesos no estan en safetensors ni GGUF, lo que limita la portabilidad y las herramientas de inspeccion o conversion.
- Ajuste de memoria en Macs de 32 y 36 GB: exige modificar `iogpu.wired_limit_mb` y, en 32 GB, desactivar la vision (`--no-vision`), lo que elimina la capacidad multimodal.
- Advertencia de produccion: la cuantizacion STQ PAIR1 es experimental y el modelo esta en estado Preview; conviene validar la calidad en el dominio concreto antes de desplegarlo.

## Enlaces

- Hugging Face: https://huggingface.co/beamster/NemoChonk-Nano-95B-A7B-Preview-Sushi-STQ-2bpw
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Motor sushi (beamivalice): https://github.com/beamivalice/sushi
- Documentacion de uso de sushi: https://github.com/beamivalice/sushi/blob/main/docs/usage.md
- mlx-serve (ddalcu): https://github.com/ddalcu/mlx-serve
