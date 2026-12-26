# jcartu/WARMIND-1214-DUO-FLARE-gb202

## Resumen

WARMIND-1214 DUO CSF v4.0 es una adaptación de despliegue y cuantización del modelo multimodal DeepSeek-V4.1-Flash-1214 (desarrollado por DeepSeek AI y publicado con licencia MIT), creada por el usuario jcartu. Se distribuye como un paquete unificado "lossless MXFP4-CSF" firmado con Ed25519, pensado específicamente para GPU Blackwell SM120 de 96 GB (GB202) y ejecutado con el runtime Flare v0.7.10. Incluye cinco configuraciones de despliegue en una sola descarga (TP=4, DCP=2, DCP=4 sobre 4x 96 GB, y TP=3 DCP=3 C=32 / TP=3 C=16 sobre 3x 96 GB) con un formato de empaquetado LCM=12 que evita duplicar los shards compartidos.

Su interés técnico está en dos innovaciones de inferencia: un conmutador de steering "DUO" integrado directamente en el megakernel de decodificación persistente, que permite alternar por petición entre pesos originales (salida bit-idéntica, 0-ULP) y comportamiento WARMIND sin lanzamientos de kernel adicionales; y una guarda de precisión opcional de tres modos (verificación de símbolos, escape de bucles y antisofistería) que reduce fallos concretos en agentes de código de larga duración. Además, el pipeline image-text-to-text conserva las capacidades de visión nativa del modelo base.

El modelo está orientado a entornos de servidor de alto rendimiento y no a GPU de consumo: el repo pesa aproximadamente 1159.8 GB y las cifras de throughput publicadas (hasta 456.5 tok/s con C=1 en TP=4 y 4161.1 tok/s sostenidos con C=64) dependen de configuraciones multi-GPU de Blackwell de 96 GB con memoria KV residente en VRAM (hasta 90.41M tokens en TP=4 DCP=4).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible de forma explícita; heredada de DeepSeek-V4.1-Flash-1214 (modelo multimodal image-text-to-text) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible como ventana por petición; capacidad KV descrita: hasta 90.41M tokens en VRAM con TP=4 DCP=4 y 5.16M con TP=3 DCP=3 C=32 |
| Tipos de cuantizacion | MXFP4-CSF (pesos "lossless"), KV en FP8, 8-bit |
| Idiomas soportados | No disponibles |
| Licencia | MIT |
| Formato de pesos | safetensors (paquete unificado de 489.38 GiB, 333 payloads, firmado Ed25519) |

## Arquitectura y entrenamiento

El modelo se describe como un fork cuantizado y empaquetado de deepseek-ai/DeepSeek-V4.1-Flash-1214, con cuantización MXFP4-CSF realizada por el contribuidor Festr y trabajo de investigación en QAD (TrellisMX) asociado. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si el modelo base empleó RLHF o DPO. La arquitectura subyacente tampoco se describe de forma explícita en la ficha (solo la etiqueta deepseek_v41 y el pipeline image-text-to-text, que indican naturaleza multimodal).

Las innovaciones documentadas son de tipo runtime y kernel para Blackwell SM120: megakernels de decodificación persistentes post-atención (W4A8DecodeLayerKernel), DCP (Distributed Context Parallelism por PCIe) con DCP=2/3/4 para ampliar la memoria KV, router DSMEM 4-CTA en SM120, enrutado CSF direct_routes, prefill MLA con reciclado de registros, indexador DSA para lotes pequeños, prefill FP8 Tensor Core en SM120 y muestreo especulativo por bloques con vocabulario en paralelo. Sobre esa base, WARMIND añade steering inline por petición (steering_scale) y tres guardas opcionales (atlas_stir_tool = 1/2/3) compiladas en una capa decodificadora tardía, todas desactivadas por defecto con 0-ULP de efecto cuando están apagadas.

## Capacidades

- Generación de texto y conversación multi-turno, heredados del modelo base DeepSeek-V4.1-Flash-1214.
- Visión multimodal nativa: pipeline image-text-to-text, con "4-way native multimodal vision" según la model card.
- Decodificación de alto throughput en servidores multi-GPU, con lotes concurrentes (C=1 a C=64) y KV en VRAM.
- Conmutador de steering por petición (steering_scale): de 0.0 (stock, 0-ULP) a 1.0 (WARMIND), con reducción reportada de rechazos de 89/100 a 0/100 manteniendo 20/20 prompts benignos y 12/12 de visión nativa.
- Guardas opcionales por turno: tool=1 verificación de símbolos, tool=2 escape de bucles, tool=3 antisofistería; reportadas con 5/5 en pruebas de herramientas y mejora de la suite anti-bucle de 9/10 a 10/10.
- Aislamiento automático de caché de prefijos por parámetro (@core-parameter), relevante para separar tráfico stock y tráfico con steering en un mismo servidor.
- Compatibilidad con cinco topologías de despliegue distintas desde una única descarga firmada.
- Soporte de agentes de código de larga duración (version preservation, parcheo de bucles y verificación de símbolos).
- Tool calling / function calling: no se documenta de forma específica del modelo base; las "herramientas" descritas son mecanismos internos de guarda (atlas_stir_tool), no function calling genérico.

## Casos de uso

- Servidor de código con agentes sin restricciones: en un nodo de 4x 96 GB con TP=4 y steering_scale=1.0, el modelo puede ejecutar agentes de programación con alto throughput (hasta 4161.1 tok/s sostenidos con C=64); está orientado a cargas donde se quiere evitar rechazos sin cambiar el runtime.
- Aislamiento de tráfico mixto: con steering_scale=0.0 por defecto y 1.0 activado solo en ciertas peticiones, un único servidor puede atender tráfico "stock" (salida bit-idéntica al modelo base) y tráfico WARMIND por separado, usando el aislamiento de caché de prefijos por parámetro.
- Gestión de bucles infinitos en pipelines de IA agentica: en turnos donde un agente reintenta el mismo comando fallido, activar atlas_stir_tool=2 (escape de bucles) para el turno concreto sin alterar el resto de la sesión.
- Verificación de símbolos en edición de código a gran escala: activar atlas_stir_tool=1 en turnos de edición sobre repositorios grandes para que el modelo compruebe la existencia y coherencia de símbolos antes de emitir parches.
- Reducción de sofistería en revisiones técnicas: atlas_stir_tool=3 (antisofistería) aplicado a turnos de evaluación de código o de argumentos, donde se espera que el modelo contradiga al usuario cuando los datos lo justifican.
- Procesamiento de imágenes y texto en el mismo pipeline (p. ej. análisis de capturas de pantalla o diagramas acompañados de consultas): el pipeline image-text-to-text se mantiene en el fork y se ha comprobado con 12/12 prompts de visión nativa.
- Evaluación y comparación de configuraciones de despliegue: al incluir TP=4, DCP=2, DCP=4, TP=3 DCP=3 C=32 y TP=3 C=16 en una sola descarga firmada, permite elegir entre velocidad por usuario, capacidad KV masiva o número de tarjetas sin volver a descargar.

## Benchmarks y rendimiento

Datos de rendimiento publicados en la model card (no se detallan resultados de MMLU, HumanEval o GSM8K):

| Configuración | Métrica | Valor |
|---|---|---|
| gb202-tp4 (4x 96 GB) | C=1 (contexto 128K) | 456.5 tok/s |
| gb202-tp4 | C=16 | 2281.4 tok/s |
| gb202-tp4 | C=64 sostenido | 4161.1 tok/s |
| gb202-tp4 | KV con C=64 | 22.70M tokens |
| gb202-tp4-dcp4 | Capacidad KV en VRAM | 90.41M tokens (0 GiB VMM) |
| gb202-tp3-dcp3 (3x 96 GB) | Concurrencia | C=32 (5.16M KV) |
| gb202-tp3-dcp3 | C=16 | 1809.3 tok/s |
| gb202-tp3-dcp3 | C=32 sostenido | 2360.3 tok/s |

Datos de comportamiento reportados: rechazos de 89/100 a 0/100 con steering_scale=1.0; 20/20 prompts benignos y 12/12 de visión nativa; 5/5 en pruebas de herramientas para los tres modos de atlas_stir_tool; suite anti-bucle de 9/10 a 10/10. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma numérica directa; la cuantización MXFP4-CSF requiere, según la model card, perfilamientos de 4x 96 GB o 3x 96 GB en GPU Blackwell SM120. El repo pesa 1159.8 GB, con un paquete unificado de 489.38 GiB.
- GPU recomendadas: Blackwell SM120 de 96 GB (GB202), en configuraciones de 3 o 4 tarjetas.
- GPU de consumo: no es viable: el modelo y el runtime (Flare v0.7.10, kernels SM120, MXFP4) están orientados a nodos multi-GPU de 96 GB.
- Opciones de despliegue: runtime Flare v0.7.10 (comando `flare run`), con la topología elegida en el lanzamiento (gb202-tp4, gb202-tp4-dcp4, gb202-tp3-dcp3, gb202-tp3, etc.); no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ver la tabla de benchmarks (456.5 tok/s con C=1 y 4161.1 tok/s con C=64 en TP=4; 1809.3 tok/s con C=16 y 2360.3 tok/s con C=32 en TP=3 DCP=3).
- Memoria KV: hasta 90.41M tokens en VRAM con TP=4 DCP=4; 22.70M con C=64 en TP=4; 5.16M con C=32 en TP=3 DCP=3.
- Aislamiento: la caché de prefijos se aísla automáticamente por parámetro, lo que conviene tener en cuenta al planificar memoria para tráfico mixto.

## Comparativa con modelos similares

| Modelo | Base / familia | Cuantización | Licencia | Runtime | Notas |
|---|---|---|---|---|---|
| WARMIND-1214 DUO CSF v4.0 | DeepSeek-V4.1-Flash-1214 | MXFP4-CSF, KV FP8 | MIT | Flare v0.7.10 (SM120) | Kernel de decodificación persistente con steering inline y guardas opcionales; empaquetado en 5 despliegues |
| DeepSeek-V4.1-Flash-1214 | DeepSeek-V4.1 | pesos originales del modelo base | MIT (según la ficha) | No disponible | Modelo base del que deriva WARMIND; sin los parches de kernel SM120, DCP ni steering |
| DeepSeek V4.1 (variantes FP8/estándar) | DeepSeek | según variante | No disponible | No disponible | Alternativas de la misma familia; sin capacidad de steering por petición ni DCP por PCIe descritas |

No se han proporcionado datos de benchmarks estándar ni de otros modelos comparables en la misma categoría de cuantización SM120 MXFP4, por lo que no es posible realizar una comparación numérica de precisión o capacidad con alternativas.

## Limitaciones y advertencias

- Dependencia estricta de hardware y runtime: los kernels, DCP y el steering inline están diseñados para SM120 Blackwell (GB202) y el runtime Flare v0.7.10 (algunas topologías requieren Flare >= v0.7.7); no hay garantía de funcionamiento en otras GPU ni en otros frameworks.
- Requisito de memoria masivo: 3 o 4 tarjetas de 96 GB; el paquete de descarga es de 489.38 GiB (1159.8 GB de repo), inviable en equipos de consumo.
- El steering (steering_scale=1.0) modifica el comportamiento del modelo y reduce el filtrado de rechazos (de 89/100 a 0/100 según el autor): esto implica que el modelo puede responder a peticiones que el modelo base rechazaría. Conviene aplicar políticas de seguridad externas si el despliegue es en producción.
- La documentación de idiomas, benchmarks estándar y datos de entrenamiento no está disponible, lo que dificulta validar su precisión frente a alternativas.
- Riesgo de alucinación y sesgos: no se documentan evaluaciones de sesgo ni de alucinación en la información proporcionada; como en cualquier modelo de lenguaje grande, debe supervisarse en tareas sensibles.
- Las cifras de throughput (4.161 tok/s, 90,41M de tokens KV) son autoreportadas por el autor y verificadas con el runtime Flare, no de forma independiente; pueden variar en otras configuraciones de red o CPU.
- El número de descargas es 0 y la versión se actualizó recientemente (26/12/2026), por lo que el soporte de la comunidad y la madurez del paquete son limitados.
- La licencia MIT del fork se hereda del modelo base; pese a ser permisiva para uso comercial, el comportamiento del steering implica responsabilidad adicional del operador sobre el filtrado de contenidos.

## Enlaces

- Hugging Face: https://huggingface.co/jcartu/WARMIND-1214-DUO-FLARE-gb202
- Referencias citadas en la model card (sin URL completa): flashinfer#734, flashinfer#738, hyperflare-blackwell-recipes#682, hyperflare-blackwell-recipes#683, hyperflare-blackwell-recipes#508, FI#569, FI#571, FI#572, FI#175, FI#525, FI#526, FI#541, FI#182, FI#604
- Modelo base: deepseek-ai/DeepSeek-V4.1-Flash-1214 (no se proporciona URL directa en la información disponible)
