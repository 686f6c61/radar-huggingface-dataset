# EspenJD/Ripple-65B-Preview-MXFP8-GPTQ

## Resumen

Ripple-65B-Preview-MXFP8-GPTQ es una compilación cuantizada del modelo base ricursiveAI/Ripple-65B-Preview, publicada por el usuario EspenJD en Hugging Face. El modelo original es un transformer denso de aproximadamente 64.800 millones de parámetros (64.782.689.360 según los pesos en safetensors) orientado a generación de texto conversacional y entrenado sobre una mezcla de datasets SFT y de preentrenamiento de NVIDIA Nemotron. Esta versión concreta aplica cuantización MXFP8 (FP8 E4M3 con escalas de potencia de dos por bloque de 32 elementos) combinada con GPTQ secuencial, con el objetivo de reducir el peso de 129,6 GB en BF16 a 67,8 GB, permitiendo su despliegue en una única GPU de 96 GB.

La motivación principal es práctica: el modelo original en BF16 requiere dos GPUs RTX PRO 6000 de 96 GB, mientras que esta build cabe en una sola. El autor reporta una divergencia KL media frente al original BF16 de 0,00275 en el split de test, con una concordancia top-1 del 98,76%. No es una cuantización sin pérdida, pero el uso de GPTQ sobre la rejilla fija de MXFP8 reduce a menos de la mitad la divergencia KL del redondeo directo.

Es relevante para desarrolladores e investigadores que necesiten ejecutar un modelo de 65B en hardware de una sola GPU sin renunciar a una fidelidad cercana a BF16, aunque con las cautelas propias de una cuantización de 8 bits y de un modelo base del que se dispone de información pública limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (no se especifica variante concreta en la información disponible) |
| Parametros totales | 64.782.689.360 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP8 (FP8 E4M3 con escala UE8M0 por bloque de 32 elementos) + GPTQ; embeddings, lm_head, normas y pesos de value-residual en BF16; KV cache en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (layout NVIDIA ModelOpt: `X.weight` F8_E4M3, `X.weight_scale` U8) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 80 capas con 640 proyecciones en el decodificador (q, k, v, g, o, gate, up, down por capa), según se deduce de la descripción de la cuantización. La model card menciona pesos de value-residual (`value_res_lambda`), lo que sugiere una variante arquitectónica con conexiones residuales sobre el valor, aunque no se detalla la arquitectura completa ni innovaciones como atención lineal o decodificación especulativa. No se dispone de información sobre el número de tokens de entrenamiento ni sobre si hubo RLHF o DPO.

Los datos de entrenamiento del modelo base, según los tags del repositorio, incluyen varios conjuntos de NVIDIA Nemotron: SFT Agentic v2, SFT Competitive Programming v2, SFT Instruction-Following-Chat v3, SFT Science v2, SFT Multilingual v2 y una muestra del dataset de preentrenamiento. La calibración de esta build GPTQ usó 180 secuencias (12 por cada uno de 15 dominios) de 2.048 tokens cada una, renderizadas con la plantilla de chat propia de Ripple. El proceso GPTQ es secuencial por capas, con activaciones de calibración propagadas a través de las capas ya cuantizadas, Hessianos por entrada compartida, damping del 1% y bloques de 128 columnas.

## Capacidades

- Generación de texto conversacional y de instrucciones, según el pipeline declarado (text-generation) y los datasets SFT de instrucciones y chat.
- Razonamiento científico y matemático, a partir de los datasets SFT Science y SFT Math empleados en el entrenamiento del modelo base.
- Programación competitiva y generación de código, según el dataset SFT Competitive Programming.
- Capacidades agénticas y de tool calling, según el dataset SFT Agentic y los dominios de calibración (tool calling, search agent, interactive agent).
- Soporte multilingüe, con dominios de calibración específicos en japonés y coreano y un dataset SFT Multilingual.
- Generación de SQL a partir de texto (text-to-SQL), incluido como dominio de calibración.
- No se dispone de información sobre modo thinking, visión o audio.

## Casos de uso

- Asistente conversacional multi-turno: el modelo puede mantener diálogos con instrucciones complejas gracias a su entrenamiento en SFT Instruction-Following-Chat, desplegado en una sola GPU de 96 GB.
- Generación de código en producción: adecuado para pipelines de generación y revisión de código, dado el entrenamiento en programación competitiva y su soporte de tool calling.
- Agentes autónomos con búsqueda e interacción: los dominios de calibración de search agent e interactive agent indican capacidad para razonamiento multi-paso y uso de herramientas.
- Traducción y atención al cliente en japonés y coreano: el modelo base incluye datos multilingües y dominios de calibración en estos idiomas.
- Generación de consultas SQL: útil en herramientas de análisis de datos donde el usuario describe en lenguaje natural la consulta deseada.
- Razonamiento científico y resolución de problemas de matemáticas: aplicable en entornos educativos o de asistencia a la investigación, dado el entrenamiento en SFT Science y SFT Math.
- Despliegue en infraestructura de una sola GPU: al reducir el peso a 67,8 GB, permite servir el modelo en una RTX PRO 6000 de 96 GB, abaratando costes frente a la versión BF16 de dos GPUs.

## Benchmarks y rendimiento

La model card reporta métricas de fidelidad de la cuantización frente al original BF16, no benchmarks de tareas estándar (MMLU, HumanEval, GSM8K). Se presentan a continuación los datos de divergencia KL disponibles.

Split de test (120 secuencias, 245.640 posiciones):

| Build | KLD media | IC 95% | Mediana | p99 | Concordancia top-1 |
|---|---|---|---|---|---|
| MXFP8 redondeo directo | 0,00614 | [0,00502; 0,00733] | 0,00032 | 0,07358 | 98,19% |
| MXFP8 GPTQ, 128 secuencias | 0,00266 | [0,00216; 0,00320] | 0,00013 | 0,02728 | 98,82% |
| MXFP8 GPTQ, 180 secuencias (esta build) | 0,00275 | [0,00218; 0,00343] | 0,00012 | 0,02910 | 98,76% |

Split de desarrollo (60 secuencias):

| Build | KLD media | IC 95% | Concordancia top-1 |
|---|---|---|---|
| MXFP8 redondeo directo | 0,00589 | [0,00434; 0,00764] | 98,29% |
| MXFP8 redondeo + búsqueda de escala | 0,00594 | [0,00438; 0,00767] | 98,28% |
| MXFP8 GPTQ, 128 secuencias | 0,00285 | [0,00201; 0,00382] | 98,84% |
| MXFP8 GPTQ, 180 secuencias | 0,00280 | [0,00188; 0,00404] | 98,89% |

En seis benchmarks comparados contra el original BF16, el autor indica que ninguna diferencia es significativa, pero solo tres se consideran equivalentes; MMLU-Pro, GPQA Diamond e IFBench son inconclusos, e IFBench se inclina hacia BF16 por 2,7 puntos. No se ejecutaron benchmarks de código, agentes, seguridad ni contexto largo. No se han publicado resultados de benchmarks de tareas estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada: 67,8 GB para los pesos cuantizados, más el KV cache en BF16 y las activaciones; se recomienda una GPU de 96 GB para margen operativo.
- GPU recomendadas: NVIDIA RTX PRO 6000 (96 GB), A100 80 GB (ajustado), H100 80 GB (ajustado), H200 141 GB.
- No cabe en GPUs de consumo (RTX 4090 de 24 GB, RTX 5090 de 32 GB) sin cuantización adicional o descarga a CPU.
- Opciones de despliegue: transformers con soporte ModelOpt; el autor menciona NVIDIA Flare para kernels MXFP8. No se confirma soporte de vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ripple-65B-Preview-MXFP8-GPTQ | 64,8B | no disponible | MXFP8 + GPTQ | Apache 2.0 | Hugging Face |
| Ripple-65B-Preview (BF16) | 64,8B | no disponible | BF16 | Apache 2.0 | Hugging Face |
| Alternativas de ~65B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables de la misma categoría en los datos proporcionados.

## Limitaciones y advertencias

- La cuantización no es sin pérdida: la divergencia KL media de 0,00275 y la concordancia top-1 del 98,76% implican que aproximadamente un 1,24% de los tokens predichos difieren del original BF16.
- MMLU-Pro, GPQA Diamond e IFBench resultan inconclusos en la comparación, e IFBench se inclina hacia BF16 por 2,7 puntos; el rendimiento en estas tareas puede degradarse ligeramente.
- No se ejecutaron benchmarks de código, agentes, seguridad ni contexto largo, por lo que el comportamiento en esos dominios no está verificado.
- Riesgo de alucinación inherente a modelos de lenguaje de este tamaño; no se reportan evaluaciones de seguridad o sesgo.
- Idiomas soportados no documentados formalmente; aunque hay datos multilingües, la cobertura real es incierta.
- Longitud de contexto no disponible, lo que impide garantizar su uso en tareas de contexto largo.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y los datasets de entrenamiento pueden tener condiciones adicionales no detalladas.
- El repositorio tiene muy pocas descargas (138) y ningún like, lo que sugiere poca validación comunitaria.
- Requiere hardware de gama alta (96 GB de VRAM) y soporte de kernels MXFP8, lo que limita su portabilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EspenJD/Ripple-65B-Preview-MXFP8-GPTQ
- Modelo base: https://huggingface.co/ricursiveAI/Ripple-65B-Preview
- Método KLD de Local Inference Lab: https://github.com/local-inference-lab/rtx6kpro/tree/master/kld
- Paper MXFP8 (OCP): https://arxiv.org/abs/2210.17323
- Paper GPTQ: https://arxiv.org/abs/2210.17323 (referencia de GPTQ en los tags; verificar correspondencia exacta)
- Papers adicionales referenciados en los tags: arxiv:2602.06036, arxiv:2110.14168, arxiv:2406.01574, arxiv:2311.12022 (no se detalla su contenido en la información disponible)
