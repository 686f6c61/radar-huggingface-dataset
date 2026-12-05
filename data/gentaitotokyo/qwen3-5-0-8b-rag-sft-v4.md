# GentaitoTokyo/qwen3.5-0.8b-rag-sft-v4

## Resumen

GentaitoTokyo/qwen3.5-0.8b-rag-sft-v4 es un ajuste fino por LoRA (posteriormente fusionado) del modelo base Qwen/Qwen3.5-0.8B, desarrollado por el usuario GentaitoTokyo como proyecto final del curso "LLM講座2 2026". El modelo está orientado a tareas de generación aumentada por recuperación (RAG) en japonés, con un enfoque específico en preguntas y respuestas sobre documentos y razonamiento multi-salto.

Con 873.438.784 parámetros (aproximadamente 0,87 mil millones), se trata de un modelo compacto pensado para despliegue ligero. El ajuste se realizó sobre conjuntos de datos japoneses de control de calidad de lectura (JSQuAD de JGLUE, JEMHopQA y auto-wiki-qa), lo que lo orienta a responder preguntas a partir de contexto recuperado.

Su relevancia radica en ser un ejemplo de especialización de un modelo pequeño para RAG en un idioma distinto del inglés, con licencia Apache-2.0 y pesos en safetensors. No obstante, se trata de un artefacto académico con muy poca tracción (7 descargas, 0 likes) y sin documentación técnica detallada más allá de la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen3.5-0.8B; detalles no disponibles) |
| Parametros totales | 873.438.784 |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; cuantizaciones GGUF/AWQ no publicadas por el autor) |
| Idiomas soportados | no disponible oficialmente; los datos de entrenamiento son en japonés |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo de 1,8 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-0.8B (revisión 2fc06364715b967f1860aea9cf38778875588b17) y se ha ajustado mediante LoRA, con posterior fusión de los adaptadores en los pesos base. La arquitectura subyacente es la del modelo base Qwen3.5, de la que no se proporcionan detalles adicionales en la información disponible (número de capas, dimensión oculta, mecanismo de atención, etc.).

El entrenamiento se realizó sobre una mezcla de conjuntos de datos japoneses: JSQuAD (parte de JGLUE, CC BY-SA 4.0), JEMHopQA (CC BY-SA 4.0), cl-nagoya/auto-wiki-qa (CC BY-SA 4.0) y una colección de fragmentos derivados de Wikipedia en japonés (CC BY-SA 4.0). Según la model card, los datos fueron filtrados y reformateados para el entrenamiento, y en el caso de auto-wiki-qa se encadenaron preguntas de dos saltos mediante reglas. No se especifican el número de tokens de entrenamiento, hiperparámetros de LoRA (rango, alpha, capas objetivo), ni si se aplicaron técnicas de RLHF o DPO. Tampoco se documentan innovaciones técnicas propias más allá del ajuste supervisado.

## Capacidades

- Generación de texto y respuesta a preguntas en japonés sobre contexto proporcionado (orientación RAG).
- Respuesta a preguntas de comprensión lectora (entrenado con JSQuAD).
- Razonamiento multi-salto sobre documentos (entrenado con JEMHopQA y preguntas encadenadas de auto-wiki-qa).
- Generación de preguntas y respuestas a partir de fragmentos de Wikipedia en japonés.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso autónomo: no disponible.
- Capacidades multilingües: no documentadas; el entrenamiento es exclusivamente en japonés.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Sistemas de preguntas y respuestas sobre documentación interna en japonés: el modelo puede recibir fragmentos recuperados de una base documental y generar respuestas extractivas o elaboradas, aprovechando su ajuste específico sobre JSQuAD y auto-wiki-qa.
- Asistentes de búsqueda corporativa con RAG: integrado en un pipeline de recuperación (por ejemplo, con un índice vectorial), el modelo genera la respuesta final a partir de los pasajes recuperados, con un coste de inferencia muy bajo por su tamaño inferior a mil millones de parámetros.
- Respuesta a preguntas multi-salto sobre bases de conocimiento: su entrenamiento con JEMHopQA y preguntas encadenadas de dos saltos lo hace adecuado para consultas que requieren combinar información de varios pasajes.
- Prototipado rápido y experimentación académica: al ser un modelo pequeño con licencia Apache-2.0, es útil para docentes y estudiantes que quieran reproducir pipelines RAG en japonés sin infraestructura costosa.
- Despliegue en entornos con recursos limitados: su tamaño permite ejecución en CPU o en GPU de consumo para tareas de generación de respuestas cortas en japonés.
- Evaluación de técnicas de ajuste fino (LoRA + fusión): sirve como referencia para comparar estrategias de especialización de modelos base pequeños en dominios concretos.
- Generación de pares pregunta-respuesta para aumento de datos en japonés: puede emplearse para crear conjuntos de entrenamiento sintéticos a partir de corpus wiki, dado su ajuste sobre auto-wiki-qa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 1,8 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, entre 2 y 3 GB.
- VRAM estimada en cuantización de 8 bits: alrededor de 1 GB; en 4 bits: alrededor de 0,5 GB (estimaciones teóricas, no verificadas por el autor).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para FP16 (por ejemplo, RTX 3050, RTX 4060, T4); para mayor throughput, A10G, L4 o A100.
- Cabe en GPU de consumo: sí, en la práctica totalidad de GPU consumer modernas con 4 GB o más.
- Opciones de despliegue: transformers (carga directa en safetensors), vLLM, TGI y llama.cpp/Ollama previa conversión a GGUF (no publicada por el autor).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| GentaitoTokyo/qwen3.5-0.8b-rag-sft-v4 | 873 M | no disponible | Apache-2.0 | Hugging Face (7 descargas) |
| Qwen/Qwen3.5-0.8B (base) | ~0,8 B | no disponible | Apache-2.0 | Hugging Face |
| cl-nagoya/auto-wiki-qa (dataset, no modelo) | no aplica | no aplica | CC BY-SA 4.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada. La comparación se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- Modelo académico: creado como proyecto final de curso, sin proceso de validación en producción ni documentación de evaluación.
- Sin benchmarks publicados: no hay evidencia cuantitativa de su calidad frente al modelo base.
- Idiomas: el entrenamiento es exclusivamente en japonés; el rendimiento en castellano u otros idiomas no está documentado y probablemente sea deficiente.
- Riesgo de alucinación: como todo modelo generativo de pequeño tamaño, puede inventar respuestas cuando el contexto recuperado es insuficiente o ambiguo.
- Sesgos: los datos provienen de Wikipedia en japonés y de conjuntos de JGLUE, por lo que puede heredar sesgos de esas fuentes; no se documenta ningún análisis de sesgo.
- Licencia: Apache-2.0 permite uso comercial, pero los datos de entrenamiento (CC BY-SA 4.0) imponen obligaciones de atribución y compartir-igual sobre las obras derivadas de esos datos; conviene revisar la compatibilidad en un uso comercial.
- Contexto y cuantizaciones: no se documentan la longitud de contexto efectiva ni versiones cuantizadas, lo que dificulta planificar el despliegue.
- Fecha de creación futura (2026-11-19): el repositorio parece un artefacto de un curso con fecha programada; verificar la integridad de los pesos antes de usarlo.
- Sin garantías: al ser un modelo de muy bajo uso (7 descargas), no hay retroalimentación de la comunidad sobre su comportamiento real.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GentaitoTokyo/qwen3.5-0.8b-rag-sft-v4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- JGLUE / JSQuAD: https://github.com/yahoojapan/JGLUE
- JEMHopQA: https://github.com/aiishii/JEMHopQA
- Dataset auto-wiki-qa: https://huggingface.co/datasets/cl-nagoya/auto-wiki-qa
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
