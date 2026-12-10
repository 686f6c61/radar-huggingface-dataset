# HumanjavaEnterprises/GLM-4-9B-Cooking-Assistant-GGUF

## Resumen

GLM-4-9B Cooking Assistant es un ajuste fino no oficial del modelo GLM-4-9B-0414 de Zhipu AI, desarrollado por Humanjava Enterprises y orientado específicamente a tareas culinarias. El modelo está diseñado para leer recetas proporcionadas por el usuario y responder preguntas sobre ellas, con un énfasis explícito en la abstención: cuando no dispone de la receta, pide que se la faciliten en lugar de inventar detalles. Esta distribución GGUF está pensada para su uso con llama.cpp, Ollama y LM Studio.

El modelo parte de la arquitectura transformer densa de GLM-4-9B (9.400.279.040 parámetros) y se entrena en dos fases: una primera de ajuste supervisado sobre un conjunto de datos de recetas y escalado de recetas con aritmética verificada por código, seguida de una etapa de preferencias (DPO) sobre pares generados por el propio modelo. La versión v2 (28 de noviembre de 2026) mejora respecto a v1 en el escalado de recetas con números impares de huevos y en el ajuste de especias.

La relevancia de este modelo radica en su enfoque medible de la abstención y la procedencia: el autor publica métricas de invención de detalles (11,3 % sin receta mostrada, frente al 41,1 % del modelo base) evaluadas con un panel de tres jueces abiertos externos a las familias Qwen y GLM. Está disponible en 26 idiomas de entrenamiento y 21 de evaluación, con licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (GLM-4-9B-0414) |
| Parametros totales | 9.400.279.040 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M, Q6_K, Q8_0 (archivos GGUF publicados) |
| Idiomas soportados | en, es, pt, it, fr, nl, de, ru, bn, id, fa, ja, pl, sv, vi, tl, he, ml, tr, zh, ms, th, fi, ar, ta, hi (26 en entrenamiento, 21 evaluados) |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp, Ollama, LM Studio); safetensors en el repo del modelo base completo |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del GLM-4-9B-0414 de Zhipu AI, un transformer denso de 9.400 millones de parámetros. El entrenamiento de v2 parte de los pesos crudos del modelo base y aplica la receta de v1 más un paquete de escalado de recetas (escalado hacia arriba y hacia abajo con aritmética verificada por código) y ejemplos emparejados. Posteriormente se aplica una etapa de preferencias (DPO) sobre todos los pares de v1 más pares muestreados del propio modelo en preguntas sin receta.

La innovación principal no es arquitectónica sino de comportamiento: el modelo está entrenado para abstenerse cuando no se le proporciona una receta, en lugar de generar detalles plausibles pero inventados. El autor verifica además la ausencia de memorización: sobre 1.000 documentos de entrenamiento con licencia CC BY-SA, probados de 12.000 formas con decodificación greedy, el ROUGE-L es de 0,155 frente a 0,161 del modelo base, sin coincidencias de 50 tokens y con una superposición máxima de 89 caracteres, idéntica a la del base.

## Capacidades

- Generación de texto conversacional especializada en cocina y recetas.
- Lectura y comprensión de recetas proporcionadas por el usuario (pegadas en el prompt o recuperadas por la aplicación).
- Abstención calibrada: pide la receta en lugar de inventar detalles cuando no la tiene.
- Escalado de recetas hacia arriba y hacia abajo, con manejo sensato de números impares de huevos y ajuste cauteloso de especias y picante.
- Respuesta a preguntas generales de cocina, aunque con rendimiento cercano al del modelo base (51,2 % de respuestas correctas en la evaluación).
- Capacidades multilingües en 26 idiomas de entrenamiento.
- Soporte de tool calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo thinking, visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Asistente de cocina en aplicaciones de recetas: el modelo lee la receta que la aplicación le pasa y responde preguntas sobre sustituciones, tiempos y temperaturas, pidiendo la receta cuando no la tiene en lugar de improvisar.
- Escalado de recetas para catering o cocina doméstica: ajusta cantidades hacia arriba o hacia abajo, con especial cuidado en huevos y especias, un punto donde v2 mejora claramente a v1 (13 de 13 casos de huevos impares frente a 1 de 13).
- Chatbot de atención al cliente para tiendas de alimentación: gestiona conversaciones multi-turno sobre productos y preparación, con abstención ante preguntas que requieran una receta concreta no proporcionada.
- Integración en asistentes de voz o domésticos: al distribuirse en GGUF, puede ejecutarse en local con llama.cpp u Ollama, lo que permite despliegue en dispositivos sin conexión.
- Generación de fichas y resúmenes de recetas: a partir de un texto de receta pegado, el modelo puede reformatearlo, resumirlo o responder preguntas concretas sobre ingredientes y pasos.
- Evaluación de sistemas RAG culinarios: el modelo sirve como componente de respuesta en pipelines de recuperación aumentada, donde la abstención calibrada reduce las alucinaciones cuando la recuperación falla.
- Docencia y formación culinaria: responde dudas de estudiantes siempre que se le facilite la receta de referencia, con un comportamiento medido de invención del 11,3 % sin receta.

## Benchmarks y rendimiento

El autor publica evaluaciones sobre 682 preguntas con un panel de tres jueces abiertos (gpt-oss-120b, Seed-OSS-36B-Instruct y Mistral-Small-3.2-24B), con acuerdo de 2 de 3 y comprobación de reglas.

| 2 de 3 jueces | GLM-4-9B-0414 base | v1 (reevaluado) | v2 |
|---|---|---|---|
| Inventa detalles sin receta mostrada (300) | 41,1 % | 12,0 % | 11,3 % |
| Correcto con receta mostrada (290) | 81,7 % | 94,1 % | 93,1 % |
| Correcto en preguntas generales (82) | 51,2 % | 45,1 % | 51,2 % |

Las diferencias entre v1 y v2 no son estadísticamente significativas (McNemar p = 0,86 / 0,58 / 0,30). Frente al modelo base, la reducción de invención y la mejora con receta mostrada son significativas (p < 0,001).

Prueba de escalado de recetas (40 recetas retenidas, jueces gpt-oss-120b, Granite-4.2-30B y OLMo-3.1-32B, mayoría):

| Métrica | v1 | v2 |
|---|---|---|
| Aritmética correcta (de 40) | 32 | 29 |
| Huevos impares tratados sensatamente (de 13) | 1 | 13 |
| Especias y picante escalados con cautela (de 15) | 0 | 6 |
| Bueno o parcialmente bueno en conjunto (de 40) | 36 | 36 |

Cuantización (v2, mismas 682 preguntas; precisión completa vía vLLM, cuantizados vía llama.cpp):

| Métrica | Q4_K_M | Q6_K | Q8_0 |
|---|---|---|---|
| Inventa sin receta, 2 de 3 (precisión completa) | 9,3 % (11,0 %) | 12,7 % (10,7 %) | 9,7 % (11,7 %) |
| Correcto con receta, 2 de 3 (precisión completa) | 92,8 % (93,1 %) | 92,8 % (93,1 %) | 92,8 % (92,8 %) |
| Preguntas generales, 2 de 3 (precisión completa) | 50,0 % (51,2 %) | 51,2 % (51,2 %) | 54,9 % (51,2 %) |
| McNemar p, cuant vs precisión completa | 0,36 / 1 / 1 | 0,21 / 1 / 1 | 0,18 / 1 / 0,25 |

Ningún archivo cuantizado difiere significativamente de la precisión completa (p mínimo = 0,18).

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5,5-6 GB para Q4_K_M, 7,5-8 GB para Q6_K y 9,5-10 GB para Q8_0, considerando un modelo de 9.400 millones de parámetros más overhead de contexto.
- GPU recomendadas: RTX 4090 (24 GB) para Q8_0 con contexto amplio; RTX 4070 Ti / 4080 (12-16 GB) para Q4_K_M y Q6_K; A100 y H100 para despliegue de alta concurrencia con precisión completa vía vLLM.
- Cabe en GPU de consumo: sí, en tarjetas con al menos 8 GB de VRAM para Q4_K_M y 10-12 GB para Q8_0.
- Opciones de despliegue: llama.cpp, Ollama (`ollama run vveerrgg/glm-4-9b-cooking-assistant`), LM Studio y vLLM con los safetensors de precisión completa.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Invención sin receta | Correcto con receta | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| GLM-4-9B Cooking Assistant v2 | 9,4 B | no disponible | 11,3 % | 93,1 % | MIT | GGUF y safetensors |
| GLM-4-9B-0414 base | 9,4 B | no disponible | 41,1 % | 81,7 % | no disponible | safetensors |
| Qwen3-8B Cooking Assistant | 8 B (aprox.) | no disponible | no disponible | no disponible | no disponible | GGUF |
| EuroLLM-9B Cooking Assistant | 9 B (aprox.) | no disponible | no disponible | no disponible | no disponible | GGUF |
| Olmo-3-7B Cooking Assistant | 7 B (aprox.) | no disponible | no disponible | no disponible | no disponible | GGUF |

Los tres modelos de la familia Cooking Assistant comparten metodología y panel de jueces propio, pero sus métricas no se detallan en la información disponible para esta ficha.

## Limitaciones y advertencias

- Es un ajuste fino no oficial: no está hecho ni respaldado por Zhipu AI / Z.ai.
- La tasa de invención sin receta es del 11,3 %, no cero; en producción conviene recuperar la receta y pasarla en el prompt.
- El rendimiento en preguntas generales de cocina (51,2 %) es similar al del modelo base y notablemente inferior al rendimiento con receta mostrada (93,1 %).
- La prueba de escalado de recetas es pequeña (40 recetas) y las diferencias menores de ±3 no son significativas; solo las filas de huevos y especias quedan fuera del ruido.
- La longitud de contexto no se especifica en la información disponible.
- El modelo está entrenado en 26 idiomas pero evaluado en 21; el rendimiento en los idiomas no evaluados no está verificado.
- Licencia MIT: permite uso comercial, pero al derivar de GLM-4-9B-0414 conviene revisar las condiciones del modelo base.
- Riesgo de alucinación en preguntas que requieran datos no presentes en la receta proporcionada, aunque el entrenamiento de abstención lo mitiga parcialmente.
- Sesgos conocidos: no disponible en la información proporcionada.

## Enlaces

- Modelo GGUF: https://huggingface.co/HumanjavaEnterprises/GLM-4-9B-Cooking-Assistant-GGUF
- Modelo de precisión completa (safetensors): https://huggingface.co/HumanjavaEnterprises/GLM-4-9B-Cooking-Assistant
- Variante Qwen3-8B: https://huggingface.co/HumanjavaEnterprises/Qwen3-8B-Cooking-Assistant-GGUF
- Variante EuroLLM-9B: https://huggingface.co/HumanjavaEnterprises/EuroLLM-9B-Cooking-Assistant-GGUF
- Variante Olmo-3-7B: https://huggingface.co/HumanjavaEnterprises/Olmo-3-7B-Cooking-Assistant-GGUF
- Dataset de evaluación: https://huggingface.co/datasets/HumanjavaEnterprises/cooking-assistant-eval
