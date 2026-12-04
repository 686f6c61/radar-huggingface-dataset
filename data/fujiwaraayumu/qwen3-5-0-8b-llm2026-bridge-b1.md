# FujiwaraAyumu/qwen3.5-0.8b-llm2026-bridge-b1

## Resumen

qwen3.5-0.8b-llm2026-bridge-b1 es un modelo de lenguaje de aproximadamente 873 millones de parámetros, desarrollado por FujiwaraAyumu como parte del proyecto de fin de curso "LLM講座2 2026". Se trata de un ajuste fino supervisado (SFT) sobre el modelo de respuesta qwen3.5-0.8b-llm2026-sft-v4, que a su vez deriva de Qwen/Qwen3.5-0.8B. No es un modelo de propósito general, sino un componente especializado de un pipeline RAG de dos etapas sobre Wikipedia en japonés.

Su función concreta es actuar como modelo de "puente" (bridge) en la fase de recuperación: recibe la primera pregunta de una consulta de dos saltos y los seis fragmentos recuperados, y devuelve en JSON el nombre de la entidad intermedia tal como aparece literalmente en uno de esos fragmentos, junto con su chunk_id. Ese resultado se usa únicamente para construir la consulta de búsqueda de la segunda etapa, no para generar la respuesta final.

La relevancia del modelo es, por tanto, acotada y experimental: demuestra una estrategia de descomposición de consultas multi-salto mediante extracción literal de entidades sobre un corpus japonés, con licencia Apache-2.0 y un tamaño que permite ejecución en hardware modesto. El repositorio tiene 23 descargas y ningún "like" en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3.5), 24 capas |
| Parametros totales | 873.438.784 |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors sin cuantizar) |
| Idiomas soportados | japonés (ja) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo conserva la arquitectura del Qwen3.5-0.8B original: un transformer decoder-only de 24 capas con normalización final, embeddings de vocabulario compartidos con la capa de salida y pesos MTP (multi-token prediction). El ajuste no modifica la estructura, el config, el tokenizer ni el chat template; únicamente se entrenaron las 24 capas del modelo y la normalización final, es decir, un SFT sobre todos los parámetros (sin LoRA), dejando intactos los embeddings, la cabeza de salida y los pesos MTP.

El entrenamiento se realizó sobre 416 filas con una tasa de aprendizaje de 1e-05, una época y actualizaciones cada 16 filas, calculando la pérdida solo sobre la parte de salida. Los datos se construyeron de forma mecánica a partir de tres fuentes: cl-nagoya/auto-wiki-qa (combinando preguntas de un artículo con relaciones extraídas por patrones de texto fijos y emparejando pares de preguntas en consultas multi-salto), y JEMHopQA (preguntas composicionales del split de train cuyos dos hechos de derivación enlazan). En todos los casos, la primera pregunta se buscaba sobre la colección de fragmentos de Wikipedia japonesa y se tomaba como objetivo el nombre de la entidad intermedia tal como aparecía literalmente en uno de los seis mejores fragmentos, junto con su chunk_id, en formato JSON. No se usaron ejemplos fijos ni respuestas escritas a mano.

## Capacidades

- Extracción literal de entidades intermedias a partir de una pregunta y seis fragmentos de contexto, devolviendo JSON con los campos answer y chunk_id.
- Formulación implícita de la consulta de la segunda etapa de un pipeline RAG multi-salto (uso previsto por el autor).
- Comprensión lectora en japonés sobre fragmentos de Wikipedia.
- Seguimiento de un formato de salida JSON estricto definido en el prompt de la tarea.
- No se documentan capacidades de tool calling, function calling, agentes autónomos, visión, audio ni modo de razonamiento explícito.
- Capacidad multilingüe limitada al japonés según la metadata del modelo.

## Casos de uso

- Descomposición de consultas multi-salto en RAG: el modelo recibe la primera pregunta y los fragmentos recuperados y devuelve la entidad intermedia que permite lanzar la segunda búsqueda; es exactamente el escenario para el que fue entrenado.
- Recuperación encadenada sobre Wikipedia japonesa: integrado como paso intermedio entre dos recuperadores, permite resolver preguntas del tipo "¿quién dirigió la película protagonizada por X?" extrayendo el nombre del actor desde los fragmentos.
- Anclaje de respuestas a pasajes concretos: al devolver el chunk_id junto con la entidad, facilita la trazabilidad de la cadena de recuperación y la depuración del pipeline.
- Evaluación de pipelines RAG educativos: sirve como componente reproducible en prácticas y cursos sobre recuperación multi-etapa, dado su tamaño reducido y licencia permisiva.
- Prototipado de sistemas de preguntas y respuestas sobre corpus japoneses con recursos limitados: sus 873 millones de parámetros permiten desplegarlo en una sola GPU de gama media.
- Generación de consultas de búsqueda intermedias en motores documentales internos en japonés, siempre que el formato de los fragmentos se asemeje al de Wikipedia.
- Filtrado y selección de pasajes relevantes: el par answer/chunk_id puede usarse para priorizar fragmentos en la segunda etapa de recuperación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,8 GB en fp16 (873 M de parámetros) y en torno a 0,5-1 GB con cuantización de 4 bits, aunque no se publican pesos cuantizados.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp16; tarjetas como RTX 3060, RTX 4060, RTX 4090, A100 o H100 son suficientes y sobradas.
- Cabe en GPU de consumo: sí, en la práctica totalidad de GPUs consumer modernas con 4 GB o más.
- Opciones de despliegue: transformers con safetensors como vía directa; llama.cpp, Ollama o vLLM requerirían conversión o soporte específico de la arquitectura Qwen3.5, no confirmado en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| qwen3.5-0.8b-llm2026-bridge-b1 | 873 M | no disponible | Apache-2.0 | Extracción de entidad puente para RAG japonés |
| Qwen/Qwen3.5-0.8B | no disponible | no disponible | Apache-2.0 | Modelo base de propósito general |
| qwen3.5-0.8b-llm2026-sft-v4 | no disponible | no disponible | no disponible | Modelo de respuesta del mismo proyecto, base directa de este ajuste |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Modelo altamente especializado: fuera de la tarea de extracción de entidad intermedia con seis fragmentos, su comportamiento no está validado y probablemente degrade.
- Entrenado únicamente en japonés; no se garantiza un funcionamiento correcto en otros idiomas.
- Depende de que la entidad buscada aparezca literalmente en uno de los seis fragmentos recuperados; si no está presente, el formato de salida puede romperse o producir contenido inventado.
- Riesgo de alucinación en el campo answer si el contexto no contiene la cadena exacta esperada, aunque el diseño de la tarea mitiga parcialmente este riesgo al exigir coincidencia literal.
- Entrenamiento con solo 416 filas y una época: cobertura limitada de tipos de relación y de dominios de Wikipedia.
- No debe usarse como generador de respuestas finales; su salida está pensada solo para construir la siguiente consulta de búsqueda.
- Los datos de entrenamiento derivan de cl-nagoya/auto-wiki-qa y JEMHopQA, ambos bajo CC BY-SA 4.0, y de Wikipedia japonesa bajo la misma licencia; conviene revisar las obligaciones de atribución y compartir-igual si se redistribuyen derivados de esos datos, aunque los pesos se publican como Apache-2.0.
- Sin datos publicados de benchmarks, contexto máximo ni evaluación independiente; su uso en producción requeriría una validación propia.
- Repositorio con muy poca adopción (23 descargas, 0 likes) y actualizado una sola vez, lo que limita el soporte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FujiwaraAyumu/qwen3.5-0.8b-llm2026-bridge-b1
- Modelo base del ajuste: https://huggingface.co/FujiwaraAyumu/qwen3.5-0.8b-llm2026-sft-v4
- Modelo original Qwen3.5-0.8B: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Dataset cl-nagoya/auto-wiki-qa: https://huggingface.co/datasets/cl-nagoya/auto-wiki-qa
- Dataset JEMHopQA: https://github.com/aiishii/JEMHopQA
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
