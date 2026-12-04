# HumanjavaEnterprises/Qwen3-8B-Cooking-Assistant-GGUF

## Resumen

Qwen3-8B Cooking Assistant es un ajuste fino (fine-tune) no oficial del modelo Qwen3-8B de Alibaba, desarrollado por Humanjava Enterprises y especializado en asistencia culinaria. El modelo está diseñado para leer recetas que el usuario le proporciona y responder en base a ellas, con una fuerte orientación a la abstención: cuando no dispone de una receta, pide que se la faciliten en lugar de inventar detalles. Esta GGUF es la versión cuantizada del modelo completo en safetensors, orientada a su ejecución en llama.cpp, Ollama y LM Studio.

La propuesta de valor del modelo es doble. Por un lado, reduce drásticamente la invención de detalles culinarios: según la model card, en preguntas que requieren una receta no mostrada, la versión v2 inventa el 11,3% de las veces frente al 43,1% del Qwen3-8B base. Por otro, mejora la lectura de recetas aportadas, con un 93,4% de respuestas correctas frente al 85,9% del base. La versión v2 (28 de noviembre de 2026) añade además un paquete de escalado de recetas con aritmética verificada por código.

El modelo conserva la arquitectura y el tamaño del Qwen3-8B original (8.190.735.360 parámetros) y se distribuye bajo licencia Apache 2.0. Está entrenado en 26 idiomas y evaluado en 21, con soporte declarado para castellano, inglés, portugués, italiano, francés, alemán, neerlandés, ruso, chino, japonés, árabe, hindi, bengalí y otros. Es relevante ahora porque ofrece una alternativa especializada y con comportamiento controlado para aplicaciones de cocina, evitando las alucinaciones típicas de los modelos generalistas en dominios de conocimiento factual específico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-8B) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M, Q6_K, Q8_0 (versiones GGUF publicadas); safetensors en el repo base |
| Idiomas soportados | en, es, pt, it, fr, nl, de, ru, bn, id, fa, ja, pl, sv, vi, tl, he, ml, tr, zh, ms, th, fi, ar, ta, hi (26 idiomas de entrenamiento, 21 evaluados) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp, Ollama, LM Studio); safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-8B, un transformer decoder-only de 8.190 millones de parámetros. Sobre esa base, Humanjava Enterprises aplica un pipeline de ajuste fino en dos etapas. La primera etapa parte del Qwen3-8B en bruto y combina la receta de entrenamiento de la v1 con un paquete de escalado de recetas (subida y bajada de cantidades, con aritmética verificada por código) y ejemplos emparejados. La segunda etapa es una fase de preferencias (DPO) sobre todos los pares de la v1 más pares muestreados del propio modelo en preguntas sin receta.

La innovación principal no es arquitectónica sino de comportamiento: el modelo está entrenado para abstenerse cuando no dispone de la receta y para leer la receta aportada en lugar de memorizarla. La model card reporta una prueba de memorización sobre 1.000 documentos de entrenamiento CC BY-SA, sondeados de 12.000 formas con decodificación greedy: ROUGE-L de 0,155 frente a 0,177 del Qwen3-8B base, sin coincidencias de 50 tokens y con un solapamiento máximo de 61 caracteres frente a 63 del base. El chat template incluido en los ficheros GGUF añade un system prompt por defecto cuando la petición no envía uno, identificando el modelo como Cooking Assistant de Humanjava Enterprises.

## Capacidades

- Generación de texto conversacional especializada en cocina y recetas.
- Lectura y seguimiento de recetas aportadas por el usuario (pegadas o recuperadas por la aplicación).
- Abstención controlada: pide la receta en lugar de inventar detalles cuando no la tiene.
- Escalado de recetas (subir y bajar cantidades) con aritmética verificada por código, incluyendo manejo sensato de recuentos impares de huevos y escalado prudente de especias y picante.
- Respuesta a preguntas generales de cocina, aunque con rendimiento similar al modelo base en esa categoría.
- Capacidades multilingües en 26 idiomas de entrenamiento y 21 evaluados.
- Compatible con endpoints y con el ecosistema llama.cpp, Ollama y LM Studio.
- No se documenta soporte explícito de tool calling, function calling, agentes, visión ni audio en la información disponible.

## Casos de uso

- Asistente de cocina en aplicación móvil o web: el modelo lee la receta que el usuario pega o que la app recupera de una base de datos y responde preguntas sobre ella, evitando inventar ingredientes o pasos que no aparecen en el texto.
- Escalado de recetas para catering o cocina doméstica: el usuario indica cuántas raciones quiere y el modelo recalcula cantidades con aritmética verificada, manejando casos como huevos impares y ajustando especias con cautela.
- Chatbot de atención al cliente para una web de recetas: con contexto multi-turno y abstención ante preguntas sin receta, reduce respuestas erróneas y deriva al usuario a buscar la receta cuando falta información.
- Integración en asistentes de voz o altavoces inteligentes para cocina manos libres: el modelo responde en varios idiomas y sigue la receta mostrada sin inventar pasos, lo que es crítico en un entorno donde el usuario no puede verificar visualmente.
- Generación de fichas y variaciones de recetas en un CMS: a partir de una receta fuente, el modelo produce versiones adaptadas (por raciones, por restricciones) manteniendo la fidelidad al original.
- Evaluación y control de calidad de contenidos culinarios: el modelo puede usarse como verificador de que una receta generada por otro sistema no contiene detalles inventados respecto a una fuente dada.
- Aplicaciones educativas de cocina: el modelo explica técnicas y responde dudas generales, aunque para preguntas factuales sin receta conviene complementarlo con una base de conocimiento.

## Benchmarks y rendimiento

Datos de la model card, panel de tres jueces abiertos (gpt-oss-120b, Seed-OSS-36B-Instruct, Mistral-Small-3.2-24B), con acuerdo de 2 de 3 y comprobación de reglas:

| Metrica (2 de 3 jueces) | Qwen3-8B base | v1 (reevaluado) | v2 |
|---|---|---|---|
| Inventa detalles sin receta mostrada (300) | 43,1% | 10,7% | 11,3% |
| Correcto con receta mostrada (290) | 85,9% | 93,1% | 93,4% |
| Correcto en preguntas generales (82) | 53,7% | 56,1% | 52,4% |

Las diferencias v1 frente a v2 no son estadísticamente significativas (McNemar p = 0,83 / 1,0 / 0,58). Frente al base, la reducción de invención y la mejora con receta mostrada son significativas (p < 0,001); en preguntas generales v2 está a la par del base.

Prueba de escalado de recetas (40 recetas fijas, fuera de entrenamiento; jueces gpt-oss-120b, Granite-4.2-30B y OLMo-3.1-32B, mayoría):

| Metrica | v1 | v2 |
|---|---|---|
| Aritmética correcta (de 40) | 24 | 30 |
| Recuentos impares de huevos manejados con sensatez (de 13) | 3 | 13 |
| Especias y picante escalados con cautela (de 15) | 0 | 7 |
| Bueno o parcialmente bueno en conjunto (de 40) | 35 | 36 |

La propia model card advierte que la sonda es pequeña y que las repeticiones de la misma build mueven cada columna unos ±3, por lo que las diferencias pequeñas no son concluyentes; las filas de huevos y especias sí quedan fuera de ese margen.

Cuantizaciones (mismas 682 preguntas y panel; respuestas de precisión completa vía vLLM, cuantizadas vía llama.cpp):

| Metrica | Q4_K_M | Q6_K | Q8_0 |
|---|---|---|---|
| Inventa sin receta, 2 de 3 (precisión completa) | 14,0% (11,0%) | 12,7% (12,3%) | 11,7% (11,3%) |
| Correcto con receta mostrada, 2 de 3 (precisión completa) | 93,8% (93,4%) | 93,8% (93,1%) | 93,4% (93,8%) |
| Preguntas generales, 2 de 3 (precisión completa) | 47,6% (52,4%) | 53,7% (54,9%) | 53,7% (53,7%) |
| McNemar p, cuant vs precisión completa (inventa / receta / general) | 0,11 / 1 / 0,39 | 1 / 0,5 / 1 | 1 / 1 / 1 |

Ningún fichero cuantizado difiere de forma significativa de la precisión completa (p mínimo de 0,11).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita en la información proporcionada. Como orientación general para un modelo de 8.190 millones de parámetros, las cuantizaciones Q4_K_M, Q6_K y Q8_0 ocupan aproximadamente 5, 6,5 y 8,5 GB de pesos respectivamente, más el overhead de contexto y el runtime.
- GPU recomendadas: no disponibles en la información proporcionada. El modelo base Qwen3-8B es ejecutable en GPU de consumo; esta ficha no confirma modelos concretos.
- Cabe en GPU de consumo: previsiblemente sí en las cuantizaciones Q4_K_M y Q6_K, aunque la información proporcionada no lo confirma con modelos concretos.
- Opciones de despliegue: llama.cpp, Ollama (`ollama run vveerrgg/qwen3-8b-cooking-assistant`), LM Studio y vLLM (para los safetensors de precisión completa del modelo base).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-8B Cooking Assistant v2 (este) | 8.190 M | no disponible | Cocina con abstención y escalado de recetas | Apache 2.0 | GGUF y safetensors |
| Qwen3-8B base | 8.190 M | no disponible | Propósito general | Apache 2.0 | safetensors, GGUF de terceros |
| GLM-4-9B Cooking Assistant (Humanjava) | ~9.000 M | no disponible | Cocina, mismo pipeline | Apache 2.0 | GGUF (`ollama run vveerrgg/glm-4-9b-cooking-assistant`) |
| EuroLLM-9B Cooking Assistant (Humanjava) | ~9.000 M | no disponible | Cocina, mismo pipeline | Apache 2.0 | GGUF (`ollama run vveerrgg/eurollm-9b-cooking-assistant`) |
| Olmo-3-7B Cooking Assistant (Humanjava) | ~7.000 M | no disponible | Cocina, mismo pipeline | Apache 2.0 | GGUF (`ollama run vveerrgg/olmo-3-7b-cooking-assistant`) |

La model card indica que cada ficha de la familia reporta su propio panel de jueces, por lo que los resultados no son directamente comparables entre sí. No se dispone de datos de benchmarks de los modelos alternativos en la información proporcionada.

## Limitaciones y advertencias

- Es un fine-tune no oficial de Qwen3-8B; no está hecho ni respaldado por Alibaba Cloud ni por el equipo de Qwen.
- No memoriza recetas: si la aplicación no le proporciona la receta, el modelo pide que se la faciliten en lugar de responder con detalle. Esto es intencionado, pero limita su uso como base de conocimiento culinario autónoma.
- En preguntas generales de cocina sin receta, su rendimiento es similar al del Qwen3-8B base (52,4% frente a 53,7%), sin mejora significativa.
- La sonda de escalado de recetas es pequeña (40 recetas) y la propia model card advierte que las diferencias pequeñas entre builds no son concluyentes.
- Riesgo de alucinación residual: inventa detalles en el 11,3% de las preguntas que requieren receta no mostrada, según el panel de jueces.
- Sesgos conocidos: no documentados en la información proporcionada.
- Limitaciones de contexto: la longitud de contexto no está disponible en la información proporcionada.
- Licencia Apache 2.0: permite uso comercial, pero al ser un fine-tune no oficial conviene revisar las condiciones del modelo base Qwen3-8B y las obligaciones de atribución.
- El chat template de los GGUF añade un system prompt por defecto que identifica al modelo como Cooking Assistant de Humanjava Enterprises; si la aplicación envía su propio system prompt, este prevalece.
- En producción, conviene complementar el modelo con una fuente de recetas fiable y validar la aritmética del escalado en los casos críticos.

## Enlaces

- Modelo en Hugging Face (GGUF): https://huggingface.co/HumanjavaEnterprises/Qwen3-8B-Cooking-Assistant-GGUF
- Modelo base en precisión completa (safetensors): https://huggingface.co/HumanjavaEnterprises/Qwen3-8B-Cooking-Assistant
- Dataset de evaluación: https://huggingface.co/datasets/HumanjavaEnterprises/cooking-assistant-eval
- GLM-4-9B Cooking Assistant: https://huggingface.co/HumanjavaEnterprises/GLM-4-9B-Cooking-Assistant-GGUF
- EuroLLM-9B Cooking Assistant: https://huggingface.co/HumanjavaEnterprises/EuroLLM-9B-Cooking-Assistant-GGUF
- Olmo-3-7B Cooking Assistant: https://huggingface.co/HumanjavaEnterprises/Olmo-3-7B-Cooking-Assistant-GGUF
