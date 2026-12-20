# Kling-Keye-Official/VideoRover

## Resumen

VideoRover es un modelo multimodal de vídeo-a-texto desarrollado por Kling-Keye-Official, obtenido mediante ajuste fino (fine-tuning) del modelo base Qwen/Qwen3-VL-8B-Instruct. Su propuesta central es unificar el razonamiento sobre vídeo con la investigación profunda (deep research) en un único agente capaz de responder preguntas de mundo abierto que requieren tanto localizar evidencia dentro de un vídeo como recuperar conocimiento externo de la web. El modelo mantiene un estado de investigación compartido que coordina de forma adaptativa el recorte de vídeo (video cropping), la búsqueda de texto e imágenes y la navegación por páginas web hasta llegar a la respuesta final.

El modelo cuenta con 8.767.123.696 parámetros (aproximadamente 8,77 mil millones) y se distribuye en formato safetensors con un tamaño de repositorio de 17,5 GB. Está etiquetado con la arquitectura qwen3_vl y la tarea video-text-to-text, y su licencia es MIT. Su relevancia actual radica en que aborda un problema poco cubierto por los modelos vídeo-lenguaje convencionales: las preguntas sobre vídeos que no pueden responderse solo con lo visible en el fotograma, sino que exigen combinar evidencia visual con conocimiento externo recuperado dinámicamente.

La ficha se basa en la información disponible en el Hub y en la model card; los datos no publicados se indican explícitamente como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_vl (transformer multimodal vídeo-texto, derivado de Qwen3-VL-8B-Instruct) |
| Parametros totales | 8.767.123.696 (~8,77 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (inglés) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen3-VL-8B-Instruct |
| Tarea (pipeline) | video-text-to-text |
| Tamaño del repositorio | 17,5 GB |
| Dataset de entrenamiento | Kling-Keye-Official/VideoRover (SFT & RL) |
| Benchmark asociado | Kling-Keye-Official/VideoRover-Bench |

## Arquitectura y entrenamiento

VideoRover se construye como un ajuste fino del modelo Qwen3-VL-8B-Instruct, un transformer multimodal de 8,77 mil millones de parámetros que procesa entradas de vídeo y texto. La innovación principal descrita en la model card es la unificación de dos capacidades que habitualmente se tratan por separado: el razonamiento sobre vídeo (Thinking-with-Videos) y la investigación profunda (Deep Research). Para ello, el modelo mantiene un estado de investigación compartido que le permite coordinar de forma adaptativa el recorte de vídeo, la búsqueda de texto e imágenes y la navegación web hacia la respuesta final.

El entrenamiento se realizó sobre el dataset Kling-Keye-Official/VideoRover, que la model card etiqueta como SFT & RL (supervisión fina y aprendizaje por refuerzo). No se proporcionan en la información disponible el número de tokens de entrenamiento, la composición detallada del dataset ni los algoritmos concretos de RLHF/DPO empleados. El modelo está vinculado al artículo arXiv 2608.23329, titulado "Thinking Beyond Videos: Unifying Video Reasoning and Deep Research for Open-World Video Agents".

## Capacidades

- Generación de texto a partir de vídeo (video-text-to-text) y razonamiento multimodal sobre contenido visual.
- Razonamiento de mundo abierto que combina evidencia del vídeo con conocimiento externo recuperado de la web.
- Coordinación adaptativa de herramientas: recorte de vídeo (video cropping), búsqueda de texto, búsqueda de imágenes y navegación por páginas web.
- Mantenimiento de un estado de investigación compartido para encadenar múltiples pasos de razonamiento y recuperación.
- Soporte de agentes y razonamiento multi-paso orientado a preguntas complejas sobre vídeos.
- Capacidades multilingües: únicamente inglés (en) según los metadatos.
- No se documentan en la información disponible capacidades de tool calling/function calling genérico, modo thinking explícito, audio ni visión de imagen fija independiente del vídeo.

## Casos de uso

- Preguntas de mundo abierto sobre vídeos: el modelo localiza evidencia visual en el vídeo y, cuando la respuesta requiere contexto externo, recupera información de la web mediante búsqueda de texto e imágenes y navegación, manteniendo un estado de investigación compartido.
- Análisis forense o de verificación de contenido audiovisual: ante un vídeo de un evento, el agente puede identificar objetos o escenas y contrastarlos con fuentes externas para responder preguntas de verificación.
- Asistentes de investigación sobre material audiovisual: integración en flujos donde el usuario pregunta por detalles de un vídeo que exigen consultar documentación, noticias o bases de conocimiento externas.
- Educación y divulgación: generación de explicaciones sobre vídeos educativos que combinan lo mostrado en pantalla con conocimiento recuperado de la web.
- Moderación y enriquecimiento de catálogos de vídeo: descripción y respuesta a consultas sobre clips mediante recorte selectivo de fotogramas y búsqueda complementaria.
- Agentes de automatización web guiada por vídeo: el modelo puede usar el vídeo como entrada y coordinar búsquedas y navegación para completar tareas de recuperación de información.
- Evaluación comparativa en investigación: uso del modelo junto con el benchmark VideoRover-Bench para medir capacidades de razonamiento vídeo-web en agentes de mundo abierto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente referencia la existencia del benchmark Kling-Keye-Official/VideoRover-Bench, pero no incluye cifras de rendimiento (MMLU, HumanEval, GSM8K u otros) en los datos proporcionados.

## Requisitos de hardware

- Parámetros totales: ~8,77 B; el tamaño del repositorio en safetensors es de 17,5 GB, lo que sugiere pesos en precisión de 16 bits (bf16/fp16) para el modelo completo.
- VRAM estimada para inferencia en 16 bits: aproximadamente 17-18 GB solo para pesos, más memoria para el contexto y el procesamiento de vídeo; se recomienda al menos 24 GB de VRAM.
- GPU recomendadas: A100 (40/80 GB), H100, L40S o RTX 4090 (24 GB) para cuantizaciones reducidas.
- En GPU de consumo: cabe en RTX 4090 (24 GB) en 16 bits con margen ajustado; en cuantización de 8 bits o 4 bits podría caber en GPUs de 16 GB o menos, aunque los tipos de cuantización no están documentados en la información disponible.
- Opciones de despliegue: no se especifican en la información disponible; al ser un modelo safetensors basado en Qwen3-VL, sería desplegable con frameworks compatibles con transformers/vLLM, pero no se confirma en la model card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Tarea | Disponibilidad |
|---|---|---|---|---|---|
| VideoRover | ~8,77 B | no disponible | MIT | video-text-to-text con deep research | Hugging Face (Kling-Keye-Official/VideoRover) |
| Qwen/Qwen3-VL-8B-Instruct (modelo base) | ~8 B (según nombre) | no disponible | no disponible en la información | visión-lenguaje multimodal | Hugging Face |
| Alternativas de agentes vídeo-web | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base conocido (Qwen3-VL-8B-Instruct), del que VideoRover hereda arquitectura y tamaño. No se dispone de datos de rendimiento ni de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Idioma: solo se declara soporte de inglés (en); el rendimiento en castellano u otros idiomas no está documentado.
- Riesgo de alucinación: como modelo generativo multimodal, puede producir respuestas incorrectas o inventar evidencia; el uso de búsqueda web y navegación añade dependencia de fuentes externas y posibles errores de recuperación.
- Sesgos: no se documentan sesgos conocidos en la información disponible.
- Contexto: la longitud de contexto no está disponible, lo que impide evaluar su comportamiento en vídeos largos o conversaciones extensas.
- Licencia MIT: permite uso comercial, pero se recomienda revisar las condiciones del modelo base Qwen3-VL-8B-Instruct, cuya licencia no se detalla en la información proporcionada.
- Despliegue en producción: no se documentan tipos de cuantización, requisitos de hardware ni latencias; el tamaño de 17,5 GB en safetensors exige recursos de GPU considerables.
- Madurez: el modelo tiene 11 descargas y 0 likes en el Hub, lo que indica un uso muy limitado y poca validación comunitaria.
- Dependencia de herramientas externas: las capacidades de deep research requieren acceso a búsqueda web y navegación, con los riesgos de latencia, coste y fiabilidad asociados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Kling-Keye-Official/VideoRover
- Dataset: https://huggingface.co/datasets/Kling-Keye-Official/VideoRover
- Benchmark: https://huggingface.co/datasets/Kling-Keye-Official/VideoRover-Bench
- Artículo arXiv: https://arxiv.org/abs/2608.23329
- Página del proyecto: https://liuwq-bit.github.io/VideoRover
- Código en GitHub: https://github.com/Liuwq-bit/VideoRover
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
