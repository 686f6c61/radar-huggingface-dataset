# jbrashear/jebadiah-4b-v1

## Resumen

Jebadiah 4B v1 (Jeb) es un adaptador LoRA sobre el modelo base Qwen/Qwen3.5-4B-Base, desarrollado por Frontier Infra (publicado originalmente bajo el espacio de nombres `jbrashear`). No es un modelo generativo al uso: es un modelo de decisión de estilo "System One" que responde a preguntas tipadas devolviendo una probabilidad calibrada sobre las etiquetas de opción, en lugar de generar texto libre. Resuelve el problema de obtener decisiones estructuradas y calibradas (clasificación, verificación y puntuación ordinal) a partir de un LLM, sin necesidad de parsear salidas en lenguaje natural.

El adaptador se entrenó con el entrenador de AINode sobre datos exclusivamente públicos y se sirve mediante las rutas `/v1/decide` y `/v1/systemone` de AINode en cualquier GPU NVIDIA. Maneja tres tipos de pregunta: `choice` (elegir una entre N), `noul` (afirmación sí/no devuelta como P(sí)) y `score` (situar un estado en una rúbrica ordenada). Es relevante como pieza de infraestructura para pipelines que necesitan señales de decisión calibradas y tipadas en lugar de texto generado.

Esta versión v1 es un artefacto histórico: el propio autor recomienda usar versiones posteriores (v2, v2.1) para trabajo nuevo. El repositorio pesa 0,2 GB y contiene únicamente los pesos del adaptador, no el modelo base completo. El entrenamiento consistió en una época sobre 14.900 preguntas públicas, ejecutada en una H100 PCIe en 99 minutos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen/Qwen3.5-4B-Base (revision fijada `1001bb4d`) |
| Parametros totales | no disponible (adaptador LoRA; el base es de 4B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible para este adaptador (existen builds GGUF y MLX de otras versiones de la familia) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de bajo rango sobre el transformer denso Qwen/Qwen3.5-4B-Base, en su revisión `1001bb4d`. La innovación no está en la arquitectura del backbone, sino en la formulación de la tarea: en lugar de generar texto, el modelo produce una distribución de probabilidad sobre etiquetas de opción para tres tipos de pregunta (`choice`, `noul`, `score`). La calibración se aplica por tipo de pregunta mediante temperaturas ajustadas almacenadas en `temperatures.json`; la ruta de AINode las aplica desde la versión 0.5.32, y se puede solicitar la distribución sin temperar con `"calibration": "raw"`.

El entrenamiento usó una época sobre 14.900 preguntas públicas, en una sola H100 PCIe durante 99 minutos. Respecto a la v0, la v1 introduce dos cambios: las preguntas de tipo `score` se entrenan hacia un objetivo ordinal alrededor de la etiqueta humana, con la temperatura ajustada sobre ese objetivo, y el conjunto de datos incorpora dos fuentes con rúbricas humanas licenciadas (HelpSteer2 train y SummEval). Los datasets declarados incluyen LocalLLaMA/typed-decisions, nvidia/HelpSteer2 y mteb/summeval. No se detalla la composición exacta del dataset ni si hubo etapas de RLHF o DPO.

## Capacidades

- Decisión tipada `choice`: selección de una opción entre N, devolviendo probabilidad por etiqueta.
- Decisión tipada `noul`: verificación de afirmaciones sí/no, devuelta como P(sí).
- Decisión tipada `score`: puntuación ordinal sobre una rúbrica ordenada.
- Probabilidades calibradas por tipo de pregunta cuando se aplican las temperaturas incluidas.
- Salida estructurada apta para consumo programático, sin parseo de lenguaje natural.
- Servicio mediante las rutas `/v1/decide` y `/v1/systemone` de AINode en GPU NVIDIA.
- Capacidad multilingüe: limitada al inglés según la model card.
- No soporta tool calling, agentes ni razonamiento multi-paso: no es un modelo generativo conversacional.

## Casos de uso

- Moderación de contenido binaria: usar el tipo `noul` para obtener P(violación) por cada ítem y fijar umbrales calibrados, evitando el parseo de respuestas generadas.
- Enrutamiento de tickets de soporte: con el tipo `choice` sobre un conjunto cerrado de categorías (por ejemplo, las 77 de Banking77), el modelo devuelve la distribución de probabilidad por categoría para derivar el ticket al equipo adecuado.
- Verificación de afirmaciones en pipelines de RAG: evaluar con `noul` si un fragmento recuperado respalda una afirmación, y usar la probabilidad como señal de confianza antes de mostrarla al usuario.
- Puntuación de calidad de respuestas: con el tipo `score` sobre una rúbrica ordinal (entrenado con HelpSteer2), puntuar helpfulness de salidas generadas por otro modelo en un pipeline de evaluación automática.
- Filtrado previo en anotación humana: priorizar los ítems con mayor incertidumbre (probabilidad cercana a 0,5) para revisión manual, reduciendo el coste de etiquetado.
- Evaluación de resúmenes: puntuar resúmenes con la rúbrica ordinal aprendida de SummEval dentro de un sistema de control de calidad de resúmenes automáticos.
- Señal de decisión en sistemas de agentes: sustituir llamadas generativas costosas por una consulta de decisión de baja latencia cuando la tarea se reduce a elegir entre opciones predefinidas.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index de la model card (no verificados por un tercero):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| typed decisions (choice, noul, score) | Jevals suite 0.1.0, PubMedQA (noul) | accuracy | 86,7 |
| typed decisions (choice, noul, score) | Jevals suite 0.1.0, PubMedQA (noul) | decision_score_jevals | 59,0 |
| typed decisions (choice, noul, score) | Jevals suite 0.1.0, Banking77 (choice, 77-way) | accuracy | 68,3 |
| typed decisions (choice, noul, score) | Jevals suite 0.1.0, Banking77 (choice, 77-way) | decision_score_jevals | 55,6 |
| typed decisions (choice, noul, score) | Jevals suite 0.1.0, HelpSteer2 helpfulness (score) | decision_score_jevals | 9,2 |
| typed decisions (choice, noul, score) | Nimble public human-labelled subsets (13, macro accuracy) | accuracy | 75,9 |

El autor indica que el 4B no se ha ejecutado en JevBench v1.4.2 ni en el Decision Index. Los datos publicados para otras tallas de la familia (27B: 54,67 en Decision Index 0.2.1, 0,866 en JevBench v1.4.2; 9B v2: 0,818 en JevBench v1.4.2) no corresponden a este modelo.

## Requisitos de hardware

- VRAM estimada: no disponible de forma específica para este adaptador; requiere cargar el modelo base Qwen3.5-4B (aproximadamente 8 GB en fp16, estimación orientativa) más el adaptador LoRA de 0,2 GB.
- GPU recomendadas: cualquier GPU NVIDIA según la model card; el entrenamiento se realizó en una H100 PCIe.
- GPU de consumo: previsiblemente viable en tarjetas con 12-16 GB de VRAM o más para el base en fp16, aunque no hay cifras publicadas para este adaptador.
- Despliegue: transformers con PEFT; servicio mediante AINode (rutas `/v1/decide` y `/v1/systemone`). Para otras versiones de la familia existen builds GGUF (llama.cpp, Ollama, LM Studio) y MLX (Apple silicon), no para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de alternativas comparables en la información proporcionada. La comparación más directa es con otras versiones de la propia familia:

| Modelo | Parametros | Formato | Decision Index | JevBench v1.4.2 | Licencia |
|---|---|---|---|---|---|
| Jebadiah 4B v1 | 4B (LoRA) | safetensors (PEFT) | no ejecutado | no ejecutado | Apache 2.0 |
| Jebadiah 4B v2 | 4B (LoRA) | safetensors / MLX | no disponible | no disponible | no disponible |
| Jebadiah 9B v2 | 9B | GGUF / MLX | no disponible | 0,818 | no disponible |
| Jebadiah 27B | 27B | MLX | 54,67 | 0,866 | no disponible |

Comparación con modelos de clasificación dedicados (por ejemplo, encoders tipo BERT o DeBERTa ajustados): no disponible en la información proporcionada.

## Limitaciones y advertencias

- Versión obsoleta: el autor recomienda explícitamente usar v2.1 o v2 para trabajo nuevo; v1 se conserva como versión fija y no se actualiza.
- Solo inglés: no hay soporte multilingüe declarado.
- No es un modelo generativo: no produce texto, tool calling ni razonamiento multi-paso; usarlo fuera de las tres tareas tipadas no es adecuado.
- Resultados no verificados: todas las métricas del model-index están marcadas como `verified: false` y proceden del propio autor.
- Calibración dependiente de la ruta: las probabilidades solo están calibradas si se aplican las temperaturas de `temperatures.json`; un nodo AINode anterior a 0.5.32 devuelve la distribución sin temperar.
- Sesgos: no se documentan sesgos específicos en la información disponible; al entrenarse solo con datos públicos en inglés, hereda los sesgos de esas fuentes.
- Riesgo de alucinación: reducido por diseño al no generar texto, pero las probabilidades pueden ser erróneas o estar mal calibradas en dominios alejados de los datos de entrenamiento.
- Esquema de petición propio de AINode: no es el formato exacto de Jev, por lo que la integración requiere adaptar el cliente.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen3.5-4B-Base tiene sus propias condiciones que deben respetarse.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jbrashear/jebadiah-4b-v1
- Versión actual 4B v2: https://huggingface.co/frontier-infra/jebadiah-4b-v2
- GGUF 9B v2.1: https://huggingface.co/frontier-infra/jebadiah-9b-v2-1-GGUF
- GGUF 9B v2: https://huggingface.co/frontier-infra/jebadiah-9b-v2-GGUF
- MLX 27B: https://huggingface.co/frontier-infra/jebadiah-27b-MLX
- MLX 9B v2: https://huggingface.co/frontier-infra/jebadiah-9b-v2-MLX
- MLX 4B v2: https://huggingface.co/frontier-infra/jebadiah-4b-v2-MLX
- Version v0: https://huggingface.co/frontier-infra/jebadiah-4b-v0
- Playground: https://huggingface.co/spaces/frontier-infra/jebadiah-playground
- Decision Index 0.2.1: https://huggingface.co/spaces/multimodalart/jev-decision-index
- Registro de ejecución del Decision Index: https://huggingface.co/datasets/frontier-infra/jebadiah-decision-index-results/tree/main/runs/jebadiah-27b-1c0d794f
- Colección de la familia: https://huggingface.co/collections/frontier-infra/jebadiah-open-system-one-decision-models-6ab80765ddd3fa0b3eba5213
- Repositorio GitHub: https://github.com/getainode/jebadiah
- Sitio del proyecto: https://jebadiah.ai
- Espejo en ModelScope: https://www.modelscope.ai/profile/JasonBrashear
