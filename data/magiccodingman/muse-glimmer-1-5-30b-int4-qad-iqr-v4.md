# magiccodingman/Muse-Glimmer-1.5-30B-INT4-QAD-IQR-V4

## Resumen

Muse-Glimmer-1.5-30B-INT4-QAD-IQR-V4 es una conversión comunitaria cuantizada del modelo base meta-models/Muse-Glimmer-1.5-30B-INT4, publicada por el usuario magiccodingman en Hugging Face. Se trata de un modelo de generación de texto de 30.000 millones de parámetros nominales, derivado de un teacher ya cuantizado a INT4 con vocabulario empaquetado QAD, y reempaquetado en formato RAD2 para el runtime Radiance, un fork especializado de vLLM orientado a GPUs AMD ROCm (RDNA4, gfx1201).

El problema que resuelve es la ejecución local de un modelo de 30B en hardware de consumo y estaciones de trabajo AMD, manteniendo una fidelidad alta respecto al teacher INT4. La colección ofrece seis variantes de cuantización (IQ4R, IQ3R-L, IQ3R, IQ3R-S, IQ2R-L e IQ2R) con pesos del target que van de 14,37 GiB a 9,02 GiB, e incorpora decodificación especulativa DFlash2 y torre de visión opcional. Es relevante ahora porque la cuantización IQR V4 reduce la divergencia KL respecto a la versión anterior entre un 10,2 % y un 17,1 %, y permite servir el modelo con 262.144 tokens de contexto por petición en una sola Radeon AI PRO R9700 con 23,03 GiB de VRAM al arranque (perfil IQ4R).

La principal advertencia es que estos archivos no se pueden cargar con Transformers estándar, llama.cpp ni vLLM sin parches: requieren Radiance standalone con soporte de vocabulario QAD empaquetado de Muse.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (detalles de capas y atención no disponibles); decodificación especulativa DFlash2 y torre de visión opcional |
| Parametros totales | 30B (según nombre del modelo; desglose no disponible) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | Hasta 262.144 tokens por petición en el perfil medido de Radiance 2.14 |
| Tipos de cuantizacion | INT4 QAD (teacher); variantes IQR V4: IQ4R, IQ3R-L, IQ3R, IQ3R-S, IQ2R-L, IQ2R; KV cache en INT8 en el perfil medido |
| Idiomas soportados | no disponible (el panel de evaluación incluye texto multilingüe) |
| Licencia | apache-2.0 |
| Formato de pesos | RAD2 (archivos .rad del runtime Radiance); no compatible con safetensors/GGUF estándar |

Datos adicionales de tamaño (en GiB, según la model card):

| Variante | Pesos GPU con DFlash2 | Descarga completa | Texto + DFlash2 | Texto + visión | Solo texto |
|---|---:|---:|---:|---:|---:|
| IQ4R | 14,37 | 18,972 | 15,392 | 17,266 | 13,685 |
| IQ3R-L | 13,34 | 17,939 | 14,359 | 16,233 | 12,653 |
| IQ3R | 12,26 | 16,862 | 13,281 | 15,155 | 11,575 |
| IQ3R-S | 11,25 | 15,844 | 12,264 | 14,137 | 10,557 |
| IQ2R-L | 10,08 | 14,676 | 11,096 | 12,969 | 9,389 |
| IQ2R | 9,02 | 13,614 | 10,033 | 11,907 | 8,327 |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base (número de capas, tipo de atención, dimensiones ocultas ni composición del dataset de entrenamiento). Lo que sí se documenta es el pipeline de cuantización posterior: el modelo parte de un teacher Muse-Glimmer-1.5-30B-INT4 con vocabulario empaquetado QAD y se reempaqueta en archivos RAD2 mediante la metodología IQR V4 del autor. En IQ4R, la variante recomendada, se conserva el vocabulario empaquetado entrenado y se asignan pesos de cinco bits a 20 proyecciones feed-forward adicionales, lo que reduce el KL medio de 0,012979 a 0,010917 sobre 65.536 posiciones evaluadas.

La evaluación de fidelidad se realiza decodificando teacher y target a BF16 con atención y puntuación emparejadas, y midiendo la divergencia KL en nats sobre el vocabulario completo. El panel de evaluación cubre C#, Python, documentación, tareas de agente, libros, matemáticas, JSON, texto multilingüe y contextos largos. La perplejidad del teacher es 3,4582; la de IQ4R es 3,4748 y la de IQ2R asciende a 3,7723, lo que cuantifica la degradación en las variantes más agresivas.

La colección incorpora además dos componentes opcionales: DFlash2, un mecanismo de decodificación especulativa adaptativa que acompaña al modelo para acelerar la generación, y una torre de visión de 3,58 GiB que puede ubicarse en disco NVMe y cargarse bajo demanda en RAM fijada, compartida entre rangos de GPU. El perfil recomendado fija RADIANCE_TOWER_DISK_HOLD_MS=300000 para mantener la torre en memoria hasta cinco minutos después de la última imagen.

## Capacidades

- Generación de texto autoregresiva con ventanas de hasta 262.144 tokens por petición en el perfil medido.
- Procesamiento de imágenes mediante la torre de visión opcional (hasta 4.096 parches por imagen en el perfil medido).
- Decodificación especulativa con DFlash2 para reducir latencia en generación.
- Capacidades multilingües: el panel de evaluación incluye texto multilingüe, aunque no se publica la lista de idiomas.
- Razonamiento y matemáticas: el panel de fidelidad cubre matemáticas y tareas de agente, pero no hay benchmarks de capacidades publicados.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: el panel de evaluación incluye tareas de agente, pero no se documenta soporte explícito de agentes.
- Etiquetas think: no se mencionan en la información disponible.
- Cuantización con vocabulario QAD empaquetado y KV cache INT8 en el runtime medido.

## Casos de uso

- Asistencia de código en local sobre GPU AMD: IQ4R mantiene un 96,95 % de acuerdo top-1 con el teacher INT4 y el panel incluye C# y Python, por lo que es adecuado para autocompletado y revisión de código en estaciones de trabajo con una R9700 sin depender de la nube.
- Procesamiento de documentos largos: con un techo de 262.144 tokens por petición, el modelo puede ingerir contratos, informes o bases de código completas en una sola pasada, lo que evita pipelines de troceado con pérdida de contexto.
- Análisis de capturas y diagramas: la torre de visión de 3,58 GiB permite describir o extraer información de imágenes bajo demanda; cargarla en disco y liberarla tras cinco minutos reduce el coste de memoria si el tráfico visual es intermitente.
- Despliegue multiusuario en una sola GPU: el perfil medido con cuatro slots concurrentes y VRAM de arranque de 23,03 GiB encaja en tarjetas de 24 GiB o más, útil para equipos pequeños que quieran servir un 30B sin clúster.
- Evaluación de cuantizaciones en investigación: las seis variantes con KL, p99 KL, flips de alto margen y perplejidad documentados permiten estudiar el compromiso entre tamaño y fidelidad en un modelo real de 30B.
- Generación de JSON y datos estructurados: el panel de fidelidad cubre JSON y el formato RAD2 admite decodificación especulativa DFlash2, adecuado para tareas de extracción de datos en lote donde la latencia por token importa.
- Prototipado en ROCm/RDNA4: como conversión específica para gfx1201, sirve para validar pipelines de inferencia sobre Radeon AI PRO R9700 antes de trasladarlos a hardware de centros de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la información disponible. Los únicos datos cuantitativos son métricas de fidelidad del target respecto al teacher INT4:

| Variante | KL media | KL p99 | Reducción de KL vs. anterior | Flips de alto margen | Perplejidad | Acuerdo top-1 |
|---|---:|---:|---:|---:|---:|---:|
| IQ4R | 0,010917 | 0,1544 | 15,9 % | 66 | 3,4748 | 96,95 % |
| IQ3R-L | 0,016425 | 0,2285 | 10,2 % | 131 | 3,4799 | 96,20 % |
| IQ3R | 0,026670 | 0,3751 | 17,1 % | 264 | 3,5032 | 95,15 % |
| IQ3R-S | 0,040735 | 0,5810 | 13,6 % | 481 | 3,5446 | 93,90 % |
| IQ2R-L | 0,069978 | 0,9301 | 13,7 % | 896 | 3,6117 | 92,07 % |
| IQ2R | 0,117438 | 1,5638 | 11,9 % | 1.574 | 3,7723 | 89,65 % |
| Teacher INT4 | — | — | — | — | 3,4582 | — |

Mediciones de VRAM al arranque en una Radeon AI PRO R9700 (Radiance 2.14, cuatro slots concurrentes, techo de 262.144 tokens por petición, KV INT8, DFlash2 adaptativo y visión en disco con hasta 4.096 parches):

| Variante | VRAM total al arranque (GiB) |
|---|---:|
| IQ4R | 23,03 |
| IQ3R-L | 22,00 |
| IQ3R | 20,92 |
| IQ3R-S | 19,90 |
| IQ2R-L | 18,73 |
| IQ2R | 17,67 |

## Requisitos de hardware

- VRAM dedicada a pesos GPU (con DFlash2): de 14,37 GiB (IQ4R) a 9,02 GiB (IQ2R); la torre de visión añade 3,58 GiB y el resto corresponde a KV cache y workspace de ejecución.
- VRAM total medida al arranque en una sola R9700: entre 17,67 GiB (IQ2R) y 23,03 GiB (IQ4R) con el perfil concurrente de cuatro slots.
- La configuración medida mantiene los embeddings de tokens en RAM del host, por lo que el presupuesto de memoria del servidor debe contabilizar RAM adicional no cuantificada.
- GPU objetivo de las mediciones: AMD Radeon AI PRO R9700 (ROCm, RDNA4, gfx1201); el autor cita un servidor de dos R9700 para la carga de la torre de visión.
- Compatibilidad con NVIDIA (A100, H100, RTX 4090) o GPUs consumer AMD: no disponible en la información proporcionada.
- Opciones de despliegue: únicamente Radiance standalone 2.14 o superior con soporte de vocabulario QAD empaquetado; llama.cpp, vLLM estándar y Transformers no pueden abrir estos archivos.
- Latencia y throughput: no disponibles; la model card menciona benchmarks de texto con 32 slots, pero no publica cifras en la información proporcionada.
- Tiempo de carga de la torre de visión en NVMe: 0,63 segundos solo para la lectura en el servidor dual-R9700, sin contar el procesamiento de imagen.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Hardware objetivo |
|---|---|---:|---|---|---|
| Muse-Glimmer-1.5-30B-INT4-QAD-IQR-V4 (IQ4R) | 30B | 262.144 tokens por petición (perfil medido) | RAD2 | Apache-2.0 | Radeon AI PRO R9700 (ROCm) |
| Muse-Glimmer-1.5-30B-INT4-QAD-IQ4R-V4-DFlash2-Vision | 30B | No disponible | RAD2 | Apache-2.0 | Radeon AI PRO R9700; 14,37 GiB de pesos GPU con DFlash2 y 0,010917 de KL media |
| Muse-Glimmer-1.5-30B-INT4 (teacher, Meta) | 30B | No disponible | Pesos INT4 con vocabulario QAD empaquetado | No disponible | No disponible; perplejidad de referencia 3,4582 |
| Muse-Glimmer-1.5-30B-INT4-QAD-IQ3R-V4-DFlash2-Vision | 30B | No disponible | RAD2 | Apache-2.0 | 12,26 GiB de pesos GPU con DFlash2; 0,026670 de KL media |

No se dispone de información sobre modelos de terceros comparables en la misma categoría. El teacher meta-models/Muse-Glimmer-1.5-30B-INT4 y el asistente meta-models/Muse-Glimmer-1.5-30B-INT4-assistant figuran como modelos base, pero no se documentan sus especificaciones ni su licencia en la información proporcionada.

## Limitaciones y advertencias

- Incompatibilidad de runtime: los archivos RAD2 requieren Radiance standalone con soporte de vocabulario QAD empaquetado; Transformers, llama.cpp y vLLM estándar fallan al cargarlos.
- Dependencia de hardware muy concreto: las mediciones y el soporte documentado se limitan a AMD ROCm sobre RDNA4 (gfx1201); no hay datos de funcionamiento en otras arquitecturas.
- Riesgo de alucinación y sesgos: no se ha publicado ninguna evaluación de sesgos, seguridad o alucinación; el único criterio de calidad es la divergencia KL frente al teacher, que no mide corrección factual.
- Degradación en cuantizaciones bajas: IQ2R baja el acuerdo top-1 al 89,65 % y multiplica por más de diez la KL media de IQ4R (0,117438 frente a 0,010917), además de 1.574 flips de alto margen frente a 66.
- Idiomas no declarados: la model card no lista los idiomas soportados; el panel de evaluación solo indica que incluye texto multilingüe.
- Contexto efectivo no verificado: el techo de 262.144 tokens corresponde a la configuración del runtime, no a una evaluación publicada de recuperación en ventanas largas.
- Consumo de memoria fuera de la GPU: los embeddings de tokens se mantienen en RAM del host y la torre de visión puede ocupar 3,58 GiB adicionales en RAM fijada durante hasta cinco minutos tras la última imagen.
- Tamaño del repositorio: 255,1 GiB en total, lo que exige planificación de almacenamiento y descarga por componentes individuales.
- Licencia: Apache-2.0 en el repositorio de la conversión; no se documenta la licencia del modelo base meta-models/Muse-Glimmer-1.5-30B-INT4, por lo que conviene verificarla antes de un uso comercial.
- Conversión comunitaria: no es una publicación oficial del desarrollador del modelo base y no se ofrece garantía de soporte ni de actualizaciones.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/magiccodingman/Muse-Glimmer-1.5-30B-INT4-QAD-IQR-V4
- Radiance en GitHub: https://github.com/magiccodingman/vllm-radiance
- Perfil de rendimiento recomendado (Muse IQR V4): https://github.com/magiccodingman/vllm-radiance/blob/main/performance/README.md#refreshed-muse-iqr-v4
- Checksums: ./SHA256SUMS (relativo al repositorio)
- Variante recomendada IQ4R con visión y DFlash2: ./Muse-Glimmer-1.5-30B-INT4-QAD-IQ4R-V4-DFlash2-Vision.rad (relativo al repositorio)
- Versión anterior del README: https://huggingface.co/magiccodingman/Muse-Glimmer-1.5-30B-INT4-QAD-IQR-V4/blob/cd20d3e0f9ce984cdb7edebca31995c093606760/README.md
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-INT4
- Modelo base asistente: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-INT4-assistant
