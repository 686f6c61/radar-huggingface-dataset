# hletrd/Ling-3.2-flash-Uncensored-GGUF

## Resumen

Ling-3.2-flash-Uncensored-GGUF es una coleccion de cuantizaciones GGUF para `llama.cpp` del modelo base `inclusionAI/Ling-3.2-flash`, pasando por el derivado abliterado `hletrd/Ling-3.2-flash-Uncensored`. El modelo original es un MoE multimodal nativo de 560.000 millones de parametros totales (unos 563,9 GB en pesos completos segun los metadatos del Hub) con 25.000 millones de parametros activos por token, ventana de contexto de 1M de tokens y entrada de texto, imagen y video. Es relevante porque permite ejecutar en local una arquitectura enorme mediante cuantizacion agresiva y offloading de expertos a CPU, ademas de incluir sidecars MTP (Multi-Token Prediction) para decodificacion especulativa.

El repositorio lo publica el usuario `hletrd` bajo licencia MIT y esta pensado para `llama.cpp` `b13072+`, con nombres pensados para su uso en agentes de codificacion y en despliegues conversacionales. Ocupa 2,6 TB en el Hub por la gran cantidad de variantes y particiones. La model card proporciona mediciones exhaustivas de fidelidad (KL y acuerdo top-1) frente a `Q8_0`, una tabla de requisitos de memoria y datos de rendimiento de la decodificacion especulativa en una H200.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrido lineal: 63 capas KDA + 9 Gated MLA (ratio 7:1), 4 capas densas |
| Parametros totales | 563.946.483.520 (560B) |
| Parametros activos | 25B por token |
| Longitud de contexto | 1M tokens en el modelo base; en las cuantizaciones se recomienda 256K con IQ2_XXS o Q4_K_M y 32K con Q3_K_M segun la memoria disponible |
| Tipos de cuantizacion | IQ2_XXS, IQ2_S, IQ3_M, Q3_K_M, IQ4_XS, Q4_K_M, Q5_K_M, Q8_0 (con metodo imatrix) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (cuantizado) y safetensors en el modelo base (pesos completos) |

## Arquitectura y entrenamiento

La arquitectura del modelo base es un MoE con atencion hibrida lineal, con 63 capas KDA (kernelized linear attention) y 9 capas Gated MLA (multi-head latent attention) en proporcion 7:1, 4 capas densas, 512 expertos enrutados, 1 experto compartido y 8 expertos activados por token. Este formato busca reducir el coste de atencion en contextos largos manteniendo la calidad del MLA gated. Adicionalmente, la distribucion GGUF incluye sidecars MTP de la capa 72 para decodificacion especulativa mediante `--spec-type draft-mtp`.

La informacion de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF/DPO) no esta disponible en la model card. Si consta que esta version ha sido abliterated (eliminacion selectiva de direcciones de rechazo) antes de cuantizarse, y que las cuantizaciones se han evaluado con llama.cpp frente a `Q8_0` sobre WikiText-2 (80x512), chat (40x512) y texto reservado (40x512), con tasas de rechazo nulas (0/20) en todas las variantes publicadas.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento y resolucion de tareas de ingenieria multi-paso en bases de codigo existentes (DeepSWE: 72,1%; Terminal-Bench-Science 0.1: 19,1%).
- Entrada multimodal nativa del modelo base: texto, imagen y video.
- Comprension de documentos largos y profesionales: extraccion de texto, tablas y formulas (OmniDocBench 1.5: 92,1; GDP.pdf con tasa all-pass de 24,8%).
- Generacion de artefactos tipo oficina (hojas de calculo, presentaciones, memorandos) en flujos agente (AA-Briefcase v1.1 Elo 1.534).
- Soporte de decodificacion especulativa MTP con `llama.cpp` (`--spec-type draft-mtp`).
- Compatible con endpoints (`endpoints_compatible`) y con el tag conversacional del Hub.
- Capacidad abliterada (uncensored): eliminacion selectiva de rechazos en el checkpoint base.

## Casos de uso

- Automatizacion de tareas de ingenieria de software en repositorios existentes: el modelo resuelve un 72,1% de tareas multi-paso de DeepSWE, por lo que es adecuado para agentes de codigo que editan archivos y verifican cambios en el propio repo.
- Flujos cientificos de terminal: Terminal-Bench-Science 0.1 al 19,1% permite encadenar comandos de terminal y scripts para pipelines de analisis reproducibles.
- Procesamiento de documentos profesionales largos: GDP.pdf con tasa all-pass del 24,8% y OmniDocBench 1.5 de 92,1 lo hacen util para pipelines de extraccion de texto, tablas y formulas en PDF y documentos escaneados.
- Generacion de artefactos de oficina en agentes: con Elo 1.534 en AA-Briefcase v1.1 se puede integrar en agentes que convierten archivos de origen en hojas de calculo, presentaciones y memorandos.
- Despliegue local con cuantizacion agresiva en hardware heterogeneo: los ficheros IQ2_XXS (168,2 GB) y Q4_K_M (345,8 GB) permiten servicios conversacionales en B200, B300, Mac Studio de 256/512 GB y configuraciones con expertos en CPU.
- Decodificacion especulativa en produccion: los sidecars MTP de 6,20 GB y 10,07 GB dan hasta 1,12x de throughput en una H200 con tasa de aceptacion del 59%.
- Servicios conversacionales sin rechazo (uncensored): util para investigacion sobre seguridad, red teaming y simulacion de adversarial prompts en entorno controlado, al tener la tasa de rechazo medida en 0/20.
- Evaluacion comparativa de cuantizaciones: las metricas KL y top-1 por fichero permiten elegir la variante con mejor relacion coste/fidelidad segun la memoria disponible.

## Benchmarks y rendimiento

Datos publicados en la model card del modelo base (inclusionAI/Ling-3.2-flash):

| Benchmark | Ling-3.2-flash | Referencia / comparacion |
|---|---|---|
| DeepSWE | 72,1% | 59,7% (Ling-3.1-flash-1019) |
| Terminal-Bench-Science 0.1 | 19,1% | 4,3% (Ling-3.1-flash-1019) |
| Artificial Analysis Intelligence Index v5.0.2 | 33 | 30 (Ling-3.1-flash-1019) |
| GDP.pdf (all-pass) | 24,8% | 12,6% (Ling-3.1-flash-1019) |
| OmniDocBench 1.5 | 92,1 | maximo entre 7 modelos comparados |
| AA-Briefcase v1.1 (Elo) | 1.534 | 1.448 (GLM-5.3-Flash, max effort) |

Fidelidad de las cuantizaciones frente a Q8_0 (llama.cpp, `-ngl 99 -ot 'exps=CPU'`, sin MTP):

| Cuantizacion | Tamano (GB) | KL medio | Top-1 | Refusal (20) |
|---|---:|---:|---:|---:|
| IQ2_XXS | 168,16 | 0,55101 | 78,00% | 0/20 |
| IQ2_S | 202,38 | 0,45299 | 80,34% | 0/20 |
| IQ3_M | 264,06 | 0,29154 | 85,48% | 0/20 |
| Q3_K_M | 286,54 | 0,18603 | 88,61% | 0/20 |
| IQ4_XS | 317,92 | 0,13187 | 91,04% | 0/20 |
| Q4_K_M | 345,84 | 0,12407 | 91,41% | 0/20 |
| Q5_K_M | 415,23 | 0,09324 | 92,75% | 0/20 |
| Q8_0 | 599,64 | 0,00000 | 100,00% | 0/20 |

MTP sidecars (Q8_0, una NVIDIA H200, `--spec-draft-n-max 3`):

| Sidecar | Tamano (GB) | Tasa de aceptacion | Decodificacion (tok/s) |
|---|---:|---:|---:|
| mtp-...-Q4_K_M.gguf | 6,20 | 59,0% | 1,12x (11,00 -> 12,28) |
| mtp-...-Q8_0.gguf | 10,07 | 59,0% | 0,89x (11,00 -> 9,81) |

## Requisitos de hardware

- Memoria minima: IQ2_XXS con 168,2 GB para B200 (180 GB) o Mac Studio de 256 GB, con contexto de 256K.
- B300 (288 GB) con Q3_K_M (286,5 GB) y contexto de 32K.
- Mac Studio de 512 GB con Q4_K_M (345,8 GB) y contexto de 256K.
- Ejecucion en CPU/host con GPU para capas no-expertas: `Q4_K_M` requiere 384 GB+ de RAM de host con las capas no expertas en una GPU de 24 GB+, mediante `-ot 'exps=CPU'`.
- Las cuantizaciones Q4_K_M y superiores son viables en placas como A100, H100, H200, B200 y B300 repartiendo expertos en CPU, pero no caben en una consumer GPU de 24/48 GB de forma completa.
- Despliegue: `llama.cpp` `b13072+` (`llama-cli`, `llama-server`), con soporte de `--spec-type draft-mtp` para los sidecars MTP.
- Latencia: con Q8_0 en una H200 sin MTP se midieron 11,00 tok/s de decodificacion; con sidecar Q4_K_M se alcanzan 12,28 tok/s (1,12x).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Fidelidad/benchmark | Disponibilidad |
|---|---:|---:|---|---|---|
| Ling-3.2-flash-Uncensored-GGUF (este) | 560B total / 25B activos | 1M en base; hasta 256K por configuracion | MIT | Top-1 91,41% a Q4_K_M; DeepSWE 72,1% | GGUF en HF, llama.cpp b13072+ |
| Ling-3.1-flash-1019 | no disponible en la info | no disponible | no disponible | DeepSWE 59,7% | Hugging Face |
| GLM-5.3-Flash (max effort) | no disponible en la info | no disponible | no disponible | AA-Briefcase v1.1 Elo 1.448 | no disponible |

## Limitaciones y advertencias

- Modelo abliterated: la eliminacion de rechazos reduce las salvaguardas del modelo base; no se recomienda su uso en aplicaciones orientadas a usuarios finales sin filtros externos.
- La tasa de rechazo reportada es nula (0/20) en el conjunto de prueba, lo que indica ausencia de comportamiento defensivo ante peticiones dañinas.
- Requiere `llama.cpp` `b13072+`; versiones anteriores pueden no soportar los ficheros particionados ni los sidecars MTP.
- Las cuantizaciones por debajo de 4,5 bits (IQ2_XXS, IQ2_S, IQ3_M, Q3_K_M e IQ4_XS) muestran perdida de fidelidad apreciable: el acuerdo top-1 baja al 78,00% en IQ2_XXS.
- Los splits de cada carpeta deben mantenerse juntos; mover ficheros individuales rompe la carga.
- La informacion sobre idiomas y composicion de entrenamiento no esta disponible, por lo que el rendimiento multilingue del modelo base no se puede verificar con los datos aportados.
- El contexto recomendado en las cuantizaciones (32K o 256K) es inferior al 1M del modelo base por limite de memoria.
- El repositorio ocupa 2,6 TB, lo que exige almacenamiento y descargas parciales por carpeta de cuantizacion.
- Riesgo de alucinacion inherente al modelo y posible degradacion adicional por cuantizacion agresiva.

## Enlaces

- https://huggingface.co/hletrd/Ling-3.2-flash-Uncensored-GGUF
- https://huggingface.co/hletrd/Ling-3.2-flash-Uncensored
- https://huggingface.co/inclusionAI/Ling-3.2-flash
- https://huggingface.co/inclusionAI/Ling-3.1-flash-1019
- https://huggingface.co/inclusionAI
- https://modelscope.cn/models/inclusionAI/Ling-3.2-flash
- https://computrix.ai/sg/models/modelservice-1793847516851001818
