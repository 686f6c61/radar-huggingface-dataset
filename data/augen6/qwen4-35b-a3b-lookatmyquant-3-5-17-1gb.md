# augen6/Qwen4-35B-A3B-LookAtMyQuant-3.5-17.1GB

## Resumen

Qwen4-35B-A3B-LookAtMyQuant-3.5-17.1GB es una cuantizacion extrema del modelo base Qwen/Qwen4-35B-A3B, un transformer MoE (mixture of experts) de 35.000 millones de parametros totales con 3.000 millones activos. La publica el usuario augen6 sobre el trabajo previo de shinmegamiboson y su herramienta LookAtMyQuant, un runtime de inferencia con streaming desde disco que permite ejecutar el modelo en un presupuesto de memoria RAM muy reducido.

La innovacion principal es el empaquetado del checkpoint en un split que ocupa 17,1 GB en disco pero mantiene solo 3,5 GB de RAM en pico: las capas densas, la cabeza de salida, los routers y los 644 expertos mas calientes quedan residentes en memoria, mientras que los 9.596 expertos frios restantes se leen desde ficheros alineados a 4.096 bytes mediante `os.pread`. El objetivo declarado es caber en un movil o portatil con 8 GB de memoria, con velocidades medidas de 9,8 a 13,2 tokens/s en un Apple M5 Max.

Es relevante ahora porque demuestra que un MoE de 35B puede servirse en hardware de consumo extremo sin cuantizacion tradicional de pesos completa, usando streaming selectivo de expertos y una tabla n-gram de capa 1 comprimida. El modelo esta pensado para generacion de texto y razonamiento, con soporte opcional de vision y decodificacion especulativa nativa (MTP) mediante repositorios companeros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts), modelo base Qwen4-35B-A3B |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (3B) |
| Longitud de contexto | 128K tokens (cap de evaluacion indicado en la model card) |
| Tipos de cuantizacion | Split empaquetado propietario de LookAtMyQuant (expertos calientes residentes + expertos frios en disco); vision en tiers 2.5bpw, 4.0bpw, 5.5bpw y bf16; MTP en 3 bits |
| Idiomas soportados | Ingles (`en`) |
| Licencia | no disponible |
| Formato de pesos | safetensors + ficheros `layer_XX_cold.bin` + `steering.safetensors` (runtime `lookatmyquant`, libreria `trellis`) |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura MoE de 35B parametros totales y 3B activos por token, lo que le permite mantener un coste computacional por token bajo pese al tamano total. La cuantizacion LookAtMyQuant reorganiza el checkpoint en tres componentes: pesos calientes residentes en memoria (capas densas, output head, routers y 644 expertos con mayor frecuencia de activacion, unos 2,79 GB), expertos frios almacenados en disco (9.596 expertos en 9,20 GB) y una tabla n-gram de capa 1 comprimida a 6,88 GB que se lee con `os.pread` sin ocupar RAM.

El runtime incorpora tres modos de router conmutables (`stock`, `balanced`, `fast`) empaquetados en `steering.safetensors`, que ajustan el equilibrio entre precision y velocidad de lectura desde disco. Ademas, el checkpoint admite decodificacion especulativa nativa mediante un modelo MTP companero de 373,6 MB en 3 bits (3,054 tokens por paso de verificacion, greedy y sampling sin perdida) y vision multimodal a traves de un repositorio separado con tiers de cuantizacion. No se dispone de informacion sobre el dataset de entrenamiento del modelo base ni sobre si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento de multiples pasos, con modo de razonamiento largo (`xhigh`) evaluado en benchmarks de matematicas y ciencia.
- Razonamiento matematico avanzado: AIME 2025 con 95,33% en modo `stock` y 85,00% en modo `fast`.
- Razonamiento cientifico de nivel posgrado: GPQA Diamond con 86,03% (`stock`) y 70,20% (`fast`).
- Generacion de codigo: LiveCodeBench v6 con 69,14% (`stock`) y 60,76% (`fast`).
- Vision multimodal opcional mediante el repositorio `Qwen4-35B-A3B-LookAtMyQuant-vision` (tiers de 2,5 a 16 bits, con modos de colocacion `auto`, `offload`, `stream`, `resident` y `cpu`).
- Decodificacion especulativa nativa (MTP) opcional con `--mtp`, activable en `lookatmyquant >= 0.7.0`.
- Conmutacion instantanea de modos de router (`stock`, `balanced`, `fast`) para ajustar precision frente a velocidad.
- Soporte de inferencia en Apple Silicon (MLX) y NVIDIA CUDA.
- Capacidades multilingues limitadas al ingles segun la model card.
- No se documenta soporte de tool calling ni de function calling en la informacion disponible.

## Casos de uso

- Inferencia en movil o portatil de 8 GB: el split de 3,5 GB de RAM en pico permite ejecutar un MoE de 35B en un iPhone o un portatil con memoria unificada de 8 GB, usando streaming de expertos frios desde flash. Es el escenario principal para el que se diseno el checkpoint.
- Razonamiento matematico en dispositivos sin GPU dedicada: con AIME 2025 al 95,33% en modo `stock`, sirve para resolver problemas paso a paso en entornos con presupuesto de memoria muy ajustado, mostrando los pasos de calculo.
- Asistente de codigo local: LiveCodeBench v6 al 69,14% permite generar y revisar fragmentos de codigo en un portatil, sin conexion a la nube, aceptando la latencia de 9,8 a 13,2 tokens/s del modo elegido.
- Analisis de graficos e imagenes en el dispositivo: con `--image` y el repositorio de vision en tier 2,5bpw (139,6 MB), se pueden hacer preguntas sobre charts o capturas manteniendo 0 MB residentes durante la decodificacion de texto en modos `offload` y `stream`.
- Prototipado e investigacion de tecnicas de streaming de expertos: el checkpoint y el runtime LookAtMyQuant sirven como banco de pruebas reproducible para medir tasas de acierto RAM+LRU, lecturas frias por token y calidad de razonamiento bajo distintos modos de router.
- Evaluacion comparativa de cuantizaciones en hardware de consumo: permite contrastar el split de 3,5 GB frente a IQ2_S (11,88 GB) y UD-Q2_K_XL (16,16 GB) en el mismo benchmark `xhigh` de 1.419 completaciones, con metricas publicadas de precision y velocidad.
- Despliegue en servidores con VRAM limitada: en una H100 el checkpoint ocupa 3,28 GB de VRAM con 2,4 a 3,4 tokens/s segun modo, util para servir el modelo junto a otras cargas en la misma GPU.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el benchmark `GSQ-RCO-eval` `xhigh` (1.419 completaciones, cap de 128K):

| Modo de router | Acierto RAM+LRU (%) | Lectura fria por token (MB) | KL de thinking (nats/tok) | AIME 2025 (%) | GPQA Diamond (%) | LiveCodeBench v6 (%) | Media 3 tareas (%) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `stock` (por defecto) | 38,9 | 195,4 | 0,0176 | 95,33 | 86,03 | 69,14 | 83,50 |
| `balanced` | 60,5 | 128,0 | 0,0400 | — | — | — | — |
| `fast` | 76,4 | 78,1 | 0,0470 | 85,00 | 70,20 | 60,76 | 71,99 |

Memoria y velocidad medidas:

| Hardware | Modo | Memoria activa (GB) | Memoria pico (GB) | Carga en caliente (s) | Decodificacion (tok/s) |
|---|---|---:|---:|---:|---:|
| Apple M5 Max (MLX) | `stock` | 2,39 | 3,08 Metal (3,25 RSS) | 1,48 | 9,8 |
| Apple M5 Max (MLX) | `balanced` | 2,39 | 3,13 Metal (3,34 RSS) | 1,09 | 11,1 |
| Apple M5 Max (MLX) | `fast` | 2,39 | 3,10 Metal (3,34 RSS) | 1,00 | 13,2 |
| NVIDIA H100 (CUDA) | `stock` | — | 3,28 VRAM | 3,31 | 2,4 |
| NVIDIA H100 (CUDA) | `balanced` | — | 3,28 VRAM | — | 2,8 |
| NVIDIA H100 (CUDA) | `fast` | — | 3,28 VRAM | — | 3,4 |

## Requisitos de hardware

- RAM en pico: 3,50 GB (2,79 GB de pesos calientes + 256 MB de cache LRU de expertos frios + ~0,45 GB de KV cache y overhead de runtime).
- Disco: 17,1 GB para el checkpoint completo; existe una variante con tabla completa de 51,2 GB si se quiere evitar la tabla n-gram comprimida.
- Apple Silicon: medido en Apple M5 Max con runtime MLX; cabe en equipos con 8 GB de memoria unificada.
- NVIDIA CUDA: medido en H100 con 3,28 GB de VRAM; el runtime soporta CUDA.
- GPU de consumo: el checkpoint esta disenado para caber en presupuestos de 8 GB, por lo que deberia caber en RTX 3060/4060 de 8 GB o superiores, aunque no se publican mediciones en esas GPU.
- Despliegue: exclusivamente mediante la herramienta `lookatmyquant` (instalacion desde GitHub, extras `[cuda]` para NVIDIA); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 9,8 a 13,2 tok/s en M5 Max segun modo; 2,4 a 3,4 tok/s en H100 segun modo. El modo `fast` reduce las lecturas frias 2,56x respecto a `stock`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Memoria de inferencia | Calidad (referencia) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Este checkpoint (LookAtMyQuant 3.5-17.1GB) | 35B totales / 3B activos | 128K | 3,5 GB RAM pico | 83,50% media 3 tareas (`stock`) | no disponible | Hugging Face (repo de 19,9 GB) |
| Qwen4-35B-A3B IQ2_S (ISTA-DASLab) | 35B totales / 3B activos | no disponible | 11,88 GB | inferior a 83,50% segun la model card | no disponible | Hugging Face |
| Qwen4-35B-A3B UD-Q2_K_XL (Unsloth) | 35B totales / 3B activos | no disponible | 16,16 GB | inferior a 83,50% segun la model card | no disponible | Hugging Face |
| LookAtMyQuant v3 11,8 GB (shinmegamiboson) | 35B totales / 3B activos | 128K | no disponible | 78,92% media 3 tareas (4,58 puntos por debajo del split de 3,5 GB) | no disponible | Hugging Face |

## Limitaciones y advertencias

- Solo soporta ingles segun la model card; el rendimiento en castellano no esta documentado.
- La licencia no esta disponible, lo que impide confirmar si se permite uso comercial; hay que verificar la licencia del modelo base Qwen4-35B-A3B antes de cualquier despliegue productivo.
- El checkpoint depende de un runtime no estandar (`lookatmyquant >= 0.6.2`, y `>= 0.7.0` para MTP y vision); no es compatible con vLLM, llama.cpp, Ollama ni TGI, lo que limita su integracion en pipelines existentes.
- El modo `fast` sacrifica precision de forma notable: cae de 95,33% a 85,00% en AIME 2025 y de 86,03% a 70,20% en GPQA Diamond respecto a `stock`.
- La velocidad en H100 es muy baja (2,4 a 3,4 tok/s) porque el cuello de botella es la lectura desde disco, no el computo; no es adecuado para servir con alta concurrencia.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se documentan evaluaciones de veracidad ni de sesgos.
- El checkpoint tiene 0 descargas y 0 likes, y fue creado en diciembre de 2026; no hay validacion independiente de los resultados publicados por el autor.
- El repo ocupa 19,9 GB en disco, muy por encima de los 17,1 GB nominales del split, por lo que hay que prever espacio adicional.
- La tabla n-gram comprimida de 6,88 GB se lee desde disco en cada token; si el almacenamiento es lento, el throughput cae por debajo de las cifras medidas en M5 Max.

## Enlaces

- Hugging Face: https://huggingface.co/augen6/Qwen4-35B-A3B-LookAtMyQuant-3.5-17.1GB
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint previo LookAtMyQuant v3 11,8 GB: https://huggingface.co/shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-11.8GB
- Variante con tabla completa 51,2 GB: https://huggingface.co/shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-3.5-51.2GB-FullTable
- Companero MTP (decodificacion especulativa): https://huggingface.co/shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-mtp
- Repositorio de vision: https://huggingface.co/shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-vision
- Runtime LookAtMyQuant: https://github.com/ShinMegamiBoson/lookatmyquant
