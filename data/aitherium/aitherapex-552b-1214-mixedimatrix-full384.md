# Aitherium/AitherApex-552B-1214-MixedImatrix-Full384

## Resumen
AitherApex-552B-1214-MixedImatrix-Full384 es una cuantizacion mixta en formato GGUF del modelo base DeepSeek-V4.1-Flash-1214, publicada por Aitherium el 15 de diciembre de 2026. El modelo base es un MoE (Mixture of Experts) de DeepSeek con 552B parametros de nomenclatura y 384/384 expertos enrutados por capa sin poda (100% unpruned). Su objetivo es reducir el peso en disco hasta 249,56 GB (232,417 GiB) manteniendo la fidelidad de distribucion de salida lo mas cerca posible del BF16 original.

La relevancia de esta cuantizacion radica en su esquema mixto de precision: combina 35.383 expertos en PTQ1_0 (1,125 bpw), 9.219 en PTQ2_0 (2,125 bpw) y 1.478 en MXFP4 sin perdida (4,25 bpw), seleccionados mediante MCKP con pesos de imatrix, junto a tablas Engram en IQ4_NL (110,601 GB) que sustituyen a las Q8_0. El resultado reportado es un KLD medio de 0,2748 ± 0,0085 frente al BF16, Top-1 del 80,25% y PPL de 6,4583, sin NaNs. La propia model card advierte de que esta build (v2) ha sido superada por una v3.1 con KLD de 0,0884 en el mismo espacio en disco.

La cuantizacion esta disenada para el servidor nativo en Rust awzeal-d y el motor CUDA/NVMe de Aitherium. La inferencia se beneficia de streaming de tablas Engram via pread/mmap, cero VRAM para esas tablas, y requiere del orden de 64 GB de RAM segun las etiquetas del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) de DeepSeek V4.1, transformador; 384/384 expertos enrutados por capa sin podar |
| Parametros totales | 552B (nombre del modelo y nomenclatura AitherApex); recuento exacto no disponible en la informacion proporcionada |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | PTQ1_0 (35.383 expertos, 1,125 bpw), PTQ2_0 (9.219 expertos, 2,125 bpw), MXFP4 sin perdida (1.478 expertos, 4,25 bpw), IQ4_NL para tablas Engram, mezcla MXFP4/IQ4_NL segun etiquetas |
| Idiomas soportados | en, zh |
| Licencia | orrl-1.0 (etiqueta "other" con license_name orrl-1.0) |
| Formato de pesos | GGUF (sharding: Stage0 part-00..08, Stage1 part-00..02, Engram part-00..08) |

## Arquitectura y entrenamiento
El modelo es una cuantizacion de DeepSeek-V4.1-Flash-1214 (MIT) en formato GGUF, y no un modelo entrenado desde cero. El backbone se organiza en dos artefactos principales (Stage0 con token_embd y capas 0 a 29, Stage1 con capas 30 a 39 y output) mas un artefacto separado de tablas Engram IQ4_NL. La cuantizacion usa un contenedor propietario TYPE_LB2_BIN v3 con indicador LB2_FLAG_MIXED_FMT para mezclar precisiones por experto dentro del mismo archivo. La asignacion de bits a cada experto se decide con un problema MCKP (multiple-choice knapsack) guiado por pesos de imatrix, de modo que expertos mas sensibles conservan mas precision (PTQ2_0 y MXFP4) y los demas caen a PTQ1_0.

Una innovacion tecnica documentada por el autor es el desempate determinista "zero-balanced" {-1, +1} para los ceros exactos nativos de MXFP4; la build v1 tenia un sesgo simetrico que provocaba un DC bias de rango 1 de 60x y un KLD de 3,26. La v2 lo corrige con hashing determinista y ponderacion sqrt-damped de imatrix, lo que reduce el KLD a 0,2748 (40,3% menos que PTQ1_0 pura, que daba 0,4603). Las tablas Engram se cuantizan a IQ4_NL con un impacto de +0,00018 KLD frente a Q8_0, dentro del error estandar de ±0,0085, lo que permite ahorrar 98,30 GB. Las tablas Engram se leen por pread/mmap sin ocupar VRAM, lo que permite ejecutar el modelo con ~64 GB de RAM y soporte de io-uring en el servidor awzeal-d.

## Capacidades
- Generacion de texto autoregresiva en formato GGUF, compatible con `llama.cpp` y con el servidor nativo `awzeal-d` de Aitherium.
- Soporte bilingue en ingles (en) y chino (zh), segun la metadata del repositorio.
- Razonamiento de tipo MoE con 384 expertos por capa, sin podar, lo que conserva la ruta de enrutamiento completa del modelo base.
- Capacidad de ejecucion hibrida con stream de tablas Engram desde disco o RAM (`pread`/mmap), util para entornos con VRAM limitada.
- Compatible con cuantizacion por bloques mixtos; el cargador debe reconocer el flag `LB2_FLAG_MIXED_FMT` y el formato de shards especifico.
- Soporte de `tool calling`, agentes o modo "thinking" no documentado explicitamente en la informacion proporcionada; no disponible.

## Casos de uso
- Servido privado de un MoE de 552B en una sola GPU de 80 GB con offload a CPU/NVMe: el reparto de precisiones y el stream de tablas Engram permiten ejecutar el modelo en un H100 80GB con ~64 GB de RAM de sistema, segun la documentacion del autor.
- Evaluacion de cuantizaciones extremas: util como referencia para estudiar el impacto de PTQ1_0/PTQ2_0/MXFP4 en la distribucion de salida (KLD, Top-1, PPL) frente al BF16 maestro.
- Investigacion en eficiencia de memoria: el esquema MCKP con imatrix y la tecnica zero-balanced en MXFP4 son reproducibles para otros MoE (Qwen, DeepSeek).
- Generacion de codigo y texto en entornos angloparlantes o sinofonos: los dos idiomas declarados (en, zh) cubren casos de documentacion tecnica y atencion bilingue.
- Prototipos de agentes multi-paso con integracion en el servidor `awzeal-d` (Rust) y su motor CUDA/NVMe, si se alimenta con el formato GGUF correcto.
- Inferencia en equipos de escritorio con 64 GB de RAM y GPU consumer (por ejemplo RTX 4090 de 24 GB) siempre que el offload a RAM/NVMe sea suficiente, aunque el rendimiento real no esta documentado.
- Benchmark interno de fidelidad: reutilizar el pipeline de evaluacion del autor (`eval_corpus.txt`, 2.040 tokens, 8x512, temperatura 0) para medir KLD contra BF16 en nuevas builds.

## Benchmarks y rendimiento

Evaluacion publicada por el autor sobre `eval_corpus.txt` (2.040 tokens puntuados en 8 fragmentos de 512 tokens, temperatura 0, softmax sobre el vocabulario completo de 129.280, H100 80GB SXM5) frente a BF16 sin perdida (PPL = 5,507210):

| Modelo / cuantizacion | Tamano en disco | KLD (media ± EE) | PPL (delta vs BF16) | Top-1 | Top-5 | NaNs |
|---|---:|---:|---:|---:|---:|---:|
| BF16 sin perdida (DeepSeek-V4.1-Flash-1214) | ~1.100 GB | 0,0000 | 5,5072 (+0,000) | 100,00% | 100,00% | 0 |
| Unsloth UD-IQ1_M (referencia externa) | 250,4 GB | 0,1093 | 5,76 (+0,25) | 87,45% | — | 0 |
| Unsloth UD-IQ1_S (referencia externa) | ~217 GB | 0,1437 | 5,97 (+0,46) | 84,46% | — | 0 |
| Este repo, MixedImatrix-Full384 + IQ4_NL Engram (v2) | 249,56 GB | 0,2748 ± 0,0085 | 6,4583 (+0,951) | 80,25% | 95,98% | 0 |
| Este repo + Q8_0 Engram (ablacion) | 347,86 GB | 0,2747 ± 0,0084 | 6,4530 (+0,946) | 79,85% | 96,23% | 0 |
| PTQ1_0-Full384 puro + Q8_0 Engram | 337,27 GB | 0,4603 | 7,757 (+2,250) | 70,64% | — | 0 |

El autor tambien reporta que la build v3.1 (MixedV3-Hadamard) alcanza 0,0884 KLD y 88,28% Top-1 en 249,43 GB, con la que se compara la v2 de este repositorio (-67,8% de KLD frente a la v2).

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma directa; el autor indica que las tablas Engram no consumen VRAM (se sirven por pread/mmap), y que el modelo esta pensado para ~64 GB de RAM de sistema.
- GPU recomendada: NVIDIA H100 80GB SXM5 para la carga de los shards Stage0/Stage1; el usuario referencia un 1x H100 80GB.
- En GPU consumer: el modelo completo no cabe en una RTX 4090 (24 GB); seria necesario offload a RAM y NVMe. No se documenta latencia ni throughput en ese escenario.
- Opciones de despliegue: servidor nativo en Rust `awzeal-d` (repositorio aitherium/awzeal-core); por el formato GGUF y el flag de mezcla `LB2_FLAG_MIXED_FMT`, no es compatible con `llama.cpp`/`Ollama` estandar sin soporte al contenedor propietario.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Formato | Tamano en disco | KLD vs BF16 | Top-1 | Licencia |
|---|---|---:|---:|---:|---|
| AitherApex-552B-1214-MixedImatrix-Full384 (este repo, v2) | GGUF propietario (LB2_BIN) | 249,56 GB | 0,2748 | 80,25% | orrl-1.0 |
| AitherApex-552B-1214-PTQ1_0-Full384 | GGUF propietario | 337,27 GB | 0,4603 | 70,64% | orrl-1.0 |
| AitherApex-552B-1214-MixedV3-Hadamard (v3.1) | GGUF propietario | 249,43 GB | 0,0884 | 88,28% | orrl-1.0 |
| Unsloth UD-IQ1_M (referencia externa) | GGUF (IQ1_M) | 250,4 GB | 0,1093 | 87,45% | no disponible |
| Unsloth UD-IQ1_S (referencia externa) | GGUF (IQ1_S) | ~217 GB | 0,1437 | 84,46% | no disponible |

Nota: KLD y Top-1 de los modelos Unsloth provienen de la misma evaluacion citada en la model card (mide contra el mismo BF16 maestro), por lo que son comparables de forma directa.

## Limitaciones y advertencias
- Esta build v2 esta marcada como "superseded": el propio autor recomienda migrar a MixedV3-Hadamard (0,0884 KLD) en el mismo espacio en disco.
- KLD de 0,2748 y Top-1 de 80,25% estan lejos del BF16 y son peores que Unsloth UD-IQ1_M (0,1093 KLD, 87,45% Top-1) en el mismo rango de tamano.
- La cuantizacion es propietaria (`TYPE_LB2_BIN` v3, flag `LB2_FLAG_MIXED_FMT`); es probable que solo sea cargable en la implementacion avzeal-d de Aitherium y no en llama.cpp/Ollama/TGI estandar.
- Se requiere entorno con ~64 GB de RAM y, segun la documentacion, soporte de io-uring; sin ese stack el rendimiento puede degradarse.
- La licencia orrl-1.0 es "other"; no se detallan en la informacion disponible las condiciones de uso comercial. Hay que revisar el archivo LICENSE antes de uso productivo.
- Solo dos idiomas declarados (en, zh); el espanol y otros idiomas no tienen soporte garantizado.
- El modelo puede alucinar como cualquier LLM de su escala; el autor no documenta tasas de alucinacion.
- La correccion zero-balanced en MXFP4 sugiere riesgo de sesgos simetricos en cuantizaciones extremas; no se han publicado analisis de sesgo mas alla del DC bias de la v1.
- Existe un aviso de re-descarga: los usuarios que bajaran Stage0/Stage1 antes del 2026-12-16 01:30Z deben verificar contra `SHA256SUMS.txt`.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Aitherium/AitherApex-552B-1214-MixedImatrix-Full384
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Build recomendada v3.1: https://huggingface.co/Aitherium/AitherApex-552B-1214-MixedV3-Hadamard
- Servidor y motor Aitherium (awzeal-core): https://github.com/Aitherium/awzeal-core
