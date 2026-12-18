# local-inference-lab/Qwen3.8-Flash-Next-FLARE

## Resumen

Qwen3.8-Flash-Next-FLARE es un paquete de inferencia empaquetado por local-inference-lab a partir del modelo base Qwen3.8-Flash-Next-NVFP4-MXFP8-CSF-QAD, orientado a ejecución local en GPU NVIDIA mediante el runtime propietario Flare (HyperFlare). No es un checkpoint utilizable con Transformers, vLLM, SGLang ni llama.cpp: incluye pesos cuantizados, kernels CUDA compilados y grafos de ejecución capturados que solo carga el runtime Rust de Flare.

El modelo emplea una arquitectura híbrida que combina Gated DeltaNet con Qwen Sparse Attention, expertos enrutados en NVFP4, proyecciones de atención y shared-expert en MXFP8, y un módulo de multi-token prediction (MTP) para decodificación especulativa. La pipeline declarada es image-text-to-text, por lo que el modelo acepta entradas de imagen y texto.

Su relevancia radica en el enfoque de despliegue: el paquete está preparado para una sola GPU con hasta 16 peticiones concurrentes y hasta cinco tokens borrador MTP por ronda, con dos revisiones de hardware (gb202 para RTX PRO 6000 Blackwell de 96 GB y gb10 para DGX Spark). La tabla de embeddings n-gram de 26,8 GiB se mantiene fuera de la VRAM y se recupera desde disco o RAM del sistema bajo demanda.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: Gated DeltaNet + Qwen Sparse Attention, con expertos enrutados (MoE) y módulo MTP |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (expertos enrutados), MXFP8 (atención y proyecciones shared-expert); empaquetado con kernels CUDA precompilados |
| Idiomas soportados | no disponible |
| Licencia | lil-license-1.0 (etiquetada como "other" en Hugging Face) |
| Formato de pesos | safetensors (con kernels CUDA y grafos de ejecución capturados, solo cargables por Flare) |

## Arquitectura y entrenamiento

La arquitectura combina Gated DeltaNet (una familia de modelos de estado con atención lineal) con Qwen Sparse Attention, lo que sugiere un diseño híbrido que alterna capas de estado recurrente y capas de atención dispersa. Sobre esa base se añade un bloque MoE con expertos enrutados cuantizados en NVFP4 y proyecciones de atención y shared-expert en MXFP8. El módulo de multi-token prediction (MTP) se usa para decodificación especulativa, con hasta cinco tokens borrador por ronda según la configuración del runtime.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF o DPO. Tampoco se detalla el proceso de cuantización más allá de la nomenclatura NVFP4/MXFP8-CSF-QAD del modelo base. La innovación técnica destacable del paquete es el ajuste de kernels y la captura de grafos durante la preparación, de modo que el servicio se ejecuta en el runtime Rust nativo de Flare sin Python ni compilación en tiempo de ejecución. La tabla de embeddings n-gram de 26,8 GiB permanece fuera de la GPU y se transfiere por filas desde disco o RAM según la demanda.

## Capacidades

- Generación de texto y razonamiento multimodal image-text-to-text (la pipeline declarada acepta imagen y texto).
- Decodificación especulativa mediante módulo MTP con hasta cinco tokens borrador por ronda.
- Servicio concurrente de hasta 16 peticiones simultáneas en una sola GPU.
- Prefix caching en disco para reutilizar estado de prompt y conversación entre peticiones compatibles.
- Almacenamiento configurable de la tabla de embeddings (RAM, disco o disco con caché en RAM).
- Soporte de tool calling, agentes o modo thinking: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.

## Casos de uso

- Asistente multimodal local en estación de trabajo: con una RTX PRO 6000 Blackwell de 96 GB, el paquete gb202 permite servir un modelo image-text-to-text con hasta 16 peticiones concurrentes sin depender de la nube, adecuado para prototipos de descripción de imágenes y preguntas sobre documentos escaneados.
- Despliegue en DGX Spark: la revisión gb10 está pensada para este hardware; el uso recomendado es almacenamiento de la tabla de embeddings en disco con una caché PLE de 1 GiB en RAM, lo que permite ejecutar el modelo en un equipo de escritorio con memoria limitada.
- Servicio de chat multi-turno con prefix caching: activando `--prefix-cache-disk` y un límite de retención (por ejemplo 100 GiB), las conversaciones largas reanudan sin recomputar el prefijo completo, útil en atención al cliente o asistentes de código con system prompts extensos.
- Evaluación de cuantización NVFP4/MXFP8: el paquete sirve para medir en hardware Blackwell el impacto de cuantizar expertos enrutados a 4 bits y atención a 8 bits frente a checkpoints de mayor precisión, usando el mismo runtime y los mismos grafos capturados.
- Inferencia de baja latencia con decodificación especulativa: el módulo MTP con cinco tokens borrador por ronda está orientado a reducir la latencia por token en generación autoregresiva, escenario típico de asistentes interactivos.
- Pipeline de investigación reproducible: al incluir kernels compilados y grafos capturados, el paquete permite reproducir resultados de inferencia sin variabilidad por compilación JIT, útil para benchmarks internos comparativos.
- Procesamiento por lotes con estado persistente: el prefix cache en disco y el almacenamiento PLE en disco permiten reanudar trabajos tras reinicios del contenedor manteniendo checkpoints compatibles en el directorio de caché.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM: no se indica una cifra exacta de VRAM necesaria; el paquete se prepara para una sola GPU y la tabla de embeddings n-gram de 26,8 GiB queda fuera de la VRAM (en disco o RAM del sistema).
- GPU recomendadas: NVIDIA RTX PRO 6000 Blackwell con 96 GB (revisión gb202) y DGX Spark (revisión gb10). El runtime usa kernels CUDA y grafos capturados específicos de la revisión.
- GPU de consumo: no hay información sobre compatibilidad con GPUs consumer (RTX 4090, etc.); el paquete está orientado a Blackwell y a DGX Spark.
- Despliegue: exclusivamente mediante Flare (imagen Docker `ghcr.io/local-inference-lab/flare:latest` o binario `flare` en el host). No es compatible con vLLM, SGLang, llama.cpp ni Transformers.
- Concurrencia y MTP: hasta 16 peticiones concurrentes y hasta cinco tokens borrador MTP por ronda, configurables con `--max-concurrency` y `--mtp-draft-tokens`.
- Almacenamiento: el repo ocupa 423,9 GB; la tabla de embeddings puede residir en disco (por defecto) o en RAM, con caché PLE opcional (por ejemplo 1 GiB en Spark o 2 GiB en estación de trabajo).
- Latencia y throughput: no disponibles; el rendimiento con PLE en disco depende de la latencia del disco.
- Requisitos del contenedor: `--ulimit memlock=-1:-1` y permisos de io_uring para el prefix cache en disco.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-FLARE | no disponible | no disponible | safetensors + kernels, solo Flare | lil-license-1.0 | Hugging Face (repo de 423,9 GB) |
| Qwen3.8-Flash-Next-NVFP4-MXFP8-CSF-QAD (modelo base) | no disponible | no disponible | safetensors cuantizado NVFP4/MXFP8 | no disponible | Hugging Face |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento ni de especificaciones de parámetros para establecer una comparativa cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Dependencia total del runtime Flare: los pesos no se pueden cargar con Transformers, vLLM, SGLang ni llama.cpp; el paquete incluye kernels CUDA y grafos capturados específicos de la revisión de hardware.
- Licencia lil-license-1.0 (etiquetada como "other"): no se han detallado en la información disponible las condiciones de uso comercial; debe revisarse el enlace de licencia antes de desplegar en producción.
- Idiomas soportados no disponibles: no se puede garantizar cobertura multilingüe.
- Longitud de contexto no disponible: no se puede planificar el tamaño de las ventanas de prompt sin consultar la documentación del modelo base.
- Riesgo de alucinación: no evaluado; no hay benchmarks publicados.
- Sesgos conocidos: no disponibles.
- Rendimiento dependiente del almacenamiento: con PLE en disco, la latencia de inferencia depende de la latencia del disco; en DGX Spark se recomienda `--embedding-table-storage disk` con caché de 1 GiB en lugar de RAM.
- Restricciones de concurrencia y MTP: el paquete está preparado para una GPU, hasta 16 peticiones concurrentes y hasta cinco tokens borrador MTP; superar estos valores requiere reducir la configuración en el arranque.
- Repositorio de gran tamaño (423,9 GB): la descarga selectiva por revisión (`gb202` o `gb10`) es necesaria para no descargar todo el paquete.
- Fecha de creación del repositorio (2026-10-16) y ausencia de descargas registradas: el ecosistema y la documentación asociados pueden ser limitados.

## Enlaces

- Hugging Face: https://huggingface.co/local-inference-lab/Qwen3.8-Flash-Next-FLARE
- Modelo base: https://huggingface.co/local-inference-lab/Qwen3.8-Flash-Next-NVFP4-MXFP8-CSF-QAD
- Licencia: https://huggingface.co/local-inference-lab/Qwen3.8-Flash-Next-NVFP4-MXFP8-CSF-QAD/blob/main/LICENSE
- Imagen Docker de Flare: ghcr.io/local-inference-lab/flare:latest
