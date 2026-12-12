# Animateus/gemma-4-E2B-es-pt-en-GGUF

## Resumen

`Animateus/gemma-4-E2B-es-pt-en-GGUF` es una conversión a GGUF del checkpoint base `google/gemma-4-E2B` de Google, publicada por el usuario Animateus. No se trata de un modelo nuevo entrenado desde cero, sino de una redistribución con una modificación sustancial: el vocabulario original de 262.144 tokens se ha recortado a 96.883, conservando únicamente los tokens relevantes para español, portugués e inglés americano. El resultado es un fichero Q6_K de 2,41 GB frente a los 3,85 GB de la conversión GGUF completa del mismo autor.

El modelo conserva la arquitectura y los pesos del checkpoint original de Google (2.912.870.691 parámetros totales según los safetensors del modelo base), pero elimina las filas correspondientes del vocabulario en las tablas de embeddings (`token_embd` y `per_layer_token_embd`), renumera los identificadores de token y remapea los tokens especiales. Según el autor, aproximadamente la mitad de los parámetros del modelo original son tablas con una fila por token, de ahí que el recorte tenga un impacto tan grande en el tamaño del fichero.

La relevancia de esta ficha es doble: por un lado, documenta una técnica de compresión poco habitual (recorte de vocabulario guiado por frecuencia sobre corpus web) aplicada a un modelo de Google; por otro, advierte de las fuertes limitaciones que introduce ese recorte en idiomas no contemplados. El modelo está pensado para sugerencias de texto en dispositivo dentro de TypeSeer, no como modelo de propósito general. La licencia declarada es Apache 2.0, aunque Google mantiene restricciones de uso adicionales sobre la familia Gemma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 4), según modelo base; detalles de capas y atención no disponibles en la información proporcionada |
| Parametros totales | 2.912.870.691 (modelo base en safetensors); el GGUF recortado reduce el tamaño efectivo de las tablas de embeddings |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q6_K con importance matrix (imatrix); único fichero publicado |
| Idiomas soportados | Español, portugués e inglés americano (vocabulario recortado para estos tres); otros idiomas funcionan de forma degradada |
| Licencia | Apache 2.0, con restricciones adicionales de Google (Gemma Terms of Use, Prohibited Use Policy, Intended Use Statement) |
| Formato de pesos | GGUF (llama.cpp); convertido desde bf16 con `convert_hf_to_gguf.py` build b11115 |
| Tamano del fichero | 2,41 GB (Q6_K recortado) frente a 3,85 GB de la versión completa |
| Vocabulario | 96.883 tokens (de 262.144 originales) |
| Encoders multimodales | no incluidos (audio y visión eliminados) |
| SHA-256 | `1555488ce6760c4a62402e6a9ca0f7fbfe11b31197e21ea885f5af8b50251766` |

## Arquitectura y entrenamiento

El modelo no ha sido entrenado por el autor de esta conversión: se trata del checkpoint base `google/gemma-4-E2B`, del que no se dispone en la información proporcionada de detalles sobre número de tokens de entrenamiento, composición del dataset ni si hubo fases de RLHF o DPO. Al ser un checkpoint base (no instruction-tuned), está diseñado para continuación de texto con prompt en texto plano, no para seguir instrucciones en formato chat.

La modificación técnica realizada por Animateus consiste en un recorte de vocabulario guiado por frecuencia. Se conservaron todos los tokens que aparecen al menos 3 veces en aproximadamente 40 millones de caracteres de texto web por idioma (corpus FineWeb y FineWeb-2), todos los tokens necesarios para reconstruir las merges del tokenizer de esos tokens, y todos los tokens de control, de byte y ASCII imprimibles. Se eliminaron el resto de filas de `token_embd` y `per_layer_token_embd`, junto con las entradas y merges correspondientes del tokenizer, renumerando los ids y remapeando los especiales. El resto de capas y pesos permanece inalterado. La conversión se hizo a bf16, se recortó y se cuantizó a Q6_K con la misma importance matrix que la versión completa del mismo autor.

## Capacidades

- Generación de texto por continuación (modelo base, sin ajuste de instrucciones): completa frases y párrafos a partir de un prompt en texto plano.
- Sugerencia de texto en dispositivo: es el caso de uso declarado, integrado en TypeSeer para autocompletado de teclado.
- Cobertura léxica fuerte en español, portugués e inglés americano gracias al vocabulario recortado específicamente para estos idiomas.
- Capacidades multilingües degradadas: otros idiomas siguen funcionando mediante tokens más cortos o bytes, pero con peor predicción.
- No incluye capacidades de visión ni audio (los encoders fueron eliminados en esta conversión).
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso; al ser un checkpoint base, no se espera un comportamiento fiable en esos escenarios.
- No se documenta modo thinking ni capacidades especiales de razonamiento.

## Casos de uso

- Autocompletado de teclado en dispositivo: el modelo está optimizado para esta tarea según las mediciones del autor (120 pulsaciones en 1,9 s, 0,5 s de CPU y 260 MB de pico de memoria), lo que lo hace viable en hardware de consumo sin GPU dedicada.
- Predicción de siguiente palabra en editores de texto en español y portugués: el recorte de vocabulario preserva los tokens frecuentes de estos idiomas, con una tasa de "misma sugerencia" del 91,0% en español y 92,9% en portugués frente a la versión completa.
- Aplicaciones de mensajería con sugerencias rápidas: el bajo consumo de memoria (260 MB de pico) permite incrustarlo en apps móviles o de escritorio para sugerir respuestas cortas en conversaciones.
- Prototipado de modelos de lenguaje pequeños en llama.cpp: sirve como banco de pruebas para evaluar el impacto del recorte de vocabulario en calidad de generación antes de aplicar la técnica a otros modelos.
- Generación de texto creativo breve en español o portugués: al ser un modelo base, puede continuar textos literarios o periodísticos, aunque sin control fino por instrucciones.
- Investigación sobre compresión de vocabularios: el repositorio documenta con métricas concretas (tokens idénticos, caracteres ahorrados, primera palabra correcta) el efecto del recorte, útil para estudios de eficiencia de tokenizers.
- Filtrado o clasificación ligera de texto en los tres idiomas cubiertos, aprovechando la ventana de contexto (longitud no disponible) para procesar fragmentos moderados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor proporciona métricas propias de su test de continuación de texto en TypeSeer, comparando la versión completa con la recortada:

| Idioma | Recortado para él | Mismos tokens | Misma sugerencia | Caracteres ahorrados (completo → recortado) | Primera palabra correcta (completo → recortado) |
|---|---|---|---|---|---|
| es | sí | 100,0% | 91,0% | 2,10 → 2,12 | 47,6% → 47,9% |
| pt | sí | 100,0% | 92,9% | 1,57 → 1,59 | 40,3% → 40,3% |
| en | sí | 97,6% | 72,6% | 2,36 → 2,37 | 56,0% → 55,8% |
| pl | no | 0,0% | 13,6% | 1,75 → 0,32 | 40,4% → 12,2% |

Medición de rendimiento en 120 pulsaciones: versión completa 2,3 s (0,9 s de CPU, 376 MB de pico); versión recortada 1,9 s (0,5 s de CPU, 260 MB de pico).

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero Q6_K ocupa 2,41 GB; con overhead de contexto y KV cache, se puede ejecutar en GPUs con 4 GB o más de VRAM, y en CPU con 260 MB de pico según la medición del autor para la tarea de autocompletado.
- GPU recomendadas: cualquier GPU de consumo moderna (RTX 3060, RTX 4060, RTX 4090) puede alojar el modelo completo en VRAM; también es viable en GPUs de gama baja y en Apple Silicon vía Metal.
- Cabe en GPU de consumo: sí, en todas las GPU con 4 GB o más de VRAM; incluso en iGPU y CPU.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama (importando el GGUF), y cualquier runtime compatible con GGUF como llama-cpp-python o LM Studio. No se documenta soporte de vLLM ni TGI para este fichero.
- Latencia y throughput: 1,9 s para 120 pulsaciones con 0,5 s de CPU y 260 MB de pico en la prueba del autor; no se proporcionan cifras de tokens por segundo en GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Animateus/gemma-4-E2B-es-pt-en-GGUF (este) | 2,91 B (base) | no disponible | es, pt, en (recortado) | Apache 2.0 + restricciones Gemma | GGUF Q6_K | 2,41 GB, vocabulario de 96.883 tokens |
| Animateus/gemma-4-E2B-GGUF | 2,91 B (base) | no disponible | multilingüe completo | Apache 2.0 + restricciones Gemma | GGUF | 3,85 GB, vocabulario completo de 262.144 tokens |
| google/gemma-4-E2B | 2,91 B | no disponible | multilingüe | Apache 2.0 + restricciones Gemma | safetensors | Checkpoint original de Google, incluye encoders de audio y visión |

No se dispone de información sobre otros modelos comparables de la misma categoría (modelos base de ~3 B parámetros para autocompletado en dispositivo) en la documentación proporcionada.

## Limitaciones y advertencias

- El recorte de vocabulario degrada gravemente idiomas no contemplados: en polaco, la tasa de "misma sugerencia" cae al 13,6% y los caracteres ahorrados bajan de 1,75 a 0,32. No usar en idiomas distintos de español, portugués e inglés americano si se requiere calidad.
- Es un checkpoint base, no instruction-tuned: no seguirá instrucciones en formato chat; debe usarse con prompts de texto plano para continuación.
- No incluye encoders de visión ni audio, por lo que no puede procesar imágenes ni sonido.
- Riesgo de alucinación inherente a un modelo de lenguaje de 2,9 B parámetros; no apto para tareas que requieran verificación factual estricta.
- Sesgos conocidos: no documentados en la información proporcionada, pero heredados del corpus de entrenamiento de Gemma 4 (FineWeb y FineWeb-2 para el recorte, y el dataset original de Google para el modelo base).
- Restricciones de licencia: aunque el tag es Apache 2.0, Google aplica las Gemma Terms of Use, la Prohibited Use Policy y la Intended Use Statement, que no quedan anuladas por la licencia Apache y siguen aplicando a estos pesos independientemente de quién los redistribuya.
- El modelo no es una release oficial de Google; "Gemma" es marca de Google LLC y este repositorio no está afiliado ni patrocinado por Google.
- Longitud de contexto no disponible: no se puede garantizar el comportamiento en secuencias largas sin verificación empírica.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado el 2026-12-12; no hay evidencia de uso en producción más allá del caso declarado de TypeSeer.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Animateus/gemma-4-E2B-es-pt-en-GGUF
- Versión completa GGUF del mismo autor: https://huggingface.co/Animateus/gemma-4-E2B-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E2B
- llama.cpp: https://github.com/ggml-org/llama.cpp
- TypeSeer: https://typeseer.com
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Gemma Prohibited Use Policy: https://ai.google.dev/gemma/prohibited_use_policy
- Gemma Intended Use Statement: https://ai.google.dev/gemma/intended_use_statement
