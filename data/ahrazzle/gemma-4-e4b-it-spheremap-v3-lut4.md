# ahrazzle/Gemma-4-E4B-it-SphereMap-v3-LUT4

## Resumen

Gemma-4-E4B-it-SphereMap-v3-LUT4 es una versión cuantizada en precisión mixta del modelo de texto `google/gemma-4-E4B-it`, publicada por el usuario ahrazzle. Su objetivo es permitir la inferencia del modelo original en una GPU de portátil de 8 GiB mediante el almacenamiento de la mayoría de las matrices de proyección como índices de 4 bits sobre una tabla de búsqueda (LUT4), reservando pesos de 8 bits (W8) para las proyecciones más sensibles a la cuantización.

El checkpoint ocupa 6.476.741.268 bytes y codifica los parámetros activos a 6,94276 bits por parámetro, incluidas escalas y cabecera de fichero. Según las mediciones del autor en una RTX 3080 Laptop, alcanza 40,339 tokens/s con un pico de 4,003 GiB de memoria NVML, y reduce la divergencia frente al modelo original en un 80,36 % respecto a la línea base IH-4.

Su relevancia radica en que demuestra una alternativa práctica de cuantización sub-8-bit para modelos de la familia Gemma 4 con decodificación especulativa de KV cache y kernels Triton/CUDA, sin requerir hardware de centro de datos. No obstante, requiere cargar los tensores empaquetados con el código incluido (`load_packed`), por lo que no es compatible con `from_pretrained` estándar.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Gemma 4 de texto, 42 capas de texto, cabeza de salida atada (tied output head) |
| Parámetros totales | 6.413.466.682 (metadatos del Hub); 7.463.013.418 activos según la model card |
| Parámetros activos | 7.463.013.418 |
| Longitud de contexto | no disponible |
| Tipos de cuantización | LUT4 (índices de 4 bits sobre codebook) y W8 selectivo (8 bits con signo), grupos de 64; embeddings en W8 por filas |
| Idiomas soportados | inglés (en) |
| Licencia | apache-2.0 (enlace a licencia Gemma 4 de Google) |
| Formato de pesos | safetensors empaquetados (requiere `load_packed` del módulo `gemma4_lut4.py`) |

## Arquitectura y entrenamiento

El modelo es una cuantización del checkpoint `google/gemma-4-E4B-it`, no un entrenamiento desde cero. La arquitectura subyacente es un transformer de texto con 42 capas y cabeza de salida atada. La cuantización SphereMap v3 combina dos esquemas: 95 matrices de proyección almacenadas como índices LUT4 (4 bits) y 248 matrices en W8 con signo, con agrupación de 64 elementos. El 44,01 % de los pesos de proyección (1.748.500.480 pesos) queda protegido en W8. Las tablas de embeddings se almacenan en W8 por filas; la tabla por capa consume aproximadamente 2,63 GiB de memoria fijada en host cuando se ejecuta en CUDA.

Como innovaciones técnicas destacables, la model card cita la aplicación de una rotación mediante signos aleatorios y transformada de Hadamard normalizada antes de la cuantización LUT4, la reutilización de KV cache en las últimas 18 capas (que leen claves y valores del último productor de cada tipo de atención, capas 22 y 23) y un decodificador de secuencia única con grafos CUDA (`ShortDecoder`) limitado a 512 posiciones combinadas de entrada y caché. El autor proporciona mediciones de calidad en WikiText-2 sobre 292.282 objetivos en 571 ventanas: BF16 obtiene PPL 87,343828; IH-4, 94,678528; Gaussian LUT4, 82,173845; y LUT4 + W8 selectivo, 86,392144, con una divergencia KL de 0,059479 nats/token y un 90,0948 % de acuerdo top-1 frente a BF16. No se detallan datos de entrenamiento ni procesos de RLHF/DPO, ya que el modelo hereda el entrenamiento del base.

## Capacidades

- Generación de texto conversacional en inglés, con plantilla de chat (`apply_chat_template`).
- Razonamiento aritmético básico y tareas de respuesta corta (el ejemplo de la model card resuelve 17 + 25).
- Ejecución de generación con caché de KV y decodificación con grafos CUDA para despliegue de baja latencia.
- Compatible con la API estándar de generación de `transformers` una vez cargado mediante `load_packed`.
- Parámetro `enable_thinking` en la plantilla de chat, que permite desactivar el modo de razonamiento.
- Inferencia en GPU de consumo mediante kernels Triton/CUDA.
- Capacidades de visión, audio, tool calling y agentes: no disponibles en la información proporcionada.

## Casos de uso

- Asistente conversacional local en portátiles: el modelo cabe en una GPU de 8 GiB (pico medido de 4,003 GiB en RTX 3080 Laptop) y permite diálogos multi-turno en inglés sin conexión a servicios en la nube.
- Generación de texto en tiempo real: con 40,339 tokens/s en RTX 3080 Laptop, es adecuado para aplicaciones interactivas donde la latencia importa, como autocompletado o chat de baja espera.
- Investigación en cuantización: los ficheros `eval_nvml_receipt.json` y `quant_manifest.json` permiten reproducir y comparar esquemas LUT4 frente a IH-4 y BF16 en WikiText-2.
- Despliegue en entornos con VRAM limitada: el formato de 6,94276 bits por parámetro activo reduce el peso del checkpoint a 6,48 GB, facilitando la ejecución en estaciones de trabajo modestas.
- Evaluación de kernels Triton/CUDA: el código `gemma4_lut4.py` y `ShortDecoder` sirven como base para probar decodificación con grafos CUDA y reutilización de KV cache.
- Prototipado de pipelines de razonamiento corto: el ejemplo de aritmética con `enable_thinking=False` permite integrar el modelo en tareas de respuesta determinista con `do_sample=False`.

## Benchmarks y rendimiento

Calidad en WikiText-2 (292.282 objetivos, 571 ventanas, según la model card):

| Modelo | PPL | ΔPPL vs BF16 | KL desde BF16 (nats/token) | Acuerdo top-1 (%) |
|---|---:|---:|---:|---:|
| BF16 | 87,343828 | +0,000000 | 0,000000 | 100,0000 |
| IH-4 | 94,678528 | +7,334700 | 0,302786 | 78,0075 |
| Gaussian LUT4 | 82,173845 | -5,169983 | 0,425086 | 74,3084 |
| LUT4 + W8 selectivo | 86,392144 | -0,951685 | 0,059479 | 90,0948 |

Efecto de la rotación (primeros 16.384 objetivos):

| Modelo | PPL | ΔPPL vs BF16 | KL desde BF16 (nats/token) | Acuerdo top-1 (%) |
|---|---:|---:|---:|---:|
| BF16 | 78,250831 | +0,000000 | 0,000000 | 100,0000 |
| IH-4 | no disponible | no disponible | no disponible | no disponible |

Los intervalos bootstrap pareados al 95 % para el modelo publicado menos IH-4 son [-9,1228, -7,4856] en perplejidad y [-0,24638, -0,24025] en KL. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: pico de 4,003 GiB medido por NVML en una RTX 3080 Laptop con el modelo cargado y ejecutando generación.
- Memoria de host: aproximadamente 2,63 GiB de memoria fijada en host para la tabla de embeddings por capa en CUDA.
- GPU recomendadas: RTX 3080 Laptop (medición del autor); se espera compatibilidad con cualquier GPU CUDA con al menos 8 GiB, aunque no hay mediciones publicadas para A100, H100 o RTX 4090.
- Cabe en GPU de consumo: sí, al menos en portátiles con 8 GiB como la RTX 3080 Laptop.
- Opciones de despliegue: carga mediante `gemma4_lut4.load_packed` con PyTorch 2.15.0, transformers 5.24.0, Triton 3.9.0 y safetensors 0.8.0; no es compatible con `from_pretrained` estándar, vLLM, llama.cpp, Ollama ni TGI según la información disponible.
- Latencia y throughput: 40,339 tokens/s en RTX 3080 Laptop con LUT4 + W8 selectivo; 1,309 veces el throughput de IH-4. El `ShortDecoder` admite secuencias sin padding de hasta 512 posiciones combinadas de entrada y caché.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Calidad (PPL WikiText-2) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-E4B-it-SphereMap-v3-LUT4 | 6,41 B totales / 7,46 B activos | no disponible | 86,392144 | apache-2.0 | Hugging Face, requiere `load_packed` |
| google/gemma-4-E4B-it (BF16) | no disponible | no disponible | 87,343828 | licencia Gemma 4 | Hugging Face |
| IH-4 (ahrazzle) | no disponible | no disponible | 94,678528 | no disponible | Hugging Face |
| Gaussian LUT4 | no disponible | no disponible | 82,173845 | no disponible | referencia en la model card |

## Limitaciones y advertencias

- Solo soporta inglés según los metadatos (`language: en`); no se declara soporte multilingüe.
- La carga requiere `load_packed`; una llamada estándar a `from_pretrained` no puede interpretar los índices empaquetados.
- Mover el modelo con `.to()` puede trasladar la tabla de host de gran tamaño a la GPU, lo que provocaría un consumo de VRAM no previsto.
- El `ShortDecoder` acepta como máximo 512 posiciones combinadas de entrada y caché y sobrescribe el buffer de salida en cada paso; los logits que deban persistir han de copiarse.
- La perplejidad de Gaussian LUT4 es menor que la de BF16, pero su divergencia KL es mayor (0,425086 frente a 0,059479 del esquema selectivo), lo que indica que una PPL baja no garantiza fidelidad distribucional.
- Los intervalos de confianza se calcularon remuestreando ventanas de WikiText-2; ventanas adyacentes pueden pertenecer al mismo artículo, por lo que describen variación de muestreo dentro de ese split.
- La model card enlaza la licencia Gemma 4 de Google además de declarar apache-2.0 en los metadatos; conviene verificar las condiciones aplicables antes de uso comercial.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado el 2026-12-27, por lo que no hay validación externa de la comunidad.
- Riesgo de alucinación y sesgos: no disponible en la información proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/ahrazzle/Gemma-4-E4B-it-SphereMap-v3-LUT4
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Revisión concreta del modelo base: https://huggingface.co/google/gemma-4-E4B-it/tree/4ecc2ba63bcac23ba4a767fc87025b1450f84c9c
- Línea base IH-4: https://huggingface.co/ahrazzle/Gemma-4-E4B-it-SphereMap-v2-CUDA-Metal-IH4
- Mediciones: ./eval_nvml_receipt.json (en el repositorio)
- Diseño de tensores: ./quant_manifest.json (en el repositorio)
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
