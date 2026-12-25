# DevQuasar/Qwen.Qwen3.5-4B-GGUF

## Resumen
DevQuasar/Qwen.Qwen3.5-4B-GGUF es una versión cuantizada en formato GGUF del modelo Qwen/Qwen3.5-4B, publicada por el usuario DevQuasar. El modelo base pertenece a la familia Qwen3.5 de Alibaba y tiene 4.205.751.296 parámetros de pesos completos, con la etiqueta de pipeline `image-text-to-text`, lo que indica capacidad de entrada de imagen y texto para generar texto. Su relevancia práctica radica en ofrecer los pesos del modelo en GGUF, el formato estándar para ejecución local con llama.cpp y Ollama, lo que permite desplegarlo en equipos sin GPU de datacenter.

El repositorio ocupa 36,9 GB, un tamaño coherente con múltiples archivos GGUF para distintas cuantizaciones del mismo modelo de ~4,2 B de parámetros. Los metadatos del Hub no declaran licencia ni lista de idiomas, aunque el modelo base Qwen/Qwen3.5-4B sí está referenciado explícitamente.

Esta ficha se redacta con la información disponible en la página del Hub y en la model card del repositorio; los datos ausentes se indican explícitamente como no disponibles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parámetros totales | 4.205.751.296 (4,2 B) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | GGUF (el repo contiene varias cuantizaciones; nivel exacto no disponible) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | GGUF |
| Pipeline (etiqueta) | image-text-to-text |
| Modelo base | Qwen/Qwen3.5-4B |
| Tamaño del repositorio | 36,9 GB |
| Descargas | 1337 |
| Likes | 1 |
| Creado | 2026-03-02 |
| Actualizado | 2026-12-24 |

## Arquitectura y entrenamiento
No se han publicado detalles de arquitectura en la información disponible. La etiqueta de pipeline `image-text-to-text` indica entrada multimodal de imagen y texto, pero no se especifica el tipo de encoder visual, el mecanismo de atención ni si el modelo es un transformer denso o una variante híbrida. Tampoco están disponibles los datos de entrenamiento: número de tokens, composición del dataset, uso de RLHF o DPO, ni innovaciones técnicas como decodificación especulativa o atención lineal.

Lo que sí se conoce es que el repositorio es una cuantización del modelo base Qwen/Qwen3.5-4B, publicada por DevQuasar con el lema "Make knowledge free for everyone". El tamaño del repositorio (36,9 GB) sugiere la inclusión de múltiples archivos GGUF con niveles de cuantización diferentes, aunque la model card no detalla cuáles.

## Capacidades
- Generación de texto y conversación multi-turno (etiqueta `conversational`).
- Entrada de imagen junto con texto, según la etiqueta `image-text-to-text`; el detalle de las tareas visuales (captioning, VQA, OCR) no está disponible.
- Compatible con endpoints (etiqueta `endpoints_compatible`).
- Capacidad multimodal por la etiqueta del pipeline, aunque no se documenta el nivel de soporte para razonamiento de varias etapas o tool calling.
- Multilingüismo: no disponible en los metadatos.
- Cualquier capacidad especial (modo de pensamiento, audio, etc.): no disponible.

## Casos de uso
- Ejecución local en estación de trabajo: al estar en GGUF, el modelo se puede cargar con llama.cpp u Ollama en un equipo de escritorio para prototipos de chat multimodal sin depender de la nube.
- Asistente de escritorio con entrada de imagen: usar la etiqueta image-text-to-text para describir capturas de pantalla o diagramas y combinar la salida con texto en un flujo conversacional.
- Integración en aplicaciones de escritorio: el formato GGUF permite incrustar el modelo en apps nativas ligeras que usan librerías de inferencia local.
- Evaluación de cuantizaciones: el repositorio con 36,9 GB de archivos sirve para comparar fidelidad frente a velocidad entre distintos niveles de cuantización del mismo modelo.
- Investigación sobre modelos pequeños multimodales: con ~4,2 B de parámetros, es un punto de partida asequible para estudiar el comportamiento de modelos imagen-texto en hardware modesto.
- Despliegue en entornos con CPU o GPU de consumo: útil como backend de una API local compatible con endpoints (por la etiqueta `endpoints_compatible`) para pruebas de integración.
- Procesamiento offline de documentos escaneados o capturas: si el encoder visual funciona correctamente en GGUF, se puede extraer texto o describir contenido sin enviar datos a terceros.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada: no disponible de forma oficial. Como referencia orientativa, un modelo de ~4,2 B de parámetros en GGUF suele ocupar entre ~2,5 GB (Q4) y ~8,5 GB (FP16) de memoria, pero el nivel exacto de cuantización no se documenta.
- GPU recomendadas: no disponibles.
- GPU de consumo: previsiblemente compatible con tarjetas de 8 GB o menos en cuantizaciones bajas, aunque no hay confirmación oficial en la información proporcionada.
- Opciones de despliegue: llama.cpp, Ollama y otros motores compatibles con GGUF; se desconoce el soporte concreto de vLLM o TGI para este archivo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
No hay datos suficientes en la información proporcionada para comparar con otros modelos de la misma categoría. Se indica "no disponible".

## Limitaciones y advertencias
- Licencia no disponible en los metadatos del Hub: no se puede confirmar si permite uso comercial. Antes de producción hay que consultar la licencia del modelo base Qwen/Qwen3.5-4B en su página oficial.
- Idiomas no declarados: no se puede garantizar el comportamiento multilingüe.
- Arquitectura y contexto desconocidos: no se puede planificar el despliegue sin consultar la model card del modelo base.
- Formato multimodal en GGUF: la madurez del soporte de imagen en GGUF es inferior a la del texto; conviene verificar que el motor de inferencia elegido gestione correctamente el encoder visual.
- Es una cuantización no oficial de DevQuasar, no de Alibaba: puede haber pérdida de fidelidad frente a los pesos originales.
- La model card es mínima (solo referencia al base_model y el lema del autor) y no incluye advertencias de alucinación, sesgos ni evaluaciones de seguridad.
- Descargas bajas (1337) y muy pocos likes (1): el modelo tiene poca comunidad de validación, por lo que la fiabilidad de los archivos no está contrastada.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/DevQuasar/Qwen.Qwen3.5-4B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Web del autor: https://devquasar.com
- Patrocinador Civo: https://www.civo.com/
- Ko-fi del autor: https://ko-fi.com/L4L416YX7C
