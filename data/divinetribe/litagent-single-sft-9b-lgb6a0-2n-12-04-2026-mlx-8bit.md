# divinetribe/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026-MLX-8bit

## Resumen

LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026-MLX-8bit es una conversion cuantizada en 8 bits del modelo multimodal allenai/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026, publicada por el usuario divinetribe para ejecutarse en Macs con Apple Silicon mediante la libreria mlx-vlm. El modelo original procede de allenai y esta afinado con SFT (supervised fine-tuning); la conversion mantiene intacta la torre de vision y reduce el peso a la mitad frente a bf16.

La arquitectura declarada es Qwen3_5ForConditionalGeneration (familia qwen3_5), con 9.7B parametros, y el pipeline es image-text-to-text: acepta imagenes y texto y genera texto. El repositorio ocupa 10.4 GB repartidos en 2 shards y 1260 tensores, y el autor indica que funciona en Macs con 24 GB o mas de memoria unificada.

Su relevancia es practica: permite ejecutar un modelo multimodal de ~9.7B en local en hardware Apple Silicon con cuantizacion de grupo 64 (aproximadamente sin perdida segun el autor), ofreciendo una alternativa GGUF para Windows, Linux, Nvidia y AMD.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (qwen3_5), multimodal con torre de vision |
| Parametros totales | 9.7B (segun la model card; recuento sin verificar) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit, group size 64 (MLX); existe variante GGUF del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | other (la del modelo base allenai; condiciones no detalladas) |
| Formato de pesos | safetensors (MLX, 1260 tensores, 10.4 GB en 2 shards) |

## Arquitectura y entrenamiento

El modelo es una arquitectura Qwen3_5ForConditionalGeneration, es decir, un modelo de lenguaje de la familia qwen3_5 combinado con una torre de vision para entrada image-text-to-text. La conversion a MLX conserva la torre de vision intacta y aplica cuantizacion de 8 bits con tamano de grupo 64, lo que, segun el autor, resulta practicamente sin perdida y reduce el tamano a la mitad respecto a bf16.

El modelo base allenai/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026 ha pasado por una fase de SFT (el nombre incluye "Single-SFT"). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo RLHF o DPO. La conversion se realizo con mlx 0.32.5, mlx-vlm 0.8.4, mlx-lm 0.32.3.dev26+g3c5fda5c2, transformers 5.24.1 y huggingface_hub 1.33.0.

## Capacidades

- Generacion de texto en modo solo texto (con `num_images=0` y sin argumento `image=`).
- Comprension de imagenes y generacion de descripciones (image-text-to-text).
- Razonamiento aritmetico basico: el autor reporta acierto en "17 x 23" respondiendo 391.
- Descripcion de formas, colores y texto en imagenes: el autor reporta una prueba de vision superada.
- Conversacional: la model card incluye la etiqueta "conversational" y usa plantilla de chat aplicada con `apply_chat_template`.
- Soporte de tool calling, agentes y multi-step reasoning: no disponible (no se menciona en la informacion proporcionada).
- Capacidades multilingues: no disponible (no se listan idiomas).
- Capacidades especiales (thinking mode, audio, etc.): no disponible.

## Casos de uso

- Asistente local en Mac para preguntas sobre imagenes: cargando el modelo con mlx-vlm en un Mac con 24 GB o mas de memoria unificada, se pueden enviar fotografias y obtener descripciones o respuestas en texto sin depender de la nube.
- Descripcion automatica de imagenes para accesibilidad: el modelo puede generar descripciones de formas, colores y texto visible, util para etiquetar contenido en un flujo local.
- OCR asistido y extraccion de texto en imagenes: en la prueba del autor identifico el texto "MLX 42" (aunque lo transcribio como "MX42"), lo que lo hace util como primer paso de extraccion de texto en capturas o documentos.
- Prototipado de aplicaciones multimodal en Apple Silicon: con 58.3-58.5 tokens/s y 11.4 GB de pico de memoria en un M5 de 128 GB, es adecuado para desarrollos interactivos locales con mlx-vlm o LM Studio (motor MLX).
- Procesamiento por lotes en local de imagenes y texto: la cuantizacion de 8 bits reduce el peso a 10.4 GB, permitiendo ejecutar el modelo en equipos con memoria unificada moderada sin GPU dedicada.
- Evaluacion e investigacion de modelos LitAgent afinados con SFT: sirve como punto de partida para comparar el comportamiento del modelo base allenai frente a su version cuantizada en tareas de vision y texto.
- Despliegue en entornos no Apple: para Windows, Linux, Nvidia o AMD el autor remite a la variante GGUF del mismo modelo, pensada para llama.cpp y similares.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta dos pruebas cualitativas superadas (aritmetica basica y descripcion de imagen) y metricas de velocidad: 58.5 tokens/s en texto, 58.3 tokens/s con imagen, con greedy decoding en un MacBook Pro M5 de 128 GB mediante mlx-vlm.

## Requisitos de hardware

- Memoria unificada: el autor indica un Mac con Apple Silicon (M1 o posterior) y 24 GB o mas de memoria unificada.
- Pico de memoria medido: 11.4 GB en el M5 de 128 GB durante las pruebas del autor.
- Tamano en disco: 10.4 GB (2 shards safetensors, 8-bit).
- GPU recomendadas: no disponible (el modelo esta orientado a Apple Silicon; para Nvidia/AMD el autor remite a la variante GGUF).
- Opciones de despliegue: mlx-vlm (Python) y LM Studio con motor MLX en Mac; GGUF para Windows, Linux, Nvidia o AMD.
- Latencia y throughput: 58.5 tokens/s en texto y 58.3 tokens/s con imagen, medidos con greedy decoding en un M5 de 128 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| LitAgent-Single-SFT-9B-MLX-8bit (este) | 9.7B | no disponible | other | Hugging Face, MLX | Conversion 8-bit para Apple Silicon; vision intacta |
| allenai/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026 | 9.7B | no disponible | other | Hugging Face | Modelo base en precision original (no cuantizado) |
| divinetribe/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026-GGUF | 9.7B (mismo origen) | no disponible | other | Hugging Face, GGUF | Variante GGUF para Windows, Linux, Nvidia y AMD |

No se dispone de datos de rendimiento para comparar con otros modelos de la misma categoria.

## Limitaciones y advertencias

- La licencia es "other" (heredada del modelo base allenai): no se detallan las condiciones, por lo que hay que revisar la licencia del modelo base antes de un uso comercial.
- El recuento de parametros (9.7B) no esta verificado; no debe usarse para inferir el tamano de los pesos ni la VRAM.
- No hay informacion sobre idiomas soportados ni sobre sesgos conocidos.
- La longitud de contexto no esta documentada.
- Riesgo de alucinacion: en la prueba de vision el autor reporta que el modelo transcribio "MLX 42" como "MX42", lo que indica errores de transcripcion de texto en imagenes.
- Conversion realizada por un tercero (divinetribe); el rendimiento y la fidelidad respecto al modelo base dependen de la conversion.
- Solo para Apple Silicon en esta variante; en otras plataformas hay que usar la version GGUF.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/divinetribe/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026-MLX-8bit
- Modelo base: https://huggingface.co/allenai/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026
- Variante GGUF: https://huggingface.co/divinetribe/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026-GGUF
- Perfil del autor en Hugging Face: https://huggingface.co/divinetribe
- Repositorio GitHub del autor (claude-code-local): https://github.com/nicedreamzapp/claude-code-local
- Perfil GitHub del autor: https://github.com/nicedreamzapp
- Libreria mlx-vlm: https://github.com/Blaizzy/mlx-vlm
