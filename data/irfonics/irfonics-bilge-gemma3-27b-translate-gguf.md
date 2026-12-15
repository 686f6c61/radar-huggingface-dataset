# irfonics/Irfonics-Bilge-gemma3-27B-translate-GGUF

## Resumen

Irfonics-Bilge-gemma3-27B-translate-GGUF es un conjunto de cuantizaciones GGUF (con importance matrix) del modelo BILGEM-AI/Bilge-gemma3-27b-translate, un modelo de traduccion de 27B parametros derivado de Gemma 3 y desarrollado por TUBITAK BILGEM. La ficha corresponde a una cuantizacion independiente y no oficial publicada por el usuario irfonics, orientada a ejecutar el modelo en llama.cpp con requisitos de VRAM reducidos.

El modelo resuelve traduccion entre turco, ingles y aleman (con el turco como idioma central), y su interes practico radica en que el autor publica variantes calibradas con una importance matrix especifica de traduccion que caben en GPUs de 16 GB y 12 GB, manteniendo una calidad COMET practicamente identica a la referencia Q8_0 en el caso de IQ4_XS. Incluye mediciones reales de VRAM, divergencia KL frente a BF16 y calidad por direccion de traduccion sobre FLORES+ devtest.

El modelo base tiene 27.009.346.304 parametros y el repositorio ocupa 90,1 GB en total. La licencia es Gemma, con terminos adicionales de TUBITAK Bilge y acceso condicionado (gated) en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Gemma 3, segun el nombre del modelo base) |
| Parametros totales | 27.009.346.304 (27B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada; las mediciones de VRAM cubren hasta 32k y 64k tokens |
| Tipos de cuantizacion | Q8_0, Q5_K_M, Q4_K_M, IQ4_XS, IQ3_XXS (con importance matrix, salvo Q8_0) |
| Idiomas soportados | tr, en, de |
| Licencia | gemma (Gemma Terms of Use + TUBITAK Bilge Additional Terms) |
| Formato de pesos | GGUF (llama.cpp) |
| Tamano del repo | 90,1 GB |
| Pipeline | translation |
| Modelo base | BILGEM-AI/Bilge-gemma3-27b-translate |
| Descargas / likes | 201 / 2 |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna ni el proceso de entrenamiento del modelo base. Por el nombre y la relacion declarada con Gemma 3, se trata de un transformer de 27B parametros afinado por TUBITAK BILGEM para traduccion, con el turco como idioma principal y el ingles y el aleman como idiomas de trabajo. No se dispone de datos sobre numero de tokens de entrenamiento, composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

La aportacion tecnica de esta ficha concreta es la cuantizacion: el autor genero una importance matrix (imatrix) especifica de traduccion (version v2) y la aplico a Q5_K_M, Q4_K_M, IQ4_XS e IQ3_XXS, mientras que Q8_0 se usa como referencia sin imatrix. Segun el autor, la imatrix v2 redujo la divergencia KL de IQ3_XXS alrededor de un 9 % respecto a una calibracion inicial mas simple (0,185 a 0,169). Las cuantizaciones se evaluaron con decodificacion greedy (temperatura 0) y el prompt exacto de la model card original.

## Capacidades

- Traduccion multilingue entre turco, ingles y aleman en las cuatro direcciones evaluadas (EN→TR, TR→EN, DE→TR, TR→DE).
- Generacion de texto conversacional (tag `conversational` en el Hub).
- Ejecucion en llama.cpp con soporte de endpoints compatibles.
- Ajuste de contexto mediante KV cache cuantizada (`-ctk q8_0 -ctv q8_0`) para ampliar la ventana en GPUs con poca VRAM.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento en la informacion proporcionada.

## Casos de uso

- Traduccion de documentacion tecnica EN→TR y TR→EN: el modelo base esta afinado especificamente para traduccion y las cuantizaciones IQ4_XS y Q4_K_M mantienen COMET dentro del ruido de medicion respecto a Q8_0 (0,9076 y 0,9078 frente a 0,9075 en EN→TR), por lo que sirven para pipelines de documentacion con requisitos de calidad altos.
- Localizacion de interfaces y cadenas de software: con Q5_K_M en una GPU de 24 GB se puede mantener un contexto de hasta 32k tokens, suficiente para procesar ficheros de recursos completos con coherencia terminologica.
- Traduccion de soporte al cliente turco-aleman: el modelo cubre DE→TR y TR→DE con COMET de 0,8775 y 0,8623 en Q8_0, util para atencion en mercados turcohablantes en Alemania.
- Despliegue en estaciones de trabajo con GPU de 16 GB: IQ4_XS ocupa 15,1 GiB a 4k de contexto y 16,0 GiB a 16k, lo que permite ejecutar un modelo de 27B en una RTX 4090 o similar con perdida de calidad minima (0,8870 de COMET medio frente a 0,8876 de Q8_0).
- Procesamiento por lotes en GPUs de 12 GB: IQ3_XXS ocupa 11,3 GiB a 4k de contexto y 11,4 GiB a 16k con KV q8_0, adecuado para traduccion masiva offline donde la perdida de 0,008 COMET es aceptable.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye la imatrix y mediciones de KLD y perplejidad, lo que permite a investigadores reproducir el efecto de la calibracion especifica de traduccion en modelos Gemma 3.

## Benchmarks y rendimiento

Calidad de traduccion sobre FLORES+ devtest (1.012 frases por direccion, greedy, temperatura 0). Valores COMET / chrF++ (mayor es mejor):

| Cuantizacion | EN→TR | TR→EN | DE→TR | TR→DE | COMET medio |
|---|---|---|---|---|---|
| Q8_0 (referencia) | 0,9075 / 57,2 | 0,9030 / 64,4 | 0,8775 / 51,6 | 0,8623 / 54,1 | 0,8876 |
| Q5_K_M | 0,9085 / 57,2 | 0,9028 / 64,4 | 0,8781 / 51,9 | 0,8615 / 54,1 | 0,8877 |
| Q4_K_M | 0,9078 / 57,0 | 0,9029 / 64,5 | 0,8776 / 51,6 | 0,8620 / 54,1 | 0,8876 |
| IQ4_XS | 0,9076 / 56,4 | 0,9024 / 64,1 | 0,8776 / 51,1 | 0,8604 / 53,4 | 0,8870 |
| IQ3_XXS | 0,8991 / 54,9 | 0,8978 / 63,3 | 0,8689 / 50,0 | 0,8540 / 53,0 | 0,8800 |

Divergencia KL frente a logits BF16 (40 x 512 tokens, menor es mejor):

| Cuantizacion | KLD medio | Mismo token top que BF16 | Perplejidad (BF16 = 9,615) |
|---|---|---|---|
| Q8_0 | 0,0006 | 98,6 % | 9,622 |
| Q5_K_M | 0,0034 | 96,9 % | 9,637 |
| Q4_K_M | 0,0099 | 94,9 % | 9,684 |
| IQ4_XS | 0,0257 | 91,5 % | 9,866 |
| IQ3_XXS | 0,1688 | 81,4 % | 11,143 |

El autor advierte de que estos resultados no son directamente comparables con los oficiales de TUBITAK (COMET-DA sobre WMT18) porque el conjunto de evaluacion es distinto. El aleman no era objetivo de entrenamiento del modelo original y rinde aproximadamente 0,03 COMET por debajo del ingles.

## Requisitos de hardware

VRAM medida con llama.cpp `llama-server`, flash attention activado, `-np 1` y todas las capas en GPU (GiB totales del proceso, incluido contexto CUDA):

| Cuantizacion | 4k ctx | 8k ctx | 16k ctx | 32k ctx | Con `-ctk q8_0 -ctv q8_0` |
|---|---|---|---|---|---|
| Q8_0 | 28,7 | 29,0 | 29,7 | 31,1 | 32k: 29,9 · 64k: 32,0 |
| Q5_K_M | 19,3 | 19,6 | 20,2 | 21,5 | 32k: 20,2 · 64k: 21,8 |
| Q4_K_M | 16,8 | 17,1 | 17,7 | 19,0 | no disponible |
| IQ4_XS | 15,1 | 15,4 | 16,0 | 17,3 | 8k: 14,8 · 16k: 15,2 |
| IQ3_XXS | 11,3 | 11,6 | 12,3 | no disponible | 8k: 11,1 · 16k: 11,4 · 32k: 12,2 |

- GPU de 32 GB o dos GPUs: Q8_0, hasta 16k de contexto (aproximadamente 29,7 GiB) o 32k con KV f16 (aproximadamente 31,1 GiB). El autor midio Q8_0 repartido entre una RTX 5070 Ti de 16 GB y una RTX PRO 4000 de 24 GB.
- GPU de 24 GB: Q5_K_M, hasta 32k de contexto con KV f16.
- GPU de 20 GB: Q4_K_M, hasta 32k de contexto (aproximadamente 19,0 GiB).
- GPU de 16 GB (por ejemplo RTX 4090): IQ4_XS con 8k de contexto, o 16k con KV cuantizada q8_0.
- GPU de 12 GB: IQ3_XXS con 8k de contexto y KV q8_0.
- Despliegue: llama.cpp (`llama-server`), formato GGUF; compatible con endpoints. No se mencionan vLLM, TGI ni Ollama en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Calidad de traduccion |
|---|---|---|---|---|---|---|
| Irfonics-Bilge-gemma3-27B-translate-GGUF (esta ficha) | 27B | no disponible (medido hasta 64k) | tr, en, de | gemma + terminos Bilge | GGUF | COMET 0,8876 medio en FLORES+ devtest (Q8_0) |
| BILGEM-AI/Bilge-gemma3-27b-translate | 27B | no disponible | tr, en, de | gemma + terminos Bilge | BF16 (safetensors, presumiblemente) | referencia BF16; COMET-DA en WMT18 segun TUBITAK (no comparable) |
| Modelos de traduccion especializados de menor tamano (por ejemplo familia NLLB o MADLAD) | no disponible | no disponible | multilingue | no disponible | no disponible | no disponible en la informacion proporcionada |

No se dispone de datos de benchmarks de modelos alternativos en la informacion proporcionada para una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- Cuantizacion no oficial: el autor declara explicitamente que no esta respaldada por TUBITAK, TUBITAK BILGEM ni Google.
- Licencia restrictiva: se aplican los Gemma Terms of Use, la Gemma Prohibited Use Policy, los TUBITAK Bilge Additional Terms y la politica de marcas y nombres de TUBITAK Bilge; el acceso esta condicionado a aceptar estos terminos.
- El aleman no fue objetivo de entrenamiento del modelo base y su calidad es aproximadamente 0,03 COMET inferior a la del ingles.
- IQ3_XXS presenta una degradacion notable: KLD de 0,1688 frente a 0,0006 de Q8_0, solo el 81,4 % de tokens top coincidentes y una caida de COMET de 0,008 en la media.
- El contexto maximo soportado por el modelo base no se documenta en la informacion disponible; las cifras de 32k y 64k son mediciones de VRAM, no garantia de contexto efectivo.
- Riesgo de alucinacion y sesgos: no se documentan en la informacion proporcionada, pero son inherentes a un modelo derivado de Gemma 3 sin datos especificos de evaluacion de sesgos.
- Los resultados COMET no son directamente comparables con los publicados por TUBITAK porque emplean conjuntos de evaluacion distintos (FLORES+ devtest frente a WMT18).
- El repositorio ocupa 90,1 GB, por lo que descargar todas las variantes requiere espacio en disco considerable.

## Enlaces

- Repositorio GGUF: https://huggingface.co/irfonics/Irfonics-Bilge-gemma3-27B-translate-GGUF
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-gemma3-27b-translate
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
- Politica de uso prohibido de Gemma: https://ai.google.dev/gemma/prohibited_use_policy
- Licencia y terminos de TUBITAK Bilge: https://bilge.gov.tr/license
- Metrica COMET utilizada: https://huggingface.co/Unbabel/wmt22-comet-da
