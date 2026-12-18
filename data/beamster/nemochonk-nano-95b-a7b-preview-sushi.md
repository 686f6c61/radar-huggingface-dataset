# beamster/NemoChonk-Nano-95B-A7B-Preview-Sushi

## Resumen

NemoChonk-Nano-95B-A7B-Preview-Sushi es una cuantizacion empaquetada del modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview, publicada por el usuario beamster. No es un modelo entrenado desde cero, sino un checkpoint cuantizado y reorganizado especificamente para sushi, un motor de inferencia nativo para Apple Silicon. El objetivo es hacer viable un modelo MoE de 95.000 millones de parametros totales y 7.000 millones activos en un Mac de 64 GB de RAM unificada, algo imposible con los pesos en BF16 originales.

La cuantizacion combina varios formatos por componente: los expertos enrutados (28 capas MoE, 512 expertos, top-10) se almacenan en MXFP4, el tronco denso en FAST6-G1 (6,125 bits por peso) y el lm_head, embeddings y la torre de vision Pixtral de 30 capas en FAST8 (8,125 bits por peso). El resultado ocupa 49,05 GiB (52,67 GB) en disco y mantiene una calidad practicamente sin perdidas frente al modelo sin cuantizar, con un KLD medio de 0,007993 y una coincidencia top-1 del 96,73% en la evaluacion del autor.

Su relevancia es practica: permite ejecutar localmente un modelo multimodal de tipo image-text-to-text con contexto de hasta 1.048.576 tokens en hardware de consumo Apple, con soporte de decodificacion especulativa mediante una cabeza MTP incluida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (28 capas MoE con 512 expertos y top-10, tronco con 32 GDP + 8 DSA, torre de vision Pixtral de 30 capas) |
| Parametros totales | 95B (segun el nombre del modelo base) |
| Parametros activos | 7B (A7B, segun el nombre del modelo base) |
| Longitud de contexto | Hasta 1.048.576 tokens (cache KV DSA en FP8 + indexador FP8) |
| Tipos de cuantizacion | MXFP4 (expertos), FAST6-G1 a 6,125 bpw (tronco y proyecciones MTP), FAST8 a 8,125 bpw (lm_head, embeddings, torre de vision), BF16/F32 (routers, indexadores DSA, normas y convoluciones) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Formato empaquetado propietario para sushi (no GGUF ni safetensors estandar); tamano del repo 60,4 GB |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos (MoE) de Mistral AI: 95.000 millones de parametros totales con 7.000 millones activos por token, 28 capas MoE con 512 expertos enrutados y seleccion top-10. El tronco combina 32 capas GDP y 8 capas DSA (atención dispersa), lo que explica el contexto de hasta 1.048.576 tokens con una cache KV en FP8 de 5.280 bytes por token (6.436 bytes por token con MTP). Incluye una torre de vision Pixtral de 30 capas (213 proyecciones lineales, con patch_conv y normas en BF16), lo que lo convierte en un modelo multimodal image-text-to-text.

Esta ficha corresponde a una cuantizacion, no a un entrenamiento nuevo: no hay datos sobre tokens de entrenamiento, composicion del dataset ni fases de RLHF o DPO en la informacion disponible. La innovacion tecnica principal de este checkpoint es el esquema de cuantizacion mixta por componente (MXFP4 para expertos, FAST6-G1 para el tronco, FAST8 para capas sensibles) y la inclusion de una cabeza MTP para decodificacion especulativa, todo empaquetado para el motor sushi en Apple Silicon. La evaluacion del autor reporta un KLD medio de 0,007993, top-1 del 96,73%, NLL de 0,270591 y similitud coseno de 0,997098 frente al modelo sin cuantizar en 4.096 posiciones; en posiciones confiables (3.969 de 4.096) el KLD baja a 0,006996 y el top-1 sube al 96,93%.

## Capacidades

- Generacion de texto y razonamiento multi-paso, con calidad practicamente equivalente al modelo base sin cuantizar segun la evaluacion de KLD del autor.
- Procesamiento de imagenes y texto (pipeline image-text-to-text) mediante la torre de vision Pixtral de 30 capas, con resolucion de entrada de hasta 1540x1540.
- Codigo y matematicas: las categorias code y math obtienen KLD de 0,00774 y 0,00273 respectivamente frente al modelo original.
- Capacidad multilingue: la categoria multilingual del benchmark interno obtiene KLD de 0,00693 y top-1 del 97,27%; los idiomas concretos no estan disponibles.
- Decodificacion especulativa mediante cabeza MTP incluida en el paquete, que acelera la generacion a costa de 1.156 bytes adicionales por token de contexto.
- Contexto largo de hasta 1.048.576 tokens con cache KV en FP8 e indexador DSA en FP8.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente local multimodal en un Mac de 64 GB: el modelo procesa imagenes y texto en local sin depender de la nube, con la torre de vision activada y un pico transitorio de 2,44 GiB en la codificacion de imagenes a resolucion maxima (1540x1540).
- Analisis de documentos extensos: con contexto de hasta 1.048.576 tokens y una cache KV de 5.280 bytes por token, se pueden cargar libros tecnicos, contratos o repositorios completos en una sola ventana; 128k de contexto anaden solo 805 MiB con MTP.
- Generacion de codigo en local: la categoria code mantiene un top-1 del 96,88% frente al modelo sin cuantizar, adecuado para autocompletado y revision de codigo en un entorno de desarrollo sin conexion.
- Razonamiento matematico asistido: la categoria math presenta el KLD mas bajo del benchmark (0,00273) y top-1 del 98,83%, lo que lo hace apropiado para resolucion de problemas paso a paso en local.
- Investigacion sobre cuantizacion MoE: el checkpoint sirve como caso de estudio de cuantizacion mixta por componente (MXFP4 + FAST6-G1 + FAST8) con metricas de degradacion publicadas por categoria.
- Despliegue en estaciones de trabajo Apple Silicon de 96 GB o mas: con 100% de los pesos residentes sin ajustes, admite alta concurrencia y cache de prefijos en RAM para servidores de inferencia internos.
- Prototipado de pipelines image-text-to-text: al ser un modelo de 7B parametros activos, la latencia por token es la de un modelo mucho menor que sus 95B totales, util para experimentar con entrada de imagenes y texto combinados.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son la evaluacion de fidelidad de la cuantizacion frente al modelo sin cuantizar (8 categorias, 16 prompts, 4.096 posiciones):

| Categoria | Mean KLD | Top-1 Agreement | Cosine Similarity |
|---|---:|---:|---:|
| code | 0,00774 | 96,88% | 0,99714 |
| math | 0,00273 | 98,83% | 0,99817 |
| reasoning | 0,00916 | 95,90% | 0,99508 |
| design | 0,01022 | 96,88% | 0,99722 |
| wikitext | 0,00752 | 95,90% | 0,99715 |
| multilingual | 0,00693 | 97,27% | 0,99737 |
| story | 0,01236 | 94,53% | 0,99706 |
| stem | 0,00728 | 97,66% | 0,99760 |
| **Global (4.096 posiciones)** | **0,007993** | **96,73%** | **0,997098** |

En posiciones confiables (3.969 de 4.096): KLD 0,006996, top-1 96,93%, NLL 0,247279. Como referencia, mantener el tronco denso en FAST8 da 0,005676 KLD y 96,83% top-1. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM: 49,05 GiB (52,67 GB) de pesos en disco; factura estatica medida de 50,5 GiB con vision y MTP activados, 48,9 GiB con --no-vision y 47,2 GiB con --no-vision --no-mtp.
- Mac de 64 GB: modo 100% residente con vision, MTP y contexto de 128k requiere sudo sysctl iogpu.wired_limit_mb=57344 (limite de 56 GiB cableados; 50,5 GiB estaticos + 0,8 GiB de KV a 128k + 2,4 GiB de pico de vision).
- Mac de 64 GB con macOS de serie (sin sysctl, limite GPU de 48 GiB): funciona con la cache de expertos Cooler (aproximadamente el 89% de los expertos residentes en RAM), o con --no-vision --no-mtp para 47,2 GiB 100% residentes.
- Mac de 96 GB o mas: 100% residente sin ajustes, con margen para alta concurrencia y cache de prefijos en RAM.
- Coste de contexto: 128k anaden 805 MiB con MTP (660 MiB sin MTP); 256k anaden 1,57 GiB (1,29 GiB sin MTP).
- Despliegue: exclusivamente con el motor sushi 1.11 o superior sobre Apple Silicon con macOS 26.2 o posterior. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato/plataforma | Licencia |
|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-Sushi | 95B totales / 7B activos | 1.048.576 tokens | sushi, Apple Silicon | Apache 2.0 |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95B totales / 7B activos | No disponible | Pesos sin cuantizar (modelo base) | Apache 2.0 |
| Alternativas de otros autores | No disponible | No disponible | No disponible | No disponible |

La unica comparacion documentada es frente a su modelo base sin cuantizar, con la degradacion medida en la tabla de benchmarks. No hay datos de rendimiento frente a otros modelos de la misma categoria en la informacion disponible.

## Limitaciones y advertencias

- Es una cuantizacion practicamente sin perdidas pero no bit-exact: el KLD medio de 0,007993 implica pequenas divergencias frente al modelo original, con la categoria story como la mas afectada (KLD 0,01236, top-1 94,53%).
- Dependencia total del motor sushi 1.11+ y de Apple Silicon con macOS 26.2 o posterior; el formato empaquetado no es compatible con ecosistemas estandar como GGUF, vLLM o llama.cpp.
- En un Mac de 64 GB con la configuracion de serie (limite GPU de 48 GiB) no todos los expertos caben en RAM y se depende de la cache Cooler, con posible impacto en latencia.
- El contexto maximo de 1.048.576 tokens exige memoria adicional de cache KV proporcional (5.280 B/token en FP8), lo que puede agotar la RAM disponible en equipos de 64 GB.
- Los idiomas soportados no estan documentados; aunque la categoria multilingual del benchmark interno es buena, no se puede confirmar cobertura de idiomas concretos.
- Riesgo de alucinacion y sesgos: no hay informacion especifica sobre el modelo base ni sobre la cuantizacion en la informacion disponible.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base es una preview de Mistral AI y su disponibilidad o condiciones podrian cambiar.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que la validacion por parte de la comunidad es nula.

## Enlaces

- Hugging Face: https://huggingface.co/beamster/NemoChonk-Nano-95B-A7B-Preview-Sushi
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Motor sushi: https://github.com/beamivalice/sushi
- Documentacion de uso de sushi: https://github.com/beamivalice/sushi/blob/main/docs/usage.md
- mlx-serve: https://github.com/ddalcu/mlx-serve
