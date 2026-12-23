# ilmmatias/Qwen4-35B-A3B-ZNQ-GGUF

## Resumen

Qwen4-35B-A3B-ZNQ-GGUF es un repositorio de cuantizaciones dinámicas ZNQ en formato GGUF del modelo Qwen4-35B-A3B, publicado por el usuario ilmmatias. No se trata de un modelo base nuevo, sino de una coleccion de pesos cuantizados de alta fidelidad preparados para su uso con llama.cpp, acompanados de una matriz de importancia (imatrix) de rango 32 y logits de referencia en BF16 para evaluar la degradacion introducida por la cuantizacion.

El modelo subyacente, Qwen4-35B-A3B, es un transformer hibrido de 40 capas que combina Gated Delta Net con atencion completa y una arquitectura MoE con 256 expertos enrutados. Segun los metadatos del Hub, los pesos completos suman 20.480.458.752 parametros (unos 20,5 mil millones), y la model card indica que el 91,9% de los parametros principales residen en las 40 capas x 256 expertos enrutados.

La relevancia de este repositorio reside en la metodologia de cuantizacion: recetas asimetricas por capa con proteccion de tensores sensibles (enrutamiento, control y proyecciones PLE), un shard separado de Per-Layer Embeddings que permite mantenerlos fuera de RAM/VRAM, y una evaluacion cuantitativa completa mediante perplejidad y divergencia KL frente a la referencia BF16. El repositorio ocupa 503,6 GB e incluye nueve niveles de cuantizacion desde ZNQ7_L hasta ZNQ2_L.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido: Gated Delta Net + atencion completa, MoE con 256 expertos enrutados, 40 capas |
| Parametros totales | 20.480.458.752 (segun metadatos del Hub) |
| Parametros activos | 3B (indicado en el nombre del modelo, A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | ZNQ7_L, ZNQ6_L, ZNQ5_L, ZNQ5_M, ZNQ4_L, ZNQ4_M, ZNQ3_L, ZNQ3_M, ZNQ2_L; shard PLE en ZNQ7_S; tensores sensibles en F32/BF16 |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (llama.cpp), con shard PLE separado, imatrix GGUF y archivo .kld de logits de referencia |

## Arquitectura y entrenamiento

La arquitectura del modelo base combina capas de Gated Delta Net (un mecanismo de atencion lineal con estado recurrente) con capas de atencion completa, dentro de un diseno MoE de 256 expertos enrutados por capa. Segun la model card, el 91,9% de los parametros principales se concentra en los expertos enrutados (`ffn_gate_up_exps` y `ffn_down_exps`) de las 40 capas. El modelo incluye Per-Layer Embeddings (PLE), que en este repositorio se separan en un shard propio.

No se dispone de informacion sobre el entrenamiento del modelo base: no se indican numero de tokens, composicion del dataset ni si hubo RLHF o DPO. La informacion disponible se centra en el proceso de cuantizacion: se uso una imatrix de covarianza de rango 32 calculada sobre 662 fragmentos de 8.192 tokens del corpus `imatrix-5M-chatml.txt`, con cuantizacion Woodbury Block-32 GPTQ, dos pasadas de Block-32 CD y tres pasadas de CD elemento a elemento. Se detectaron picos de activacion extremos en `blk.36-39` `ffn_down_exps` (hasta 126.000x de ratio en la imatrix), lo que motivo el escalonado asimetrico por capa. Los tensores `ffn_gate_inp`, `ssm_conv1d`, `indexer.*`, `hc_*`, `output_hc_*` y `ple_*` se mantienen en F32, y `ssm_beta_alpha` en BF16.

## Capacidades

- Generacion de texto y razonamiento: capacidades inferidas del modelo base Qwen4-35B-A3B, no documentadas en la informacion disponible.
- Codigo y matematicas: no disponible en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.
- Compatibilidad de despliegue: los pesos GGUF estan pensados para llama.cpp; las cuantizaciones ZNQ requieren un build de llama.cpp con soporte ZNQ (fork del autor).
- Carga del shard PLE: se carga con `--shard Qwen4-35B-A3B-ple-ZNQ7_S.gguf`, permitiendo mantener los Per-Layer Embeddings fuera de RAM/VRAM.

## Casos de uso

- Inferencia local con llama.cpp en equipos con VRAM limitada: los niveles ZNQ4_M (20,79 GB) y ZNQ3_M (16,62 GB) permiten ejecutar un modelo MoE de 20,5B parametros en GPUs de consumo de 24 GB o 16 GB, con degradacion de perplejidad del +0,186% y +0,354% respectivamente.
- Despliegue en servidores con GPUs de 40-48 GB: el nivel ZNQ5_L (26,93 GB) ofrece el mejor equilibrio documentado (96,12% de coincidencia top-1, KLD 0,01339) y deja margen para cache KV con `-ctk f16 -ctv f16`.
- Evaluacion de calidad de cuantizaciones: el archivo `Qwen4-35B-A3B-BF16.kld` (136,4 GB) y el comando `llama-perplexity --kl-divergence` permiten reproducir las metricas de PPL y KLD de cada nivel frente a la referencia BF16.
- Ajuste fino de recetas de cuantizacion: la imatrix de rango 32 y las recetas por capa documentadas sirven como base para generar nuevas cuantizaciones o adaptar la metodologia a otros modelos MoE.
- Servicio de chat con contexto largo: el modelo base es de tipo chat (los corpus de evaluacion usan formato chatml), adecuado para conversaciones multi-turno, aunque la longitud de contexto no esta documentada en la informacion disponible.
- Integracion en pipelines de desarrollo con endpoints compatibles: el tag `endpoints_compatible` sugiere compatibilidad con APIs de tipo OpenAI mediante servidores que carguen GGUF, aunque no se detalla en la informacion disponible.

## Benchmarks y rendimiento

Los unicos benchmarks publicados son de calidad de cuantizacion sobre el corpus `eval-500K-chatml.txt`, medidos con `llama-perplexity --kl-divergence` frente a BF16 + ple-BF16 (PPL base 3,580351 ± 0,015740). Todos los niveles se evaluaron con el shard `ple-ZNQ7_S`.

| Cuantizacion | Tamano (GiB / GB) | PPL media | Delta PPL (%) | KLD media | Coincidencia top-1 |
|---|---:|---:|---:|---:|---:|
| BF16 + ple-BF16 (referencia) | 65,32 / 70,13 (+38,15 GiB PLE) | 3,5804 | 0,000% | 0,00000 | 100,00% |
| ZNQ7_L | 32,73 / 35,14 | 3,5834 | +0,085% | 0,01034 | 96,65% |
| ZNQ6_L | 28,48 / 30,58 | 3,5849 | +0,126% | 0,01113 | 96,50% |
| ZNQ5_L | 25,08 / 26,93 | 3,5860 | +0,157% | 0,01339 | 96,12% |
| ZNQ5_M | 23,20 / 24,91 | 3,5852 | +0,135% | 0,01597 | 95,76% |
| ZNQ4_L | 20,96 / 22,50 | 3,5879 | +0,212% | 0,02040 | 95,23% |
| ZNQ4_M | 19,36 / 20,79 | 3,5870 | +0,186% | 0,02680 | 94,53% |
| ZNQ3_L | 17,17 / 18,44 | 3,5899 | +0,268% | 0,03994 | 93,36% |
| ZNQ3_M | 15,48 / 16,62 | 3,5930 | +0,354% | 0,06276 | 91,67% |
| ZNQ2_L | 13,92 / 14,95 | 3,6185 | +1,066% | 0,09286 | 89,82% |

El shard `ple-ZNQ7_S` aporta solo +0,00021 de KLD frente a `ple-BF16` en una prueba aislada de 16 fragmentos. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 14,95 GB (ZNQ2_L) y 35,14 GB (ZNQ7_L) de pesos, mas el shard PLE de 17,92 GB si no se mantiene en mmap/offload, mas cache KV (la configuracion de ejemplo usa `-ctk f16 -ctv f16 -c 2048`).
- GPUs recomendadas: no especificadas en la informacion disponible. Por tamano de pesos, ZNQ2_L/ZNQ3_M caben en GPUs de 16-24 GB; ZNQ4_M/ZNQ5_L encajan en GPUs de 24-32 GB; ZNQ7_L requiere 40-48 GB o mas.
- GPU de consumo: si, con los niveles ZNQ2_L a ZNQ4_M en tarjetas de 16-24 GB (por ejemplo, RTX 4090 de 24 GB con ZNQ4_M o ZNQ5_L), siempre que el shard PLE se mantenga fuera de VRAM.
- Opciones de despliegue: llama.cpp con soporte ZNQ (fork del autor, https://github.com/ilmmatias/llama.cpp); el shard PLE se carga con `--shard`. Otras herramientas (vLLM, Ollama, TGI) no estan documentadas en la informacion disponible.
- Latencia y throughput: no disponible. La evaluacion de referencia usa `-fa on -ctk f16 -ctv f16 -c 2048 -b 8192 -ub 1024 -ngl 99`.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. La unica comparacion disponible es interna al repositorio: los distintos niveles ZNQ frente a la referencia BF16 del mismo modelo (ver la tabla de benchmarks). Para el modelo base Qwen4-35B-A3B no se aportan parametros de contexto, licencia ni rendimiento en tareas que permitan una comparativa con alternativas.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; debe consultarse la licencia del modelo base Qwen4-35B-A3B antes de usarlo en produccion.
- Los pesos ZNQ requieren un build especifico de llama.cpp (fork de ilmmatias); no funcionan con builds estandar de llama.cpp ni con otras herramientas sin conversion.
- El shard PLE debe cargarse explicitamente con `--shard`; omitirlo o cargarlo incorrectamente degrada o impide la inferencia.
- La cuantizacion introduce degradacion medible: incluso ZNQ3_M pierde un 8,33% de coincidencia top-1 y ZNQ2_L un 10,18%, con un aumento de PPL del +1,066%. Para tareas sensibles conviene usar ZNQ5_L o superior.
- Las metricas publicadas se limitan a perplejidad y KLD sobre un corpus de evaluacion concreto (`eval-500K-chatml.txt`); no hay evaluacion en tareas (razonamiento, codigo, matematicas) ni datos sobre alucinacion o sesgos.
- No hay informacion sobre longitud de contexto, idiomas soportados ni capacidades de tool calling; no deben asumirse.
- El repositorio ocupa 503,6 GB por la inclusion de todos los niveles, la imatrix y los logits de referencia; descargar solo el nivel necesario.
- Las cuantizaciones de 2 y 3 bits pueden presentar artefactos en capas con picos de activacion extremos (blk.36-39), aunque las recetas protegen esas capas con mayor precision.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ilmmatias/Qwen4-35B-A3B-ZNQ-GGUF
- Fork de llama.cpp con soporte ZNQ: https://github.com/ilmmatias/llama.cpp
