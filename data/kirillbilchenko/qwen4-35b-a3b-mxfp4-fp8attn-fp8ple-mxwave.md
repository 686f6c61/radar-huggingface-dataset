# kirillbilchenko/Qwen4-35B-A3B-MXFP4-FP8Attn-FP8PLE-MxWave

## Resumen

Qwen4-35B-A3B-MXFP4-FP8Attn-FP8PLE-MxWave es una conversión experimental de precisión mixta del modelo multimodal Qwen4-35B-A3B de Alibaba, publicada por el desarrollador independiente kirillbilchenko mediante su herramienta MxWave. No es una versión oficial de Qwen: se trata de una cuantización orientada a reducir el tráfico de memoria en inferencia sobre hardware Blackwell, en concreto una DGX Spark (GB10 / SM121), manteniendo el checkpoint compatible con el motor estándar de vLLM.

El modelo base es un transformer MoE multimodal con 40.717 millones de parámetros totales y 3.000 millones activos por token, lo que lo sitúa en la categoría de modelos de razonamiento eficientes. La conversión aplica MXFP4 (W4A16) a los expertos enrutados de las 40 capas y FP8 E4M3 a las proyecciones que se leen en cada paso de decodificación (Gated DeltaNet, atención completa y expertos compartidos), reduciendo el checkpoint de 113,65 GB en BF16 a 44,45 GB.

Su relevancia actual reside en que demuestra una ruta práctica para desplegar un MoE multimodal de 35B en un único dispositivo de 128 GB de memoria unificada, con un throughput de aproximadamente 60 tok/s en un solo stream y una pérdida de precisión medida de 1,06 puntos en GSM8K respecto a la versión FP8 oficial de Qwen. Es una release temprana, marcada como experimental por el propio autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal con Gated DeltaNet, atención completa y cabecera MTP; torre de visión BF16 |
| Parametros totales | 40.717.134.483 (40,7B) |
| Parametros activos | 3B (aproximado, segun nomenclatura A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 E2M1 con escalas E8M0 por bloque de 32 (expertos enrutados, W4A16); FP8 E4M3 con escala por canal de salida (atención, GDN, expertos compartidos, W8A8); BF16 en routers, MTP, embeddings, normas, cabeza de salida y torre de visión |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con formato compressed-tensors; librería vLLM |
| Tamano del checkpoint | 44.450.555.386 bytes (41,40 GiB) indexados; 47,4 GB de repositorio; 44,45 GB de descarga |
| Matrices de expertos | 30.720 matrices lógicas (61.440 tensores empaquetados con escalas) |
| Tensores en precisión original | 1.386 |
| SQNR de pesos MXFP4 | media 18,90 dB, mínimo 17,39 dB |
| SQNR de pesos FP8 | media 31,69 dB, mínimo 31,57 dB |
| Runtime probado | vllm/vllm-openai:qwen4 sobre DGX Spark (GB10 / SM121) |
| Modelo base | Qwen/Qwen4-35B-A3B, revisión 849378c8db0d4537b7c6731738147378729d8920 |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B combina capas de atención completa con capas Gated DeltaNet (un mecanismo de atención lineal con estado recurrente) dentro de una arquitectura MoE con 40 capas. Los expertos enrutados se almacenan como bancos fusionados (`gate_up_proj` con las filas de gate primero, y `down_proj`), y el modelo incluye una cabecera MTP (multi-token prediction) para decodificación especulativa, además de una tabla de embeddings n-grama denominada PLE por Qwen y Engram por vLLM. La torre de visión permanece en BF16, lo que confirma el carácter multimodal del checkpoint.

Esta conversión no entrena ni ajusta el modelo: es una recuantización post-entrenamiento. MxWave aplica a cada bloque de 32 pesos de los expertos una búsqueda de escala por error cuadrático medio de reconstrucción (sin calibración de activaciones, routing ni Hessiano), probando exponentes desde `floor(log2(p99.5 / 6)) - 4` hasta `floor(log2(p99.5 / 6)) + 1` más el menor exponente que evite clipping. Las capas FP8 usan redondeo al más cercano con una escala por canal de salida (`max(|row|) / 448`) y cuantización dinámica de activaciones por token en tiempo de ejecución. La tabla n-grama es una copia byte a byte de la tabla FP8 oficial de Qwen, con los 129 tensores verificados por SHA-256. El adaptador `qwen4-moe-routed-experts` despliega los bancos fusionados en módulos por experto, el layout que espera el cargador MoE de compressed-tensors en vLLM. La conversión se ejecutó en streaming sobre una DGX Spark en unos 8 minutos.

La innovación principal es el reparto de precisión según el coste de tráfico de memoria: con solo 3B de parámetros activos, los expertos MXFP4 leen unos 0,5 GB por token, de modo que la atención y Gated DeltaNet en BF16, leídas en cada paso, pasaban a dominar el ancho de banda. Convertirlas a FP8 elimina aproximadamente 1,4 GB de lecturas por paso. El camino de ejecución usa `MarlinExperts` para MXFP4 W4A16 y `CutlassFP8ScaledMMLinearKernel` para FP8 W8A8.

## Capacidades

- Generación de texto y razonamiento multi-paso, con cabecera MTP para decodificación especulativa.
- Procesamiento de imagen y texto (pipeline image-text-to-text), con torre de visión en BF16.
- Razonamiento matemático: GSM8K del 95,3% en esta variante.
- Capacidad de agente y razonamiento encadenado heredada del modelo base, incluida la cabecera MTP para generación acelerada.
- Soporte de tool calling y function calling: no confirmado explícitamente en la información disponible.
- Capacidades multilingües: no disponible.
- Modo thinking: no disponible en la información proporcionada.
- Inferencia servida vía API compatible con OpenAI a través de vLLM.

## Casos de uso

- Despliegue de un MoE multimodal de 35B en un único dispositivo: la conversión cabe en una DGX Spark (GB10, 128 GB de memoria unificada) con 44,45 GB de checkpoint, lo que permite servir un modelo grande sin clúster multi-GPU.
- Servicio de chat multimodal en local: al usar el pipeline image-text-to-text, se puede exponer un endpoint compatible con OpenAI mediante `vllm/vllm-openai:qwen4` y atender consultas que combinen imagen y texto con contexto de conversación.
- Razonamiento matemático asistido: con GSM8K del 95,3% y solo 1,06 puntos por debajo de la versión FP8 oficial, es adecuado para tutores o asistentes de resolución de problemas donde el coste por token importa.
- Prototipado de agentes con decodificación especulativa: la cabecera MTP permite generar varios tokens por paso, útil en pipelines de agentes con muchas llamadas cortas donde la latencia de decodificación domina.
- Evaluación de cuantización en investigación: el manifiesto `mxwave-manifest.json` registra el SQNR por matriz, lo que facilita estudios de degradación por capa y comparaciones entre esquemas de precisión mixta.
- Inferencia con la tabla n-grama en disco: vLLM puede mantener los 20,5 GB de la tabla PLE/Engram fuera de memoria, lo que libera VRAM para lotes mayores o contextos más largos en el mismo dispositivo.
- Pruebas de compatibilidad de kernels Blackwell: sirve como banco de pruebas para `MarlinExperts` y `CutlassFP8ScaledMMLinearKernel` en SM121 antes de adoptar configuraciones similares en producción.

## Benchmarks y rendimiento

| Benchmark | Este modelo (MXFP4 + FP8 attn + FP8 PLE) | Qwen4-35B-A3B FP8 oficial | MXFP4 + FP8 attn (PLE BF16) | MXFP4 solo |
|---|---:|---:|---:|---:|
| GSM8K | 95,3% | 96,4% | 95,6% | 96,3% |
| Throughput (1 stream, DGX Spark) | ~60 tok/s | no disponible | no disponible | no disponible |

La diferencia de 1,06 puntos frente al FP8 oficial tiene un p-valor pareado de 0,049 según el autor. Los datos de velocidad y aceptación de borradores se midieron con la cabecera MTP anterior y no se han vuelto a medir tras la actualización del 9 de diciembre de 2026.

## Requisitos de hardware

- VRAM estimada: el checkpoint ocupa 41,40 GiB indexados; con la tabla n-grama en disco (20,5 GB) el peso en memoria se reduce de forma significativa, aunque la información disponible no detalla la cifra exacta en ejecución.
- GPU recomendadas: DGX Spark (GB10 / SM121) es el único dispositivo probado oficialmente. Los kernels empleados (`MarlinExperts`, `CutlassFP8ScaledMMLinearKernel`) apuntan a arquitectura Blackwell.
- GPU de consumo: no confirmado; el autor no reporta pruebas en RTX 4090 u otras consumer. El tamaño del checkpoint y la dependencia de kernels Blackwell hacen improbable un despliegue directo en GPUs de 24 GB sin cuantización adicional.
- Opciones de despliegue: imagen `vllm/vllm-openai:qwen4` (fijada por digest en el ejemplo del autor), con `VLLM_USE_RUST_FRONTEND=1` y `HF_HUB_OFFLINE=1`. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: aproximadamente 60 tok/s en un solo stream sobre una DGX Spark. No hay datos de throughput con lotes grandes ni de latencia de primer token.
- Descarga: se recomienda `HF_XET_HIGH_PERFORMANCE=1` con `hf download`; el autor indica 44,45 GB de descarga.

## Comparativa con modelos similares

| Modelo | Parametros | Precision | GSM8K | Licencia | Disponibilidad |
|---|---|---|---:|---|---|
| Este modelo (MXFP4 + FP8 attn + FP8 PLE) | 40,7B totales / 3B activos | MXFP4 + FP8 | 95,3% | Apache 2.0 | Hugging Face, vLLM |
| Qwen4-35B-A3B-FP8 (oficial) | 40,7B totales / 3B activos | FP8 | 96,4% | Apache 2.0 | Hugging Face, vLLM |
| Qwen4-35B-A3B-MXFP4-FP8Attn-MxWave | 40,7B totales / 3B activos | MXFP4 + FP8 attn, PLE BF16 | 95,6% | Apache 2.0 | Hugging Face, vLLM |
| Qwen4-35B-A3B-MXFP4-MxWave | 40,7B totales / 3B activos | MXFP4 | 96,3% | Apache 2.0 | Hugging Face, vLLM |

La comparativa se limita a las variantes del mismo modelo base publicadas por el autor y a la versión oficial FP8 de Qwen; la información disponible no incluye modelos de otros fabricantes con los que contrastar.

## Limitaciones y advertencias

- Release temprana y experimental: el propio autor la etiqueta como "early release — smallest variant" y advierte de que no es una release oficial de Qwen ni de Alibaba.
- Pérdida de precisión medible: 1,06 puntos en GSM8K respecto al FP8 oficial, con p-valor de 0,049, en el límite de significación estadística. El SQNR medio de los expertos MXFP4 es de 18,90 dB (aproximadamente 11,35% de error relativo de pesos), con un mínimo de 17,39 dB.
- Datos de velocidad obsoletos: las cifras de throughput y aceptación de borradores se midieron con la cabecera MTP anterior y no se han revalidado tras la actualización del 9 de diciembre de 2026.
- Dependencia de hardware específico: solo se ha probado en DGX Spark (GB10 / SM121); el comportamiento en otras GPUs, incluidas las de consumo, no está documentado.
- Idiomas soportados no disponibles: la model card no declara cobertura lingüística, lo que impide garantizar calidad multilingüe en producción.
- Longitud de contexto no disponible: no se especifica la ventana máxima, un dato crítico para planificar aplicaciones con contexto largo.
- Riesgo de alucinación: inherente a los modelos de lenguaje; la cuantización agresiva de los expertos puede aumentar la degradación en tareas de razonamiento de cola larga.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero al ser una conversión no oficial conviene verificar las condiciones del modelo base Qwen4-35B-A3B antes de desplegar.
- Mantenimiento incierto: al ser un proyecto independiente con 0 likes y 152 descargas en el momento de la consulta, no hay garantía de actualizaciones ni soporte.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kirillbilchenko/Qwen4-35B-A3B-MXFP4-FP8Attn-FP8PLE-MxWave
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Versión FP8 oficial de Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Variante MXFP4 + FP8 attn con tabla PLE en BF16: https://huggingface.co/kirillbilchenko/Qwen4-35B-A3B-MXFP4-FP8Attn-MxWave
- Variante MXFP4: https://huggingface.co/kirillbilchenko/Qwen4-35B-A3B-MXFP4-MxWave
- Herramienta MxWave: https://github.com/kirillbilchenko/MxWave
