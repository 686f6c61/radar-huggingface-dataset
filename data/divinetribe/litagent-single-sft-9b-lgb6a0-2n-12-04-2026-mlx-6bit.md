# divinetribe/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026-MLX-6bit

## Resumen

LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026-MLX-6bit es una conversión a MLX de 6 bits del modelo allenai/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026, publicada por el usuario divinetribe. Se trata de un modelo multimodal de tipo image-text-to-text basado en la arquitectura Qwen3_5ForConditionalGeneration (familia qwen3_5) con 9.700 millones de parámetros, pensado para ejecutarse localmente en Mac con Apple Silicon mediante la librería mlx-vlm.

El modelo resuelve el problema de desplegar un VLM de ~9,7B en equipos Apple Silicon con memoria unificada limitada: la cuantización a 6 bits con grupo de 64 reduce el repositorio a 8,2 GB en dos shards (1260 tensores) manteniendo intacta la torre de visión, lo que permite inferencia texto e imagen en Macs de 16 GB o más. Su relevancia actual radica en que ofrece una alternativa local y cuantizada a los modelos visuales de mayor tamaño, con un pico de memoria medido de 9,1 GB y unos 75 tokens/s.

La ficha se basa exclusivamente en la información disponible en Hugging Face y en la model card; los datos no publicados se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (qwen3_5), multimodal vision-lenguaje |
| Parametros totales | 9,7B (según la model card; el recuento de parámetros no está verificado) |
| Parametros activos | no disponible (no se indica que sea un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX 6 bits, group size 64 (esta build); existe build GGUF aparte |
| Idiomas soportados | no disponible |
| Licencia | other (heredada del modelo base allenai) |
| Formato de pesos | safetensors (MLX), 1260 tensores en 2 shards, 8,2 GB |

## Arquitectura y entrenamiento

La arquitectura declarada es Qwen3_5ForConditionalGeneration, un modelo multimodal de la familia qwen3_5 que combina un backbone de lenguaje con una torre de visión; en esta conversión MLX la torre de visión se mantiene intacta. El modelo base es allenai/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026, del que no se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas como RLHF o DPO.

La innovación técnica de esta publicación concreta es la conversión a MLX realizada con mlx 0.32.5, mlx-vlm 0.8.4, mlx-lm 0.32.3.dev26+g3c5fda5c2, transformers 5.24.1 y huggingface_hub 1.33.0, aplicando cuantización de 6 bits con group size 64 para acercarse a la calidad de 8 bits con un tamaño un 25 % menor. No se describen innovaciones adicionales como decodificación especulativa o atención lineal en la información proporcionada.

## Capacidades

- Generación de texto y respuestas conversacionales (con `num_images=0` funciona en modo solo texto).
- Comprensión de imagen y texto (image-text-to-text): descripción de escenas, formas, colores y texto presente en la imagen.
- Razonamiento aritmético básico: en la prueba del autor respondió correctamente a "17 × 23" con "391".
- Soporte de chat mediante plantilla de conversación (`apply_chat_template` de mlx-vlm).
- Ejecución local en Apple Silicon con memoria unificada.
- Soporte de tool calling, agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.
- Modos especiales (thinking, audio, etc.): no disponible.

## Casos de uso

- Descripción automática de imágenes en local: el modelo recibe una imagen y un prompt y devuelve una descripción textual; adecuado para catalogar fotos o generar alt-text en un Mac sin enviar datos a la nube.
- Asistente de escritorio con entrada visual: integrándolo con mlx-vlm o LM Studio (motor MLX), se puede usar para responder preguntas sobre capturas de pantalla o documentos escaneados en un flujo conversacional.
- Extracción de texto de imágenes (OCR ligero): la prueba del autor muestra que lee texto presente en la imagen ("MLX 42"), por lo que sirve para digitalizar etiquetas o carteles sencillos.
- Prototipado de pipelines multimodales: al ejecutarse con mlx-vlm en Python, permite validar ideas de image-text-to-text antes de pasar a despliegues en GPU con la build GGUF.
- Educación y cálculo asistido: con razonamiento aritmético básico verificado, puede apoyar explicaciones de operaciones sencillas junto a material visual.
- Evaluación de modelos cuantizados: como build de 6 bits con torre de visión intacta, es útil para comparar calidad frente a 8 bits o al modelo base en tareas de visión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo incluye dos pruebas cualitativas del autor en un MacBook Pro M5 de 128 GB con decodificación greedy:

| Prueba | Prompt | Resultado | Estado |
|---|---|---|---|
| Texto (aritmética) | "What is 17 times 23? Reply with just the number." | 391 | pass |
| Visión (descripción) | Describir formas, colores y texto de una imagen de prueba | Descripción correcta de círculo rojo, cuadrado azul y texto | pass |

Rendimiento medido por el autor: 75,2 tokens/s en texto y 75,1 tokens/s con imagen; pico de memoria de 9,1 GB.

## Requisitos de hardware

- VRAM/memoria unificada: la model card recomienda un Mac Apple Silicon (M1 o posterior) con 16 GB o más de memoria unificada; el pico medido fue de 9,1 GB.
- GPU recomendadas: Apple Silicon (M1 o superior); el autor probó en un MacBook Pro M5 de 128 GB.
- GPU consumer: no está pensado para GPU NVIDIA/AMD en esta build; para Windows, Linux, Nvidia o AMD el autor remite a la build GGUF (divinetribe/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026-GGUF).
- Opciones de despliegue: mlx-vlm (Python) y LM Studio con motor MLX en Mac.
- Latencia y throughput: 75,2 tokens/s en texto y 75,1 tokens/s con imagen (greedy, M5, 128 GB), según el autor.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| divinetribe/LitAgent-Single-SFT-9B-...-MLX-6bit (este) | 9,7B | no disponible | MLX safetensors 6 bits | other | Hugging Face, 407 descargas, 15 likes |
| allenai/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026 (base) | 9,7B | no disponible | safetensors (original) | other | Hugging Face |
| divinetribe/LitAgent-Single-SFT-9B-...-GGUF | no disponible | no disponible | GGUF | other | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- La licencia es "other" y no se detallan sus términos en la información disponible; debe revisarse antes de cualquier uso comercial.
- El recuento de parámetros (9,7B) proviene de la model card y no está verificado.
- No se especifican la longitud de contexto ni los idiomas soportados, lo que limita la planificación de casos de uso multilingües o de contexto largo.
- Riesgo de alucinación inherente a modelos de lenguaje y visión; no hay evaluación cuantitativa publicada.
- Solo hay dos pruebas cualitativas del autor; no hay benchmarks formales que respalden el rendimiento.
- Esta build está restringida a Apple Silicon con mlx-vlm o LM Studio; en otras plataformas debe usarse la build GGUF.
- La cuantización a 6 bits puede degradar la precisión frente al modelo base sin cuantizar; no se aportan comparativas de calidad.

## Enlaces

- Hugging Face: https://huggingface.co/divinetribe/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026-MLX-6bit
- Modelo base: https://huggingface.co/allenai/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026
- Build GGUF: https://huggingface.co/divinetribe/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026-GGUF
- Perfil del autor: https://huggingface.co/divinetribe
- Repositorio GitHub del autor: https://github.com/nicedreamzapp/claude-code-local
- Librería mlx-vlm: https://github.com/Blaizzy/mlx-vlm
