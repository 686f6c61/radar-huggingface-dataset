# byobChat/Hy4-flash-Q4_K-Q5_1-Basalt

## Resumen

Hy4-flash Q4_K-Q5_1-Basalt es una cuantización del modelo multimodal tencent/Hy4-flash, desarrollada por el usuario byobChat para el motor de inferencia Basalt. Se trata de una derivación no oficial del modelo original de Tencent, empaquetada en el formato propietario `.basalt` con el objetivo de reducir el peso del modelo (164 GB) manteniendo la mayor parte de la calidad del original. El modelo base es un transformer de tipo Mixture of Experts (MoE) con capacidad de procesamiento imagen-texto, orientado a tareas de razonamiento multimodal y generación de texto con contexto largo.

La relevancia de esta ficha radica en que el pack está optimizado para hardware Blackwell (RTX PRO 6000) y para el motor Basalt, con decodificación especulativa mediante un drafter DFly2 y soporte de contexto largo de hasta 262.144 tokens (requiriendo dos GPUs). El autor reporta métricas de calidad (KLD 0,168 y Top-1 87,31%) y velocidad (hasta 2.945 tokens/s en prefill con prompt de 16K, y 132-258 tokens/s en generación según el tipo de tarea) medidas sobre una única RTX PRO 6000.

El modelo conserva intactos los tensores densos en Q8_0, la cabeza de salida, la tabla Engram, el codificador visual y el tokenizador del pack original de jesdga; solo se reemplazan los expertos enrutados por cuantizaciones Q4_K y Q5_1. La licencia es la Tencent Hy License 1.0, basada en Apache 2.0 pero con términos comerciales adicionales en la sección 10.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) multimodal imagen-texto |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | hasta 262.144 tokens (con dos GPUs); en una GPU depende de `--max-context` |
| Tipos de cuantización | Q4_K (expertos gate/up y down en capas 1-12 y 36-41), Q5_1 (expertos down en capas 13-35), Q8_0 (tensores densos) |
| Idiomas soportados | no disponible |
| Licencia | Tencent Hy License 1.0 (basada en Apache 2.0 con términos comerciales adicionales en sección 10) |
| Formato de pesos | `.basalt` (formato propietario del motor Basalt) |

## Arquitectura y entrenamiento

El modelo base tencent/Hy4-flash es un transformer de tipo Mixture of Experts con capacidad multimodal imagen-texto. Esta cuantización concreta reemplaza únicamente los expertos enrutados del pack original de jesdga por cuantizaciones Q4_K y Q5_1, manteniendo el resto de componentes byte a byte: tensores densos en Q8_0, cabeza de salida, tabla Engram, codificador visual, drafter DFly2 y tokenizador. La calibración de los expertos gate/up se realizó con una imatrix propia de 98.000 tokens, mientras que los expertos down usan la imatrix de AtomicChat.

No se dispone de información sobre el número de tokens de entrenamiento del modelo base, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La innovación técnica destacable de este pack es la decodificación especulativa mediante el drafter DFly2, que acelera la generación, y la integración con el motor Basalt, que permite carga selectiva de expertos en RAM del sistema cuando no caben en VRAM.

## Capacidades

- Generación de texto y razonamiento multimodal: el pipeline es image-text-to-text, por lo que acepta imágenes y texto como entrada.
- Procesamiento de imágenes: funciona con el flag `--vision dynamic`, probado con imágenes sintéticas (formas, tablas, gráficos de barras y texto en ruido).
- Contexto largo: soporta prompts de hasta 254.895 tokens verificados con dos GPUs y `--max-context 262144`, con recuperación de códigos ocultos a distintas profundidades.
- Decodificación especulativa: integra el drafter DFly2 para acelerar la generación.
- Generación estructurada: el autor reporta velocidades específicas para tareas de tipo "structured" (258 tokens/s), lo que sugiere soporte para salidas con formato.
- No se dispone de información sobre tool calling, function calling, soporte de agentes, capacidades multilingües específicas ni modo thinking.

## Casos de uso

- Análisis de documentos con imágenes: el modelo puede procesar capturas de tablas, gráficos y texto en imágenes junto con instrucciones textuales, adecuado para extracción de datos de informes escaneados o dashboards.
- Procesamiento de contexto largo en dos GPUs: con 262.144 tokens de ventana, permite analizar libros completos, expedientes o bases de código extensas en una sola pasada, siempre que se disponga de dos RTX PRO 6000.
- Generación de texto asistida por imagen: útil para descripción de contenido visual, resumen de figuras técnicas o generación de documentación a partir de diagramas.
- Inferencia de alta velocidad en hardware Blackwell: con 2.945 tokens/s en prefill para prompts de 16K, es adecuado para aplicaciones interactivas que requieren baja latencia en la fase de prefill.
- Tareas de generación estructurada: la velocidad reportada en modo "structured" (258 tokens/s) lo hace viable para pipelines que producen JSON, tablas o formatos reglados.
- Investigación y evaluación de cuantizaciones: al ser un pack experimental con métricas KLD y Top-1 publicadas, sirve para estudiar el impacto de distintas estrategias de cuantización (Q4_K/Q5_1 frente a NVFP4) en modelos MoE multimodales.
- Despliegue en servidor con el motor Basalt: mediante `bin/basalt serve`, se puede exponer el modelo como servicio con gestión dinámica de visión y contexto configurable.

## Benchmarks y rendimiento

Calidad (wikitext-2, dos RTX PRO 6000, referencia `hy4flash-bf16-base.kld`):

| Pack | KLD | Top-1 |
|---|---|---|
| byobChat Q4_K / Q5_1 | 0,168 | 87,31% |
| byobChat NVFP4 GPTQ | 0,196 | 86,51% |
| jesdga NVFP4 | 0,207 | 86,17% |

Velocidad (una RTX PRO 6000 Blackwell, tokens/s, decodificación DFly2 activada):

| Pack | Prompt 16K | Chat | Structured | Prose |
|---|---|---|---|---|
| byobChat Q4_K / Q5_1 | 2.945 | 160 | 258 | 132 |
| byobChat NVFP4 GPTQ | 3.519 | 163 | 268 | 137 |
| jesdga NVFP4 | 3.552 | 158 | 272 | 136 |

Contexto largo con dos GPUs: prompt de 254.895 tokens con cinco códigos ocultos a profundidades del 5-95%, los cinco recuperados, a 2.871 tokens/s de prefill.

## Requisitos de hardware

- VRAM estimada: el archivo pesa 164 GB; con dos GPUs se reparte la carga. En una RTX PRO 6000 de 96 GB, a 32K de contexto aproximadamente 1 GiB de expertos reside en RAM del sistema.
- GPU recomendadas: RTX PRO 6000 Blackwell (probada); no se han probado otras GPUs.
- Cabe en consumer GPU: no disponible; el tamaño de 164 GB y los requisitos de memoria lo sitúan fuera del rango de GPUs de consumo convencionales.
- Opciones de despliegue: motor Basalt (versión 0.5.6, commit 9e184fd88), mediante `bin/basalt serve` con flags `--vision dynamic`, `--gpu 0,1` y `--max-context`.
- Latencia y throughput: prefill de 2.945-3.048 tokens/s con prompts de 16K-59K en una GPU; generación de 132-258 tokens/s según tipo de tarea; 2.871 tokens/s de prefill con 255K tokens en dos GPUs.
- Limitaciones de memoria en una GPU: prompts de 59.652 tokens funcionan con `--max-context 65536`, pero fallan con `--max-context 131072`; prompts de 125.006 y 254.895 tokens provocan out-of-memory o crash del motor (`prefill mmq: quantize: an illegal memory access`) incluso con `--kv fp8` y reservas de 8, 16 o 24 GiB.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Calidad (KLD / Top-1) | Velocidad chat (t/s) | Licencia | Formato |
|---|---|---|---|---|---|---|
| byobChat Q4_K / Q5_1 | no disponible | 262.144 (2 GPUs) | 0,168 / 87,31% | 160 | Tencent Hy License 1.0 | `.basalt` |
| byobChat NVFP4 GPTQ | no disponible | no disponible | 0,196 / 86,51% | 163 | Tencent Hy License 1.0 | `.basalt` |
| jesdga NVFP4 | no disponible | no disponible | 0,207 / 86,17% | 158 | Tencent Hy License 1.0 | `.basalt` |

No se dispone de información sobre otros modelos comparables de la misma categoría (MoE multimodal con contexto largo) en la documentación proporcionada.

## Limitaciones y advertencias

- Es una derivación no oficial de Tencent: no es un lanzamiento oficial y el autor no está afiliado a Tencent.
- Licencia Tencent Hy License 1.0: basada en Apache 2.0 pero con términos comerciales adicionales en la sección 10; es necesario revisar el archivo LICENSE antes de un uso comercial.
- El formato `.basalt` es propietario del motor Basalt; no es compatible con vLLM, llama.cpp, Ollama ni TGI de forma directa.
- Limitación de contexto en una sola GPU: por encima de ciertos umbrales se produce out-of-memory o crash del motor, incluso con cuantización de KV en fp8; se recomiendan dos GPUs para contexto largo.
- Solo probado en RTX PRO 6000 Blackwell; no hay datos sobre otras GPUs.
- No se han probado prompts por encima de 262K tokens.
- No se dispone de información sobre sesgos, tasas de alucinación, cobertura idiomática ni evaluación en benchmarks estándar (MMLU, HumanEval, GSM8K).
- Las métricas de calidad (KLD, Top-1) usan wikitext-2 y no son comparables con las de las tarjetas GGUF del mismo autor, que emplean otros textos.
- El rendimiento en generación es modesto (132-160 tokens/s en prosa y chat) en comparación con el prefill, lo que puede limitar aplicaciones de conversación de alta demanda.

## Enlaces

- Hugging Face: https://huggingface.co/byobChat/Hy4-flash-Q4_K-Q5_1-Basalt
- Modelo base: https://huggingface.co/tencent/Hy4-flash
- Pack original de jesdga: https://huggingface.co/jesdga/Hy4-flash-Basalt
- Motor Basalt: https://github.com/jesdga95/basalt
