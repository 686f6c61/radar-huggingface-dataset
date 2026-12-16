# jakeatx/Swift-Qwen4-35B-A3B-ATX-24GB-4.6bpw-GGUF

## Resumen

`jakeatx/Swift-Qwen4-35B-A3B-ATX-24GB-4.6bpw-GGUF` es una cuantización GGUF de 4,6 bits por peso (formato propietario AmpInt+ de llamAmpere) del modelo `ukisai/Swift-Qwen4-35B-A3B`, un fine-tune de razonamiento conciso del Qwen4-35B-A3B de Qwen. El modelo base es un transformer con mezcla de expertos (MoE) de 35.896.231.808 parámetros totales, de los cuales solo una fracción se activa por token (A3B), lo que permite inferencia rápida en hardware de consumo. El repo ocupa 20,4 GB y está diseñado específicamente para caber entero en una única GPU Ampere de 24 GB (RTX 3090 / 3090 Ti).

La relevancia de esta ficha radica en que no se trata de un GGUF estándar: requiere el runtime llamAmpere (v0.8.2.2 o superior) y no carga en llama.cpp de serie. Incluye además un vector de control opcional de 626 KB para "decensurado" en tiempo de ejecución sin modificar los pesos en disco, y depende de una tabla externa de embeddings N-gram de 20B parámetros que se descarga por separado. Es, por tanto, un artefacto muy especializado para usuarios con RTX 30-series que quieran servir un MoE grande con contexto muy largo en VRAM limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con atención lineal y lineal-attention híbrida, más cabeza MTP (multi-token prediction) integrada |
| Parametros totales | 35.896.231.808 (metadatos del Hub) |
| Parametros activos | no disponible (la nomenclatura A3B sugiere ~3B activos, pero no se confirma en la información proporcionada) |
| Longitud de contexto | Hasta ~500K tokens según el autor, usando caché KV de 4 bits SJ-KVaRN y 24 GB de VRAM |
| Tipos de cuantizacion | AmpInt+ (`AI+`) 4,6 bpw; capas sensibles en `AI6.5NL` (6,5 bits) y `AmpInt+` 4 bits; expertos MoE en 4 y 5 bits (sin tensores de 3 bits); embeddings, routers y residuales en `Q8_0`; normas en `F32` |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp / llamAmpere) |

## Arquitectura y entrenamiento

El modelo base `Qwen4-35B-A3B` es un transformer con mezcla de expertos que combina capas de atención convencional con capas de atención lineal, lo que reduce el coste de contexto largo. Incorpora además una cabeza MTP (multi-token prediction) integrada que actúa como borrador para decodificación especulativa, y una tabla de embeddings N-gram por capa de 20B parámetros (`qwen4_ple_*`), verificada byte a byte idéntica a la del Qwen4-35B-A3B original. Sobre ese base, UkisAI publica `Swift-Qwen4-35B-A3B` como un fine-tune orientado a "thinking conciso", es decir, respuestas razonadas pero más breves.

La cuantización de este repo es obra de jakeatx y usa el formato AmpInt+ de llamAmpere, con calibración por Hessiano completa por experto para los expertos MoE enrutados (4 y 5 bits), capas sensibles en 6,5 bits y `Q8_0` para embeddings, routers y residuales de hiperconexión. El autor no detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el fine-tune Swift. Como innovación destacable, el repo incluye un vector de control proyectivo ortonormal de 3 direcciones (capas 8–33, 625,6 KiB) que se aplica en tiempo de ejecución con llamAmpere v0.9.1+ para eliminar rechazos sin tocar los pesos; según el autor, supone un +2,85 % de perplejidad en prosa frente al baseline limpio (7,83 PPL), frente al +12,03 % de una edición completa de pesos tipo Heretic, con ~1,2 % de sobrecoste en velocidad de decodificación.

## Capacidades

- Generación de texto conversacional multi-turno con modo de razonamiento ("thinking") activable o desactivable.
- Razonamiento de varios pasos y respuestas concisas gracias al fine-tune Swift.
- Procesamiento de imagen y texto (`pipeline_tag: image-text-to-text`), aunque la información disponible no detalla el codificador visual.
- Contexto muy largo: hasta ~500K tokens en una sola RTX 3090 con caché KV de 4 bits.
- Decodificación especulativa mediante la cabeza MTP integrada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.
- Control vectorial opcional en tiempo de ejecución para suprimir rechazos (`--decensor` o `--control-vector ... --cvec-mode project`).

## Casos de uso

- Análisis de documentos largos en una sola GPU: con ~500K tokens de contexto y 24 GB de VRAM, el modelo puede resumir o responder preguntas sobre contratos, informes o bases de código extensas sin trocear el input.
- Asistente de código local en estación de trabajo: al ser un MoE con pocos parámetros activos y caber en una RTX 3090, permite autocompletado y refactorización sin depender de la nube.
- Servicio multi-usuario en 2× RTX 3090 en modo Replica: el autor indica que dos 3090 permiten servir varias sesiones concurrentes, útil para equipos pequeños con presupuesto de hardware limitado.
- Razonamiento con modo thinking para tareas de matemáticas o lógica: el fine-tune Swift reduce la verbosidad del razonamiento, lo que abarata el coste por consulta en producción.
- Evaluación de seguridad y alineamiento: el vector de control proyectivo permite comparar el comportamiento con y sin "decensurado" sobre los mismos pesos, útil para investigación en robustez de refusals.
- Prototipado de pipelines multimodal (imagen + texto) en local, dado el pipeline `image-text-to-text` declarado.
- Investigación sobre cuantización extrema: el repo documenta el impacto en perplejidad de distintas estrategias (AmpInt+ vs. edición de pesos), lo que sirve como referencia metodológica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor solo reporta métricas internas de perplejidad en prosa: 7,83 PPL para el baseline limpio de 4,6 bpw, +2,85 % con el vector de decensurado proyectivo y +12,03 % con edición completa de pesos tipo Heretic. También indica 0/30 rechazos duros en un conjunto de 30 prompts reservados, tanto en modo thinking ON como OFF, y ~1,2 % de sobrecoste en velocidad de decodificación por el vector.

## Requisitos de hardware

- VRAM: el fichero principal ocupa 20,44 GB (19,04 GiB), por lo que cabe en una GPU de 24 GB (RTX 3090 / 3090 Ti) con margen para caché KV de 4 bits y hasta ~500K tokens de contexto.
- GPU recomendadas: RTX 3090, RTX 3090 Ti (arquitectura Ampere, requisito del formato AmpInt+). Para servicio multi-usuario, 2× RTX 3090 en modo Replica.
- GPU no soportadas: el formato AmpInt+ es específico de Ampere; no se indica compatibilidad con Ada, Hopper ni consumer GPUs de otras generaciones.
- Almacenamiento: además de los 20,44 GB del modelo, hay que descargar la tabla N-gram externa: 21,76 GB en 8 bits (por defecto), 15,36 GB en 5 bits o 11,52 GB en 4 bits. Por defecto llamAmpere la transmite bajo demanda desde NVMe SSD, sin ocupar VRAM ni RAM del sistema.
- Despliegue: exclusivamente mediante llamAmpere (Linux y Windows, releases en GitHub). No carga en llama.cpp estándar. El autor proporciona comandos con `llama-server`, `--ple <tabla>` y `--preset auto`.
- Latencia y throughput: no disponibles; solo se menciona el ~1,2 % de sobrecoste del vector de decensurado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Runtime | Disponibilidad |
|---|---|---|---|---|---|
| jakeatx/Swift-Qwen4-35B-A3B-ATX-24GB-4.6bpw-GGUF | 35,9B totales (MoE A3B) | ~500K (con KV 4 bits) | Apache 2.0 | llamAmpere v0.8.2.2+ | GGUF en HF |
| jakeatx/Swift-Qwen4-35B-A3B-Uncensored-ATX-AI4.6-24GB-GGUF | 35,9B totales (MoE A3B) | no disponible | Apache 2.0 | llamAmpere v0.8.2.2+ | GGUF en HF; pesos ya decensurados con Heretic |
| ukisai/Swift-Qwen4-35B-A3B (base) | 35,9B totales (MoE A3B) | no disponible | Apache 2.0 | llama.cpp / transformers | Pesos originales en HF |
| Qwen/Qwen4-35B-A3B (base original) | 35,9B totales (MoE A3B) | no disponible | no disponible | llama.cpp / transformers | Pesos originales en HF |

La diferencia clave frente al resto es el runtime: este GGUF solo funciona con llamAmpere, mientras que el modelo base y el fine-tune sin cuantizar pueden ejecutarse con llama.cpp estándar o transformers. Frente a la variante Uncensored del mismo autor, este repo mantiene los pesos limpios y aplica el decensurado como vector opcional, con menor impacto en perplejidad según el autor.

## Limitaciones y advertencias

- Requiere llamAmpere v0.8.2.2+ (y v0.9.1+ para el vector de decensurado); no es compatible con llama.cpp estándar ni con Ollama, vLLM o TGI.
- El formato AmpInt+ está pensado para GPUs Ampere (RTX 30-series); no se garantiza su funcionamiento en otras arquitecturas.
- Dependencia obligatoria de una tabla N-gram externa de 11,5–21,8 GB que hay que descargar aparte; sin ella el modelo no funciona correctamente.
- Idiomas soportados no disponibles: no se puede asumir un buen rendimiento en castellano sin evaluarlo.
- Riesgo de alucinación inherente a los modelos de lenguaje; el modo thinking conciso de Swift puede reducir la verbosidad pero no elimina el riesgo.
- El vector de decensurado elimina rechazos de seguridad; su uso en producción conlleva implicaciones legales y de política de contenido que deben evaluarse.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Al ser una cuantización de 4,6 bpw con expertos en 4 bits, hay pérdida de calidad frente al BF16 original; el autor solo reporta perplejidad en prosa, no benchmarks de tareas.
- El repo tiene 781 descargas y 0 likes en el momento de la consulta, lo que indica una adopción muy limitada y poca validación comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jakeatx/Swift-Qwen4-35B-A3B-ATX-24GB-4.6bpw-GGUF
- Modelo base (fine-tune Swift): https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Tabla N-gram companion: https://huggingface.co/jakeatx/Qwen4-35B-A3B-ATX-Companions-GGUF
- Variante Uncensored del mismo autor: https://huggingface.co/jakeatx/Swift-Qwen4-35B-A3B-Uncensored-ATX-AI4.6-24GB-GGUF
- Runtime llamAmpere (releases): https://github.com/JakeATX/llamAmpere/releases
- Repositorio llamAmpere: https://github.com/JakeATX/llamAmpere
- Licencia: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B/blob/main/LICENSE
- Sitio de UkisAI: https://ukisai.com
