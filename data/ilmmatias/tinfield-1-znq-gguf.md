# ilmmatias/Tinfield-1-ZNQ-GGUF

## Resumen

Tinfield-1-ZNQ-GGUF es el conjunto de cuantizaciones dinámicas ZNQ publicadas por el usuario ilmmatias para el modelo base Tinfield-1, un modelo MoE de 125.743.653.760 parámetros desarrollado por badtheorylabs. El paquete incluye diez niveles de cuantización desde ZNQ7_L (115,57 GiB) hasta ZNQ2_M (40,24 GiB), además de un shard independiente de Per-Layer Embeddings (PLE), una matriz de importancia de covarianza de rango 32, la cabeza MTP cuantizada, el proyector de visión cuantizado y logits de referencia en BF16 (archivo .kld) para medir la degradación con divergencia KL.

Su relevancia es logística: el modelo original en BF16 ocupa 234,34 GiB más 96 GiB de PLE, lo que lo hace inviable en equipos de consumo. Con ZNQ5_L (85,40 GiB) o ZNQ4_M (64,51 GiB) y el shard PLE en ZNQ7_S (41,72 GiB, mmap), junto con la caché de expertos en NVMe, el autor demuestra que el modelo completo puede ejecutarse en una máquina con 64 GiB de RAM y una GPU de 12 GB como la RX 6750 XT.

La ficha describe el paquete de cuantizaciones, no los pesos originales: el modelo base, su contexto nativo, idiomas y licencia efectiva del modelo original deben consultarse en badtheorylabs/Tinfield-1 (la licencia declarada aquí es Apache 2.0 para este repositorio).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrido Gated Delta Net + Full Attention de 48 capas, con Per-Layer Embeddings (PLE), cabeza MTP y proyector de visión (ViT) |
| Parametros totales | 125.743.653.760 (125,7 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en el modelo base; los benchmarks se ejecutan con ventana de 65.536 tokens (-c 65536) |
| Tipos de cuantizacion | ZNQ dinámica en niveles 2 a 7 (sufijos _M y _L): ZNQ7_L, ZNQ6_L, ZNQ5_L, ZNQ5_M, ZNQ4_L, ZNQ4_M, ZNQ3_L, ZNQ3_M, ZNQ2_L, ZNQ2_M; PLE en ZNQ7_S; MTP en ZNQ6_M/ZNQ4_S/ZNQ5_S; mmproj en ZNQ6_M; BF16 sin cuantizar |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (según la model card de este repositorio) |
| Formato de pesos | GGUF (shards separados para pesos principales, PLE, MTP y mmproj) |

## Arquitectura y entrenamiento

El modelo base es un MoE híbrido de 48 capas que combina Gated Delta Net (atención lineal/recurrente) con capas de Full Attention, con 512 expertos enrutados y pesos nativos en BF16. El paquete ZNQ añade artefactos auxiliares: un shard aparte para los Per-Layer Embeddings (ZNO7_S, 41,72 GiB frente a los 96 GiB en BF16), una cabeza MTP (Multi-Token Prediction) cuantizada de 1,97 GiB con 4,36 BPW, y un proyector de visión mmproj (0,54 GiB) que indica capacidad multimodal en el modelo base.

La cuantización se realiza con una matriz de importancia de covarianza de rango 32, calibrada sobre 722 chunks de imatrix-5M-chatml.txt, y la evaluación de fidelidad usa 267 chunks de 2.048 tokens (564.436 tokens) de eval-500K-chatml.txt con divergencia KL frente a los logits de referencia BF16. No se publican en esta ficha datos sobre el entrenamiento del modelo base (composición del dataset, volumen de tokens, si hubo RLHF o DPO), por lo que se remite a la model card de badtheorylabs/Tinfield-1.

Las cuantizaciones ZNQ requieren una compilación de llama.cpp con soporte ZNQ (fork del autor del repositorio). El shard PLE se carga con el argumento --shard Tinfield-1-ple-ZNQ7_S.gguf.

## Capacidades

- Generación de texto y conversación en formato ChatML (los corpus de calibración y evaluación usan plantilla chatml).
- Razonamiento multi-token mediante la cabeza MTP cuantizada, orientada a decodificación especulativa.
- Capacidad multimodal: el paquete incluye proyector de visión (mmproj ViT), por lo que el modelo base admite entrada de imágenes.
- MoE con 512 expertos enrutados, con caché de expertos configurable en RAM o NVMe.
- Ejecución en llama.cpp con memoria gestionada mediante shards y mmap del shard PLE.
- No se documentan en la información disponible capacidades explícitas de tool calling, agentes, multilingüismo ni modo de razonamiento extendido.

## Casos de uso

- Servir un modelo de 125 B en infraestructura con 64 GiB de RAM y una GPU de 12 GB: usando ZNQ4_M o ZNQ3_L con caché de expertos en NVMe (-erc 36864) y el shard PLE en mmap, el modelo completo cabe en memoria y mantiene 96–95 % de coincidencia top-1 con BF16, según los datos del autor.
- Despliegue con calidad casi equivalente a BF16: ZNQ7_L y ZNQ6_L conservan un 97,58 % de coincidencia top-1 y KLD de 0,00649–0,00678 sobre 267 chunks de 2.048 tokens, adecuados para tareas donde la fidelidad al modelo original es crítica.
- Atención al cliente multi-turno con contexto largo: el formato de calibración y evaluación es ChatML y la ventana de prueba alcanza 65.536 tokens, con throughput de 544–525 tokens/s de prefill en ZNQ4_M a 0, 32K y 64K respectivamente.
- Pipelines de generación con decodificación especulativa: la cabeza MTP cuantizada en ZNQ6_M (4,36 BPW) permite acelerar la generación aprovechando el shard preparado por el autor.
- Investigación sobre cuantización: el repositorio incluye la matriz de importancia de rango 32, los corpus de calibración/evaluación y los logits de referencia BF16 (.kld), lo que permite reproducir exactamente las métricas KLD y top-1.
- Evaluación de compromiso tamaño/calidad: la tabla de diez niveles con PPL, ΔPPL, KLD y top-1 permite elegir el tier según la memoria disponible (de 40,24 GiB en ZNQ2_M con 90,92 % top-1 hasta 115,57 GiB en ZNQ7_L con 97,58 %).
- Despliegue multimodal: aprovechando el shard mmproj (0,54 GiB), el paquete puede servir entrada de imágenes con el proyector en ZNQ6_M junto al modelo principal.

## Benchmarks y rendimiento

Evaluación de cuantización con llama-perplexity --kl-divergence sobre 267 chunks × 2.048 tokens de eval-500K-chatml.txt frente a BF16 (PPL base 3,100588 ± 0,012047); todas las filas ZNQ usan --shard Tinfield-1-ple-ZNQ7_S.gguf:

| Quant | Tamano (GiB / GB) | Mean PPL | ΔPPL (%) | Mean KLD | Top-1 igual |
|---|---:|---:|---:|---:|---:|
| BF16 + ple-BF16 (referencia) | 234,34 / 251,62 (+96 GiB PLE) | 3,1006 | 0,000 | 0,00000 | 100,00 % |
| ZNQ7_L | 115,57 / 124,09 | 3,1071 | +0,209 | 0,00649 | 97,58 % |
| ZNQ6_L | 99,75 / 107,11 | 3,1074 | +0,220 | 0,00678 | 97,58 % |
| ZNQ5_L | 85,40 / 91,70 | 3,1037 | +0,102 | 0,01225 | 96,66 % |
| ZNQ5_M | 78,56 / 84,35 | 3,1064 | +0,189 | 0,01347 | 96,46 % |
| ZNQ4_L | 70,27 / 75,46 | 3,1007 | +0,002 | 0,01502 | 96,14 % |
| ZNQ4_M | 64,51 / 69,26 | 3,1140 | +0,432 | 0,01882 | 95,75 % |
| ZNQ3_L | 56,41 / 60,57 | 3,1046 | +0,131 | 0,02535 | 95,02 % |
| ZNQ3_M | 50,24 / 53,94 | 3,1013 | +0,023 | 0,03676 | 93,88 % |
| ZNQ2_L | 44,49 / 47,77 | 3,1259 | +0,816 | 0,05369 | 92,48 % |
| ZNQ2_M | 40,24 / 43,21 | 3,1613 | +1,957 | 0,07483 | 90,92 % |

Throughput con llama-bench en RX 6750 XT 12 GB + Ryzen 9 9950X + 64 GiB DDR5, con -t 16 -fa on -lm mlock -ngl 99 -ctk f16 -ctv f16 -eca 1 -ecw 2 -skr 16384 -b 2048 -ub 1024 -p 1024 -n 128 -r 5; los tiers mayores de 55 GiB usan -erc 36864 (caché L2 de 36 GiB con streaming NVMe io_uring):

| Quant | -ecs | Residencia de expertos | pp1024 (d0) | tg128 (d0) | pp1024 (d32K) | tg128 (d32K) | pp1024 (d64K) | tg128 (d64K) |
|---|---:|---|---:|---:|---:|---:|---:|---:|
| ZNQ7_L | 13 | 36 GiB NVMe | 407,7 t/s | 19,2 t/s | 375,1 t/s | 18,7 t/s | 356,1 t/s | 18,0 t/s |
| ZNQ6_L | 17 | 36 GiB NVMe | 447,6 t/s | 21,1 t/s | 424,5 t/s | 20,2 t/s | 408,2 t/s | 20,6 t/s |
| ZNQ5_L | 27 | 36 GiB NVMe | 493,2 t/s | 27,7 t/s | 453,0 t/s | 25,9 t/s | 452,6 t/s | 26,4 t/s |
| ZNQ5_M | 31 | 36 GiB NVMe | 535,9 t/s | 29,3 t/s | 500,9 t/s | 28,3 t/s | 491,1 t/s | 27,6 t/s |
| ZNQ4_L | 36 | 36 GiB NVMe | 569,1 t/s | 31,1 t/s | 536,5 t/s | 29,6 t/s | 525,0 t/s | 29,3 t/s |
| ZNQ4_M | 42 | 36 GiB NVMe | 606,8 t/s | 33,0 t/s | 552,0 t/s | 31,1 t/s | 544,4 t/s | 30,8 t/s |
| ZNQ3_L | 49 | 36 GiB NVMe | 633,7 t/s | 34,6 t/s | 587,4 t/s | 32,5 t/s | 566,5 t/s | 32,0 t/s |
| ZNQ3_M | 62 | RAM (mlock) | 727,0 t/s | 41,5 t/s | 632,8 t/s | 37,3 t/s | 620,1 t/s | 36,7 t/s |
| ZNQ2_L | 72 | RAM (mlock) | 742,1 t/s | 43,1 t/s | 645,9 t/s | 38,7 t/s | 627,5 t/s | 38,2 t/s |
| ZNQ2_M | 82 | RAM (mlock) | 755,4 t/s | 44,7 t/s | no disponible | no disponible | no disponible | no disponible |

No se han publicado resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM: depende del tier. Con el esquema del autor (shard PLE en mmap y expertos fuera de VRAM), el proceso cabe parcialmente en una GPU de 12 GB como la RX 6750 XT; la memoria total del sistema debe absorber el tier elegido: 40,24 GiB (ZNQ2_M) a 115,57 GiB (ZNQ7_L), más 41,72 GiB de PLE.
- RAM: el autor demuestra ejecución con 64 GiB de DDR5 usando caché de expertos en NVMe (-erc 36864) para los tiers ZNQ3_L a ZNQ7_L. ZNQ3_M y superiores hasta ZNQ2_M caben en RAM con mlock.
- GPU recomendadas: el modelo completo requiere aceleradores de 80 GB o sistemas multi-GPU (H100/A100 80 GB) para residencia total; sin ese hardware, la configuración probada es GPU de 12 GB (RX 6750 XT) + 64 GiB de RAM + NVMe.
- Consumer GPU: no cabe completo en una GPU de consumo; sí funciona el esquema híbrido GPU+RAM+NVMe descrito.
- Opciones de despliegue: llama.cpp con soporte ZNQ (fork github.com/ilmmatias/llama.cpp); el repositorio está etiquetado como endpoints_compatible. No se mencionan vLLM, Ollama ni TGI para estos pesos.
- Latencia y throughput: según la tabla anterior, entre 755 t/s de prefill y 44,7 t/s de generación (ZNQ2_M, residente en RAM) y 356 t/s de prefill y 18,0 t/s de generación (ZNQ7_L a 64K, con streaming NVMe).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion incluida | Licencia | Notas |
|---|---|---|---|---|---|
| Tinfield-1-ZNQ-GGUF (este repo) | 125,7 B MoE (512 expertos) | prueba a 65.536 tokens | ZNQ2_M 40,24 GiB a ZNQ7_L 115,57 GiB + PLE ZNQ7_S 41,72 GiB + mmproj | Apache 2.0 | Requiere llama.cpp con soporte ZNQ |
| Tinfield-1 (badtheorylabs, BF16) | 125,7 B MoE | no disponible | BF16: 234,34 GiB + 96 GiB PLE | no disponible en esta ficha | Modelo base sin cuantizar; sirve de referencia (PPL 3,1006) |
| Otras cuantizaciones GGUF de MoE de ~100–120 B familia Qwen | no disponible | no disponible | no disponible | no disponible | Solo se infiere la familia por la etiqueta "qwen4" del repositorio; no hay datos verificables |

No hay en la información disponible modelos comparables con métricas de cuantización publicadas que permitan una comparación numérica directa; la única referencia numérica es el propio BF16 del modelo base.

## Limitaciones y advertencias

- Las cuantizaciones ZNQ no son compatibles con llama.cpp upstream estándar: requieren la compilación del fork github.com/ilmmatias/llama.cpp. Sin ella, los GGUF no se cargan.
- El tamaño total del repositorio es de 1.852,2 GB, incluyendo BF16 y todos los tiers; la descarga completa es impracticable en la mayoría de entornos, por lo que conviene descargar solo el tier y los shards necesarios.
- Los tiers ZNQ2_M y ZNQ2_L degradan la calidad de forma apreciable (ΔPPL +1,957 % y +0,816 %; top-1 90,92 % y 92,48 %); para tareas sensibles se recomiendan ZNQ4 o superiores.
- Los benchmarks de fidelidad se midieron sobre un único corpus de 564.436 tokens en formato ChatML; la degradación real puede variar según dominio y plantilla de prompt.
- Los benchmarks de throughput se obtuvieron en una configuración concreta (RX 6750 XT 12 GB, Ryzen 9 9950X, 64 GiB DDR5, flags específicos); no deben extrapolarse linealmente a otros sistemas.
- La licencia Apache 2.0 corresponde a este repositorio de cuantizaciones; el modelo base badtheorylabs/Tinfield-1 no declara licencia en la información del Hub disponible y debe verificarse antes de uso comercial.
- No se documentan riesgos de sesgo, idiomas soportados ni datos de entrenamiento del modelo base, por lo que no pueden evaluarse en esta ficha.
- El shard PLE debe cargarse explícitamente (--shard Tinfield-1-ple-ZNQ7_S.gguf); omitirlo impide el funcionamiento correcto del modelo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ilmmatias/Tinfield-1-ZNQ-GGUF
- Modelo base: https://huggingface.co/badtheorylabs/Tinfield-1
- Fork de llama.cpp con soporte ZNQ: https://github.com/ilmmatias/llama.cpp
- Archivos incluidos en el repositorio: Tinfield-1-ZNQ7_L.gguf, Tinfield-1-ZNQ6_L.gguf, Tinfield-1-ZNQ5_L.gguf, Tinfield-1-ZNQ5_M.gguf, Tinfield-1-ZNQ4_L.gguf, Tinfield-1-ZNQ4_M.gguf, Tinfield-1-ZNQ3_L.gguf, Tinfield-1-ZNQ3_M.gguf, Tinfield-1-ZNQ2_L.gguf, Tinfield-1-ZNQ2_M.gguf, Tinfield-1-ple-ZNQ7_S.gguf, Tinfield-1-mtp-ZNQ6_M.gguf, Tinfield-1-mmproj-ZNQ6_M.gguf, Tinfield-1-imatrix.gguf, Tinfield-1-BF16.kld, Tinfield-1-BF16.gguf, Tinfield-1-ple-BF16.gguf, Tinfield-1-mtp-BF16.gguf, Tinfield-1-mmproj-BF16.gguf, imatrix-5M-chatml.txt, eval-500K-chatml.txt (disponibles dentro del repositorio de Hugging Face).
