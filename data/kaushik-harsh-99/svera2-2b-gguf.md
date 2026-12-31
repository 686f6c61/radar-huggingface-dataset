# kaushik-harsh-99/Svera2-2B-GGUF

## Resumen

Svera 2 (2B) es un modelo multimodal de tipo imagen-texto a texto, desarrollado por el usuario kaushik-harsh-99, construido sobre el backbone LiquidAI/d1-2B y publicado en formato GGUF para su uso con llama.cpp (b13852 o superior). Resuelve tareas de evaluación y decisión multimodal (judging): comparación de respuestas, evaluación de recompensas visuales y juicio con múltiples criterios sobre pares imagen-texto, sin necesidad de PyTorch. La versión de este repositorio es la cuantización GGUF del modelo original, que se distribuye junto a un `mmproj` para el codificador visual y un cabezal de decisión (`decision_head.safetensors`) en FP32 de 4,2 MB.

El modelo tiene 1.728.801.600 parámetros en los pesos completos según los metadatos del Hub y se ofrece en variantes desde Q3_K_M (1,21 GiB con mmproj) hasta F16 (3,58 GiB con mmproj), pasando por Q4_K_M (1,38 GiB, recomendada por el autor). La familia incluye también una variante de 490M con licencia Apache 2.0. Con 2B de tamaño, el autor reporta resultados competitivos frente a modelos abiertos de 7B a 72B en benchmarks de juicio multimodal (64,41 % de precisión media en 5 de 5 tareas), lo que lo hace relevante para despliegues en dispositivos con recursos limitados donde se requiera evaluación automatizada de salidas multimodales.

La licencia es LFM Open License v1.0 (marcada como "other" en el Hub), y el repositorio ocupa 11,7 GB en total, aunque cada archivo GGUF individual ocupa entre 1,21 y 3,58 GiB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (backbone declarado: LiquidAI/d1-2B; multimodal imagen-texto a texto) |
| Parametros totales | 1.728.801.600 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_0, Q3_K_M (backbone); mmproj en F16 o Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | LFM Open License v1.0 (etiquetada como `other`) |
| Formato de pesos | GGUF (llama.cpp b13852+) + `decision_head.safetensors` (FP32, 4,2 MB) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo más allá de indicar que el backbone es `LiquidAI/d1-2B` y que el pipeline es `image-text-to-text`, con un módulo `mmproj` para proyectar las características visuales al espacio del modelo de lenguaje. El modelo se acompaña de un `decision_head.safetensors` en FP32 de 4,2 MB que actúa como cabezal de decisión para las tareas de juicio y evaluación (probablemente un clasificador o regresor sobre representaciones ocultas). No se dispone de información sobre el número de tokens de entrenamiento, composición del dataset ni si se aplicó RLHF o DPO.

El repositorio se centra en la cuantización GGUF para llama.cpp, con métricas detalladas de fidelidad frente a PyTorch FP16: Q8_0 alcanza una similitud de coseno de 0,9998 y un 0,32 % de cambios de umbral; Q4_K_M (recomendada) baja a coseno 0,9853 con un 3,80 % de cambios; y Q3_K_M a coseno 0,9584 con un 7,24 % de cambios. El autor indica que no se requiere PyTorch para la inferencia.

## Capacidades

- Evaluación multimodal imagen-texto a texto (juicio de respuestas, comparación de pares imagen-texto).
- Tareas de decisión con cabezal separado (`decision_head.safetensors`) para puntuación o clasificación.
- Evaluación con múltiples criterios (Multi-Crit) y juicio de sesgos en modelos de evaluación multimodal (MM-JudgeBias).
- Razonamiento multimodal (MMRB2, Omni-RB).
- Uso conversacional según la etiqueta `conversational` del Hub.
- Compatible con `endpoints_compatible` del Hub.
- No se documentan capacidades de tool calling, function calling, agentes multi-paso ni modo de razonamiento tipo think; la model card no menciona ninguna de ellas.
- Idiomas: no disponible.

## Casos de uso

- Evaluación automática de respuestas de modelos multimodales: se puede utilizar como juez de recompensa visual (VL-RewardBench, 75,06 % de precisión según el autor) para filtrar o puntuar salidas de otros modelos en pipelines de entrenamiento por RLHF o evaluación de calidad.
- Filtrado de datos de instrucciones con imagen: aplicar el modelo como evaluador de pares imagen-texto para decidir qué ejemplos conservar en un dataset de entrenamiento multimodal, reduciendo coste frente a APIs cerradas.
- Sistemas RAG multimodales en el borde: integrar el modelo con llama.cpp en un dispositivo con poca memoria (Q4_K_M, 1,38 GiB) para evaluar la relevancia de fragmentos recuperados con imágenes asociadas.
- Moderación de contenido en plataformas con imágenes: usar el cabezal de decisión para clasificar pares imagen-texto y decidir si una respuesta candidata supera un umbral de calidad o seguridad.
- Comparación de modelos en producción: servir el modelo como árbitro local para A/B testing entre respuestas de dos modelos distintos sobre entradas visuales, sin depender de APIs externas (el autor indica un coste de 32 USD por millón de evaluaciones para el 2B).
- Prototipado de aplicaciones de visión conversacional: al estar en GGUF y sin PyTorch, se puede integrar en aplicaciones de escritorio o móviles que usen `llama.cpp` para describir o razonar sobre imágenes con un presupuesto de memoria reducido.
- Automatización de QA sobre documentación con gráficos: en pipelines donde se validan informes que combinan texto e imágenes, el modelo puede comprobar la coherencia entre ambos antes de la publicación.

## Benchmarks y rendimiento

El autor publica resultados en su model card (una pasada). La tabla siguiente recoge los datos proporcionados:

| Modelo (tamaño) | VL-RewardBench (Acc) | MMRB v1 (Acc) | MMRB2 (Reas.) | Multi-Crit (OE avg) | Omni-RB (TI2T) | MM-JudgeBias (0-1) | Acc Avg (1-5) |
|---|---:|---:|---:|---:|---:|---:|---:|
| Svera 2 (2B, 1 pass) | 75,06 | 76,59 | 61,97 | 51,93 | 56,51 | 0,6931 | 64,41 (5/5) |
| Svera 2 (490M, 1 pass) | 69,77 | pendiente | 56,02 | 53,40 | 51,86 | 0,5885 | 57,76 (4/4) |
| GPT-5 (API) | 81,7 | no disponible | 70,2 | 68,5 | no disponible | 0,616 | 73,47 (3/5) |
| Gemini-2.5-Pro (API) | 79,6 | 63,3 | 66,6 | 63,7 | no disponible | 0,869 | 68,29 (4/5) |
| Gemini-2.5-Flash (API) | 78,6 | no disponible | 57,5 | 62,6 | no disponible | 0,761 | 66,22 (3/5) |
| GPT-4o (API) | 65,8 | 72,0 | 51,9 | 69,6 | 61,7 | no disponible | 64,20 (5/5) |
| Qwen2.5-VL-72B | 62,3 | 63,5 | 50,0 | 63,8 | 61,2 | no disponible | 60,16 (5/5) |
| Qwen3-VL-8B | 62,9 | no disponible | 54,6 | 54,2 | no disponible | 0,655 | 57,22 (3/5) |
| Qwen2.5-VL-7B | 58,2 | 56,0 | 47,5 | 54,4 | 53,0 | no disponible | 53,82 (5/5) |
| LLaVA-Critic-7B | 54,1 | 56,0 | no disponible | 45,7 | no disponible | 0,647 | 51,93 (3/5) |

Según el autor, Svera 2 (2B) supera a todos los modelos abiertos de 7B a 72B comparados (+4,25 pp frente al de 72B) y a GPT-4o (64,41 % frente a 64,20 %). Adicionalmente, la tarjeta informa de la fidelidad de cuantización: Q8_0 alcanza coseno 0,9998 y Q4_K_M 0,9853; Q3_K_M queda en 0,9584. Estos datos proceden de la model card del autor y no han sido verificados de forma independiente.

## Requisitos de hardware

- Memoria estimada para inferencia (incluyendo `mmproj`): 1,21 GiB en Q3_K_M, 1,33 GiB en Q4_0, 1,38 GiB en Q4_K_M (recomendada), 1,53 GiB en Q5_K_M, 1,68 GiB en Q6_K, 1,91 GiB en Q8_0 con mmproj Q8_0 y 2,07 GiB en Q8_0 con mmproj F16. La versión F16 completa ocupa 3,58 GiB. A esto se suma el uso de memoria de contexto y del runtime de llama.cpp.
- GPU recomendadas: al tamaño de pesos no se especifican GPU concretas; por tamaño, cualquier GPU con al menos 4 GB de VRAM puede alojar la versión Q4_K_M con margen para contexto (RTX 3050, RTX 4060, RTX 4090, A100, H100).
- Cabe en GPU de consumo: sí, en tarjetas con 2-4 GB de VRAM o más para las variantes Q3 a Q8. También puede ejecutarse en CPU, ya que el autor distribuye GGUF para llama.cpp.
- Opciones de despliegue: llama.cpp (b13852+); el Hub marca `endpoints_compatible` para los endpoints de Hugging Face. No se mencionan vLLM, TGI, Ollama ni LM Studio en la información disponible, aunque al ser GGUF deberían poder cargarse en las herramientas compatibles.
- Latencia y throughput: no disponibles. El autor indica un coste de 32 USD por 1M de evaluaciones con el 2B, sin detallar hardware ni tiempos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Rendimiento (Acc Avg 1-5) | Disponibilidad |
|---|---:|---|---|---:|---|
| Svera 2 (2B) | 2B | no disponible | LFM Open v1.0 | 64,41 (5/5) | GGUF y pesos |
| Svera 2 (490M) | 490M | no disponible | Apache 2.0 | 57,76 (4/4) | GGUF y pesos |
| Qwen3-VL-8B | 8B | no disponible | no disponible | 57,22 (3/5) | abierto |
| Qwen2.5-VL-7B | 7B | no disponible | no disponible | 53,82 (5/5) | abierto |
| LLaVA-Critic-7B | 7B | no disponible | no disponible | 51,93 (3/5) | abierto |
| Qwen2.5-VL-72B | 72B | no disponible | no disponible | 60,16 (5/5) | abierto |

Los datos de rendimiento provienen de la model card del autor. Como modelos alternativos de tamaño similar, la variante Svera 2 (490M) es la más directa; entre los modelos abiertos de evaluación multimodal, los más comparables por tarea son LLaVA-Critic-7B y los modelos Qwen-VL en funciones de juez, aunque son de mayor tamaño. No se dispone de comparativas con otros modelos de 2B en esta categoría.

## Limitaciones y advertencias

- Los benchmarks son autoinformados por el autor en una sola pasada y no han sido verificados de forma independiente; los números deben tomarse como indicativos.
- Sesgos conocidos: no disponibles; el autor mide MM-JudgeBias con 0,6931 para el 2B, pero no detalla qué sesgos específicos evalúa ni si se han corregido.
- Riesgo de alucinación: no disponible; al ser un modelo juez, las puntuaciones pueden ser sensibles a la cuantización (Q4_0 y Q3_K_M muestran cambios de umbral de 5 % y 7,24 % respectivamente frente a Q8_0).
- Contexto: no se especifica la longitud máxima; para entradas largas (muchas imágenes o texto extenso) hay que validar empíricamente el comportamiento.
- Idiomas: no disponibles.
- Licencia: LFM Open License v1.0, con restricciones específicas no detalladas en la información disponible; revisar el archivo LICENSE del repositorio antes de uso comercial. El modelo 490M es Apache 2.0, pero el 2B no.
- El uso de `Q4_K_M` (recomendada) implica un 3,80 % de cambios de umbral frente a Q8_0; para tareas sensibles al umbral de decisión (clasificación binaria) se recomienda Q8_0 o F16.
- El repositorio ocupa 11,7 GB porque incluye todas las variantes; no es necesario descargar el conjunto completo.
- La tarjeta no documenta soporte de tool calling, agentes ni contexto extendido; no asumir estas capacidades sin validación.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/kaushik-harsh-99/Svera2-2B-GGUF
- Pesos originales: https://huggingface.co/kaushik-harsh-99/Svera2-2B
- Variante 490M: https://huggingface.co/kaushik-harsh-99/Svera2-490M
- GGUF de 490M: https://huggingface.co/kaushik-harsh-99/Svera2-490M-GGUF
- Backbone declarado: LiquidAI/d1-2B (referencia en la model card, sin URL directa en la información disponible)
- No se han encontrado papers, blogs ni repositorios adicionales en la información disponible.
