# divinetribe/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026-MLX-8bit

## Resumen

LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026-MLX-8bit es una conversión a formato MLX con cuantización de 8 bits del modelo `allenai/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026`, publicada por el usuario divinetribe. Se trata de un modelo multimodal de tipo imagen-texto-a-texto basado en la arquitectura `Qwen3_5ForConditionalGeneration` (familia qwen3_5) con 9,7 mil millones de parámetros, pensado para ejecutarse en Macs con Apple Silicon mediante la librería mlx-vlm. La conversión mantiene intacta la torre de visión y aplica cuantización de 8 bits con tamaño de grupo 64, lo que reduce el peso a aproximadamente la mitad del modelo en bf16.

El modelo resuelve la necesidad de ejecutar localmente un LLM multimodal de casi 10B en hardware Apple Silicon con memoria unificada, sin depender de GPUs Nvidia ni de servicios en la nube. Es relevante para desarrolladores que trabajan en entornos macOS y necesitan inferencia local de visión y texto con un consumo de memoria contenido (el autor reporta un pico de 11,4 GB). El repositorio ocupa 10,4 GB distribuidos en 2 shards y contiene 1260 tensores.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (familia qwen3_5), multimodal con torre de visión |
| Parámetros totales | 9,7B (según model card; recuento sin verificar) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 8-bit, group size 64 (MLX) |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | safetensors (MLX, 2 shards, 1260 tensores) |

## Arquitectura y entrenamiento

El modelo base es `allenai/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026`, de AllenAI, con arquitectura `Qwen3_5ForConditionalGeneration` y 9,7B parámetros. Esta conversión concreta es una cuantización a 8 bits con group size 64 realizada con mlx 0.32.5, mlx-vlm 0.8.4, mlx-lm 0.32.3.dev26, transformers 5.24.1 y huggingface_hub 1.33.0. La torre de visión se conserva intacta durante la conversión, de modo que el modelo mantiene capacidad multimodal imagen-texto-a-texto.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base empleó RLHF o DPO. El sufijo "SFT" del nombre sugiere ajuste supervisado, pero no hay detalles publicados en la información disponible sobre el proceso de entrenamiento del modelo base ni sobre innovaciones técnicas específicas.

## Capacidades

- Generación de texto y razonamiento: el autor verifica una operación aritmética simple (17 × 23 = 391) con decodificación greedy.
- Comprensión de imágenes (visión): describe formas, colores y texto en una imagen de prueba.
- Entrada multimodal imagen-texto-a-texto (pipeline `image-text-to-text`).
- Modo solo texto: funciona con `num_images=0` y sin argumento `image`.
- Conversacional: etiqueta `conversational` en los tags del repositorio.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; no se listan idiomas.
- Modo de pensamiento (thinking): no disponible en la información proporcionada.

## Casos de uso

- Asistente local en macOS con visión: el modelo puede responder preguntas sobre imágenes capturadas en el escritorio o el portátil, ejecutándose íntegramente en Apple Silicon con mlx-vlm y un pico de memoria de 11,4 GB, lo que lo hace viable en un Mac de 24 GB o más.
- Automatización de descripciones de imágenes en flujos de trabajo personales: etiquetado o resumen de capturas, documentos escaneados o fotos, aprovechando la torre de visión conservada y la cuantización 8-bit que mantiene calidad cercana a bf16.
- Prototipado de aplicaciones multimodales en Python: la API de mlx-vlm (`load`, `generate`, `apply_chat_template`) permite integrar el modelo en scripts y notebooks sin infraestructura de GPU.
- Uso en LM Studio en Mac: el modelo puede cargarse con el motor MLX de LM Studio, facilitando pruebas interactivas con interfaz gráfica sin escribir código.
- Inferencia offline y privada: al ejecutarse localmente en el dispositivo, es adecuado para escenarios donde los datos de imagen o texto no deben salir del equipo.
- Evaluación y benchmarking de modelos multimodales en Apple Silicon: el repositorio sirve como referencia para medir throughput (58,5 tokens/s en texto, 58,3 tokens/s con imagen) y consumo de memoria en hardware Apple.
- Conversaciones de texto general: con `num_images=0` puede usarse como LLM conversacional local de ~10B para tareas de preguntas y respuestas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor reporta únicamente dos pruebas cualitativas (una multiplicación y una descripción de imagen) y métricas de velocidad: 58,5 tokens/s en texto y 58,3 tokens/s con imagen, con un pico de memoria de 11,4 GB, medidos en un MacBook Pro M5 de 128 GB con decodificación greedy.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el autor indica que se necesita un Mac con Apple Silicon (M1 o posterior) y 24 GB o más de memoria unificada; el pico medido fue de 11,4 GB.
- GPU recomendadas: Apple Silicon (M1 o posterior). No está pensado para GPUs Nvidia o AMD; para esos entornos el autor ofrece una build GGUF separada.
- ¿Cabe en GPU de consumo? Sí, en Macs con Apple Silicon y 24 GB o más de memoria unificada. En GPUs de consumo Nvidia/AMD debe usarse la variante GGUF.
- Opciones de despliegue: mlx-vlm (Python) y LM Studio en Mac con motor MLX. Para Windows, Linux, Nvidia o AMD, la build GGUF (`divinetribe/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026-GGUF`).
- Latencia y throughput: 58,5 tokens/s en texto y 58,3 tokens/s con imagen en un M5 de 128 GB; no se reportan latencias de primer token.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LitAgent-Single-SFT-9B-MLX-8bit (este) | 9,7B | no disponible | MLX safetensors 8-bit | other | Hugging Face (divinetribe) |
| allenai/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026 | 9,7B | no disponible | safetensors (bf16) | other | Hugging Face (allenai) |
| divinetribe/LitAgent-Single-SFT-9B-GGUF | 9,7B | no disponible | GGUF | other | Hugging Face (divinetribe) |

No se dispone de datos de rendimiento comparativo entre estas variantes ni con modelos de otras familias en la información proporcionada.

## Limitaciones y advertencias

- Licencia "other": no se detallan los términos; es necesario revisar la licencia del modelo base de AllenAI antes de cualquier uso comercial.
- El recuento de parámetros (9,7B) figura como no verificado en la información del repositorio.
- No se especifican idiomas soportados; no hay garantía de rendimiento multilingüe.
- No se dispone de longitud de contexto; no debe asumirse una ventana concreta.
- Riesgo de alucinación: no hay evaluaciones publicadas que lo cuantifiquen; las pruebas del autor son anecdóticas (dos consultas).
- Restricción de plataforma: esta build MLX solo funciona en Apple Silicon; en otros entornos hay que usar la variante GGUF.
- La cuantización 8-bit con group size 64 se describe como "casi sin pérdida", pero no hay medición objetiva de la degradación frente al modelo base en bf16.
- El modelo está orientado a uso local en Mac; no se documentan opciones de despliegue en servidor (vLLM, TGI) para esta build.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/divinetribe/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026-MLX-8bit
- Modelo base: https://huggingface.co/allenai/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026
- Variante GGUF: https://huggingface.co/divinetribe/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026-GGUF
- Perfil del autor: https://huggingface.co/divinetribe
- Repositorio GitHub del autor: https://github.com/nicedreamzapp/claude-code-local
- Librería mlx-vlm: https://github.com/Blaizzy/mlx-vlm
