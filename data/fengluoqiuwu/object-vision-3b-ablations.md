# fengluoqiuwu/Object-Vision-3B-Ablations

## Resumen

Object Vision 3B Ablations es un conjunto de pesos de ablación publicados por el usuario fengluoqiuwu como material complementario del proyecto *Re-encode the Mention* (Object Vision). No se trata de un modelo listo para uso general, sino de tres variantes experimentales derivadas del ajuste supervisado (SFT) del modelo base Qwen2.5-VL-3B-Instruct, pensadas para comparar decisiones de diseño en la codificación de menciones de objetos dentro de un pipeline de visión-lenguaje.

El repositorio contiene tres subdirectorios (`reuse-vit/`, `copy-hidden/` y `tags-only/`) que corresponden a tres configuraciones alternativas del mismo paso de entrenamiento: reutilizar características del ViT, copiar estados ocultos y usar solo etiquetas sin inserciones visuales regionales. Cada subdirectorio incluye un `model.pt` y un `config.json`, y solo puede cargarse con el cargador de checkpoints propio del proyecto Object Vision, no con `from_pretrained()` de Transformers.

Su relevancia es fundamentalmente metodológica: permite reproducir y auditar las ablaciones de un trabajo de investigación sobre representación de objetos en modelos visión-lenguaje. Al ser una release derivada de Qwen2.5-VL-3B-Instruct, hereda la licencia Qwen Research License y queda restringida a uso de investigación no comercial. El repositorio ocupa 24,4 GB y no redistribuye las imágenes de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer visión-lenguaje derivado de Qwen2.5-VL-3B-Instruct (no se detalla la arquitectura interna en la model card) |
| Parametros totales | 3B (heredados del modelo base Qwen2.5-VL-3B-Instruct) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (pesos en `model.pt`, sin variantes GGUF ni cuantizadas publicadas) |
| Idiomas soportados | no disponible |
| Licencia | other (Qwen Research License, uso exclusivo de investigación no comercial) |
| Formato de pesos | `model.pt` (PyTorch) + `config.json` por subdirectorio; carga mediante el checkpoint loader del proyecto Object Vision |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-VL-3B-Instruct, un transformer multimodal de 3B parámetros que procesa imágenes y texto para generar respuestas. Sobre esa base, el proyecto Object Vision aplica un paso de SFT orientado a la tarea de "re-encode the mention": representar menciones de objetos en el texto con información visual regional insertada. Las tres variantes publicadas corresponden a ablaciones de ese mismo paso de SFT, de modo que comparten datos y esquema de entrenamiento y difieren únicamente en el mecanismo de incorporación de la información visual.

Las variantes son: `reuse-vit`, que reutiliza características del codificador visual (ViT); `copy-hidden`, que copia estados ocultos; y `tags-only`, que emplea etiquetas sin inserciones visuales regionales. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si hubo etapas de RLHF o DPO. Tampoco se detallan innovaciones de decodificación o atención más allá de lo heredado del modelo base.

## Capacidades

- Generación de texto e imagen-a-texto (`image-text-to-text`), heredada de Qwen2.5-VL-3B-Instruct.
- Codificación de menciones de objetos con información visual regional, objetivo central del proyecto Object Vision.
- Tres modos alternativos de representación de objetos: reutilización de ViT, copia de estados ocultos y etiquetas sin inserción regional.
- Comprensión de imágenes y razonamiento visual básico, sujeto a las capacidades del modelo base.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking, visión, audio u otras capacidades especiales: no disponible en la información proporcionada.

## Casos de uso

- Investigación en representación de objetos: comparar las tres variantes (`reuse-vit`, `copy-hidden`, `tags-only`) para determinar qué mecanismo de incorporación visual regional aporta más señal en tareas de grounding.
- Reproducción de ablaciones: validar los resultados del paper *Re-encode the Mention* cargando cada checkpoint con el loader del proyecto y ejecutando el mismo protocolo de evaluación.
- Análisis de atención visual: inspeccionar cómo cambia la distribución de atención sobre regiones de la imagen entre las variantes con y sin inserción regional.
- Desarrollo de pipelines de visión-lenguaje con referencias a objetos: usar la variante ganadora como componente de un sistema que deba resolver menciones ("el coche rojo de la izquierda") contra la imagen.
- Docencia y formación: material práctico para explicar metodología de ablaciones en modelos multimodales con un caso real y reproducible.
- Auditoría de licencias y linaje de modelos: estudiar un ejemplo de release derivada de Qwen2.5-VL bajo Qwen Research License con restricciones de uso comercial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; por el tamaño del modelo base (3B parámetros), en FP16 se necesitan aproximadamente 6-7 GB solo para pesos, más memoria para el codificador visual y el contexto.
- GPU recomendadas: no especificadas en la información proporcionada; por tamaño, una GPU con 16 GB o más (RTX 4090, A100, H100) sería suficiente para FP16.
- Cabe en GPU de consumo: previsiblemente sí en tarjetas con 16 GB o más, aunque no está confirmado por el autor.
- Opciones de despliegue: exclusivamente el checkpoint loader del proyecto Object Vision; no es compatible con `from_pretrained()` de Transformers ni se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Object Vision 3B Ablations | 3B | no disponible | Qwen Research License (no comercial) | Pesos de ablación, carga con loader propio |
| Qwen2.5-VL-3B-Instruct | 3B | no disponible en esta ficha | Qwen Research License | Público en Hugging Face, compatible con Transformers |
| Otros modelos visión-lenguaje de ~3B | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No es un modelo listo para producción: son pesos de ablación que requieren el cargador específico del proyecto Object Vision.
- No funciona con `from_pretrained()` de Transformers, lo que limita su integración en pipelines estándar.
- Licencia Qwen Research License: uso exclusivo de investigación no comercial; cualquier uso comercial requiere revisar los términos de la licencia base.
- El repositorio no redistribuye las imágenes de entrenamiento, por lo que la reproducibilidad completa depende de disponer del dataset original.
- Sesgos conocidos: no documentados en la información proporcionada; se heredan los del modelo base Qwen2.5-VL-3B-Instruct.
- Riesgo de alucinación: no cuantificado en la información disponible; presente en modelos visión-lenguaje de esta escala.
- Limitaciones de contexto e idioma: no documentadas.
- Sin descargas ni likes en el momento de la consulta, lo que indica ausencia de validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/fengluoqiuwu/Object-Vision-3B-Ablations
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-3B-Instruct
