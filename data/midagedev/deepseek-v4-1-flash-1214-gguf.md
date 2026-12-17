# midagedev/DeepSeek-V4.1-Flash-1214-GGUF

## Resumen
DeepSeek-V4.1-Flash-1214-GGUF es una cuantización GGUF del checkpoint FP8 `deepseek-ai/DeepSeek-V4.1-Flash-1214`, publicada por el usuario `midagedev` y pensada para ejecutarse en una única estación de trabajo con GPU de consumo y gran cantidad de RAM. El modelo base es un transformer de tipo Mixture of Experts (MoE) con 748.494.643.824 parámetros totales según los metadatos del Hub; la model card describe un diseño con expertos enrutados, expertos compartidos y tablas Engram, además de un proyector de visión multimodal separado.

La relevancia de esta publicación no está en el modelo en sí, sino en el método de cuantización: el autor introduce un esquema de "pirámide de sensibilidad" (`PyramidB-engram-Q8_0`) que mantiene intactas las capas tempranas en `Q3_K_M`, protege las capas 24-31 con `Q4_K` en `down_proj` y comprime solo las capas tardías menos sensibles a `IQ2_XXS`. El resultado reduce el tamaño no-Engram de 263 GB a 227 GB, lo que permite ejecutar el modelo con contexto nativo de 262.144 tokens en 256 GB de RAM sin page faults mayores.

El repo ocupa 1083,9 GB e incluye variantes uniformes, el proyector de visión y una conversión compatible con llama.cpp. La licencia declarada es MIT y el motor de referencia es `bloomery`, un runtime en Rust + CUDA que reparte los expertos enrutados entre GPU y RAM del host.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE) con expertos enrutados, expertos compartidos y tablas Engram; proyector de visión multimodal separado |
| Parametros totales | 748.494.643.824 |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (contexto nativo en la variante `PyramidB-engram-Q8_0`; también validado a 131K y 32K) |
| Tipos de cuantizacion | `Q3_K_M` (uniforme), `IQ2_XXS` + `Q4_K` + `Q8_0` (pirámide de sensibilidad), `Q8_0` para tablas Engram, `BF16` para el proyector de visión, `r8` sidecar opcional |
| Idiomas soportados | no disponible (la model card menciona evaluaciones en inglés y coreano) |
| Licencia | MIT |
| Formato de pesos | GGUF (10 shards en las variantes principales; 9 shards en la conversión para llama.cpp) |

## Arquitectura y entrenamiento
La model card describe un modelo Mixture of Experts con expertos enrutados y expertos compartidos, más unas tablas denominadas Engram que se leen desde NVMe unas pocas filas por token. El checkpoint original está almacenado en FP8 y esta publicación lo cuantiza directamente desde la carpeta del checkpoint con `bloomery-quantize`, sin pasar por un GGUF intermedio. La arquitectura exacta (número de capas, dimensión, número de expertos por capa) no se detalla en la información disponible; sí se indica que las capas `L00..23` representan el 60% de la red y que las capas `L24..39` son las de menor sensibilidad a la precisión.

La innovación técnica destacable es la cuantización diferenciada por capas guiada por perfilado con `nsys`: el autor observa que la espera de CPU hacia el host se concentra 2,8 veces más en las capas tardías, por lo que comprime con más agresividad esas capas mientras preserva la precisión de las tempranas. La matriz de importancia (imatrix) usada procede de `DeepSeek-V4.1-Flash-1017-GGUF`, con los mismos nombres de tensor. No se proporciona información sobre el dataset de entrenamiento, el número de tokens vistos, ni si hubo RLHF, DPO u otras etapas de alineamiento.

## Capacidades
- Generación de texto conversacional en modo multi-turno.
- Razonamiento y código: la model card reporta un 97,6% en HumanEval-164 y 6/6 en una prueba de Three.js.
- Capacidades multimodales: incluye un proyector de visión (`mmproj-DeepSeek-V4.1-Flash-1214-BF16.gguf`, 0,97 GB) para entradas de imagen.
- Contexto largo nativo de 262.144 tokens, con decodificación sostenida por encima de 100 tok/s en la configuración recomendada.
- Soporte de agentes y razonamiento multi-paso: no se detalla explícitamente en la información disponible.
- Tool calling / function calling: no se detalla explícitamente en la información disponible.
- Capacidades multilingües: se mencionan evaluaciones de perplejidad en inglés y coreano, sin lista completa de idiomas.
- Modo "thinking" o etiquetas think: no se menciona en la información disponible.

## Casos de uso
- Asistente de código con contexto de repositorio completo: con 262.144 tokens de ventana nativa, el modelo puede cargar varios ficheros fuente y documentación en un único prompt, manteniendo 96,87 tok/s en decodificación sobre 16K de código según las mediciones del autor.
- Atención al cliente multi-turno de larga duración: la ventana de 262K permite conservar historiales extensos sin truncar, y la decodificación por encima de 100 tok/s en prosa mantiene latencias interactivas.
- Análisis de documentos extensos con entrada de imagen: el proyector de visión permite adjuntar capturas o páginas escaneadas junto a texto largo, útil en revisión de contratos o extracción de información de informes.
- Generación y refactorización de código en pipelines de CI/CD: los 97,6% en HumanEval-164 y la compatibilidad con `llama-server` permiten integrarlo como servicio HTTP en flujos automatizados de revisión de parches.
- Investigación sobre cuantización de MoE: el repo incluye variantes uniformes (`Q3_K_M-engram-Q8_0`) y piramidales (`PyramidB-engram-Q8_0`) que permiten comparar el impacto de esquemas de cuantización diferenciada por capas sobre la misma arquitectura.
- Despliegue en estación de trabajo única con GPU de consumo: el autor valida un servidor con 1× RTX 5090 (32 GB) + Threadripper PRO 5975WX + 256 GB RAM, un perfil de hardware asequible comparado con nodos multi-GPU de datacenter.
- Evaluación de motores de inferencia alternativos: la conversión a `llama.cpp` (`llamacpp/`, 472 GB) permite comparar el rendimiento de `bloomery` frente a `llama-server` sobre los mismos pesos.

## Benchmarks y rendimiento
Mediciones publicadas por el autor en 1× RTX 5090 (32 GB VRAM, driver 615.71.09) + AMD Threadripper PRO 5975WX (32 núcleos) + 256 GB RAM, una petición a la vez, sin sidecars `r8`:

| Contexto / carga | `Q3_K_M` (baseline) | `PyramidB-engram-Q8_0` | Aceleración | Page faults mayores |
|---|---:|---:|---:|---:|
| 16K prosa (`ctx=32K`) | 49,71 tok/s (p50 20,12 ms) | 100,39 tok/s (p50 9,96 ms) | 2,02× | 0 |
| 16K código (`ctx=32K`) | no disponible | 96,87 tok/s (p50 10,32 ms) | no disponible | 0 |
| 64K prosa (`ctx=131K`) | no disponible | 94,41 tok/s (p50 10,59 ms) | no disponible | 0 |
| 64K código (`ctx=131K`) | 7 (dato truncado en la model card) | no disponible | no disponible | no disponible |

Calidad reportada por el autor: 97,6% en HumanEval-164 y 6/6 en una prueba de Three.js para la variante `PyramidB-engram-Q8_0`. No se han publicado resultados comparativos con MMLU, GSM8K u otros benchmarks estándar en la información disponible.

## Requisitos de hardware
- VRAM: el modelo está diseñado para ejecutarse con una GPU de 32 GB (RTX 5090) más 256 GB de RAM del host. Los expertos enrutados se reparten entre GPU y RAM; con `PyramidB-engram-Q8_0` caben 1.950 expertos en la GPU a 131K de contexto y 1.865 a 262K, frente a 1.485 en `Q3_K_M`.
- RAM del host: 227,0 GB no-Engram para `PyramidB-engram-Q8_0` (frente a 263,0 GB en `Q3_K_M`), con +25,25 GB de margen para `residency=mid-p0-s1` a 262K de contexto. Con menos RAM, el servidor pagina desde NVMe los expertos menos usados.
- Almacenamiento: repo completo de 1083,9 GB; la variante `PyramidB-engram-Q8_0` ocupa 435,9 GB en disco (227,0 GB no-Engram) y la uniforme `Q3_K_M-engram-Q8_0`, 471,9 GB (263,0 GB no-Engram). Se recomienda NVMe por la lectura de tablas Engram fila a fila por token.
- GPU recomendadas: RTX 5090 (32 GB) es la configuración de referencia validada. No se han publicado mediciones para A100, H100 ni GPUs de menor VRAM.
- Sistemas operativos y plataformas: Linux x86-64 con GPU NVIDIA (driver R580+), WSL2 y DGX Spark.
- Motores de despliegue: `bloomery` (Rust + CUDA, con `bloomery-serve` y descarga automática desde Hugging Face) y `llama-server` mediante la carpeta `llamacpp/`. No se mencionan vLLM, TGI ni Ollama.
- Throughput y latencia: 100,39 tok/s (p50 9,96 ms) en 16K prosa, 96,87 tok/s en 16K código, 94,41 tok/s en 64K prosa, todos con 0 page faults mayores.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-GGUF (esta ficha) | 748,5 B totales | 262.144 | 97,6% HumanEval-164; ~100 tok/s en 1× RTX 5090 + 256 GB RAM | MIT | Hugging Face |
| DeepSeek-V4.1-Flash-1214 (checkpoint original FP8) | 748,5 B totales | no disponible | no disponible | no disponible | Hugging Face (`deepseek-ai/DeepSeek-V4.1-Flash-1214`) |
| DeepSeek-V4.1-Flash-1017-GGUF | no disponible | no disponible | no disponible | no disponible | Hugging Face (fuente de la imatrix) |
| `Q3_K_M-engram-Q8_0` (misma familia, variante uniforme) | 748,5 B totales | 262.144 (con 263 GB no-Engram) | 49,71 tok/s en 16K prosa | MIT | Hugging Face |

No se dispone de datos de benchmarks ni de specs comparativas para modelos de otras familias en la información proporcionada.

## Limitaciones y advertencias
- Sesgos conocidos: no se documentan en la model card; el modelo base es de DeepSeek y no se detalla su composición de datos ni su alineamiento.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad factual ni tasas de alucinación.
- Limitaciones de idioma: solo se mencionan evaluaciones en inglés y coreano; no hay lista completa de idiomas soportados ni evaluaciones en castellano.
- Restricciones de licencia: la licencia MIT de esta cuantización no necesariamente cubre los derechos del modelo base; conviene revisar la licencia de `deepseek-ai/DeepSeek-V4.1-Flash-1214` antes de uso comercial.
- Dependencia de hardware: el diseño asume 256 GB de RAM y NVMe; con menos RAM el servidor pagina expertos desde disco, con impacto en latencia no cuantificado en la información disponible.
- Dependencia de motor: la variante `PyramidB-engram-Q8_0` está optimizada para `bloomery` 0.4.8+ con autotuning de `BLOOMERY_NL_WEIGHTS` y `BLOOMERY_ROUTE_RESIDENT_BONUS`; el comportamiento en otros motores no está documentado.
- Contexto nativo de 262K: la model card indica que la variante uniforme `Q3_K_M` desborda 256 GB de RAM a `--ctx 262144`, por lo que el contexto completo solo está validado en la variante piramidal.
- Datos de benchmarks incompletos: la tabla de rendimiento publicada está truncada en la fila de 64K código (`Q3_K_M`), y no hay comparativas con MMLU, GSM8K ni otros benchmarks estándar.
- Proyector de visión: la model card indica que el `mmproj` es una conversión de llama.cpp mainline con dos claves de tamaño añadidas y el patch embedding en BF16; `bloomery` 0.4.7+ también carga el fichero mainline sin modificar.
- Reputación del autor: el repo tiene 0 likes y 3.244 descargas; no hay validación independiente de las mediciones publicadas.

## Enlaces
- Hugging Face: https://huggingface.co/midagedev/DeepSeek-V4.1-Flash-1214-GGUF
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Repositorio del motor bloomery: https://github.com/midagedev/bloomery
- Releases de bloomery: https://github.com/midagedev/bloomery/releases
- Script de instalación: https://raw.githubusercontent.com/midagedev/bloomery/main/tools/release/install.sh
