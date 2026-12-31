# Ghost776/Qwen4-35B-A3B-Compact-Coder-192E

## Resumen

Qwen4-35B-A3B-Compact-Coder-192E es una derivada pruning del modelo Qwen/Qwen4-35B-A3B (un transformer MoE de 35B parámetros con 3B activos, 40 capas y 256 expertos enrutados por bloque) orientada a código y flujos agénticos. El autor, Ghost776, reduce el checkpoint de 256 a 192 expertos enrutados por capa (un recorte del 25 %) manteniendo intactos los pesos de los expertos supervivientes, el router recortado en paralelo y el bloque MTP de decodificación especulativa. La salida se distribuye en formato GGUF cuantizado UD-Q4_K_S, reutilizando la cuantización de Unsloth sin recuantizar.

La relevancia de este modelo es práctica: permite servir un MoE de ~35B en cuantización Q4 en hardware con alrededor de 24 GB de VRAM, con un recorte de pesos del 25 % respecto al original (48,1B de parámetros almacenados según los metadatos del Hub, incluyendo la tabla Engram), y sin sacrificar la capacidad de decodificación especulativa. El modelo es de texto únicamente: el proyector de visión (`mmproj`) no se incluye, y no dispone de datos de benchmarks, idiomas o requisitos publicados por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mixture of Experts), 40 capas principales + 1 bloque MTP de borrador |
| Parametros totales | 48.116.926.336 (metadatos del Hub, incluye tabla Engram) |
| Parametros activos | ~3B (A3B nominal del base); 8 expertos enrutados activos por token (top-8) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | UD-Q4_K_S (backbone) + IQ4_NL (tabla Engram n-gram) |
| Idiomas soportados | no disponible (el autor advierte de degradación en chat no inglés) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF, dividido en 2 shards (17,66 GB + 11,52 GB) |

## Arquitectura y entrenamiento

El modelo base es un MoE de 40 capas con 256 expertos enrutados por capa, 512 dimensione de espacio oculto por experto y 8 expertos activos por token, más un bloque MTP (Multi-Token Prediction) para decodificación especulativa. La derivada no se reentrena ni se recalibra: parte del build `UD-Q4_K_S` de `unsloth/Qwen4-35B-A3B-GGUF` (revisión `b068eeccbe...`) y realiza un slicing byte-exact de los expertos supervivientes. En cada capa principal (0–39) retiene los 176 expertos con mayor puntuación REAP (ponderación de enrutamiento × norma L2 de la salida del experto, acumulada sobre 24.576 muestras de código y agentes SWE del dataset `brijksharma/Qwen4-35B-A3B-Coding-REAP-Saliency`) y añade 16 expertos de "suelo general" (top-16 por saliencia sobre el split `general_anchor`), totalizando 192 por capa. La capa 40 (bloque MTP) no está cubierta por la saliencia pública, por lo que sus 192 expertos se eligen por norma L2 de las filas de `ffn_gate_inp.weight`.

Los pesos de los expertos conservados son byte-idénticos a los de Unsloth; las filas del router y la clave `qwen4exp.expert_count` se recortan en sincronía. La tabla Engram n-gram (`per_layer_token_embd.weight`, cuantizada IQ4_NL) se monta como segundo shard y se detecta automáticamente al cargar. El modelo permite además un ajuste en tiempo de ejecución para reducir los expertos activos de top-8 a top-7 mediante `--override-kv qwen4exp.expert_used_count=int:7` en llama.cpp.

## Capacidades

- Generación de texto y código especializada en dominios de programación y agentes SWE (por selección de expertos orientada al código).
- Razonamiento agéntico multi-paso parcialmente conservado por construcción del keep-list.
- Decodificación especulativa mediante bloque MTP (el cabezal se copia sin modificar y solo se carga si se activa MTP).
- Compatibilidad con el runtime `llama.cpp` (los shards se cargan pasando el primero).
- Ajuste en runtime del número de expertos activos (top-8 por defecto, top-7 opcional).
- No incluye visión (falta el `mmproj`).
- No se documentan en la información disponible capacidades de tool calling, function calling ni otros dominios.

## Casos de uso

- Autocompletado y generación de código en IDE: el recorte de 256 a 192 expertos por capa mantiene la especialización en código con un uso de memoria reducido, adecuado para despliegues locales con cuantización Q4.
- Asistentes de revisión de código en pipelines CI/CD: el modelo puede integrarse en llama.cpp para generar comentarios de PR y correcciones sobre diffs, aprovechando su orientación agéntica.
- Generación agéntica en entornos de desarrollo: el bloque MTP habilitado permite usar decodificación especulativa para reducir latencia en tareas de varios pasos.
- Prototipado local de flujos de SWE-agents en portátiles o estaciones de trabajo con GPU consumer de 24 GB, donde cargar un MoE de ~35B Q4 requiere ajustar el consumo de VRAM.
- Investigación sobre pruning de MoE: la publicación de `expert-selection/keeplist.json` con la lista de expertos conservados por capa y la procedencia completa permite reproducir o comparar metodologías de selección.
- Servicio de inferencia en entornos con límites de memoria: el sharding en dos archivos GGUF facilita el despliegue en máquinas con almacenamiento o memoria limitados.
- No se documenta en la información disponible un uso claro para chat general o multilingüe, ya que el propio autor advierte de degradación en esos dominios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor no reporta MMLU, HumanEval, GSM8K ni otras métricas en la model card, y la única validación cuantitativa es la coincidencia del keep-list con el manifiesto público de `brijksharma/Qwen4-35B-A3B-Coding-REAP25-GGUF` (idéntico en 34/40 capas y solapamiento de 189–192 expertos por capa, media 191,75).

## Requisitos de hardware

- Backbone (shard 1): 17,66 GB (16,45 GiB); shard 2 (tabla Engram IQ4_NL): 11,52 GB; total en disco: 27,18 GiB.
- VRAM estimada: alrededor de 20–24 GB para cargar ambos shards en GPU con margen para el contexto, dependiendo de la longitud de contexto configurada (no disponible).
- GPU recomendadas: no especificadas por el autor. Por tamaño, una RTX 4090 (24 GB) o A100/H100 (40–80 GB) permiten cargar el conjunto; una GPU de 16 GB exigiría offload parcial o cuantización adicional.
- Opciones de despliegue: `llama.cpp` (formato GGUF nativo, con soporte para sobreescribir `qwen4exp.expert_used_count`); vLLM, TGI y Ollama no se mencionan en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen4-35B-A3B-Compact-Coder-192E (este) | ~48,1B almacenados (35B-A3B nominal), 192/256 expertos por capa | no disponible | Apache-2.0 | Derivada pruning, GGUF UD-Q4_K_S, sin visión |
| Qwen/Qwen4-35B-A3B (base) | 35B-A3B, 256 expertos por capa | no disponible | Apache-2.0 | Modelo original completo |
| brijksharma/Qwen4-35B-A3B-Coding-REAP25-GGUF | 35B-A3B con recorte REAP25 (presumiblemente 192/256 expertos) | no disponible | no disponible | Manifiesto de referencia para comparar keep-lists |
| unsloth/Qwen4-35B-A3B-GGUF UD-Q4_K_S | 35B-A3B, sin recorte de expertos | no disponible | no disponible | Build fuente de esta derivada |

## Limitaciones y advertencias

- El modelo no es el Qwen4-35B-A3B base: el pruning de expertos sacrifica calidad generalista; el propio autor advierte de degradación medible en prosa, chat no inglés y traducción.
- No se incluye el proyector de visión (`mmproj`), por lo que la capacidad multimodal del base no está disponible.
- Riesgo de alucinación no evaluado ni documentado en la información disponible.
- La saliencia REAP utilizada proviene de un dataset de código y agentes SWE; el suelo de 16 expertos generales por capa es un compromiso introducido por este autor, no validado con benchmarks.
- El bloque MTP (capa 40) se selecciona por norma L2 del router porque la saliencia pública no cubre esa capa; su comportamiento con decodificación especulativa no está verificado en la información disponible.
- Licencia Apache-2.0 según los metadatos del modelo; no se indican restricciones adicionales.
- Uso en producción: requiere validación propia de calidad en el dominio objetivo; la ausencia de benchmarks publicados impide predecir el impacto real del recorte del 25 %.
- Idiomas soportados no declarados; el autor señala degradación en chat no inglés.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ghost776/Qwen4-35B-A3B-Compact-Coder-192E
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Build fuente (Unsloth): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Release de referencia REAP25: https://huggingface.co/brijksharma/Qwen4-35B-A3B-Coding-REAP25-GGUF
- Keep-list y procedencia: https://huggingface.co/Ghost776/Qwen4-35B-A3B-Compact-Coder-192E/blob/main/expert-selection/keeplist.json
- Chat template: https://huggingface.co/Ghost776/Qwen4-35B-A3B-Compact-Coder-192E/blob/main/chat_template.jinja
