# atakans/Qwen4-35B-A3B-NVFP4

## Resumen

Qwen4-35B-A3B-NVFP4 es una compilación cuantizada del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario atakans. Se trata de una conversión a NVFP4 (FP4 E2M1 con escalas FP8 E4M3 por bloque de 16 valores) realizada con NVIDIA ModelOpt 0.48.0 a partir de los pesos BF16 originales. El objetivo es reducir el peso en disco de 114 GB (BF16) a 36 GB, manteniendo intactas en BF16 todas las partes sensibles del modelo: atención, Gated DeltaNet, routers, expertos compartidos, embeddings, codificador de visión y capa MTP.

El modelo base es un transformer híbrido con mezcla de expertos (MoE) y codificador de visión: 35B parámetros totales con 3B activos por token, más una tabla de embeddings n-gram de 20B parámetros y una capa MTP de 2B. La arquitectura alterna bloques de Gated DeltaNet con atención dispersa Qwen Sparse Attention, con 256 expertos enrutados (8 activos más 1 compartido) y 1.048.576 tokens de contexto nativo.

La relevancia de esta compilación es práctica: permite servir un modelo de 40B parámetros efectivos en hardware de gama alta de consumo profesional, como una única NVIDIA DGX Spark (GB10), con velocidades de decodificación medidas entre 45 y 57 tok/s y calidad prácticamente indistinguible del FP8 de referencia en las pruebas publicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE: Gated DeltaNet + Qwen Sparse Attention, 40 capas, 4 ramas de residuales con compuerta |
| Parametros totales | 39.858.509.680 (39,86B) según safetensors; 35B en el modelo base más 20B de tabla n-gram y 2B de capa MTP |
| Parametros activos | 3B por token (8 expertos enrutados de 256 + 1 compartido) |
| Longitud de contexto | 1.048.576 tokens nativo (en el despliegue medido se limita a 131.072) |
| Tipos de cuantizacion | NVFP4 W4A4 en expertos enrutados (FP4 E2M1, escala FP8 E4M3 por 16 valores); NVFP4 en tabla n-gram; resto en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (transformers); requiere `trust_remote_code=True` |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer causal con codificador de visión. Su columna vertebral alterna bloques de Gated DeltaNet (atención lineal con estado recurrente) y bloques de Qwen Sparse Attention, que leen 2.048 tokens seleccionados por paso mediante un indexador, lo que mantiene estable la velocidad de decodificación independientemente de la longitud del contexto. La capa MoE tiene 256 expertos enrutados con 8 activos y 1 compartido por token, y los residuales se organizan en cuatro ramas con compuerta. Incorpora además una tabla de embeddings n-gram (PLE) de 20B parámetros en la capa 2 y una capa MTP (multi-token prediction) de 2B que actúa como borrador especulativo.

La compilación NVFP4 no reentrena ni modifica la calidad del modelo base: solo cuantiza los expertos enrutados y la tabla n-gram, dejando en BF16 el resto. La calibración se hizo con 512 muestras de 2.048 tokens, renderizadas con la plantilla de chat del modelo, extraídas de seis conjuntos post-entrenamiento de NVIDIA (ciencia, programación competitiva, agentes, matemáticas, SWE y multilingüe); es la mezcla `nemotron-post-training-v3` sin el conjunto de instrucciones de chat, ya retirado del Hub. El proceso se ejecutó en 2× NVIDIA RTX PRO 6000 Blackwell (96 GB cada una) y tardó 57 minutos. Los expertos comparten una escala global por proyección gate/up, como esperan los kernels MoE fusionados. La capa MTP permanece en BF16 para funcionar como borrador especulativo.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento configurable en cuatro niveles: `xhigh`, `high`, `low` y `off` (por defecto `high`).
- Comprensión de imágenes mediante el codificador de visión (pipeline `image-text-to-text`).
- Generación de código y matemáticas, con soporte para calibración específica en SWE y programación competitiva.
- Tool calling y function calling: el despliegue de referencia activa `--enable-auto-tool-choice` con parser `qwen4`.
- Razonamiento agéntico multi-paso, con parser de razonamiento dedicado (`--reasoning-parser qwen4`).
- Decodificación especulativa mediante la capa MTP (configuración `mtp` con 1 token especulativo).
- Capacidades multilingües: la calibración incluye un conjunto multilingüe, aunque no se detallan los idiomas soportados.
- Contexto largo nativo de hasta 1.048.576 tokens, con atención dispersa que evita la degradación de velocidad en contextos extensos.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 1M tokens, lo que permite mantener historiales completos de cliente sin truncar; el modo de pensamiento `low` u `off` reduce latencia en respuestas rutinarias.
- Generación de código en producción: con tool calling y parser de razonamiento dedicado, se integra en pipelines de CI/CD para revisión de código, generación de tests y corrección automática de errores, apoyándose en la calibración sobre conjuntos SWE.
- Análisis de documentos largos con imágenes: al combinar el codificador de visión con contexto de 1M tokens, puede procesar informes escaneados, capturas de pantalla y texto extenso en una sola pasada.
- Agentes autónomos multi-paso: la capa MTP como borrador especulativo y el soporte de tool calling lo hacen adecuado para bucles agénticos donde la latencia de decodificación importa; los 45-48 tok/s medidos a 128K tokens son suficientes para interacción fluida.
- Despliegue en hardware de borde profesional: con 36 GB en disco y 39 GiB de memoria libre tras el arranque en una DGX Spark, es viable ejecutar el modelo en una estación de trabajo compacta con aceleración Blackwell.
- Asistencia a la investigación científica: la calibración incluye conjuntos de ciencia y matemáticas, y GPQA Diamond ronda el 73%, lo que lo hace útil para preguntas técnicas de nivel experto con verificación humana.
- Procesamiento por lotes de reescritura y resumen: las velocidades medidas (55 tok/s en reescritura) y la lectura de prompt de ~4.150 tok/s permiten procesar grandes volúmenes de texto en pipelines offline.

## Benchmarks y rendimiento

Resultados medidos en una única DGX Spark (GB10), modo de pensamiento desactivado, 16K tokens por respuesta, comparando con el FP8 de Qwen:

| Benchmark | Qwen FP8 | Esta compilación |
|---|---|---|
| GPQA Diamond (198) | 74,7% (IC 95%: 68,3-80,3) | 72,7% (IC 95%: 66,1-78,5) |
| IFEval (541 prompts) | 81,0% (IC 95%: 77,4-84,0) | 81,1% (IC 95%: 77,6-84,2) |

Velocidad de decodificación (tok/s, un usuario, pensamiento desactivado, temperatura 0, 300 tokens, mejor de 3):

| Prompt | Qwen FP8 | Esta compilación |
|---|---|---|
| JSON | 49,5 | 56,8 |
| Código | 47,9 | 54,2 |
| Reescritura | 48,0 | 55,0 |
| Explicación | 46,5 | 51,6 |
| Relato | 38,9 | 45,1 |

Con prompt largo, tok/s tras 32K / 64K / 128K tokens: 41 / 42 / 41 para FP8 y 45 / 46 / 48 para esta compilación. Lectura de prompt: ~4.150 tok/s frente a ~3.560 tok/s del FP8. Los intervalos de confianza de GPQA e IFEval se solapan, por lo que las diferencias de calidad no son estadísticamente significativas.

## Requisitos de hardware

- Peso en disco: 36 GB (frente a 60 GB del FP8 y 114 GB del BF16).
- VRAM estimada: el despliegue medido en una DGX Spark (GB10, 128 GB de memoria unificada) deja 39 GiB libres tras el arranque con `--gpu-memory-utilization 0.62` y `--max-model-len 131072`, lo que sugiere que el modelo cabe holgadamente en configuraciones de 48-64 GB de memoria.
- GPU recomendadas: NVIDIA DGX Spark (GB10) es la plataforma de referencia medida; también son compatibles GPUs Blackwell profesionales (RTX PRO 6000, usadas para la calibración) y, en general, cualquier GPU con soporte NVFP4 y suficiente memoria.
- GPU de consumo: no se han publicado mediciones en GPUs de consumo tipo RTX 4090; la viabilidad depende del soporte de NVFP4 y de la memoria disponible (36 GB de pesos más caché KV).
- Opciones de despliegue: imagen `vllm/vllm-openai:qwen4` (requerida, con digest fijado); el modelo usa `trust_remote_code=True`. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: arranque en ~150 s; decodificación de 45-57 tok/s según prompt; lectura de prompt de ~4.150 tok/s; atención dispersa mantiene la velocidad estable en contextos de 32K a 128K tokens.
- Opción de offload: `--engram-config '{"disk_offload":true}'` lee la tabla n-gram desde disco en lugar de mantenerla en memoria de GPU, liberando espacio para la caché KV.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Tamaño en disco |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (BF16) | 35B (3B activos) | 1.048.576 | BF16 | Apache-2.0 | 114 GB |
| Qwen4-35B-A3B-FP8 | 35B (3B activos) | 1.048.576 | FP8 | Apache-2.0 | 60 GB |
| **Esta compilación (NVFP4)** | 39,86B (3B activos) | 1.048.576 | NVFP4 + BF16 | Apache-2.0 | 36 GB |
| atakans/Qwen4-35B-A3B-NVFP4A16 | 35B (3B activos) | no disponible | NVFP4 W4A16 | no disponible | no disponible |

Frente a las alternativas de la misma familia, esta compilación ofrece el menor tamaño en disco y la mayor velocidad de decodificación en la DGX Spark, con calidad estadísticamente equivalente al FP8 en GPQA Diamond e IFEval. La variante NVFP4A16 del mismo autor es una build weight-only (W4A16) que no cuantiza activaciones; no se han publicado sus mediciones.

## Limitaciones y advertencias

- Solo se han publicado benchmarks de GPQA Diamond e IFEval; no hay datos de MMLU, HumanEval, GSM8K ni otras tareas estándar en la información disponible.
- Los idiomas soportados no están documentados; la calibración incluye un conjunto multilingüe, pero no se especifica qué lenguas cubre ni con qué calidad.
- La cuantización NVFP4 de los expertos enrutados puede introducir degradaciones no detectadas por los dos benchmarks publicados; conviene validar en el dominio de uso concreto antes de producción.
- El despliegue requiere la imagen específica `vllm/vllm-openai:qwen4` y `trust_remote_code=True`; no se garantiza compatibilidad con otras herramientas de inferencia.
- La tabla n-gram de 20B parámetros y la capa MTP añaden complejidad operativa: el offload a disco de la tabla es necesario para liberar memoria en configuraciones ajustadas.
- Riesgo de alucinación inherente a los modelos generativos; no se han publicado evaluaciones de factualidad ni de sesgos.
- Aunque la licencia es Apache-2.0, conviene revisar las condiciones del modelo base Qwen4-35B-A3B por si imponen restricciones adicionales de uso comercial.
- El modelo tiene 112 descargas y 0 likes en el momento de la consulta: es una compilación reciente con poca validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/atakans/Qwen4-35B-A3B-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante FP8 del base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Variante W4A16 del mismo autor: https://huggingface.co/atakans/Qwen4-35B-A3B-NVFP4A16
