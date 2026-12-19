# beamster/NemoChonk-Nano-95B-A7B-Preview-Sushi-STQ-2bpw

## Resumen

NemoChonk-Nano-95B-A7B-Preview-Sushi-STQ-2bpw es una cuantizacion extrema del modelo multimodal mistralai/NemoChonk-Nano-95B-A7B-Preview, publicada por el usuario beamster el 18 de diciembre de 2026. Se trata de un MoE de 95.000 millones de parametros totales con 7.000 millones activos (de ahi el sufijo A7B) que procesa texto e imagenes (pipeline image-text-to-text) y que ha sido comprimido a 2,00 bits por peso (bpw) mediante el formato propietario Sushi STQ PAIR1, disenado para el motor de inferencia nativo de Apple Silicon llamado sushi.

El resultado ocupa 26,99 GiB (28,98 GB) en disco, lo que permite ejecutarlo completamente residente en memoria en un Mac de 48 GB o 36 GB, y con streaming de expertos por SSD en un Mac de 32 GB. La arquitectura del modelo base combina 28 capas MoE con 512 expertos y top-10, tronco hibrido con 32 capas GDP y 8 capas DSA, torre de vision Pixtral de 30 capas y cabeza especulativa MTP, con una ventana de contexto de hasta 1.048.576 tokens.

La relevancia de esta ficha radica en que demuestra que es posible llevar un modelo MoE multimodal de 95B a un portatil Apple Silicon con perdida de calidad moderada (KLD medio de 0,079859 y 90,04 % de acuerdo top-1 frente al modelo sin cuantizar), algo impensable con cuantizaciones convencionales de 4 u 8 bits. Sin embargo, la dependencia exclusiva del motor sushi y de macOS 26.2 o superior limita enormemente su portabilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido (28 capas MoE, 512 expertos, top-10; tronco con 32 capas GDP + 8 capas DSA; torre de vision Pixtral de 30 capas; cabeza especulativa MTP) |
| Parametros totales | 95B (segun el nombre del modelo base) |
| Parametros activos | 7B (segun el sufijo A7B) |
| Longitud de contexto | Hasta 1.048.576 tokens (cache KV DSA en FP8 + indexador FP8) |
| Tipos de cuantizacion | STQ PAIR1 a 2,00 bpw para expertos enrutados; FAST6-G1 a 6,125 bpw para tronco, embeddings y lm_head; FAST8 a 8,125 bpw para la torre de vision; routers, indexadores DSA, normas y convoluciones en BF16/F32 sin tocar |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Formato propietario Sushi STQ (no safetensors ni GGUF); tamano total en disco 26,99 GiB (28,98 GB) |

## Arquitectura y entrenamiento

El modelo base es un MoE multimodal de Mistral AI con 28 capas de mezcla de expertos, cada una con 512 expertos y top-10, lo que da los 95B totales y los 7B activos por token. El tronco combina 32 capas GDP (probablemente un mecanismo de atencion lineal o de estado recurrente) con 8 capas DSA (Deep Sparse Attention), lo que sugiere un diseno hibrido orientado a contexto muy largo. La torre de vision es una Pixtral de 30 capas con 213 capas lineales, lo que confirma el pipeline image-text-to-text. Ademas incorpora una cabeza especulativa MTP (multi-token prediction) para decodificacion especulativa.

La cuantizacion aplicada por beamster usa el formato Sushi STQ con dos esquemas: PAIR1 a 2,00 bpw para los expertos enrutados (22,44 GB, el 77 % del peso) y FAST6-G1 a 6,125 bpw para el tronco y embeddings (2,65 GB + 1,24 GB), mas FAST8 a 8,125 bpw para la torre de vision (1,70 GB). Los routers, indexadores DSA, normas y convoluciones se mantienen en BF16/F32 (0,02 GB) para preservar la precision de enrutamiento y normalizacion. La cabeza MTP se incluye con proyecciones FAST6-G1 y expertos PAIR1 (0,86 GB). No se dispone de informacion sobre el dataset de entrenamiento del modelo base ni sobre si se aplico RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento multi-paso, con modo de pensamiento (etiquetas think) segun la model card del modelo base.
- Procesamiento de imagenes y texto (image-text-to-text) mediante la torre de vision Pixtral de 30 capas.
- Generacion de codigo, matematicas y contenido STEM, con acuerdo top-1 frente al modelo sin cuantizar del 91,21 % en codigo, 93,55 % en matematicas y 89,84 % en STEM.
- Capacidades multilingues (acuerdo top-1 del 92,38 % en la categoria multilingual).
- Decodificacion especulativa mediante la cabeza MTP incluida en el paquete.
- Contexto de hasta 1.048.576 tokens con cache KV DSA en FP8.
- No se dispone de informacion explicita sobre soporte de tool calling o function calling en la informacion proporcionada.

## Casos de uso

- Inferencia local en Mac de 48 GB o 36 GB: el modelo cabe 100 % residente en memoria (28,5 GiB de factura estatica con vision y MTP activos), lo que permite ejecutar un MoE multimodal de 95B en un portatil Apple Silicon sin GPU dedicada. Es adecuado para desarrolladores que necesitan privacidad total y no quieren depender de la nube.
- Analisis de documentos con imagenes y contexto largo: gracias a la ventana de 1.048.576 tokens y a la torre de vision Pixtral, se pueden procesar contratos, informes o articulos cientificos con figuras y tablas en una sola pasada, manteniendo el contexto completo sin truncar.
- Asistente de codigo en local: el modelo mantiene un 91,21 % de acuerdo top-1 en codigo frente al modelo sin cuantizar, lo que lo hace util para autocompletado, revision de PRs y generacion de tests en entornos donde no se permite enviar codigo a servicios externos.
- Razonamiento matematico y STEM en investigacion: con un 93,55 % de acuerdo top-1 en matematicas y 89,84 % en STEM, es viable para resolver problemas de fisica, quimica o estadistica en cuadernos de investigacion que requieren confidencialidad.
- Generacion de contenido multilingue: el 92,38 % de acuerdo top-1 en la categoria multilingual lo hace adecuado para traduccion, redaccion y atencion al cliente en varios idiomas, aunque no se detallan los idiomas concretos.
- Prototipado de agentes con decodificacion especulativa: la cabeza MTP incluida acelera la generacion de tokens, lo que reduce la latencia en bucles de razonamiento multi-paso y llamadas a herramientas en entornos de desarrollo local.
- Evaluacion comparativa de cuantizaciones: el paquete incluye metricas detalladas de KLD y acuerdo top-1 por categoria, por lo que sirve como referencia para investigar el impacto de cuantizaciones a 2 bpw en modelos MoE multimodales.

## Benchmarks y rendimiento

La model card proporciona metricas de calidad de la cuantizacion frente al modelo sin cuantizar (mistralai/NemoChonk-Nano-95B-A7B-Preview) sobre 16 prompts y 4.096 posiciones (8 categorias x 16 x 256):

| Metrica | Valor |
|---|---|
| KLD medio (4.096 posiciones) | 0,079859 |
| Acuerdo top-1 | 90,04 % |
| NLL | 0,356645 |
| Similitud coseno | 0,981091 |
| KLD en posiciones confiadas (3.969/4.096) | 0,072941 |
| Acuerdo top-1 en posiciones confiadas | 90,73 % |
| NLL en posiciones confiadas | 0,325484 |

Desglose por categoria:

| Categoria | KLD medio | Acuerdo top-1 |
|---|---:|---:|
| multilingual | 0,05232 | 92,38 % |
| math | 0,06824 | 93,55 % |
| wikitext | 0,07540 | 87,50 % |
| code | 0,07650 | 91,21 % |
| design | 0,08171 | 89,84 % |
| story | 0,09310 | 85,16 % |
| reasoning | 0,09378 | 90,82 % |
| stem | 0,09782 | 89,84 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: 26,93 GiB (28,91 GB) de pesos estaticos residentes con vision y MTP activos; factura estatica total de 28,5 GiB con vision y MTP, 26,9 GiB con --no-vision y 26,1 GiB con --no-vision --no-mtp.
- Cache KV: 128k de contexto anaden 805 MiB con MTP (660 MiB sin MTP); 256k anaden 1,57 GiB con MTP (1,29 GiB sin MTP); coste por token de 5.280 B/tok (6.436 B/tok con MTP).
- Mac de 48 GB o superior: 100 % residente de serie con vision, MTP y 256k de contexto, sin ajustes (28,5 GiB por debajo del limite de GPU de macOS de 36,0 GiB).
- Mac de 36 GB: 100 % residente con --no-vision (26,9 GiB por debajo del limite de 27,0 GiB), o aproximadamente 93 % con vision; para 100 % residente con vision y MTP hay que ejecutar `sudo sysctl iogpu.wired_limit_mb=30720`.
- Mac de 32 GB: streaming de expertos por SSD mediante la cache Cooler (aproximadamente 79 % de expertos residentes), o 100 % residente con `sudo sysctl iogpu.wired_limit_mb=27648` y --no-vision.
- GPU dedicadas (A100, H100, RTX 4090): no disponible; el formato Sushi STQ solo lo soporta el motor sushi en Apple Silicon.
- Opciones de despliegue: exclusivamente el motor sushi v1.11.1 o superior sobre Apple Silicon con macOS 26.2 o posterior. No hay soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-Sushi-STQ-2bpw | 95B totales, 7B activos | 1.048.576 tokens | Sushi STQ (2 bpw) | Apache 2.0 | Solo motor sushi en Apple Silicon |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95B totales, 7B activos | No disponible | Pesos originales de Mistral AI (formato no detallado) | Apache 2.0 | Multiples motores compatibles con el formato base |
| Cuantizaciones GGUF de modelos MoE de ~70-100B (p. ej. a 2-4 bpw) | Variable | Variable | GGUF | Segun modelo base | llama.cpp, Ollama, LM Studio |

La comparativa con cuantizaciones GGUF es generica porque no se dispone de datos concretos de modelos equivalentes en la informacion proporcionada. La ventaja diferencial de esta ficha es el tamano minimo (26,99 GiB) para un 95B multimodal, a costa de perder portabilidad fuera de Apple Silicon.

## Limitaciones y advertencias

- Dependencia exclusiva del motor sushi v1.11.1 o superior y de macOS 26.2 o posterior: no es ejecutable en Linux, Windows ni GPU NVIDIA/AMD.
- Cuantizacion a 2,00 bpw en los expertos enrutados: el acuerdo top-1 medio es del 90,04 %, con categorias como story (85,16 %) y wikitext (87,50 %) por debajo del 90 %, lo que implica degradacion perceptible en generacion creativa y texto general.
- Riesgo de alucinacion aumentado en tareas de razonamiento y STEM (KLD de 0,09378 y 0,09782 respectivamente), por lo que no se recomienda su uso en produccion sin verificacion humana en dominios criticos.
- Idiomas soportados no disponibles: aunque la categoria multilingual obtiene 92,38 % de acuerdo top-1, no se detalla que idiomas cubre el modelo base.
- El modelo base es una version Preview: puede cambiar o desaparecer, y no se garantiza soporte a largo plazo.
- La licencia Apache 2.0 del modelo base se mantiene, pero el formato Sushi STQ y el motor sushi son proyectos de terceros (beamivalice) cuya licencia y estabilidad no se detallan en la informacion proporcionada.
- El modelo tiene 0 descargas y 0 likes en Hugging Face en el momento de la ficha, lo que indica que no ha sido validado por la comunidad.
- No se dispone de informacion sobre sesgos, dataset de entrenamiento ni evaluaciones de seguridad del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/beamster/NemoChonk-Nano-95B-A7B-Preview-Sushi-STQ-2bpw
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Motor sushi: https://github.com/beamivalice/sushi
- Documentacion de uso de sushi: https://github.com/beamivalice/sushi/blob/main/docs/usage.md
- mlx-serve (credito a ddalcu): https://github.com/ddalcu/mlx-serve
