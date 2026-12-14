# Baekpica/Ling-3.2-flash-VQ-GGUF

## Resumen

Ling-3.2-flash-VQ-GGUF es una cuantización experimental de bajos bits del modelo Ling-3.2-flash de inclusionAI, un modelo de mezcla de expertos (MoE) de 560B parámetros totales con 25B activos, diseñado para caber en una única DGX Spark de 128 GB. Esta conversión, publicada por el usuario Baekpica, aplica una técnica propia de cuantización vectorial (hVQ) sobre los expertos enrutados, almacenándolos a 1,5 bits por peso, muy por debajo de los 4 bits habituales en GGUF.

El modelo base combina 63 capas de atención recurrente KDA (Kimi Delta Attention) con 9 capas de MLA con compuertas, además de una torre de visión de estilo Qwen3-VL que permite entrada de imagen y vídeo. Soporta hasta 1.048.576 tokens de contexto mediante YaRN (factor 4 sobre los 262.144 tokens nativos) y una capa MTP para decodificación especulativa. La licencia es MIT.

La relevancia de esta ficha radica en que demuestra la viabilidad de servir un modelo de casi 600B parámetros en hardware de consumo profesional (GB10) con contexto de un millón de tokens, a costa de una degradación notable de la calidad. Es material de investigación en cuantización, no un sustituto directo del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrida: 72 capas (63 KDA recurrentes + 9 MLA con compuertas), transformer con atención lineal y completa; torre de visión ViT estilo Qwen3-VL |
| Parametros totales | 574,7B en el modelo fuente (572,6B incluyendo MTP y visión); 15.694.332.224 parámetros declarados en metadatos del Hub para esta conversión |
| Parametros activos | Aproximadamente 25B (top-8 de 512 expertos enrutados en 4 de 8 grupos, más 1 experto compartido) |
| Longitud de contexto | 1.048.576 tokens con YaRN (factor 4, theta = 6.000.000); 262.144 sin YaRN; imagen y vídeo hasta 262.144 |
| Tipos de cuantizacion | GGUF con expertos enrutados a 1,5 bits/peso (VQ de 8 dimensiones, 12 bits por vector, K=4.096); cuerpo en Q4_K; visión y MTP en BF16/F16/F32 según tensor; FP8 en caché MLA |
| Idiomas soportados | Inglés (en), chino (zh), coreano (ko) |
| Licencia | MIT |
| Formato de pesos | GGUF (73 partes, 116,14 GB), safetensors en el modelo base; código personalizado |

## Arquitectura y entrenamiento

El modelo base Ling-3.2-flash emplea una arquitectura híbrida poco convencional: de sus 72 capas, 63 usan KDA (Kimi Delta Attention, un mecanismo recurrente con estado) y solo 9 usan MLA (Multi-head Latent Attention) con compuertas, distribuidas en las capas 7, 15, ..., 71, donde la atención es completa sobre un latente de 512 dimensiones. Las capas 0 a 3 tienen FFN densa y las capas 4 a 71 son MoE con 512 expertos enrutados (top-8 dentro de 4 de 8 grupos, router sigmoide con sesgo por experto) más un experto compartido. La dimensión oculta es 4.096 y la FFN de cada experto es 1.280, con vocabulario de 157.184 tokens. La capa 72 es una capa MTP (MLA con sus propios 512 expertos) destinada a decodificación especulativa.

La innovación de esta conversión concreta es la receta hVQ (hybrid Vector Quantization): cada experto enrutado se cuantiza con un codebook E4M3 de 12 bits compartido por capa, más una ganancia F16 por fila, lo que resulta en 1,5 bits de índice por peso. Los codebooks se calibran con Lloyd ponderado por importancia y los índices se asignan mediante realimentación de error por bloques de 8 columnas a través del segundo momento de la entrada de cada experto, con ganancias por mínimos cuadrados bajo la misma métrica. El cuerpo (proyecciones KDA y MLA, expertos compartidos, FFN densa, cabeza de salida) va en Q4_K con importancia de columna derivada de calibración. No se dispone de información sobre el dataset de entrenamiento del modelo base ni sobre si se aplicó RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento multi-paso, con modo de pensamiento (etiquetas think) y decodificación especulativa mediante la capa MTP.
- Entrada multimodal: imágenes y vídeo a través de la torre ViT (27 bloques, hidden 1.152, patch 16, patch temporal 2, fusión 2x2) y proyector de dos capas a 4.096.
- Contexto extremadamente largo: hasta 1.048.576 tokens en texto con YaRN.
- Capacidades multilingües limitadas a inglés, chino y coreano.
- Soporte de tool calling y function calling según las capacidades del modelo base (no detallado en la información disponible).
- Capacidad de agente y razonamiento multi-paso (no detallado en la información disponible).
- Caché MLA en FP8 (641 bytes por token y capa, 5,63 GiB a 1M tokens) y estado recurrente KDA de 276 MiB por secuencia independientemente del contexto.

## Casos de uso

- Investigación en cuantización extrema: servir un MoE de 560B a 1,5 bits por peso en una DGX Spark permite estudiar el límite práctico de la compresión vectorial y la realimentación de error en modelos de gran escala.
- Procesamiento de documentos largos en inglés, chino o coreano: con 1M tokens de contexto se pueden analizar contratos, informes o expedientes completos en una sola pasada, aunque con la advertencia de calidad degradada.
- Análisis de vídeo y imagen en local: la torre de visión en 0,85 GiB permite clasificar, describir o extraer información de material audiovisual sin enviar datos a la nube, útil en entornos con requisitos de privacidad.
- Prototipado de agentes con contexto masivo: la combinación de MTP para decodificación especulativa y 1M de contexto permite experimentar con pipelines de agentes que mantienen historiales muy largos.
- Evaluación comparativa de técnicas de cuantización: la receta hVQ frente a iVQ (release anterior de la misma línea) ofrece un banco de pruebas para medir el impacto de la realimentación de error en la calidad final.
- Despliegue en hardware de borde profesional: una única DGX Spark GB10 con 128 GB puede servir texto, imagen y vídeo, lo que resulta adecuado para demostraciones y entornos de laboratorio con espacio y presupuesto limitados.
- Docencia e investigación académica: al ser MIT y caber en hardware accesible, sirve para estudiar arquitecturas híbridas KDA/MLA y MoE con expertos cuantizados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card incluye mediciones de throughput de prefill y decode en DGX Spark (GB10) para contextos de 2K a 64K, pero los valores numéricos no están disponibles en el extracto proporcionado.

## Requisitos de hardware

- VRAM/almacenamiento: el release ocupa 116,14 GB en disco (cuerpo 104,56 GiB, MTP opcional 1,56 GiB, visión 0,85 GiB, embedding mapeado 1,20 GiB). Diseñado para una DGX Spark GB10 de 128 GB.
- GPU recomendadas: DGX Spark (GB10) es el objetivo declarado. No se documenta compatibilidad con A100, H100 ni RTX 4090; por tamaño, no cabe en GPU de consumo de 24 GB.
- Cabe en GPU de consumo: no, salvo configuraciones multi-GPU o con swap a SSD, no documentadas.
- Opciones de despliegue: runtime ds4-dfm-rs (PR #172 introduce soporte GB10, PR #174 las mediciones de diciembre). El formato GGUF sugiere compatibilidad con llama.cpp, pero no se confirma en la información disponible.
- Latencia y throughput: medidos en DGX Spark con chunks de prefill de 512 o 1.024 filas (suelo de 4 GiB) o de 4.096 filas (suelo de 2 GiB); los valores concretos no están disponibles en el extracto. El embedding se lee por filas desde SSD (8.192 bytes por token) y la visión se mapea desde SSD solo durante la codificación.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Ling-3.2-flash-VQ-GGUF (esta ficha) | 574,7B totales / ~25B activos, cuantizado a 116 GB | 1.048.576 (YaRN) | MIT | Hugging Face |
| Ling-3.2-flash (modelo base) | 574,7B totales / ~25B activos, FP8 574,7 GB | 262.144 nativo | MIT | Hugging Face |
| Ling-3.1-flash-1019-VQ-GGUF (release anterior, iVQ) | Similar, sin visión | No disponible | MIT | Hugging Face |

No se dispone de datos de benchmarks para comparar el rendimiento relativo entre estas variantes.

## Limitaciones y advertencias

- Cuantización experimental: los expertos enrutados (96% de los pesos) están a 1,5 bits por peso, lo que provoca fallos que el modelo fuente rara vez muestra: razonamiento en bucle, respuestas que nunca concluyen, texto roto a mitad de carácter (mostrado como �), cambio de idioma a mitad de palabra y respuestas en general más débiles.
- No es un sustituto directo del modelo fuente; es investigación exploratoria en cuantización.
- Los archivos pueden cambiar: la línea de conversiones sigue en investigación y cualquier archivo puede ser reemplazado por una nueva revisión. Para fijar una versión, descargar un commit concreto.
- Idiomas limitados a inglés, chino y coreano; no se documenta soporte de castellano.
- Riesgo de alucinación agravado por la cuantización de bajos bits.
- La caché MLA en FP8 y el estado recurrente KDA imponen requisitos de memoria específicos (5,63 GiB a 1M tokens más 276 MiB por secuencia).
- Aunque la licencia es MIT, el uso comercial de esta conversión concreta debe valorarse con cautela dada la degradación de calidad documentada.
- El modelo base tiene 574,7B parámetros; la cifra de 15.694.332.224 en metadatos del Hub no refleja el tamaño real y debe interpretarse como un artefacto del registro.

## Enlaces

- Hugging Face: https://huggingface.co/Baekpica/Ling-3.2-flash-VQ-GGUF
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.2-flash
- Commit del modelo base: https://huggingface.co/inclusionAI/Ling-3.2-flash/tree/e3042e5f03c61d012b1574a0956bb03b16f464fc
- Release anterior (iVQ): https://huggingface.co/Baekpica/Ling-3.1-flash-1019-VQ-GGUF
- Runtime ds4-dfm-rs: https://github.com/Baekpica/ds4-dfm-rs
- PR de soporte GB10: https://github.com/Baekpica/ds4-dfm-rs/pull/172
- PR de mediciones de rendimiento: https://github.com/Baekpica/ds4-dfm-rs/pull/174
- Tab de discusión: https://huggingface.co/Baekpica/Ling-3.2-flash-VQ-GGUF/discussions
