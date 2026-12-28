# Dave-Lab/Qwen4-35B-A3B-Unbound-v2.0-StyleTune-Gufo-GGUF

## Resumen

Qwen4-35B-A3B-Unbound-v2.0-StyleTune-Gufo-GGUF es un reempaquetado en GGUF de precisión mixta del modelo Qwen4-35B-A3B-Unbound v2.0 (nokeep.ai), con la capa de salida (`lm_head`) mezclada en `float32` con el `lm_head` BF16 de Gryphe/Qwen4-35B-A3B-StyleTune. Lo publica Dave-Lab y está orientado a equipos con AMD Strix Halo (`gfx1151`) que ejecutan el runtime Gufo, aunque los ficheros GGUF son estándar y pueden cargarse en llama.cpp.

El propósito del modelo es doble: conservar el backbone "Unbound" (variante de rol, escritura creativa y menos censurada) y modular el estilo de la prosa mediante el ratio de mezcla del `lm_head`, sin tocar ni una sola capa del transformer. Se ofrecen dos variantes con pesos byte a byte idénticos en todo el trunk, los expertos MoE, la tabla PLE, la cabeza MTP y el proyector de visión: una mezcla 80/20 (por defecto, más StyleTune) y otra 60/40 (más anclaje Unbound v2.0 para estabilidad de las etiquetas think y del contexto largo).

El modelo es relevante como ejemplo de cuantización "quirúrgica" para hardware con memoria unificada: un Q4_K_XL de 36,42 GB con `lm_head` en Q8_0, expertos enrutados en Q4_K/Q6_K, tabla PLE en IQ4_NL y cabeza MTP incluida para decodificación especulativa. Se publica bajo licencia Apache 2.0 con aviso de atribución incluido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con MoE y capas SSM/hyper-connections (familia `qwen4exp`), más cabeza MTP y proyector de visión |
| Parametros totales | No disponible con verificación; el alcance del recuento de parámetros no está verificado (el ID indica "35B-A3B", dato no confirmado por el autor) |
| Parametros activos | No disponible con verificación (el ID sugiere "A3B") |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_XL (precisión mixta: Q4_K, Q6_K, Q8_0, IQ4_NL, F16, BF16, F32); proyector de visión en BF16 |
| Idiomas soportados | No disponibles (la imatrix de origen se denomina `unbound-v2.0-multilingual`, sin lista de idiomas) |
| Licencia | Apache 2.0 (con fichero NOTICE de atribución obligatoria) |
| Formato de pesos | GGUF (`Q4_K_XL` de 36,42 GB, `mmproj-BF16.gguf` de 0,90 GB) |

## Arquitectura y entrenamiento

La arquitectura procede del backbone Qwen/Qwen4-35B-A3B (Apache 2.0) tal como lo distribuye **Qwen4-35B-A3B-Unbound v2.0 de nokeep**. Según la model card, el modelo combina capas de atención con módulos SSM, hyper-connections y una tabla PLE (per-layer token embedding) de gran tamaño, más una cabeza MTP (multi-token prediction) en `blk.40.*` que habilita decodificación especulativa, y un proyector de visión `qwen3vl_merger` para entrada multimodal. El autor del reempaquetado verifica que los 912 tensores respetan la lista blanca de `qwen4exp_model/weights.cpp` de Gufo (sin `Q5_0`, `Q4_0` ni `IQ*` en expertos enrutados).

No se dispone de información sobre volumen de tokens, composición del dataset, ni sobre si hubo RLHF, DPO o fine-tuning mediante roleplay. Lo que sí describe la model card es la receta de cuantización y mezcla: los 40 niveles del trunk, los expertos MoE, la tabla PLE y la cabeza MTP provienen intactos de Unbound v2.0; solo `output.weight` se sustituye por una mezcla directa en FP32 de dos `lm_head` BF16 (Unbound v2.0 y StyleTune) en ratio 80/20 o 60/40, cuantizada después a Q8_0. La cuantización se realizó con `llama-quantize` de `ggml-org/llama.cpp` (build `b13678`) con `--allow-requantize --imatrix`, usando la imatrix `unbound-v2.0-multilingual` de 599 chunks. Las dimensiones de tensor se normalizaron a 1D–3D (sin dimensiones unitarias finales) para compatibilidad con Gufo y con llama.cpp PR #31845+.

## Capacidades

- Generación de texto conversacional con orientación a rol y escritura creativa (tags `roleplay`, `creative-writing`).
- Modo de razonamiento mediante etiquetas think, cuya estabilidad varía según la mezcla del `lm_head` (la variante 60/40 está pensada para mejorarla).
- Comprensión de imágenes gracias al proyector `mmproj-BF16.gguf` (334 tensores: 224 en F32 y 110 en BF16).
- Decodificación especulativa nativa mediante la cabeza MTP incluida (`blk.40.*`).
- Soporte multilingüe no documentado explícitamente; la imatrix de origen es multilingüe.
- Tool calling / function calling y comportamiento de agente: no documentados en la información disponible.
- Modelo etiquetado como "uncensored", es decir, con menor rechazo en contenidos sensibles.

## Casos de uso

- Escritura creativa asistida: redacción de ficción, diálogos y prosa narrativa en la que el ajuste de estilo importa; la variante 80/20 prioriza la voz de prosa StyleTune y la reducción de clichés.
- Juegos de rol y personajes conversacionales: la combinación de backbone Unbound con el `lm_head` StyleTune busca diálogos con registro más cuidado y menos rechazos, desplegable en local sobre memoria unificada.
- Generación multimodal en escritorio: con `mmproj-BF16.gguf` se pueden describir o comentar imágenes desde una máquina con Strix Halo, sin depender de API externa.
- Exploración de style tuning como técnica: permite comparar dos ratios de mezcla de `lm_head` (80/20 frente a 60/40) con todas las demás capas idénticas, lo que aísla el efecto del `lm_head` sobre el estilo y sobre la adherencia al razonamiento.
- Evaluación de cuantizaciones híbridas para hardware con memoria unificada: útil para medir el compromiso entre huella de memoria (36,42 GB) y calidad al distribuir Q4_K en expertos y Q8_0 en atención, embeddings y `lm_head`.
- Inferencia local con decodificación especulativa: la cabeza MTP integrada permite probar aceleraciones de generación en llama.cpp/Gufo sin modelos draft adicionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: 36,42 GB para el GGUF principal `Q4_K_XL` más 0,90 GB para `mmproj-BF16.gguf` si se usa visión. Requiere memoria unificada o VRAM de al menos ~38–40 GB para dejar margen de contexto.
- Hardware objetivo declarado: AMD Strix Halo (`gfx1151`), donde el tamaño del fichero encaja en la memoria unificada del sistema.
- GPU del centro de datos: no hay datos de rendimiento, pero por tamaño encaja en una A100 40/80 GB o H100; no se proporcionan cifras de latencia ni throughput.
- GPU de consumo: no cabe en una RTX 4090 de 24 GB; en tarjetas de 32 GB (por ejemplo, modelos con 32 GB de VRAM) quedaría muy justo y sin margen de contexto.
- Despliegue: runtime Gufo (objetivo) y llama.cpp compatible con la versión de build indicada; el autor no menciona vLLM, TGI ni Ollama para esta distribución.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Dave-Lab/Qwen4-35B-A3B-Unbound-v2.0-StyleTune-Gufo-GGUF | No verificado (ID "35B-A3B") | No disponible | GGUF Q4_K_XL, 36,42 GB | Apache 2.0 + NOTICE | Backbone Unbound v2.0 con `lm_head` StyleTune mezclado 80/20 o 60/40, MTP y mmproj BF16 |
| nokeepai/Qwen4-35B-A3B-Unbound | No verificado | No disponible | Repo fuente (Q8_0 GGUF en variante -GGUF) | Apache 2.0 | Origen del backbone; mismo modelo sin la mezcla de `lm_head` con StyleTune |
| Gryphe/Qwen4-35B-A3B-StyleTune | No verificado | No disponible | Peso BF16 del `lm_head` | Apache 2.0 | Aporta únicamente el `lm_head` con sesgo estilístico |
| nsrag2030/Qwen4-35B-A3B-Unbound-StyleTune | No verificado | No disponible | Mezcla v1.4 (concepto 0,80/0,20) | No disponible | Precursor conceptual del merge; la model card lo cita como inspiración |

## Limitaciones y advertencias

- Alucinación: sin benchmarks ni evaluación de fidelidad publicados; el uso en producción de tareas factuales requiere validación propia.
- Sesgos: no documentados por el autor; la variante "uncensored" implica menor rechazo y, por tanto, mayor exposición a contenido sensible o sesgado.
- Contexto e idiomas: no se declara longitud de contexto ni lista de idiomas; la adherente al contexto largo depende de la variante (60/40 más estable según el autor).
- Licencia: Apache 2.0 exige conservar el fichero `NOTICE` de atribución de nokeep; no está claro desde esta ficha si el etiquetado "uncensored" choca con los términos de uso del modelo base Qwen.
- Compatibilidad: la model card advierte de que la cuantización está verificada frente a Gufo y a llama.cpp PR #31845+; versiones anteriores de llama.cpp podrían no cargar las dimensiones normalizadas.
- Uso comercial: la licencia Apache 2.0 lo permite en principio, pero conviene revisar la licencia del modelo base Qwen y las políticas de uso del fine-tune Unbound antes de distribuir.
- No hay evaluación de calidad diferenciada entre las variantes 80/20 y 60/40; la única evidencia es cualitativa en la model card.
- Repo de 73,7 GB: hay que descargar solo los ficheros necesarios.

## Enlaces

- Hugging Face: https://huggingface.co/Dave-Lab/Qwen4-35B-A3B-Unbound-v2.0-StyleTune-Gufo-GGUF
- Modelo base Unbound: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- GGUF de origen: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-GGUF
- StyleTune: https://huggingface.co/Gryphe/Qwen4-35B-A3B-StyleTune
- Merge inspiración: https://huggingface.co/nsrag2030/Qwen4-35B-A3B-Unbound-StyleTune
- Modelo Qwen de partida: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Sitio del autor del backbone: https://nokeep.ai
- Runtime Gufo: https://github.com/gufo-org/gufo
- llama.cpp: https://github.com/ggml-org/llama.cpp
