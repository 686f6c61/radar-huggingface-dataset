# LibertAIDAI/Qwen4-35B-A3B-EXL3-3bpw

## Resumen

Qwen4-35B-A3B-EXL3-3bpw es una cuantizacion EXL3 (ExLlamaV3) de 3.0 bits por peso de los expertos enrutados del modelo Qwen4-35B-A3B, publicado por el usuario LibertAIDAI el 4 de diciembre de 2026 bajo licencia Apache-2.0. El modelo base es el checkpoint abierto de la serie Tongyi Qianwen de Alibaba, un transformer MoE disperso con 35 mil millones de parametros de lenguaje (56,8 B totales contando la tabla n-gram de 20 B y el bloque MTP de 2 B) y aproximadamente 3 mil millones de parametros activos por token. El objetivo de esta publicacion es reducir el peso en disco y en VRAM de un modelo de 105,84 GiB en BF16 a 27,99 GiB, manteniendo intactos los tensores no expertos en BF16 byte-exacto.

La relevancia de esta ficha radica en que permite ejecutar un modelo de 1.048.576 tokens de contexto y capacidad multimodal texto+vision en una unica GPU consumer de 24 GB (RTX 4090, RTX 5090), algo imposible con el checkpoint original. La receta combina cuantizacion EXL3 de 3.00 bpw sobre los 30.720 modulos de expertos enrutados, una tabla n-gram (PLE) en trellis K=4 de 4,125 bpw que se transmite desde memoria host y un bloque MTP en 6 bpw para preservar la calidad del drafter de decodificacion especulativa.

Es importante senalar que el autor no publica paneles de perplejidad ni KLD: la verificacion se limita a la carga correcta, la integridad tensorial y una prueba de generacion (`What is 17*23?` devuelve 391 en las cuatro variantes de la familia). Por tanto, la escalera de bpw debe interpretarse como una relacion tamano/calidad estimada, no como calidad de tarea medida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido: 30 capas Gated DeltaNet + 10 capas Qwen Sparse Attention (QSA), con bloque MTP |
| Parametros totales | 56,8 B (35 B lenguaje + 20 B n-gram + 2 B MTP); 9.747.670.419 parametros reales en los safetensors del repo cuantizado |
| Parametros activos | ~3 B por token |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | EXL3 3.00 bpw en expertos enrutados; EXL3 6 bpw en bloque MTP; EXL3 trellis K=4 (4,125 bpw) en tabla n-gram; resto en BF16 byte-exacto |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (heredada del modelo base) |
| Formato de pesos | safetensors (EXL3 / ExLlamaV3); `ngram_embedding.safetensors` separado y direccionable por filas |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos dispersa con 40 capas: 30 capas Gated DeltaNet (atencion lineal con estado recurrente) y 10 capas Qwen Sparse Attention, combinacion que reduce el coste de atencion en contextos de un millon de tokens. El MoE tiene 256 expertos enrutados con top-8 mas un experto compartido y dimension intermedia de 512. Incluye ademas una capa n-gram (PLE) en la capa 2 con un vocabulario de 10 millones de bigramas/trigramas y una tabla de 160 M x 128, y una capa MTP (multi-token prediction) para decodificacion especulativa.

El checkpoint original en BF16 pesa 105,84 GiB, de los cuales 38,19 GiB (36%) corresponden a la tabla n-gram y 61,50 GiB (58%) a los expertos enrutados. Esta publicacion cuantiza unicamente esos dos bloques dominantes: los expertos a 3,00 bpw con codebook `mul1`, `out_scales: auto` y calibracion sobre 128 filas x 2048 columnas, y la tabla n-gram con trellis K=4 y escala de fila de 16 bits. El bloque MTP se cuantiza a 6 bpw para no degradar el drafter. Atencion, GDN, indexador QSA, expertos compartidos, router, hyper-connections, proyecciones y normas PLE, embeddings de token, `lm_head` y torre de vision se copian en BF16 byte-exacto desde el origen.

No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; estos datos no aparecen en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento multi-turno con ventana de 1.048.576 tokens.
- Procesamiento de imagen y texto (pipeline `image-text-to-text`), con torre de vision en BF16.
- Capacidad de codigo y matematicas heredada del modelo base (la prueba de humo del autor verifica aritmetica basica: 17*23 = 391).
- Decodificacion especulativa mediante capa MTP, que acelera la generacion al proponer varios tokens por paso.
- Modelo de lenguaje con arquitectura hibrida que combina atencion lineal (Gated DeltaNet) y atencion dispersa (QSA) para contextos largos.
- Soporte de tool calling, function calling y razonamiento agente multi-paso: no confirmado en la informacion disponible para esta cuantizacion concreta.
- Capacidades multilingues: no disponibles.
- Modo thinking explicito: no confirmado en la informacion disponible.

## Casos de uso

- Analisis de documentos extensos: con 1.048.576 tokens de contexto, el modelo puede ingerir libros completos, expedientes o bases de codigo y responder preguntas sobre ellos sin fragmentacion, algo inviable en modelos de 8K-128K tokens.
- Asistente de codigo en local sobre GPU consumer: al caber en 24 GB de VRAM (17,0 GiB cargados medidos en RTX 5090), permite autocompletado y refactorizacion en estaciones de trabajo sin GPU de datacenter, con licencia Apache-2.0 compatible con uso comercial.
- Procesamiento de imagenes y texto combinados: la torre de vision en BF16 permite tareas de OCR, descripcion de capturas o extraccion de datos de documentos escaneados en un unico pipeline.
- Investigacion sobre cuantizacion: la familia de cuatro variantes (2.5, 3.0, 3.5 y 4.0 bpw) permite estudiar la degradacion de calidad frente al coste de VRAM en un modelo MoE con n-gram, un caso poco explorado en la literatura.
- Despliegue en edge o estaciones sin conexion: el checkpoint completo pesa 27,99 GiB, por lo que cabe en un SSD consumer y se ejecuta con ExLlamaV3 en una sola GPU, habilitando asistentes privados sin dependencia de la nube.
- Evaluacion de decodificacion especulativa: el bloque MTP en 6 bpw conserva la calidad del drafter, lo que permite medir aceleraciones reales de throughput en entornos con una sola GPU.
- Fine-tuning o destilacion sobre la tabla n-gram: al ser un fichero separado y direccionable por filas, se puede experimentar con recuperacion o sustitucion de n-gramas sin recargar el trunk.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que no incluye panel de perplejidad ni KLD: las cuatro variantes se validaron solo por carga correcta, integridad tensorial byte-exacta de los tensores no expertos y generacion coherente en una RTX 5090. La unica metrica cuantitativa publicada es el error relativo de Frobenius de la tabla n-gram (0,0655, es decir, 6,55%) sobre 16.384 filas muestreadas.

## Requisitos de hardware

- VRAM estimada para inferencia: 17,0 GiB cargados en VRAM con cache de 2K tokens (medido en 1x RTX 5090); el trunk ocupa 18,16 GiB en disco y la tabla n-gram (9,84 GiB) se transmite desde memoria host o disco, no reside en VRAM.
- GPU recomendadas: RTX 5090 (32 GB) medida; RTX 4090 (24 GB) y GPUs de 48 GB (A6000, L40S, RTX 6000 Ada) segun estimaciones del autor a partir del footprint cargado.
- Cabe en GPU consumer: si, en RTX 4090/5090 de 24 GB o 32 GB. La variante de 4,0 bpw es un ajuste justo en 24 GB y comoda desde 32 GB.
- Opciones de despliegue: ExLlamaV3 1.6.7 con el parche `qwen4-exllamav3.patch` incluido en el repo (registra `Qwen4MoeForConditionalGeneration`, acepta filas n-gram de 128 y anade kernels trellis de longitud 128). Requiere compilar la extension CUDA. No compatible con llama.cpp, Ollama ni vLLM en la informacion disponible.
- Latencia y throughput: no disponibles. El bloque MTP esta pensado para decodificacion especulativa, pero el autor no publica cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Cuantizacion | VRAM minima | Licencia |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-EXL3-3bpw (este) | 56,8 B / ~3 B | 1.048.576 | EXL3 3,0 bpw | 17,0 GiB (medido) | Apache-2.0 |
| Qwen4-35B-A3B-EXL3-4bpw | 56,8 B / ~3 B | 1.048.576 | EXL3 4,0 bpw | ~21,9 GiB trunk (estimado) | Apache-2.0 |
| Qwen4-35B-A3B-EXL3-2.5bpw | 56,8 B / ~3 B | 1.048.576 | EXL3 2,5 bpw | ~16,3 GiB trunk (estimado) | Apache-2.0 |
| Qwen4-35B-A3B (BF16 original) | 56,8 B / ~3 B | 1.048.576 | BF16 | 105,84 GiB | Apache-2.0 |

No se dispone de informacion sobre modelos de otros fabricantes con arquitectura y tamano comparables en la informacion proporcionada; la comparativa se limita a las variantes de la propia familia.

## Limitaciones y advertencias

- No hay panel de perplejidad ni KLD: la calidad de las cuatro variantes no esta medida con benchmarks de tarea, solo verificada por carga e integridad tensorial. La eleccion de bpw es una apuesta de compromiso tamano/calidad no cuantificada.
- La tabla n-gram se transmite desde host en tiempo de ejecucion; el rendimiento dependera del ancho de banda de PCIe y del almacenamiento, no solo de la GPU.
- Requiere un build parcheado de ExLlamaV3 1.6.7 y compilar la extension CUDA; no funciona con runtimes estandar como llama.cpp, Ollama o vLLM.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria independiente.
- Riesgo de alucinacion y sesgos: no documentados para esta cuantizacion; se heredan del modelo base Qwen4-35B-A3B, cuyos sesgos no se detallan en la informacion disponible.
- Idiomas soportados: no disponibles; no se puede confirmar el comportamiento multilingue de esta variante.
- Licencia Apache-2.0 permite uso comercial, pero conviene verificar los terminos del modelo base y de los ficheros de tokenizer y processor incluidos.
- El error relativo de Frobenius de la tabla n-gram (6,55%) puede afectar a la fidelidad de las predicciones n-gram en dominios con vocabulario muy especifico.

## Enlaces

- Hugging Face: https://huggingface.co/LibertAIDAI/Qwen4-35B-A3B-EXL3-3bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Coleccion NVFP4 + EXL3: https://huggingface.co/collections/LibertAIDAI/qwen4-35b-a3b-nvfp4-exl3-6b12f53794c117a6b7ccb4cc
- Variante 4,0 bpw: https://huggingface.co/LibertAIDAI/Qwen4-35B-A3B-EXL3-4bpw
- Variante 3,5 bpw: https://huggingface.co/LibertAIDAI/Qwen4-35B-A3B-EXL3-3.5bpw
- Variante 2,5 bpw: https://huggingface.co/LibertAIDAI/Qwen4-35B-A3B-EXL3-2.5bpw
- Repositorio ExLlamaV3: https://github.com/turboderp-org/exllamav3
- Documentacion QwenCloud del modelo base: https://docs.qwencloud.com/models/qwen4-35b-a3b
- Alibaba Cloud Model Studio: https://help.aliyun.com/en/model-studio/qwen4-35b-a3b
