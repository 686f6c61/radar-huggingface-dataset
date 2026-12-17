# fly9i/Qwen4-35B-A3B-FP8-EXL3-4bit-trunk

## Resumen

Este repositorio contiene un overlay de cuantizacion EXL3 (trellis de 4 bits) para el modelo base Qwen/Qwen4-35B-A3B-FP8, publicado por el usuario fly9i. No es un modelo independiente: almacena unicamente los tensores cuantizados del tronco (trunk) que reemplazan a los tensores BF16 originales, mientras que los expertos enrutados y la tabla PLE permanecen en el formato FP8 oficial. El paquete completo ocupa 1,2 GB.

El modelo subyacente es un transformer MoE de 35.000 millones de parametros totales con 3.000 millones activos por token, disenado para razonamiento, generacion de codigo, matematicas y tool calling, con ventana de contexto de hasta 128K (validado con la prueba needle a 64K y 128K). La cuantizacion EXL3 K=4 reduce el tronco a 4 bits mediante codigos trellis calibrados con Hessian, lo que permite ejecutar el modelo con menos memoria y mayor velocidad de decodificacion en hardware modesto como una DGX Spark.

La relevancia de este repositorio radica en que documenta una receta de cuantizacion mixta (E4AH-X6: tronco a 4 bits + expertos enrutados a 6 bits) que acelera la inferencia entre un 42% y un 68% respecto al FP8 oficial, con una perdida de precision medida y acotada en tareas de generacion. Requiere un motor de inferencia personalizado (spark-engine posterior a v0.3.16) y no es cargable directamente por transformers ni exllamav3.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion GDN y QSA, capa MTP y tabla PLE |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (3B) |
| Longitud de contexto | Hasta 128K (validado con needle 64K/128K) |
| Tipos de cuantizacion | EXL3 trellis 4 bits (K=4) en tronco; FP8 en expertos enrutados; BF16 en router, PLE y MTP |
| Idiomas soportados | No disponible (evaluado en ingles y chino con CMMLU) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tensores .trellis y FP8) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B-FP8 emplea una arquitectura MoE con atencion GDN (gated delta network) y QSA (query-sparse attention), junto con una capa MTP (multi-token prediction) y una tabla PLE (parameter-light embedding). El repositorio overlay no entrena el modelo: re-cuantiza los pesos BF16 del tronco a codigos trellis EXL3 de 4 bits mediante el comando `quantize_exl3` de exllamav3 con K=4 y calibracion Hessian. Los 423 tensores lineales del tronco (GDN qkv/z/out, QSA q/k/v/o/indexer, experto compartido, lm_head y HC down/up en los 81 sitios) pasan a 4 bits, mientras que el router, las proyecciones PLE, las filas HC inject y la capa MTP se mantienen en BF16. Los expertos enrutados conservan los tensores FP8 oficiales.

La receta recomendada E4AH-X6 combina el overlay de tronco a 4 bits con expertos enrutados a 6 bits (del repositorio hermano `fly9i/Qwen4-35B-A3B-FP8-EXL3-6bit-trunk`), reduciendo la memoria residente de expertos de 32,2 GB a 24,3 GB. El montaje se realiza con el script `assemble_recipe.py`, que enlaza los ficheros oficiales, anade el overlay y sustituye `config.json` e `index.json` por los de la receta. La carga requiere un build de spark-engine con soporte EXL3 para expertos enrutados de Qwen4 (posterior a v0.3.16).

## Capacidades

- Generacion de texto en prosa, texto estructurado y codigo.
- Razonamiento matematico con modo thinking activable (GSM8K: 96,3% sin thinking, 98,3% con thinking en la receta E4AH-X6).
- Generacion de codigo (HumanEval: 91,5% sin thinking, 96,3% con thinking; MBPP: 77,8%).
- Tool calling / function calling (99,47% de acierto en un conjunto interno de 189 casos).
- Razonamiento multi-paso y agentes mediante modo thinking.
- Capacidades multilingues: evaluado en chino con CMMLU (82,76% en la receta E4AH-X6).
- Vision: la configuracion de referencia menciona "vision on" en el pool de KV, lo que indica soporte multimodal en el modelo base.
- Contexto largo: recuperacion perfecta (40/40) en needle a 64K y 128K con 4 y 64 claves.
- Prediccion multi-token (capa MTP) para decodificacion especulativa.

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con hasta 128K tokens de contexto, manteniendo el historial completo sin truncar y con tool calling para consultar sistemas internos (99,47% de acierto en tool calling).
- Generacion de codigo en produccion: con HumanEval del 96,3% en modo thinking y soporte de tool calling, puede integrarse en pipelines de CI/CD para revision de codigo, generacion de tests y correccion automatica de errores.
- Asistentes de razonamiento matematico: el modo thinking eleva GSM8K al 98,3%, adecuado para tutoria educativa y resolucion de problemas paso a paso.
- Despliegue en hardware de borde o estaciones de trabajo: la receta E4AH-X6 reduce la memoria residente a 73,9 GiB (con pool KV de 1M tokens y vision activada) y acelera la decodificacion un 42-68%, permitiendo servir el modelo en una unica DGX Spark (GB10).
- Procesamiento de documentos largos: la ventana de 128K con recuperacion perfecta en needle permite analisis de contratos, informes o codebases completos en una sola pasada.
- Agentes autonomos multi-paso: la combinacion de thinking mode, tool calling y contexto largo habilita agentes que planifican, ejecutan herramientas y verifican resultados en cadenas de varios pasos.
- Servicio de inferencia de alto rendimiento: con 91-107 tok/s por stream en un solo flujo y 178-257 tok/s en cuatro flujos (receta E4AH-X6), es viable para aplicaciones interactivas con multiples usuarios concurrentes.

## Benchmarks y rendimiento

Rendimiento de la receta E4AH-X6 frente al FP8 oficial (misma DGX Spark GB10, mismo binario):

| Metrica | FP8 oficial | E4AH-X6 | Diferencia |
|---|---:|---:|---:|
| Decode step, sin especulacion (1 fila / 4 filas) | 27,8 / 35,9 ms | 15,1 / 21,3 ms | -46% / -41% |
| Tokens/s servidos, 1 stream (prosa / estructurado / codigo / greedy) | 54,8 / 68,4 / 61,3 / 58,9 | 91,3 / 106,8 / 97,6 / 99,1 | +56-68% |
| Tokens/s servidos, 4 streams (prosa / estructurado / codigo / greedy) | 124,8 / 181,0 / 128,8 / 127,4 | 178,1 / 256,9 / 183,1 / 186,8 | +42-47% |
| Prefill tok/s a 4K / 16K / 64K | 2534 / 2551 / 2464 | 2864 / 2812 / 2631 | +3-13% |
| Memoria residente (pool KV 1M, vision on) | 84,2 GiB | 73,9 GiB | -10,3 GiB |
| Perplejidad wikitext-2 (BF16 original: 6,5667) | 6,5655 | 6,6077 | +0,62% vs BF16 |
| Perplejidad Wikipedia china (BF16 original: 12,9297) | 12,968 | 13,077 | +1,14% vs BF16 |
| KL held-out vs BF16 original / exp(KL)-1 | 0,0277 / 2,8% | 0,0526 / 5,4% | — |
| Acuerdo top-1 vs BF16 / vs FP8 | 95,46% / 98,58% | 93,27% / 93,05% | — |

Precision en tareas (greedy, emparejado con FP8 oficial):

| Tarea | FP8 oficial | E4AH-X6 |
|---|---:|---:|
| CMMLU (11.582) | 82,19 | 82,76 |
| GSM8K, thinking off (1.319) | 97,04 | 96,29 |
| GSM8K, thinking on (primeros 300) | 97,67 | 98,33 |
| HumanEval, thinking off / on | 94,51 / 95,12 | 91,46 / 96,34 |
| MBPP (500) | 79,80 | 77,80 |
| Tool calling (189, interno) | 100 | 99,47 |
| Needle 64K/128K (4 y 64 claves, 40 cada uno) | 40/40, 40/40 | 40/40, 40/40 |

Diferencia agrupada sin CMMLU (2.636 items, IC 95%): -0,83 pp [-1,55, -0,11]. Con CMMLU (14.218 items): +0,31 pp [-0,04, +0,66]. El overlay solo de tronco E4AH (expertos FP8 oficiales) midio -0,34 pp en las mismas tareas de generacion.

## Requisitos de hardware

- VRAM estimada: la receta E4AH-X6 ocupa 73,9 GiB de memoria residente con pool KV de 1M tokens y vision activada; el FP8 oficial ocupa 84,2 GiB. El overlay solo (E4AH) pesa 1,06 GiB.
- GPU recomendadas: DGX Spark (GB10) es la plataforma de referencia medida. No se han publicado mediciones en A100, H100 ni RTX 4090.
- GPU de consumo: no disponible; el modelo base de 35B en FP8/EXL3 mixto no cabe en GPUs de consumo tipicas (24 GB o menos) sin cuantizacion adicional no documentada.
- Opciones de despliegue: requiere spark-engine con soporte EXL3 para expertos enrutados de Qwen4 (posterior a v0.3.16). No es cargable por exllamav3 ni transformers tal cual. El montaje se realiza con `assemble_recipe.py`.
- Latencia y throughput: 15,1 ms por paso de decodificacion (1 fila) y 21,3 ms (4 filas); 91,3-106,8 tok/s por stream en un flujo y 178,1-256,9 tok/s en cuatro flujos; prefill de 2631-2864 tok/s a 4K-64K. Arranque en frio/caliente: 11,0/9,5 s (aproximadamente 1 s mas lento que el FP8 oficial).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-FP8 (oficial) | 35B totales / 3B activos | 128K | FP8 | Apache 2.0 | Hugging Face |
| Este overlay (E4AH, tronco 4 bits) | 35B / 3B | 128K | EXL3 4 bits + FP8 expertos | Apache 2.0 | Hugging Face (requiere montaje) |
| Receta E4AH-X6 (tronco 4 bits + expertos 6 bits) | 35B / 3B | 128K | EXL3 4/6 bits + FP8 MTP | Apache 2.0 | Hugging Face (requiere montaje) |
| Overlay tronco 6 bits (repo hermano) | 35B / 3B | 128K | EXL3 6 bits + FP8 expertos | Apache 2.0 | Hugging Face |

No se dispone de comparativas con modelos de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio no es autonomo: solo contiene los tensores del overlay; es imprescindible descargar el modelo base oficial Qwen/Qwen4-35B-A3B-FP8 y montar la receta con `assemble_recipe.py`.
- No es cargable por transformers ni exllamav3 sin modificaciones; requiere un build especifico de spark-engine (posterior a v0.3.16).
- Perdida de precision en generacion con thinking desactivado: aproximadamente 0,8 pp agrupados, estadisticamente significativa (HumanEval thinking off: -3,05 pp [-5,68, -0,42]). Con thinking activado las diferencias quedan dentro de +-1,3 pp.
- La KL respecto al BF16 original es aproximadamente el doble que la del checkpoint FP8 oficial (0,0526 frente a 0,0277 en E4AH-X6).
- Arranque en frio aproximadamente 1 s mas lento que el directorio FP8 oficial, causa no identificada.
- Riesgo de alucinacion inherente al modelo base; no se han publicado evaluaciones especificas de sesgo o alucinacion para esta cuantizacion.
- Idiomas soportados no documentados en la model card; las evaluaciones se limitan a ingles y chino.
- Licencia Apache 2.0 permite uso comercial, pero la redistribucion debe mantener los avisos de licencia y atribucion.
- Las mediciones de rendimiento provienen de una unica plataforma (DGX Spark GB10) y un unico binario; no hay datos en otras GPU.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/fly9i/Qwen4-35B-A3B-FP8-EXL3-4bit-trunk
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Repositorio hermano (expertos 6 bits): https://huggingface.co/fly9i/Qwen4-35B-A3B-FP8-EXL3-6bit-trunk
- Carpeta X6 del repositorio hermano: https://huggingface.co/fly9i/Qwen4-35B-A3B-FP8-EXL3-6bit-trunk/tree/main/X6
