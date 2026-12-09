# AutomatosX/AX-Nemotron-3-Embed-8B-CUDA-AXQ-NVFP4-W4A4

## Resumen

AX-Nemotron-3-Embed-8B-CUDA-AXQ-NVFP4-W4A4 es un checkpoint de embeddings de recuperación obtenido mediante cuantización NVFP4 W4A4 (4 bits en pesos y activaciones) del modelo nvidia/Nemotron-3-Embed-8B-BF16. Lo publica AutomatosX dentro de su línea AXQuant, un conjunto de herramientas de conversión de precisión mixta orientado a formatos nativos de GPU. El modelo resuelve la tarea de generar representaciones vectoriales densas para búsqueda semántica y recuperación de información (retrieval), no la generación de texto.

La arquitectura de partida es de tipo Ministral 3 con atención bidireccional encoder-only, 7.952.683.008 parámetros totales y dimensión de embedding de 4096. El pack ocupa 5,3 GB en safetensors y se ejecuta de forma nativa en vLLM 0.25.1 con kernels Cutlass NVFP4, sin emulación ni Marlin. Emplea prefijos guardados para consulta y pasaje, pooling por media y normalización L2.

Es relevante porque demuestra la viabilidad de servir un modelo de embeddings de 8B en FP4 nativo sobre GPUs consumer recientes (RTX 5090) y en borde (Jetson Thor), con una fidelidad de coseno medio de 0,983 frente al BF16 original en un corpus de desarrollo muy reducido. El autor lo etiqueta explícitamente como development preview y no como certificado de calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-only tipo Ministral 3, atención bidireccional (is_causal=false), 34 capas de atención verificadas como encoder_only |
| Parametros totales | 7.952.683.008 |
| Parametros activos | no disponible (no es MoE; sin tablas MoE) |
| Longitud de contexto | no disponible (las pruebas se hicieron con máximo 512 tokens y una sola secuencia) |
| Tipos de cuantizacion | NVFP4 W4A4 (E2M1 en pesos y entradas, escalas E4M3FN por grupo de 16, escalas globales FP32); embeddings y normas en BF16 |
| Idiomas soportados | no disponible |
| Licencia | openmdw-1.1 (etiquetada como "other" en Hugging Face) |
| Formato de pesos | safetensors con compressed-tensors; 238 matrices cuantizadas, 70 tensores protegidos; 5.245.652.992 bytes de pesos |

## Arquitectura y entrenamiento

El modelo base es un transformer encoder-only de 8B con atención bidireccional, pensado para producir embeddings de recuperación. La conversión no entrena el modelo: aplica un encoder RTN de referencia en NumPy del toolkit AXQuant, verificado de forma independiente contra los tensores BF16 de origen. Solo las matrices elegibles de atención y MLP pasan a NVFP4 W4A4; las capas de embedding y las normas conservan BF16. El resultado son 136 módulos CutlassNvFp4LinearKernel en tiempo de ejecución.

El proceso está ligado por checksums a la revisión inmutable del modelo fuente (d1f2f25730bbd775b99b29185134bc86653bf2d1) y al commit de reproducción revisado (3e22743a126a2ecf1c673ab6441041ac37407db8). No se aplicó AWQ ni corrección de contenedor de cuantización, y no se añadieron tensores n-gram. La sensibilidad de pesos queda explícitamente sin medir. No se documentan datos de entrenamiento, número de tokens, composición del dataset ni fases de RLHF/DPO, ya que se trata de una cuantización de un modelo ya entrenado.

## Capacidades

- Generación de embeddings de texto para similitud semántica y recuperación (pipeline sentence-similarity).
- Codificación de consultas y pasajes con prefijos guardados ("query: " y "passage: "), pooling por media y normalización L2.
- Atención bidireccional completa, adecuada para representaciones contextuales de documento.
- Dimensión de embedding completa de 4096.
- Ejecución nativa en vLLM con kernels NVFP4 (sin Marlin ni emulación).
- No soporta generación de texto, tool calling, agentes, visión ni audio: es un checkpoint de embeddings sin capacidades generativas.
- No se documentan capacidades multilingües ni modo de razonamiento.

## Casos de uso

- Búsqueda semántica en bases documentales: indexar pasajes con el prefijo "passage: " y consultar con "query: " para recuperar los fragmentos más próximos por coseno; el tamaño de 8B aporta representaciones ricas frente a modelos de 0,3-1B.
- RAG sobre corpus técnicos: usar los vectores como etapa de recuperación previa a un LLM generador, aprovechando la normalización L2 para usar producto interno como métrica.
- Deduplicación y clustering de documentos: agrupar textos por similitud de embeddings para consolidar catálogos, tickets o artículos repetidos.
- Clasificación semántica zero-shot: comparar embeddings de textos con los de etiquetas descriptivas para enrutar tickets o moderar contenido sin entrenamiento adicional.
- Despliegue en borde: la receta probada en Jetson Thor con memory-fraction 0,085 permite servir el modelo en dispositivos con recursos limitados.
- Servicio de bajo coste en GPU consumer: la ejecución nativa en RTX 5090 con FP4 reduce el coste por vector frente a BF16, útil para índices de tamaño medio.
- Evaluación comparativa de cuantizaciones: el pack incluye corpus y referencias BF16 para medir la deriva de coseno antes de adoptar FP4 en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MTEB, RTEB) en la información disponible. El autor proporciona únicamente una comprobación de fidelidad frente al BF16 sobre un corpus de desarrollo de cuatro pares consulta/documento (ocho vectores), explícitamente no certificada:

| GPU | Coseno medio vs BF16 | Coseno mínimo | Top-1 emparejado |
|---|---|---|---|
| RTX 5090 | 0,983442 | 0,978928 | 4/4 |
| Jetson Thor | 0,983408 | 0,978994 | 4/4 |

Los umbrales del script de comprobación exigen coseno medio ≥ 0,95 y mínimo ≥ 0,90. No hay datos de velocidad, throughput, concurrencia ni contexto largo.

## Requisitos de hardware

- VRAM estimada: el pack pesa 5,3 GB en disco; en ejecución hay que sumar activaciones y caché. La prueba en RTX 5090 usó memory-fraction 0,30 y en Jetson Thor 0,085, valores que dependen de la memoria total del dispositivo.
- GPU recomendadas: RTX 5090 y Jetson Thor son las plataformas verificadas; se requieren GPUs con soporte de NVFP4 y kernels Cutlass.
- GPU consumer: sí cabe en RTX 5090; no se documenta compatibilidad con GPUs sin soporte FP4 nativo (Marlin y emulación están rechazados).
- Despliegue: vLLM 0.25.1 con Torch 2.11.0+cu130 y CUDA 13.0; no se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; las pruebas fueron en modo eager, prefill de secuencia completa, máximo 512 tokens y una sola secuencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AX-Nemotron-3-Embed-8B-CUDA-AXQ-NVFP4-W4A4 | 7,95B | no disponible | NVFP4 W4A4 | openmdw-1.1 | Hugging Face (preview) |
| nvidia/Nemotron-3-Embed-8B-BF16 | 7,95B | no disponible | BF16 | openmdw-1.1 | Hugging Face |
| Otros modelos de embeddings de 7-8B | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación relevante es con su propio modelo base BF16: misma arquitectura y licencia, pero el pack FP4 reduce el peso a 5,3 GB y habilita kernels nativos en GPUs recientes a cambio de una deriva de coseno aún no medida de forma amplia.

## Limitaciones y advertencias

- Es un development preview: el autor anuncia una reconstrucción con el toolkit AXQuant mejorado y advierte de que el pack es evidencia de desarrollo, no un certificado de calidad.
- La fidelidad se midió sobre ocho vectores de cuatro pares simples; no hay validación MTEB/RTEB, de contexto largo, de slicing Matryoshka, de concurrencia ni de velocidad.
- La sensibilidad de pesos queda explícitamente sin medir; el manifiesto del conversor mantiene runtime_verified=false y quality_certified=false.
- Los vectores BF16 y FP4 no son intercambiables: hay que reconstruir los índices con este checkpoint exacto y mantener coherentes prompts, tokenización, pooling y normalización entre consultas y documentos.
- Riesgo de alucinación no aplicable en el sentido generativo, pero sí de falsos positivos en recuperación si se mezclan vectores de distintas versiones o configuraciones.
- Licencia openmdw-1.1: conviene revisar sus términos antes de uso comercial; el campo de Hugging Face figura como "other".
- Idiomas soportados no documentados; no se garantiza cobertura multilingüe.
- Requiere hardware con soporte NVFP4 nativo; no hay ruta de ejecución documentada para GPUs antiguas o CPU.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AutomatosX/AX-Nemotron-3-Embed-8B-CUDA-AXQ-NVFP4-W4A4
- Modelo base: https://huggingface.co/nvidia/Nemotron-3-Embed-8B-BF16
- Revisión inmutable del modelo base: https://huggingface.co/nvidia/Nemotron-3-Embed-8B-BF16/tree/d1f2f25730bbd775b99b29185134bc86653bf2d1
- Licencia openmdw-1.1: https://openmdw.ai/license/1-1/
