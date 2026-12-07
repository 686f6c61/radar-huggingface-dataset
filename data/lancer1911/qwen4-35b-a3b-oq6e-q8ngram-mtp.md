# Lancer1911/Qwen4-35B-A3B-oQ6e-Q8ngram-mtp

## Resumen

Qwen4-35B-A3B-oQ6e-Q8ngram-mtp es un checkpoint cuantizado en formato MLX del modelo Qwen4-35B-A3B, desarrollado por el usuario Lancer1911 a partir de los packs oficiales de la comunidad mlx-community. Se trata de un ensamblaje manual híbrido de precisión mixta: el backbone lingüístico se copia byte a byte del pack oQ6e (6,665 bits por peso) mientras que la tabla n-gram (Engram/PLE) de 20,5B parámetros se sustituye por la versión de 8 bits del pack oQ8e. El resultado es un modelo multimodal imagen-texto de arquitectura MoE con 56.823.261.843 parámetros totales y 35B activos.

El objetivo del pack es replicar en MLX el mismo compromiso que en llama.cpp se consigue con `--ple`: mantener un backbone de baja precisión (más rápido en prefill) pero elevar la fidelidad de la tabla n-gram, que es una consulta de solo lectura que toca únicamente 16 filas por token y por tanto apenas penaliza la velocidad de decodificación. La tabla n-gram representa el 36% del checkpoint (20,5B de 56,8B parámetros), de ahí el interés en subir su precisión sin re-cuantizar el resto.

Es relevante para quienes ejecutan Qwen4 en Apple Silicon con MLX y quieren maximizar la calidad sin pagar el coste de prefill de un backbone de 8 bits. El autor advierte que la mejora de calidad sobre oQ6e es marginal (mejora de KLD de un solo dígito en el mejor caso), por lo que el interés es principalmente técnico y experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con tabla n-gram (Engram/PLE), vision encoder y cabeza MTP |
| Parametros totales | 56.823.261.843 (56,8B) |
| Parametros activos | 35B (backbone lingüístico); 20,5B en tabla n-gram + 0,45B vision + 0,86B MTP |
| Longitud de contexto | 1.048.576 tokens (oMLX); 782.336 tokens (mlx-serve, autoajustado en M2 Max 96 GB) |
| Tipos de cuantizacion | Backbone oQ6e (6,665 bits/peso, group 32); tabla n-gram 8 bits (group 32); vision encoder BF16; MTP preservado |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX affine), 10 shards, 53,8 GB (50 GiB) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos (MoE) con 35B parámetros activos, al que se añaden tres componentes diferenciados: un backbone lingüístico de 35,0B parámetros, una tabla n-gram (Engram/PLE) de 20,5B parámetros, un vision encoder de 0,45B y una cabeza MTP (multi-token prediction) de 0,86B. La tabla n-gram funciona como una consulta de solo lectura que activa únicamente 16 filas por token, lo que explica que su precisión pueda elevarse sin afectar apenas la velocidad de decodificación.

Este checkpoint concreto no ha sido entrenado: es un ensamblaje manual de pesos existentes. El backbone, el vision tower y la cabeza MTP se copian verbatim del pack `mlx-community/Qwen4-35B-A3B-oQ6e-mtp` como bytes crudos, sin re-cuantización ni conversión de dtype. Los 385 tensores de la tabla n-gram (128 shards × weight, scales, biases + weight_scale) provienen del pack `mlx-community/Qwen4-35B-A3B-oQ8e-mtp`. Los cambios respecto al pack base son: 128 entradas de cuantización por shard en `config.json` pasan de `bits: 6` a `bits: 8` (group_size se mantiene en 32), se reescribe el índice de safetensors y se empaqueta la tabla en `ngram-q8.safetensors`. El ancho de empaquetado affine cambia de 24 a 32 palabras uint32 por fila lógica de 128. El script de construcción usa solo `json`, `struct` y `shutil`, y tarda 41 segundos en un M2 Max.

No se dispone de información sobre el dataset de entrenamiento del modelo base, el número de tokens, ni si hubo RLHF/DPO, más allá de lo que indique la model card original de Qwen/Qwen4-35B-A3B, que no se incluye en la información proporcionada.

## Capacidades

- Generación de texto en inglés y chino con salida coherente en formato largo, verificado por el autor.
- Razonamiento aritmético multi-paso: resuelve correctamente el problema de gallinas y conejos (35 cabezas, 94 patas) paso a paso.
- Procesamiento multimodal imagen-texto (pipeline `image-text-to-text`), gracias al vision encoder de 0,45B en BF16.
- Decodificación especulativa mediante cabeza MTP (multi-token prediction) y PLD, soportada por los runtimes mlx-serve y oMLX.
- Tabla n-gram (Engram/PLE) para lookups de alta fidelidad con bajo coste de decodificación.
- Contexto largo de hasta 1.048.576 tokens según el runtime.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo thinking: la model card menciona que las mediciones se hicieron con thinking off, lo que implica que existe un modo thinking, pero no se detallan sus características.

## Casos de uso

- Inferencia local en Apple Silicon: el pack está diseñado para ejecutarse en MLX sobre Mac Studio o MacBook con memoria unificada grande. Con 53,8 GB de pesos residentes cabe en 96 GB con contexto modesto, lo que permite desplegar un MoE de 35B activos en hardware de consumo profesional.
- Investigación de cuantización híbrida: sirve como caso de estudio reproducible para analizar el impacto de subir la precisión de la tabla n-gram de 6 a 8 bits manteniendo el backbone en 6,665 bits/peso, con métricas de prefill y decode documentadas.
- Generación de texto largo en inglés y chino: el contexto de hasta 1M tokens y la coherencia verificada en formato largo lo hacen adecuado para resúmenes de documentos extensos y generación de contenido bilingüe.
- Procesamiento de documentos con imagen: el pipeline image-text-to-text permite extraer información de capturas, diagramas o páginas escaneadas combinándolas con instrucciones textuales.
- Razonamiento aritmético y problemas verbales: útil en entornos educativos o de validación donde se requiere resolución paso a paso de problemas de lógica y matemáticas básicas.
- Prototipado de agentes con decodificación especulativa: la cabeza MTP y el soporte PLD en mlx-serve permiten experimentar con generación acelerada en local sin depender de infraestructura cloud.
- Despliegue con offload a SSD: la opción SSD N-gram Offload de oMLX reduce la memoria residente de 53,8 GB a ~30,8 GB, habilitando contextos de 128k o superiores en máquinas de 96 GB.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor sí documenta métricas de rendimiento de inferencia en un Mac Studio con Apple M2 Max (38-core GPU, 96 GB unificados, ~400 GB/s), con prompt de 1722 tokens, thinking off, 300 tokens máximos de salida y temperatura 0,3:

| Runtime | Prefill (tok/s) | Decode (tok/s) |
|---|---|---|
| oMLX 0.8.5 | 822 | 78–80 |
| mlx-serve 26.12.2 (MTP + PLD por defecto) | 719–733 | 47–48 |
| mlx-serve 26.12.2 (`--no-mtp --no-pld`) | 758 | 57–58 |
| mlx-serve 26.12.2 (`--ple-gpu`) | 586 | 39–46 |

Con prompt corto (37 tokens), el decode es de 72,5 tok/s en oMLX y 51,6 tok/s en mlx-serve. En memoria, oMLX mantiene 53,8 GB de pesos residentes sin swap (~35 GB de margen del sistema), mientras que mlx-serve hace mmap de la tabla n-gram con 27,4 GB de RSS más 21,5 GB de page cache en caliente.

## Requisitos de hardware

- VRAM/memoria unificada: 53,8 GB de pesos en formato completo; ~30,8 GB con SSD N-gram Offload activado en oMLX.
- GPU recomendadas: Apple Silicon con memoria unificada grande. El entorno de referencia es un Mac Studio M2 Max de 38 núcleos GPU y 96 GB. No se documenta soporte para GPUs NVIDIA o AMD en este pack (formato MLX).
- Cabe en consumer GPU: no aplica en el sentido tradicional; el pack es exclusivamente MLX y requiere Apple Silicon. En un Mac con 96 GB de memoria unificada funciona con contexto modesto; para 128k o más se recomienda el offload a SSD.
- Opciones de despliegue: oMLX 0.8.5 (requiere `trust_remote_code` y `xgrammar` en el venv), mlx-serve 26.12.2 (implementación nativa en Zig, sin dependencias Python), y potencialmente mlx-lm/mlx-vlm según versión y soporte de nombres de shards PLE.
- Latencia y throughput: prefill de 822 tok/s y decode de 78–80 tok/s en oMLX sobre M2 Max; 719–733 tok/s de prefill y 47–48 tok/s de decode en mlx-serve con MTP y PLD por defecto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Formato |
|---|---|---|---|---|---|
| Lancer1911/Qwen4-35B-A3B-oQ6e-Q8ngram-mtp | 56,8B totales / 35B activos | 1.048.576 (oMLX) | Backbone 6,665 bits + n-gram 8 bits | apache-2.0 | safetensors MLX |
| mlx-community/Qwen4-35B-A3B-oQ6e-mtp | 56,8B totales / 35B activos | no disponible | Backbone 6,665 bits + n-gram 6 bits | apache-2.0 | safetensors MLX |
| mlx-community/Qwen4-35B-A3B-oQ8e-mtp | 56,8B totales / 35B activos | no disponible | 8,495 bits/peso backbone + n-gram 8 bits | apache-2.0 | safetensors MLX |

Los tres packs comparten el mismo modelo base y licencia; la diferencia está en el reparto de precisión. El oQ8e ofrece mayor fidelidad global pero paga un coste de prefill superior; el oQ6e es el más ligero; este híbrido busca el punto intermedio con la tabla n-gram a 8 bits. No se dispone de datos de benchmarks de calidad comparativos entre los tres en la información proporcionada.

## Limitaciones y advertencias

- Derivado ensamblado a mano: no lo ha producido el pipeline oQ de oMLX como una unidad, por lo que un verificador de integridad estricto podría rechazarlo.
- No supone un salto de calidad: según el autor, oQ6e ya se acerca a BF16 y la mejora esperada es de un solo dígito en KLD como máximo, no un nuevo nivel de calidad.
- Tamaño elevado: 53,8 GB. En 96 GB de memoria unificada cabe con contexto modesto; para 128k o más hay que recurrir al offload de la tabla n-gram a SSD.
- Restricción de plataforma: formato MLX, orientado a Apple Silicon. No es desplegable directamente en GPUs NVIDIA con vLLM, TGI o llama.cpp.
- Idiomas limitados a inglés y chino según la model card; no se declara soporte de castellano.
- Requiere código de tokenizer personalizado: oMLX necesita `trust_remote_code` y la dependencia `xgrammar`; mlx-serve lo evita por ser implementación nativa.
- Riesgo de alucinación y sesgos: no disponible en la información proporcionada; aplican los del modelo base Qwen4-35B-A3B.
- Licencia apache-2.0: permite uso comercial, pero al ser un derivado conviene verificar las condiciones del modelo base original.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/Lancer1911/Qwen4-35B-A3B-oQ6e-Q8ngram-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Pack de origen del backbone: https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ6e-mtp
- Pack de origen de la tabla n-gram: https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ8e-mtp
- Paper, blog, repositorio o demo adicionales: no disponible en la información proporcionada.
