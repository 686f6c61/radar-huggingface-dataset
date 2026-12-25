# lonestar108/Qwen4-35B-A3B-Primorial-Sub8pct-GGUF

## Resumen
`Qwen4-35B-A3B-Primorial-Sub8pct-GGUF` es una compresión GGUF v3 extremadamente agresiva del modelo multimodal Qwen4-35B-A3B (variante experimental `qwen4exp`), publicada por el usuario lonestar108 bajo el sello de Primorial Systems. El modelo base tiene 56.376,7 millones de parámetros totales y una arquitectura híbrida que combina bloques recurrentes DeltaNet-SSM, atención GQA con indexador disperso, un MoE de 256 expertos con top-8, embeddings por capa de 16 buckets primos y un proyector de visión en BF16. La versión publicada reduce el peso del modelo de lenguaje de 32,77 GiB (UD-Q4_K_M) a 15,81 GiB (16,97 GB decimales), con un total de 17,87 GB incluyendo el `mmproj` de visión, lo que equivale a una tasa efectiva de 2,4083 bits por peso y al 7,526 % del tamaño equivalente en FP32.

La propuesta de valor es liberar aproximadamente 16,2 GiB de memoria unificada (Metal/GPU) para poder ejecutar ventanas de contexto de 128k a 1M tokens en equipos con 24 o 32 GB de RAM/VRAM, manteniendo los núcleos SSM, los routers MoE en FP32 y una cirugía de gauge en las proyecciones QK-Norm para que la cuantización del KV-cache (Q8_0/Q4_0) siga siendo usable en contextos largos. Funciona de forma nativa en `llama.cpp` y LM Studio sin parches personalizados, y admite entrada de imagen y texto mediante el proyector multimodal incluido. Es relevante por ser una de las primeras compresiones publicadas del rango de 2,4 bpw que preserva rutas críticas de un MoE híbrido multimodal de 41 capas.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: 41 bloques con DeltaNet-SSM recurrente, GQA con índice disperso, MoE top-8 de 256 expertos, embeddings por capa de 16 buckets primos y 4-stream Hyper-Connections |
| Parametros totales | 56.376.690.560 (56,38B) |
| Parametros activos | 3B (según el nombre del modelo base, `35B-A3B`) |
| Longitud de contexto | Hasta 1M tokens (probado recomendado en 128k–1M con KV-cache cuantizado) |
| Tipos de cuantizacion | Q3_K (3,44 bpw) y Q2_K (2,625 bpw) en tensores MoE; Q1_0 (1,125 bpw) en embeddings PLE; BF16 en mmproj; KV-cache Q8_0/Q4_0 |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF v3 (dos shards más mmproj-BF16.gguf) |

## Arquitectura y entrenamiento
La arquitectura del modelo base `qwen4exp` se compone de 41 bloques híbridos: 30 de ellos usan núcleos DeltaNet-SSM recurrentes y 11 emplean atención completa con `QK-Norm`, más una capa MTP adicional. El MoE contiene 256 expertos por capa con enrutamiento top-8, y sus routers (`ffn_gate_inp`) se mantienen en FP32 sin cuantizar. Los embeddings se organizan en un tensor PLE de 16 buckets primos y n-gramas de orden 3 con forma `[128, 160,003,584]`. Se incluyen 41 expertos compartidos (`ffn_*_shexp`) y conexiones Hyper-Connections de 4 flujos. El proyector de visión está en BF16.

No se documentan en la información disponible los datos de entrenamiento del modelo original (número de tokens, composición del dataset, uso de RLHF o DPO), ni las innovaciones de entrenamiento. La versión publicada aplica una cirugía de gauge sobre las proyecciones QK-Norm de las 11 capas con atención completa para reducir la asimetría de canales en las claves de 538,0x a 229,5x (deriva máxima en FP32 de 4,77e-7 antes de la cuantización del KV-cache). La compresión se asigna según la conductancia del operador: los 123 tensores MoE apilados (33,02B parámetros) se distribuyen entre Q3_K y Q2_K en un shard, y el tensor PLE de 20,48B parámetros se comprime en Q1_0 en el segundo shard. El autor declara patente pendiente (USPTO) sobre este método.

## Capacidades
- Generación de texto y razonamiento de propósito general, con ventana de hasta 1M tokens.
- Procesamiento multimodal de imagen y texto a través del proyector `mmproj-BF16.gguf` (pipeline `image-text-to-text`).
- Inferencia con KV-cache cuantizado en Q8_0 o Q4_0 diseñada para mantener precisión en contextos de 128k–1M tokens.
- Ejecución nativa en `llama.cpp` y LM Studio sin parches de C++ adicionales.
- Soporte de decodificación en modo multi-etapa con capa MTP (NextN) heredada del modelo base.
- Compatibilidad con plantillas de chat del formato `qwen4exp` y parámetros de muestreo recomendados (temperature 0,7–1,0; top_p 0,95; top_k 20).
- Capacidad de seguir instrucciones a través de la cadena de ajuste abliterated del modelo base SC117.
- Tool calling, function calling y uso como agente: no documentado explícitamente en la información disponible.

## Casos de uso
- Procesado de documentos largos y análisis de corpus legales o técnicos: la ventana de hasta 1M tokens permite cargar libros completos o expedientes extensos sin troceado, y el KV-cache en Q8_0 controla el consumo de memoria en GPU.
- Asistente multimodal en equipos de consumo: al incluir el proyector de visión BF16, se pueden describir diagramas, capturas de pantalla o tablas escaneadas en máquinas Apple Silicon con 32–64 GB de memoria unificada.
- Investigación sobre cuantización extrema: sirve como referencia reproducible para estudiar cómo afecta la compresión a 2,4 bpw en MoE híbridos y qué rutas de atención son críticas para preservar.
- Agente local en portátil: el footprint de 17,87 GB totales permite ejecutar un modelo de 56B con contexto largo en MacBook Pro con chip M3 Max, útil para tareas de resumen iterativo, minería de código fuente o análisis de informes de incidentes en local sin depender de la nube.
- Comparación controlada de calidad: la combinación de shards Q3_K/Q2_K y Q1_0 permite experimentar con cuantizaciones en entornos académicos donde la memoria sea la restricción principal.
- Despliegue de servidor con `llama-server`: la línea de comandos documentada (`-ngl 999 -c 131072 --cache-type-k q8_0 --cache-type-v q8_0`) facilita exponer un endpoint HTTP multimodal para pruebas de integración.
- Prototipado de extracción estructurada de datos a partir de capturas o tablas con contexto extendido.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible. Se documentan únicamente métricas físicas del empaquetado:

| Metric | UD-Q4_K_M | Primorial-Gauge-Q4K | Primorial-Sub8pct |
|---|---:|---:|---:|
| Total bundle (GB decimal) | 36,09 | 35,27 | 17,87 |
| Language model (GiB) | 32,77 | 32,00 | 15,81 |
| Shard 1 (GiB) | 22,04 | 21,27 | 13,12 |
| Shard 2 (GiB) | 10,73 | 10,73 | 2,68 |
| % de FP32 equivalente | 15,60 % | 15,24 % | 7,526 % |
| Bits efectivos por peso | 4,991 | 4,875 | 2,4083 |

Velocidad de referencia declarada en Apple M3 Max con Metal: carga en frío en 2,53 s y decodificación de 16,4–18,2 tok/s.

## Requisitos de hardware
- VRAM/RAM necesaria: 15,81 GiB para los pesos del modelo de lenguaje más 861 MB del proyector de visión; el bundle completo cabe en 24 GB con KV-cache Q4/Q8 para contextos de 128k.
- Para contexto de 1M tokens, el autor indica que funciona en equipos de 48, 64 o 128 GB con KV-cache Q8_0 o Q4_0.
- GPUs recomendadas: las pruebas son en Apple M3 Max con Metal (`llama.cpp v2.89.0` recomendado en macOS 14.6); en GPUs NVIDIA o AMD no se detalla rendimiento concreto, aunque la API de `llama.cpp` es compatible con `-ngl 999`.
- Consumo en GPU de consumo: cabe en placas de 24 GB (RTX 3090/4090) a 128k con KV-cache Q4; en una unidad de 32 GB o más puede operar a mayor contexto.
- Opciones de despliegue: `llama.cpp` (`llama-server`), LM Studio con runtime Metal, compatibilidad con specs GGUF de LM Studio; vLLM, TGI y Ollama no aparecen documentados como soportados en la información disponible.
- Latencia: 2,53 s de carga en frío y 16,4–18,2 tok/s decode en Apple M3 Max; no se documenta rendimiento en otras GPUs.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tamaño GGUF | Licencia | Notas |
|---|---|---|---|---|---|
| `lonestar108/Qwen4-35B-A3B-Primorial-Sub8pct-GGUF` | 56,38B | 1M | 17,87 GB (bundle) | Apache-2.0 | Compresión a 2,4083 bpw con cirugía de gauge |
| `lonestar108/Qwen4-35B-A3B-Primorial-Gauge-Q4K-GGUF` | 56,38B | 1M | 35,27 GB | Apache-2.0 | Mismo método sin el shard Q1_0, 4,875 bpw |
| `SC117/Qwen4-35B-A3B-abliterated-UD-GGUF` | 56,38B | 1M | ~36,09 GB (UD-Q4_K_M) | Apache-2.0 | Base no comprimida, quantización dinámica UD |

No se dispone de datos de rendimiento (MMLU, HumanEval u otros) para los tres modelos, por lo que la comparativa se limita a métricas de tamaño y licencia.

## Limitaciones y advertencias
- El modelo base es un ajuste "abliterated"; no se documentan evaluaciones independientes de seguridad, alineamiento ni sesgos. Riesgo de generar contenido inapropiado si no se aplican salvaguardas externas.
- La cuantización a 2,4083 bpw (Q3_K/Q2_K en MoE y Q1_0 en PLE) es agresiva; no se han publicado evaluaciones de degradación de calidad frente al modelo original. Se recomienda validar tareas antes de llevarlo a producción.
- El segundo shard está cuantizado a Q1_0 (1,125 bpw) sobre un tensor de 20,48B parámetros que incluye los embeddings; los errores de representación numérica en este tensor pueden afectar al vocabulario y al rendimiento multilingüe.
- El modelo no especifica los idiomas soportados; no hay información disponible sobre rendimiento en español u otras lenguas.
- El KV-cache debe cuantizarse (Q8_0 o Q4_0) para contextos largos; sin ello, el consumo puede superar la memoria disponible incluso en equipos de 128 GB.
- En macOS 14.6 no es compatible con `llama.cpp v2.90.0` (requiere macOS 15+); hay que fijar la versión de runtime recomendada.
- El autor declara patente pendiente (USPTO) sobre el método de compresión; no se detallan términos que afecten a la licencia Apache-2.0, pero conviene revisar en uso comercial.
- No se ha documentado soporte de tool calling, agentes o multi-step reasoning; debe verificarse antes de diseñar flujos que dependan de estas capacidades.
- El pipeline `image-text-to-text` exige cargar `mmproj-BF16.gguf` junto con los dos shards, y en LM Studio los tres archivos deben situarse en el mismo directorio.

## Enlaces
- Repo Hugging Face: https://huggingface.co/lonestar108/Qwen4-35B-A3B-Primorial-Sub8pct-GGUF
- Modelo base GGUF (Q4K): https://huggingface.co/lonestar108/Qwen4-35B-A3B-Primorial-Gauge-Q4K-GGUF
- Modelo base cuantizado: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-UD-GGUF
- Web del autor: https://primorialsystems.com
- Repo del proyecto: https://github.com/primorial-systems/surfaceos (URL truncada en la model card; verificar enlace completo)
