# mobiusNT/Qwen3.8-27B-Ultra-Uncensored-Heretic-Japanese-to-English-Translator-MLX-4bit

## Resumen

Qwen3.8-27B-Ultra-Uncensored-Heretic-Japanese-to-English-Translator-MLX-4bit es una conversión cuantizada a 4 bits en formato MLX del ajuste fino `llmfan46/Qwen3.8-27B-Ultra-Uncensored-Heretic-Japanese-to-English-Translator`, que a su vez deriva del modelo base `Qwen/Qwen3.8-27B`. El autor de la conversión es mobiusNT y el objetivo declarado es ofrecer una versión ejecutable en Apple Silicon (librería MLX) de un traductor japonés-inglés derivado de la familia Qwen3.8.

La cuantización se ha realizado con `mlx-vlm` en 4 bits con tamaño de grupo 32 (gs32), preservando el codificador de visión en BF16, lo que indica que el modelo mantiene capacidad image-text-to-text. El repositorio ocupa 17,8 GB y la licencia declarada es Apache 2.0, heredada del modelo upstream.

Su relevancia práctica es limitada pero específica: cubre el nicho de traducción japonés-inglés sin filtros de contenido ejecutable localmente en hardware Apple, un caso de uso que no suele estar cubierto por las distribuciones oficiales de Qwen.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (etiqueta `qwen3_5` / `qwen3.8`; se asume transformer, no confirmado en la información) |
| Parámetros totales | no disponible (el nombre indica 27B, dato no verificado) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 4 bits con group size 32 (gs32); codificador de visión en BF16 |
| Idiomas soportados | no disponible (orientado a japonés-inglés según el nombre y los tags) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base. Las etiquetas del repositorio apuntan a la familia Qwen3.8 (con referencia adicional a `qwen3_5`), y el pipeline declarado es `image-text-to-text`, lo que implica un componente de visión. La model card indica que la conversión se hizo con `mlx-vlm` y que el codificador de visión se conservó en BF16 mientras el resto se cuantizó a 4 bits con group size 32.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo etapas de RLHF o DPO. El nombre del modelo base incluye los términos "Ultra-Uncensored" y "Heretic", lo que sugiere un ajuste fino orientado a eliminar rechazos de contenido, pero no hay documentación técnica que describa el procedimiento. Tampoco se documentan innovaciones como decodificación especulativa o atención lineal.

## Capacidades

- Traducción japonés-inglés, según el nombre y los tags del repositorio.
- Procesamiento image-text-to-text (el pipeline declarado es `image-text-to-text` y el codificador de visión se preserva en BF16).
- Generación de texto conversacional (tag `conversational`).
- Comportamiento "uncensored": el ajuste fino del modelo base está orientado a reducir rechazos, aunque no se documenta el alcance exacto.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües más allá del par japonés-inglés: no disponible.
- Modo thinking, audio u otras capacidades especiales: no disponible.

## Casos de uso

- Traducción local de documentos japonés-inglés en Mac con Apple Silicon: el formato MLX y la cuantización a 4 bits permiten ejecutar el modelo con `mlx-vlm` sin GPU dedicada, usando el comando de la model card con temperatura 0.3.
- Traducción de contenido con lenguaje sensible o explícito: el ajuste "uncensored" del modelo base lo hace adecuado para textos que los modelos alineados estándar rechazan, como literatura adulta o material de investigación.
- Traducción de imágenes con texto en japonés (manga, capturas, carteles): el pipeline image-text-to-text y el codificador de visión en BF16 permiten pasar imágenes directamente al modelo.
- Prototipado de pipelines de traducción en investigación: al ser una conversión MLX de un ajuste fino comunitario, sirve para experimentar con traducción JP-EN en entornos locales antes de escalar a infraestructura mayor.
- Evaluación de cuantización 4-bit gs32: el repositorio permite medir la pérdida de calidad de la cuantización frente al modelo base sin cuantizar en tareas de traducción.
- Integración en aplicaciones de escritorio para macOS: la librería MLX está optimizada para el framework de Apple, lo que facilita incrustar el modelo en apps nativas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El repositorio ocupa 17,8 GB, lo que da una cota inferior del espacio en disco necesario; la VRAM/RAM unificada requerida para inferencia no está documentada.
- Al estar en formato MLX, está pensado para Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra). No hay soporte documentado para GPU NVIDIA en esta distribución.
- No cabe en GPUs consumer NVIDIA en este formato; para ese hardware habría que buscar una conversión GGUF o safetensors estándar del modelo base.
- Despliegue: `mlx-vlm` (comando `python -m mlx_vlm.generate` documentado en la model card). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Formato |
|---|---|---|---|---|---|
| Este modelo (mobiusNT, MLX 4-bit) | no disponible (nombre: 27B) | no disponible | Traducción JP-EN sin filtros, image-text-to-text | Apache 2.0 | MLX safetensors 4-bit |
| llmfan46/Qwen3.8-27B-Ultra-Uncensored-Heretic-Japanese-to-English-Translator | no disponible (nombre: 27B) | no disponible | Modelo base del anterior, sin cuantizar | Apache 2.0 | no disponible |
| Qwen/Qwen3.8-27B | no disponible (nombre: 27B) | no disponible | Modelo generalista upstream | Apache 2.0 | no disponible |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- El ajuste "uncensored" implica que el modelo puede generar contenido que otros modelos rechazan; en producción hay que añadir filtros propios si el caso de uso lo requiere.
- Riesgo de alucinación en traducción: no hay evaluación publicada de fidelidad traductora, por lo que no se puede garantizar la precisión en textos técnicos o legales.
- La cuantización a 4 bits gs32 puede degradar la calidad respecto al modelo sin cuantizar; no hay datos que cuantifiquen esa pérdida.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el mismo día (22 de diciembre de 2026): es una conversión reciente y sin validación comunitaria.
- El alcance del recuento de parámetros no está verificado; el "27B" del nombre no debe tomarse como dato confirmado.
- Solo es ejecutable en Apple Silicon vía MLX; no hay conversiones GGUF ni safetensors estándar en este repositorio.
- El nombre del repositorio en la URL (`...MLX-4bit`) no coincide exactamente con el título de la model card (`...MLX-4bit-gs32`), lo que puede generar confusión al referenciarlo.
- La licencia Apache 2.0 se hereda del upstream, pero el ajuste fino comunitario no documenta posibles restricciones adicionales.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mobiusNT/Qwen3.8-27B-Ultra-Uncensored-Heretic-Japanese-to-English-Translator-MLX-4bit
- Modelo base (ajuste fino): https://huggingface.co/llmfan46/Qwen3.8-27B-Ultra-Uncensored-Heretic-Japanese-to-English-Translator
- Modelo upstream: https://huggingface.co/Qwen/Qwen3.8-27B
- Librería de inferencia: `mlx-vlm` (instalable con `pip install -U mlx-vlm`; no se proporciona URL en la información disponible)
