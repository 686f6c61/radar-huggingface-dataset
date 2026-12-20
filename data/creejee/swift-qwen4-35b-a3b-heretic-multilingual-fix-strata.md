# CreeJee/Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-Strata

## Resumen

Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-Strata es un modelo de lenguaje multimodal (texto e imagen) de tipo Mixture-of-Experts (MoE), derivado mediante fusión de múltiples checkpoints y LoRA sobre la familia Qwen4-35B-A3B. Lo publica el usuario CreeJee en Hugging Face y se distribuye en el formato propietario `.strata` (versión v3), pensado para el motor Strata 0.2.35+ con cuantización QAT Q4S v6 y compatibilidad con CUDA, HIP, Intel Arc SYCL y Apple Silicon Metal.

El modelo combina una variante "abliterated" o "uncensored" (Heretic v3, que ortogonaliza 44 tensores de proyección de las capas 18 a 39) con correcciones de fuga multilingüe (Baguvics langleak-fix y LPFchan Multilingual-Fix v3.2) y el motor Strata. Su relevancia radica en ofrecer un despliegue local de un MoE grande (20.480.395.008 parámetros totales según metadatos del Hub) con packs compactos de 14,21 a 26,15 GiB, decodificación especulativa DFlash2 y soporte de visión mediante una torre de 27 capas.

La licencia declarada es Apache 2.0, aunque el propio autor advierte de que las capacidades de rechazo han sido sustancialmente reducidas y recomienda uso exclusivo en investigación y experimentación controlada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con torre de visión de 27 capas (qwen3vl_merger) y decodificación especulativa MTP/DFlash2 |
| Parametros totales | 20.480.395.008 (según metadatos del Hub; la nomenclatura del repo indica 35B-A3B) |
| Parametros activos | no disponible (la nomenclatura "A3B" sugiere ~3B activos, sin confirmación en la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | QAT Q4S v6 (packs Compact y Balanced), Ultra 6.21-bit, PLE en Q4 y Q8_0, DFlash2 Q4_0 y selq4, S8_K en tensores FWHT-128 |
| Idiomas soportados | no disponible (incluye correcciones "multilingual-fix" y tag "korean", sin lista explícita) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.strata` v3 (packs nativos), GGUF (PLE y mmproj de visión), safetensors (adaptador Loop), `.pack` (drafters DFlash2) |

## Arquitectura y entrenamiento

El modelo es una fusión en una sola pasada en FP32 desde BF16 puro de seis modelos base: `ukisai/Swift-Qwen4-35B-A3B`, `OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic`, `strata-engine/Qwen4-35B-A3B-Strata`, `Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA`, `LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA` y `RadixArk/Qwen4-35B-A3B-Dflash2`. La componente Heretic v3 ortogonaliza 44 tensores de proyección en las capas 18 a 39 sin tocar ninguno de los 40 expertos enrutados (`0 / 40`). Las correcciones multilingües añaden el langleak-fix con escala 1.0 y Multilingual-Fix v3.2 con rango 37, escala 0.80 sobre `lm_head`.

La arquitectura subyacente es un MoE con atención transformer estándar y un mecanismo de decodificación especulativa MTP (Multi-Token Prediction) más un drafter DFlash2 con taps de bloque en las capas 19, 23, 27, 31 y 35. Los packs `.strata` v3 incorporan cuantización QAT Q4S v6 con transformada FWHT-128 y formato S8_K, verificados con métricas de fidelidad coseno de 0,997063 a 0,999425 y validación SHA-256 de las seis secciones (0 a 5). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento multi-paso, con soporte de modo de razonamiento mediante adaptador Loop opcional (test-time reasoning-loop).
- Procesamiento multimodal de imagen y texto (`image-text-to-text`) mediante torre de visión de 27 capas convertible a mmproj GGUF de 334 tensores.
- Generación de código y matemáticas (capacidades heredadas de la familia Qwen4, sin benchmarks publicados en la información disponible).
- Decodificación especulativa con MTP canónico (versión 1207) y DFlash2 para acelerar la inferencia.
- Capacidades multilingües mejoradas mediante las LoRA de corrección (Multilingual-Fix v3.2 y langleak-fix), con tag específico para coreano.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes: no disponible explícitamente, aunque el razonamiento multi-paso vía Loop es compatible con flujos agénticos.
- Modo "uncensored/abliterated": reducción sustancial de rechazos integrados, orientado a investigación de alineamiento.

## Casos de uso

- Investigación de alineamiento y seguridad: el modelo permite evaluar cómo se comporta un MoE grande cuando se eliminan parcialmente los mecanismos de rechazo mediante ortogonalización de proyecciones, útil para estudiar robustez de salvaguardas y sesgos residuales.
- Escritura creativa sin restricciones: gracias a la componente Heretic v3 y a la ventana de contexto del modelo base, se puede emplear en generación literaria, guiones o narrativa interactiva donde los modelos estándar rechazan contenidos sensibles legítimos.
- Despliegue local en estaciones de trabajo con 16-24 GB de VRAM: el pack Balanced-v3 (23,16 GiB) permite ejecutar un MoE de gran tamaño en GPUs consumer de gama alta mediante el motor Strata con soporte CUDA, HIP o Metal.
- Asistente multimodal en el borde: la torre de visión de 27 capas (851,8 MiB) permite tareas de descripción de imágenes, extracción de información de documentos escaneados y respuesta visual en entornos con recursos limitados usando el pack Compact-v3 (14,21 GiB).
- Evaluación de decodificación especulativa: los drafters MTP (357,8 MiB) y DFlash2 (212-386 MiB) permiten medir ganancias de throughput en pipelines de inferencia local con distintos backends (CUDA/HIP/Metal/SYCL).
- Procesamiento multilingüe con foco en coreano y lenguas con fuga de contexto: las correcciones langleak-fix y Multilingual-Fix están diseñadas para mitigar degradación en idiomas no ingleses, adecuado para pipelines de traducción o atención al cliente multilingüe.
- Experimentación con adaptadores de razonamiento: el adaptador Loop (140,5 MiB) permite activar bucles de razonamiento en tiempo de test para problemas matemáticos o de planificación sin reentrenar el modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada según pack: Compact-v3 requiere 8-12 GB de VRAM o 16+ GB de RAM; Balanced-v3 requiere 16-24 GB de VRAM o 32+ GB de RAM; Ultra (6.21-bit) requiere 24-32+ GB de VRAM o 48-64+ GB de RAM.
- Los embeddings PLE (`Q4.gguf` de 10,73 GiB o `Q8_0.gguf` de 20,27 GiB) residen en RAM del sistema con 0 VRAM de GPU, lo que reduce la huella en memoria de vídeo.
- GPUs recomendadas: el motor Strata soporta NVIDIA CUDA 12/13, AMD HIP (RDNA2/3/3.5/4, Strix Halo, Radeon 890M), Intel Arc SYCL y Apple Silicon Metal. No se especifican modelos concretos como A100, H100 o RTX 4090 en la información disponible.
- Cabe en GPU consumer: sí, con el pack Compact-v3 en GPUs de 12 GB o superiores y con el pack Balanced-v3 en GPUs de 24 GB (por ejemplo, RTX 3090/4090).
- Opciones de despliegue: motor Strata 0.2.35+ nativo (vía preparación local Q4S v6 con `qwen4_strata_to_gguf.py`, `iq_pack.py`, `qwen4_strata_pack_fix.py`), o importación directa de GGUF de dos shards del repo hermano `Heretic-Multilingual-Fix-GGUF`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible; los drafters MTP y DFlash2 están orientados a acelerar la decodificación, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-Strata | 20.480.395.008 (MoE) | no disponible | Apache 2.0 | `.strata` v3, GGUF, safetensors | Fusión uncensored + correcciones multilingües, multimodal |
| ukisai/Swift-Qwen4-35B-A3B | no disponible | no disponible | no disponible | no disponible | Modelo base del que deriva la fusión |
| OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic | no disponible | no disponible | no disponible | no disponible | Componente Heretic v3 de la fusión |
| strata-engine/Qwen4-35B-A3B-Strata | no disponible | no disponible | no disponible | `.strata` | Base del motor Strata |

Los datos de los modelos comparables no están disponibles en la información proporcionada; solo se conoce su relación como modelos base de la fusión.

## Limitaciones y advertencias

- El modelo incorpora una componente "uncensored/abliterated" que reduce o elimina sustancialmente los rechazos de seguridad integrados; el autor lo restringe a investigación, evaluación de alineamiento, escritura creativa y experimentación local controlada, con responsabilidad total del usuario sobre las salidas.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad factual; al tratarse de una fusión de múltiples checkpoints, puede heredar y amplificar sesgos de cada componente.
- La longitud de contexto y la lista de idiomas soportados no están documentadas, lo que dificulta planificar despliegues con requisitos de ventana larga o cobertura lingüística específica.
- El formato `.strata` v3 es propietario y requiere el motor Strata 0.2.35+ con un procedimiento de preparación local de varios pasos; no es directamente compatible con ecosistemas estándar como vLLM, llama.cpp u Ollama sin conversión previa.
- El tamaño del repositorio es de 103,9 GB, lo que implica requisitos de almacenamiento y ancho de banda considerables para descargar todos los packs y compañeros.
- La licencia Apache 2.0 se declara en el repositorio, pero las capacidades derivadas de modelos base con condiciones propias podrían estar sujetas a restricciones adicionales no detalladas.
- El modelo tiene solo 1 like y 4.640 descargas en el momento de la consulta, lo que indica una validación comunitaria limitada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-Strata
- Repo hermano GGUF: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-GGUF
- Modelo base Swift: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Modelo base Heretic: https://huggingface.co/OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic
- Modelo base Strata: https://huggingface.co/strata-engine/Qwen4-35B-A3B-Strata
- LoRA langleak-fix: https://huggingface.co/Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA
- LoRA Multilingual-Fix: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Modelo base DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
