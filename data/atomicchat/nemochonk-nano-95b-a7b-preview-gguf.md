# AtomicChat/NemoChonk-Nano-95B-A7B-Preview-GGUF

## Resumen

NemoChonk-Nano-95B-A7B-Preview-GGUF es una colección de cuantizaciones en formato GGUF del modelo Mistral 5 Nano (NemoChonk-Nano-95B-A7B-Preview), publicado por AtomicChat. Se trata de un modelo de arquitectura Mixture of Experts (MoE) con 95.192.439.439 parámetros totales y aproximadamente 7.000 millones de parámetros activos por token (según la denominación A7B), diseñado para tareas de imagen-texto a texto (image-text-to-text) y conversación.

El modelo resuelve el problema de desplegar un modelo MoE de gran tamaño en hardware con memoria limitada: AtomicChat ofrece variantes que van desde 23,91 GB (IQ1_S) hasta 59,05 GB (Q4_K_M), permitiendo ejecutar el modelo en GPUs de gama alta de consumo o en servidores con una sola GPU profesional. La cuantización se realizó con una matriz de importancia (imatrix) calibrada sobre el checkpoint original, lo que mejora la precisión de los formatos de baja precisión.

La relevancia actual radica en que combina una arquitectura MoE eficiente (7B activos sobre 95B totales) con capacidades multimodales (visión mediante un proyector BF16 separado de 3,38 GB) y una licencia de peso abierto del ecosistema Mistral 5, lo que facilita su integración en pipelines locales de inferencia con llama.cpp y Ollama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transformer con componentes SSM e indexer (según referencias a "SSM alpha and beta projections" e "indexer" en la model card) |
| Parametros totales | 95.192.439.439 (95,19 B) |
| Parametros activos | ~7 B (denominación A7B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ1_S, IQ2_XXS, IQ2_S, IQ2_M, Q3_K_M, MXFP4_MOE, Q4_K_M |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (licencia "other") |
| Formato de pesos | GGUF (con proyector de visión BF16 separado: mmproj-NemoChonk-Nano-95B-A7B-Preview-BF16.gguf, 3,38 GB) |

Variantes y tamaños disponibles:

| Variante | Tamano (GB) | Notas |
|---|---:|---|
| IQ1_S | 23,91 | Experimental; 50 tensores de expertos en IQ1_S |
| IQ2_XXS | 28,95 | Con imatrix |
| IQ2_S | 28,79 | Con imatrix |
| IQ2_M | 34,71 | Con imatrix |
| Q3_K_M | 47,57 | Con imatrix |
| MXFP4_MOE | 53,38 | Mantiene expertos MXFP4 originales; resto en Q8_0 |
| Q4_K_M | 59,05 | Requantiza expertos MXFP4 a Q4_K y Q6_K |

## Arquitectura y entrenamiento

El modelo base es mistralai/NemoChonk-Nano-95B-A7B-Preview, un modelo MoE de Mistral con 95,19 B de parámetros totales y ~7 B activos. La model card de la cuantización menciona explícitamente proyecciones SSM (alpha y beta) y un "indexer", lo que indica que la arquitectura incorpora componentes de tipo state space model (SSM) junto con mecanismos de atención, además de un indexer para selección de expertos o rutado. No se dispone de detalles completos sobre el número de capas, dimensión de atención, número de expertos o tokens de entrenamiento en la información proporcionada.

El proceso de cuantización lo realizó AtomicChat con una matriz de importancia (imatrix) calibrada sobre el checkpoint original usando el corpus AtomicChat calibration corpus (192 secuencias de 512 tokens). De los 14.336 pares capa-experto, 14.303 recibieron tokens de calibración (99,77 %); los 33 restantes no tuvieron datos específicos de calibración. Las variantes IQ2 mantienen el indexer y las proyecciones SSM alpha y beta en Q8_0 cuando su forma lo permite. La variante MXFP4_MOE conserva los pesos empaquetados originales de los expertos y aplica Q8_0 al resto de matrices elegibles. La variante IQ1_S es experimental y combina IQ1_S, Q2_K e IQ2_XXS en distintas proyecciones de expertos. No se proporciona información sobre el proceso de entrenamiento del modelo base (datos, RLHF, DPO, etc.).

## Capacidades

- Generación de texto y conversación multi-turno (tag "conversational").
- Capacidad multimodal de imagen a texto: acepta imágenes y texto como entrada, mediante el proyector de visión BF16 separado (3,38 GB) que se carga con `--mmproj`.
- Razonamiento y generación de contenido en general (capacidades específicas de código, matemáticas o tool calling no documentadas en la información disponible).
- Soporte de endpoints compatibles (tag "endpoints_compatible").
- Capacidades multilingües: no documentadas (idiomas "no disponibles" en metadatos).
- No se mencionan capacidades de audio, thinking mode ni etiquetas think en la información proporcionada.

## Casos de uso

- Asistente multimodal local: el modelo puede procesar imágenes y texto en una sola conversación, útil para aplicaciones de escritorio o servidores locales que necesiten describir imágenes, responder preguntas sobre capturas o documentos escaneados, cargando el proyector BF16 con `--mmproj`.
- Atención al cliente automatizada: el modelo gestiona conversaciones multi-turno gracias a su naturaleza conversacional; con la variante IQ2_M (34,71 GB) puede desplegarse en una GPU profesional única para servir múltiples sesiones.
- Análisis de documentos con imágenes: extracción de información de facturas, formularios o gráficos combinando entrada de imagen y texto, adecuado para pipelines de back-office en entornos con requisitos de privacidad (inferencia local).
- Generación de código y asistencia técnica en IDE local: la variante IQ1_S (23,91 GB) permite ejecutar el modelo en GPUs de consumo de gama alta con 24 GB de VRAM, aunque con precisión reducida y carácter experimental.
- Investigación en arquitecturas MoE y SSM: el modelo sirve como objeto de estudio para evaluar el comportamiento de cuantizaciones agresivas (IQ1_S, IQ2_XXS) frente a presets más conservadores (MXFP4_MOE, Q4_K_M) en tareas de razonamiento.
- Despliegue en entornos con memoria limitada: las variantes IQ2 y Q3 permiten servir un modelo de 95 B en hardware donde un checkpoint BF16 no cabría, manteniendo la matriz de importancia para preservar calidad.
- Evaluación comparativa de cuantizaciones: los distintos presets (con y sin imatrix, MXFP4 vs Q4_K) permiten medir el impacto de la cuantización en precisión y memoria en un mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente reporta una prueba cualitativa de la variante IQ1_S: 8 respuestas exactas sobre 10 prompts cortos tanto con límite de generación de 256 como de 768 tokens; con 768 tokens no dio respuesta final para la capital de Italia y tradujo incorrectamente "good morning" al español. El autor indica explícitamente que estas pruebas no miden la precisión general.

## Requisitos de hardware

- VRAM estimada para inferencia (pesos + caché de contexto y buffers de cómputo):
  - IQ1_S: ~23,91 GB de pesos; en una NVIDIA A10 con `-ngl 99 -c 2048 -np 1 -b 128 -ub 128` alcanzó un pico de 22.431 MiB (21,91 GiB) en prueba solo texto.
  - IQ2_XXS / IQ2_S: ~28,8-29 GB de pesos.
  - IQ2_M: ~34,71 GB de pesos.
  - Q3_K_M: ~47,57 GB de pesos.
  - MXFP4_MOE: ~53,38 GB de pesos (dos shards).
  - Q4_K_M: ~59,05 GB de pesos (dos shards).
- GPU recomendadas: NVIDIA A10 (verificado en la model card), GPUs profesionales con 24-80 GB (A100, H100, L40S) para las variantes medias y grandes; RTX 4090 (24 GB) solo viable con IQ1_S o IQ2_XXS/S y contexto reducido, con posible offload a CPU.
- Cabe en consumer GPU: únicamente las variantes IQ1_S e IQ2_XXS/IQ2_S en GPUs de 24 GB, con margen limitado para el contexto y los buffers; el proyector de visión añade 3,38 GB adicionales.
- Opciones de despliegue: llama.cpp (formato GGUF nativo), Ollama, y otros runners compatibles con GGUF; la model card menciona `--mmproj` para visión y flags de llama.cpp (`-ngl`, `-c`, `-np`, `-b`, `-ub`).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la información proporcionada. La comparación se limita a características estructurales conocidas:

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview (GGUF) | 95,19 B | ~7 B | no disponible | mistral-5-ecosystem-open-weight-license | GGUF |
| Modelos MoE comparables de ~90-100 B con ~7 B activos | no disponible | no disponible | no disponible | no disponible | no disponible |

No se identifican en la información proporcionada alternativas concretas con las que comparar parámetros, contexto, rendimiento y disponibilidad.

## Limitaciones y advertencias

- La variante IQ1_S es experimental: el propio autor reporta fallos en prompts simples (capital de Italia sin respuesta final, traducción incorrecta de "good morning") y advierte de que sus pruebas no miden precisión general.
- Las cuantizaciones de baja precisión (IQ1_S, IQ2_XXS, IQ2_S) sacrifican precisión por memoria; los 33 pares capa-experto sin datos de calibración pueden degradar el rendimiento en esas capas.
- El uso de imagen requiere descargar y cargar por separado el proyector BF16 (3,38 GB) con `--mmproj`; sin él, solo hay entrada de texto.
- La licencia es "mistral-5-ecosystem-open-weight-license" (categoría "other"): es necesario revisar el archivo LICENSE.md para conocer las restricciones de uso comercial y las obligaciones de atribución.
- No se documentan los idiomas soportados ni la longitud de contexto máxima, lo que impide garantizar comportamiento multilingüe o contextos largos.
- El pico de memoria medido (21,91 GiB en A10 con contexto de 2048) puede aumentar con otros dispositivos, builds, tamaños de batch o contextos mayores.
- El tamaño total del repositorio es de 392,2 GB, lo que implica un coste de almacenamiento considerable si se descargan todas las variantes.
- No hay benchmarks publicados que permitan validar el rendimiento frente a otros modelos en producción.

## Enlaces

- Repositorio GGUF en Hugging Face: https://huggingface.co/AtomicChat/NemoChonk-Nano-95B-A7B-Preview-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Proyector de visión BF16 (3,38 GB): https://huggingface.co/AtomicChat/NemoChonk-Nano-95B-A7B-GGUF/resolve/main/mmproj-NemoChonk-Nano-95B-A7B-Preview-BF16.gguf
- Corpus de calibración de AtomicChat: https://huggingface.co/datasets/AtomicChat/calib-corpora/tree/7c6e80da63170ebabb3110800b377309240f79de/builds/mistral-small-4-moe
- Licencia (LICENSE.md): https://huggingface.co/AtomicChat/NemoChonk-Nano-95B-A7B-Preview-GGUF/blob/main/LICENSE.md
