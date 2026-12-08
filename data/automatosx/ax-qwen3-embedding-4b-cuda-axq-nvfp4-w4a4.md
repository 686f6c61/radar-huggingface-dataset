# AutomatosX/AX-Qwen3-Embedding-4B-CUDA-AXQ-NVFP4-W4A4

## Resumen

AX-Qwen3-Embedding-4B-CUDA-AXQ-NVFP4-W4A4 es una versión cuantizada en NVFP4 (W4A4) del modelo de embeddings Qwen/Qwen3-Embedding-4B, publicada por AutomatosX dentro de su línea de trabajo AXQuant. No se trata de un modelo nuevo entrenado desde cero, sino de una conversión de precisión mixta del checkpoint original en BF16: las proyecciones de atención y los dos primeros y dos últimos bloques MLP conservan BF16, mientras que el resto de matrices MLP se almacenan en FP4 nativo (E2M1) con escalas por grupo de 16 en E4M3FN y escalas globales en FP32. El objetivo es reducir la huella de memoria de un modelo de embeddings de 4.021 millones de parámetros para su despliegue en GPUs con soporte nativo de FP4.

El modelo base, Qwen3-Embedding-4B, es un transformer de 36 capas con dimensión de embedding de 2560, diseñado para recuperación y similitud semántica. Esta versión cuantizada mantiene la instrucción de consulta, el pooling de último token, un único token de fin de texto (ID 151643) y la normalización L2 del original, y no añade el token de chat de fin de turno (ID 151645). La conversión se realizó sin AWQ, usando el codificador RTN de referencia en NumPy de AXQuant.

La relevancia de esta ficha es doble: por un lado, documenta una alternativa de bajo consumo de VRAM para pipelines de retrieval; por otro, es explícita sobre su carácter de vista previa de desarrollo. El autor advierte que el paquete será reconstruido con una versión mejorada de AXQuant y que los archivos actuales deben tratarse como evidencia de desarrollo, no como certificado de calidad. El manifiesto del conversor permanece con `runtime_verified=false` y `quality_certified=false`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (Qwen3), 36 capas de atención, sin tablas MoE |
| Parametros totales | 4.021.774.336 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el smoke test usa máximo 512 tokens) |
| Tipos de cuantizacion | NVFP4 W4A4 mixto: FP4 E2M1 en pesos y activaciones con escalas por grupo de 16 en E4M3FN y escalas globales FP32; atención y primer/último par de bloques MLP en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con compressed-tensors, para vLLM |
| Dimension de embedding | 2560 |
| Matrices cuantizadas | 96 |
| Tensores protegidos | 302 |
| Bytes de pesos de salida | 4.606.914.896 |
| Tamano del repositorio | 4.6 GB |
| Libreria | vLLM 0.25.1 |
| Entorno probado | Torch 2.11.0+cu130, CUDA 13.0, RTX 5090 y Jetson Thor |
| Modelo base | Qwen/Qwen3-Embedding-4B (revision 5cf2132abc99cad020ac570b19d031efec650f2b) |
| Estado | development-preview |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen3-Embedding-4B: un transformer con 36 capas de atención y dimensión oculta de 2560, orientado a generar embeddings de texto para recuperación. No se ha reentrenado ni ajustado; la conversión parte del checkpoint BF16 original y aplica cuantización post-entrenamiento con el codificador RTN de AXQuant, verificado contra los tensores BF16 preservados. La estrategia es de precisión mixta: se cuantizan 96 matrices y se protegen 302 tensores, manteniendo en BF16 todas las proyecciones de atención y los dos primeros y dos últimos bloques MLP, presumiblemente por su mayor sensibilidad a la cuantización.

El pipeline de embeddings conserva el comportamiento del original: instrucción de consulta guardada, pooling sobre el último token, un único token de fin de texto con ID 151643 y normalización L2. No se añade el token de fin de turno de chat (ID 151645). La ejecución nativa se validó en vLLM 0.25.1 con 64 módulos CutlassNvFp4LinearKernel, rechazando explícitamente Marlin y emulación. El autor indica que la sensibilidad de los pesos permanece sin medir y que las exportaciones se produjeron durante el desarrollo, con `provenance.json` vinculando el código de reproducción y los digests de fuente, calibración y payload.

## Capacidades

- Generación de embeddings de texto para similitud semántica y recuperación de información.
- Pooling de último token con normalización L2, listo para indexación vectorial.
- Soporte de instrucción de consulta (query instruction) para tareas de retrieval asimétrico.
- Ejecución nativa en FP4 en GPUs con soporte de NVFP4 (RTX 5090, Jetson Thor), sin emulación.
- Integración con vLLM 0.25.1 mediante compressed-tensors.
- No es un modelo generativo: no produce texto ni razonamiento, solo representaciones vectoriales.
- Sin soporte de tool calling, agentes, visión, audio ni modo de razonamiento.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Búsqueda semántica en producción con presupuesto de VRAM ajustado: el formato NVFP4 reduce los bytes de pesos a 4,6 GB, lo que permite desplegar un modelo de embeddings de 4B en GPUs consumer con FP4 nativo, manteniendo la dimensión de 2560 para índices de alta resolución.
- RAG sobre documentación técnica: se puede usar como codificador de consultas y documentos en un pipeline de recuperación aumentada, siempre que se reconstruya el índice con este checkpoint exacto, ya que los vectores BF16 y cuantizados no son intercambiables.
- Deduplicación y clustering de corpus: la similitud coseno entre embeddings permite agrupar documentos o detectar duplicados en grandes volúmenes, con la ventaja de que el modelo cabe en una sola GPU y puede procesar lotes sin particionado.
- Motor de recomendación basado en contenido: codificar ítems y perfiles de usuario para recuperar candidatos por similitud semántica, aprovechando la ventana de contexto del modelo base para descripciones largas.
- Clasificación zero-shot por prototipos: comparar embeddings de textos contra embeddings de etiquetas o descripciones de categorías, útil para enrutamiento de tickets o etiquetado débil sin entrenamiento adicional.
- Evaluación comparativa de cuantización: sirve como banco de pruebas para medir la degradación de recuperación al pasar de BF16 a NVFP4 en un modelo de embeddings, usando el script de smoke test incluido y el corpus de desarrollo.
- Despliegue en edge con Jetson Thor: el autor probó la receta con `--memory-fraction .065`, lo que sugiere viabilidad en dispositivos embebidos con soporte FP4 para búsqueda local sin conexión.

## Benchmarks y rendimiento

Los únicos datos publicados son comprobaciones de desarrollo sobre ocho vectores de cuatro pares consulta/documento, no un benchmark independiente tipo MTEB/RTEB.

| GPU | Coseno medio vs BF16 | Coseno mínimo | Top-1 emparejado |
|---|---|---|---|
| RTX 5090 | 0.982176 | 0.976951 | 4/4 |
| Jetson Thor | 0.982622 | 0.976658 | 4/4 |

El script de comprobación exige coseno medio ≥ 0.95 y coseno mínimo ≥ 0.90 sobre ese corpus pequeño. El autor advierte explícitamente que no se certifican calidad de recuperación amplia, contexto largo, slicing Matryoshka, concurrencia ni velocidad. No se han publicado resultados de benchmarks estándar (MMLU, MTEB, BEIR) en la información disponible.

## Requisitos de hardware

- VRAM estimada: los pesos ocupan 4,6 GB; con overhead de runtime y activaciones, el autor usa `--memory-fraction .30` en RTX 5090 y `.065` en Jetson Thor, lo que sugiere un consumo efectivo muy por debajo de los 32 GB de la RTX 5090.
- GPU recomendadas: RTX 5090 y Jetson Thor son las únicas validadas con kernels NVFP4 nativos. GPUs sin soporte FP4 (A100, H100, RTX 4090) no pueden ejecutar este checkpoint de forma nativa; el autor rechaza Marlin y emulación.
- Cabe en GPU consumer: sí, en RTX 5090 (y presumiblemente en la familia RTX 50 con FP4), no en RTX 4090 por falta de soporte NVFP4 nativo.
- Despliegue: vLLM 0.25.1 con PyTorch 2.11.0+cu130 y CUDA 13.0. No se mencionan llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles. El autor indica que las advertencias de eager/JIT, autotune y configuración RoPE no establecen rendimiento.
- Modo de ejecución probado: prefill de secuencia completa, modo eager, máximo 512 tokens y una sola secuencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AX-Qwen3-Embedding-4B-CUDA-AXQ-NVFP4-W4A4 | 4,02B | no disponible | NVFP4 W4A4 mixto | Apache 2.0 | Hugging Face, preview |
| Qwen/Qwen3-Embedding-4B (BF16) | 4,02B | no disponible | BF16 | Apache 2.0 | Hugging Face, estable |
| Qwen3-Embedding-0.6B (BF16) | 0,6B | no disponible | BF16 | Apache 2.0 | Hugging Face, estable |

La comparación directa más relevante es contra el modelo base BF16: misma arquitectura y dimensión de embedding, pero con pesos en BF16 y sin dependencia de kernels FP4, lo que lo hace ejecutable en A100, H100 y RTX 4090. La versión de 0,6B es una alternativa de menor tamaño para entornos con menos VRAM, a costa de menor capacidad de representación. No se dispone de datos de benchmarks comparativos entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Estado de vista previa de desarrollo: el paquete será reconstruido y reemplazado por una nueva revisión; se recomienda fijar un commit si se depende de los archivos actuales.
- El manifiesto del conversor mantiene `runtime_verified=false` y `quality_certified=false`; las comprobaciones de runtime no constituyen certificación.
- La sensibilidad de los pesos a la cuantización no se ha medido.
- Los vectores BF16 y cuantizados no son intercambiables: es obligatorio reconstruir los índices de recuperación con este checkpoint exacto.
- Prompts, tokenización, pooling y normalización deben coincidir entre consultas y documentos indexados.
- La validación de calidad se limita a ocho vectores de cuatro pares; no hay evidencia de calidad en MTEB/RTEB, contexto largo, Matryoshka ni concurrencia.
- Requiere GPUs con soporte NVFP4 nativo; no funciona de forma nativa en A100, H100 ni RTX 4090.
- No es un modelo generativo: no sirve para chat, razonamiento, código ni tool calling.
- Idiomas soportados no documentados; no se puede garantizar cobertura multilingüe.
- Riesgo de sesgos y alucinación semántica inherente al modelo base, no evaluado en esta conversión.
- Licencia Apache 2.0 permite uso comercial, pero el autor retiene avisos y licencia originales; verificar la procedencia antes de producción.

## Enlaces

- Hugging Face: https://huggingface.co/AutomatosX/AX-Qwen3-Embedding-4B-CUDA-AXQ-NVFP4-W4A4
- Modelo base: https://huggingface.co/Qwen/Qwen3-Embedding-4B/tree/5cf2132abc99cad020ac570b19d031efec650f2b
- Repositorio del modelo base: https://huggingface.co/Qwen/Qwen3-Embedding-4B
- No se han encontrado papers, blogs, repositorios de código ni demos adicionales en la información proporcionada.
