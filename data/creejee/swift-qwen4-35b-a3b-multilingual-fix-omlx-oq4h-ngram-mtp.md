# CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-oMLX-oQ4h-ngram-mtp

## Resumen

Swift-Qwen4-35B-A3B-Multilingual-Fix-oMLX-oQ4h-ngram-mtp es una cuantización de 4 bits en formato oMLX `oQh v2` (Trellis) del modelo Qwen4-35B-A3B, un transformer de arquitectura MoE (Mixture of Experts) con 35.000 millones de parámetros totales y 3.000 millones activos, especializado en tareas de visión y texto (pipeline `image-text-to-text`). Lo publica el usuario CreeJee sobre el trabajo previo de Jundot, ukisai, Baguvics y LPFchan, combinando en una sola pasada FP32/FP64 el razonamiento conciso de Swift, correcciones anti-fuga de CJK y correcciones multilingües.

El modelo está pensado exclusivamente para el runtime oMLX en Apple Silicon (versión 0.8.6rc2 o superior, con motor MLX in-process). Su rasgo más distintivo es que mantiene una tabla PLE N-gram en BF16 de 41,0 GB en disco que, con la opción de offload a SSD activada, consume 0 GB de RAM residente, dejando el peso residente real en unos 22,4 GB. Esto permite ejecutar un MoE de 35B en Macs con 36 GB o más de memoria unificada.

Es relevante ahora porque demuestra que es posible preservar precisión BF16 en tokens raros y multilingües sin pagar el coste de RAM, y porque integra correcciones de fuga de caracteres CJK y multilingües directamente en los tensores Trellis, algo poco habitual en cuantizaciones de este tipo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con encoder de visión y cabeza MTP |
| Parametros totales | 35B (35.000 millones, segun el nombre del modelo) |
| Parametros activos | 3B (3.000 millones, segun el nombre del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ4h (Trellis t6, 4 bits), lm_head en 8-bit affine gs=64, tabla PLE N-gram en BF16 |
| Idiomas soportados | no disponible (el nombre indica soporte multilingüe con correcciones para coreano y CJK) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (16 shards, formato oMLX `oqh-trellis` v2) |

## Arquitectura y entrenamiento

El modelo es un MoE de tipo Qwen4 con 35B parámetros totales y 3B activos, e incluye un encoder de visión (pipeline `image-text-to-text`), una cabeza MTP (Multi-Token Prediction) para decodificación especulativa y una tabla PLE (Probabilistic Lookup Embedding) N-gram en BF16. La cuantización oQ4h aplica kernels Metal Trellis `t6` a 130 unidades del tronco (atención estándar y GDN) y 61 módulos affine, con el `lm_head` en 8-bit affine (gs=64). Según la model card, los expertos enrutados (`switch_mlp`), la cabeza MTP, el encoder de visión y los 8 shards de la tabla PLE son byte-idénticos a los del modelo base Jundot.

El entrenamiento y ajuste proceden de varios modelos base encadenados: `Jundot/Qwen4-35B-A3B-oQ4h-ngram-mtp` (imatrix de cobertura de expertos del 99,96% con 1024 muestras), `ukisai/Swift-Qwen4-35B-A3B` (razonamiento conciso), `Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA` y `LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA v3.2`. El injerto se realizó en una sola pasada FP32/FP64 sobre los tensores Trellis nativos, con cosenos de similitud de 0,99879 en el `lm_head` y mínimos de 0,999844 en las capas `t6`. No se detallan el número de tokens de entrenamiento ni la composición del dataset.

## Capacidades

- Generación de texto y razonamiento conciso (herencia del ajuste Swift).
- Procesamiento de imagen y texto (pipeline `image-text-to-text`, encoder de visión incluido).
- Decodificación especulativa mediante cabeza MTP (`mtp_enabled: true`).
- Soporte multilingüe con correcciones anti-fuga de CJK y ajuste multilingüe (etiquetas `multilingual-fix`, `korean`).
- Preservación de precisión en tokens raros y código gracias a la tabla PLE N-gram en BF16 con offload a SSD.
- Capacidad de ejecución en Apple Silicon mediante el runtime oMLX con kernels Metal Trellis.
- No se detalla en la información disponible si soporta tool calling, function calling o agentes multi-paso.

## Casos de uso

- Asistente local en Mac con memoria unificada de 36 GB o más: el modelo cabe con 22,4 GB residentes y 0 GB de RAM para la tabla PLE, permitiendo conversaciones de texto e imagen sin depender de la nube.
- Análisis de imágenes en flujo local: al incluir encoder de visión y pipeline image-text-to-text, puede describir o razonar sobre capturas y diagramas en un portátil Apple Silicon.
- Generación de código y razonamiento conciso: el ajuste Swift reduce la verbosidad y la cabeza MTP acelera la decodificación, útil en autocompletado y revisión de código en el IDE.
- Trabajo multilingüe con foco en coreano y CJK: las correcciones anti-fuga evitan la mezcla de caracteres entre idiomas en aplicaciones de traducción o atención al cliente.
- Prototipado de investigación en cuantización: sirve como referencia reproducible de injerto de LoRAs en tensores Trellis con verificación SHA-256 por shard.
- Despliegue en entornos con restricciones de privacidad: al ejecutarse 100% en local con licencia Apache 2.0, encaja en flujos donde no se pueden enviar datos a APIs externas.
- Evaluación de decodificación especulativa: la cabeza MTP y la tabla PLE permiten medir ganancias de throughput en hardware Apple frente a decodificación autoregresiva estándar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- RAM residente de pesos: aproximadamente 22,4 GB para la variante oQ4h.
- Tabla PLE N-gram: 41,0 GB en disco (38,15 GiB), 0 GB de RAM con `qwen4_ple_ssd_offload: true`.
- Tamaño total en disco: aproximadamente 63,4 GB (16 shards safetensors).
- Mac recomendado: 36 GB o más de memoria unificada (Apple Silicon).
- No es compatible con GPU NVIDIA ni con `mlx-lm` estándar ni con Splash; requiere oMLX v0.8.6rc2+ (v0.8.7+ recomendado) con motor MLX in-process.
- Opciones de despliegue: exclusivamente oMLX con `trust_remote_code: true`, `qwen4_ple_ssd_offload: true` y `mtp_enabled: true`.
- Latencia y throughput: no disponibles (la model card menciona verificaciones en vivo sobre un prototipo hermano oQ3h, sin cifras concretas).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-oQ4h (este) | 35B totales / 3B activos | no disponible | oQ4h Trellis + PLE BF16 | Apache 2.0 | oMLX en Apple Silicon |
| Swift-Qwen4-35B-A3B-oQ3h | 35B / 3B | no disponible | oQ3h Trellis (~18,2 GB RAM) | Apache 2.0 | oMLX en Apple Silicon |
| Swift-Qwen4-35B-A3B-oQ6h | 35B / 3B | no disponible | oQ6h Trellis (~30,6 GB RAM) | Apache 2.0 | oMLX en Apple Silicon |
| Jundot/Qwen4-35B-A3B-oQ4h-ngram-mtp | 35B / 3B | no disponible | oQ4h Trellis (base sin ajustes Swift/multilingüe) | Apache 2.0 | oMLX en Apple Silicon |

Las variantes oQ2h y oQ2.5h del mismo track reducen el peso residente a ~14,6 GB y ~15,1 GB respectivamente, a costa de menor precisión en el tronco. No se dispone de comparativas con modelos fuera del ecosistema oMLX.

## Limitaciones y advertencias

- Formato propietario `oqh-trellis` v2: no funciona con `mlx-lm` estándar, Splash ni con GPUs NVIDIA; requiere oMLX 0.8.6rc2+ y `trust_remote_code: true`.
- Dependencia crítica de `qwen4_ple_ssd_offload: true`: sin esa opción, la tabla PLE de 41 GB se cargaría en RAM y el modelo no cabría en Macs de 36 GB.
- Riesgo de alucinación no evaluado en la información disponible; no hay benchmarks publicados.
- Sesgos no documentados; las correcciones multilingües y anti-CJK son heurísticas de ajuste, no garantías.
- Longitud de contexto no especificada, lo que impide planificar cargas de contexto largo.
- Licencia Apache 2.0 permite uso comercial, pero la cadena de modelos base (Jundot, ukisai, Baguvics, LPFchan) debe verificarse individualmente.
- El repositorio tiene 0 descargas y 0 likes y fue creado en diciembre de 2026; no hay validación comunitaria independiente.
- Las verificaciones de integridad por shard (SHA-256, cosenos) son autoinformadas por el autor.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-oMLX-oQ4h-ngram-mtp
- Modelo base Jundot: https://huggingface.co/Jundot/Qwen4-35B-A3B-oQ4h-ngram-mtp
- Modelo base ukisai: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- LoRA Baguvics: https://huggingface.co/Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA
- LoRA LPFchan: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Variante oQ2h: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-oMLX-oQ2h-ngram-mtp
- Variante oQ2.5h: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-oMLX-oQ2.5h-ngram-mtp
- Variante oQ3h: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-oMLX-oQ3h-ngram-mtp
- Variante oQ6h: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-oMLX-oQ6h-ngram-mtp
