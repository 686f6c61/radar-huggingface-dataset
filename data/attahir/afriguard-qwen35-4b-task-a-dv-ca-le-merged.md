# Attahir/afriguard-qwen35-4b-task-a-DV-CA-LE-merged

## Resumen

AfriGuard Qwen 3.5 4B Task A Dual-View Merged es un modelo de clasificación de seguridad de la IA (AI safety) orientado a idiomas africanos, desarrollado por el usuario Attahir sobre el backbone McGill-NLP/AfriqueQwen3.5-4B-Instruct-v1. El modelo incorpora un backbone Qwen 3.5 de aproximadamente 4.205 millones de parámetros en el que se han fusionado los pesos de un adaptador LoRA, junto con componentes de clasificación específicos (cabezas dual-view, cross-attention y language embedding) preservados aparte en el checkpoint `dual_view_heads.pt`.

Su relevancia radica en que forma parte de la iniciativa de investigación AfriGuard, centrada en evaluación de seguridad de IA multilingüe para diez idiomas africanos (am, ha, ig, om, sn, sw, tw, wo, yo, zu), un área históricamente con poca cobertura en los benchmarks de seguridad. El modelo está diseñado para la tarea "Task A" de clasificación, combinando dos vistas de entrada complementarias mediante mecanismos de cross-attention y una representación de idioma explícita.

La fusión de los pesos LoRA en el backbone permite cargar el modelo sin el adaptador original, aunque la arquitectura completa de clasificación requiere además el archivo `dual_view_heads.pt` y la implementación correspondiente de las cabezas. El repositorio ocupa 8,5 GB y se distribuye en formato safetensors más PyTorch.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dual-View + Cross-Attention + Language Embedding sobre backbone Qwen 3.5 4B (transformer) |
| Parametros totales | 4.205.751.296 (metadatos Hub; modelo card indica "approximately 4 billion backbone parameters") |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Amharic (am), Hausa (ha), Igbo (ig), Oromo (om), Shona (sn), Swahili (sw), Twi (tw), Wolof (wo), Yoruba (yo), Zulu (zu) |
| Licencia | no disponible |
| Formato de pesos | Safetensors (dos shards + índice) y PyTorch (`dual_view_heads.pt`) |

## Arquitectura y entrenamiento

El modelo se construye sobre un backbone compartido Qwen 3.5 4B (base McGill-NLP/AfriqueQwen3.5-4B-Instruct-v1) que procesa dos vistas de entrada complementarias. Cada vista produce su representación a través del mismo backbone; posteriormente, un mecanismo de cross-attention intercambia información contextual entre ambas representaciones, se añade una language embedding explícita y se integran las características antes de pasar por las cabezas de clasificación de la Task A. La salida son predicciones de clasificación específicas de la tarea.

El entrenamiento se realizó mediante fine-tuning con LoRA, y los pesos resultantes del adaptador se fusionaron en el backbone original (LoRA merging), de modo que el modelo consolidado ya no requiere cargar el adaptador por separado. Las cabezas dual-view de clasificación se mantienen aparte en `dual_view_heads.pt`. El conjunto de datos empleado es `israel/AfriGuard` y la métrica declarada es F1. No se han publicado en la información disponible detalles sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF/DPO.

## Capacidades

- Clasificación de seguridad de IA (Task A) en contextos multilingües africanos.
- Procesamiento dual-view con dos representaciones de entrada complementarias combinadas mediante cross-attention.
- Integración de información específica de idioma mediante language embeddings para los diez idiomas africanos cubiertos.
- Producción de predicciones de clasificación a través de cabezas especializadas preservadas en `dual_view_heads.pt`.
- Backbone generativo Qwen 3.5 4B fusionado, reutilizable como modelo de lenguaje base (aunque, según la model card, por sí solo no reproduce el sistema completo de clasificación Task A).
- Soporte de plantilla conversacional mediante `chat_template.jinja`.
- Capacidades de tool calling, agentes, visión, audio o thinking mode: no disponibles en la información proporcionada.

## Casos de uso

- Moderación de contenido en idiomas africanos: el modelo puede evaluar texto para clasificar riesgos de seguridad en diez idiomas (sw, ha, yo, zu, etc.), cubriendo un hueco habitual en herramientas de moderación entrenadas solo en inglés.
- Investigación en evaluación de seguridad multilingüe: uso como componente de benchmarks y pipelines de análisis de riesgos para el dataset israel/AfriGuard, aprovechando la métrica F1 y las cabezas de clasificación Task A.
- Despliegue en plataformas de chat regionales: clasificación de mensajes de usuario en tiempo de inferencia para detectar contenido inseguro en swahili, hausa o yoruba, integrándose mediante las cabezas dual-view.
- Auditoría de datasets de entrenamiento: clasificación de corpus en africanos para filtrar contenido peligroso antes de usarlos en preentrenamiento o fine-tuning de otros modelos.
- Sistemas de moderación para redes sociales y foros locales: procesamiento de dos vistas del contenido (por ejemplo, mensaje y contexto de conversación) para mejorar la precisión de la clasificación gracias al cross-attention.
- Investigación académica en NLP africano: reutilización del backbone Qwen 3.5 4B fusionado y de los componentes de language embedding como punto de partida para nuevas tareas de clasificación o fine-tuning adicional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente declara la métrica F1 y el dataset `israel/AfriGuard`, sin valores concretos.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada. Con 4.205 millones de parámetros, la inferencia en fp16 requeriría aproximadamente 8,4 GB solo de pesos, más activaciones; no obstante, esto es una estimación genérica no confirmada para este modelo.
- GPU recomendadas: no disponible en la información proporcionada.
- Cabe en consumer GPU: no disponible; los metadatos no especifican requisitos.
- Opciones de despliegue: el modelo declara soporte para Transformers y PyTorch. No se mencionan vLLM, llama.cpp, Ollama ni TGI. La architecture dual-view con `dual_view_heads.pt` separado requiere la implementación específica de las cabezas Task A, por lo que el despliegue estándar de Transformers no cubriría la clasificación completa.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. En la información proporcionada no se incluyen modelos comparables de la misma categoría (clasificación de seguridad multilingüe africana).

## Limitaciones y advertencias

- El backbone generativo fusionado por sí solo no reproduce el sistema completo de clasificación Task A; es necesario cargar `dual_view_heads.pt` junto con la arquitectura de cabezas correspondiente.
- La licencia no está disponible en la información proporcionada, por lo que no se puede confirmar si permite uso comercial.
- La model card no especifica la arquitectura exacta de las cabezas de clasificación ni el procedimiento de integración, lo que dificulta la reproducción.
- Riesgo de sesgos derivado del fine-tuning sobre `israel/AfriGuard`, cuyos detalles de composición no se han publicado.
- El modelo está orientado a diez idiomas africanos específicos; su comportamiento fuera de ese conjunto no está documentado.
- Sesgos conocidos, riesgo de alucinación, limitaciones de contexto y caveats de producción: no disponibles en la información proporcionada.
- La longitud de contexto no está documentada, por lo que se desconoce el límite para entradas largas en clasificación.
- Repositorio con 4 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso o validación externa.

## Enlaces

- Hugging Face: https://huggingface.co/Attahir/afriguard-qwen35-4b-task-a-DV-CA-LE-merged
- Modelo base: https://huggingface.co/McGill-NLP/AfriqueQwen3.5-4B-Instruct-v1
- Dataset: israel/AfriGuard (referenciado en la model card)
