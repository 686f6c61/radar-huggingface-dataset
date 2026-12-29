# DiffSynth-Studio/Nexus-GenV2

## Resumen

Nexus-Gen V2 es un modelo unificado de comprensión, generación y edición de imágenes desarrollado por DiffSynth-Studio (en colaboración con ModelScope). Combina el razonamiento de un modelo de lenguaje multimodal (Qwen2.5-VL-Instruct 7B) con decodificadores de difusión derivados de FLUX.1-Dev, compartiendo un espacio de embeddings visuales unificado para las tres tareas.

Con 8.305 millones de parámetros (el backbone autoregresivo), el modelo resuelve el problema de integrar comprensión y síntesis de imágenes en una sola arquitectura de extremo a extremo: el backbone autoregresivo procesa texto e imagen y produce embeddings que los decodificadores de generación y edición convierten en píxeles. V2 mejora la comprensión (45,7 en MMMU), la robustez de generación (0,81 en GenEval) y la reconstrucción en edición, y añade soporte de prompts en chino.

Es relevante porque plantea una alternativa unificada a los pipelines separados VLM + difusión, con un dataset de 26,3 millones de muestras, entrenamiento multi-etapa y un ecosistema abierto (pesos safetensors, scripts de inferencia y fine-tuning en DiffSynth-Studio y ms-swift).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: backbone autoregresivo multimodal Qwen2.5-VL-Instruct 7B + decodificadores de difusión FLUX.1-Dev (generación y edición) |
| Parametros totales | 8.305.302.016 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés y chino (prompts en chino soportados en generación y edición); lista oficial no disponible |
| Licencia | other |
| Formato de pesos | safetensors (con custom_code) |

## Arquitectura y entrenamiento

Nexus-Gen unifica tres tareas (comprensión, generación y edición de imagen) mediante un espacio de embeddings visuales compartido. El backbone autoregresivo es Qwen2.5-VL-Instruct 7B y sobre él se conectan dos decodificadores basados en FLUX.1-Dev: un decodificador de generación que usa directamente los embeddings de 81 dimensiones del modelo autoregresivo, y un decodificador de edición que incorpora además los embeddings de 324 dimensiones de la imagen original para reconstruir con precisión las zonas no editadas. V2 introduce un decodificador de edición mejorado.

El entrenamiento sigue una estrategia multi-etapa: pretraining multi-tarea del modelo autoregresivo sobre un dataset curado de 26,3 millones de muestras, seguido de adaptación condicional de los decodificadores de generación y edición. La model card menciona además un fine-tuning previo de Nexus-Gen con BLIP-3o-60k (GenEval 0,79) y, en V2, entrenamiento con captions cortos-largos para mejorar la robustez de generación, junto con optimización de schedules de entrenamiento para la comprensión. El dataset de entrenamiento está publicado como DiffSynth-Studio/Nexus-Gen-Training-Dataset y el fine-tuning del backbone se realiza con ms-swift. No se detalla la composición exacta del dataset ni si hubo RLHF o DPO.

## Capacidades

- Comprensión de imágenes (image understanding) heredada de Qwen2.5-VL: descripción, análisis visual y respuesta a instrucciones sobre una imagen.
- Generación de imágenes desde texto de forma autónoma, con prompts en inglés y en chino.
- Edición de imágenes por instrucción, con dos modos: decodificador de edición (para cambios localizados con mejor reconstrucción) y decodificador de generación (recomendado para ediciones de gran área o conceptuales).
- Razonamiento textual y visual integrado en el backbone autoregresivo (Qwen2.5-VL).
- Conversaciones multi-turno de formato mensaje-imagen, ya que el dataset unificado usa un formato tipo mensajes con imágenes intercaladas.
- Fine-tuning adicional disponible para las tres tareas mediante ms-swift 3.3.0.dev0.
- No se mencionan soporte de tool calling, agentes, audio ni modo thinking en la información disponible.

## Casos de uso

- Edición de producto para comercio electrónico: el usuario indica "añade una funda de cuero azul" sobre una foto de producto y el decodificador de edición reconstruye el resto de la escena sin degradarla, gracias a los embeddings de 324 dimensiones de la imagen original.
- Generación de ilustraciones y material de marketing con prompts en chino: útil para equipos que redactan en chino y necesitan generación de 512x512 a 1024x1024 sin traducir prompts.
- Reconstrucción localizada en tareas de retoque: eliminar objetos, añadir elementos (gafas de sol, accesorios) con cambios puntuales donde la fidelidad del fondo es crítica.
- Ediciones conceptuales de gran área con el decodificador de generación: por ejemplo, cambiar el entorno de un personaje ("el gato ahora corre en un bosque") aprovechando la capacidad generativa del modelo en lugar de reconstruir píxeles.
- Análisis visual asistido en pipelines mixtos: una primera fase de comprensión con el backbone Qwen2.5-VL (45,7 en MMMU) y una segunda de síntesis/edición sobre la misma representación, evitando mantener dos modelos separados.
- Prototipado e investigación en modelos unificados: al publicar los pesos en safetensors con código de inferencia y fine-tuning, sirve para experimentar con integración VLM-difusión y reproducir la estrategia multi-etapa sobre el dataset de 26,3 millones de muestras.
- Demos interactivas para pruebas internas mediante la interfaz Gradio incluida (app.py), para validar prompts y parámetros antes de integrarlo en producción.

## Benchmarks y rendimiento

| Benchmark | Nexus-Gen V2 | Nexus-Gen (versión previa, fine-tuned con BLIP-3o-60k) |
|---|---|---|
| MMMU (comprensión) | 45,7 | no disponible |
| GenEval (generación) | 0,81 | 0,79 |

No se han publicado más resultados de benchmarks en la información disponible (no hay datos de HumanEval, GSM8K, MMLU ni comparaciones formales con otros modelos).

## Requisitos de hardware

- VRAM mínima para comprensión de imágenes: al menos 17 GB según la model card.
- VRAM mínima para generación de imágenes: al menos 24 GB según la model card (el pipeline completo usa el backbone de 7B más los decodificadores FLUX.1-Dev; el repositorio ocupa 65,0 GB).
- No cabe en GPUs consumer de gama media; encaja en GPU de 24 GB (por ejemplo RTX 3090/4090) para generación, y en A100/H100 para pipelines con mayor margen de VRAM o lotes concurrentes.
- Requiere descargar además los checkpoints base Qwen2.5-VL-Instruct 7B y FLUX.1-Dev mediante download_models.py, aparte del repo del modelo.
- Despliegue: inferencia vía DiffSynth-Studio (scripts image_understanding.py, image_generation.py, image_editing.py y app.py con Gradio); no se documentan opciones de vLLM, llama.cpp, Ollama ni TGI.
- Fine-tuning: ms-swift 3.3.0.dev0 sobre el backbone autoregresivo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros (backbone) | Contexto | Comprensión | Generación | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Nexus-Gen V2 | 8,3B (Qwen2.5-VL 7B + decodificadores FLUX.1-Dev) | no disponible | MMMU 45,7 | GenEval 0,81 | other | Hugging Face y ModelScope |
| Qwen2.5-VL-Instruct 7B | 7-8B | no disponible en la ficha | no disponible | solo comprensión | no disponible en la ficha | público (base del modelo) |
| FLUX.1-Dev | no disponible | no disponible | no disponible | no disponible | no disponible en la ficha | público (base de decodificadores) |

No disponible la comparación cuantitativa con alternativas unificadas de la misma categoría, ya que no se incluyen datos de terceros en la información proporcionada.

## Limitaciones y advertencias

- Licencia "other": deben revisarse las condiciones concretas del repositorio (y las licencias heredadas de Qwen2.5-VL-Instruct 7B y FLUX.1-Dev, que condicionan el uso comercial) antes de desplegar en producción.
- El modelo depende de checkpoints externos (Qwen2.5-VL 7B y FLUX.1-Dev) no incluidos en el repo de 65,0 GB; su disponibilidad y licencias afectan al uso.
- Comprensión visual limitada por el backbone: MMMU 45,7 es un resultado modesto para tareas de razonamiento visual complejo.
- Riesgo de alucinación en generación y edición: un GenEval de 0,81 implica que una fracción apreciable de prompts no se sigue con precisión; conviene validación humana en flujos de producción.
- La calidad de edición depende del modo elegido: para cambios de gran área se recomienda el decodificador de generación, que puede alterar zonas no indicadas; el de edición está orientado a cambios localizados.
- Idiomas: solo se documenta inglés y chino; otros idiomas no están garantizados.
- Requisitos de VRAM altos (17-24 GB) y ausencia de cuantizaciones publicadas, lo que limita el despliegue en hardware modesto.
- Repositorio muy reciente (creado y actualizado el 2026-12-29) con 0 descargas y 0 likes: el ecosistema y la documentación de terceros son escasos, y la API incluye custom_code.
- No se documentan longitudes de contexto ni latencias, por lo que el dimensionamiento en producción requiere pruebas propias.

## Enlaces

- Hugging Face: https://huggingface.co/DiffSynth-Studio/Nexus-GenV2
- ModelScope: https://www.modelscope.cn/models/DiffSynth-Studio/Nexus-GenV2
- Informe técnico: http://arxiv.org/abs/2504.21356
- Repositorio GitHub de Nexus-Gen: https://github.com/modelscope/Nexus-Gen.git
- DiffSynth-Studio: https://github.com/modelscope/DiffSynth-Studio.git
- ms-swift: https://github.com/modelscope/ms-swift.git
- Dataset de entrenamiento: DiffSynth-Studio/Nexus-Gen-Training-Dataset (Hugging Face)
- Dataset BLIP-3o-60k: https://huggingface.co/datasets/BLIP3o/BLIP3o-60k
- Repositorio de GenEval: https://github.com/djghosh13/geneval.git
- Repositorio de MMMU: https://github.com/MMMU-Benchmark/MMMU
