# AutomatosX/AX-Nemotron-3-Embed-1B-CUDA-AXQ-NVFP4-W4A4

## Resumen

AX-Nemotron-3-Embed-1B-CUDA-AXQ-NVFP4-W4A4 es una versión cuantizada en NVFP4 (W4A4) del modelo de embeddings de recuperación `nvidia/Nemotron-3-Embed-1B-BF16`, publicada por AutomatosX mediante su toolkit AXQuant. El modelo base es un codificador de texto bidireccional de 1.140.918.272 parámetros (aproximadamente 1,14 mil millones), con dimensión de embedding de 2048, derivado de la familia Ministral 3 y orientado exclusivamente a tareas de retrieval y similitud semántica.

El checkpoint no es un modelo generativo: no incluye capacidades de razonamiento, tool calling ni decodificación de texto. Su propósito es producir vectores de embedding normalizados para indexación y búsqueda semántica. La cuantización se aplica sobre 112 matrices de atención y MLP elegibles, manteniendo en BF16 los tensores de embeddings y de normalización (34 tensores protegidos), con escalas por grupo de 16 elementos en E4M3FN y escalas globales en FP32.

La relevancia de esta ficha es acotada y conviene ser explícito: el propio autor etiqueta el paquete como `development-preview` y anuncia una reconstrucción futura con el toolkit AXQuant mejorado. Los resultados de fidelidad publicados (coseno medio de 0,988 frente a BF16) proceden de ocho vectores de cuatro pares consulta/documento, no de una evaluación independiente MTEB/RTEB. Debe tratarse como evidencia de ingeniería de cuantización, no como certificado de calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-only (familia Ministral 3), atención bidireccional, 16 capas de atención verificadas como encoder-only |
| Parametros totales | 1.140.918.272 |
| Parametros activos | no disponible (no es MoE; el autor confirma ausencia de tablas MoE) |
| Longitud de contexto | no disponible (las pruebas se limitaron a 512 tokens, prefill de secuencia completa, sin certificación de contexto largo) |
| Tipos de cuantizacion | NVFP4 W4A4 (pesos y activaciones E2M1, escalas por 16 en E4M3FN, escalas globales FP32); embeddings y normas en BF16 |
| Idiomas soportados | no disponible |
| Licencia | openmdw-1.1 (etiquetada como `license: other`) |
| Formato de pesos | safetensors con `compressed-tensors`, compatible con vLLM; tamaño del repo 1,0 GB; bytes de pesos de salida 1.027.791.800 |
| Dimension de embedding | 2048 |
| Matrices cuantizadas | 112 |
| Tensores protegidos | 34 |
| Pooling | mean pooling + normalización L2 |
| Prefijos | `query:` y `passage:` |

## Arquitectura y entrenamiento

El modelo base es un encoder de la familia Ministral 3 con atención bidireccional (`is_causal=false`), verificado capa a capa como encoder-only. La arquitectura de embedding emplea prefijos de tarea (`query:` para consultas y `passage:` para documentos), mean pooling sobre la secuencia y normalización L2 del vector resultante. La dimensión de salida es 2048. No se dispone de información sobre el dataset de entrenamiento del modelo original, número de tokens, composición ni si hubo fases de ajuste con RLHF o DPO; esa información no está incluida en la documentación proporcionada.

La innovación técnica de este checkpoint es la cuantización NVFP4 W4A4 con el toolkit AXQuant, que aplica FP4 nativo E2M1 a pesos y activaciones en las 112 matrices de atención y MLP, preservando embeddings y normalizaciones en BF16. La conversión usa el encoder RTN de referencia en NumPy de AXQuant, verificado contra los tensores BF16 originales, sin AWQ. La ejecución probada emplea 64 módulos `CutlassNvFp4LinearKernel` en vLLM 0.25.1, Torch 2.11.0+cu130 y CUDA 13.0 sobre RTX 5090 y Jetson Thor; se rechazan explícitamente Marlin y la emulación. La calibración de activaciones está registrada en `activation_calibration.json` y la procedencia en `provenance.json`, con el manifiesto del conversor marcado como `runtime_verified=false` y `quality_certified=false`.

## Capacidades

- Generación de embeddings de texto para similitud semántica y recuperación de información (pipeline `sentence-similarity`).
- Codificación de consultas y documentos con prefijos diferenciados (`query:` / `passage:`).
- Atención bidireccional sobre la secuencia completa, adecuada para representaciones de pasaje.
- Pooling mean + normalización L2, con vectores de dimensión 2048.
- Inferencia nativa FP4 en vLLM con kernels Cutlass NVFP4 (64 módulos verificados).
- No soporta generación de texto, razonamiento, código, matemáticas, visión ni audio.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingües: no disponible.
- No dispone de modo thinking ni capacidades especiales más allá del embedding de recuperación.

## Casos de uso

- Búsqueda semántica en documentación técnica: indexar los pasajes con el prefijo `passage:` y consultar con `query:`, usando los vectores de 2048 dimensiones para recuperación por similitud coseno. Adecuado por su naturaleza encoder-only y su bajo coste de inferencia en FP4.
- RAG sobre bases de conocimiento internas: generar embeddings de fragmentos de documentos para alimentar un recuperador vectorial antes de un LLM generativo. El modelo solo cubre la fase de recuperación.
- Deduplicación y agrupación de contenidos: calcular similitud entre documentos para detectar duplicados o clusters temáticos, aprovechando la normalización L2 de las salidas.
- Clasificación semántica por vecino más cercano: usar los embeddings como características para clasificadores ligeros sobre textos cortos.
- Despliegue en hardware de borde: la variante NVFP4 está probada en Jetson Thor con `--memory-fraction .035`, lo que la hace viable en dispositivos con memoria limitada para recuperación local.
- Evaluación comparativa de cuantización: servir como referencia de ingeniería para medir la degradación de un pipeline de retrieval al pasar de BF16 a FP4 en el mismo corpus.
- Filtrado de candidatos en motores de recomendación basados en texto: comparar descripciones de ítems con perfiles de usuario mediante similitud de embeddings.

## Benchmarks y rendimiento

Los únicos datos publicados son pruebas de fidelidad frente al modelo BF16 original sobre un corpus de desarrollo disjunto de la calibración, con ocho vectores de cuatro pares consulta/documento. No son benchmarks MTEB/RTEB ni certifican calidad de recuperación general.

| Plataforma | Coseno medio vs BF16 | Coseno mínimo | Top-1 emparejado |
|---|---|---|---|
| RTX 5090 | 0,988085 | 0,983868 | 4/4 |
| Jetson Thor | 0,988092 | 0,983863 | 4/4 |

El script de verificación exige coseno medio ≥ 0,95 y mínimo ≥ 0,90 en ese corpus reducido. No se han publicado resultados de MMLU, HumanEval, GSM8K ni métricas de retrieval estándar en la información disponible, y el autor declara explícitamente que no certifica calidad, exactitud MTP, velocidad ni concurrencia.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; el repositorio ocupa 1,0 GB y los pesos de salida suman 1.027.791.800 bytes, por lo que el peso en memoria ronda 1 GB más overhead de activaciones y runtime.
- GPU probadas: RTX 5090 y Jetson Thor, ambas con soporte nativo de FP4.
- GPU recomendadas: se requiere hardware con soporte de NVFP4 y kernels Cutlass; el autor rechaza Marlin y emulación, por lo que GPUs sin FP4 nativo no están validadas.
- ¿Cabe en GPU de consumo? Sí, al menos en RTX 5090 según las pruebas publicadas; otras GPUs de consumo no están verificadas.
- Opciones de despliegue: vLLM 0.25.1 con Torch 2.11.0+cu130 y CUDA 13.0. No se documenta soporte para llama.cpp, Ollama ni TGI.
- Configuración de memoria: `--memory-fraction .30` en RTX 5090 y `.035` en Jetson Thor, con prefill de secuencia completa, modo eager, máximo 512 tokens y una sola secuencia.
- Latencia y throughput: no disponibles; el autor no publica métricas de velocidad y advierte que las advertencias de eager/JIT, autotune y configuración RoPE no establecen rendimiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Estado |
|---|---|---|---|---|---|
| AX-Nemotron-3-Embed-1B-CUDA-AXQ-NVFP4-W4A4 | 1,14 B | no disponible | NVFP4 W4A4 | openmdw-1.1 | development-preview |
| nvidia/Nemotron-3-Embed-1B-BF16 | 1,14 B | no disponible | BF16 | openmdw-1.1 (heredada) | modelo base, referencia de fidelidad |
| Alternativas de embedding de ~1 B | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación significativa es contra el propio modelo base BF16: misma arquitectura, misma dimensión de 2048 y misma licencia, con la diferencia de cuantización y de formato de despliegue. No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Paquete etiquetado como `development-preview`: el autor anuncia una reconstrucción con el toolkit AXQuant mejorado que reemplazará los archivos actuales; conviene fijar un commit si se depende de ellos.
- El manifiesto del conversor declara `runtime_verified=false` y `quality_certified=false`; las pruebas de runtime no constituyen certificación.
- La sensibilidad de los pesos a la cuantización está explícitamente sin medir.
- Los resultados de fidelidad se basan en ocho vectores de cuatro pares; no hay evaluación independiente MTEB/RTEB, de contexto largo, de slicing Matryoshka ni de concurrencia.
- Los vectores BF16 y cuantizados no son intercambiables: es obligatorio reconstruir los índices de recuperación con este checkpoint exacto.
- Prompts, tokenización, pooling y normalización deben coincidir entre la indexación de documentos y la codificación de consultas.
- Solo se probó prefill de secuencia completa con máximo 512 tokens y una secuencia; el comportamiento en contextos largos y en concurrencia no está validado.
- No es un modelo generativo: no debe usarse para generación de texto, razonamiento ni agentes.
- Idiomas soportados no disponibles; no se puede asumir cobertura multilingüe.
- Licencia openmdw-1.1: revisar los términos en el enlace oficial antes de uso comercial; la model card indica `license: other`.
- Riesgo de alucinación no aplicable en sentido generativo, pero sí riesgo de recuperaciones incorrectas por degradación de embeddings en dominios alejados del corpus de calibración.
- Dependencia estricta de hardware con FP4 nativo y de versiones concretas de vLLM, Torch y CUDA.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AutomatosX/AX-Nemotron-3-Embed-1B-CUDA-AXQ-NVFP4-W4A4
- Modelo base: https://huggingface.co/nvidia/Nemotron-3-Embed-1B-BF16/tree/c0c9fea93ea424587517f2c59e20db9f1d6bf615
- Licencia openmdw-1.1: https://openmdw.ai/license/1-1/
- Evidencia de auditoría de runtime: `runtime_audit.json` (incluido en el repositorio)
- Procedencia y checksums: `provenance.json` y `SHA256SUMS.txt` (incluidos en el repositorio)
- Script de verificación: `examples/embedding_smoke.py` (incluido en el repositorio)
- Paper, blog o demo adicionales: no disponibles en la información proporcionada.
