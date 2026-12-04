# kjarni-ai/DeepSeek-R1-Distill-Llama-8B

## Resumen

DeepSeek-R1-Distill-Llama-8B es un modelo de lenguaje de 8.030.261.248 parámetros (aproximadamente 8B) derivado del proceso de destilación de DeepSeek-R1 sobre la arquitectura Llama. El repositorio analizado aquí pertenece al usuario kjarni-ai, que redistribuye los pesos en formato safetensors y GGUF bajo licencia Apache 2.0. El modelo original de DeepSeek busca transferir capacidades de razonamiento (cadena de pensamiento) a un modelo denso de tamaño medio, de forma que pueda ejecutarse en hardware asequible.

La relevancia de esta ficha radica en que el repositorio es una redistribución de un modelo conocido, no un entrenamiento nuevo: la model card del autor está prácticamente vacía ("Card in progress"), por lo que la mayor parte de los datos técnicos proceden del modelo base de DeepSeek y no de documentación propia del repositorio. Esto implica que cualquier dato no confirmado se marca explícitamente como no disponible.

El interés práctico es disponer de un modelo de 8B con capacidad de razonamiento explícito y licencia permisiva, apto para despliegue local en GPU de consumo. No obstante, al tratarse de un repositorio sin descargas ni validación comunitaria, conviene verificar la integridad de los pesos antes de usarlo en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso basado en Llama (derivado por destilación de DeepSeek-R1) |
| Parametros totales | 8.030.261.248 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | GGUF (incluye variante con imatrix); safetensors en precision original |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

La arquitectura es un transformer denso con la estructura de Llama, resultado de destilar el comportamiento de DeepSeek-R1 (un modelo de razonamiento de mayor tamaño) en un modelo base de 8B. La destilación busca que el modelo pequeño reproduzca trazas de razonamiento largas antes de emitir la respuesta final, empleando etiquetas think para delimitar el proceso interno. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO en este repositorio concreto.

El repositorio incluye una variante GGUF generada con imatrix, lo que sugiere un proceso de cuantización optimizado para preservar calidad en precisiones reducidas. El tamaño del repo (21,0 GB) es coherente con pesos en safetensors a precisión completa más las variantes GGUF. No hay innovaciones técnicas adicionales documentadas por el autor (decodificación especulativa, atención lineal, etc.); la model card está en construcción.

## Capacidades

- Generación de texto con razonamiento explícito paso a paso (etiquetas think) antes de la respuesta final.
- Razonamiento matemático y resolución de problemas de varios pasos, heredado del proceso de destilación de DeepSeek-R1.
- Generación y comprensión de código, incluyendo explicación de fragmentos y depuración.
- Soporte conversacional multi-turno (etiqueta "conversational" en el repositorio).
- Compatibilidad con endpoints (etiqueta "endpoints_compatible"), lo que facilita su integración en infraestructuras de inferencia tipo API.
- Capacidades multilingües: no confirmadas en la información disponible.
- Tool calling / function calling: no confirmado en la información disponible.
- Capacidades de agente y razonamiento multi-paso: previsible por el modo de razonamiento, pero no documentado por el autor.
- Visión y audio: no disponibles (modelo solo texto).

## Casos de uso

- Asistente de razonamiento local: desplegar el modelo en una estación de trabajo con una única GPU de consumo para resolver problemas de lógica y matemáticas mostrando la traza de pensamiento, útil para auditar el razonamiento.
- Generación de código en entornos con requisitos de privacidad: al caber en hardware modesto, permite ejecutar el modelo on-premise sin enviar código a servicios externos, con licencia Apache 2.0 compatible con uso comercial.
- Tutoría educativa de matemáticas: el modo de razonamiento paso a paso permite explicar la resolución de ejercicios, no solo dar la respuesta.
- Prototipado rápido de chatbots: la etiqueta "conversational" y la compatibilidad con endpoints permiten montar un servicio de chat en pocas horas sobre vLLM u Ollama.
- Automatización de análisis de documentos técnicos: con contexto suficiente (a confirmar), se puede usar para resumir y razonar sobre informes o especificaciones.
- Evaluación comparativa de modelos de razonamiento: como modelo de 8B con licencia permisiva, sirve de referencia en pipelines de benchmarking internos frente a modelos mayores.
- Filtrado y clasificación con justificación: pedir al modelo que razone el motivo de una clasificación antes de emitir la etiqueta, útil en moderación de contenido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del repositorio está en construcción y no incluye métricas. Los resultados del modelo base de DeepSeek no deben atribuirse automáticamente a esta redistribución sin verificación.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp16, aproximadamente 16 GB solo para pesos; en cuantización Q4_K_M, en torno a 5-6 GB; en Q8, alrededor de 9-10 GB.
- GPU recomendadas: A100 40 GB o H100 para fp16 con contexto largo; RTX 4090 (24 GB) para fp16 ajustado o Q8; RTX 3090/4080 para Q4/Q5.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más usando cuantizaciones Q4 o Q5 en GGUF.
- Opciones de despliegue: llama.cpp y Ollama para GGUF; vLLM y TGI para safetensors; también es compatible con endpoints según la etiqueta del repositorio.
- Latencia y throughput estimados: no disponibles; dependerán del hardware y la cuantización elegida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| DeepSeek-R1-Distill-Llama-8B (este repo) | 8,03B | no disponible | Apache 2.0 | Redistribución por kjarni-ai, safetensors y GGUF |
| DeepSeek-R1-Distill-Llama-8B (original) | 8,03B | no disponible | MIT (según el modelo base de DeepSeek) | Pesos oficiales del autor original |
| Llama 3.1 8B Instruct | 8,03B | 128K | Llama 3.1 Community License | Modelo generalista sin modo de razonamiento explícito |
| Qwen2.5 7B Instruct | 7,6B | 128K | Apache 2.0 | Alternativa permisiva de tamaño similar |

La comparación de rendimiento entre estos modelos no puede establecerse con los datos disponibles; se recomienda consultar los benchmarks oficiales de cada modelo base.

## Limitaciones y advertencias

- La model card está vacía ("Card in progress"): no hay documentación del autor sobre entrenamiento, datos o evaluación.
- El repositorio no tiene descargas ni likes, por lo que no existe validación comunitaria de la integridad de los pesos; verificar hashes antes de usar en producción.
- Riesgo de alucinación inherente a los modelos de 8B, especialmente en dominios especializados.
- El modo de razonamiento puede generar trazas largas que aumentan la latencia y el consumo de tokens; conviene limitar la longitud de la cadena de pensamiento.
- Idiomas soportados no confirmados; el rendimiento en castellano no está garantizado.
- Aunque la licencia es Apache 2.0, conviene revisar las condiciones del modelo base original de DeepSeek por si hubiera obligaciones adicionales de atribución.
- Longitud de contexto no documentada en este repositorio; no asumir 128K sin verificación.
- No confirmado soporte de tool calling ni de agentes; probar antes de diseñar arquitecturas que dependan de ello.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kjarni-ai/DeepSeek-R1-Distill-Llama-8B
- Modelo base original (DeepSeek-R1-Distill-Llama-8B): https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Llama-8B
- Repositorio de DeepSeek-R1: https://github.com/deepseek-ai/DeepSeek-R1
- Paper de DeepSeek-R1: https://arxiv.org/abs/2501.12948
