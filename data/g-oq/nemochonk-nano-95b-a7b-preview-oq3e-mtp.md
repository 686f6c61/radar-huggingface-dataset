# g-oQ/NemoChonk-Nano-95B-A7B-Preview-oQ3e-mtp

## Resumen

NemoChonk-Nano-95B-A7B-Preview-oQ3e-mtp es una cuantización mixta del modelo base `mistralai/NemoChonk-Nano-95B-A7B-Preview`, publicada por el usuario g-oQ. Se trata de un checkpoint derivado, no de un modelo entrenado desde cero: el autor ha aplicado la herramienta oQ (oMLX v0.8.9) para comprimir los pesos del modelo original a una media efectiva de 3,992 bits por peso, reduciendo el almacenamiento total a 49,980 GB (46,548 GiB) frente a los ~200 GB que ocuparía en BF16 un modelo de 100.162B parámetros lógicos.

La nomenclatura del ID (`95B-A7B`) sugiere una arquitectura de mezcla de expertos (MoE) con aproximadamente 95B parámetros totales y 7B activos por token, aunque esta interpretación no está confirmada en la información disponible. El checkpoint incluye además una cabeza MTP (multi-token prediction) de 3,3B parámetros y un componente de visión de 1,67B parámetros, lo que apunta a un modelo multimodal con decodificación especulativa nativa.

Su relevancia práctica radica en que permite ejecutar un modelo de escala ~100B en hardware con menos de 50 GB de almacenamiento disponible, con cuantización adaptativa por capas (3-bit, MXFP4, 8-bit y BF16 según sensibilidad) y orientado al ecosistema MLX de Apple Silicon. Al ser un checkpoint cuantizado derivado, su utilidad depende completamente del modelo base y de la fidelidad de la cuantización.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE) inferida del ID; no confirmada en la model card |
| Parámetros totales | 100.162B lógicos (95.192B lenguaje + 1.670B visión + 3.300B MTP) |
| Parámetros activos | ~7B (inferido del sufijo A7B; no confirmado) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Mixta: affine 3-bit (grupo 64), MXFP4 (grupo 32), affine 8-bit (grupo 64), BF16 y FP32; media efectiva 3,992 bits/peso |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors, librería MLX |
| Tamaño del repositorio | 50,0 GB (49,980 GB / 46,548 GiB) |
| Modelo base | mistralai/NemoChonk-Nano-95B-A7B-Preview |

## Arquitectura y entrenamiento

El checkpoint es una cuantización del modelo base `mistralai/NemoChonk-Nano-95B-A7B-Preview`, no un entrenamiento nuevo. La model card no documenta datos de entrenamiento, número de tokens, composición del dataset ni procesos de alineación (RLHF, DPO) del modelo original; toda esa información debe consultarse en la ficha del modelo base.

La distribución de bits de la cuantización es la siguiente: 90,194B parámetros (90,048%) en affine 3-bit con grupo 64 (3,50 bits efectivos), 3,221B parámetros (3,216%) en MXFP4 con grupo 32 (4,25 bits efectivos), 4,997B parámetros (4,989%) en affine 8-bit con grupo 64 (8,50 bits efectivos), 1,750B parámetros (1,747%) mantenidos en BF16 y una fracción despreciable en FP32. Este esquema mixto concentra la precisión en las capas más sensibles mientras comprime agresivamente el grueso de la red.

El checkpoint incorpora una cabeza MTP (multi-token prediction) de 3,300B parámetros (1,815 GB), lo que sugiere que el modelo base está diseñado para decodificación especulativa o generación paralela de varios tokens por paso. También incluye un codificador de visión de 1,670B parámetros (3,339 GB), confirmando capacidad multimodal. La cuantización se realizó con oQ (oMLX v0.8.9) y el autor advierte de que los pesos se re-cuantizaron el 2026-12-23, por lo que copias anteriores deben descargarse de nuevo.

## Capacidades

- Generación de texto y razonamiento en un modelo de escala ~100B comprimido a ~3,99 bits/peso efectivos.
- Capacidad multimodal de visión: el checkpoint incluye un codificador visual de 1,670B parámetros (procesamiento de imágenes).
- Decodificación especulativa mediante cabeza MTP de 3,300B parámetros, orientada a reducir latencia en generación autoregresiva.
- Ejecución nativa en Apple Silicon a través de la librería MLX.
- Capacidades de tool calling, agentes, multi-step reasoning y cobertura multilingüe: no disponibles en la información proporcionada; deben verificarse en el modelo base.
- Modo de razonamiento explícito (etiquetas think): no disponible en la información proporcionada.

## Casos de uso

- Inferencia local en Mac con Apple Silicon: el checkpoint de 46,548 GiB puede cargarse en equipos con memoria unificada de 64 GB o superior (Mac Studio M2/M3 Ultra), permitiendo ejecutar un modelo de escala ~100B sin GPU dedicada gracias al backend MLX.
- Prototipado de aplicaciones multimodales: el codificador de visión integrado permite construir asistentes que procesen imágenes y texto en un único modelo, útil para demos de análisis documental o descripción de imágenes en entornos de desarrollo con hardware Apple.
- Evaluación de fidelidad de cuantizaciones agresivas: investigadores interesados en cuantización mixta pueden comparar este checkpoint (3,992 bits/peso) frente al modelo base en BF16 para medir la degradación en tareas de razonamiento, código o matemáticas.
- Generación acelerada con MTP: la cabeza de multi-token prediction permite experimentar con decodificación especulativa en pipelines de generación de texto donde la latencia por token es crítica, siempre que el runtime MLX soporte esta característica.
- Servicio de chat interno con privacidad de datos: al ejecutarse en local sin dependencia de API externa, es adecuado para entornos donde los datos no pueden salir de la infraestructura, como prototipos de asistencia interna sobre documentación corporativa.
- Benchmarking de despliegue en memoria unificada: sirve como referencia para medir throughput y consumo de memoria de un modelo de ~100B cuantizado a ~4 bits en MLX, informando decisiones de arquitectura de hardware para proyectos de IA local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente documenta la distribución de bits y el tamaño del checkpoint; no incluye evaluaciones de MMLU, HumanEval, GSM8K ni comparativas con el modelo base en BF16.

## Requisitos de hardware

- VRAM/memoria unificada estimada para inferencia: el checkpoint ocupa 46,548 GiB en disco; en carga requiere al menos esa cantidad más overhead de activaciones y KV cache, por lo que se recomienda un mínimo de 64 GB de memoria unificada.
- GPU recomendadas: Apple Silicon con memoria unificada de 64 GB o superior (Mac Studio M2 Ultra, M3 Ultra); el formato MLX no está pensado para GPUs NVIDIA/AMD.
- Compatibilidad con GPU de consumo: no cabe en GPUs de consumo con 24 GB (RTX 4090) ni en Mac con 32/36 GB; requiere equipos de gama alta con 64 GB o más.
- Opciones de despliegue: MLX (librería nativa del checkpoint) y oMLX; no se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI, que no soportan el formato MLX de forma directa.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-oQ3e-mtp | 100,162B lógicos (~7B activos inferidos) | No disponible | Mixta, 3,992 bits/peso efectivos | No disponible | Hugging Face (MLX) |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (base) | 100,162B lógicos | No disponible | BF16 original | No disponible | Hugging Face |
| Alternativas de escala ~100B MoE | No disponible | No disponible | No disponible | No disponible | No disponible |

La única comparación directa posible es con el modelo base del que deriva: este checkpoint reduce el almacenamiento de ~200 GB (BF16) a 49,980 GB con una media de 3,992 bits/peso, a costa de una posible degradación de calidad no cuantificada en la información disponible. No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Modelo derivado: es una cuantización del modelo base, no un modelo entrenado; cualquier limitación del original se hereda y puede amplificarse por la compresión a ~4 bits/peso.
- Degradación por cuantización no medida: no hay benchmarks que cuantifiquen la pérdida de calidad frente al modelo base en BF16; el 90% de los pesos está en 3-bit, lo que puede afectar tareas sensibles a precisión numérica.
- Licencia no especificada: la model card no indica licencia, por lo que no se puede confirmar el uso comercial; debe verificarse en la ficha del modelo base `mistralai/NemoChonk-Nano-95B-A7B-Preview`.
- Idiomas no documentados: no se especifica cobertura lingüística; el comportamiento en castellano no está garantizado.
- Contexto no documentado: se desconoce la longitud máxima de contexto, lo que impide planificar aplicaciones con ventanas largas.
- Dependencia del ecosistema MLX: el checkpoint no es directamente utilizable en vLLM, llama.cpp, Ollama o TGI; requiere Apple Silicon y la librería MLX.
- Versión re-cuantizada: el autor advierte de que los pesos se actualizaron el 2026-12-23; copias anteriores pueden estar obsoletas o presentar diferencias.
- Sin métricas de rendimiento: no hay datos de latencia, throughput ni benchmarks publicados, lo que dificulta evaluar su idoneidad en producción.
- Riesgo de alucinación: no evaluado en la información disponible; aplicable el riesgo general de los modelos de lenguaje de gran escala.

## Enlaces

- Hugging Face: https://huggingface.co/g-oQ/NemoChonk-Nano-95B-A7B-Preview-oQ3e-mtp
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Herramienta de cuantización oQ (oMLX): https://github.com/jundot/omlx
