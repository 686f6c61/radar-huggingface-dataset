# hiro0904/qwen3.5-0.8b-multihop-rag-followup-question-writer

## Resumen

`qwen3.5-0.8b-multihop-rag-followup-question-writer` es un modelo de lenguaje de 852.985.920 parámetros publicado por el usuario hiro0904 en Hugging Face. Se trata de un ajuste fino por SFT con LoRA (posteriormente fusionado en los pesos) sobre el modelo base Qwen/Qwen3.5-0.8B, y su propósito es muy específico: generar la segunda subpregunta de un pipeline de recuperación aumentada (RAG) multi-salto sobre Wikipedia en japonés.

El modelo no está pensado para uso general. Ocupa la posición C de una arquitectura de cuatro modelos encadenados: una pregunta original se descompone en una primera subpregunta (modelo A), se recuperan fragmentos, un modelo B extrae una respuesta puente, y este modelo C formula la segunda subpregunta a partir de la pregunta original y esa respuesta puente. La salida se emite como JSON estructurado, lo que facilita su integración en pipelines deterministas.

Su relevancia radica en su tamaño reducido (menos de mil millones de parámetros) y su especialización extrema, lo que lo hace adecuado para despliegues con recursos limitados dentro de sistemas RAG multi-salto en japonés. La licencia es Apache-2.0, heredada del modelo base, aunque los datos de entrenamiento derivan de JEMHopQA y de un conjunto de fragmentos de Wikipedia distribuido para una competición, ambos bajo CC BY-SA 4.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5), clase `Qwen3_5ForConditionalGeneration`; ajuste LoRA fusionado |
| Parametros totales | 852.985.920 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el ejemplo de despliegue usa `max_model_len=8192`) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | japones (ja) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo conserva la arquitectura del Qwen3.5-0.8B, un transformer denso de la familia Qwen3.5. Según la model card, la arquitectura es idéntica al modelo base y solo cambian los valores de los parámetros. El ajuste se realizó mediante SFT con LoRA sobre datos de segunda subpregunta construidos a partir de JEMHopQA mediante reglas deterministas; posteriormente el adaptador LoRA se fusionó en los pesos, por lo que no se requiere cargar ningún adaptador adicional.

Los datos de entrenamiento proceden de JEMHopQA (CC BY-SA 4.0), cuyas preguntas fueron descompuestas en subpreguntas y combinadas con fragmentos recuperados y reformateadas mediante reglas deterministas. También se empleó el conjunto de fragmentos de Wikipedia en japonés distribuido para la competición (CC BY-SA 4.0) como entradas del modelo y para la selección basada en reglas de las filas de entrenamiento. No se detalla el número de tokens de entrenamiento ni si hubo fases de RLHF o DPO.

## Capacidades

- Generación de texto especializada en la formulación de subpreguntas para pipelines RAG multi-salto.
- Salida estructurada en JSON, con un esquema definido en el `prompt.py` incluido en el repositorio.
- Comprensión de la pregunta original y de una respuesta puente para generar una segunda subpregunta coherente.
- Capacidad multilingüe limitada al japonés.
- No se ha documentado soporte de tool calling, function calling, agentes autónomos, visión, audio ni modo de razonamiento extendido (etiquetas think) en la información disponible.
- El pipeline declarado usa inferencia solo de texto, aunque la clase cargada sea `AutoModelForImageTextToText`.

## Casos de uso

- RAG multi-salto sobre Wikipedia en japonés: este modelo actúa como componente C del pipeline de cuatro modelos, formulando la segunda subpregunta a partir de la pregunta original y de la respuesta puente obtenida por el modelo B, lo que permite una segunda ronda de recuperación más precisa.
- Sistemas de pregunta-respuesta con descomposición de consultas: se integra en arquitecturas que dividen preguntas complejas en subpreguntas encadenadas, aprovechando su salida JSON para orquestar la siguiente recuperación.
- Despliegue en entornos con recursos limitados: con menos de mil millones de parámetros, puede ejecutarse en GPUs de gama media o incluso en CPU con cuantización, lo que lo hace adecuado para prototipos y entornos de investigación.
- Evaluación de pipelines RAG: sirve como componente reproducible en experimentos académicos sobre recuperación multi-salto, al estar entrenado con reglas deterministas sobre JEMHopQA.
- Generación de consultas intermedias en asistentes documentales japoneses: puede formular preguntas de seguimiento para refinar la búsqueda en bases documentales en japonés.
- Docencia y formación en RAG: su rol acotado y su tamaño lo convierten en un ejemplo didáctico para ilustrar la descomposición de preguntas en pipelines multi-modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 852.985.920 parámetros, en fp16 se requieren aproximadamente 1,7 GB de pesos, y en cuantizaciones de 8 o 4 bits el requisito se reduce notablemente.
- GPU recomendadas: no especificadas en la información proporcionada; por tamaño, cabría en GPUs consumer como RTX 3060, RTX 4060 o superiores.
- Cabe en GPU consumer: sí, por el tamaño del modelo, aunque no se confirma oficialmente.
- Opciones de despliegue: vLLM (el ejemplo de la model card usa `LLM` con `dtype="float16"` y `max_model_len=8192`) y transformers con `AutoModelForImageTextToText` y `AutoTokenizer`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| qwen3.5-0.8b-multihop-rag-followup-question-writer | 852.985.920 | no disponible | Apache-2.0 | Hugging Face |
| Qwen/Qwen3.5-0.8B (modelo base) | no disponible | no disponible | Apache-2.0 | Hugging Face |
| Alternativas especializadas en RAG multi-salto en japonés | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Modelo altamente especializado: la model card indica explícitamente que no está pensado para uso general y que solo genera respuestas cortas o JSON compacto.
- Idiomas: solo se declara japonés, por lo que su uso en castellano u otros idiomas no está soportado.
- Sesgos: no documentados, pero al entrenarse sobre Wikipedia en japonés y JEMHopQA puede heredar sesgos de esas fuentes.
- Riesgo de alucinación: no cuantificado; al ser un modelo pequeño y especializado, la generación de subpreguntas fuera de distribución puede degradarse.
- Restricciones de licencia: el modelo base es Apache-2.0, pero los datos derivados de JEMHopQA y del conjunto de Wikipedia están bajo CC BY-SA 4.0, cuyas condiciones de atribución y compartir igual deben respetarse.
- Contexto: no se especifica la longitud máxima de contexto soportada, aunque el ejemplo de vLLM usa 8192 tokens.
- Uso en producción: requiere integrarse en el pipeline de cuatro modelos para el que fue diseñado; su uso aislado no está validado.

## Enlaces

- Hugging Face: https://huggingface.co/hiro0904/qwen3.5-0.8b-multihop-rag-followup-question-writer
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- JEMHopQA: https://github.com/aiishii/JEMHopQA
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
