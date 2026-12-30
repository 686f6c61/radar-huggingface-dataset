# GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-MLX-Archive

## Resumen
Qwen3.8-27B-Abliterated-MTP-MLX-Archive es un derivado comunitario no oficial de Qwen/Qwen3.8-27B publicado por GCSA-AiLab. El modelo original es un modelo multimodal de tipo dense de 27B parámetros con 64 capas, que hereda la arquitectura de Qwen3.5 y añade comprensión nativa de imagen y vídeo. Esta variante aplica un proceso de "abliteration" (eliminación de refusal mediante abliterix), mantiene el soporte de multi-token prediction (MTP) y se distribuye en cuantizaciones MLX de 4, 6 y 8 bits para Apple Silicon.

El modelo resuelve tareas de visión-lenguaje con pipeline `image-text-to-text`, con ventana de contexto nativa de 262.144 tokens ampliable hasta 1.000.000 con YaRN. Lo anterior se logra combinando capas Gated DeltaNet y capas de atención con puerta (3:1 por grupo) junto a MTP para decoding especulativo. Es relevante ahora porque, por un lado, empaqueta las cuantizaciones MLX en un único repositorio de 69,4 GB como archivo público; y por otro, el proceso de abliteration modifica las salvaguardas de seguridad, lo que exige revisión rigurosa antes de cualquier uso en producción.

Se trata de un modelo de investigación y experimentación, no de un modelo recomendado para despliegues públicos sin filtrado adicional. El repositorio se actualizó por última vez el 30 de diciembre de 2026 y cuenta con 0 descargas y 0 likes en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dense transformer multimodal: 64 capas; por grupo, 3 capas Gated DeltaNet + 1 capa de atención con puerta; soporte de MTP (multi-token prediction) |
| Parametros totales | 27B (indicado en el nombre; el dato exacto de la ficha upstream no se detalla en la información disponible) |
| Parametros activos | No procede (modelo dense, no MoE) |
| Longitud de contexto | 262.144 tokens nativos; hasta 1.000.000 con YaRN |
| Tipos de cuantizacion | MLX 4-bit, 6-bit y 8-bit (cada versión incluye pesos MTP) |
| Idiomas soportados | Multilingüe (sin desglose de idiomas en la información disponible) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors, formato MLX (mlx-vlm); repositorio agrupado en subcarpetas `4bit`, `6bit`, `8bit` |

## Arquitectura y entrenamiento
El modelo base Qwen3.8-27B emplea una arquitectura dense de 27B parámetros y 64 capas que combina bloques Gated DeltaNet (una variante de atención lineal recurrentizada) y bloques de atención con puerta en proporción 3:1 dentro de cada grupo. Esta mezcla reduce el coste de atención en contextos muy largos frente a un transformer estándar con atención completa. Además incorpora multi-token prediction (MTP), mecanismo que permite decodificación especulativa para acelerar la generación y que esta variante mantiene explícitamente en las cuantizaciones MLX.

El modelo original soporta entrada de texto, imagen y vídeo, y salida de texto, código o llamadas a herramientas. La información disponible no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF/DPO. La variante publicada por GCSA-AiLab aplica abliteration mediante la herramienta abliterix, que interviene sobre la dirección de rechazo en los pesos, reduciendo la tendencia del modelo a negarse a responder; no se especifican detalles técnicos del procedimiento ni del grado de intervención.

## Capacidades
- Generación de texto y razonamiento de múltiples pasos, con esfuerzo de razonamiento configurable por petición (atribuido al modelo upstream).
- Comprensión de imagen y vídeo: lectura de documentos técnicos, diagramas, preguntas sobre contenido audiovisual.
- Generación de código y soporte de tool calling / function calling.
- Planificación de tareas con agentes: el modelo planifica y revisa pasos siguientes en función de los resultados de herramientas.
- Multilingüe (sin lista detallada de idiomas en la información disponible).
- Multi-token prediction (MTP) para decodificación especulativa, incluido en cada cuantización.
- Cuantizaciones optimizadas para Apple Silicon vía MLX y mlx-vlm.

## Casos de uso
- Documentación técnica con imágenes: análisis de diagramas de arquitectura, gráficas y documentos escaneados combinando entrada visual con preguntas de texto, aprovechando la ventana de 262.144 tokens para documentos extensos.
- Asistentes sobre vídeo: extracción de resúmenes y respuestas sobre clips de vídeo para educación, revisión de material audiovisual o análisis de reuniones grabadas.
- Agentes con herramientas: automatización de tareas multi-paso donde el modelo decide qué herramienta invocar y adapta el siguiente paso según la respuesta (por ejemplo, consulta a APIs y generación de código).
- Generación de código en local con MLX: integración en flujos de desarrollo sobre Apple Silicon con cuantización 4/6/8 bits, usando MTP para reducir la latencia de generación.
- Evaluación de seguridad y robustez: el modelo abliterated sirve como objeto de estudio para medir cómo varía el comportamiento de rechazo frente al modelo upstream en tareas de red-teaming.
- Investigación en cuantización MLX: comparativa de calidad entre 4, 6 y 8 bits sobre un modelo multimodal de 27B para estudiar la degradación por cuantización.
- Prototipado de herramientas de accesibilidad (análisis de imagen en local) en entornos controlados y con revisión humana, dado el riesgo de salidas sensibles.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- Peso del repositorio completo: 69,4 GB (incluye tres cuantizaciones MLX). Cada versión individual (4-bit, 6-bit, 8-bit) ocupa una fracción; la model card recomienda descargar solo una.
- Orientado a Apple Silicon con MLX y mlx-vlm: el modelo 4-bit es la opción para equipos con memoria unificada limitada (Apple M-series con 24 a 32 GB o más); 6-bit y 8-bit requieren más memoria unificada, previsiblemente 48 GB o superior.
- En GPU NVIDIA/AMD no hay soporte MLX; requeriría conversión a otro formato, no documentada en la información disponible.
- No se indican GPU concretas (A100, H100, RTX 4090) ni opciones vLLM, llama.cpp, Ollama o TGI: el repositorio es una colección MLX.
- Latencia y throughput no disponibles. Se menciona MTP para decodificación especulativa como palanca de aceleración.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B (upstream) | 27B dense | 262.144 (1M con YaRN) | Texto, imagen, vídeo | Apache-2.0 | Repositorio oficial de Qwen |
| Qwen3.8-27B-Abliterated-MTP-MLX-Archive | 27B dense | 262.144 (1M con YaRN) | Texto, imagen, vídeo | Apache-2.0 | Huella GCSA-AiLab, MLX 4/6/8 bits |
| Otras variantes Qwen3.8-27B abliterated | 27B dense | no disponible | no disponible | no disponible | no disponible en la información |

No se dispone de resultados comparativos de benchmarks ni de otras alternativas verificadas en la información proporcionada; la principal comparación es frente al modelo upstream, del que se diferencia por la abliteration y el empaquetado MLX.

## Limitaciones y advertencias
- El modelo ha reducido sustancialmente el filtrado de seguridad; puede generar contenido sensible, controvertido o inapropiado. La propia model card recomienda revisión humana y supervisión.
- No es adecuado para público general, menores ni aplicaciones con requisitos altos de seguridad.
- Sin garantías de seguridad por defecto: la model card indica que no ha pasado optimización de seguridad rigurosa y que GCSA-AiLab no asume responsabilidad por consecuencias de uso.
- Recomendado para investigación y entornos controlados, no para producción ni aplicaciones comerciales de cara al público.
- Derivado no oficial: no procede de Qwen; el comportamiento puede diferir del modelo original.
- Soporte de ejecución limitado a MLX/mlx-vlm; no se documentan formatos GGUF ni compatibilidad con servidores estándar (vLLM, TGI).
- Contexto efectivo y tipos de entrada reales dependen de los archivos descargados, el runtime y la memoria; la información no especifica cuánto se recorta en cada cuantización.
- Riesgo de alucinación y sesgos: no se documentan evaluaciones al respecto.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero las condiciones del modelo upstream y las implicaciones de la modificación de salvaguardas deben considerarse antes de producción.

## Enlaces
- Hugging Face: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-MLX-Archive
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Configuración upstream: https://huggingface.co/Qwen/Qwen3.8-27B/blob/main/config.json
- Licencia upstream: https://huggingface.co/Qwen/Qwen3.8-27B/blob/main/LICENSE
- Variante 4-bit: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-MLX-4bit
- Variante 6-bit: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-MLX-6bit
- Variante 8-bit: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-MLX-8bit
- Carpeta 4bit: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-MLX-Archive/tree/main/4bit
- Carpeta 6bit: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-MLX-Archive/tree/main/6bit
- Carpeta 8bit: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-MLX-Archive/tree/main/8bit
- Guía en inglés: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-MLX-Archive/blob/main/docs/en.md
- Guía en chino simplificado: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-MLX-Archive/blob/main/docs/zh-CN.md
- Guía en chino tradicional: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-MLX-Archive/blob/main/docs/zh-TW.md
- Guía en japonés: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-MLX-Archive/blob/main/docs/ja.md
- Guía en coreano: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-MLX-Archive/blob/main/docs/ko.md
- Guía en francés: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-MLX-Archive/blob/main/docs/fr.md
- Guía en portugués: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-MLX-Archive/blob/main/docs/pt.md
- Detalles técnicos en inglés: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-MLX-Archive/blob/main/docs/technical-en.md
- Detalles técnicos en chino simplificado: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-MLX-Archive/blob/main/docs/technical-zh-CN.md
