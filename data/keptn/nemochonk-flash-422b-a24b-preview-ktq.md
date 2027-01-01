# keptn/nemochonk-flash-422b-a24b-preview-ktq

## Resumen
Este modelo es una cuantizacion experimental KTQ-v1 (Knapsack Trellis Quant) del modelo multimodal NemoChonk-Flash-422B-A24B-Preview, publicado por el usuario keptn y ejecutable con el runtime Radiance sobre GPU AMD RDNA 4. Se trata de un transformador MoE multimodal con arquitectura de mezcla de expertos (422B parametros totales y 24B activos) que incluye torre de vision en BF16 y un drafter especulativo MTP nativo.

El objetivo de esta publicacion es ofrecer contenedores de precision mixta que reducen el peso del modelo desde los 234,45 GiB del BF16 de referencia hasta entre 129,83 GiB y 182,32 GiB, manteniendo intactas la vision en BF16, los embeddings en BF16 y el MTP. Esta orientado a despliegues multi-GPU, especialmente en AMD RDNA 4 con TP4 (4x32 GiB) o TP8 (8x32 GiB).

Es relevante ahora porque es una build experimental (cero descargas, cero likes en el momento de la consulta) pensada para validar la cuantizacion KTQ en un modelo MoE multimodal de gran tamano, con verificacion sintetica dual-corpus (KLD, BetterBench TP4 y comprobaciones automatizadas) y optimizacion de runtime aun en desarrollo.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (torre de vision BF16 + MTP drafter especulativo) |
| Parametros totales | 422,1B |
| Parametros activos | 24B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | KTQ-v1 (Knapsack Trellis Quant) en cuatro tiers: m376, m316, m289, m264 (bits medios efectivos por peso) |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license |
| Formato de pesos | Contenedores Radiance (.rad) con runtime stilldeadcode/radiance y plugin ktquant/radiance-ktq |

## Arquitectura y entrenamiento
El modelo base es un MoE multimodal de 422,1B parametros totales con 24B activos. Esta cuantizacion KTQ-v1 conserva en BF16 la torre de vision, los embeddings y el drafter especulativo MTP (multi-token prediction) nativo, cuantizando en precision mixta el resto de pesos del modelo. No se detalla en la informacion proporcionada el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF/DPO.

La innovacion tecnica destacada es el esquema de cuantizacion KTQ-v1, que produce cuatro tiers de tamano diferente (`m376`, `m316`, `m289`, `m264`) con distintas metricas de degradacion frente a una referencia BF16+MXFP4 de 234,45 GiB. Las metricas incluyen KLD y Top-1 sobre dos corpus (wikitext-2-raw-v1 y eval160) y se ha validado con BetterBench TP4 y comprobaciones automaticas, aunque el propio autor indica que solo hay verificacion sintetica.

## Capacidades
- Generacion de texto y razonamiento en un modelo MoE de 24B parametros activos.
- Subtitulado y descripcion de imagenes y flujos de imagen-texto (pipeline image-text-to-text, con torre de vision en BF16).
- Decodificacion especulativa mediante el drafter MTP nativo.
- Ejecucion en GPU AMD RDNA 4 con ROCm mediante RT, TP4 y TP8.
- Estrategia de precision mixta por capas para ajustar calidad frente a huella de memoria.
- No se documentan capacidades de tool calling, function calling ni agentes en la informacion proporcionada.
- Capacidades multilingues: no disponibles.
- No consta soporte de audio.

## Casos de uso
- Subtitulado automatico semantico de imagenes: la torre de vision BF16 permite describir imagenes de alta fidelidad en servidores con 4 GPU de 32 GiB.
- Clasificacion y anotacion multimodal de conjuntos de datos a escala: el modelo image-text-to-text con 24B activos permite procesar lotes sobre el tier `m264` de 129,83 GiB, minimizando el streaming al host.
- I+D en cuantizacion de modelos MoE: los cuatro tiers publicados y sus metricas de KLD permiten comparar el impacto de la reduccion de precision sobre wikitext-2 y eval160.
- Validacion en racks AMD RDNA 4: con TP4 (4x32 GiB) y TP8 (8x32 GiB) se pueden evaluar despliegues sobre ROCm antes de llevar la carga a produccion.
- Inferencia interactiva con razonamiento multimodal: el drafter MTP nativo puede acelerar la decodificacion en flujos de chat con imagen y texto.
- Evaluaciones de referencia y comparativa de runtime: los contenedores .rad y los YAML de inicio rapido facilitan reproducir la comparativa KLD frente a alternativas empaquetadas por la comunidad (por ejemplo, Pearceinator, gostar77) en entornos de investigacion.
- Generacion de descripciones para catalogos o buscadores visuales: el pipeline image-text-to-text puede producir metadatos textuales de imagenes en infrastructura multi-GPU.

## Benchmarks y rendimiento
Las unicas cifras disponibles son las pruebas de degradacion de la cuantizacion (KLD y Top-1) frente a una referencia BF16+MXFP4 del propio modelo base. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion proporcionada.

| Tier | Tamano | wikitext-2 Top-1 | wikitext-2 KLD | eval160 Top-1 | eval160 KLD |
|---|---:|---:|---:|---:|---:|
| m376 | 182,32 GiB | 96,18 % | 0,00969 | 91,89 % | 0,12897 |
| m316 | 155,18 GiB | 93,93 % | 0,02556 | 90,25 % | 0,15437 |
| m289 | 142,51 GiB | 93,03 % | 0,03476 | 89,33 % | 0,17619 |
| m264 | 129,83 GiB | 91,38 % | 0,05326 | 88,01 % | 0,20962 |
| Pearceinator v2 | 161,64 GiB | 93,13 % | 0,03404 | 89,44 % | 0,17070 |
| Pearceinator v1 | 165,72 GiB | 92,13 % | 0,04371 | no disponible | no disponible |
| gostar77 | 160,46 GiB | 90,87 % | 0,05781 | no disponible | no disponible |

La comparativa KLD completa tambien incluye medianas, p99, p99.9, max y PPL, pero los datos estan parcialmente truncados en la model card proporcionada.

## Requisitos de hardware
- VRAM: entre 129,83 GiB (`m264`) y 182,32 GiB (`m376`) segun tier; a ello se suman las necesidades de KV cache y runtime.
- Configuraciones recomendadas: `4x 32 GiB TP4` (tier equilibrado o con streaming al host) u `8x 32 GiB TP8` (tier near-lossless). Para `m376` en TP4 hace falta un pool de host de 96 GiB.
- Plataforma: GPU AMD RDNA 4 con ROCm; los YAML de ejemplo del plugin ktquant cubren TP4 tiered y all-VRAM.
- Consumer GPU: no es viable; el modelo no cabe en ninguna GPU de consumo (ni siquiera en un pool de 2x24 GiB tipo RTX 4090).
- Opciones de despliegue: runtime stilldeadcode/radiance:2.14.0 o superior con el plugin ktquant/radiance-ktq (ktq-2.14.0-r0.7.18+). No se documentan despliegues con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no hay cifras publicadas. El autor advierte que el runtime y el prefill aun no estan optimizados.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Peso en este empaquetado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Flash-422B-A24B-Preview | 422,1B totales / 24B activos | no disponible | BF16 de referencia: 234,45 GiB | mistral-5-ecosystem-open-weight-license | Hugging Face (modelo base) |
| KTQ-v1 m376 (este modelo) | 422,1B / 24B activos | no disponible | 182,32 GiB | mistral-5-ecosystem-open-weight-license | Hugging Face (experimental) |
| Pearceinator v2 (iq3r-4r) | 422,1B / 24B activos | no disponible | 161,64 GiB | no disponible | empaquetado comunitario |
| gostar77 (iq3r-s-pruned) | 422,1B / 24B activos | no disponible | 160,46 GiB | no disponible | empaquetado comunitario |

En las dos pruebas de KLD disponibles, el tier m376 obtiene la menor degradacion frente a la referencia BF16+MXFP4; el m316 queda por delante en wikitext-2 y eval160 respecto a Pearceinator v2, y con menos peso; el m289, con 142,51 GiB, se situa cerca de Pearceinator v2 en KLD a cambio de un ahorro de peso significativo.

## Limitaciones y advertencias
- Build experimental: el autor la califica como experimental y advierte de que se trata de contenedores no optimizados; la velocidad, en especial el prefill, no representa aun el rendimiento final.
- Verificacion solo sintetica: las pruebas realizadas son KLD sobre dual-corpus, BetterBench TP4 y comprobaciones automaticas; falta validacion en casos reales extendidos.
- Sesgos y alucinacion: no hay informacion publicada sobre sesgos ni sobre tasas de alucinacion de este modelo ni de su base.
- Contexto e idiomas: no se dispone de datos sobre longitud de contexto ni idiomas soportados, lo que limita la planificacion de despliegues en produccion.
- Licencia: se trata de una licencia especifica (mistral-5-ecosystem-open-weight-license) que puede imponer condiciones para uso comercial; conviene revisar el enlace oficial antes de desplegar.
- Requisitos de plataforma: dependiente de AMD RDNA 4 y del runtime Radiance con el plugin ktquant; no es un formato portable a otras herramientas habituales.
- Pocos datos de la comunidad: el repositorio no registra descargas ni likes, por lo que no existe evidencia de validacion independiente.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/keptn/nemochonk-flash-422b-a24b-preview-ktq
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Licencia del modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview/blob/main/LICENSE.md
- Releases del plugin radiance-ktq: https://git.stilldeadco.de/ktquant/radiance-ktq/releases
- Ejemplo TP4 tiered: https://git.stilldeadco.de/ktquant/radiance-ktq/src/branch/main/examples/nemochonk-flash-422b-tp4-tiered.yaml
- Ejemplo TP4 all-VRAM: https://git.stilldeadco.de/ktquant/radiance-ktq/src/branch/main/examples/nemochonk-flash-422b-tp4-allvram.yaml
