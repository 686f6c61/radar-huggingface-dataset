# GreenBitAI/NemoChonk-Nano-95B-A7B-Preview-4bit-paged

## Resumen

NemoChonk-Nano-95B-A7B-Preview-4bit-paged es una cuantización de 4 bits con paginación de expertos del modelo mistralai/NemoChonk-Nano-95B-A7B-Preview (Mistral 5 Nano, Preview) desarrollada por GreenBitAI. Está pensada para ejecutarse en Apple silicon mediante la librería `gbx_lm` y en el NVIDIA DGX Spark, permitiendo inferir un modelo MoE de gran tamaño en máquinas con memoria muy limitada (desde 24 GB) a costa de velocidad, no de calidad.

El problema que resuelve es el de ejecutar localmente un modelo de arquitectura mixture-of-experts de escala grande (el repo ocupa 58,4 GB) sin re-cuantizar los pesos MXFP4 de los expertos enrutados. Mantiene intactos los expertos MXFP4 originales de Mistral y los pesos que Mistral sirve en FP8 (atención dispersa, feed-forward denso y compartido); el resto de proyecciones, el embedding y la cabeza de salida van en 8 bits, y la torre de visión permanece en BF16.

Es relevante ahora porque demuestra una estrategia de despliegue en memoria escasa (expert paging) sobre MoE, con licencia open-weight de Mistral y soporte multimodal (image-text-to-text) y modo de razonamiento explícito. El modelo base tiene 95B parámetros totales y 7B activos según el propio nombre del checkpoint.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer mixture-of-experts (mistral_large5), con torre de visión y cabeza de borrador MTP |
| Parametros totales | 95B (segun el nombre del checkpoint; recuento no verificado) |
| Parametros activos | 7B (segun el nombre del checkpoint; recuento no verificado) |
| Longitud de contexto | No indicada explicitamente; la model card cita prompts de hasta 29.000 tokens y estados de 128.000 tokens (1,3 GB) |
| Tipos de cuantizacion | Expertos enrutados en MXFP4 (4 bits, originales de Mistral), pesos FP8 preservados, resto de proyecciones/embedding/head en 8 bits, torre de visión en BF16 |
| Idiomas soportados | No disponibles |
| Licencia | mistral-5-ecosystem-open-weight-license (MIT modificada) |
| Formato de pesos | safetensors + experts.bin (no compatible con mlx-lm; requiere gbx_lm >= v0.8.13) |

## Arquitectura y entrenamiento

El checkpoint es una cuantización y reorganización del modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview, no un entrenamiento nuevo. La arquitectura es un mixture-of-experts con 40 capas según la model card (32 capas mantienen estado de tamaño fijo y las otras 8 más la cabeza de borrador usan 1,2 KB por token). Incluye una torre de visión (3,34 GB en BF16) y una cabeza de borrador MTP (1,79 GB) más un archivo `mtp_shortlist.safetensors` (10 MB) creado por GreenBitAI que acelera la decodificación especulativa sin cambiar las respuestas.

Los expertos enrutados se conservan byte a byte en el formato MXFP4 de Mistral, y los pesos DP/FP8 originales (atención dispersa, feed-forward denso y compartido) se trasladan exactamente. El resto de proyecciones, el embedding y la cabeza de salida se cuantizan a 8 bits. La novedad clave es el *expert paging*: los expertos viven en un contenedor separado (`experts.bin`, 47,92 GB) y la herramienta `gbx_lm` decide automáticamente, leyendo la máquina, si mantiene todo en memoria o pagina. No hay flag para forzarlo. La model card no detalla datos de entrenamiento, número de tokens ni técnicas de alineamiento como RLHF o DPO.

## Capacidades

- Generación de texto conversacional multi-turno con ventana de contexto larga (hasta 128.000 tokens de estado compacto).
- Razonamiento explícito siempre activo: el modelo piensa antes de responder, con niveles de esfuerzo `low`, `high` (por defecto) y `max`; no existe modo "off".
- Capacidad multimodal image-text-to-text mediante la torre de visión.
- Decodificación especulativa mediante la cabeza MTP y la shortlist creada por GreenBitAI.
- Resolución de preguntas de matemáticas y razonamiento (la model card ejemplifica con un problema de números primos).
- API compatible con OpenAI servida en local (puerto 11688 por defecto).
- Soporte de effort de razonamiento ajustable por petición mediante `reasoning_effort`.
- No se indica soporte explícito de tool calling, agentes o función calling en la información disponible.

## Casos de uso

- Ejecución local en Mac de 24 a 64 GB: el modelo corre en memoria parcial gracias al expert paging, con 12 a 120 tokens/s según el equipo, permitiendo usar un MoE de 95B en portátiles y equipos de escritorio Apple silicon sin GPU dedicada.
- Asistente de razonamiento en equipo personal: peticiones con `reasoning_effort: low` para preguntas rápidas (4,5 s hasta primer token en un Mac de 24 GB) o `high`/`max` para tareas de código y matemáticas más complejas.
- Procesamiento de documentos largos: la arquitectura de estado compacto mantiene 128.000 tokens en 1,3 GB, adecuada para análisis de contratos, informes o bases de código extensas.
- Análisis de imágenes con texto: gracias a la torre de visión, se pueden enviar capturas o diagramas junto con preguntas conversacionales.
- Servicio de API interno en red local: `gbx_lm` expone un endpoint compatible con OpenAI, útil para prototipos y equipos de desarrollo sin infraestructura cloud.
- Evaluación de estrategias de cuantización y paging: sirve como banco de pruebas para comparar calidad y latencia de un MoE MXFP4 paginado frente a alternativas 8-bit o FP16 en DGX Spark.
- Herramientas de investigación con decodificación especulativa: la cabeza MTP y la shortlist permiten experimentar con aceleración de inferencia en Apple silicon.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

La model card sí incluye datos de rendimiento de inferencia medidos en un Mac Studio con M3 Ultra (819 GB/s), mediana de nueve preguntas cortas a `low` effort:

| Memoria del Mac | Memoria máxima usada | Escritura (tokens/s) | Lectura de prompt 8.000 tokens (tokens/s) | Primer token tras prompt de 1.000 tokens |
|---|---|---|---|---|
| 24 GB | 15 GB | 12 | 1.110 | 4,5 s |
| 32 GB | 20 GB | 20 | 1.190 | 4,2 s |
| 36 GB | 25 GB | 33 | 1.450 | 2,9 s |
| 48 GB | 34 GB | 62 | 1.660 | 1,6 s |
| 64 GB | 44 GB | 120 | 1.770 | 0,8 s |
| 96 GB o más (todo en memoria) | 59 GB | 168 | 1.810 | 0,6 s |

## Requisitos de hardware

- Mac con Apple silicon (arm64) y macOS 15.0 o posterior; también NVIDIA DGX Spark (GB10, arm64, glibc 2.39+) con driver CUDA 13, sin necesidad de toolkit.
- Memoria: 96 GB o más mantiene el modelo completo en memoria (59 GB); 24-64 GB activa el paging automático; 16 GB funciona pero con lentitud acusada.
- No hay versión para GPU NVIDIA de consumo (RTX 4090, A100, H100) en la información disponible; otras máquinas Linux no están soportadas.
- Despliegue obligatorio con el binario `gbx_lm` v0.8.13 o superior, sin instalación por `pip`; no es compatible con `mlx-lm`, vLLM, llama.cpp, Ollama ni TGI.
- Descarga inicial de ~58 GB de pesos a `~/.libra/cache/models` (configurable con `HF_HOME`).
- Throughput y latencia según el Mac: de 12 a 168 tokens/s en escritura y de 4,5 s a 0,6 s hasta primer token.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-4bit-paged | 95B totales / 7B activos (MXFP4 + 8-bit) | 128.000 tokens de estado | 12-168 tok/s según Mac | Mistral 5 Ecosystem Open-Weight | Solo Apple silicon / DGX Spark con gbx_lm |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (base) | 95B / 7B | No disponible | No disponible | Mistral 5 Ecosystem Open-Weight | Hugging Face |
| Modelos MoE cuantizados convencionales (4-bit GGUF) | Variable | No disponible | No disponible | Según modelo base | Amplio (llama.cpp, Ollama) |

No se dispone de modelos comparables con datos verificados en la información proporcionada.

## Limitaciones y advertencias

- El modelo siempre razona antes de responder: cada petición consume varios cientos de tokens en `low` y miles en tareas de código, lo que multiplica la latencia y el coste de inferencia.
- La licencia Mistral 5 Ecosystem Open-Weight exige licencia separada de Mistral si se ofrece el modelo como servicio a terceros (por ejemplo, API alojada) o si los ingresos con afiliadas superan 1.000 millones de dólares en doce meses.
- El aviso "2026 - Mistral" y el texto de la licencia deben acompañar a toda copia.
- Solo se soportan Apple silicon (macOS 15+) y NVIDIA DGX Spark; otras plataformas Linux o GPU dedicadas no están soportadas.
- No compatible con `mlx-lm` ni con formatos GGUF estándar: la integración obliga a usar el binario `gbx_lm`, con su propia licencia.
- El rendimiento cae drásticamente con poca memoria: 12 tokens/s en 24 GB frente a 168 tokens/s en 96 GB; máquinas de 16 GB resultan lentas.
- Riesgo de alucinación no evaluado en la información disponible.
- Idiomas, sesgos y comportamiento de seguridad no documentados.
- La ventana de contexto no se declara explícitamente; los 128.000 tokens corresponden al tamaño del estado, no a una confirmación de ventana efectiva.

## Enlaces

- Hugging Face: https://huggingface.co/GreenBitAI/NemoChonk-Nano-95B-A7B-Preview-4bit-paged
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Descarga del binario gbx_lm (macOS arm64): https://github.com/GreenBitAI/gbx-lm/releases/latest/download/gbx_lm-darwin-arm64.tar.gz
- Descarga del binario gbx_lm (Linux arm64): https://github.com/GreenBitAI/gbx-lm/releases/latest/download/gbx_lm-linux-arm64.tar.gz
