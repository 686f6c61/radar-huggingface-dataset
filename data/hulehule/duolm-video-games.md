# hulehule/DuoLM-Video-Games

## Resumen

DuoLM-Video-Games es un modelo de ranking de texto especializado en recomendación personalizada de videojuegos, desarrollado por el usuario hulehule y publicado en Hugging Face. Se construye mediante destilación de conocimiento (knowledge distillation) sobre Qwen/Qwen3-0.6B-Base y Qwen/Qwen3-Embedding-0.6B, dos modelos de la familia Qwen3 de Alibaba con 0,6 mil millones de parámetros. El modelo está diseñado para la tarea de candidate ranking dentro de un pipeline de recomendación personalizada: dado un contexto de usuario (historial de juegos, preferencias), ordena una lista de candidatos según su relevancia.

El pipeline declarado en el Hub es `text-ranking`, y el modelo se distribuye en formato safetensors con un tamaño de repositorio de 4,8 GB y 1.191.827.456 parámetros totales según los metadatos del Hub. La licencia es Apache 2.0, lo que permite uso comercial con atribución. El acceso es restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargar los pesos.

Su relevancia radica en ser un ejemplo de modelo pequeño (sub-1B) especializado en una tarea vertical concreta —ranking de recomendaciones en el dominio de videojuegos— mediante destilación desde modelos base más generales, lo que permite despliegue en entornos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3-0.6B-Base y Qwen3-Embedding-0.6B); detalles internos no disponibles |
| Parametros totales | 1.191.827.456 (según metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (solo se indica formato safetensors) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La información disponible indica que DuoLM-Video-Games se basa en Qwen/Qwen3-0.6B-Base y Qwen/Qwen3-Embedding-0.6B, modelos transformer de la familia Qwen3 con 0,6 mil millones de parámetros. El modelo se ha obtenido mediante destilación de conocimiento (knowledge distillation), técnica que transfiere el comportamiento de modelos base más generales a un modelo especializado en la tarea de ranking de candidatos para recomendación personalizada. Los tags del repositorio incluyen `duolm`, `recommendation`, `personalization`, `personalized-recommendation`, `candidate-ranking`, `knowledge-distillation` y `text-ranking`.

No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. Tampoco se documentan innovaciones técnicas específicas más allá de la propia destilación y la especialización en la tarea de ranking. El modelo está referenciado con el paper arXiv:2610.24481, que presumiblemente describe la metodología DuoLM, pero no se dispone del contenido del paper en la información proporcionada.

## Capacidades

- Ranking de texto (pipeline `text-ranking`): ordena una lista de candidatos (videojuegos) según su relevancia para un contexto de usuario dado.
- Recomendación personalizada: diseñado específicamente para personalización en el dominio de videojuegos.
- Destilación de conocimiento: el modelo incorpora conocimiento transferido desde Qwen3-0.6B-Base y Qwen3-Embedding-0.6B.
- Capacidad multilingüe limitada: solo inglés según los metadatos del Hub.
- No se documentan capacidades de generación de texto libre, tool calling, agentes, visión, audio ni modo de razonamiento (thinking mode) en la información disponible.

## Casos de uso

- Ranking de candidatos en un sistema de recomendación de videojuegos: el modelo recibe un contexto de usuario (historial de juegos jugados, preferencias) y una lista de videojuegos candidatos, y devuelve una puntuación o orden de relevancia. Es adecuado porque está entrenado específicamente para la tarea de `candidate-ranking` en el dominio de videojuegos.
- Reordenación (re-ranking) de resultados de búsqueda en una tienda digital de videojuegos: tras una recuperación inicial de candidatos mediante un modelo de recuperación, DuoLM-Video-Games refina el orden final según la personalización del usuario.
- Personalización de la página de inicio de una plataforma de distribución de juegos: el modelo puntúa los títulos candidatos para cada usuario y permite construir un feed personalizado.
- Sistemas de recomendación en frío con señales textuales: al operar sobre texto (pipeline `text-ranking`), puede integrarse en pipelines donde las preferencias del usuario se expresan como texto (reseñas, descripciones) en lugar de solo identificadores.
- Evaluación offline de sistemas de recomendación: el modelo puede utilizarse para puntuar listas de candidatos en conjuntos de evaluación y comparar estrategias de recuperación o features de usuario.
- Integración en pipelines de ranking con requisitos de recursos limitados: con aproximadamente 1,2 mil millones de parámetros, el modelo es viable en GPUs de consumo y en entornos de producción con presupuesto de VRAM moderado, a diferencia de modelos de ranking de mayor tamaño.
- Investigación en destilación de conocimiento para recomendación: como ejemplo reproducible de cómo destilar modelos base Qwen3 en un modelo especializado de ranking de dominio específico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia orientativa basada en el tamaño de parámetros (1,19 mil millones), en FP16 serían aproximadamente 2,4 GB de pesos, y en cuantización de 8 bits aproximadamente 1,2 GB; estas cifras son estimaciones generales y no datos publicados del modelo.
- GPU recomendadas: no disponible. Por el tamaño del modelo, es probable que funcione en GPUs de consumo como RTX 3060, RTX 4070 o RTX 4090, así como en GPUs de datacenter (A100, H100), pero no se documenta compatibilidad específica.
- Cabe en GPU de consumo: no confirmado en la información disponible; por tamaño de parámetros es plausible, pero no hay datos oficiales.
- Opciones de despliegue: no disponible (no se mencionan vLLM, llama.cpp, Ollama, TGI ni otros).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la información proporcionada. Como referencia estructural, el modelo deriva de Qwen/Qwen3-0.6B-Base y Qwen/Qwen3-Embedding-0.6B, ambos de 0,6 mil millones de parámetros y licencia Apache 2.0, pero no se han proporcionado datos de rendimiento comparativo.

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DuoLM-Video-Games | 1.191.827.456 (metadatos Hub) | No disponible | Ranking de candidatos (videojuegos) | Apache 2.0 | Gated en Hugging Face |
| Qwen/Qwen3-0.6B-Base | 0,6B | No disponible | Modelo base de lenguaje | Apache 2.0 | Público en Hugging Face |
| Qwen/Qwen3-Embedding-0.6B | 0,6B | No disponible | Embeddings de texto | Apache 2.0 | Público en Hugging Face |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible. Al estar entrenado sobre datos de videojuegos, puede heredar sesgos de popularidad o de representación de géneros y plataformas presentes en el dataset de entrenamiento.
- Riesgo de alucinación: no aplica directamente a una tarea de ranking, pero el modelo puede producir puntuaciones poco fiables fuera de la distribución de datos de entrenamiento.
- Limitaciones de contexto o idioma: solo se declara soporte de inglés; no se especifica la longitud máxima de contexto, lo que supone un riesgo para contextos de usuario largos si no se valida empíricamente.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y sin restricciones copyleft; no obstante, el acceso al modelo está restringido (gated), por lo que es necesario aceptar las condiciones en Hugging Face antes de su descarga.
- Caveats para producción: el modelo tiene 0 descargas y 2 likes en el momento de la consulta, lo que indica una validación comunitaria muy limitada. No hay benchmarks publicados ni documentación de latencia o throughput. El tamaño de parámetros reportado en metadatos (1,19B) no coincide con el de los modelos base declarados (0,6B), lo que sugiere posibles capas adicionales o un empaquetado conjunto de dos modelos; conviene verificar la arquitectura real antes de desplegarlo.
- Al ser un modelo especializado en un dominio concreto (videojuegos), su uso fuera de ese dominio no está validado.

## Enlaces

- Hugging Face: https://huggingface.co/hulehule/DuoLM-Video-Games
- Paper referenciado (arXiv:2610.24481): https://arxiv.org/abs/2610.24481
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B-Base
- Modelo base (embeddings): https://huggingface.co/Qwen/Qwen3-Embedding-0.6B
