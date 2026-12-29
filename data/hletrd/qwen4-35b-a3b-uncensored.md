# hletrd/Qwen4-35B-A3B-Uncensored

## Resumen

Qwen4-35B-A3B-Uncensored es una variante "abliterated" del modelo multimodal Qwen/Qwen4-35B-A3B, publicada por el usuario hletrd. El autor aplica una proyeccion sin entrenamiento (training-free) que elimina las direcciones de rechazo de 78 tensores en las capas 14 a 39, manteniendo intactos el resto de tensores, incluido el codificador de vision y el drafter MTP del modelo original. El resultado es un modelo que rechaza muchas menos peticiones daninas que el original, con una degradacion minima en benchmarks estandar.

El modelo conserva la arquitectura MoE del original (etiqueta `qwen4_moe`), con 56.823.261.843 parametros totales segun los metadatos del Hub, y capacidades de entrada imagen-texto (`image-text-to-text`). Se distribuye en BF16 (113,6 GB de pesos, 113,7 GB de repo) y tiene versiones derivadas en GGUF, Sushi STQ (4, 3 y 2,25 bpw), MLX y NVFP4.

Su relevancia actual radica en que permite desplegar un modelo multimodal de gran tamano sin las restricciones de rechazo del modelo base, manteniendo el rendimiento en tareas generales (MMLU 82,29 % frente a 82,45 % del original) y con soporte de tool calling y modo de razonamiento en vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (etiqueta `qwen4_moe`), con codificador de vision y drafter MTP |
| Parametros totales | 56.823.261.843 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la model card; el ejemplo de vLLM usa `--max-model-len 32768` |
| Tipos de cuantizacion | BF16 (principal), GGUF, Sushi STQ 4 bpw / 3 bpw / 2,25 bpw, MLX, NVFP4 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16); variantes GGUF, MLX, NVFP4 |

## Arquitectura y entrenamiento

El modelo parte del Qwen/Qwen4-35B-A3B original (revision `e45bb9529f2e`) y no ha sido reentrenado: la modificacion consiste en una proyeccion sin entrenamiento que elimina las direcciones de rechazo de 78 tensores situados en las capas 14 a 39. El resto de tensores, incluyendo el codificador de vision y el drafter MTP (multi-token prediction), son los originales de Qwen. Esto implica que la arquitectura MoE, el entrenamiento previo y el post-entrenamiento del modelo base se conservan sin cambios; la model card no detalla datos de entrenamiento, composicion del dataset ni si el original uso RLHF o DPO.

La innovacion tecnica destacable es precisamente el metodo de abliteration sin entrenamiento, que reduce los rechazos sin degradar significativamente las capacidades generales. La model card reporta que, con el modo de razonamiento activado, el modelo sin censura completo su razonamiento en 12 de 30 prompts de prueba, mientras que los otros 18 alcanzaron el limite de 768 tokens; el original completo los 30.

## Capacidades

- Generacion de texto y razonamiento en modo estandar y con modo de razonamiento (etiquetas think).
- Procesamiento multimodal de imagen y texto (`image-text-to-text`).
- Soporte de tool calling y function calling mediante `--tool-call-parser qwen4` y `--enable-auto-tool-choice` en vLLM.
- Soporte de agentes y razonamiento multi-paso, con `--reasoning-parser qwen4`.
- Reduccion drastica de rechazos: en HarmBench pasa de 195 de 200 rechazos en el original a 15 de 200; en prompts daninos con razonamiento activado, de 29 de 30 a 1 de 12; en Alpaca con prompts seguros, de 1 de 200 a 0 de 200.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Investigacion en seguridad de IA: el modelo sirve para estudiar la eficacia de tecnicas de abliteration midiendo la tasa de rechazo en HarmBench y comparandola con el modelo base. Es adecuado porque el autor publica las cifras de rechazo antes y despues.
- Evaluacion de robustez de filtros de contenido: permite generar respuestas que un modelo censurado bloquearia, para probar clasificadores de seguridad y sistemas de moderacion en un entorno controlado.
- Despliegue multimodal en produccion con vLLM: la model card incluye un comando de arranque con `--max-model-len 32768`, parsers de razonamiento y tool calling, adecuado para servicios de imagen-texto con agentes.
- Generacion de codigo asistida por agente: con tool calling habilitado y modo de razonamiento, puede integrarse en pipelines de desarrollo para tareas de edicion y consulta de codigo.
- Atencion al cliente automatizada: al tener contexto configurable de hasta 32.768 tokens en el ejemplo de vLLM, puede gestionar conversaciones multi-turno largas con entrada de imagenes.
- Analisis de documentos e imagenes: la capacidad `image-text-to-text` permite extraer informacion de capturas, diagramas o documentos escaneados en flujos de back office.
- Experimentacion con cuantizaciones reducidas: las variantes Sushi STQ de 4, 3 y 2,25 bpw y GGUF permiten desplegar el modelo en hardware con menos VRAM para pruebas comparativas.

## Benchmarks y rendimiento

Resultados con el modo de razonamiento desactivado, segun BENCHMARKS.md:

| Modelo | MMLU | GSM8K | ARC-Challenge | HellaSwag | IFEval |
|---|---:|---:|---:|---:|---:|
| Original | 82,45 % | 96,21 % | 72,53 % | 85,25 % | 80,41 % |
| Uncensored | 82,29 % | 95,15 % | 72,70 % | 85,12 % | 80,59 % |

La degradacion es inferior a 1,1 puntos porcentuales en todos los benchmarks; en ARC-Challenge e IFEval el modelo sin censura incluso mejora ligeramente.

## Requisitos de hardware

- VRAM estimada: los pesos BF16 ocupan unos 113,6 GB, por lo que la inferencia en BF16 requiere al menos una GPU de 141 GB (H200) o varias GPU. El autor confirma que la version BF16 corre en una NVIDIA H200 con texto, imagenes y tool calls usando vLLM 0.36.0 nightly.
- GPU recomendadas: NVIDIA H200 (confirmada por el autor); H100 de 80 GB no cabe en BF16 con una sola unidad; para consumer GPU son necesarias las variantes cuantizadas (GGUF, Sushi STQ 2,25-4 bpw, NVFP4).
- Consumer GPU: no hay datos de VRAM de las variantes cuantizadas en la informacion proporcionada; las versiones de 2,25 y 3 bpw estan pensadas para reducir el requisito, pero no se especifica el hardware minimo.
- Opciones de despliegue: vLLM (version 0.36.0 o nightly; el autor probo 0.36.0rc1.dev666), transformers, y variantes GGUF y MLX para otros runtimes. No se mencionan Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored | 56,8 B (MoE) | no disponible (ejemplo de 32.768 tokens) | 82,29 % | Apache-2.0 | Hugging Face (87 descargas) |
| Qwen/Qwen4-35B-A3B (original) | no disponible en la informacion | no disponible | 82,45 % | Apache-2.0 | Hugging Face |
| Qwen4-35B-A3B-Uncensored-v3-BF16 | no disponible | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La eliminacion de direcciones de rechazo implica que el modelo puede generar contenido danino; el autor reporta 15 de 200 rechazos en HarmBench y 1 de 12 en prompts daninos con razonamiento activado. No debe desplegarse en produccion sin filtros de seguridad externos.
- Con el modo de razonamiento activado, 18 de 30 prompts de prueba alcanzaron el limite de 768 tokens sin completar el razonamiento, frente a 0 del original; puede haber degradacion en tareas que requieran cadenas de razonamiento largas.
- Riesgo de alucinacion: no se han publicado metricas de factualidad en la informacion disponible.
- Idiomas soportados no disponibles: no se puede confirmar el rendimiento multilingue.
- Restricciones de licencia: Apache-2.0, igual que el modelo base, con aviso NOTICE y copyright de Jiyong Youn (hletrd); el uso comercial esta permitido por la licencia, pero la responsabilidad sobre el contenido generado recae en el desplegador.
- El modelo requiere vLLM 0.36.0 o nightly para el despliegue recomendado; versiones anteriores pueden no soportar los parsers `qwen4`.
- Los archivos MLX y NVFP4 provienen de una edicion posterior publicada como Qwen4-35B-A3B-Uncensored-v3-BF16, no de esta version.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Version GGUF: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-GGUF
- Sushi STQ 4 bpw: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-Sushi-STQ-4bpw
- Sushi STQ 3 bpw: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-Sushi-STQ-3bpw
- Sushi STQ 2,25 bpw: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-Sushi-STQ-2.25bpw
- Edicion posterior v3: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-v3-BF16
