# augen6/Qwen4-35B-A3B-LookAtMyQuant-5.3-51.6GB-FullTable

## Resumen

Qwen4-35B-A3B-LookAtMyQuant-5.3-51.6GB-FullTable es un checkpoint cuantizado y empaquetado del modelo base Qwen/Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) desarrollado originalmente por Alibaba Qwen. Este empaquetado lo publica el usuario augen6 bajo la herramienta LookAtMyQuant, y su objetivo es permitir la inferencia de un modelo de 35.000 millones de parametros totales con un pico de RAM de tan solo 5,3 GB, trasladando la mayor parte de los pesos a almacenamiento en disco y leyendolos bajo demanda.

La innovacion central es la separacion entre pesos "calientes" (capas densas, cabeza de salida, routers y los 1.956 expertos mas usados, unos 4,59 GB residentes) y pesos "frios" (los 8.284 expertos restantes, 9,57 GB en ficheros `layer_XX_cold.bin` alineados a 4.096 bytes). El checkpoint incluye tres modos de router conmutables (stock, balanced, fast) que intercambian tasa de acierto en cache por velocidad y fidelidad.

Es relevante porque demuestra una via practica para ejecutar un MoE de gran tamano en hardware con memoria muy limitada (Apple Silicon o GPUs de consumo), a costa de un throughput bajo (3,4-3,7 tokens/s en H100) y de depender de una libreria especifica (`lookatmyquant >= 0.6.2`). No es un modelo nuevo, sino una distribucion alternativa del mismo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con tablas dispersas; empaquetado tipo trellis con streaming desde disco |
| Parametros totales | 35B (segun nombre del modelo base); no se detalla el desglose exacto |
| Parametros activos | A3B (aproximadamente 3B activos por token, segun el nombre del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Empaquetado propio LookAtMyQuant; tablas dispersas en BF16 de 16 bits; vision en tiers 2.5bpw, 4.0bpw, 5.5bpw y bf16; MTP companion en 3 bits |
| Idiomas soportados | en (segun la model card y los tags) |
| Licencia | no disponible |
| Formato de pesos | safetensors (`steering.safetensors`) mas ficheros binarios `layer_XX_cold.bin`; libreria `trellis` / `lookatmyquant` |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con enrutamiento por token. Este checkpoint no reentrena el modelo: parte de los pesos verificados de LookAtMyQuant v4 (14,0 GB FullTable) y los reorganiza en un split de streaming. Las capas densas, la cabeza de salida, los routers conmutables y los 1.956 expertos mas calientes permanecen en memoria (4,59 GB), mientras que los 8.284 expertos frios se sirven desde disco con una cache LRU de 256 MB para expertos frios.

Incluye dos tablas dispersas que se mantienen intactas en BF16 sobre disco: un embedding de tokens de entrada de 1,02 GB (streameado con 0 MB de RAM) y una tabla compartida de n-gramas de capa 1 de 40,96 GB, alojada en el repositorio separado ngram-bf16. El total en disco es de 56,18 GB. El paquete incorpora decodificacion especulativa nativa opcional (Multi-Token Prediction, MTP) mediante un companion de 373,6 MB en 3 bits que alcanza 3,054 tokens por paso de verificacion, con muestreo greedy y por temperatura sin perdida. No se detallan en la informacion disponible los datos de entrenamiento (numero de tokens, composicion, RLHF/DPO) del modelo base.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline `text-generation`, tag `conversational`).
- Razonamiento matematico: la model card reporta resultados en AIME 2025.
- Razonamiento cientifico de nivel avanzado: GPQA Diamond reportado al 87,71%.
- Generacion de codigo: resultados en LiveCodeBench v6.
- Conocimiento factual de cola larga: evaluado con PopQA y SimpleQA.
- Vision multimodal opcional mediante `--image`, con tiers de precision bf16, 5.5bpw, 4.0bpw y 2.5bpw y modos de memoria offload, stream, resident y cpu.
- Decodificacion especulativa nativa (MTP) opcional con `--mtp`.
- Tres modos de router (`stock`, `balanced`, `fast`) para ajustar el equilibrio entre fidelidad y velocidad.
- Capacidades multilingues: la model card solo declara ingles (`en`); no se confirman otros idiomas.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia en Apple Silicon con memoria unificada limitada: el checkpoint esta pensado para ejecutarse con MLX y un pico de 5,3 GB de RAM, lo que permite cargar un MoE de 35B en equipos donde no cabria de otra forma. Se usaria con `lamq generate` en modo `stock` para maxima fidelidad.
- Despliegue en GPUs de consumo con VRAM reducida: en CUDA el pico medido en H100 es de 5,19-5,20 GB de VRAM, por lo que cabria en GPUs con 8 GB o mas, a costa de leer entre 79 y 145 MB por token desde disco.
- Razonamiento matematico asistido en local: util para resolver problemas de competicion (AIME 2025) o calculo paso a paso, como el ejemplo de la model card ("What is 17 times 23? Show the steps").
- Analisis de graficos e imagenes: con `--image` y el tier de vision bf16 (893,1 MB) se pueden hacer preguntas sobre charts o capturas, manteniendo 0 MB residentes durante la decodificacion de texto en modos `offload` y `stream`.
- Investigacion sobre cuantizacion y streaming de MoE: el checkpoint sirve como banco de pruebas para estudiar el impacto de los modos de router en la tasa de acierto de cache (62,9% en stock, 80,1% en fast) y en la KL de pensamiento (0,0128 vs 0,0386 nats/token).
- Evaluacion de fidelidad factual en cola larga: con la tabla de n-gramas compartida se pueden reproducir las metricas de PopQA y SimpleQA (29,00% de acierto retenido) para comparar variantes de empaquetado.
- Prototipado de asistentes con contexto conversacional en entornos con poca memoria, aceptando un throughput bajo (3,4-3,7 tokens/s en H100) a cambio de no requerir hardware de gama alta.

## Benchmarks y rendimiento

Datos reportados en la model card para el checkpoint empaquetado (modo `stock` salvo indicacion):

| Metrica | Valor |
|---|---|
| PopQA + SimpleQA (precision factual retenida) | 29,00% (87/300) |
| KL factual de cola larga | 0,4839 |
| Media agrupada a 2 extracciones en `xhigh` (AIME 2025, GPQA Diamond, LiveCodeBench v6) | 84,19% |
| GPQA Diamond | 87,71% |

Rendimiento por modo de router (verificado en H100 CUDA):

| Modo | Tasa de acierto RAM+LRU (%) | Lectura de flash frio por token (MB) | KL de pensamiento retenido (nats/tok) | VRAM pico H100 (GB) | Decodificacion en caliente H100 (tok/s) |
|---|---:|---:|---:|---:|---:|
| stock | 62,9 | 144,7 | 0,0128 | 5,19 | 3,4 |
| balanced | 68,7 | 121,8 | 0,0372 | 5,19 | 3,5 |
| fast | 80,1 | 79,0 | 0,0386 | 5,20 | 3,7 |

No se han publicado resultados de MMLU ni HumanEval en la informacion disponible.

## Requisitos de hardware

- Pico de RAM: 5,30 GB (4,59 GB de pesos calientes + 256 MB de cache LRU de expertos frios + aproximadamente 0,45 GB de KV cache y overhead de runtime).
- Almacenamiento: 15,2 GB de repositorio; 56,18 GB en disco contando la tabla de n-gramas compartida de 40,96 GB y el embedding de 1,02 GB.
- VRAM en GPU: 5,19-5,20 GB de VRAM pico asignada en H100 CUDA, sin VRAM extra para la tabla de n-gramas.
- GPU recomendadas: H100 (verificado), cualquier GPU NVIDIA con al menos 6-8 GB de VRAM para el split residente; Apple Silicon via MLX.
- Cabe en GPUs de consumo: si, siempre que se disponga de 8 GB o mas de VRAM y almacenamiento rapido (SSD) para el streaming de expertos frios.
- Opciones de despliegue: libreria `lookatmyquant >= 0.6.2` (con extra `[cuda]` para NVIDIA), backend MLX para Apple Silicon y backend CUDA. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Throughput: 3,4-3,7 tokens/s en H100 en decodificacion en caliente, segun el modo de router. Latencia no disponible.
- MTP opcional: companion de 373,6 MB en 3 bits, 3,054 tokens por paso de verificacion (requiere `lookatmyquant >= 0.7.0`).
- Vision opcional: tier bf16 de 893,1 MB; con modos `offload` y `stream` no consume RAM residente durante la decodificacion de texto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-LookAtMyQuant-5.3-51.6GB-FullTable (este) | 35B totales, ~3B activos | no disponible | 84,19% media xhigh; 3,4-3,7 tok/s en H100 | no disponible | Hugging Face, libreria lookatmyquant |
| Qwen4-35B-A3B-LookAtMyQuant-14.0GB-FullTable | 35B totales, ~3B activos | no disponible | 29,00% PopQA+SimpleQA; KL 0,4839 | no disponible | Hugging Face |
| Qwen4-35B-A3B-LookAtMyQuant-5.3-17.5GB | 35B totales, ~3B activos | no disponible | no disponible | no disponible | Hugging Face (descarga compacta de 22,09 GB) |
| Qwen/Qwen4-35B-A3B (base) | 35B totales, ~3B activos | no disponible | no disponible | no disponible | Hugging Face |

Las variantes comparadas son empaquetados del mismo modelo base, no modelos distintos; la informacion disponible no incluye alternativas de otros fabricantes con las que comparar parametros, contexto o rendimiento de forma fiable.

## Limitaciones y advertencias

- Dependencia estricta de la libreria `lookatmyquant` (>= 0.6.2 para el split; >= 0.7.0 para MTP y vision). No es compatible con stacks estandar como transformers, vLLM o llama.cpp segun la informacion disponible.
- Throughput muy bajo (3,4-3,7 tokens/s en H100) por el streaming de expertos desde disco; requiere almacenamiento rapido y puede degradarse con discos lentos.
- El modo `fast` reduce la fidelidad: la KL de pensamiento pasa de 0,0128 a 0,0386 nats/token y la precision factual de cola larga cae respecto a `stock`.
- Precision factual limitada: 29,00% en PopQA+SimpleQA, lo que implica un riesgo notable de alucinacion en preguntas factuales de cola larga.
- Idiomas: solo se declara ingles; no hay evidencia de rendimiento en castellano ni en otros idiomas.
- Licencia no disponible: no se puede confirmar el uso comercial; ademas la licencia del modelo base Qwen no se detalla en la informacion proporcionada.
- Longitud de contexto no disponible, lo que impide garantizar conversaciones o documentos largos.
- El checkpoint se publica bajo un autor distinto (augen6) al de los repositorios referenciados (shinmegamiboson), con 0 descargas y 0 likes; la verificacion de integridad recae en el usuario.
- La tabla de n-gramas compartida (40,96 GB) se descarga aparte y se cachea una sola vez; su ausencia o corrupcion afecta a la fidelidad factual.
- Fechas de creacion y actualizacion (2026-12-12) posteriores a la fecha actual: tratar con cautela la procedencia y vigencia del repositorio.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/augen6/Qwen4-35B-A3B-LookAtMyQuant-5.3-51.6GB-FullTable
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- LookAtMyQuant v4 14.0 GB FullTable: https://huggingface.co/shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-14.0GB-FullTable
- Tabla de n-gramas BF16: https://huggingface.co/shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-ngram-bf16
- Variante compacta 5.3-17.5GB: https://huggingface.co/shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-5.3-17.5GB
- Companion MTP: https://huggingface.co/shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-mtp
- Repositorio de vision: https://huggingface.co/shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-vision
- Repositorio de la libreria lookatmyquant: https://github.com/ShinMegamiBoson/lookatmyquant
