# chwar102145/Qwen4-35B-A3B-W4A16-G128-AutoRound

## Resumen

Qwen4-35B-A3B-W4A16-G128-AutoRound es una cuantización selectiva de 4 bits (INT4 simétrico, W4A16, group size 128) del modelo multimodal nativo Qwen/Qwen4-35B-A3B, desarrollada por el usuario chwar102145 mediante Intel AutoRound con formato de empaquetado `auto_round:auto_gptq`. El modelo base es un Mixture-of-Experts (MoE) multimodal de Qwen con licencia Apache 2.0, backbone de lenguaje de 35B parámetros (unos 3B activos por token), una tabla de embeddings N-gram (PLE) de 20,48B parámetros, un cabezal de predicción multi-token (MTP) de una capa y una torre de visión de 0,45B, sumando 56,82B parámetros lógicos almacenados y una ventana de contexto nativa de 1.048.576 tokens (1M).

La relevancia de esta ficha radica en que demuestra que un modelo de ese tamaño puede servirse en GPUs de consumo: gracias al diseño de PLE como tabla de consulta pura, los motores de inferencia con offloading (vLLM, SGLang) mantienen la tabla N-gram en RAM del host o en NVMe a coste de 0 GiB de VRAM, dejando solo 23,28 GiB de pesos residentes en GPU. Esto permite ejecutar el modelo completo con visión y contexto extendido en una única GPU de 32 GiB, o repartirlo en configuraciones TP=2 / TP=4.

El checkpoint está verificado contra el modelo base BF16 sin cuantizar en la misma pila de servicio, es compatible con vLLM (CUDA e Intel XPU), SGLang y Transformers, y conserva la tabla PLE en BF16 íntegro (100% sin pérdida) a cambio de un mayor tamaño en disco (61,43 GiB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal híbrida: 40 capas con stack de atención 3:1 (Gated DeltaNet + Qwen Sparse Attention), MoE ultra-disperso, Gated Residual de 4 ramas, PLE N-gram, MTP y torre ViT |
| Parametros totales | 56,82B lógicos (35B backbone + 20,48B PLE + 0,86B MTP + 0,45B visión); el badge de safetensors reporta 28.062.029.715 elementos almacenados por el empaquetado int32 |
| Parametros activos | ~3B por token (8 expertos enrutados + 1 compartido de 256 totales) |
| Longitud de contexto | 1.048.576 tokens (1M) nativos |
| Tipos de cuantizacion | W4A16 INT4 simétrico, group size 128, formato AutoRound/GPTQ; PLE en BF16; MTP y visión en BF16 |
| Idiomas soportados | Multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (AutoRound empaquetado como GPTQ int32), compatible con transformers, vLLM y SGLang |

## Arquitectura y entrenamiento

El modelo base emplea una pila híbrida de 40 capas con proporción 3:1: diez bloques compuestos por tres capas de Gated DeltaNet seguidas de una capa de Qwen Sparse Attention (QSA). Gated DeltaNet (32 cabezas V, 16 QK, head_dim 128) mantiene un estado recurrente constante, mientras que QSA (16 cabezas Q, 2 KV, head_dim 256, indexador MQA de bloque con 4 cabezas Q y 1 K compartida, presupuesto de 512 bloques / 2048 tokens) preserva la recuperación exacta de largo alcance. El MoE tiene 256 expertos enrutados con 8 activos más 1 compartido por token (hidden_size 2048, moe_intermediate_size 512), y el residual usa conexiones hiper-multi-rama de 4 vías con rango de cuello de botella 256.

La tabla PLE de 20,48B parámetros (10 millones de bigramas/trigramas en la capa 2, almacenada como 128 tensores) actúa como lookup puro y es la clave del despliegue eficiente. El MTP de una capa (0,86B, ~2B con vocabulario y cabeza compartidos) habilita decodificación especulativa nativa, y la torre de visión es un ViT de 27 capas (hidden_size 1152, 16 cabezas, 333 tensores) para imagen y vídeo. La cuantización se realizó con Intel AutoRound calibrado (no RTN sin datos), verificada contra el BF16 base en la misma pila de servicio; la model card no detalla el número de tokens de entrenamiento ni la composición del dataset del modelo original.

## Capacidades

- Generación de texto, razonamiento y matemáticas (la model card cita 169,6 tok/s en carga Math con TP=2).
- Comprensión de imagen y vídeo mediante la torre ViT nativa (pipeline image-text-to-text).
- Codigo y tareas de instruccion general, heredadas del modelo base.
- Decodificacion especulativa nativa gracias al cabezal MTP de una capa.
- Contexto ultralargo de hasta 1M tokens con recuperacion exacta via QSA.
- Soporte multilingue.
- Compatibilidad con tool calling y function calling (heredada del modelo base, no detallada en la model card de la cuantizacion).
- Despliegue en vLLM (CUDA e Intel XPU), SGLang y Transformers.

## Casos de uso

- Analisis de documentos extensos: el contexto nativo de 1M tokens permite procesar libros completos, expedientes o bases de codigo en una sola pasada, con QSA preservando la recuperacion exacta de fragmentos lejanos.
- Atencion al cliente multimodal: conversaciones multi-turno con imagenes adjuntas (capturas, fotos de producto) gracias a la torre ViT y al contexto largo.
- Generacion de codigo en produccion: integrable en pipelines con vLLM o SGLang, con tool calling para consultar repositorios o ejecutar tests dentro de flujos de CI/CD.
- Procesamiento de video y subtitulado: la torre de vision de 27 capas admite entrada de video, util para resumen automatico o indexacion de contenido audiovisual.
- Despliegue en hardware de consumo: con TP=1 en una GPU de 32 GiB (RTX 5090, Arc Pro B70) se sirve el modelo completo con vision y 32K de contexto, adecuado para prototipos y estaciones de trabajo individuales.
- Servicio de alto rendimiento en nodos pequenos: con TP=2 (2x RTX 3090/4090) se alcanzan 169,6 tok/s en Math y 270 tok/s con concurrencia 8, apropiado para APIs internas.
- Investigacion sobre MoE y decodificacion especulativa: el MTP integrado y la arquitectura hibrida permiten experimentar con tecnicas de aceleracion sin reentrenar.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K). Solo incluye metricas de throughput del despliegue cuantizado:

| Metrica | Valor | Configuracion |
|---|---|---|
| Throughput Math | 169,6 tok/s | TP=2 |
| Throughput concurrencia 8 | 270 tok/s | TP=2, c=8 |
| Throughput agregado concurrencia 8 | 321,6 tok/s | TP=4, c=8 |
| Slots KV BF16 | ~592K tokens | TP=2 |
| Slots KV BF16 | ~900K tokens | TP=4, MEM_FRAC=0.68 |

## Requisitos de hardware

- VRAM para inferencia: 23,28 GiB de pesos residentes en GPU (15,59 GiB expertos MoE INT4 + 5,26 GiB densos/atencion/residual + 1,60 GiB MTP BF16 + 0,83 GiB vision BF16); 22,45 GiB solo texto con MTP; 21,68 GiB sin MTP; 20,85 GiB solo texto sin MTP.
- RAM del host: ≥ 64 GB recomendados para la tabla PLE BF16 (38,15 GiB) con memoria fijada (pinned); alternativa de mmap desde NVMe con 32 GB de RAM.
- GPU recomendadas: 1x 32 GiB (RTX 5090, Arc Pro B70) para TP=1; 2x 24-32 GiB (RTX 3090/4090, B70) para TP=2; 4x 24-32 GiB para TP=4. En nodos de 8 GPU usar EP=8 o DP=2 x TP=4.
- Cabe en GPU de consumo: si, en RTX 5090 o Arc Pro B70 con 32 GiB; en 24 GiB solo en modo texto sin MTP.
- Opciones de despliegue: vLLM (CUDA e Intel XPU), SGLang y Hugging Face Transformers. Con `device_map="cuda:0"` en Transformers se cargaria todo el checkpoint en VRAM y se produciria OOM.
- Latencia y throughput: 169,6 tok/s (Math, TP=2), 270 tok/s (c=8, TP=2), 321,6 tok/s (c=8, TP=4). Benchmarks completos de hardware, topologias y telemetria energetica en xencorenexus.com/benchmarks.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-W4A16-G128-AutoRound (esta ficha) | 56,82B logicos (~3B activos) | 1M | INT4 W4A16 G128, PLE BF16 | Apache 2.0 | Hugging Face, vLLM, SGLang, Transformers |
| Qwen4-35B-A3B (base) | 56,82B logicos (~3B activos) | 1M | BF16 | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-W4A16-G128-AutoRound-FP8PLE | 56,82B logicos (~3B activos) | 1M | INT4 W4A16 G128, PLE FP8 E4M3 | Apache 2.0 | Subida companera anunciada, aun no publicada |

No se dispone de datos de benchmarks de calidad para comparar el rendimiento frente a alternativas de otros fabricantes.

## Limitaciones y advertencias

- La cuantizacion INT4 puede introducir degradacion frente al BF16 base; la model card afirma verificacion contra el modelo sin cuantizar, pero no publica metricas de calidad comparadas.
- Riesgo de alucinacion inherente al modelo base; no se documentan evaluaciones especificas de fidelidad.
- La tabla PLE en BF16 exige 38,15 GiB de RAM del host o almacenamiento NVMe rapido; con menos de 64 GB de RAM pinned el rendimiento puede degradarse.
- Cargar el checkpoint con `device_map="cuda:0"` en Transformers provoca OOM por el tamano total de 61,43 GiB.
- El badge de tamano de Hugging Face muestra 28.062.029.715 elementos, no los 56,82B parametros logicos, debido al empaquetado int32; puede confundir en comparaciones.
- En nodos de 8 GPU, group_size 128 no divide limpiamente con TP=8; usar EP=8 o DP=2 x TP=4.
- Licencia Apache 2.0 permite uso comercial, pero se heredan las limitaciones y sesgos del modelo base, no documentados en esta ficha.
- No hay datos publicados sobre composicion del dataset de entrenamiento ni sobre sesgos conocidos.

## Enlaces

- Hugging Face (esta cuantizacion): https://huggingface.co/chwar102145/Qwen4-35B-A3B-W4A16-G128-AutoRound
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Benchmarks de hardware y telemetria: https://xencorenexus.com/benchmarks
