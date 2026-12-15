# BobClawblaw/DeepSeek-V4.1-Flash-1214-EXL3-3.0bpw-dense6bpw-mcg

## Resumen

DeepSeek-V4.1-Flash-1214-EXL3-3.0bpw-dense6bpw-mcg es una cuantizacion EXL3 de terceros del modelo DeepSeek-V4.1-Flash-1214, publicada por el usuario BobClawblaw. El modelo base lo desarrolla DeepSeek y el trabajo de cuantizacion lo realiza la comunidad con el objetivo de ejecutar un modelo de arquitectura MoE disperso de gran tamano en Apple Silicon de 512 GB (M3 Ultra / M5 Ultra) manteniendo una ventana de contexto de 1M tokens (1.048.576).

La cuantizacion emplea un esquema mixto: los expertos MoE enrutados se comprimen a 3,0 bpw con codebook `mcg` (`halves=6`), las proyecciones densas a 6,0 bpw (`halves=12`) y la LM head a 8,0 bpw (`mul1_16`), mientras que embeddings, normas, routers, torre de vision y los modulos DSpark `mtp.0..2` se mantienen en su precision nativa. El resultado es un repo de 222,2 GB con pesos en safetensors, licencia MIT y soporte especifico para kernels Metal 4 NAX bajo TensorFold `dsv41_metal`.

Su relevancia actual radica en que demuestra que un modelo del nivel de DeepSeek-V4.1-Flash puede ejecutarse en hardware de consumo profesional (Mac Studio con 512 GB unificados) con perdida de perplejidad muy contenida (+0,815% global, -0,091% en codigo) y con decodificacion especulativa activa que duplica el throughput.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE disperso con expertos enrutados (384 expertos, top-6), proyecciones densas, torre de vision y modulos DSpark `mtp.0..2` |
| Parametros totales | No disponible (el recuento del repo no esta verificado; no se infiere tamano a partir de el) |
| Parametros activos | No disponible (top-6 de 384 expertos segun la model card) |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantizacion | EXL3 mixto: 3,0 bpw en expertos MoE (`mcg_6`), 6,0 bpw en densas (`mcg_12`), 8,0 bpw en LM head (`mul1_16`); embeddings, normas, routers, vision y DSpark en precision nativa |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (repo de 222,2 GB) |

## Arquitectura y entrenamiento

El modelo base DeepSeek-V4.1-Flash-1214 emplea una arquitectura MoE con 384 expertos enrutados y seleccion top-6, proyecciones densas (atencion, expertos compartidos, `engram.wkv`), una torre de vision y modulos DSpark `mtp.0..2`. El upstream se distribuye en precision nativa FP8 para las densas (escalas UE8M0 32x32) y FP4 para los expertos enrutados, con embeddings, normas, router gates y torre de vision en BF16, sumando 475,3 GiB. Incluye tablas externas Engram (`L1`, `L14`) en los shards `model-00047/00048` (~188 GiB) que se mantienen sin modificar y se cargan desde SSD.

La cuantizacion de BobClawblaw aplica EXL3 con calibracion mediante Hessianas en cascada sobre 256 muestras mixtas de prosa, codigo, matematicas y razonamiento. El codebook `mcg` permite kernels Metal 4 NAX (`mcg_6`) con cero sobrecoste ALU en los expertos enrutados. La residencia en memoria Metal para 8x1M de KV completo mas DSpark queda en 199,0 GiB de pesos + 5,4 GiB NAX + 27,1 GiB KV + 8,1 GiB DSpark. Se soporta decodificacion especulativa DSpark con copias, que segun la model card alcanza 2,03x de aceleracion (101,5 frente a 49,9 tok/s, 2,88 tok/ronda, 61% de aceptacion).

## Capacidades

- Generacion de texto y razonamiento en modo thinking on/off (etiquetas think).
- Generacion de codigo, con evaluacion especifica en el split Code y en tareas ASM.
- Matematicas: GSM8K-50 con 98,0% de acierto en thinking off.
- Vision integrada: torre de vision nativa con 6/6 PASS en la evaluacion del autor.
- Tool calling y function calling (modulo `tools` PASS en la evaluacion).
- Razonamiento agente multi-paso: modulo Agentic Hermes de 12K a 22K con PASS, 88,8% de acierto de cache caliente.
- Contexto largo de hasta 1M tokens con KV cache completo en Metal.
- Decodificacion especulativa DSpark integrada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente de codigo en local sobre Mac Studio: el modelo mantiene 96,08% de Top-1 en el split Code frente al nativo y 128,2 tok/s en generacion de codigo a c=1, lo que permite usarlo como copiloto en un flujo de desarrollo sin salida a la nube.
- Analisis de repositorios completos: con 1M de contexto y 51,5K de prefill en frio a 2.633 tok/s, es viable cargar arboles de codigo extensos o documentacion tecnica completa en una sola pasada.
- Atencion al cliente automatizada multi-turno: la ventana de 1M tokens permite mantener historiales largos y contexto de producto sin truncar, con tool calling para consultar sistemas internos.
- Agentes autonomos con memoria extendida: el modulo Agentic Hermes PASS y la cache caliente del 88,8% lo hacen adecuado para tareas de varios pasos que releen contexto frecuentemente.
- Procesamiento de documentos con vision: la torre de vision nativa permite extraer informacion de capturas, diagramas o paginas escaneadas integrandola en el mismo pipeline de texto.
- Razonamiento matematico y tecnico: GSM8K-50 al 98,0% y MMLU-57 al 87,7% en thinking off lo hacen apto para asistencia en calculo y resolucion de problemas tecnicos.
- Servicio de inferencia por lotes en Mac Studio: a c=8 en codigo alcanza 282,5 tok/s agregados con 35,3 tok/s por stream y 477 ms de TTFT maximo, suficiente para equipos pequenos.

## Benchmarks y rendimiento

Evaluacion de logits en FP64 sobre 65.472 tokens y vocabulario completo de 129.280 tokens, comparando la cuantizacion `3.0 bpw mcg` con el nativo `1214` FP8+FP4:

| Split | PPL nativo | PPL 3.0 bpw | Delta PPL | KL FP64 | Top-1 | Top-5 |
|---|---:|---:|---:|---:|---:|---:|
| Overall | 7,204 | 7,262 | +0,815% | 0,0462 | 92,23% | 99,63% |
| Code | 2,228 | 2,226 | -0,091% | 0,0347 | 96,08% | 99,74% |
| Wiki | 7,148 | 7,190 | +0,584% | 0,0526 | 91,10% | 99,62% |
| C4 | 13,507 | 13,662 | +1,144% | 0,0501 | 90,90% | 99,51% |
| Technical | 12,515 | 12,719 | +1,629% | 0,0477 | 90,85% | 99,63% |

Evaluacion funcional en Apple M5 Ultra 512 GB con contexto 1M y DSpark activo:

| Prueba | Resultado |
|---|---|
| 10-Question Logic Gate (thinking off) | 10/10 PASS, 58,1 tok/s |
| 10-Question Logic Gate (thinking on) | 10/10 PASS, 50,9 tok/s |
| GSM8K-50 (thinking off) | 49/50 (98,0%), 49,9 tok/s |
| MMLU-57 estratificado (thinking off) | 50/57 (87,7%) |
| Vision integrada | 6/6 PASS (100%), 32,9 tok/s |
| Agentic Hermes (12K a 22K) | PASS, 4/4 modulos, 88,8% cache caliente |
| ASM | 4/4 PASS, 109,4 tok/s |
| Chain | 4/4 PASS, 120,4 tok/s |
| Sampling | 9/9 PASS |
| Tools | 1/1 PASS |
| TTFT hello | 52 ms frio / 6 ms caliente |
| Decodificacion especulativa | 101,5 vs 49,9 tok/s (2,03x) |

Throughput con `bench_dsv41.py` (`--parallel 8`): 71,3 tok/s en prosa narrativa, 83,65 tok/s en ensayo tecnico, 128,2 tok/s en codigo, 157,3 tok/s en JSON, 125,7 tok/s en codigo con thinking; a c=4 en codigo 240,3 tok/s y a c=8 282,5 tok/s. Prefill en frio: 2.121 tok/s (4K), 2.503 tok/s (8K), 2.731 tok/s (16K), 2.812 tok/s (32K) y 2.633 tok/s a 51,5K.

## Requisitos de hardware

- VRAM/unified memory: 199,0 GiB de pesos + 5,4 GiB NAX + 27,1 GiB de KV para 8x1M + 8,1 GiB DSpark; el objetivo declarado es Apple Silicon de 512 GB (M3 Ultra / M5 Ultra). Existe una variante de 2,5 bpw orientada a Macs de 256 GB.
- GPU recomendadas: Apple M3 Ultra o M5 Ultra con 512 GB de memoria unificada y soporte Metal 4 NAX. No se documenta ejecucion en GPUs NVIDIA o AMD.
- GPU de consumo: no cabe en GPUs consumer convencionales (RTX 4090, etc.) por el volumen de pesos y el requisito de memoria unificada.
- Despliegue: TensorFold `dsv41-metal-serve` con `TF_EXPERIMENTAL=deepseek` y las variables `TF_DSV41_ENGRAM_DIR` y `TF_DSV41_ASSETS` apuntando a las tablas Engram empaquetadas. Requiere TensorFold PR #7717 para soporte `NAX v6`.
- Almacenamiento: las tablas Engram externas (~188 GiB) se cargan desde SSD y no consumen RAM cableada.
- Latencia y throughput: TTFT de 52 ms en frio y 6 ms en caliente; 71,3 a 157,3 tok/s segun tarea a c=1; 282,5 tok/s agregados a c=8 en codigo; prefill de hasta 2.812 tok/s a 32K.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relativo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-EXL3-3.0bpw-dense6bpw-mcg | No disponible | 1M | +0,815% PPL global, 96,08% Top-1 en codigo frente al nativo | MIT | Hugging Face (0 descargas, 0 likes) |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (nativo FP8+FP4) | No disponible | 1M | Referencia gold; 475,3 GiB | No disponible en la informacion | Hugging Face |
| DeepSeek-V4.1-Flash-1214-EXL3-2.5bpw-dense6bpw-mcg | No disponible | 1M | No disponible | MIT | Hugging Face (orientado a 256 GB) |

No se dispone de datos de rendimiento de la variante 2,5 bpw ni de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El recuento de parametros del repo no esta verificado; no se debe inferir tamano ni VRAM a partir de el.
- La cuantizacion introduce perdida medida: +0,815% de PPL global y hasta +1,629% en el split Technical.
- Requiere las tablas Engram actualizadas de `1214` (`model-00047/00048`), distintas de las de `1017`; un empaquetado incorrecto impide la carga.
- Depende de TensorFold y de kernels Metal 4 NAX especificos de Apple Silicon; no hay soporte documentado en otras plataformas.
- El repo tiene 0 descargas y 0 likes, por lo que no existe validacion independiente de la comunidad.
- Los resultados de benchmarks proceden del propio autor y no de una evaluacion externa.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible.
- Idiomas soportados: no disponibles; no se garantiza cobertura multilingue.
- Licencia MIT: permite uso comercial, pero la licencia del modelo base no se detalla en la informacion proporcionada y conviene verificarla antes de produccion.
- El despliegue en produccion exige 512 GB de memoria unificada y ~188 GiB adicionales de SSD para las tablas Engram.

## Enlaces

- Hugging Face: https://huggingface.co/BobClawblaw/DeepSeek-V4.1-Flash-1214-EXL3-3.0bpw-dense6bpw-mcg
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Variante 2,5 bpw: https://huggingface.co/BobClawblaw/DeepSeek-V4.1-Flash-1214-EXL3-2.5bpw-dense6bpw-mcg
- Live Telemetry Dossier: https://recipes.c21r.com/target/dsv41-1214-exl3-3bpw-mcg-m5-ultra/20261214-225417-quick/
- 10-Question Logic Gate: https://recipes.c21r.com/logic/dsv41-1214-exl3-3bpw-mcg-m5-ultra/
- Recipe Repo: https://github.com/BobClawblaw/deepseek-v41-flash-1214-exl3-m5-ultra
- TensorFold PR #7717: https://github.com/ashhart/TensorFold/pull/7717
