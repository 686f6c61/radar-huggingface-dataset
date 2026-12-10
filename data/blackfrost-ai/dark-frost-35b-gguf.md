# Blackfrost-AI/Dark-Frost-35B-GGUF

## Resumen

Dark-Frost-35B-GGUF es una cuantización GGUF del checkpoint experimental Dark-Frost-35B, desarrollado por Blackfrost AI sobre el modelo base Qwen/Qwen4-35B-A3B. Se trata de un modelo de mezcla de expertos (MoE) con 56.376 millones de parámetros totales y aproximadamente 3.000 millones activos por token, orientado a tareas de ciberseguridad, investigación OSINT, forense digital e inteligencia de amenazas. La model card lo describe como un ajuste PLE (Per-Layer Embedding) de capa 1 que preserva el resto de pesos del modelo base sin modificar, con el objetivo de reducir la fricción de rechazo respecto a su predecesor Cyber-Frost-35B.

El checkpoint se distribuye exclusivamente como GGUF cuantizado en `UD-IQ4_XS` con imatrix dinámica, dividido en dos shards que suman 19,11 GiB de núcleo más 10,73 GiB de tabla PLE offloadable a SSD, además de un proyector de visión `mmproj-BF16` de 0,84 GiB. La arquitectura subyacente es un transformer MoE con atención lineal GDN, predicción multi-token (MTP) integrada y una ventana de contexto declarada de 1M tokens. El acceso está controlado manualmente mediante gating en Hugging Face.

Su relevancia actual radica en que combina un tamaño efectivo pequeño (3B activos) con una huella de memoria que puede ejecutarse en GPUs de consumo mediante offload parcial de expertos a CPU, manteniendo capacidades multimodales y de razonamiento extendido. La licencia Apache 2.0 del modelo base facilita su evaluación, aunque el autor impone condiciones adicionales de acceso mediante el gating.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención lineal GDN, MTP integrado y PLE (Per-Layer Embedding) |
| Parametros totales | 56.376.690.560 (56,4B) |
| Parametros activos | ~3B (modelo MoE 35B-A3B) |
| Longitud de contexto | 1M tokens (declarado en tags: `1m-context`) |
| Tipos de cuantizacion | `UD-IQ4_XS` dinámica con imatrix, `IQ4_NL` para tabla PLE, `Q8_0` para atención, `BF16`/`F16`/`F32` para puente PLE y proyector de visión, `Q5_K` para bloque MTP |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 (con gating manual de acceso) |
| Formato de pesos | GGUF (2 shards + mmproj + SHA256SUMS) |

## Arquitectura y entrenamiento

El modelo se construye sobre Qwen4-35B-A3B, un MoE de 56,4B parámetros totales con aproximadamente 3B activos por token, que combina atención estándar con capas de atención lineal GDN y predicción multi-token (MTP) integrada en el bloque 40. La innovación específica de Dark-Frost consiste en el ajuste de un puente PLE (Per-Layer Embedding) de capa 1 de solo 21,03 millones de parámetros, manteniendo byte a byte el resto de componentes: 10.240 expertos enrutados, 31 tensores MTP, 333 tensores del codificador de visión y 128 shards de tabla n-gram PLE offloadables a CPU.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO para el ajuste. La model card menciona únicamente el ajuste PLE de capa 1 con el objetivo declarado de reducir la fricción de rechazo frente a Cyber-Frost-35B. La cuantización se generó con llama.cpp usando una imatrix de 120 chunks calculada sobre el BF16 del modelo, con precisión dinámica por tensor y preservación sin cuantizar del puente PLE ajustado.

## Capacidades

- Generación de texto conversacional multi-turno con ventana de contexto de hasta 1M tokens.
- Razonamiento extendido con modo "xhigh" declarado en los tags.
- Procesamiento multimodal imagen-texto mediante el proyector `mmproj-BF16`.
- Capacidades orientadas a ciberseguridad: análisis de amenazas, investigación OSINT y forense digital.
- Decodificación especulativa mediante cabecera MTP opcional (`mtp-Dark-Frost-35B-Q8_0.gguf`).
- Soporte de ejecución local vía llama.cpp con offload parcial de expertos a CPU y mmap de la tabla PLE desde SSD.
- Capacidades multilingües limitadas al inglés según los metadatos del modelo.
- No se documenta explícitamente soporte de tool calling o function calling en la información disponible.

## Casos de uso

- Investigación OSINT autorizada: el modelo puede procesar grandes volúmenes de texto y fuentes abiertas dentro de una ventana de 1M tokens, adecuado para correlacionar información de múltiples fuentes en un único contexto.
- Análisis de inteligencia de amenazas: con su ajuste orientado a ciberseguridad, puede resumir y clasificar indicadores de compromiso, informes de incidentes y reportes de threat intelligence.
- Forense digital en entornos controlados: la capacidad de razonamiento extendido y el contexto largo permiten analizar logs extensos o volcados de texto de investigación.
- Evaluación de seguridad en laboratorio: al ser un checkpoint experimental con menor fricción de rechazo, puede emplearse en pruebas de concepto de análisis de vulnerabilidades dentro de entornos autorizados.
- Procesamiento de documentos con imágenes: gracias al proyector de visión, puede extraer información de capturas, diagramas o documentos escaneados en flujos de investigación.
- Despliegue local en hardware de estudiante: con 3,37 GiB en configuración híbrida CPU/GPU, es viable en GPUs de 4-16 GB para prototipado e investigación sin infraestructura dedicada.
- Generación asistida en pipelines de análisis: la cabecera MTP permite decodificación especulativa para acelerar la generación en entornos de llama.cpp.

## Benchmarks y rendimiento

La model card menciona una sección de "benchmarks verificados frente a stock" pero no se incluyen en la información proporcionada los valores numéricos concretos. No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: 19,11 GiB para el núcleo completo en GPU; 20,86 GiB con offload total y visión; 3,37 GiB en configuración híbrida con offload de expertos a CPU.
- La tabla PLE (10,73 GiB) puede mapearse desde SSD mediante mmap, reduciendo la presión sobre VRAM.
- GPU recomendadas: 24 GB VRAM (RTX 4090, A100 40GB, H100) para offload completo con visión; GPUs de 8-16 GB para configuración híbrida con offload de MoE a CPU.
- Cabe en GPUs de consumo como RTX 3060 12GB, RTX 4070, RTX 4080 y RTX 4090 en distintas configuraciones.
- Opciones de despliegue: llama.cpp (`llama-server`), compatible con decodificación especulativa MTP mediante `--spec-type draft-mtp`.
- No se documentan latencias ni throughput concretos en la información disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Dark-Frost-35B-GGUF | 56,4B | ~3B | 1M | Apache 2.0 + gating | GGUF | Ajuste PLE experimental, multimodal, enfoque ciberseguridad |
| Qwen4-35B-A3B (base) | 56,4B | ~3B | no disponible | Apache 2.0 | safetensors | Modelo base sin ajuste PLE ni gating |
| Cyber-Frost-35B | no disponible | no disponible | no disponible | no disponible | no disponible | Predecesor con mayor fricción de rechazo según la model card |

No se dispone de datos de benchmarks comparativos en la información proporcionada para establecer diferencias cuantitativas de rendimiento entre estos modelos.

## Limitaciones y advertencias

- Checkpoint declarado como 100% experimental: el ajuste PLE de capa 1 no ha sido validado de forma extensa y el autor recomienda validación en entornos controlados antes de uso en producción.
- Acceso restringido mediante gating manual: es necesario solicitar acceso y confirmar uso legítimo, lo que limita la distribución automatizada.
- Solo soporta inglés según los metadatos, lo que restringe su uso en entornos hispanohablantes sin adaptación.
- Orientado a ciberseguridad e investigación: la reducción deliberada de fricción de rechazo implica mayor riesgo de generar contenido sensible; requiere supervisión humana y marcos legales estrictos.
- Riesgo de alucinación inherente a modelos de lenguaje, no cuantificado en la información disponible.
- Licencia Apache 2.0 del modelo base, pero las condiciones de acceso del autor pueden imponer restricciones adicionales de uso.
- La decodificación especulativa MTP requiere configuración adicional y una cabecera separada de 1,86 GiB.
- El offload de la tabla PLE a SSD puede degradar el rendimiento si el almacenamiento no es suficientemente rápido.

## Enlaces

- Hugging Face: https://huggingface.co/Blackfrost-AI/Dark-Frost-35B-GGUF
- Modelo BF16 de referencia: https://huggingface.co/Blackfrost-AI/Dark-Frost-35B
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
