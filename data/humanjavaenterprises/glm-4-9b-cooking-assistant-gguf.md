# HumanjavaEnterprises/GLM-4-9B-Cooking-Assistant-GGUF

## Resumen

GLM-4-9B Cooking Assistant es un ajuste fino no oficial del modelo GLM-4-9B-0414 de Zhipu AI, desarrollado por Humanjava Enterprises y especializado en asistencia culinaria. Su característica diferencial no es tanto cocinar como **no inventar**: cuando el usuario pregunta por una receta que no se le ha proporcionado, el modelo tiende a pedirla en lugar de alucinar ingredientes o proporciones. Según la model card, en preguntas que requieren una receta no mostrada, la versión v2 inventa detalles solo el 11,3 % de las veces, frente al 41,1 % del GLM-4-9B-0414 base.

El modelo parte de la arquitectura transformer densa de GLM-4-9B (9.400.279.040 parámetros) y se distribuye en formato GGUF para llama.cpp, Ollama y LM Studio, con pesos de precisión completa en safetensors en un repositorio hermano. Ha sido entrenado sobre 26 idiomas y evaluado en 21, e incluye una etapa de preferencias (DPO) orientada a la abstención y a la fidelidad a la receta mostrada.

La versión v2 (28 de noviembre de 2026) añade un paquete de escalado de recetas con aritmética verificada por código, mejorando de forma clara el manejo de recuentos impares de huevos y el escalado prudente de especias, aunque sin diferencias estadísticamente significativas frente a v1 en invención, lectura de recetas mostradas y preguntas generales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia GLM-4, base GLM-4-9B-0414) |
| Parametros totales | 9.400.279.040 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M, Q6_K, Q8_0 (GGUF); pesos completos en safetensors |
| Idiomas soportados | 26 idiomas de entrenamiento (en, es, pt, it, fr, nl, de, ru, bn, id, fa, ja, pl, sv, vi, tl, he, ml, tr, zh, ms, th, fi, ar, ta, hi); evaluado en 21 |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp, Ollama, LM Studio); safetensors en el repo de precisión completa |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del GLM-4-9B-0414, un transformer denso de aproximadamente 9,4 mil millones de parámetros. El entrenamiento de v2 parte de los pesos crudos del modelo base y aplica la receta de v1 más un paquete específico de escalado de recetas (subir y bajar cantidades, con aritmética comprobada por código) y ejemplos emparejados. Posteriormente se aplica una etapa de preferencias (DPO) sobre todos los pares de v1 más pares muestreados del propio modelo en preguntas sin receta.

La innovación principal no es arquitectónica sino de comportamiento: el ajuste está orientado a la abstención y a la procedencia. El modelo no memoriza recetas; cuando se le proporciona una, la lee y responde a partir de ella, y cuando no la tiene, pide que se la faciliten. La model card reporta una prueba de memorización sobre 1.000 documentos de entrenamiento CC BY-SA sondeados de 12.000 formas con decodificación greedy: ROUGE-L de 0,155 frente a 0,161 del base, sin coincidencias de 50 tokens y con una superposición máxima de 89 caracteres, idéntica a la del modelo base.

## Capacidades

- Generación de texto conversacional en 26 idiomas de entrenamiento.
- Lectura y seguimiento de recetas proporcionadas por el usuario o por la aplicación (pegadas en el prompt o recuperadas por RAG).
- Abstención controlada: pide la receta en lugar de inventar detalles cuando no dispone de ella.
- Escalado de recetas hacia arriba y hacia abajo, con manejo sensato de recuentos impares de huevos y escalado prudente de especias y picante (mejora principal de v2).
- Respuesta a preguntas generales de cocina que no requieren una receta concreta.
- Conversación multi-turno (pipeline conversacional).
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión ni audio en la información disponible.

## Casos de uso

- Asistente culinario en producción con RAG: la aplicación recupera la receta de una base de datos y la inserta en el prompt; el modelo la lee y responde preguntas sobre ella sin inventar ingredientes ni proporciones.
- Chatbot de cocina con abstención: al recibir preguntas sobre recetas no disponibles, el modelo pide los datos en lugar de alucinar, lo que reduce el riesgo reputacional en atención al cliente.
- Reescalado de recetas para distintos comensales: el usuario indica el número de raciones y el modelo ajusta cantidades, con especial cuidado en huevos y especias, adecuado para apps de planificación de menús.
- Asistencia en electrodomésticos de cocina conectados: integrado vía llama.cpp u Ollama en un dispositivo local, responde consultas sobre la receta cargada por el usuario sin depender de la nube.
- Despliegue multilingüe: con 26 idiomas de entrenamiento, puede servir a usuarios en inglés, español, portugués, árabe, hindi, japonés o chino con el mismo binario GGUF.
- Evaluación y auditoría de fidelidad: el conjunto de evaluación público (cooking-assistant-eval) y el comportamiento de abstención lo hacen útil como referencia para medir alucinación en dominios acotados.
- Prototipado local en portátil: las cuantizaciones Q4_K_M y Q6_K permiten ejecutar el modelo en hardware de consumo mediante Ollama o LM Studio.

## Benchmarks y rendimiento

Evaluación con tres jueces abiertos externos a las familias Qwen y GLM (gpt-oss-120b, Seed-OSS-36B-Instruct y Mistral-Small-3.2-24B), con acuerdo de 2 de 3, sobre 682 preguntas:

| Metrica (2 de 3 jueces) | GLM-4-9B-0414 base | v1 (reevaluado) | v2 |
|---|---|---|---|
| Inventa detalles sin receta mostrada (300) | 41,1 % | 12,0 % | 11,3 % |
| Correcto con receta mostrada (290) | 81,7 % | 94,1 % | 93,1 % |
| Correcto en preguntas generales (82) | 51,2 % | 45,1 % | 51,2 % |

Las diferencias v1 frente a v2 no son estadísticamente significativas (McNemar p = 0,86 / 0,58 / 0,30). Frente al base, la reducción de invención y la mejora con receta mostrada son significativas (p < 0,001).

Prueba de escalado de recetas (40 recetas fijas fuera de entrenamiento; jueces gpt-oss-120b, Granite-4.2-30B y OLMo-3.1-32B, mayoría):

| Metrica | v1 | v2 |
|---|---|---|
| Aritmética correcta (de 40) | 32 | 29 |
| Recuentos impares de huevos bien tratados (de 13) | 1 | 13 |
| Especias y picante escalados con cautela (de 15) | 0 | 6 |
| Bueno o parcialmente bueno en conjunto (de 40) | 36 | 36 |

La sonda es pequeña: las repeticiones del mismo build mueven cada columna unos ±3, por lo que las diferencias pequeñas no son concluyentes; las filas de huevos y especias quedan fuera de ese margen.

Cuantizaciones frente a precisión completa (mismas 682 preguntas y panel):

| Metrica | Q4_K_M | Q6_K | Q8_0 |
|---|---|---|---|
| Inventa sin receta (precisión completa entre paréntesis) | 9,3 % (11,0 %) | 12,7 % (10,7 %) | 9,7 % (11,7 %) |
| Correcto con receta mostrada | 92,8 % (93,1 %) | 92,8 % (93,1 %) | 92,8 % (92,8 %) |
| Preguntas generales | 50,0 % (51,2 %) | 51,2 % (51,2 %) | 54,9 % (51,2 %) |
| McNemar p (inventa / receta / general) | 0,36 / 1 / 1 | 0,21 / 1 / 1 | 0,18 / 1 / 0,25 |

Ninguna cuantización difiere de forma significativa de la precisión completa (p mínimo = 0,18).

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita en la información proporcionada. Como referencia orientativa por tamaño (9,4 mil millones de parámetros), una cuantización Q4_K_M ocuparía del orden de 5-6 GB, Q6_K en torno a 7-8 GB y Q8_0 alrededor de 10 GB, sin contar el contexto; estos valores son estimaciones por tamaño y no cifras publicadas por el autor.
- GPU recomendadas: no especificadas por el autor. El repositorio pesa 86,5 GB e incluye varias cuantizaciones.
- GPU de consumo: las cuantizaciones Q4_K_M y Q6_K son compatibles con tarjetas de consumo de gama media-alta con VRAM suficiente; el modelo está pensado para llama.cpp, Ollama y LM Studio.
- Opciones de despliegue: llama.cpp, Ollama (`ollama run vveerrgg/glm-4-9b-cooking-assistant`), LM Studio y vLLM con los safetensors de precisión completa.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

La familia Cooking Assistant del mismo autor ofrece la misma receta sobre otras bases:

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLM-4-9B Cooking Assistant (este) | 9,4 B | no disponible | Asistente culinario con abstención | MIT | GGUF + safetensors |
| Qwen3-8B Cooking Assistant | ~8 B | no disponible | Asistente culinario con abstención | no disponible en la información | GGUF + safetensors |
| EuroLLM-9B Cooking Assistant | ~9 B | no disponible | Asistente culinario con abstención | no disponible en la información | GGUF |
| Olmo-3-7B Cooking Assistant | ~7 B | no disponible | Asistente culinario con abstención | no disponible en la información | GGUF |

Cada model card de la familia reporta su propio panel de jueces, por lo que los resultados no son directamente comparables entre sí con los datos disponibles.

## Limitaciones y advertencias

- Es un ajuste fino no oficial: no está hecho ni respaldado por Zhipu AI / Z.ai.
- El dominio es estrecho: está especializado en cocina; su rendimiento en tareas generales de razonamiento o código no se documenta y probablemente sea inferior al del base.
- En preguntas generales de cocina, v2 iguala al base (51,2 %) pero no lo supera; v1 estaba por debajo (45,1 %).
- La sonda de escalado de recetas es pequeña (40 recetas) y las repeticiones mueven los resultados unos ±3, por lo que las diferencias pequeñas no deben interpretarse como mejoras reales.
- El modelo no memoriza recetas: requiere que la aplicación le proporcione la receta para responder con precisión; sin ella, pide los datos o, en un 11,3 % de los casos, inventa detalles.
- La longitud de contexto no se documenta en la información disponible.
- Riesgo de alucinación en dominios fuera de la cocina y en preguntas generales no verificadas.
- Sesgos: no se documentan sesgos específicos en la información disponible.
- Licencia MIT: permite uso comercial, pero al derivar de GLM-4-9B conviene revisar las condiciones del modelo base.
- El repositorio ocupa 86,5 GB, lo que exige planificar el almacenamiento antes de descargar.

## Enlaces

- Modelo GGUF: https://huggingface.co/HumanjavaEnterprises/GLM-4-9B-Cooking-Assistant-GGUF
- Pesos de precisión completa (safetensors): https://huggingface.co/HumanjavaEnterprises/GLM-4-9B-Cooking-Assistant
- Variante Qwen3-8B: https://huggingface.co/HumanjavaEnterprises/Qwen3-8B-Cooking-Assistant
- Variante Qwen3-8B GGUF: https://huggingface.co/HumanjavaEnterprises/Qwen3-8B-Cooking-Assistant-GGUF
- Variante EuroLLM-9B GGUF: https://huggingface.co/HumanjavaEnterprises/EuroLLM-9B-Cooking-Assistant-GGUF
- Variante Olmo-3-7B GGUF: https://huggingface.co/HumanjavaEnterprises/Olmo-3-7B-Cooking-Assistant-GGUF
- Conjunto de evaluación: https://huggingface.co/datasets/HumanjavaEnterprises/cooking-assistant-eval
