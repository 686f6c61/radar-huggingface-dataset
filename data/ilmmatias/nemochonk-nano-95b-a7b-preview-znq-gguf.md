# ilmmatias/NemoChonk-Nano-95B-A7B-Preview-ZNQ-GGUF

## Resumen

NemoChonk-Nano-95B-A7B-Preview-ZNQ-GGUF es un paquete de cuantizaciones dinámicas GGUF del modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview (Mistral 5 Nano Preview), un transformer de tipo mezcla de expertos (MoE) con 95,2 mil millones de parametros totales y 6,7 mil millones activos por token, ventana de contexto de 1 millon de tokens y capacidad de vision. El paquete lo publica ilmmatias e incluye el backbone BF16/MXFP4, cabezas MTP (multi-token prediction), proyector de vision (`mmproj`), matriz de importancia (imatrix) de 5,73 millones de tokens, logits de referencia BF16 para evaluacion KLD y los corpus de calibracion y evaluacion.

El problema que resuelve es disponer de cuantizaciones de alta fidelidad para un modelo de 95B en hardware de consumo y estaciones de trabajo con 32-64 GB de memoria, manteniendo una degradacion medida (KLD y perplejidad) frente a la referencia BF16. Las variantes ZNQ cubren desde 52,9 GB (`ZNQ7_L`, casi sin perdida, 98,81 % de coincidencia top-1) hasta 29,9 GB (`ZNQ2_XS`, 89,99 % top-1), lo que permite elegir el compromiso tamano/calidad segun la VRAM disponible.

Es relevante ahora porque el repositorio esta activamente actualizado (31 de diciembre de 2026), acumula 192.740 descargas y publica de forma reproducible los corpus y los logits de referencia, algo poco habitual en cuantizaciones comunitarias. Requiere un fork de `llama.cpp` con soporte ZNQ para las variantes cuantizadas; el GGUF BF16 y los ficheros auxiliares deberian funcionar con `llama.cpp` estandar si los tensores fusionados (`attn_qkv`, `attn_qkv_gate`, `ssm_beta_alpha`) se desfusionan o el build los soporta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion completa y componentes SSM (tensores `ssm_beta_alpha`), cabeza MTP y proyector de vision Pixtral ViT de 1,7B y 30 capas |
| Parametros totales | 95.192.439.439 (95,2B) |
| Parametros activos | 6,7B (modelo MoE) |
| Longitud de contexto | 1.000.000 tokens (segun la model card del modelo base) |
| Tipos de cuantizacion | ZNQ7_L, ZNQ3_L, ZNQ3_M, ZNQ3_S, ZNQ2_L, ZNQ2_M, ZNQ2_S, ZNQ2_XS (2,75-3,75 bpw en las variantes ZNQ2), ZNQ6_M para la cabeza MTP y el `mmproj`; BF16; MXFP4 nativo en los expertos enrutados |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors no disponible en este repo; el base esta en Hugging Face) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos que combina capas de atencion completa con componentes de espacio de estados (SSM) y una cabeza de prediccion multi-token (MTP), que en el paquete ocupa `blk.40` (atencion completa MoE) mas `token_embd` y `output`. Los expertos enrutados conservan su cuantizacion nativa MXFP4 en las variantes ZNQ7_L y ZNQ3_L, mientras que el tronco se cuantiza con el esquema ZNQ. El proyector de vision es un ViT Pixtral de 1,7B parametros y 30 capas, separable en un `mmproj` independiente.

No hay informacion disponible sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO. La informacion publicada por el cuantizador detalla el proceso de cuantizacion: una imatrix de covarianza de rango 32 construida con 5.734.400 tokens (2.800 x 2.048) que cubre 569 tensores de pesos y el 99,958 % de los expertos enrutados, junto con los ficheros de calibracion (`imatrix-5M-tekken.txt`) y evaluacion retenida (`eval-500K-tekken.txt`) para reproducir los resultados.

## Capacidades

- Generacion de texto conversacional en el modelo base (etiqueta `conversational` en el Hub).
- Razonamiento y generacion de codigo según las capacidades del modelo base Mistral 5 Nano Preview (no se detallan en la informacion disponible).
- Vision: el paquete incluye proyector `mmproj` BF16 (3,38 GB) y cuantizado ZNQ6_M (1,43 GB) para entrada de imagenes.
- Prediccion multi-token mediante la cabeza MTP (`mtp-BF16.gguf` o `mtp-ZNQ6_M.gguf`), que puede usarse para decodificacion especulativa o aceleracion de inferencia.
- Ventana de contexto de hasta 1 millon de tokens en el modelo base.
- Compatibilidad con endpoints: la etiqueta `endpoints_compatible` indica que el repo es utilizable por el sistema de endpoints de Hugging Face.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Asistente conversacional con contexto muy largo: el modelo base soporta hasta 1 millon de tokens, lo que permite cargar documentos extensos o historiales de sesion sin truncado; las variantes ZNQ3_S y ZNQ2_S permiten ejecutarlo en estaciones con 32-64 GB de memoria.
- Analisis de documentos e imagenes en local: con el `mmproj` cuantizado (1,43 GB) se pueden procesar imagenes junto con texto en pipelines locales, sin depender de API externas.
- Generacion de codigo con aceleracion especulativa: usando la cabeza MTP como borrador en un bucle de decodificacion especulativa y la variante `ZNQ7_L` para maximizar calidad (98,81 % top-1 y KLD 0,00100 frente a BF16).
- Evaluacion de cuantizaciones en investigacion: los corpus de calibracion y evaluacion, junto con los logits de referencia `BF16.kld`, permiten reproducir `llama-perplexity --kl-divergence` y comparar esquemas de cuantizacion sobre exactamente los mismos datos.
- Despliegue en estaciones de trabajo con 48 GB: la variante `ZNQ3_S` (41,6 GB) esta documentada como el punto de equilibrio para 48 GB de RAM; la variante `ZNQ2_S` (32,7 GB) para combinacion de 32 GB de RAM mas 12 GB de VRAM.
- Inferencia en entornos de recursos limitados: `ZNQ2_XS` (29,9 GB) es la opcion mas pequena por debajo de 30 GB, con un 89,99 % de coincidencia top-1 frente a BF16.
- Integracion en pipelines de servicios internos: al ser GGUF y estar soportado por `llama.cpp`, puede servirse junto a otros modelos en infraestructura existente que use el ecosistema `llama.cpp`.

## Benchmarks y rendimiento

Evaluacion publicada por el autor con `llama-perplexity --kl-divergence` sobre 71 fragmentos x 8.192 tokens (581.632 tokens) en `-c 8192 -b 8192 -ub 4096` (`-ub 2048` para BF16), frente a la referencia BF16 (`Mean PPL = 3,169430 ± 0,012606`). Se incluyen baselines externos (Unsloth, AtomicChat, ISTA-DASLab GSQ-RCO) sobre el mismo corpus y los mismos logits de referencia.

| Cuantizacion | Tamano (GB) | PPL media | Delta PPL | KLD media | KLD 99 % | KLD maxima | Top-1 identico |
|---|---:|---:|---:|---:|---:|---:|---:|
| BF16 (referencia) | 58,02 | 3,1694 | 0,000 % | 0,00000 | 0,0000 | 0,00 | 100,00 % |
| AtomicChat MXFP4_MOE | 53,38 | 3,1709 | +0,046 % | 0,00103 | 0,0113 | 0,57 | 98,81 % |
| ZNQ7_L | 52,94 | 3,1709 | +0,047 % | 0,00100 | 0,0113 | 0,45 | 98,81 % |
| Unsloth UD-Q3_K_XL | 49,91 | 3,1806 | +0,352 % | 0,00511 | 0,0608 | 2,56 | 97,41 % |
| ZNQ3_L | 49,28 | 3,1805 | +0,350 % | 0,00350 | 0,0417 | 2,36 | 97,86 % |
| AtomicChat Q3_K_M | 47,57 | 3,3435 | +5,492 % | 0,06044 | 0,6519 | 9,61 | 91,24 % |
| ZNQ3_M | 46,00 | 3,1931 | +0,748 % | 0,00706 | 0,0864 | 3,29 | 96,97 % |
| ZNQ3_S | 41,60 | 3,2113 | +1,321 % | 0,01372 | 0,1679 | 4,67 | 96,01 % |
| Unsloth UD-IQ3_XXS | 41,40 | 3,2436 | +2,341 % | 0,02577 | 0,3176 | 6,82 | 94,58 % |
| GSQ-RCO IQ3_S | 39,97 | 3,2430 | +2,321 % | 0,02704 | 0,2967 | 6,93 | 93,66 % |
| Unsloth UD-Q2_K_XL | 38,33 | 3,2644 | +2,997 % | 0,03241 | 0,3965 | 8,00 | 93,91 % |
| ZNQ2_L | 38,13 | 3,2416 | +2,276 % | 0,02198 | 0,2646 | 8,71 | 94,91 % |
| GSQ-RCO IQ3_XXS | 37,01 | 3,2799 | +3,484 % | 0,03804 | 0,4309 | 9,48 | 92,77 % |
| ZNQ2_M | 35,79 | 3,2721 | +3,240 % | 0,03062 | 0,3534 | 8,12 | 93,90 % |
| AtomicChat IQ2_M | 34,71 | 5,9366 | +87,309 % | 0,69566 | 4,8878 | 15,83 | 71,41 % |
| GSQ-RCO IQ2_S | 34,05 | 3,3308 | +5,091 % | 0,05563 | 0,6672 | 12,72 | 91,59 % |
| ZNQ2_S | 32,60 | no disponible (tabla truncada) | no disponible | no disponible | no disponible | no disponible | no disponible |
| ZNQ2_XS | 29,90 | no disponible en la tabla | no disponible | no disponible | no disponible | no disponible | 89,99 % |

En la descripcion de la model card se indican tambien el tamano de `ZNQ2_S` como 32,7 GB (frente a 32,60 en la tabla) y su cabecera resumida de calidad: 92,25 % top-1 y 0,05106 de KLD media; `ZNQ2_XS` como 29,9 GB con 89,99 % top-1 y 0,08872 de KLD media. No se publican resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: desde 29,9 GB (`ZNQ2_XS`) hasta 58,0 GB (`BF16`), mas el `mmproj` (1,43 GB cuantizado o 3,38 GB BF16) si se usa vision y la cabeza MTP opcional (2,61 GB cuantizada o 5,11 GB BF16).
- PlacAS recomendadas: configuraciones profesionales con 48-96 GB de VRAM (A100 80 GB, H100, L40S, RTX 6000 Ada) para las variantes de mayor calidad; tarjetas de consumo con 24 GB insuficientes para el modelo completo, pero la combinacion de 32 GB de RAM del sistema + 12 GB de VRAM esta documentada por el autor como objetivo de `ZNQ2_S` (32,7 GB).
- Cabe en GPU de consumo: el modelo completo no cabe en una RTX 4090 de 24 GB; las variantes ZNQ2_S (30,4 GB) y ZNQ2_XS (29,9 GB) estan pensadas para uso con descarga a RAM y VRAM combinadas en equipos de 32-48 GB de RAM.
- Opciones de despliegue: `llama.cpp` con soporte ZNQ (fork https://github.com/ilmmatias/llama.cpp) para las variantes cuantizadas; `llama.cpp` estandar para BF16, MTP BF16, `mmproj` BF16, imatrix y corpora (con la salvedad de los tensores fusionados). No se documenta soporte para vLLM, TGI ni Ollama.
- Latencia y throughput: no disponible. El autor solo indica que `ZNQ2_XS` y `ZNQ2_M` estan orientadas a velocidad (2,75-3,75 bpw y >=2,75 bpw respectivamente) y que la MTP puede aprovecharse para decodificacion acelerada, sin cifras de tokens por segundo.

## Comparativa con modelos similares

No hay modelos de la misma categoria con datos completos en la informacion disponible; se compara con cuantizaciones del mismo modelo base y con alternativas de cuantizacion listadas por el autor:

| Modelo / cuantizacion | Parametros | Contexto | Rendimiento (KLD/top-1) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk ZNQ7_L | 95,2B totales / 6,7B activos | 1M | 0,00100 KLD / 98,81 % | Apache 2.0 | Hugging Face, requiere `llama.cpp` ZNQ |
| NemoChonk ZNQ3_S | 95,2B totales / 6,7B activos | 1M | 0,01372 KLD / 96,01 % | Apache 2.0 | Hugging Face, requiere `llama.cpp` ZNQ |
| AtomicChat MXFP4_MOE | 95,2B totales / 6,7B activos | 1M | 0,00103 KLD / 98,81 % | Apache 2.0 (modelo base) | Cuantizacion de terceros, no disponible en este repo |
| Unsloth UD-Q3_K_XL | 95,2B totales / 6,7B activos | 1M | 0,00511 KLD / 97,41 % | Apache 2.0 (modelo base) | Cuantizacion de terceros |
| GSQ-RCO IQ3_XXS | 95,2B totales / 6,7B activos | 1M | 0,03804 KLD / 92,77 % | Apache 2.0 (modelo base) | Cuantizacion de terceros |

Todas las filas parten del mismo modelo base `mistralai/NemoChonk-Nano-95B-A7B-Preview`; las cifras de KLD y top-1 provienen de la evaluacion publicada por el autor del repo. No hay datos disponibles para comparar con modelos de otra familia de tamano o tarea equivalente.

## Limitaciones y advertencias

- Las cuantizaciones ZNQ requieren un build de `llama.cpp` con soporte ZNQ; el visualizador GGUF de Hugging Face muestra celdas de precision vacias para los tipos de tensor ZNQ personalizados.
- El BF16 GGUF, la MTP BF16, el `mmproj` BF16, la imatrix y los corpus pueden requerir desfusionar los tensores fusionados (`attn_qkv`, `attn_qkv_gate`, `ssm_beta_alpha`) si el build de `llama.cpp` de destino no los soporta.
- La tabla de evaluacion publicada esta truncada en la fila `ZNQ2_S`, por lo que no constan sus cifras completas en la tabla principal (solo en la cabecera resumida de la model card) y no hay datos de PPL/KLD para `ZNQ2_XS` en la tabla.
- No hay informacion sobre idiomas soportados, sesgos, tasas de alucinacion ni evaluaciones de tareas (MMLU, HumanEval, GSM8K) para este paquete; las capacidades se heredan del modelo base, del que tampoco se detallan.
- Restricciones de licencia: el modelo base y el repo declaran Apache 2.0; no se detallan restricciones adicionales ni terminos de uso aceptable en la informacion disponible.
- El modelo completo (95,2B totales) no cabe en GPUs de consumo individuales; el uso en hardware modesto depende de descarga a RAM y de las variantes ZNQ2, con degradacion medible (hasta ~10 % de coincidencia top-1 perdida en `ZNQ2_XS`).
- Al ser un paquete de cuantizacion con imatrix y evaluacion publicados por un tercero, conviene validar el comportamiento en el dominio propio antes de llevarlo a produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ilmmatias/NemoChonk-Nano-95B-A7B-Preview-ZNQ-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Fork de `llama.cpp` con soporte ZNQ: https://github.com/ilmmatias/llama.cpp
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Paper, blog o demo adicionales: no disponible
