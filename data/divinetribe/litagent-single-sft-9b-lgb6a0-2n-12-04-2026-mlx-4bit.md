# divinetribe/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026-MLX-4bit

## Resumen
LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026-MLX-4bit es una conversión a MLX en cuantización de 4 bits del modelo multimodal allenai/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026, publicada por el usuario divinetribe para su ejecución en máquinas Apple Silicon. El modelo base pertenece a la familia Qwen3_5 (arquitectura Qwen3_5ForConditionalGeneration) con 9,7 mil millones de parámetros y una torre de visión que se mantiene intacta en la conversión. La tarea declarada en el pipeline es image-text-to-text, con soporte para conversaciones multimodales y modo solo texto.

La relevancia de esta variante concreta radica en el formato: el repositorio ocupa 6,0 GB distribuidos en 2 shards y 1260 tensores, lo que permite ejecutar un modelo de ~10B con capacidades de visión en Macs con Apple Silicon y 16 GB o más de memoria unificada. Según el autor, en un MacBook Pro M5 con 128 GB y con decodificación greedy se midieron 102,5 tokens/s en texto y 101,6 tokens/s con imagen, con un pico de memoria de 6,9 GB.

El modelo está orientado a tareas de agente y conversación multimodal (el nombre incluye "Agent-Single-SFT", lo que sugiere un ajuste supervisado sobre una variante tipo agente del modelo base), aunque no hay información detallada sobre el conjunto de entrenamiento ni sobre el proceso de ajuste.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (qwen3_5), multimodal con torre de visión |
| Parametros totales | 9,7B (según la model card; el recuento de parámetros indicado en la metadata de Hugging Face no está verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits con tamaño de grupo 64 (formato MLX) |
| Idiomas soportados | no disponible |
| Licencia | other (heredada del modelo base allenai/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026) |
| Formato de pesos | safetensors en formato MLX, 1260 tensores, 6,0 GB en 2 shards |

## Arquitectura y entrenamiento
El modelo es una conversión directa (cuantizada) del checkpoint allenai/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026, que emplea la arquitectura Qwen3_5ForConditionalGeneration. Es un modelo multimodal de tipo imagen-texto-a-texto: combina una torre de visión, que la conversión mantiene intacta, con un modelo de lenguaje subyacente de 9,7B parámetros. La cuantización a 4 bits con grupo 64 se aplica al conjunto de pesos, reduciendo el tamaño del repositorio a 6,0 GB.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF o DPO, ni sobre posibles innovaciones técnicas del modelo base más allá de lo que indica su nombre ("SFT" sugiere ajuste supervisado, y "Agent-Single" apunta a un entrenamiento orientado a uso agéntico en un solo turno o tarea). La conversión MLX se realizó con las versiones de herramientas indicadas por el autor: mlx 0.32.5, mlx-vlm 0.8.4, mlx-lm 0.32.3.dev26+g3c5fda5c2 y transformers 5.24.1.

## Capacidades
- Generación de texto y conversación multirreferencial en formato chat (aplicando plantilla con el procesador).
- Comprensión de imágenes y descripción multimodal: el ejemplo de la model card muestra la descripción de formas geométricas, colores y texto presente en una imagen.
- Modo solo texto (invocando `num_images=0` sin argumento de imagen).
- Razonamiento aritmético básico (el ejemplo de la model card verifica "17 × 23 = 391").
- Soporte de formato conversacional (pipeline image-text-to-text, etiqueta conversational).
- Capacidades agénticas inferidas del nombre del modelo base ("Agent-Single-SFT"), aunque no se documentan funciones concretas de tool calling ni multi-step reasoning.
- No se documentan capacidades de audio ni de visión en vídeo.

## Casos de uso
- **Chat multimodal en escritorio Mac**: el modelo puede recibir una imagen y texto y generar una respuesta conversacional directamente con `mlx-vlm` o LM Studio (motor MLX), lo que lo hace adecuado para prototipos de asistentes visuales local-first en Apple Silicon.
- **Descripción y etiquetado de imágenes en flujos locales**: para catalogación de fotos, revisión rápida de capturas o transcripción de texto incrustado en imágenes, con un pico de memoria de 6,9 GB en un Mac M5.
- **Asistentes de consulta de documentos con capturas**: al aceptar imagen y texto y mantener contexto conversacional, puede responder preguntas sobre diagramas o tablas capturados como imagen.
- **Pruebas de agentes conversacionales**: por su nombre base orientado a "single SFT" y su formato chat, es un punto de partida para experimentar con agentes de un solo turno en local antes de pasar a despliegues en servidor.
- **Generación de texto sin visión**: sirve como LLM local de ~10B para tareas de redacción, resúmenes y QA en Mac sin GPU discreta, con 102,5 tokens/s en decodificación greedy según el autor.
- **Evaluación de cuantización en Apple Silicon**: caso de uso de investigación para medir la degradación frente al modelo base en FP o en 4 bits GGUF en Linux (build GGUF disponible del mismo autor).
- **Integración en herramientas con API local**: al usar la librería `mlx-vlm`, puede envolverse en una API Python local para el prototipado de aplicaciones de escritorio con entrada de imagen y texto.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La única medición proporcionada por el autor es de rendimiento de inferencia: 102,5 tokens/s en texto y 101,6 tokens/s con imagen, con decodificación greedy en un MacBook Pro M5 con 128 GB, pico de memoria de 6,9 GB, y dos pruebas de corrección (aritmética y descripción de imagen).

## Requisitos de hardware
- **Memoria**: Mac con Apple Silicon (M1 o posterior) y 16 GB o más de memoria unificada, según la model card. Pico medido por el autor: 6,9 GB con una imagen.
- **GPU recomendadas**: no aplica a esta build (MLX está pensada para Apple Silicon). El autor recomienda usar la build GGUF para Windows, Linux, Nvidia o AMD.
- **Consumer GPU**: no utilizable directamente en Nvidia/AMD con MLX; en esos sistemas, usar la build GGUF de divinetribe.
- **Opciones de despliegue**: `mlx-vlm` (Python) y LM Studio con motor MLX (macOS). No se documento soporte de vLLM, llama.cpp, Ollama ni TGI para esta build MLX concreta.
- **Latencia y throughput**: ~102 tokens/s (texto) y ~102 tokens/s (imagen) en MacBook Pro M5, decodificación greedy.
- **Herramientas de conversión**: mlx 0.32.5, mlx-vlm 0.8.4, mlx-lm 0.32.3.dev26+g3c5fda5c2, transformers 5.24.1, huggingface_hub 1.33.0.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| LitAgent-Single-SFT-9B-MLX-4bit (este) | 9,7B | no disponible | other | Hugging Face, 371 descargas | Build MLX 4-bit para Apple Silicon con torre de visión |
| LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026 (base, allenai) | 9,7B | no disponible | other | Hugging Face (allenai) | Modelo base sin cuantizar; referencia de calidad frente a la build MLX |
| LitAgent-Single-SFT-9B-GGUF (divinetribe) | 9,7B | no disponible | other | Hugging Face | Build GGUF para Windows, Linux, Nvidia y AMD |
| Otros modelos multimodales ~10B con visión | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la información proporcionada |

## Limitaciones y advertencias
- La licencia es `other`: no se especifican condiciones de uso comercial en la información disponible, y el autor no la detalla; es imprescindible consultar los términos del modelo base en allenai antes de un uso comercial.
- El recuento de parámetros de la metadata de Hugging Face no está verificado; los datos de tamaño se basan en la model card.
- La cuantización 4-bit puede degradar la calidad respecto al modelo base; no hay benchmarks cuantitativos que midan esa pérdida.
- No hay información sobre idiomas soportados; la model card está en inglés y no garantiza cobertura multilingüe.
- La ventana de contexto no está documentada, lo que dificulta dimensionar según casos de uso con documentos largos.
- Riesgo de alucinación en tareas de visión y aritmética: las pruebas de la model card son ejemplos individuales y no avalan un rendimiento sistemático.
- Solo es ejecutable en Apple Silicon con MLX; en otras plataformas debe usarse la build GGUF.
- El modelo está bautizado como "Agent-Single", pero no se documentan capacidades de tool calling ni de razonamiento multi-paso; no debe asumirse que las tenga.
- El autor no detalla el proceso de ajuste supervisado ni el dataset usado en SFT, lo que limita la evaluación de sesgos.

## Enlaces
- [Modelo en Hugging Face](https://huggingface.co/divinetribe/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026-MLX-4bit)
- [Modelo base allenai/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026](https://huggingface.co/allenai/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026)
- [Build GGUF del mismo autor](https://huggingface.co/divinetribe/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026-GGUF)
- [Perfil de Hugging Face del autor](https://huggingface.co/divinetribe)
- [Repositorio GitHub del autor: claude-code-local](https://github.com/nicedreamzapp/claude-code-local)
- [Repositorio GitHub del autor: nicedreamzapp](https://github.com/nicedreamzapp)
- [mlx-vlm en GitHub](https://github.com/Blaizzy/mlx-vlm)
