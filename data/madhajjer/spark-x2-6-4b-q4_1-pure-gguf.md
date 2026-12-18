# madhajjer/Spark-X2.6-4B-Q4_1-pure-GGUF

## Resumen

Spark-X2.6-4B-Q4_1-pure-GGUF es un conjunto de cuantizaciones GGUF del modelo base XHToken/Spark-X2.6-4B, publicadas por el usuario madhajjer. El objetivo declarado es ofrecer inferencia rápida en GPU Pascal de 4 GiB (concretamente GTX 1050, arquitectura `sm_61`), evitando los tipos K-quant que no se ejecutan de forma eficiente en esa generación de hardware. Todas las variantes se cuantizan directamente desde el modelo en BF16.

El repositorio incluye cuatro variantes GGUF: una mixta de precisión (`Q4_1-sharp-pascal`, con matriz de importancia "cyber" y protección por tensor), dos puras `Q4_1` (con y sin matriz de importancia) y una versión con fine-tuning LoRA en Go (`SFT-Q4_1-pure`). Además se distribuyen la plantilla de chat Sharp-Spark v2.0.0, el adaptador LoRA PEFT y un informe de entrenamiento.

La relevancia actual es que demuestra que un modelo de 4B puede ejecutarse con contexto de hasta 24k tokens en 4 GiB de VRAM con decodificación especulativa, y que la cuantización asistida por matriz de importancia mejora la fidelidad frente al BF16 en tareas de código Go sin penalizar la velocidad en hardware antiguo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base XHToken/Spark-X2.6-4B; no se detalla en la informacion proporcionada) |
| Parametros totales | no disponible (el recuento de parametros del repo no esta verificado; no se infiere del tamano de pesos) |
| Parametros activos | no disponible |
| Longitud de contexto | Hasta 24k tokens con `DSpark-Q4_1` y KV `q8_0` en 4 GiB; 8k en la variante mixta |
| Tipos de cuantizacion | `Q4_1` puro; mixta `Q8_0`/`Q5_1`/`Q4_1` (variante sharp-pascal); sin K-quants |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); adaptador LoRA PEFT en safetensors |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo base XHToken/Spark-X2.6-4B (tipo de transformer, atencion, datos de preentrenamiento, uso de RLHF o DPO). Lo que si se documenta es el proceso de cuantizacion y ajuste realizado sobre ese base:

- Cuantizacion directa desde BF16 a `Q4_1`, con dos variantes: pura (todos los tensores en `Q4_1`) y mixta con proteccion por tensor (`Q8_0`/`Q5_1`/`Q4_1`).
- Uso de una matriz de importancia ("cyber imatrix") de 14,9 millones de tokens y contexto 4096, procedente de `peculiar-ragdoll/Sharp-Spark-X2.6-4B-GGUF`, traducida a tipos compatibles con `dp4a` en Pascal.
- Fine-tuning LoRA SFT sobre tareas de codigo Go, con el dataset `madhajjer/go-verify-loop-tasks`, fusionado y cuantizado a `Q4_1` puro.
- Parche específico para `sm_61` (Pascal) y scripts de compilacion, cuantizacion y servicio publicados en el repositorio de GitHub del autor.

## Capacidades

- Generacion de texto conversacional en ingles.
- Generacion y verificacion de codigo, con enfasis en Go (el harness de evaluacion es un agente Go con 27 flags).
- Razonamiento agente multi-paso: el harness `H-0..H-11 + v11` evalua tareas encadenadas con verificacion.
- Soporte de plantilla de chat Jinja (Sharp-Spark v2.0.0) con modo "terse" que reduce tokens de salida.
- Compatibilidad con decodificacion especulativa mediante un modelo drafter `DSpark-Q4_1`.
- No se documentan capacidades de vision, audio, tool calling nativo ni modo de razonamiento explicito en la informacion disponible.

## Casos de uso

- Asistente de codigo Go en estaciones de trabajo con GPU Pascal de 4 GiB: la variante `Q4_1-sharp-pascal` con plantilla terse obtiene 67,4% en Holdout-43 y cabe en 8k de contexto con drafter, por lo que es adecuada para autocompletado y generacion de funciones en entornos sin GPU moderna.
- Agente de verificacion de codigo en bucle (verify-loop): el modelo fue ajustado con el dataset `go-verify-loop-tasks` y evaluado con un harness agente; puede usarse para generar codigo, ejecutar comprobaciones y corregir errores en pipelines locales.
- Procesamiento de contexto largo en 4 GiB: la variante `Q4_1-pure-cyberimatrix` alcanza 24k tokens con KV `q8_0` y 16k en 3612 MiB, util para analizar archivos Go grandes o documentacion extensa en equipos con VRAM limitada.
- Servicio local de chat en ingles: el modelo es conversacional y compatible con endpoints; puede desplegarse con llama.cpp server para prototipos internos sin depender de la nube.
- Evaluacion comparativa de cuantizaciones: el repositorio publica KLD frente a BF16 en wikitext-2 y en un corpus Go, lo que permite usar estas variantes como referencia para estudiar el impacto de la matriz de importancia en modelos de 4B.
- Integracion en pipelines de CI con recursos limitados: al caber en 4 GiB y ejecutarse con `dp4a` en Pascal, puede lanzarse en runners sin GPU dedicada moderna para linting asistido o generacion de tests.

## Benchmarks y rendimiento

Resultados del harness agente Go (mismo harness, 27 flags, `seed=1`):

| Modelo | Plantilla | Holdout-43 | Holdout-OOE (13) | Dev-61 | Full-104 | Call-1 (104) | Tokens salida (104) |
|---|---|---:|---:|---:|---:|---:|---:|
| Base double-quantized (`BF16 -> Q4_0 -> Q4_1`), no publicado | stock | 24/43 (55,8%) | 1/13 | 39/61 (63,9%) | 63/104 (60,6%) | 29/104 | — |
| `SFT`: Go LoRA, `Q4_1-pure` | stock | 26/43 (60,5%) | 4/13 | 34/61 (55,7%) | 60/104 (57,7%) | — | — |
| `bf16src`: base, `Q4_1-pure` desde BF16 | stock | 27/43 (62,8%) | 2/13 | 34/61 (55,7%) | 61/104 (58,7%) | 21/104 | 464.437 |
| `Q4_1-sharp-pascal`: base, cyber imatrix + mixta | stock | 27/43 (62,8%) | 5/13 | — | — | — | 184.593 (HO) |
| `Q4_1-sharp-pascal` + plantilla terse | `sharp-spark-chat-template.jinja` | 29/43 (67,4%) | 5/13 | 38/61 (62,3%) | 67/104 (64,4%) | 29/104 | 418.005 (-10,0%) |

Divergencia KL frente a BF16 (12 chunks de 512 tokens por corpus):

| Modelo | Tamano | Go KLD | Go same top-1 | Wiki KLD |
|---|---:|---:|---:|---:|
| `Q4_1-sharp-pascal` | 3,04 GB | 0,078 | no disponible | no disponible |
| `Q4_1-pure-cyberimatrix` | 2,58 GB | 0,118 | no disponible | no disponible |
| `Q4_1-pure-bf16src` | 2,58 GB | 0,134 | no disponible | no disponible |
| `SFT-Q4_1-pure` | 2,58 GB | 0,141 | no disponible | no disponible |

Otros datos publicados: comparacion pareada Full-104 de `Q4_1-sharp-pascal` + terse frente a `bf16src` con resultado `+13 / -7` (+6 neto), Call-1 `29/104` frente a `21/104` (+38%), y reduccion del 10,0% en tokens de salida. En calidad de codigo, `golangci-lint` falla 0 frente a 5, `guard` 1 frente a 4, `heldout` 1 frente a 4 y `parse` 0 frente a 1.

## Requisitos de hardware

- VRAM: 2,39 GiB para las variantes puras `Q4_1`; 2,83 GiB para `Q4_1-sharp-pascal`. Con KV `q8_0` y drafter `DSpark-Q4_1`, 3876 MiB a 8k de contexto y 3612 MiB a 16k.
- GPU objetivo: GTX 1050 de 4 GiB (Pascal, `sm_61`); el autor indica que las cuantizaciones evitan K-quants para aprovechar `dp4a` en esa arquitectura.
- Cabe en GPU de consumo de 4 GiB; no se documentan requisitos para A100, H100 ni RTX 4090.
- Despliegue: llama.cpp (formato GGUF, con parche `sm_61`), con decodificacion especulativa usando `DSpark-Q4_1`.
- Rendimiento: 33,3 t/s en modo "bare" para las variantes puras; 46-51 t/s con drafter en `Q4_1-pure-cyberimatrix`; +39-40% de velocidad en vivo de `Q4_1-sharp-pascal` frente a `Sharp-Spark Q4_K_XL` en GTX 1050.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Q4_1-sharp-pascal` (este repo) | no disponible | 8k en 4 GiB | Holdout-43 29/43 (67,4%) con terse; Go KLD 0,078 | Apache-2.0 | GGUF en HF |
| `Q4_1-pure-cyberimatrix` (este repo) | no disponible | 24k en 4 GiB | Go KLD 0,118; 46-51 t/s con drafter | Apache-2.0 | GGUF en HF |
| `Sharp-Spark-X2.6-4B-GGUF` (`Q4_K_XL`) | no disponible | no disponible | KLD 0,079 en Go; ~40% mas lento en vivo en GTX 1050 | Apache-2.0 | GGUF en HF |
| `XHToken/Spark-X2.6-4B` (base BF16) | no disponible | no disponible | Referencia de fidelidad (KLD 0) | Apache-2.0 | safetensors en HF |

## Limitaciones y advertencias

- Solo soporta ingles; no hay evidencia de capacidades multilingues.
- La evaluacion se limita a tareas de codigo Go con un harness propio; no hay benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.
- El recuento de parametros no esta verificado y no debe inferirse del tamano de pesos.
- Las cuantizaciones `Q4_1` puras introducen divergencia KL medible frente a BF16 (0,118-0,141 en Go), con riesgo de degradacion en tareas fuera del dominio evaluado.
- La variante `Q4_1-sharp-pascal` depende de una matriz de importancia de terceros (`peculiar-ragdoll`) y de una plantilla de chat concreta; cambiar la plantilla altera los resultados (27/43 con stock frente a 29/43 con terse).
- El fine-tuning SFT en Go reduce el rendimiento general en Dev-61 (34/61 frente a 39/61 del base double-quantized) y en Full-104 (60/104 frente a 63/104).
- El parche `sm_61` y los scripts de compilacion son especificos de Pascal; en otras arquitecturas el rendimiento y la compatibilidad no estan garantizados.
- Licencia Apache-2.0 permite uso comercial, pero deben respetarse las condiciones del modelo base y de la plantilla de terceros.
- Riesgo de alucinacion no cuantificado en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/madhajjer/Spark-X2.6-4B-Q4_1-pure-GGUF
- Modelo base: https://huggingface.co/XHToken/Spark-X2.6-4B
- Repositorio de scripts y notas: https://github.com/madhajjer/spark2.6-4B-gtx1050-setup
- Cuantizaciones de referencia Sharp-Spark: https://huggingface.co/peculiar-ragdoll/Sharp-Spark-X2.6-4B-GGUF
- Dataset de SFT: `madhajjer/go-verify-loop-tasks` (referenciado en la model card; no se proporciona URL directa)
