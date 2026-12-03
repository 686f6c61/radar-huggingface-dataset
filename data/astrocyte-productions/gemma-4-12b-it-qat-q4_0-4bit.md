# astrocyte-productions/gemma-4-12B-it-qat-q4_0-4bit

## Resumen

Gemma 4 12B IT QAT Q4_0 4-bit es una conversión no oficial al formato MLX del checkpoint cuantizado de Google `google/gemma-4-12B-it-qat-q4_0-unquantized`. Lo publica el usuario `astrocyte-productions` y está pensado para ejecutar el modelo en Apple Silicon mediante la librería `mlx-vlm`. El modelo base es un Gemma 4 de 12B parámetros, instruction-tuned y entrenado con quantization-aware training (QAT) por Google, con arquitectura `gemma4_unified` que acepta entradas de texto, imagen y audio.

La relevancia de esta ficha está en el proceso de conversión: el autor reproduce exactamente la rejilla q4_0 de Google (bloques de 32 valores, una escala `d` por bloque, valores `k x d` con `k` entre -8 y 7) dentro del formato afín de 4 bits estándar de MLX con group size 32, sin necesidad de kernels especiales. El resultado son 7,49 GB de pesos (5,01 bits por peso de media, incluyendo escalas y sesgos) que se cargan como cualquier otro modelo MLX de 4 bits.

El checkpoint tiene 11.959.730.224 parámetros totales según safetensors, licencia Apache 2.0 y pipeline `image-text-to-text`. Es una conversión de terceros, no un lanzamiento oficial de Google, y en el momento de la publicación acumulaba 41 descargas y ningún "like", lo que indica un uso muy incipiente.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Gemma4UnifiedForConditionalGeneration (`gemma4_unified`), transformer multimodal con embedders de visión y audio |
| Parámetros totales | 11.959.730.224 |
| Parámetros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible (la model card indica que las contextos largos no se probaron) |
| Tipos de cuantización | 4-bit afín (MLX), group size 32 en módulos del language model; group size 64 en proyecciones multimodales; bfloat16 en 344 tensores no cuantizados |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (con `license_link` a la licencia de Gemma 4 de Google) |
| Formato de pesos | safetensors (MLX), 7,49 GB de pesos, 5,01 bits por peso de media |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura `gemma4_unified` de Google, un transformer multimodal que procesa texto, imagen y audio. El checkpoint base fue entrenado por Google con quantization-aware training para la rejilla q4_0: bloques de 32 valores con una única escala `d` por bloque y valores cuantizados `k x d` con `k` entero entre -8 y 7. Esta build almacena esa rejilla tal cual en el formato afín de 4 bits de MLX con group size 32 (escala = `d`, sesgo = `-8d`, `q = k + 8`), de modo que no requiere ningún kernel especial.

La conversión se realizó el 2026-11-28 con mlx 0.32.5, mlx-vlm 0.8.1, transformers 5.22.1, numpy 2.5.4, safetensors 0.8.0 y Python 3.12.13. Se cuantizaron 329 módulos del language model (atención, MLP y tabla de embeddings) a 4 bits con group size 32, más tres proyecciones multimodales (`embed_audio.embedding_projection`, `embed_vision.embedding_projection` y `vision_embedder.patch_dense`) a 4 bits con group size 64. Quedaron en bfloat16 344 tensores: pesos de normalización (289), escalares de capa (48) y las layer norms y el positional embedding del vision embedder (7).

El empaquetado de la rejilla fue completo: 329 de 329 módulos empaquetados sin fallbacks y 372.080.640 de 372.080.640 bloques de 32 sobre la rejilla. Tras el empaquetado, todos los bloques reproducen los valores bf16 de Google a precisión bf16; en 175.205 bloques la primera escala no reproducía todos los valores y se corrigió mediante búsqueda sobre escalas bf16 vecinas. Los ficheros `tokenizer.json`, `chat_template.jinja` y `generation_config.json` son idénticos byte a byte a los del checkpoint fuente; `tokenizer_config.json`, `processor_config.json` y `config.json` fueron re-guardados por mlx-vlm y transformers. No se dispone de información sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO en el checkpoint original.

## Capacidades

- Generación de texto conversacional con instruction tuning, orientada a diálogo multi-turno.
- Procesamiento de imagen como entrada (pipeline `image-text-to-text`), con vision embedder incluido y cuantizado.
- Procesamiento de audio como entrada: el embedder de audio está incluido en el checkpoint, aunque la model card indica que la entrada de audio no se probó.
- Entrada de vídeo: soportada por la arquitectura según la model card, no testeada.
- Capacidades multimodales unificadas en un solo modelo (`gemma4_unified`), con proyecciones de audio y visión cuantizadas a 4 bits.
- Compatibilidad con el ecosistema MLX y `mlx-vlm` para Apple Silicon.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo thinking: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Inferencia local en Mac con Apple Silicon: el formato MLX de 4 bits y los 7,49 GB de pesos permiten cargar el modelo en equipos con memoria unificada suficiente, sin GPUs dedicadas ni kernels personalizados, usando `mlx-vlm`.
- Asistentes conversacionales multimodal: al aceptar texto e imagen, el modelo puede responder preguntas sobre capturas, documentos escaneados o fotografías dentro de un flujo de chat, aprovechando el vision embedder incluido.
- Prototipado de aplicaciones image-text-to-text: el pipeline declarado (`image-text-to-text`) y la integración con `mlx-vlm` facilitan montar demos de descripción de imágenes o extracción de información visual sin infraestructura de servidor.
- Evaluación de cuantización QAT: este checkpoint permite comparar directamente el comportamiento de la rejilla q4_0 de Google empaquetada en MLX frente a otras recetas (por ejemplo, la build hermana con MLP a 8 bits y group size 64), útil para investigación sobre cuantización.
- Procesamiento de audio en local (experimental): el embedder de audio está presente y cuantizado, por lo que sirve para experimentar con entrada de audio en Apple Silicon, asumiendo que el autor no validó esa ruta.
- Desarrollo y pruebas offline en portátiles: al no requerir conexión ni GPUs de datacenter, encaja en entornos de desarrollo con requisitos de privacidad donde los datos no deben salir del equipo.
- Fine-tuning o adaptación posterior sobre MLX: al estar en safetensors y seguir el formato estándar de MLX 4 bits, puede servir de base para experimentos de adaptación en hardware Apple.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada: 7,49 GB solo de pesos; con overhead de ejecución en MLX conviene reservar del orden de 9-12 GB de memoria unificada, aunque la cifra exacta no está publicada.
- GPU recomendadas: hardware Apple Silicon con memoria unificada; no se especifican modelos concretos en la información disponible. Para GPUs NVIDIA (A100, H100, RTX 4090) este formato MLX no es el adecuado.
- Cabe en consumer GPU: no aplica directamente, ya que el formato es MLX para Apple Silicon; en Mac con memoria unificada de 16 GB o superior es plausible, pero no está confirmado por el autor.
- Opciones de despliegue: `mlx-vlm` (librería declarada) y el ecosistema MLX; vLLM, llama.cpp, Ollama y TGI no están indicados para este formato en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| astrocyte-productions/gemma-4-12B-it-qat-q4_0-4bit | 11,96B | no disponible | 4-bit MLX, group size 32 (rejilla q4_0 de Google) | Apache 2.0 | Hugging Face, 41 descargas |
| astrocyte-productions/gemma-4-12B-it-qat-4bit | 11,96B (mismo base) | no disponible | 4-bit MLX con MLP a 8 bits, group size 64 | Apache 2.0 | Hugging Face |
| google/gemma-4-12B-it-qat-q4_0-unquantized | 11,96B (mismo base) | no disponible | Sin cuantizar (checkpoint QAT de origen) | Apache 2.0 | Hugging Face, no gated |

No se dispone de datos de rendimiento comparado entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Es una conversión de terceros, no una release oficial de Google; el autor lo indica explícitamente.
- Solo se probaron entradas de texto e imagen; audio, vídeo y contextos largos no fueron validados.
- La longitud de contexto no está documentada en la información disponible, lo que impide planificar despliegues con ventanas largas.
- No hay información sobre idiomas soportados ni sobre sesgos conocidos.
- Riesgo de alucinación: inherente a los modelos de lenguaje; no se han publicado evaluaciones específicas para este checkpoint.
- La licencia declarada es Apache 2.0, pero el `license_link` apunta a la licencia de Gemma 4 de Google; conviene revisar los términos de uso comercial de Gemma antes de producción.
- El formato MLX limita el despliegue a hardware Apple Silicon y a `mlx-vlm`; no es portable a stacks CUDA sin reconversión.
- El proceso de conversión requirió scripts propios (`convert_gemma4_qat.py` y `q4grid_pack.py`) porque `mlx_vlm.convert` por sí solo no escribe la rejilla de Google; la reproducibilidad depende de esas herramientas.
- El modelo tiene muy poca tracción (41 descargas, 0 likes), por lo que no hay validación comunitaria amplia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/astrocyte-productions/gemma-4-12B-it-qat-q4_0-4bit
- Modelo base: https://huggingface.co/google/gemma-4-12B-it-qat-q4_0-unquantized
- Build hermana (MLP a 8 bits, group size 64): https://huggingface.co/astrocyte-productions/gemma-4-12B-it-qat-4bit
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
