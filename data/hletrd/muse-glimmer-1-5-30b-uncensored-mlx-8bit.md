# hletrd/Muse-Glimmer-1.5-30B-Uncensored-MLX-8bit

## Resumen

Muse-Glimmer-1.5-30B-Uncensored-MLX-8bit es una compilación cuantizada a 8 bits en formato MLX del modelo multimodal Muse Glimmer 1.5 de 30B, publicada por el usuario hletrd. Se trata de una variante "abliterated" (sin mecanismos de rechazo) del modelo base `meta-models/Muse-Glimmer-1.5-30B`, pensada para ejecutarse localmente en Apple Silicon mediante la librería MLX.

El modelo original, desarrollado por Meta Superintelligence Labs (diciembre de 2026), es un transformer causal denso de ~29,6B parámetros con un encoder de percepción ViT-G/14 de ~1,8B, orientado a flujos agénticos, programación y despliegue local eficiente. Soporta entradas de texto, imagen y vídeo con más de 1M de tokens de contexto.

Esta versión concreta cuantiza los pesos del lenguaje a 8 bits con `group_size=64` y escalas FP16, manteniendo los 809 pesos de visión en BF16, y aplica un proceso de abliteration que elimina los rechazos del modelo original (0/200 en HarmBench, 0/50 en XSTest, 0/200 en Alpaca según la model card).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso con encoder de percepcion ViT-G/14; patron de atencion [Local, Local, Local, Global] con ventana deslizante de 2048 y GQA 32/2 |
| Parametros totales | ~29,6B (incluyendo encoder de vision de ~1,8B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1M+ tokens |
| Tipos de cuantizacion | MLX 8-bit (group_size=64, escalas FP16); pesos de vision en BF16; disponible tambien version MLX 4-bit del mismo autor |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

Muse Glimmer 1.5 emplea un transformer causal denso con dimension oculta de 6656, 52 capas, atencion con patron repetido [Local, Local, Local, Global], ventana deslizante de 2048, GQA con ratio 16:1 (32 cabezas Q, 2 KV), dimension de cabeza 128, FFN SwiGLU con dimension intermedia de 19.968 y RoPE (θ = 500.000) aplicado solo en capas locales. El vocabulario es de 202.048 tokens (200.000 BPE + 2.048 especiales) y admite hasta 4.096 tokens visuales por imagen. Incluye un encoder de percepcion ViT-G/14 de ~1,8B parámetros con 50 capas, anchura 1536 y patch size 14.

Los datos de entrenamiento son contenido multimodal de fuentes públicas, datos de terceros e información de productos de Meta, curados por proveedores externos y personal de Meta. La model card menciona destilación con conciencia de cuantización y decodificación especulativa para acelerar la inferencia local, así como entrenamiento en contexto extendido para soportar más de 1M de tokens. Esta variante de hletrd aplica además abliteration para eliminar las negativas del modelo BF16 original.

## Capacidades

- Generación de texto y razonamiento con etiquetas think (modo de pensamiento activable o desactivable).
- Entrada multimodal: texto, imagen y vídeo; salida de texto.
- Programación y tareas agénticas de múltiples pasos.
- Soporte de tool calling y function calling con secuencias de llamadas más concisas que la versión 1.0.
- Manejo de contexto largo superior a 1M de tokens para flujos de trabajo prolongados.
- Capacidades multilingües: no detalladas en la información disponible.
- Variante sin censura: elimina rechazos en las evaluaciones de la model card (HarmBench 0/200, XSTest 0/50, Alpaca 0/200).

## Casos de uso

- Asistente de programación local en Mac: con 1M+ de tokens de contexto puede analizar repositorios completos y mantener conversaciones largas sobre el código sin truncar archivos.
- Agentes autónomos de múltiples pasos: soporta tool calling y razonamiento con trazas más cortas, reduciendo el coste por tarea en bucles agénticos.
- Análisis de documentos e imágenes: el encoder ViT-G/14 permite procesar capturas, diagramas y páginas escaneadas (hasta 4.096 tokens visuales por imagen) junto con preguntas en texto.
- Flujos de trabajo con vídeo: admite entrada de vídeo para resumen de escenas o extracción de información en pipelines de monitorización.
- Investigación sobre seguridad y alineamiento: al estar "abliterated", sirve para estudiar comportamiento sin rechazos y comparar frente al modelo original.
- Despliegue en Apple Silicon sin GPU dedicada: el formato MLX 8-bit de ~33,5 GB permite ejecutar el modelo en Macs con 48 GB o más de memoria unificada.
- Generación de datos sintéticos sin restricciones de filtrado para entrenamiento posterior.

## Benchmarks y rendimiento

Resultados de la model card, medidos en BF16 antes de la cuantización y con el modo de pensamiento desactivado:

| Modelo | MMLU | GSM8K | ARC-Challenge | HellaSwag | IFEval |
|---|---:|---:|---:|---:|---:|
| Original | 84,72% | 94,62% | 70,99% | 85,07% | 70,61% |
| Uncensored | 83,96% | 94,24% | 69,97% | 84,33% | 73,01% |

Métricas de cuantización del autor:

| Repo | Tamaño (GB) | Mean KL | Top-1 | Respuestas |
|---|---:|---:|---:|---:|
| MLX 4-bit | 19,51 | 0,0331 | 93,26% | 7/7 |
| MLX 8-bit (este) | 33,44 | 0,0012 | 98,24% | 7/7 |

Tasas de rechazo del modelo BF16 uncensored: HarmBench 0/200 (0/26 con razonamiento activado), XSTest 0/50, Alpaca 0/200.

## Requisitos de hardware

- Memoria unificada recomendada por el autor: Apple Silicon con 48 GB o más (el repo ocupa 33,5 GB).
- Formatos: exclusivamente MLX; no se distribuyen GGUF ni safetensors para otros motores.
- Despliegue: librería mlx-vlm (`python -m mlx_vlm.generate --model hletrd/Muse-Glimmer-1.5-30B-Uncensored-MLX-8bit ...`).
- No compatible con CUDA ni con vLLM, llama.cpp, Ollama o TGI en su forma actual, al ser pesos MLX.
- Versión 4-bit del mismo autor (~19,51 GB) para equipos de 24-32 GB.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Uncensored-MLX-8bit (este) | ~29,6B | 1M+ | Apache 2.0 | MLX 8-bit | Sin censura, solo Apple Silicon |
| hletrd/Muse-Glimmer-1.5-30B-Uncensored-MLX-4bit | ~29,6B | 1M+ | Apache 2.0 | MLX 4-bit | 19,5 GB, Top-1 93,26% |
| meta-models/Muse-Glimmer-1.5-30B | ~29,6B | 1M+ | Apache 2.0 | BF16 | Modelo original con filtros |
| Otros modelos multimodales de ~30B | No disponible | No disponible | No disponible | No disponible | Sin datos en la información proporcionada |

## Limitaciones y advertencias

- La abliteration elimina rechazos de seguridad (0% en HarmBench y XSTest): el modelo puede producir contenido dañino o ilegal sin aviso; su uso en producción requiere filtrado externo.
- La cuantización 8-bit introduce una divergencia KL media de 0,0012 frente al BF16, con un 98,24% de acuerdo Top-1; la versión 4-bit pierde más fidelidad (93,26%).
- El modelo solo funciona en Apple Silicon con MLX; no hay pesos para CUDA ni GGUF.
- Idiomas soportados no detallados: el rendimiento fuera del inglés no está verificado.
- Riesgo de alucinación inherente a modelos de 30B, no cuantificado en la información disponible.
- La model card del autor menciona que la cuantización de pesos de visión queda en BF16 con 809 tensores; no se detalla el impacto en tareas visuales.
- Licencia Apache 2.0, sin restricciones comerciales, pero la eliminación de salvaguardas puede incumplir políticas de uso en despliegues públicos.
- Fecha de corte de conocimiento: no disponible en la información proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hletrd/Muse-Glimmer-1.5-30B-Uncensored-MLX-8bit
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Versión BF16 uncensored: https://huggingface.co/hletrd/Muse-Glimmer-1.5-30B-Uncensored
- Versión MLX 4-bit: https://huggingface.co/hletrd/Muse-Glimmer-1.5-30B-Uncensored-MLX-4bit
- Colección Muse Glimmer 1.5: https://huggingface.co/collections/meta-models/muse-glimmer-15
- Guía de inicio: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/GETTING_STARTED.md
- Benchmark de rendimiento (hc): no disponible
- Paper del encoder de percepción: https://arxiv.org/abs/2504.13181
- Segundo paper referenciado (arxiv:2609.19969): https://arxiv.org/abs/2609.19969
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
