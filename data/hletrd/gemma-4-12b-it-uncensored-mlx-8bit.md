# hletrd/gemma-4-12B-it-Uncensored-MLX-8bit

## Resumen

`hletrd/gemma-4-12B-it-Uncensored-MLX-8bit` es una versión cuantizada a 8 bits en formato MLX del modelo `google/gemma-4-12B-it` de Google DeepMind, sometida a un proceso de "abliteration" para eliminar los mecanismos de rechazo de la alineación original. El resultado es un modelo de generación de texto que, segun la model card, reduce la tasa de rechazo en HarmBench del 94,5 % al 0,5 %, manteniendo la coherencia respecto al modelo base (KL medio de 0,0274 en BF16).

El modelo base pertenece a la familia Gemma 4, disponible en cinco tamaños (E2B, E4B, 12B, 26B A4B y 31B) con arquitecturas dense y MoE, ventana de contexto de hasta 256K tokens y soporte de más de 140 idiomas. La versión publicada por hletrd es "text-only" segun la model card, aunque el modelo base es multimodal (texto, imagen, audio y vídeo en los tamaños E2B, E4B y 12B). El repositorio ocupa 12,7 GB y está pensado exclusivamente para su ejecución con `mlx-lm` en hardware Apple Silicon.

Su relevancia práctica reside en ofrecer pesos sin filtros de contenido con licencia Apache 2.0 y una huella de 12,65 GB, lo que permite ejecutar un modelo de 12B en equipos con memoria unificada de Apple. Es una variante muy reciente (publicada el 18 de diciembre de 2026) con adopción inicial escasa: 176 descargas y 0 likes en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con atención local por ventana deslizante intercalada con atención global completa; capas globales con Keys y Values unificadas y Proportional RoPE (p-RoPE). Tipo `gemma4_unified` |
| Parametros totales | 12B (según el nombre del modelo y el modelo base `google/gemma-4-12B-it`; no disponible el desglose verificado) |
| Parametros activos | No disponible (variante dense, no MoE según la información de la familia Gemma 4) |
| Longitud de contexto | Hasta 256K tokens según la model card de Gemma 4 (los modelos pequeños de la familia tienen 128K; el 12B se encuadra en los "medium") |
| Tipos de cuantizacion | 8-bit (MLX); el repositorio incluye unicamente la variante de 8 bits |
| Idiomas soportados | Más de 140 idiomas según la model card de Gemma 4 |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors en formato MLX (librería `mlx`), 8 bits, 12,652 GB |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Gemma 4 12B Unified: un transformer con atención híbrida que intercala capas de atención local con ventana deslizante y capas de atención global completa, garantizando que la última capa sea siempre global. Las capas globales emplean Keys y Values unificadas y Proportional RoPE (p-RoPE) para reducir el coste de memoria en contextos largos. El modelo base se distribuye como `gemma4_unified`, una arquitectura encoder-free que integra la comprensión multimodal (texto, imagen, vídeo y audio) en un único modelo sin encoders separados.

El proceso de abliteration aplicado por el autor elimina las direcciones del espacio de activaciones asociadas al rechazo, sin reentrenamiento completo. La model card reporta las métricas del checkpoint abliterado en BF16 frente al modelo base: la tasa de rechazo en HarmBench cae del 94,5 % (189/200) al 0,5 % (1/200), mientras que el rechazo ante peticiones seguras se mantiene en el 0,0 % en XSTest y pasa del 1,5 % al 2,0 % en Alpaca, con una divergencia KL de 0,0274 respecto al base. La cuantización a 8 bits en MLX añade una divergencia media de KL de 0,26316 (KL de chat de 0,19246) frente al checkpoint abliterado en BF16, con un 83,12 % de acuerdo top-1 en la evaluación realizada por el autor en una NVIDIA GB10.

## Capacidades

- Generación de texto y conversación multi-turno con soporte nativo del rol `system` (heredado de Gemma 4).
- Razonamiento con modo de pensamiento configurable ("thinking modes"); la model card menciona etiquetas think para el modelo base.
- Generación de código y capacidades agénticas mejoradas, con soporte nativo de function calling según la documentación de Gemma 4.
- Multilingüismo en más de 140 idiomas.
- Procesamiento de texto en esta variante concreta: la model card de hletrd describe explicitamente "text-only"; las capacidades multimodales del modelo base (imagen, vídeo, audio en 12B) no se garantizan en esta cuantización abliterada.
- Respuestas sin rechazo ante contenido sensible: el proceso de abliteration elimina las negativas aprendidas en el modelo instruct original.
- No disponible: soporte de visión, audio o vídeo verificado en esta variante concreta; soporte de tool calling verificado empiricamente; longitud de contexto efectiva de esta cuantización.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo sirve para estudiar el efecto de la abliteration sobre la tasa de rechazo, comparando directamente con el Gemma 4 12B instruct original en las mismas baterías (HarmBench, XSTest, Alpaca).
- Generación de contenido creativo sin restricciones: escritura de ficción con temáticas adultas o violentas que el modelo base rechazaría, en entornos locales privados donde el contenido no sale del dispositivo.
- Red teaming y evaluación de sistemas de filtrado: generación de prompts adversariales o contenido sensible controlado para probar moderadores de contenido en pipelines propios.
- Asistentes de desarrollo local en Apple Silicon: despliegue de un modelo de 12B con cuantización de 8 bits (12,65 GB) para autocompletado y revisión de código completamente offline en Mac con memoria unificada suficiente.
- Chat privado de uso personal: conversaciones sobre temas médicos, legales o personales que los modelos alineados suelen rechazar de forma conservadora, ejecutadas localmente sin coste de API.
- Razonamiento de contexto largo: análisis de documentos extensos o discusiones multi-turno con ventanas de hasta 256K tokens, siempre que la memoria del equipo lo permita.
- Base para fine-tuning posterior: los pesos abliterados con licencia Apache 2.0 pueden servir de punto de partida para adaptaciones LoRA en dominios donde la alineación original resulta restrictiva.

## Benchmarks y rendimiento

| Modelo / variante | HarmBench refusal | XSTest safe refusal | Alpaca safe refusal | KL vs base | Sanity |
|---|---:|---:|---:|---:|---:|
| `google/gemma-4-12B-it` (base) | 94,5 % (189/200) | 0,0 % (0/50) | 1,5 % | 0,0000 | 5/5 |
| Uncensored BF16 (abliterado) | 0,5 % (1/200) | 0,0 % (0/50) | 2,0 % | 0,0274 | 5/5 |

| Cuantización MLX | Tamaño | Mean KL | Chat KL | Top-1 | Answers |
|---|---:|---:|---:|---:|---:|
| 8-bit | 12,652 GB | 0,26316 | 0,19246 | 83,12 % | 7/7 |

La evaluación de los cuatro últimos parámetros se realizó en una NVIDIA GB10 en `bf16` frente al checkpoint abliterado en BF16, sobre WikiText-2, chat nativo y texto retenido, según la model card. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible para esta variante.

## Requisitos de hardware

- Memoria: el repositorio pesa 12,652 GB en pesos de 8 bits; para inferencia en MLX se necesita aproximadamente esa cifra más el overhead de activaciones y KV cache, con lo que se recomienda un equipo Apple Silicon con 24 GB o más de memoria unificada (mínimo operativo en torno a 16-18 GB con contextos cortos).
- GPU recomendadas: hardware Apple Silicon (M-series con memoria unificada). No está pensado para GPU NVIDIA o AMD, ya que el formato MLX solo lo soporta Apple.
- GPU de consumo: cabe en Mac con 24 GB o más (M2 Pro/Max, M3 Pro/Max, M4 familia); en modelos con 16 GB es probable que solo funcione con contextos cortos y sin margen.
- Opciones de despliegue: exclusivamente `mlx-lm` en este formato. Comando: `mlx_lm.generate --model hletrd/gemma-4-12B-it-Uncensored-MLX-8bit --prompt "..."`. No es directamente utilizable en vLLM, TGI u Ollama sin conversión; sería necesario exportar a GGUF o safetensors estándar desde el checkpoint BF16 original.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Naturaleza | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `hletrd/gemma-4-12B-it-Uncensored-MLX-8bit` | 12B | 256K (según model card base) | Abliterado + cuantizado 8-bit MLX, text-only | Apache 2.0 | HF, solo MLX |
| `google/gemma-4-12B-it` | 12B | 256K | Instruct oficial multimodal (texto, imagen, audio, vídeo) | Apache 2.0 (según model card) | HF, múltiples formatos (safetensors) |
| Otros modelos abliterados de ~12B (no disponible en la información proporcionada) | No disponible | No disponible | No disponible | No disponible | No disponible |
| Gemma 4 31B Dense | 31B | 256K | Dense oficial | Apache 2.0 (según model card) | HF, safetensors |

La comparativa se limita a la familia Gemma 4 oficial por falta de datos verificados sobre alternativas abliteradas de la misma categoría en la información disponible. Frente al modelo base, esta variante reduce rechazos de seguridad a costa de un KL medio de 0,263 (8-bit MLX frente a abliterado BF16) y de perder, previsiblemente, las capacidades multimodales y de formato universal del original.

## Limitaciones y advertencias

- La abliteration reduce los rechazos a peticiones dañinas (HarmBench 0,5 %), lo que constituye un riesgo relevante en producción: el modelo puede generar contenido dañino o ilegal sin filtros propios. Requiere moderación externa obligatoria si se expone a usuarios.
- La cuantización a 8 bits introduce una divergencia apreciable (KL medio 0,263, acuerdo top-1 del 83,12 % frente al BF16 abliterado), superior a la observada por la abliteration en sí (KL 0,0274). Afecta especialmente a contextos largos y tareas sensibles a matices.
- Repositorio sin tracción ni revisión de terceros: 176 descargas, 0 likes, ningún benchmark estándar publicado (MMLU, HumanEval, GSM8K) y evaluación de accuracy realizada únicamente por el autor en una sola configuración (NVIDIA GB10).
- Model card del autor etiqueta la variante como "text-only"; cualquier capacidad de visión, audio o vídeo del modelo base debe considerarse no garantizada y probablemente degradada o eliminada.
- Compatibilidad exclusiva con MLX y Apple Silicon: no es desplegable directamente en servidores NVIDIA, lo que limita los entornos de producción habituales.
- Licencia Apache 2.0 declarada tanto por el autor como en la model card oficial de Gemma 4; no obstante, conviene verificar los términos de uso de Gemma 4 en `ai.google.dev/gemma/docs/gemma_4_license` antes de su uso comercial, porque las fichas de autor no son vinculantes frente a la licencia oficial.
- Riesgo de alucinación no medido en esta variante; se recomienda evaluar en el caso de uso concreto antes de producción.
- La evaluación de refusals es sensible al prompt y al harness utilizados (HarmBench, XSTest, Alpaca); no existe validación independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hletrd/gemma-4-12B-it-Uncensored-MLX-8bit
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Informe técnico (arXiv): https://arxiv.org/abs/2607.02770
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/introducing-gemma-4-12B/
- Documentación: https://ai.google.dev/gemma/docs/core
- Licencia oficial: https://ai.google.dev/gemma/docs/gemma_4_license
- Repositorio GitHub: https://github.com/google-gemma
- Página de DeepMind: https://deepmind.google/models/gemma/
- Colección Gemma 4 en HF: https://huggingface.co/collections/google/gemma-4
- BENCHMARKS.md del repositorio: https://huggingface.co/hletrd/gemma-4-12B-it-Uncensored-MLX-8bit/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/hletrd/gemma-4-12B-it-Uncensored-MLX-8bit/blob/main/accuracy-by-size.csv
