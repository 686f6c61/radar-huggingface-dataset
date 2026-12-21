# CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-oMLX-oQ3h-ngram-mtp

## Resumen

Swift-Qwen4-35B-A3B-Multilingual-Fix-oMLX-oQ3h-ngram-mtp es una cuantización de 3 bits en formato propietario `oqh-trellis` v2 (oMLX) de un modelo MoE Qwen4 de 35B parámetros totales con 3B activos, derivado de una cadena de ajustes superpuestos: el modelo base `Jundot/Qwen4-35B-A3B-oQ3h-ngram-mtp`, el ajuste de razonamiento concisa `ukisai/Swift-Qwen4-35B-A3B`, y las correcciones anti-fuga de caracteres CJK de `Baguvics` y `LPFchan` (v3.2). El autor, CreeJee, publica esta variante como parte de una familia de cinco niveles de cuantización (`oQ2h` a `oQ6h`) para ejecución en Apple Silicon mediante MLX.

El modelo resuelve un problema muy concreto: ejecutar un MoE multimodal de 35B en equipos con memoria unificada limitada (32 GB o más) sin perder precisión en tokens raros ni en idiomas no ingleses. Para ello separa la tabla PLE (N-gram) en BF16 sin cuantizar (41,0 GB en disco) y la descarga a SSD en tiempo de ejecución (`qwen4_ple_ssd_offload`), de modo que los pesos residentes en RAM son solo ~18,2 GB. El repositorio completo ocupa 59,3 GB.

Su relevancia práctica es limitada fuera de Apple Silicon: requiere oMLX v0.8.6rc2+ con motor MLX en proceso, `trust_remote_code`, MTP activado y el offload de N-gram a SSD. No es compatible con `mlx-lm` estándar ni con Splash, y no dispone de pesos GGUF ni safetensors estándar para vLLM o llama.cpp.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE tipo transformer (`qwen4_moe`) con encoder de visión y cabeza MTP; cuantización Trellis `oQh v2` (oMLX) |
| Parámetros totales | 35B (según el nombre del modelo; recuento no verificado en el repo) |
| Parámetros activos | 3B (según el nombre del modelo; no verificado) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | 3 bits Trellis (`oQ3h`) en el tronco; `lm_head` en 8-bit affine (gs=64); tabla PLE N-gram en BF16 sin cuantizar |
| Idiomas soportados | No disponibles en la metadata; las etiquetas mencionan correcciones multilingües y coreano |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors en formato oMLX `oqh-trellis` v2 (16 shards, 59,3 GB) |
| Librería | mlx |
| Pipeline | image-text-to-text |
| Tamaño del repo | 59,3 GB |
| Pesos residentes en RAM | ~18,2 GB (con SSD N-gram Offload activado) |
| Fecha de creación | 2026-12-20 |

## Arquitectura y entrenamiento

El modelo es un MoE de la familia Qwen4 con 35B parámetros totales y 3B activos por token, según la nomenclatura del repositorio. El autor no publica detalles de arquitectura interna (número de capas, dimensión, número de expertos) ni de datos de entrenamiento: no hay información sobre tokens de preentrenamiento, composición del dataset ni si se aplicó RLHF o DPO. Lo que sí documenta es la cadena de ajustes y cuantización aplicada sobre el modelo base:

- Partida desde `Jundot/Qwen4-35B-A3B-oQ3h-ngram-mtp`, con una imatrix de cobertura de expertos del 99,96% sobre 1024 muestras.
- Injerto en una sola pasada (FP32/FP64) de `ukisai/Swift-Qwen4-35B-A3B` (razonamiento conciso) y de las correcciones anti-fuga CJK de `Baguvics` y `LPFchan v3.2`, directamente sobre los tensores Trellis `t6` y sobre módulos affine de 8 bits.
- La tabla PLE N-gram en BF16 (41,0 GB repartidos en los 8 últimos shards) se mantiene sin cuantizar y se descarga a SSD en tiempo de ejecución, lo que permite conservar precisión en tokens raros, multilingüismo y código sin coste de RAM residente.
- Los expertos enrutados (`switch_mlp`), la cabeza MTP, el encoder de visión y los shards PLE son byte-idénticos a los del modelo base `Jundot`, verificado por SHA-256.

La fidelidad del injerto se reporta con métricas de coseno: `lm_head` con cos 0,99879 en filas activas; atención/GDN con cos mínimo 0,999844 (t6) y 0,999921 (8-bit). Se parchean 1032 claves en total.

## Capacidades

- Generación de texto y razonamiento, con modo de razonamiento concisa heredado de `ukisai/Swift-Qwen4-35B-A3B`.
- Capacidad multimodal de imagen a texto (`image-text-to-text`), con encoder de visión incluido.
- Decodificación especulativa mediante cabeza MTP (`mtp_enabled`).
- Soporte multilingüe con correcciones específicas para fugas de caracteres CJK y coreano.
- Precisión reforzada en tokens raros, código y multilingüismo gracias a la tabla PLE N-gram en BF16.
- Soporte de tool calling y agentes: no disponible en la información proporcionada.
- Longitud de contexto máxima: no disponible.

## Casos de uso

- Inferencia local en Mac con 32 GB o más de memoria unificada: es el escenario principal para el que se diseñó el modelo; con SSD N-gram Offload los pesos residentes bajan a ~18,2 GB y permiten ejecutar un MoE de 35B en un portátil o Mac Studio.
- Asistente multimodal de escritorio: el pipeline `image-text-to-text` y el encoder de visión permiten describir imágenes, extraer texto de capturas o responder preguntas sobre documentos escaneados sin salir del equipo.
- Razonamiento conciso en producción: el ajuste `Swift` reduce la verbosidad de la cadena de pensamiento, útil en aplicaciones donde el coste por token de salida importa (resúmenes, clasificación, extracción estructurada).
- Aplicaciones multilingües en coreano y CJK: las correcciones de `Baguvics` y `LPFchan v3.2` atacan la fuga de caracteres entre idiomas, un fallo frecuente en modelos cuantizados de forma agresiva.
- Generación de código asistida en local: la tabla PLE BF16 preserva precisión en tokens raros y de código, adecuada para autocompletado o revisión de código en entornos sin conexión.
- Investigación sobre cuantización Trellis y offload a SSD: el repositorio documenta verificaciones SHA-256 por shard y métricas de coseno del injerto, lo que lo convierte en una referencia reproducible para estudiar cuantización extrema de MoE.
- Prototipado de decodificación especulativa con MTP: la cabeza MTP incluida permite medir aceleraciones de decodificación en MLX.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

El autor solo reporta métricas de fidelidad de la cuantización y del injerto de LoRA, no de calidad de tarea:

| Métrica | Valor |
|---|---|
| Coseno `lm_head` (filas activas, 223789) | 0,99879 |
| Coseno atención/GDN `t6` (mínimo / medio) | 0,999844 / 0,999845 |
| Coseno atención/GDN 8-bit (mínimo) | 0,999921 |
| Claves parcheadas | 1032 |
| Cobertura de expertos en imatrix | 99,96% (1024 muestras) |

## Requisitos de hardware

- RAM residente estimada: ~18,2 GB para los pesos cuantizados; la tabla PLE BF16 (41,0 GB) se descarga a SSD y no consume RAM residente si se activa `qwen4_ple_ssd_offload`.
- Memoria unificada recomendada: 32 GB o más en Apple Silicon. El autor indica 24 GB+ para los niveles `oQ2h` y `oQ2.5h`, 32 GB+ para este `oQ3h`, 36 GB+ para `oQ4h` y 48 GB+ para `oQ6h`.
- Almacenamiento: 59,3 GB de disco para este repositorio; el offload a SSD exige lectura secuencial rápida.
- GPU: exclusivamente Apple Silicon con Metal; no hay soporte documentado para NVIDIA (A100, H100, RTX 4090) porque el formato `oqh-trellis` v2 depende de kernels Metal de oMLX.
- Despliegue: oMLX v0.8.6rc2+ (se recomienda v0.8.7+) con motor MLX en proceso (`external_engine: None`), `trust_remote_code: true`, `mtp_enabled: true` y `qwen4_ple_ssd_offload: true`. No es compatible con `mlx-lm` estándar ni con Splash; para Splash existen repositorios hermanos `-MLX-Splash-oQ*e-mtp`. No hay pesos GGUF, vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles. El autor menciona una verificación en vivo sobre un prototipo hermano en Apple Silicon con oMLX 0.8.7, pero sin cifras de rendimiento en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-Multilingual-Fix oMLX `oQ3h` (este) | 35B totales / 3B activos (no verificado) | No disponible | oMLX `oqh-trellis` v2, 3 bits | Apache 2.0 | ~18,2 GB RAM residente, 59,3 GB en disco, solo Apple Silicon |
| Swift-Qwen4-35B-A3B-Multilingual-Fix oMLX `oQ2h` | 35B / 3B | No disponible | oMLX `oqh-trellis` v2, 2 bits | Apache 2.0 | ~14,6 GB RAM residente, 55,5 GB en disco, 24 GB+ de memoria unificada |
| Swift-Qwen4-35B-A3B-Multilingual-Fix oMLX `oQ4h` | 35B / 3B | No disponible | oMLX `oqh-trellis` v2, 4 bits | Apache 2.0 | ~22,4 GB RAM residente, 63,4 GB en disco, 36 GB+ de memoria unificada |
| Jundot/Qwen4-35B-A3B-oQ3h-ngram-mtp | 35B / 3B | No disponible | oMLX `oqh-trellis` v2, 3 bits | No disponible | Modelo base sin los injertos Swift, Baguvics ni LPFchan |
| ukisai/Swift-Qwen4-35B-A3B | 35B / 3B | No disponible | No disponible | No disponible | Ajuste de razonamiento concisa, no cuantizado en formato oMLX |

No se dispone de datos de benchmarks que permitan comparar el rendimiento de tarea entre estas variantes.

## Limitaciones y advertencias

- Compatibilidad muy restringida: solo funciona con oMLX v0.8.6rc2+ en Apple Silicon; no es ejecutable en `mlx-lm` estándar, Splash, vLLM, llama.cpp ni Ollama.
- Requiere `trust_remote_code: true`, lo que implica ejecutar código del repositorio; conviene auditar los scripts antes de usarlo en entornos sensibles.
- El offload de la tabla PLE a SSD es obligatorio para mantener los ~18,2 GB de RAM; sin él, la huella de memoria crece en 41,0 GB y la inferencia deja de ser viable en equipos de 32 GB.
- La cuantización a 3 bits Trellis puede degradar tareas sensibles a precisión numérica; el autor solo reporta métricas de coseno, no evaluaciones de calidad.
- Sesgos conocidos: no disponibles. El modelo hereda los sesgos del Qwen4 base y de los ajustes LoRA superpuestos, sin documentación al respecto.
- Riesgo de alucinación: no cuantificado en la información disponible.
- Idiomas: la metadata no declara la lista de idiomas soportados; las etiquetas sugieren correcciones para coreano y CJK, pero no hay evaluación publicada.
- Longitud de contexto: no disponible, lo que impide planificar aplicaciones con ventanas largas.
- Licencia Apache 2.0: permite uso comercial, pero las licencias de los modelos base y de los LoRA intermedios no están verificadas en esta información; conviene comprobarlas antes de desplegar en producción.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta, y fecha de creación en diciembre de 2026: no hay evidencia de uso comunitario ni de mantenimiento continuado.
- El recuento de parámetros (35B totales / 3B activos) procede del nombre del modelo y no está verificado en el repositorio.

## Enlaces

- Repositorio principal: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-oMLX-oQ3h-ngram-mtp
- Modelo base: https://huggingface.co/Jundot/Qwen4-35B-A3B-oQ3h-ngram-mtp
- Ajuste Swift: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- LoRA anti-fuga CJK (Baguvics): https://huggingface.co/Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA
- LoRA Multilingual-Fix (LPFchan): https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Variante `oQ2h`: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-oMLX-oQ2h-ngram-mtp
- Variante `oQ2.5h`: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-oMLX-oQ2.5h-ngram-mtp
- Variante `oQ4h`: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-oMLX-oQ4h-ngram-mtp
- Variante `oQ6h`: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-oMLX-oQ6h-ngram-mtp
