# at8888888/Bilge-9B-Asinh-6bit

## Resumen

Bilge-9B-Asinh-6bit es una cuantizacion de solo pesos (weight-only) en formato personalizado de 6 bits del modelo base Bilge-9B-base, desarrollado por TÜBİTAK BİLGEM (el instituto de investigacion tecnologica dependiente del gobierno turco). La cuantizacion la firma el usuario at8888888 y su proposito es reducir el modelo original de 9.030 millones de parametros (BF16) hasta un unico archivo Safetensors empaquetado de 7,06 GB, de modo que pueda ejecutarse en una GPU consumer de 8 GB como la RTX 2080. El modelo base pertenece a la familia Qwen3, segun la etiqueta `qwen3` de la model card.

La innovacion tecnica principal es el uso de una cuantizacion asinh (seno hiperbolico inverso) con un codebook de 64 niveles ajustado por matriz, en lugar de una cuantizacion uniforme. Cada grupo de 64 pesos comparte un factor de escala FP16 y cuatro indices de 6 bits se empaquetan en tres bytes. El autor incluye kernels CUDA fusionados para descomprimir los tiles activos en registros y memoria compartida, y afirma que los pesos de origen coinciden byte a byte (SHA-256) con los publicados por el editor original.

La relevancia actual reside en que demuestra que un modelo de ~9B puede servirse en hardware modesto con una perdida de precision muy contenida: la media de cuatro tareas en turco cae solo 0,35 puntos porcentuales respecto a BF16 (56,21% frente a 55,86%). La licencia es la Bilge Community License 1.0, especifica del editor, y el modelo esta orientado exclusivamente al turco y a la generacion de texto (completion), sin ajuste de instrucciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only de la familia Qwen3 (segun etiqueta `qwen3`); detalles de capas y atencion no disponibles |
| Parametros totales | 9.030 millones |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Asinh 6 bits con codebook de 64 niveles por matriz, escala FP16 compartida por grupos de 64 pesos; pesos 1D en precision original; incluye control Uniform-6 |
| Idiomas soportados | Turco (tr) |
| Licencia | Bilge Community License 1.0 (bilge-community-1.0) |
| Formato de pesos | Safetensors empaquetado en formato personalizado (custom-format, 6 bits); requiere loader propio y kernel CUDA compilado |

## Arquitectura y entrenamiento

El modelo base Bilge-9B-base es un transformer decoder-only de 9.030 millones de parametros, presumiblemente derivado de la familia Qwen3 (la model card de la cuantizacion incluye la etiqueta `qwen3`), orientado a la generacion de texto en turco. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; la model card de la cuantizacion no detalla el proceso de entrenamiento del modelo base.

La contribucion tecnica de esta version es la cuantizacion. Cada matriz de pesos recibe un codebook asinh de 64 niveles ajustado especificamente a su distribucion, lo que permite representar pesos con colas pesadas mejor que una cuantizacion uniforme. Los grupos de 64 pesos comparten una escala FP16 y los indices de 6 bits se empaquetan cuatro en tres bytes. Los kernels CUDA fusionados (`packed_sm75.cu`, compilado con `-arch=sm_75`) descomprimen los tiles activos en registros y memoria compartida, y la busqueda de embeddings transfiere desde el host unicamente las filas empaquetadas seleccionadas. El autor verifica la procedencia mediante SHA-256 del Safetensors original (`4143d31e...`) y la revision del modelo base (`80a1afcd...`).

## Capacidades

- Generacion de texto por completion: el modelo es una base sin ajuste de instrucciones, por lo que espera prompts de texto plano y continua la secuencia.
- Razonamiento y conocimiento general en turco, segun los resultados en ARC-Challenge-TR y HellaSwag-TR.
- Razonamiento matematico basico en turco (GSM8K-TR), con resultados limitados (12,21%).
- Razonamiento fisico y sentido comun (PIQA-TR).
- Capacidades multilingues: limitadas al turco segun la model card; no se declaran otros idiomas.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades especiales (vision, audio, modo thinking): no disponibles.
- Inferencia en GPU consumer de 8 GB gracias al formato empaquetado de 6 bits.

## Casos de uso

- Autocompletado y continuacion de texto en turco: el modelo esta disenado para completion de texto plano, por lo que encaja en editores, generadores de documentos o sistemas de sugerencia de redaccion en turco con un coste de hardware minimo.
- Despliegue en estaciones de trabajo con GPU de 8 GB: permite ejecutar un modelo de 9B en una RTX 2080 o equivalente, util para prototipado e investigacion local sin acceso a clusters.
- Evaluacion comparativa de tecnicas de cuantizacion: sirve como referencia practica para medir el impacto de la cuantizacion asinh frente a BF16 y uniforme en tareas turcas, con resultados publicados por tarea.
- Generacion de texto en entornos con restricciones de memoria: el archivo unico de 7,06 GB y el consumo pico de 6,21 GiB permiten servir el modelo en dispositivos con VRAM ajustada.
- Investigacion sobre formatos de pesos personalizados: el codigo de carga y los kernels CUDA incluidos sirven de base para estudiar decodificacion de codebooks y empaquetado de 6 bits.
- Fine-tuning o evaluacion posterior del modelo base: al conservar el tokenizer original y los pesos 1D en precision original, puede usarse como punto de partida en flujos de investigacion sobre modelos turcos.
- Tareas de clasificacion por verosimilitud de etiquetas: los benchmarks de opcion multiple se resuelven con probabilidad de etiqueta, por lo que el modelo puede emplearse en evaluacion zero-shot de preguntas de opcion multiple en turco.

## Benchmarks y rendimiento

Resultados publicados por el autor de la cuantizacion sobre las particiones completas de evaluacion de TÜBİTAK, con los mismos prompts para BF16 y Asinh-6:

| Benchmark | Items | BF16 | Asinh-6 |
|---|---:|---:|---:|
| ARC-Challenge-TR | 1.172 | 72,61% | 71,16% |
| GSM8K-TR | 1.319 | 12,28% | 12,21% |
| HellaSwag-TR | 1.554 | 68,08% | 67,89% |
| PIQA-TR | 1.838 | 71,87% | 72,20% |
| Media de cuatro tareas | 5.883 | 56,21% | 55,86% |

Las tareas de opcion multiple usan verosimilitud de etiqueta zero-shot; GSM8K-TR usa cinco ejemplos de entrenamiento, respuestas numericas directas, decodificacion greedy y limite de 16 tokens. Son mediciones locales del autor; TÜBİTAK publica sus propias puntuaciones por separado.

Rendimiento en RTX 2080 (batch 1, 128 tokens de prompt en turco, ocho pasos de decodificacion con cache, medianas tras calentamiento de tres ensayos):

| Pesos y ejecutor | Tokens/s de prompt | Tokens/s de decodificacion |
|---|---:|---:|
| BF16, llama.cpp con 15 capas en GPU y offload a CPU | 7,43 | 2,77 |
| Uniform-6, control mas rapido medido por etapa | 561,09 | 23,67 |
| Asinh-6, CUDA fusionado | 534,60 | 24,05 |

Asinh-6 uso 6,21 GiB de asignaciones pico de PyTorch en GPU durante la medicion.

## Requisitos de hardware

- VRAM estimada: aproximadamente 6,21 GiB de asignaciones pico en GPU para Asinh-6 en el ensayo de rendimiento; el archivo de pesos ocupa 7,06 GB en disco.
- GPU probada: NVIDIA RTX 2080 de 8 GB (arquitectura Turing, `sm_75`) con Linux, PyTorch 2.9.1, Transformers 5.15.1 y CUDA 13.1.
- Cabe en GPU consumer de 8 GB; no se han publicado pruebas en otras GPU, por lo que el soporte en tarjetas con `sm_80` o superior requeriria recompilar el kernel con la arquitectura correspondiente.
- Opciones de despliegue: loader propio incluido en el repositorio (`generate_packed.py`) con kernel CUDA compilado; el control Uniform-6 se midio con un ejecutor no detallado. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI con el formato empaquetado; llama.cpp solo aparece como referencia BF16 con offload a CPU.
- Dependencias: PyTorch con CUDA, Transformers, Accelerate, Safetensors, NumPy y Triton.
- Latencia y throughput: 534,60 tokens/s de prompt y 24,05 tokens/s de decodificacion en RTX 2080 con batch 1 y contexto corto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Bilge-9B-Asinh-6bit | 9,030 M | no disponible | Bilge Community 1.0 | Hugging Face (repo del cuantizador) | 6 bits, formato personalizado, solo turco |
| Bilge-9B-base (BF16) | 9,030 M | no disponible | Bilge Community 1.0 | Hugging Face (BILGEM-AI) | Referencia de precision completa; requiere mas VRAM |
| Uniform-6 (control del autor) | 9,030 M | no disponible | Bilge Community 1.0 | No distribuido como modelo independiente | Control de cuantizacion uniforme de 6 bits usado en las mediciones |

No se dispone de datos publicados de otros modelos de 9B comparables en turco dentro de la informacion proporcionada, por lo que la comparativa se limita a las variantes del mismo modelo base.

## Limitaciones y advertencias

- Es un modelo base sin ajuste de instrucciones: no sigue ordenes ni mantiene formato conversacional; solo completa texto plano.
- Solo soporta turco segun la model card; el rendimiento en otros idiomas no esta documentado y probablemente sea deficiente.
- Riesgo de alucinacion inherente a los modelos de lenguaje, agravado por la ausencia de alineacion (RLHF/DPO) en el modelo base.
- Resultado muy bajo en GSM8K-TR (12,21%), lo que indica capacidad matematica limitada.
- La cuantizacion introduce una perdida pequena pero medible (0,35 puntos de media en las cuatro tareas); en produccion conviene validar en el dominio concreto.
- El formato de pesos es personalizado y requiere compilar un kernel CUDA especifico (`sm_75`); no es compatible directamente con herramientas estandar como vLLM, llama.cpp u Ollama.
- La licencia Bilge Community 1.0 es especifica del editor y puede imponer restricciones al uso comercial; es necesario revisar el archivo LICENSE y el NOTICE incluidos.
- El repositorio no tiene descargas ni likes y fue creado en diciembre de 2026; no hay validacion independiente de los resultados publicados.
- El autor indica que las mediciones son locales y que TÜBİTAK reporta sus propias puntuaciones por separado; las cifras de benchmarks no deben tomarse como oficiales del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/at8888888/Bilge-9B-Asinh-6bit
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Licencia Bilge: https://bilge.gov.tr/license/
- Archivo de licencia del repositorio: LICENSE
- Aviso de atribucion: NOTICE
- Datos de evaluacion: evaluation.json
