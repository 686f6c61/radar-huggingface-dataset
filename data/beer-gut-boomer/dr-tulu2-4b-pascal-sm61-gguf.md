# Beer-Gut-Boomer/DR-Tulu2-4B-Pascal-sm61-GGUF

## Resumen

DR-Tulu2-4B-Pascal-sm61-GGUF es una release de cuantización GGUF del modelo allenai/DR-Tulu2-4B, preparada por el usuario Beer-Gut-Boomer dentro de su iniciativa Pascal Factory. El objetivo no es crear un modelo nuevo, sino adaptar el modelo base de AllenAI para que funcione de forma fiable en GPUs NVIDIA de arquitectura Pascal (sm_61, familias GP108 a GP102) y en equipos con CPU antiguas AVX1, donde las cuantizaciones comunitarias habituales rinden peor o no funcionan.

El repositorio ofrece cuatro variantes en formatos lineales Q4_K_M, Q6_K y Q8_0, con pesos en GGUF v3 y la garantía de no contener tensores BF16, F16, IQ*, Q3_K, Q5_K ni MXFP4, verificada mediante un script de auditoría y sumas SHA256. Además, el autor aplicó un LoRA de 140 pasos orientado a código y tool calling sobre proyecciones de atención (r=16, alfa=32), calibró una matriz de importancia iMatrix sobre un corpus de unos 630K tokens y fusionó los adaptadores en FP64 antes de recuantizar.

Su relevancia actual es práctica: permite ejecutar un modelo de 4B parámetros orientado a razonamiento y uso de herramientas en tarjetas de 4 a 6 GB de VRAM como GTX 1050 Ti, P2000, P2200 o GTX 1060, con una ventana de contexto oficial de 16.384 tokens y un presupuesto de razonamiento de 16.384 tokens según la documentación del autor.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base allenai/DR-Tulu2-4B; arquitectura interna no detallada en la información disponible) |
| Parámetros totales | 4B (según el nombre del modelo base; recuento de parámetros no verificado en la información disponible) |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 16.384 tokens (contexto oficial) y 16.384 tokens de presupuesto think |
| Tipos de cuantización | Q4_K_M (2,37 GiB), Q6_K (3,23 GiB), Q8_0 (4,17 GiB) y Q8_0 de Tier-3 (5,91 GiB) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF v3 (llama.cpp), con normas y routers en F32 |

## Arquitectura y entrenamiento

El modelo parte de allenai/DR-Tulu2-4B, un modelo de 4B parámetros orientado a generación de texto, razonamiento y uso de herramientas. La información disponible no detalla la arquitectura interna del modelo base (número de capas, cabezas, tipo de atención ni composición del corpus de preentrenamiento), por lo que esos datos deben consultarse en la model card original de AllenAI.

Sobre ese modelo base, el autor aplica un pipeline propio en tres pasos. Primero, un ajuste LoRA de 140 pasos sobre las proyecciones q_proj, k_proj, v_proj y o_proj (r=16, lora_alpha=32, learning rate 2e-5 con schedule coseno) con 3.783 ejemplos verificados de código y llamadas a herramientas en formato de etiquetas tool_call, sin solapamiento con el conjunto de evaluación coding_eval_v1. Segundo, una calibración iMatrix de llama-imatrix sobre un corpus de aproximadamente 630K tokens compuesto por un 40% de Python, C++17 y CUDA sm_61, un 25% de tool_call y JSON, un 20% de matemáticas y razonamiento y un 15% de prosa. Tercero, la fusión de los adaptadores en FP64 y la recuantización a formatos lineales Q4_K, Q6_K y Q8_0 compatibles con Pascal, con normas y routers en F32.

El repositorio documenta además cuatro niveles de optimización (Tier-1 a Tier-4). Solo el fichero dr-tulu2-4b-PF-Q8_0.gguf (5,91 GiB) alcanza el Tier-3, con iMatrix en FP64 y DoRA de 250 pasos (r=16, alfa=32, fusión en FP64 con CUDA); las variantes Q4_K_M, Q6_K y Q8_0 de menor tamaño son Tier-1, es decir, recuantización directa sin iMatrix ni adaptadores. No se menciona en la información disponible el uso de RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto conversacional en inglés y otros idiomas no especificados (idiomas no disponibles en la información).
- Razonamiento multi-paso con un presupuesto de 16.384 tokens de modo think.
- Generación y edición de código, reforzada por el LoRA de código del pipeline (Python, C++17, CUDA sm_61).
- Soporte de tool calling y function calling con salidas en formato tool_call y JSON.
- Flujos de agente con múltiples llamadas a herramientas encadenadas.
- Matemáticas y razonamiento cuantitativo, presentes en el corpus de calibración iMatrix.
- Ejecución en llama.cpp y compatibilidad con endpoints estándar (etiqueta endpoints_compatible).
- Optimización específica para GPUs Pascal sm_61 con instrucciones dp4a y para hosts AVX1 sin AVX2 ni FMA.

## Casos de uso

- Asistente de código en estaciones de trabajo antiguas: un equipo con GTX 1060 o P2200 puede ejecutar la variante Q4_K_M (2,37 GiB) para autocompletar, explicar y refactorizar código Python y C++ en local, sin depender de la nube.
- Agente de automatización con herramientas: gracias al ajuste específico en tool_call y JSON, el modelo puede orquestar llamadas a APIs, consultas a bases de datos o comandos de shell en pipelines de agentes.
- Atención al cliente con contexto largo: los 16.384 tokens de ventana permiten mantener conversaciones multi-turno con historial extenso y documentos adjuntos en un solo contexto.
- Generación de documentación técnica: el modelo puede redactar guías, comentarios de código y documentación de API a partir de fragmentos de código y especificaciones, aprovechando el corpus de prosa del iMatrix.
- Prototipado de razonamiento matemático: con el modo think de 16.384 tokens, es adecuado para resolver problemas de varios pasos en local antes de escalar a modelos mayores.
- Despliegue en entornos aislados o air-gapped: al ser un GGUF Apache-2.0 ejecutable con llama.cpp, se puede distribuir en instalaciones sin acceso a internet y con hardware modesto.
- Evaluación comparativa de cuantizaciones: el repositorio incluye cuatro variantes con distintos niveles de optimización, útil para medir el impacto de iMatrix y DoRA frente a la recuantización directa en la misma máquina.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card documenta únicamente el pipeline de optimización y los ficheros resultantes, sin métricas de MMLU, HumanEval, GSM8K ni comparativas numéricas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: unos 2,5-3 GB con Q4_K_M (2,37 GiB de pesos), 3,5-4 GB con Q6_K (3,23 GiB), 4,5-5 GB con Q8_0 (4,17 GiB) y 6-6,5 GB con el Q8_0 Tier-3 (5,91 GiB), añadiendo margen para el contexto KV.
- GPUs recomendadas: GT 1030, GTX 1050 Ti, GTX 1060, Quadro P2000 y P2200 para el tier de 2-6 GB; también son compatibles GTX 1070/1080, Quadro P5000/P6000, GTX 1080 Ti y Tesla P40.
- Cabe en GPU de consumo: sí, en GTX 1050 Ti (4 GB) con Q4_K_M y en GTX 1060 (6 GB) con Q4_K_M o Q6_K; el Q8_0 de 4,17 GiB requiere al menos 6 GB.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), servidores compatibles con endpoints estándar y entornos con stack CUDA 12.6-12.9 y driver 580 LTS o nvdriver P2P según la documentación del autor.
- Latencia y throughput estimados: no disponibles en la información proporcionada.
- Requisito adicional: el pipeline está pensado para hosts con AVX1 y F16C, sin AVX2, FMA ni BMI2; en equipos más modernos funcionará igualmente, pero sin las ventajas específicas de la optimización.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| DR-Tulu2-4B-Pascal-sm61-GGUF (este) | 4B | 16.384 | Apache-2.0 | Hugging Face, GGUF | Cuantizaciones auditadas para Pascal sm_61 y AVX1, con LoRA de código y iMatrix |
| allenai/DR-Tulu2-4B | 4B | No disponible en esta ficha | Apache-2.0 (según el repo derivado) | Hugging Face | Modelo base original en pesos de precisión completa; sin optimización Pascal |
| Otras cuantizaciones GGUF comunitarias del mismo base | 4B | Heredado del base | Apache-2.0 | Hugging Face | Orientadas a Ampere/Hopper y AVX2; pueden incluir tensores IQ*, Q3_K o Q5_K no compatibles con el perfil auditado |
| Modelos comparables de 4B (p. ej. familias Qwen o Llama de tamaño similar) | 4B | Variable | Variable | Hugging Face | No disponible en la información proporcionada para una comparación numérica |

No hay datos de rendimiento comparado en la información disponible, por lo que la comparativa se limita a parámetros, contexto, licencia y disponibilidad.

## Limitaciones y advertencias

- El recuento de parámetros de 4B procede del nombre del modelo base y no está verificado; no debe usarse para inferir el tamaño exacto de pesos ni la VRAM.
- No se especifican los idiomas soportados; el corpus de calibración iMatrix está mayoritariamente en inglés, por lo que el rendimiento en castellano puede ser inferior.
- Riesgo de alucinación inherente a modelos de 4B parámetros, especialmente en matemáticas avanzadas, código complejo y contextos muy largos.
- Las cuantizaciones Q4_K_M y Q6_K son Tier-1 (sin iMatrix ni LoRA), por lo que su calidad puede ser inferior a la del Q8_0 Tier-3, que sí incorpora el pipeline completo.
- El LoRA de código y tool calling se entrenó sobre 3.783 ejemplos, un volumen reducido; puede no generalizar bien a dominios de programación alejados de Python, C++17 y CUDA.
- Los sesgos del modelo base de AllenAI no se documentan en la información disponible y deben evaluarse antes de usarlo en producción.
- Licencia Apache-2.0: permite uso comercial con atribución, pero conviene revisar las condiciones del modelo base y de los datasets de entrenamiento originales.
- El pipeline depende de un stack concreto (driver 580 LTS o nvdriver P2P, CUDA 12.6-12.9); versiones fuera de ese rango no están garantizadas.
- La fecha de creación (2026-12-14) y actualización (2026-12-28) indican una release muy reciente, con 5.140 descargas y 0 likes: hay poca validación externa todavía.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Beer-Gut-Boomer/DR-Tulu2-4B-Pascal-sm61-GGUF
- Modelo base: https://huggingface.co/allenai/DR-Tulu2-4B
- Guía de arquitectura Pascal sm_61 y auditoría: https://huggingface.co/spaces/Beer-Gut-Boomer/Pascal-sm61-Architecture-Guide
- Hub visual sm_61 y GPU Finder: https://beer-gut-boomer-pascal-sm61-architecture-guide.static.hf.space/index.html
- Pipeline FP64: https://beer-gut-boomer-pascal-sm61-architecture-guide.static.hf.space/training.html
- Colección Tier Starter HomeLab: https://huggingface.co/collections/Beer-Gut-Boomer/pascal-factory-starter-homelab-tier-26-gb-6b28a1ba8bb41edf8ce0929f
- Colección completa sm_61: https://huggingface.co/collections/Beer-Gut-Boomer/pascal-factory-by-beer-gut-boomer-complete-sm-61-suite-6b201cb3437f5c528d392120
