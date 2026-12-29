# BobClawblaw/Hy4.1-flash-FITQ2-3.0bpw-dense6bpw

## Resumen

Hy4.1-flash-FITQ2-3.0bpw-dense6bpw es una cuantizacion comunitaria del modelo tencent/Hy4.1-flash publicada por el usuario BobClawblaw en Hugging Face. El checkpoint original es un modelo MoE de 220,26B parametros totales con 42 capas, atencion MLA hibrida (sliding/sparse), 512 expertos por capa con top-16, tablas Engram de 4 capas y una torre de vision SigLIP2 de 27 capas, orientado a tareas image-text-to-text.

La version cuantizada reduce el peso a 111,77 GiB (120,1 GB de repositorio) mediante FITQ 2.0 a 3,0 bpw en los expertos enrutados, un backbone denso cuantizado a 6 bits en MLX affine (group_size=64) y tablas Engram a 6 bits (group_size=32), manteniendo la torre de vision en BF16 sin perdidas. El mismo checkpoint sirve para inferencia nativa en Apple Silicon (Metal 4 NAX) y en CUDA SM12.1 empaquetado como fp8g.

Es relevante porque permite ejecutar un modelo de 220B en un unico Apple M5 Ultra de 512 GB (~65 GiB cableados) o en 2x NVIDIA DGX Spark de 128 GB con RoCE, con contexto de 131.072 tokens y decodificacion especulativa mediante el drafter DFly2.1 integrado de 5 capas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrida: MLA sliding/sparse + LatentMoE (512 expertos, top-16) + tablas Engram + torre de vision SigLIP2 ViT |
| Parametros totales | 220,26B (modelo base); alcance no verificado en este repositorio |
| Parametros activos | no disponible |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | FITQ 2.0 3,0 bpw (`fq3` trellis) en expertos enrutados; 6 bits MLX affine g64 en backbone denso, atencion, expertos compartidos, emb y lm_head; 6 bits g32 en Engram; BF16 sin perdidas en torre de vision |
| Idiomas soportados | no disponible |
| Licencia | tencent-hy-1.0 (etiquetada como "other", con enlace a LICENSE) |
| Formato de pesos | safetensors (90 shards + `fitq_manifest.json` firmado criptograficamente; 99 archivos en total) |

## Arquitectura y entrenamiento

El modelo base tencent/Hy4.1-flash combina 42 capas con atencion MLA hibrida (sliding y sparse), LatentMoE con 512 expertos y top-16, cuatro capas de tablas Engram, un drafter DFly2.1 integrado de 5 capas para decodificacion especulativa y una torre de vision SigLIP2 ViT de 27 capas. No se aportan en la model card detalles sobre el dataset de entrenamiento, el numero de tokens ni si se aplicaron tecnicas de RLHF o DPO.

La cuantizacion es obra de la comunidad (no oficial). Los 41 estratos MoE con expertos enrutados se cuantizan con FITQ 2.0 a 3,0 bpw mediante trellis `fq3`, acompanado de un manifiesto firmado `fitq_manifest.json`. El backbone denso (capa 0, atencion MLA/sparse, expertos compartidos, `embed_tokens`, `lm_head` y drafter DFly2.1) usa MLX affine de 6 bits con group_size=64; las cuatro tablas Engram usan 6 bits con group_size=32; la torre de vision permanece en BF16. En CUDA SM12.1, TensorFold empaqueta los lineales g64 a `fp8g` nativo por bloque de 64 al cargar, y sirve la mitad de Engram (25,8 GiB por rango) desde RAM unificada. La revision de pesos fijada es `f24b6ebf481e245ab91c39b6c1b727d5e7108b2d`.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento con modo thinking y modo sin thinking (comparado en el Logic Gate off/on).
- Entrada de imagen y texto (pipeline `image-text-to-text`) mediante torre SigLIP2 ViT.
- Decodificacion especulativa con drafter DFly2.1 integrado de 5 capas (`TF_HY4_DRAFT_BITS=6`), con 4/4 salidas EXACT y 2,32 tokens por ronda.
- Contexto largo de 131.072 tokens, con prefill frío evaluado hasta 37,2K tokens.
- Capacidades de codigo y salida estructurada: la model card reporta 98,4 tok/s en codigo y 96,2 tok/s en salida estructurada.
- Razonamiento matematico evaluado en GSM8K (50 preguntas).
- No se documenta soporte explicito de tool calling ni function calling en la informacion disponible.

## Casos de uso

- Servidor personal de razonamiento en Apple Silicon: con un M5 Ultra de 512 GB el modelo cabe en ~65 GiB cableados y ofrece 81,4 tok/s con decodificacion especulativa, viable para asistencia de codigo interactiva.
- Inferencia de contexto largo (analisis de documentos extensos): los 131.072 tokens permiten cargar contratos, informes o repositorios completos con prefill de ~1.368 tok/s en M5 Ultra.
- Despliegue on-premise en 2x DGX Spark: 36,72 GiB de modelo mas 25,8 GiB de Engram residente por rango, con TP=2 sobre RoCE, adecuado para entornos sin acceso a GPU de datacenter.
- Analisis multimodal de imagenes y texto: la torre SigLIP2 en BF16 permite tareas de compresion y respuesta sobre capturas, diagramas o documentos escaneados junto a contexto textual largo.
- Evaluacion de razonamiento y matemeticas en pipelines de investigacion: GSM8K a 26,7 tok/s y Logic Gate 10/10 con thinking activado permiten tratar el modelo como generador verificable en pruebas logicas.
- Generacion de codigo y salida estructurada con latencias altas: los 98,4 tok/s en codigo y 96,2 tok/s en estructura lo hacen util en integraciones de editores o scripts batch donde el throughput manda sobre el coste por token.
- Prototipado de decodificacion especulativa: el drafter DFly2.1 integrado y los scripts de TensorFold sirven para reproducir y auditar tecnicas de aceleracion de inferencia.

## Benchmarks y rendimiento

Los datos disponibles son resultados de cualificacion con el harness del autor (no benchmarks academicos completos; MMLU-57 aparece truncado en la ficha original):

| Metrica | 1x M5 Ultra 512 GB (FITQ2 fq3 + DFly2.1) | 2x DGX Spark 128 GB TP=2 RoCE | BF16 oficial 1x M5 Ultra | BF16 oficial 4x DGX Spark |
|---|---|---|---|---|
| Memoria y contexto | 65,1 GiB wired, carga fría 59,5 s, 131.072 ctx | 36,72 GiB modelo + 25,8 GiB Engram/rango, carga 227,0 s, 131.072 ctx | ~246 GiB wired, 131.072 ctx | TP=4 RoCE, 131.072 ctx |
| Decode / especulativa | 81,4 tok/s (1,59x vs 51,1 sin especulacion); 98,4 codigo; 96,2 estructura; 4/4 EXACT; 2,32 tok/ronda | 28,8 tok/s thinking; 26,7 GSM8K; 26,3 MMLU | 37,5 tok/s (2,68x vs 14,0); 4/4 EXACT | 20,6 MMLU tok/s; 24,2 GSM8K tok/s |
| Prefill frío 4,7K/18,6K/37,2K | 1.276,5 / 1.357,9 / 1.368,4 tok/s | 358,7 / 334,7 / 345,7 tok/s | 968,3 / 1.028,1 / 1.041,2 tok/s | 255,0 / 1.134,7 / 1.305,1 tok/s |
| Logic Gate off / on | 10/10 (98,6 tok/s) / 10/10 (89,2 tok/s, 0 fugas) | 8/10 (28,0 tok/s) / 10/10 (28,8 tok/s, 0 fugas) | 10/10 / 10/10 (0 fugas) | 10/10 / 10/10 (0 fugas) |
| MMLU-57 / GSM8K-50 (off) | 50/57 (87,7%) @ 67,9 tok/s / no disponible | no disponible | no disponible | no disponible |

## Requisitos de hardware

- VRAM/memoria: 65,1 GiB cableados en 1x Apple M5 Ultra 512 GB; 36,72 GiB de pesos mas 25,8 GiB de Engram residente por rango en 2x DGX Spark 128 GB. El baseline BF16 sin perdidas requiere ~246 GiB.
- GPU recomendadas: Apple M5 Ultra de 512 GB (Metal 4 NAX); 2x NVIDIA DGX Spark de 128 GB (CUDA SM12.1) con TP=2 sobre RoCE; el BF16 oficial usa 4x DGX Spark con TP=4.
- GPU de consumo: no cabe en GPU consumer convencional (RTX 4090 de 24 GB u similares); los 111,77 GiB de checkpoint y el minimo ~65 GiB cableados lo excluyen.
- Opciones de despliegue: motor TensorFold (rama `feat/hy41-quant-3bpw-dense6bpw`, commit `edf5219c05`) en Metal y CUDA; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: en M5 Ultra, decode 81,4 tok/s (98,4 en codigo, 96,2 en estructurado), carga fría 59,5 s, prefill hasta 1.368,4 tok/s. En 2x DGX Spark, 28,8 tok/s thinking, carga 227,0 s, prefill 345,7 tok/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hy4.1-flash-FITQ2-3.0bpw-dense6bpw (este) | 220,26B base (cuantizado, alcance no verificado) | 131.072 | 81,4 tok/s M5 Ultra; Logic Gate 10/10 | tencent-hy-1.0 | Hugging Face, 0 descargas, 0 likes |
| tencent/Hy4.1-flash (base) | 220,26B | 131.072 | BF16: 37,5 tok/s M5 Ultra, 20,6–24,2 tok/s 4x DGX Spark | tencent-hy-1.0 | Repositorio oficial |
| Hy4.1-flash-EXL3-3.0bpw-dense6bpw (hermano) | 220,26B base | 131.072 | no disponible | tencent-hy-1.0 | Hugging Face, mismo autor |
| Alternativas de otros proveedores | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Cuantizacion comunitaria no oficial: no ha sido validada por Tencent; la calidad puede degradarse frente al BF16 en tareas no cubiertas por el harness.
- La evaluacion MMLU-57 solo reporta 50/57 (87,7%) en M5 Ultra; no hay datos de MMLU en la configuracion DGX Spark.
- Riesgo de alucinacion inherente a modelos MoE de este tamano; el Logic Gate 8/10 en 2x DGX Spark en modo off muestra degradacion respecto a M5 Ultra.
- En DGX Spark, el modo Engram residente suma 25,8 GiB por rango; sin el, el comportamiento no esta documentado.
- La licencia tencent-hy-1.0 puede imponer restricciones de uso comercial; se debe revisar el archivo LICENSE antes de produccion.
- El repositorio tiene 0 descargas y 0 likes y se creo el 2026-12-29: no existe validacion independiente de la comunidad.
- No se documentan idiomas soportados; el comportamiento multilingue es desconocido.
- Requiere el motor TensorFold en una rama no principal (`feat/hy41-quant-3bpw-dense6bpw`), lo que implica dependencia de codigo experimental y revisiones de pesos fijadas por SHA.

## Enlaces

- Hugging Face: https://huggingface.co/BobClawblaw/Hy4.1-flash-FITQ2-3.0bpw-dense6bpw
- Modelo base: https://huggingface.co/tencent/Hy4.1-flash
- Hermano EXL3: https://huggingface.co/BobClawblaw/Hy4.1-flash-EXL3-3.0bpw-dense6bpw
- Dossier M5 Ultra: https://recipes.c21r.com/target/hy41-flash-fitq2-3bpw-dense6bpw-m5-ultra-512/20261229-141919-logic/
- Dossier 2x DGX Spark: https://recipes.c21r.com/target/hy41-flash-fitq2-3bpw-dense6bpw-2x-dgx-spark-roce/20261229-153001-logic/
- Logic Gate M5 Ultra: https://recipes.c21r.com/logic/hy41-flash-fitq2-3bpw-dense6bpw-m5-ultra-512/
- Logic Gate 2x DGX Spark: https://recipes.c21r.com/logic/hy41-flash-fitq2-3bpw-dense6bpw-2x-dgx-spark-roce/
- Receta GitHub M5 Ultra: https://github.com/cantkow/hy41-flash-fitq2-3bpw-m5-ultra
- Receta GitHub 2x DGX Spark: https://github.com/cantkow/hy41-flash-fitq2-3bpw-2x-dgx-sparks
- Motor TensorFold: https://github.com/cantkow/TensorFold/tree/feat/hy41-quant-3bpw-dense6bpw
- Baseline BF16 M5 Ultra: https://recipes.c21r.com/target/hy41-flash-bf16-m5-ultra-512/
- Baseline BF16 4x DGX Spark: https://recipes.c21r.com/target/hy41-flash-bf16-4x-dgx-spark-roce/
- PR #12519: https://github.com/ashhart/TensorFold/pull/12519
- PR #12520: https://github.com/ashhart/TensorFold/pull/12520
- PR #12521: https://github.com/ashhart/TensorFold/pull/12521
