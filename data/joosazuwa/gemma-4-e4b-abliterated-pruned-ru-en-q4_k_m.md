# Joosazuwa/gemma-4-e4b-abliterated-pruned-ru-en-Q4_K_M

## Resumen

Gemma-4-E4B abliterated, pruned RU+EN, Q4_K_M es una compilación GGUF derivada de la familia Gemma 4 de Google, publicada por el usuario Joosazuwa. Parte del checkpoint abliterated de huihui-ai (que elimina la dirección de "rechazo" de los pesos) y aplica además un pruning del vocabulario BPE del 27,1 %, eliminando scripts CJK, kana, árabe, devanagari, coreano y tailandés, conservando segmentación token a token en ruso, inglés y código. El resultado es un modelo de 6.573.942.314 parámetros totales empaquetado en un GGUF Q4_K_M de 4,56 GB.

La relevancia de esta ficha es doble. Por un lado, demuestra una técnica de compresión poco habitual: el pruning de vocabulario sobre matrices de embedding (embed_tokens y per_layer_embeddings del mecanismo MatFormer), que reduce el tamaño del repositorio un 14,6 % sin degradar la perplejidad. Por otro, incluye un draft MTP (multi-token prediction) de 4 capas y hidden 256 para decodificación especulativa, aunque el autor reporta que no se conecta por defecto por su bajo accept rate.

La licencia declarada es Apache 2.0, aunque el enlace de licencia apunta a los términos de Gemma 4 de Google, lo que introduce una ambigüedad que conviene verificar antes de uso comercial. El modelo está pensado para inferencia local en llama.cpp y para usuarios que necesitan un modelo sin censura con buen rendimiento en ruso, inglés y código.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 4), con mecanismo MatFormer / per_layer_embeddings; 42 capas |
| Parametros totales | 6.573.942.314 |
| Parametros activos | no disponible (no se declara como MoE) |
| Longitud de contexto | 8192 tokens (usado en la medición del autor con `-ngl 99`) |
| Tipos de cuantizacion | Q4_K_M (5.53 BPW); el repo incluye además draft f16 |
| Idiomas soportados | Ruso, inglés y código (por el pruning de vocabulario); resto de idiomas degradado o eliminado |
| Licencia | Apache 2.0 (con license_link a los términos de Gemma 4 de Google) |
| Formato de pesos | GGUF (llama.cpp); draft en GGUF f16 |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 42 capas con el mecanismo MatFormer de Gemma, que mantiene dos matrices de embedding grandes: `embed_tokens` (262.144 × 2560, ≈0,67B parámetros) y `per_layer_embeddings` (mecanismo heredado de Gemma-3n). No es una destilación ni un fine-tuning: tras la abliteración de huihui-ai, los pesos del modelo de lenguaje no se modifican; solo se alteran el tokenizador y las dos matrices de vocabulario. La cadena de procedencia es: `google/gemma-4-E4B-it` (BF16) → `huihui-ai/Huihui-gemma-4-E4B-it-abliterated` (SHA-256 `12ebda06…` verificado byte a byte) → pruning de vocabulario → GGUF f16 (13.160.923.040 B, 16 BPW) → `llama-quantize` con receta plain sin imatrix → Q4_K_M de 4.556.892.832 B.

El pruning reduce el vocabulario de 262.144 a 191.221 tokens (−70.923, −27,1 %), lo que supone −0,94B parámetros de vocabulario y una reducción de tamaño del 14,6 % frente al abliterated sin prunar (5,34 GB → 4,56 GB). El autor reporta que la segmentación en ruso, inglés y código coincide token a token, y que la perplejidad en held-out mejora ligeramente: ru −0,023 %, en −0,001 %, code −0,002 %; la self-PPL pasa de 2,4167 a 2,4166 (Δ 0,004 %). El draft MTP se construye a partir de `google/gemma-4-E4B-it-assistant` (4 capas, hidden 256) y se pruna con la misma máscara `keep_sorted`, dando un f16 de 131.552.256 B. El autor advierte que el draft no se ablitera porque solo predice tokens siguientes y no genera texto.

## Capacidades

- Generación de texto conversacional multi-turno en ruso e inglés.
- Generación de código, con segmentación de tokens preservada para lenguajes de programación.
- Modo sin censura (abliterated): responde a prompts que el modelo original rechazaría, verificado conductualmente con probes de contenido difamatorio y ofensivo.
- Soporte de decodificación especulativa mediante draft MTP incluido en el repo (aunque no conectado por defecto).
- Compatible con endpoints de llama.cpp (`endpoints_compatible`).
- Capacidades multilingües limitadas a ruso, inglés y código; el resto de scripts (CJK, kana, árabe, devanagari, coreano, tailandés) han sido eliminados del vocabulario.
- No se declaran capacidades de visión, audio, tool calling ni agentes multi-paso en la información disponible.

## Casos de uso

- Generación de texto en ruso para medios o blogs: el vocabulario prunado conserva la segmentación rusa token a token, y el autor mide ~223 caracteres rusos por segundo (3,01 caracteres por token) en una RTX 3060 Laptop, lo que lo hace viable para redacción asistida local.
- Asistencia de código en inglés y lenguajes de programación: el pruning preserva la tokenización de código, y el modelo puede integrarse en editores o pipelines de CI/CD mediante llama.cpp para autocompletado y generación de fragmentos.
- Investigación sobre alineación y censura: al ser una variante abliterated verificada conductualmente, sirve para estudiar cómo se comporta un modelo sin la dirección de rechazo en probes concretos, comparándolo con el original-it.
- Despliegue en hardware de consumo: con 4,56 GB en Q4_K_M cabe completo en 6 GB de VRAM (RTX 3060 Laptop, `-ngl 99`, ctx 8192) sin offload, lo que permite prototipado local sin GPU de datacenter.
- Experimentación con decodificación especulativa: el repo incluye el draft MTP y documenta el accept rate (14,7 % frente a un umbral de rentabilidad del ~68 %), útil para estudiar por qué la especulación no rinde en esta configuración.
- Generación de contenido sin restricciones en entornos controlados: para pruebas de robustez, red teaming o evaluación de filtros, donde se necesita un modelo que no rechace por defecto.
- Compresión de modelos mediante pruning de vocabulario: como referencia reproducible de la técnica (pruning lossless sobre embed_tokens y per_layer_embeddings), aplicable a otras variantes de Gemma.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor sí reporta métricas propias de rendimiento y calidad:

| Metrica | Valor |
|---|---|
| Decode en RTX 3060 Laptop 6144 MiB (`-ngl 99`, ctx 8192) | 74,17 t/s |
| Throughput en ruso | ~223 caracteres/s (3,01 caracteres/token) |
| Perplejidad held-out vs referencia (ru) | −0,023 % |
| Perplejidad held-out vs referencia (en) | −0,001 % |
| Perplejidad held-out vs referencia (code) | −0,002 % |
| Self-PPL | 2,4167 → 2,4166 (Δ 0,004 %) |
| Accept rate del draft MTP | 14,7 % (umbral de rentabilidad ~68 %) |
| Impacto del draft en velocidad | −18 % |
| Accept rate del control original-it + su draft | 16,5 % |

## Requisitos de hardware

- VRAM estimada: ~4,56 GB para el GGUF Q4_K_M; el autor confirma que la modelo completa cabe en 6 GB de VRAM sin offload.
- GPU recomendadas: RTX 3060 Laptop 6144 MiB (medición real del autor), RTX 3060 de escritorio, RTX 4060, RTX 4090, A100 o H100 para mayor throughput.
- Cabe en GPU de consumo: sí, en cualquier GPU con 6 GB o más de VRAM (RTX 3060, 4060, 2060, etc.).
- Opciones de despliegue: llama.cpp (librería declarada), llama-quantize para recuantizar, endpoints compatibles con llama.cpp; no se declara soporte explícito de vLLM, Ollama o TGI en la información disponible.
- Latencia y throughput: 74,17 t/s de decode en RTX 3060 Laptop con ctx 8192 y `-ngl 99`; el draft MTP reduce la velocidad un 18 % con accept rate del 14,7 %, por lo que no se recomienda activarlo en esta configuración.
- El repo ocupa 4,7 GB, incluyendo el target Q4_K_M y el draft f16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-E4B abliterated pruned RU+EN Q4_K_M (este) | 6.573.942.314 | 8192 | Q4_K_M (4,56 GB) | Apache 2.0 | Hugging Face, llama.cpp |
| google/gemma-4-E4B-it (original) | ~8B (vocabulario completo) | no disponible | BF16 / GGUF | Gemma 4 license | Hugging Face |
| huihui-ai/Huihui-gemma-4-E4B-it-abliterated | 15.992.595.852 B en disco | no disponible | BF16 | no disponible | Hugging Face |
| gemma-4-e4b-pruned-ru-en-Q4_K_M (original-it pruned, publicado por el mismo autor) | vocabulario 190.421 | 8192 | Q4_K_M (4.548.138.816 B) | Apache 2.0 | Hugging Face |

La comparativa con modelos de otros fabricantes (Qwen, Llama, Mistral) no está disponible en la información proporcionada, ya que no se aportan datos de rendimiento comparables.

## Limitaciones y advertencias

- El vocabulario ha sido prunado un 27,1 %: los idiomas CJK, kana, árabe, devanagari, coreano y tailandés ya no están representados, por lo que el modelo no es utilizable en esos idiomas.
- La abliteración elimina la dirección de rechazo y el autor verifica que responde a prompts difamatorios u ofensivos; no es apto para despliegues públicos sin moderación externa.
- Riesgo de alucinación no cuantificado en la información disponible; no se publican benchmarks de fidelidad factual.
- Ambigüedad de licencia: se declara Apache 2.0 pero el `license_link` apunta a los términos de Gemma 4 de Google; conviene verificar la compatibilidad para uso comercial.
- El draft MTP incluido no se conecta por defecto y su accept rate (14,7 %) está muy por debajo del umbral de rentabilidad (~68 %), degradando la velocidad un 18 % si se activa.
- El draft publicado para la variante original-it (vocabulario 190.421) no es compatible con este target (191.221) porque llama.cpp exige coincidencia de vocabularios con tolerancia de 128 tokens y aquí la diferencia es de 800.
- La perplejidad mejorada se mide sobre held-out dentro de la parte conservada del vocabulario; no hay evaluación en dominios fuera de ruso, inglés y código.
- No se declaran capacidades de tool calling, agentes, visión ni audio, por lo que no debe asumirse su disponibilidad en producción.
- El modelo se distribuye únicamente en GGUF para llama.cpp; no se ofrece versión safetensors en este repo.

## Enlaces

- Hugging Face: https://huggingface.co/Joosazuwa/gemma-4-e4b-abliterated-pruned-ru-en-Q4_K_M
- Modelo base abliterated: https://huggingface.co/huihui-ai/Huihui-gemma-4-E4B-it-abliterated
- Modelo original: https://huggingface.co/google/gemma-4-E4B-it
- Draft assistant: https://huggingface.co/google/gemma-4-E4B-it-assistant
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
