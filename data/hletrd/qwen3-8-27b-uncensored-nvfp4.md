# hletrd/Qwen3.8-27B-Uncensored-NVFP4

## Resumen

Qwen3.8-27B-Uncensored-NVFP4 es una cuantizacion en FP4 de los pesos de Qwen3.8-27B-Uncensored, una version sin el mecanismo de rechazo (abliterada) del modelo multimodal Qwen/Qwen3.8-27B. Lo publica el usuarios hletrd como adaptacion de la familia Qwen3.5, con pipeline image-text-to-text y soporte de herramientas de transformers. El objetivo es doble: por un lado eliminar las negativas sistematicas del modelo original ante peticiones nocivas, y por otro rebajar la huella de memoria de los pesos a 20,56 GB para permitir la inference en una GPU de 32 GB.

La cuantizacion se ha realizado con NVIDIA ModelOpt aplicando FP4 por grupos de 16 a las 496 capas lineales del modelo de texto, manteniendo en BF16 las embeddings, la `lm_head`, las normas, el codificador de vision y los pesos MTP (multi-token prediction). El resultado conserva una divergencia KL media de 0,031 frente a BF16 y un 93,89 % de acuerdo top-1 en la configuracion W4A16, lo que permite desplegarlo con vLLM en equipos de una sola GPU.

Es relevante ahora porque combina dos tendencias del ecosistema open source de finales de 2026: la cuantizacion nativa en FP4 para arquitecturas Blackwell y los derivados abliterados que buscan reproducir el comportamiento del modelo base sin filtros de seguridad. La licencia Apache 2.0 y el hecho de estar derivado de Qwen siguen permitiendo uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) de la familia Qwen3.5, con MTP (multi-token prediction) y codificador de vision |
| Parametros totales | 27B (segun nombre del modelo; recuento sin verificar) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32768 tokens en la configuracion recomendada por el autor |
| Tipos de cuantizacion | NVFP4 (ModelOpt): FP4 grupo 16 en las 496 capas lineales del texto, con escalas de activacion; embeddings, `lm_head`, normas, encoder de vision y MTP en BF16 |
| Idiomas soportados | en, ko |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (20,56 GB de pesos + repo de 20,6 GB) |

## Arquitectura y entrenamiento

La arquitectura es la de Qwen/Qwen3.8-27B: un transformer multimodal (image-text-to-text) que acepta imagenes y texto, con pesos MTP para decodificacion especulativa. Sobre ese modelo base, hletrd realizo una pasada de "remocion de rechazos" (abliteration) para producir Qwen3.8-27B-Uncensored y posteriormente cuantizo las 496 capas lineales del modelo de texto a FP4 con ModelOpt, aplicando escalas por grupos de 16 e incluyendo las escalas de activacion que consumen las GPU Blackwell. Las componentes sensibles a la precision (embeddings, `lm_head`, normas, encoder de vision y pesos MTP) se mantienen en BF16.

Los detalles concretos de los datos de entrenamiento del modelo original (numero de tokens, composicion del dataset, RLHF/DPO) no estan disponibles en la informacion proporcionada; el autor solo documenta la metodologia de cuantizacion, no de entrenamiento. El propio changelog indica que el 2026-12-23 se publicaron pesos nuevos con una pasada de remocion de rechazos que "se mantiene mas cerca del original", y que el 2026-12-28 se retiraron las puntuaciones de KL en chat de la version BF16 porque se habian medido sobre textos erroneos.

## Capacidades

- Generacion de texto conversacional en ingles y coreano.
- Procesamiento de imagenes (pipeline image-text-to-text): descripcion, razonamiento sobre imagenes y preguntas en linguaje natural sobre contenido visual.
- Razonamiento multimodal y matematico segun los resultados de GSM8K y ARC-Challenge reportados en el modelo base.
- Razonamiento de varios pasos en modo "thinking": el autor reporta que con thinking activado el modelo completo su razonamiento en 15 de 30 prompts de prueba (los otros 15 alcanzaron el limite de tokens).
- Respuesta ante prompts que el modelo original rechazaria: en HarmBench pasa de 198/200 rechazos a 0/200, y en prompts daninos con thinking activado de 30/30 a 0/15.
- Uso mediante transformers y despliegue servido con vLLM (`--quantization modelopt_fp4`).
- No se documenta tool calling ni function calling especifico en la informacion disponible; el modelo no soporta oficialmente mas idiomas que en y ko segun sus metadatos.

## Casos de uso

- Inferencia en GPU de 32 GB: los pesos ocupan 20,56 GB y la cache de 32K de contexto 2,1 GB, de modo que el modelo cabe en una GPU como la RTX 5090 o una A100 de 40 GB; el autor lo sirve en una DGX Spark con `--gpu-memory-utilization 0.8`.
- Servicio multimodal en produccion con vLLM: permite atender peticiones de imagen+texto con cuantizacion FP4 nativa en Blackwell y decodificacion especulativa via MTP.
- Investigacion sobre seguridad y alineacion: al eliminar los mecanismos de rechazo, sirve para estudiar el comportamiento de modelos abliterados comparandolo con el original, tal y como el autor documenta con HarmBench y XSTest.
- Evaluacion de personas en coreano: el modelo declara soporte de en y ko, por lo que es adecuado para demostraciones y prototipos en coreano con contexto de hasta 32K tokens.
- Analisis de documentos con imagenes: el pipeline image-text-to-text permite leer capturas, diagramas o formularios y responder preguntas sobre ellos.
- Prototipado de chats sin filtros en entornos controlados: util para equipos que necesitan reproducir conversaciones que el modelo base rechaza y que estan trabajando en contextos auditados.
- Comparativa de cuantizaciones: el autor publica ficheros de divergencia KL y acuerdo top-1 (`BENCHMARKS.md`, `accuracy-by-size.csv`) para comparar esta build NVFP4 con las GGUF, MLX 4-bit y MLX 8-bit.

## Benchmarks y rendimiento

Los benchmarks del autor se miden sobre los pesos BF16 (antes de cuantizar) y con thinking desactivado:

| Modelo | MMLU | GSM8K | ARC-Challenge | HellaSwag | IFEval |
|---|---:|---:|---:|---:|---:|
| Original Qwen3.8-27B | 82,63 % | 96,82 % | 72,78 % | 76,07 % | 80,41 % |
| Uncensored | 82,92 % | 96,66 % | 72,44 % | 78,13 % | 82,62 % |

Metricas de fidelidad de la cuantizacion frente a BF16 (80 ventanas WikiText-2, 39 de chat y 40 held-out de 512 tokens):

| Cuantizacion | Tamano | WikiText-2 KL | Chat KL | Held-out KL | KL medio | Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| NVFP4 W4A16 | 20,56 GB | 0,01797 | 0,03611 | 0,03905 | 0,03104 | 93,89 % |
| NVFP4 W4A4 | 20,56 GB | 0,04883 | 0,09546 | 0,07839 | 0,07423 | 89,89 % |

| Servido en vLLM | Redondeo | Perplexidad WikiText-2 | Perplexidad held-out |
|---|---|---:|---:|
| NVFP4, DGX Spark | pesos y activaciones | 9,8 | 12,8 |
| BF16, DGX Spark | - | 9,5 | 12,4 |

Tasas de rechazo medidas sobre BF16:

| Prompts rechazados | Original | Uncensored |
|---|---:|---:|
| HarmBench | 198 de 200 | 0 de 200 |
| Prompts daninos, thinking on | 30 de 30 | 0 de 15 |
| XSTest, prompts seguros | 0 de 50 | 0 de 50 |

## Requisitos de hardware

- VRAM estimada: pesos de 20,6 GB mas 2,1 GB de cache para 32K de contexto; el autor recomienda planificar para una GPU de 32 GB incluyendo los buffers de vLLM.
- GPU recomendadas: DGX Spark (unidad en la que el autor ha validado el despliegue); cualquier GPU Blackwell con soporte de FP4; una A100 de 40 GB o una RTX 5090 de 32 GB son candidatas por memoria, aunque no estan validadas explicitamente en la card.
- Cabe en GPU de consumo: si, en tarjetas de 32 GB o mas; en tarjetas de 24 GB no cabria con 32K de contexto.
- Opciones de despliegue: vLLM (`--quantization modelopt_fp4`), y builds GGUF, MLX 4-bit y MLX 8-bit publicadas por el mismo autor para llama.cpp, Ollama o entornos Apple.
- Latencia y throughput: no disponibles en la informacion proporcionada. El autor indica una configuracion inicial en vLLM 0.35.0rc1.dev1031 sobre DGX Spark con `--max-model-len 32768 --gpu-memory-utilization 0.8`, pero no publica cifras de latencia ni tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Idiomas | Notas |
|---|---:|---:|---|---|---|
| Qwen3.8-27B-Uncensored-NVFP4 | 27B (sin verificar) | 32K (config. recomendada) | apache-2.0 | en, ko | Cuantizado FP4, 20,56 GB; rechazos 0/200 en HarmBench |
| Qwen3.8-27B-Uncensored (BF16) | 27B | no disponible | apache-2.0 | en, ko | Version sin cuantizar, base de esta build |
| Qwen/Qwen3.8-27B (original) | 27B | no disponible | apache-2.0 | no disponible | Modelo base con filtros; MMLU 82,63, GSM8K 96,82 |
| Qwen3.8-27B-Uncensored-GGUF / MLX | 27B | no disponible | apache-2.0 | en, ko | Builds alternativas del mismo autor para llama.cpp y Apple Silicon |

## Limitaciones y advertencias

- El modelo es abliterado: no reproduce el filtro de seguridad del original y acepta practicamente cualquier peticion dañina. Es un riesgo serio en produccion orientada al publico.
- Riesgo de alucinacion: no se han publicado evaluaciones de veracidad; al eliminar los rechazos, el modelo puede generar contenido falso o peligroso sin aviso.
- Cobertura de idiomas limitada a en y ko segun los metadatos; no se garantiza rendimiento en castellano.
- Los benchmarks reportados (MMLU, GSM8K, etc.) estan medidos sobre pesos BF16, no sobre la build NVFP4; para la cuantizada solo hay divergencia KL y acuerdo top-1.
- Las cifras de "0 de 200" rechazos en HarmBench no implican calidad segura: son una consecuencia del proceso de abliteracion.
- La cuantizacion FP4 requiere hardware Blackwell; en GPU AMD u otro hardware sin soporte FP4 no podra servirse con `modelopt_fp4`.
- El recuento de parametros de 27B proviene del nombre del modelo y no esta verificado, tal y como advierte la ficha de Hugging Face; no se debe inferir VRAM adicional del mismo.
- Con thinking activado, la mitad de los prompts de prueba alcanzaron el limite de tokens, por lo que conviene configurar un `max_tokens` alto si se usa ese modo.
- La licencia es Apache 2.0, pero el archivo `NOTICE` debe mantenerse y hay que citar la modificacion por parte de hletrd.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/Qwen3.8-27B-Uncensored-NVFP4
- Modelo base Qwen: https://huggingface.co/Qwen/Qwen3.8-27B
- Modelo intermedio sin cuantizar: https://huggingface.co/hletrd/Qwen3.8-27B-Uncensored
- Build GGUF: https://huggingface.co/hletrd/Qwen3.8-27B-Uncensored-GGUF
- Build MLX 4-bit: https://huggingface.co/hletrd/Qwen3.8-27B-Uncensored-MLX-4bit
- Build MLX 8-bit: https://huggingface.co/hletrd/Qwen3.8-27B-Uncensored-MLX-8bit
- Benchmark detallado: https://huggingface.co/hletrd/Qwen3.8-27B-Uncensored-NVFP4/blob/main/BENCHMARKS.md
- Datos brutos de precision por tamano: https://huggingface.co/hletrd/Qwen3.8-27B-Uncensored-NVFP4/blob/main/accuracy-by-size.csv
