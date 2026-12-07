# Aisaieve/maple-preview-GGUF-head-q6k-q8

## Resumen

Maple-Preview es un modelo de lenguaje causal con arquitectura de mezcla de expertos (MoE) desarrollado por DeepGrove AI, distribuido bajo licencia MIT. Esta ficha concreta corresponde a una cuantizacion no oficial de la comunidad (autor Aisaieve) sobre la release ternaria oficial `deepgrove/maple-preview-GGUF`, en la que unicamente se recuantizan los tensores de la cabeza de lenguaje (`output.weight` y `token_embd.weight`) a Q6_K o Q8_0, manteniendo el resto de pesos en formato ternario TQ1_0. El modelo cuenta con 20.214.030.336 parametros totales y una anchura de cabeza de 2048 (vocabulario de 151.936 tokens).

La relevancia de esta variante es practica: reduce el tamano del fichero respecto a la cabeza en FP16 (de 5,06 GiB a 4,37-4,51 GiB) y, contraintuitivamente, mejora la velocidad de generacion porque la cabeza completa se lee una vez por token. Con una ventana de contexto de hasta 131.072 tokens y un patron de atencion 3:1 entre ventana deslizante de 512 y atencion global, el modelo completo cabe en una GPU de consumo de 8 GB con cache KV en f16.

Es importante senalar que estos GGUF requieren un fork especifico de llama.cpp con soporte para la arquitectura `maple` y kernels TQ1_0 en GPU; con llama.cpp estandar el modelo puede cargar y generar texto correcto mientras ejecuta silenciosamente las capas ternarias en CPU, con una penalizacion de 15-18x en rendimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE causal (arquitectura `maple`), atencion hibrida 3:1 SWA-512 : global |
| Parametros totales | 20.214.030.336 |
| Parametros activos | no disponible |
| Longitud de contexto | 131.072 tokens (segun flags de lanzamiento documentados) |
| Tipos de cuantizacion | TQ1_0 (matrices ternarias), F32 (norms, `ffn_gate_inp`), cabeza LM en Q6_K o Q8_0 |
| Idiomas soportados | en |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura de mezcla de expertos con 291 tensores en total: 168 tensores ternarios TQ1_0 (matrices de pesos) y 121 tensores F32 (normalizaciones y `ffn_gate_inp`, la compuerta de enrutamiento de expertos). La atencion es hibrida con una proporcion 3:1 entre ventana deslizante de 512 tokens y atencion global, de modo que solo 6 de las 24 capas mantienen una cache KV de contexto largo, lo que resulta en aproximadamente 12 KiB por token. La cabeza de lenguaje tiene dimension 2048 x 151.936.

Esta variante concreta no introduce entrenamiento adicional: parte del GGUF oficial con cabeza en FP16 y recuantiza unicamente dos tensores (`output.weight` y `token_embd.weight`) en un unico paso de cuantizacion, copiando el resto byte a byte sin desquantizar, de modo que no se anade perdida ternaria adicional. No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional y causal en ingles.
- Razonamiento (etiqueta `reasoning` en los metadatos del modelo).
- Arquitectura MoE con enrutamiento por compuerta (`ffn_gate_inp` en F32), lo que permite activar solo un subconjunto de expertos por token.
- Soporte de contexto largo de hasta 131.072 tokens, adecuado para documentos extensos.
- Inferencia en CPU y GPU mediante llama.cpp (con el fork requerido para GPU).
- Servidor compatible con la API de llama.cpp (`llama-server`), lo que habilita integracion via HTTP.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multimodales (vision, audio): no disponibles.
- Capacidades multilingues: limitadas al ingles segun el campo `language: en`.

## Casos de uso

- Procesamiento de documentos largos: con 131.072 tokens de contexto y atencion hibrida que mantiene solo 6 capas con KV largo, el modelo puede resumir o extraer informacion de contratos, informes o bases de codigo extensas en una sola pasada, cabiendo en una GPU de 8 GB.
- Despliegue en hardware de consumo: la cuantizacion ternaria TQ1_0 con cabeza Q6_K/Q8_0 permite ejecutar un modelo de 20.000 millones de parametros en una RTX 4060 Laptop de 8 GB, algo inviable con pesos en FP16 convencionales.
- Asistente conversacional autoalojado: mediante `llama-server` se expone un endpoint HTTP compatible con clientes de chat, adecuado para prototipos y entornos con requisitos de privacidad que impidan usar APIs en la nube.
- Generacion de texto en lote con throughput alto: la velocidad de generacion medida (161-166 t/s en `tg128` con cabeza cuantizada frente a 130,7 t/s con FP16) hace viable servir varias peticiones concurrentes en una sola GPU de gama media.
- Investigacion sobre cuantizacion ternaria: el repositorio documenta el procedimiento exacto de recuantizacion de la cabeza (`llama-quantize` con `--output-tensor-type` y `--token-embedding-type`), sirviendo como referencia reproducible para estudiar el impacto de la precision de la cabeza en perplejidad.
- Evaluacion de modelos de razonamiento en ingles: util para comparar el comportamiento de un MoE ternario frente a alternativas densas en tareas de razonamiento, dado su caracter de release "preview".
- Inferencia en CPU sin GPU: el modelo funciona en modo solo CPU a aproximadamente 1/15 de la velocidad en GPU, lo que permite desplegarlo en servidores sin acelerador para tareas de baja frecuencia.

## Benchmarks y rendimiento

Los unicos datos publicados corresponden a perplejidad y velocidad de esta cuantizacion, no a benchmarks academicos estandar (MMLU, HumanEval, GSM8K no disponibles).

Perplejidad en `wiki.test.raw` (583 fragmentos, `-c 512`, sin imatrix):

| Cabeza LM | PPL | Delta vs FP16 |
|---|---:|---:|
| FP16 | 79,3798 | — |
| Q8_0 | 79,6133 | +0,234 (+0,30 %) |
| Q6_K | 79,9032 | +0,523 (+0,66 %) |

Velocidad en RTX 4060 Laptop (8 GB), CUDA, `-ngl 99`, `-ub 512`:

| Cabeza LM | Tamano | pp512 (t/s) | tg128 (t/s) |
|---|---:|---:|---:|
| FP16 | 5,06 GiB | 2348 | 130,7 |
| Q8_0 | 4,51 GiB | 2313 | 161,8 |
| Q6_K | 4,37 GiB | 2382 | 165,8 |

Contexto largo (cabeza Q8_0, `-c 131072`, `-ub 512`), a profundidad 120k:

| Cache KV | VRAM @128k | pp512 @ d120k | tg32 @ d120k |
|---|---:|---:|---:|
| f16 (por defecto) | 7501 MiB | 995 t/s | 62,5 t/s |
| q8_0 | 6911 MiB | 939 t/s | 47,7 t/s |

## Requisitos de hardware

- VRAM estimada: aproximadamente 5,4 GiB con `-c 4096` y `-ngl 99`; aproximadamente 7,5 GiB con contexto completo de 131.072 tokens y cache KV en f16.
- GPU probada: RTX 4060 Laptop (8 GB) con CUDA 13 y build `1dc878db0` (b12912) del fork.
- Cabe en GPU de consumo de 8 GB con contexto completo; el modelo completo con cabeza Q6_K ocupa 4,37 GiB en disco.
- Despliegue: exclusivamente mediante el fork `deepgrove-ai/llama.cpp` con soporte de arquitectura `maple` y kernels TQ1_0 en GPU. Con llama.cpp estandar las capas ternarias caen a CPU (sintoma: `pp512` de 125-153 t/s en lugar de 2300+, `tg128` de ~32 t/s en lugar de 130-166 t/s).
- Flags recomendados: `-c 131072 -ngl 99 -ub 512`; no usar `-ctk`/`-ctv`, mantener KV en f16 (cuantizarlo ahorra ~590 MiB pero cuesta ~24 % de velocidad de decodificacion a profundidad larga).
- Inferencia solo CPU posible a aproximadamente 1/15 de la velocidad en GPU.
- Almacenamiento y RAM: los ficheros se mapean en memoria (mmap); prever ~5 GiB de cache de paginas para los pesos.
- Throughput medido: 2313-2382 t/s en prefill (`pp512`) y 161,8-165,8 t/s en generacion (`tg128`) con cabeza cuantizada en RTX 4060 Laptop.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Maple-Preview (cabeza Q6_K, esta ficha) | 20.214 M | 131.072 | MIT | GGUF TQ1_0 | Requiere fork de llama.cpp; ~4,37 GiB |
| Maple-Preview (cabeza Q8_0, esta ficha) | 20.214 M | 131.072 | MIT | GGUF TQ1_0 | Requiere fork de llama.cpp; ~4,51 GiB |
| Maple-Preview upstream (cabeza FP16) | 20.214 M | 131.072 | MIT | GGUF TQ1_0 | Release oficial DeepGrove; ~5,06 GiB |
| Maple-Preview upstream (cabeza Q4_K) | 20.214 M | 131.072 | MIT | GGUF TQ1_0 | Release oficial DeepGrove; ~4,64 GiB |

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos alternativos de otros desarrolladores en la informacion proporcionada, por lo que no es posible establecer una comparativa de rendimiento con terceros.

## Limitaciones y advertencias

- Cuantizacion no oficial: el repositorio no esta afiliado ni respaldado por DeepGrove AI; solo se modifican dos tensores respecto al release oficial.
- Dependencia de un fork: sin el fork `deepgrove-ai/llama.cpp` con kernels TQ1_0 para GPU, el modelo puede producir texto correcto pero ejecutarse mayoritariamente en CPU sin aviso claro, con una penalizacion de 15-18x.
- Idiomas: unicamente ingles (`language: en`); no se garantiza calidad en castellano ni en otros idiomas.
- Perdida de precision: la recuantizacion de la cabeza anade +0,30 % (Q8_0) y +0,66 % (Q6_K) de perplejidad respecto a FP16; es un incremento pequeno pero medible.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; como modelo generativo causal, es esperable en tareas de hechos verificables.
- Sesgos conocidos: no documentados en la informacion proporcionada.
- Estado "preview": el nombre sugiere una release preliminar; no hay garantias de estabilidad de API ni de soporte a largo plazo.
- Restricciones de licencia: MIT permite uso comercial, pero conviene verificar el campo de licencia del espejo en ModelScope antes de redistribuir.
- Cache KV: cuantizarla a q8_0 reduce VRAM pero degrada la decodificacion a profundidad larga (~24 %); se recomienda mantener f16.
- No usar `COPY` como tipo base al recuantizar la cabeza: el cuantizador omite todos los tensores e ignora los flags de tipo de salida.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Aisaieve/maple-preview-GGUF-head-q6k-q8
- Modelo base: https://huggingface.co/deepgrove/maple-preview-GGUF
- Fork de llama.cpp con soporte Maple y TQ1_0: https://github.com/deepgrove-ai/llama.cpp
- Espejo en ModelScope: buscar `maple-preview-GGUF` (URL directa no disponible)
