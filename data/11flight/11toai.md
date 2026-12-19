# 11Flight/11toAI

## Resumen

11toAI es un modelo de generacion de texto publicado por el usuario 11Flight en Hugging Face, con identificador `11Flight/11toAI`. Se distribuye en formato transformers y GGUF, lo que permite tanto su carga con la libreria `transformers` como su ejecucion en entornos de inferencia local optimizados (Ollama, llama.cpp y similares). El modelo se presenta como "uncensored" y "abliterated", es decir, con las capas de rechazo atenuadas o eliminadas mediante tecnicas de abliteration, y esta orientado a conversacion en espanol e ingles con enfasis declarado en ciberseguridad y aviacion.

La ficha del modelo no especifica la arquitectura base, el numero de parametros, la longitud de contexto ni la licencia concreta: la metadata de Hugging Face indica `license:other` pero no se detalla el texto de la licencia. Los tags apuntan a un ajuste fino (SFT) sobre datasets conversacionales y "uncensored", incluyendo `murdok1982/fsociety-dataset`, `2etatg/HacxGPT-Toxic`, `Quarted/Everything_Instruct_Multilingual` y `usamakenway/unified-uncensored-qwen-chatml-sft`. El ultimo de ellos sugiere el uso de plantillas ChatML, aunque no se confirma la familia base.

Su relevancia es limitada pero concreta: es un modelo pequeno orientado a edge-AI y despliegue local, con 336 descargas y 2 likes en el momento de la consulta, pensado para escenarios donde se requiere una politica de contenido permisiva y soporte bilingue espanol-ingles en dominios tecnicos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (transformer, familia base no especificada) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se distribuye en GGUF, cuantizaciones concretas no listadas) |
| Idiomas soportados | espanol e ingles (segun tags `es`, `en`) |
| Licencia | other (texto de licencia no disponible) |
| Formato de pesos | safetensors/transformers y GGUF |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo. Los tags indican que es un modelo de tipo transformer para generacion de texto, compatible con la libreria `transformers` y con pesos GGUF para inferencia cuantizada. No se especifica si emplea atencion estandar, atencion lineal, arquitectura hibrida o mecanismos MoE.

El entrenamiento se describe como un ajuste fino supervisado (SFT) sobre una mezcla de datasets conversacionales: `murdok1982/fsociety-dataset`, `2etatg/HacxGPT-Toxic`, `Quarted/Everything_Instruct_Multilingual` y `usamakenway/unified-uncensored-qwen-chatml-sft`. La presencia de este ultimo sugiere el uso de formato ChatML y posiblemente una base de la familia Qwen, aunque no se confirma. El modelo ha sido sometido a abliteration para reducir los mecanismos de rechazo, lo que explica las etiquetas `uncensored` y `abliterated`. No se documentan datos sobre numero de tokens de entrenamiento, composicion exacta del dataset ni uso de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en espanol e ingles.
- Razonamiento y respuesta a instrucciones en formato chat (compatible con plantillas tipo ChatML, segun los datasets empleados).
- Generacion de codigo y contenido tecnico, con enfasis declarado en ciberseguridad y aviacion.
- Politica de contenido permisiva (abliterated/uncensored), lo que permite respuestas sin filtros de rechazo en dominios sensibles.
- Compatible con endpoints de Hugging Face (`endpoints_compatible`).
- Despliegue en entornos edge-AI mediante GGUF.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Asistente tecnico de ciberseguridad en laboratorio: el modelo puede generar explicaciones sobre tecnicas de analisis, configuracion de herramientas y procedimientos de pentesting en un entorno controlado, aprovechando su politica de contenido permisiva y su enfasis declarado en ciberseguridad.
- Soporte bilingue espanol-ingles en atencion al usuario: al cubrir ambos idiomas, puede gestionar conversaciones tecnicas con usuarios hispanohablantes y angloparlantes sin necesidad de un modelo separado por idioma.
- Generacion de documentacion aeronautica: el tag de aviacion sugiere utilidad para redactar o resumir procedimientos y material tecnico del sector, aunque la ausencia de datos de evaluacion exige validacion humana.
- Prototipado rapido en local: al distribuirse en GGUF, puede ejecutarse en equipos de sobremesa o portatiles para pruebas de concepto de asistentes conversacionales sin depender de la nube.
- Investigacion sobre abliteration y alineacion: el modelo sirve como caso de estudio para analizar el efecto de eliminar mecanismos de rechazo en modelos conversacionales, comparando su comportamiento con la base original.
- Despliegue en entornos con restricciones de conectividad: su compatibilidad con Ollama y llama.cpp permite integrarlo en sistemas aislados (edge-AI) donde no se puede acceder a APIs externas.
- Generacion de contenido sin filtros para investigacion de seguridad: util para estudiar respuestas del modelo ante prompts adversarios y evaluar riesgos de uso indebido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible, al no conocerse el numero de parametros. Como referencia general, un modelo de 7B en GGUF Q4 requiere aproximadamente 4-5 GB de VRAM; uno de 3B, alrededor de 2-3 GB.
- GPU recomendadas: no disponible. La orientacion edge-AI y el formato GGUF sugieren compatibilidad con GPU de consumo (RTX 3060, RTX 4060, RTX 4090) y con CPU mediante llama.cpp u Ollama.
- Cabe en GPU de consumo: probablemente si, dado el tag `edge-ai` y la disponibilidad de GGUF, aunque no se confirma el tamano.
- Opciones de despliegue: transformers, llama.cpp, Ollama (tag explicito), y previsiblemente vLLM o TGI si los pesos safetensors son compatibles con la arquitectura base.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos suficientes (parametros, contexto, benchmarks) para establecer una comparativa rigurosa con alternativas concretas. Como referencia cualitativa, el modelo se situa en la categoria de ajustes finos "uncensored/abliterated" bilingues espanol-ingles para despliegue local, donde compiten otros modelos derivados de familias como Llama o Qwen con licencias permisivas; sin embargo, no se puede confirmar la familia base ni el rendimiento relativo.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| 11toAI | no disponible | no disponible | other | Hugging Face (transformers, GGUF) |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La abliteration y el etiquetado "uncensored" implican una reduccion deliberada de los mecanismos de rechazo, lo que incrementa el riesgo de generar contenido danino, sesgado o inapropiado sin advertencia.
- Riesgo de alucinacion no evaluado: no hay benchmarks publicados que midan fidelidad factual.
- La licencia es `other` sin texto disponible, por lo que no se puede confirmar si se permite uso comercial; es imprescindible consultar la model card original antes de usarlo en produccion.
- No se especifican la longitud de contexto ni los parametros, lo que impide estimar costes de despliegue y limites de memoria.
- El soporte multilingue se limita, segun los tags, a espanol e ingles; no hay evidencia de buen rendimiento en otros idiomas.
- El modelo tiene un uso muy bajo (336 descargas, 2 likes), por lo que carece de validacion comunitaria y de reportes de calidad en produccion.
- Los datasets de entrenamiento incluyen material toxico (`HacxGPT-Toxic`), lo que puede sesgar el estilo de las respuestas hacia tonos agresivos o inapropiados.
- No se documenta soporte de tool calling ni de agentes, lo que limita su integracion en pipelines automatizados complejos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/11Flight/11toAI
- Dataset `murdok1982/fsociety-dataset`: https://huggingface.co/datasets/murdok1982/fsociety-dataset
- Dataset `2etatg/HacxGPT-Toxic`: https://huggingface.co/datasets/2etatg/HacxGPT-Toxic
- Dataset `Quarted/Everything_Instruct_Multilingual`: https://huggingface.co/datasets/Quarted/Everything_Instruct_Multilingual
- Dataset `usamakenway/unified-uncensored-qwen-chatml-sft`: https://huggingface.co/datasets/usamakenway/unified-uncensored-qwen-chatml-sft
