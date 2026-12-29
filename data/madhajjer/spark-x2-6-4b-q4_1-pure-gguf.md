# madhajjer/Spark-X2.6-4B-Q4_1-pure-GGUF

## Resumen

Spark-X2.6-4B-Q4_1-pure-GGUF es un conjunto de cuantizaciones GGUF publicadas por el usuario madhajjer a partir del modelo base XHToken/Spark-X2.6-4B. El objetivo del repositorio es ofrecer variantes optimizadas para GPUs Pascal (sm_61, como la GTX 1050 de 4 GiB) mediante cuantizaciones Q4_1 que evitan los K-quants, con el fin de acelerar la decodificación en hardware antiguo.

El repositorio incluye cuatro variantes: dos con cuantización mixta y matriz de importancia (imatrix) orientada a código Go, una pura Q4_1 derivada directamente de BF16 y una versión con fine-tune LoRA/SFT específica de programación en Go. Todas comparten una licencia Apache-2.0 y están pensadas para su uso con llama.cpp o servidores compatibles con GGUF.

Su relevancia radica en demostrar que modelos de 4B pueden ejecutarse de forma práctica en GPUs consumer con 4 GiB de VRAM, con ventanas de contexto de hasta 24k tokens y velocidades de decodificación de 33 a 51 tokens por segundo según la variante y el uso de un modelo borrador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: XHToken/Spark-X2.6-4B) |
| Parametros totales | no disponible (el recuento no esta verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 24k tokens con las variantes Q4_1-pure; 8k en la variante sharp-pascal sobre 4 GiB |
| Tipos de cuantizacion | Q4_1 pura; Q4_1 mixta con Q8_0/Q5_1/Q4_1 (sharp-pascal); imatrix |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF, safetensors (adapter PEFT LoRA) |

## Arquitectura y entrenamiento

La arquitectura interna del modelo base XHToken/Spark-X2.6-4B no se detalla en la informacion disponible. Las cuantizaciones publicadas se generaron directamente desde BF16 mediante llama.cpp con soporte de imatrix. La variante `Q4_1-sharp-pascal` emplea cuantizacion mixta (Q8_0, Q5_1 y Q4_1) con un mapa de proteccion por tensor derivado de una imatrix de 14,9 millones de tokens y contexto 4096 de la familia Sharp-Spark.

La variante SFT aplica un fine-tune LoRA en tareas de programacion en Go, entrenado sobre el dataset `madhajjer/go-verify-loop-tasks` y posteriormente fusionado y cuantizado a Q4_1. El repositorio incluye el adaptador PEFT y un informe de entrenamiento con la configuracion y la curva de perdida.

## Capacidades

- Generacion de texto conversacional en ingles.
- Generacion y correccion de codigo Go (etiqueta `go` y `code` en el repositorio).
- Flujos agenticos de edicion y verificacion de codigo (tags `verify-loop`, `go`).
- Plantilla de chat Sharp-Spark v2.0.0 (modo terse) que reduce el numero de tokens de salida.
- Ejecucion de tareas de razonamiento visual del benchmark ARC-AGI-2 Public Evaluation segun los ficheros de resultados incluidos.
- Compatibilidad con `llama.cpp` y servidores compatibles con endpoints.
- Soporte de decodificacion especulativa mediante el modelo borrador `DSpark-Q4_1` (hasta 46-51 t/s en GTX 1050).
- No se documentan capacidades de vision, audio, tool calling ni multilingualidad aparte del ingles.

## Casos de uso

- Asistente de programacion en Go en equipos con GPU antigua: las variantes Q4_1 permiten ejecutar un modelo de 4B en una GTX 1050 con 4 GiB y solicitar ediciones de codigo verificadas mediante el harness agentico incluido.
- Generacion de parches de codigo con verificacion automatica: el modelo se integra en un bucle verify-loop donde se llama repetidamente con salida estructurada; el SFT de Go obtiene 26/43 en Holdout-43 y 4/13 en Holdout-OOE.
- Prototipado local de agentes de codigo sin conexion: contextos de hasta 24k tokens en las variantes Q4_1-pure permiten mantener historiales largos de edicion y pruebas.
- Servidor de inferencia en infraestructura heredada: al usar Q4_1 (sin K-quants) se garantiza compatibilidad con Pascal `sm_61` y decodificacion via `dp4a`, lo que permite desplegar con llama.cpp y obtener 33 t/s en baseline.
- Reduccion de coste de tokens en tareas de edicion: la plantilla Sharp terse reduce el numero de tokens generados en un 10,0% en Full-104 respecto al baseline (`-46,4k` tokens), relevante para APIs de pago por token.
- Evaluacion comparativa de cuantizaciones: el repositorio publica KLD (0,078 en sharp-pascal, 0,118 en pure-cyberimatrix, 0,134 en bf16src) y resultados en Holdout-43/Full-104 utiles para estudios de calidad de cuantizacion.

## Benchmarks y rendimiento

Tabla de resultados en el harness Go agentico (mismo harness H-0..H-11 + v11, mismo seed=1) segun la informacion proporcionada:

| Modelo | Plantilla | Holdout-43 | Holdout-OOE (13) | Dev-61 | Full-104 | Call-1 (104) | Tokens de salida (104) |
|---|---|---:|---:|---:|---:|---:|---:|
| Base double-quantized (no publicado) | stock | 24/43 (55,8%) | 1/13 | 39/61 (63,9%) | 63/104 (60,6%) | 29/104 | no disponible |
| SFT Go LoRA Q4_1-pure | stock | 26/43 (60,5%) | 4/13 | 34/61 (55,7%) | 60/104 (57,7%) | no disponible | no disponible |
| bf16src Q4_1-pure | stock | 27/43 (62,8%) | 2/13 | 34/61 (55,7%) | 61/104 (58,7%) | 21/104 | 464.437 |
| Q4_1-sharp-pascal | stock | 27/43 (62,8%) | 5/13 | no disponible | no disponible | no disponible | 184.593 (HO) |
| Q4_1-sharp-pascal + terse | sharp-spark-chat-template.jinja | 29/43 (67,4%) | 5/13 | 38/61 (62,3%) | 67/104 (64,4%) | 29/104 | 418.005 (-10,0%) |

Resultados adicionales:

- Full-104 emparejado (sharp-pascal terse vs bf16src): +13/-7 (+6 neto). ENV 49/59 vs 44/59, OOE 18/45 vs 17/45, Call-1 29/104 vs 21/104, -10,0% de tokens de salida.
- Calidad de linters: `golangci-lint` fallos 0 vs 5, `guard` 1 vs 4, `heldout` 1 vs 4, `parse` 0 vs 1.
- KLD en Go: 0,078 (sharp-pascal); 0,118 (pure-cyberimatrix); 0,134 (bf16src); 0,141 (SFT). En wiki, pure-cyberimatrix reporta -17% de KLD respecto a bf16src.
- Velocidad reportada en GTX 1050: 33,3 t/s en baseline puro; 46-51 t/s con DSpark-Q4_1; sharp-pascal +39-40% mas rapido que Sharp-Spark Q4_K_XL.
- ARC-AGI-2 Public Evaluation (120 tareas, pass@2) aparece como fichero de resultados `arc_agi2_sharp_pascal_summary.json`; los valores numericos concretos no estan disponibles en el texto proporcionado.

## Requisitos de hardware

- VRAM de inferencia: 2,83 GiB para sharp-pascal; 2,39 GiB para las variantes Q4_1-pure; el modelo cabe en GPUs de 4 GiB.
- Contexto maximo documentado: 8k en sharp-pascal y 24k en Q4_1-pure (16k usa 3612 MiB con KV en q8_0 sobre 4 GiB).
- GPU objetivo principal: GTX 1050 (Pascal `sm_61`, 4 GiB); compatible con cualquier GPU que soporte `dp4a` o cuantizacion GGUF.
- Rendimiento: 33,3 t/s base; 46-51 t/s con modelo borrador DSpark-Q4_1.
- Despliegue: llama.cpp; soporte de endpoints compatibles; el repositorio incluye scripts de build/quantize/serve en GitHub.
- Requiere plantilla de chat `sharp-spark-chat-template.jinja` para obtener los mejores resultados (ganancia de +3/-1 en Holdout-43 frente a plantilla stock).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Comentario |
|---|---:|---:|---|---|---|
| Spark-X2.6-4B-Q4_1-sharp-pascal (este) | no disponible | 8k en 4 GiB | Apache-2.0 | HF | Mejor precision en Go (0,078 KLD, 29/43) |
| Spark-X2.6-4B-Q4_1-pure-cyberimatrix | no disponible | 24k | Apache-2.0 | HF | Mejor contexto y velocidad, menor precision |
| peculiar-ragdoll/Sharp-Spark-X2.6-4B-GGUF | no disponible | no disponible | Apache-2.0 | HF | Base de la imatrix y de la plantilla usada |
| XHToken/Spark-X2.6-4B (BF16) | no disponible | no disponible | no disponible | HF | Modelo base sin cuantizar |

No se proporcionan otras alternativas comparables en la informacion disponible.

## Limitaciones y advertencias

- El modelo solo declara soporte de ingles; el rendimiento en otros idiomas no esta evaluado.
- El tamano de parametros y la arquitectura no estan verificados: no se debe inferir tamano de pesos ni VRAM a partir del recuento de parametros.
- Las cuantizaciones Q4_1 pierden precision frente a BF16; el repositorio publica KLD para cuantificar la perdida (0,078 a 0,141 segun variante).
- La variante SFT empeora el rendimiento en Holdout-43 respecto a bf16src (26/43 vs 27/43) y en Dev-61 (34/61 vs 39/61 en la base double-quantized), por lo que no es una mejora universal.
- La variante sharp-pascal limita el contexto a 8k en 4 GiB; para contextos mayores hay que usar las variantes pure.
- Los tests se realizan en un harness propio (H-0..H-11 + v11) con 27 flags y seed=1; resultados pueden variar fuera de ese entorno.
- Licencia Apache-2.0 permite uso comercial, pero se recomienda revisar las condiciones de la imatrix y la plantilla provenientes de Sharp-Spark (tambien Apache-2.0).
- Existencia de sesgos inherentes al corpus de entrenamiento no detallado en la informacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/madhajjer/Spark-X2.6-4B-Q4_1-pure-GGUF
- Modelo base: https://huggingface.co/XHToken/Spark-X2.6-4B
- Sharp-Spark GGUF (fuente de imatrix y plantilla): https://huggingface.co/peculiar-ragdoll/Sharp-Spark-X2.6-4B-GGUF
- Scripts y notas de build/quantize/serve: https://github.com/madhajjer/spark2.6-4B-gtx1050-setup
- ARC-AGI-2 benchmarking oficial: https://github.com/arcprize/arc-agi-benchmarking
- Dataset de SFT: https://huggingface.co/datasets/madhajjer/go-verify-loop-tasks
