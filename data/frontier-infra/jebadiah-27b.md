# frontier-infra/jebadiah-27b

## Resumen

Jebadiah 27B es un modelo de decisión de estilo "System One" desarrollado por Frontier Infra. A diferencia de un modelo generativo al uso, no produce texto libre: recibe una pregunta tipada y devuelve una distribución de probabilidad sobre las etiquetas de las opciones en un único forward pass. Soporta tres tipos de pregunta: `choice` (elegir una entre N), `noul` (una afirmación sí/no devuelta como P(yes)) y `score` (situar un estado en una rúbrica ordenada).

El modelo se construye mediante un LoRA fusionado sobre `Qwen/Qwen3.8-27B` (revisión `1d4bf0f2`, checkpoint de chat con thinking desactivado). Es la receta de Jebadiah 9B v2 aplicada a una base distinta: más grande y de generación más reciente que Qwen3.5-9B, aunque el autor no ha medido cuánto del incremento corresponde a cada factor. Los pesos completos en bf16 están pensados para transformers y vLLM.

Es relevante porque ofrece una interfaz estable y tipada para tomar decisiones calibradas en lugar de generar texto que hay que parsear. Expone un endpoint compatible con TypeSafe `/v1/systemone`, de modo que un cliente Jev existente funciona cambiando únicamente la URL. Entrenado solo con datos públicos y publicado bajo licencia Apache 2.0. Esta ficha corresponde a una versión anterior; el propio autor recomienda v2.1 para trabajo nuevo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3.8-27B), LoRA fusionado; modo decisión con lectura de un logit por pregunta |
| Parámetros totales | 27.781.427.952 (27,78 B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible en este repo (pesos completos bf16); existen builds GGUF y MLX de otros tamaños de la familia |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (bf16), librería transformers |
| Modelo base | Qwen/Qwen3.8-27B (finetune) |
| Pipeline | image-text-to-text |
| Tamaño del repo | 55,6 GB |
| Fecha de creación | 2026-09-26 |
| Última actualización | 2026-10-16 |

## Arquitectura y entrenamiento

El modelo parte de un transformer decoder-only (Qwen3.8-27B) y se adapta mediante un LoRA que después se fusiona en los pesos base, dando como resultado un checkpoint estándar de transformers en bf16. La innovación no está en el backbone sino en la cabeza de decisión: en lugar de generar tokens, el modelo realiza un único forward pass por pregunta y lee el logit correspondiente a cada etiqueta de opción, devolviendo una probabilidad calibrada. Esto reduce la latencia y elimina la necesidad de parsear salidas.

Los datos de entrenamiento declarados son exclusivamente públicos: `LocalLLaMA/typed-decisions`, `nvidia/HelpSteer2` y `mteb/summeval`. No se especifican en la información disponible el número de tokens, la composición exacta del dataset ni si se aplicaron etapas de RLHF o DPO. El autor indica que la receta es idéntica a la de 9B v2 y que el único cambio es la base, sin haber aislado la contribución de tamaño frente a la de generación.

## Capacidades

- Decisión tipada con probabilidad calibrada: `choice` (una entre N opciones), `noul` (sí/no como P(yes)) y `score` (posición en una rúbrica ordenada).
- Clasificación multi-clase de alta cardinalidad: evaluado en Banking77 con 77 opciones.
- Puntuación de calidad y utilidad sobre rúbricas ordenadas (HelpSteer2 helpfulness).
- Respuesta a preguntas de dominio biomédico en formato sí/no (PubMedQA).
- Un solo forward pass por pregunta, sin generación autoregresiva.
- Compatibilidad con endpoint TypeSafe `/v1/systemone`, lo que permite sustituir un cliente Jev cambiando la URL.
- Integración como modelo estándar de transformers, ejecutable en vLLM y en runtimes locales.
- Capacidades multilingües: limitadas al inglés según la model card.
- No se documentan tool calling, uso de agentes ni modo thinking en la información disponible.

## Casos de uso

- Enrutamiento de tickets de soporte: dado un mensaje de cliente, el modelo devuelve una distribución sobre las 77 categorías de Banking77 y se selecciona la de mayor probabilidad; el score calibrado permite derivar a revisión humana cuando la confianza es baja.
- Triaje clínico documental: preguntas sí/no sobre literatura o informes (PubMedQA) para filtrar candidatos antes de una revisión experta, aprovechando el 90,0 de accuracy declarado en ese conjunto.
- Puntuación de calidad de respuestas generadas: usar el tipo `score` con HelpSteer2 para ordenar pares de respuestas de un modelo generativo y construir un reranker o un filtro de datos de entrenamiento.
- Moderación y verificación de políticas: formular cada política como una afirmación `noul` y obtener P(yes) por cada una en una sola pasada, lo que da una señal numérica auditable en lugar de texto libre.
- Clasificación de intención en asistentes de voz o chatbots: sustituir un clasificador BERT por un modelo de 27B cuando la cardinalidad de etiquetas es alta y se necesita contexto largo, manteniendo una latencia de un solo paso.
- Evaluación automática de pipelines de anotación: comparar las probabilidades del modelo con etiquetas humanas para detectar desacuerdos y priorizar la revisión de anotadores.
- Serving de baja latencia en producción: al requerir un único forward pass y no generar tokens, el coste por petición es predecible y adecuado para endpoints síncronos con SLA estricto.

## Benchmarks y rendimiento

Resultados declarados por el autor (`verified: false`), medidos con el bench de AINode, una lectura de logit por pregunta y el mismo prompt renderizado para todos los modelos. La métrica principal es accuracy (la etiqueta de mayor probabilidad coincide con la humana) y `decision_score_jevals`.

| Conjunto | Métrica | 27B | 9B v2 | 4B v2 |
|---|---|---:|---:|---:|
| Headline (macro sobre zero-shot públicos) | accuracy | 78,9 | 73,9 | 72,5 |
| Jevals PubMedQA (noul, 300) | accuracy | 90,0 | 90,3 | 88,7 |
| Jevals PubMedQA (noul) | decision_score_jevals | 70,4 | no disponible | no disponible |
| Jevals Banking77 (choice, 77 opciones, 300) | accuracy | 77,0 | 70,7 | 70,0 |
| Jevals Banking77 (choice) | decision_score_jevals | 68,4 | no disponible | no disponible |
| Jevals HelpSteer2 helpfulness (score, 300) | accuracy | 48,7 | 40,7 | 40,0 |
| Jevals HelpSteer2 helpfulness (score) | decision_score_jevals | 21,3 | no disponible | no disponible |
| Nimble public human-labelled subsets (13, macro) | accuracy | 78,6 | no disponible | no disponible |

Otros resultados citados en la model card:

| Evaluación | Resultado |
|---|---|
| Decision Index 0.2.1 (datos de 2026-09-28) | 54,67; puesto 5 de 70 modelos abiertos |
| Decision Index Full (datos de 2026-10-15) | 55,94 (frente a 44,91 del 9B) |
| JevBench v1.4.2 (231 ítems públicos, harness propio) | 0,866, igual que Jev 1.13.0 |

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos completos en bf16 suman unos 55,6 GB, por lo que se necesitan al menos 64 GB de memoria de GPU para cargar el modelo sin cuantizar.
- GPU recomendadas: A100 80 GB, H100 80 GB o configuraciones multi-GPU. Una RTX 4090 (24 GB) no puede alojar los pesos completos en bf16.
- GPU de consumo: no cabe en ninguna consumer GPU en bf16 con este repo. Para uso local el autor recomienda la build GGUF de 9B v2 o las builds MLX en Apple silicon.
- Opciones de despliegue: transformers, vLLM (recomendado para los pesos completos), llama.cpp, Ollama y LM Studio para las builds GGUF de la familia, y MLX en Apple silicon.
- Latencia y throughput: no disponibles en la información proporcionada. Al requerir un único forward pass por pregunta, el coste por petición es menor que el de un modelo generativo de tamaño comparable, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Headline (accuracy) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Jebadiah 27B | 27,78 B | no disponible | 78,9 | Apache 2.0 | Hugging Face, ModelScope |
| Jebadiah 9B v2 | no disponible | no disponible | 73,9 | no disponible | Hugging Face (GGUF, MLX, pesos completos) |
| Jebadiah 4B v2 | no disponible | no disponible | 72,5 | no disponible | Hugging Face (GGUF, MLX, pesos completos) |
| Qwen3.8-27B (base) | no disponible | no disponible | no disponible | no disponible | Hugging Face |

La comparación con clasificadores dedicados tipo BERT o con modelos generativos usados como clasificadores no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Esta ficha corresponde a una versión anterior: el autor recomienda explícitamente v2.1 para trabajo nuevo.
- El modelo solo está entrenado y evaluado en inglés; no se documenta soporte de otros idiomas.
- La longitud de contexto no está publicada, lo que impide planificar su uso con entradas largas.
- Los benchmarks del model-index están marcados como no verificados (`verified: false`) y proceden de evaluaciones del propio autor sobre conjuntos públicos, no del board oficial.
- El score bajo en HelpSteer2 helpfulness (48,7 de accuracy, 21,3 de decision score) sugiere que la puntuación sobre rúbricas ordenadas es la tarea más débil de las tres.
- Riesgo de alucinación no aplica en el sentido habitual (no genera texto), pero sí existe riesgo de calibración deficiente: una probabilidad alta no garantiza una decisión correcta fuera de la distribución de entrenamiento.
- Sesgos conocidos: no documentados en la información disponible; al entrenarse con datos públicos, puede heredar los sesgos de HelpSteer2 y de los conjuntos de Jevals.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3.8-27B, que no se detallan en la información disponible.
- El pipeline declarado es image-text-to-text, aunque las capacidades descritas y los benchmarks son exclusivamente de texto; no se documenta soporte real de visión.
- El endpoint `/v1/systemone` es específico de TypeSafe/Jev; integrarlo en otra infraestructura requiere adaptar el cliente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/frontier-infra/jebadiah-27b
- Sitio del proyecto: https://jebadiah.ai
- Repositorio de código: https://github.com/getainode/jebadiah
- Documentación para ejecución local: https://github.com/getainode/jebadiah/blob/main/docs/run-locally.md
- Detalles sobre JevBench: https://github.com/getainode/jebadiah#where-we-stand-on-jevbench
- Decision Index 0.2.1: https://huggingface.co/spaces/multimodalart/jev-decision-index
- Registro de la ejecución en Decision Index: https://huggingface.co/datasets/frontier-infra/jebadiah-decision-index-results/tree/main/runs/jebadiah-27b-1c0d794f
- Colección de la familia Jebadiah: https://huggingface.co/collections/frontier-infra/jebadiah-open-system-one-decision-models-6ab80765ddd3fa0b3eba5213
- Mirror en ModelScope: https://www.modelscope.ai/profile/JasonBrashear
- Jebadiah 9B v2: https://huggingface.co/frontier-infra/jebadiah-9b-v2
- Jebadiah 4B v2: https://huggingface.co/frontier-infra/jebadiah-4b-v2
- Jebadiah 9B v2 GGUF: https://huggingface.co/frontier-infra/jebadiah-9b-v2-1-GGUF
- Jebadiah 27B MLX: https://huggingface.co/frontier-infra/jebadiah-27b-MLX
- Jebadiah 9B v2 MLX: https://huggingface.co/frontier-infra/jebadiah-9b-v2-MLX
- Jebadiah 4B v2 MLX: https://huggingface.co/frontier-infra/jebadiah-4b-v2-MLX
- Playground en el navegador: https://huggingface.co/spaces/frontier-infra/jebadiah-playground
- LLM Engineer Toolkit: https://github.com/KalyanKS-NLP/llm-engineer-toolkit
- awesome-jev-tools: https://github.com/v-modal/awesome-jev-tools
