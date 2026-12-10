# HumanjavaEnterprises/Qwen3-8B-Cooking-Assistant-GGUF

## Resumen

Qwen3-8B Cooking Assistant es un ajuste fino (fine-tune) del modelo Qwen3-8B de Alibaba, desarrollado por Humanjava Enterprises y especializado en asistencia culinaria: lectura de recetas, escalado de cantidades, resolución de dudas de cocina y abstención controlada cuando no dispone de la receta. Este repositorio contiene exclusivamente los pesos cuantizados en formato GGUF, pensados para su uso con llama.cpp, Ollama y LM Studio; los pesos completos en safetensors se distribuyen en un repositorio separado.

La propuesta diferencial no es solo la especialización temática, sino la calibración frente a la alucinación: según la model card, la versión v2 inventa detalles de receta en el 11,3% de los casos cuando no se le proporciona ninguna (frente al 43,1% del Qwen3-8B base) y responde correctamente el 93,4% de las veces cuando sí se le muestra la receta (frente al 85,9% del base). El modelo tiene 8.190.735.360 parámetros, entrena y evalúa en decenas de idiomas, y se publica bajo licencia Apache-2.0.

La relevancia actual reside en su enfoque de "procedencia y abstención": el modelo está entrenado para pedir la receta en lugar de inventarla, algo poco habitual en asistentes culinarios y crítico en aplicaciones donde una cantidad errónea (sal, especias, huevos) tiene consecuencias reales. La versión v2 (28 de noviembre de 2026) añade además un paquete específico de escalado de recetas con aritmética verificada por código.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3-8B); detalles internos de atención y capas no disponibles en la informacion proporcionada |
| Parametros totales | 8.190.735.360 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q4_K_M, Q6_K, Q8_0 (verificados en la model card); pesos completos en safetensors en repositorio aparte |
| Idiomas soportados | Entrenado en 26 idiomas, evaluado en 21: en, es, pt, it, fr, nl, de, ru, bn, id, fa, ja, pl, sv, vi, tl, he, ml, tr, zh, ms, th, fi, ar, ta, hi |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (este repositorio); safetensors en el repositorio de precision completa |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-8B, un transformer decoder-only de 8.190 millones de parámetros. El ajuste fino se realizó en dos fases según la model card: primero un entrenamiento supervisado con la receta de la v1 más un paquete de escalado de recetas (subir y bajar cantidades, con aritmética verificada por código) y ejemplos emparejados; después una etapa de preferencias (DPO) sobre todos los pares de la v1 más pares muestreados del propio modelo en preguntas sin receta. La v2 se entrena desde el Qwen3-8B en crudo, no desde la v1.

Entre las innovaciones destacables está el sesgo explícito hacia la abstención: el modelo aprende a solicitar la receta cuando no la tiene en lugar de completar huecos con detalles plausibles. La model card reporta además una prueba de memorización sobre 1.000 documentos de entrenamiento CC BY-SA sondeados de 12.000 formas con decodificación greedy: ROUGE-L de 0,155 frente a 0,177 del base, sin coincidencias de 50 tokens y con una superposición máxima de 61 caracteres (frente a 63 del base). Los archivos GGUF incorporan una plantilla de chat que inyecta un system prompt por defecto cuando la petición no envía ninguno.

## Capacidades

- Generación de texto conversacional especializada en cocina: interpretación de recetas, pasos, ingredientes y técnicas.
- Lectura de recetas proporcionadas por el usuario (pegadas en el prompt o recuperadas por la aplicación) con respuesta correcta el 93,4% de las veces según la evaluación del autor.
- Escalado de recetas arriba y abajo, con manejo sensato de recuentos impares de huevos y escalado prudente de especias y picante.
- Abstención calibrada: pide la receta en lugar de inventar detalles cuando no la tiene (11,3% de invención en la evaluación del autor).
- Respuesta a preguntas generales de cocina, aunque en este apartado rinde al nivel del modelo base (52,4% de respuestas correctas frente a 53,7% del base).
- Capacidades multilingües: entrenado en 26 idiomas y evaluado en 21, incluyendo español, portugués, italiano, francés, alemán, neerlandés, ruso, árabe, hindi, chino, japonés, coreano (no listado explícitamente), tailandés, vietnamita, turco, hebreo, malabar y bengalí.
- Compatibilidad con endpoints y despliegue conversacional (tag `endpoints_compatible`, pipeline `text-generation`).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Modo thinking, visión o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente culinario en aplicación móvil o web: el modelo lee la receta que el usuario pega o que la app recupera de una base de datos y responde dudas concretas sobre esa receta, con una tasa de acierto del 93,4% en la evaluación del autor. Es adecuado porque su diseño prioriza la fidelidad al texto proporcionado sobre la invención.
- Escalado de recetas para catering o cocina doméstica: ajusta cantidades al alza o a la baja con aritmética verificada y trata con cautela los recuentos impares de huevos y el escalado de especias, un punto donde la v1 fallaba sistemáticamente (0 de 15 en escalado prudente de especias, frente a 7 de 15 en v2).
- Chatbot de supermercado o de planificación de comidas: integrado vía Ollama o llama.cpp en el backend, responde preguntas sobre ingredientes y sustituciones pidiendo la receta cuando es necesario, lo que reduce respuestas erróneas en producción.
- Despliegue en local con privacidad: al distribuirse en GGUF, puede ejecutarse en estaciones de trabajo sin conexión, útil para cocinas profesionales o entornos con datos sensibles.
- Evaluación de sistemas RAG culinarios: el dataset de evaluación publicado (HumanjavaEnterprises/cooking-assistant-eval) y el comportamiento de abstención lo convierten en un componente útil para medir si un pipeline de recuperación de recetas entrega contexto suficiente.
- Filtro de calidad en plataformas de recetas generadas: puede usarse para detectar cuándo una receta generada carece de información y forzar una consulta adicional en lugar de completar con datos inventados.
- Soporte multilingüe en atención al cliente de marcas de alimentación: cubre 21 idiomas evaluados, con respuestas ancladas a la receta o al documento proporcionado.

## Benchmarks y rendimiento

Datos publicados en la model card, con panel de tres jueces abiertos externos a las familias Qwen y GLM (gpt-oss-120b, Seed-OSS-36B-Instruct y Mistral-Small-3.2-24B), exigiendo acuerdo de 2 de 3, sobre 682 preguntas:

| Metrica (2 de 3 jueces) | Qwen3-8B base | v1 (reevaluada) | v2 |
|---|---|---|---|
| Inventa detalles sin receta mostrada (300) | 43,1% | 10,7% | 11,3% |
| Correcto con receta mostrada (290) | 85,9% | 93,1% | 93,4% |
| Correcto en preguntas generales (82) | 53,7% | 56,1% | 52,4% |

Las diferencias v1 frente a v2 no son estadísticamente significativas (McNemar p = 0,83 / 1,0 / 0,58). Frente al base, la reducción de invención y la mejora con receta mostrada sí lo son (p < 0,001 en ambos casos).

Prueba de escalado de recetas (40 recetas fijas fuera de entrenamiento; jueces gpt-oss-120b, Granite-4.2-30B y OLMo-3.1-32B por mayoría):

| Metrica | v1 | v2 |
|---|---|---|
| Aritmética correcta (de 40) | 24 | 30 |
| Huevos en cantidad impar tratados con sensatez (de 13) | 3 | 13 |
| Especias y picante escalados con cautela (de 15) | 0 | 7 |
| Global bueno o parcialmente bueno (de 40) | 35 | 36 |

El autor advierte que la sonda es pequeña y que las repeticiones del mismo build mueven cada columna en torno a ±3, por lo que las diferencias pequeñas no son concluyentes; las filas de huevos y especias quedan fuera de ese margen.

Cuantizaciones frente a precisión completa (mismas 682 preguntas y panel; precisión completa vía vLLM, cuantizados vía llama.cpp):

| Metrica | Q4_K_M | Q6_K | Q8_0 |
|---|---|---|---|
| Inventa sin receta (precisión completa entre paréntesis) | 14,0% (11,0%) | 12,7% (12,3%) | 11,7% (11,3%) |
| Correcto con receta mostrada | 93,8% (93,4%) | 93,8% (93,1%) | 93,4% (93,8%) |
| Preguntas generales | 47,6% (52,4%) | 53,7% (54,9%) | 53,7% (53,7%) |

Ningún archivo cuantizado difiere de forma significativa de la precisión completa (p mínima = 0,11).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita en la model card; para un modelo de 8.190 millones de parámetros, las estimaciones habituales por cuantización son aproximadamente 5 GB en Q4_K_M, 7 GB en Q6_K y 9 GB en Q8_0, más el espacio de contexto y caché KV.
- GPU recomendadas: no especificadas por el autor. Por tamaño, una RTX 4090 (24 GB) o RTX 3090 alojan cualquier cuantización publicada con contexto amplio; GPU de datacenter como A100 o H100 no son necesarias para inferencia en estas cuantizaciones.
- Cabe en GPU de consumo: sí, previsiblemente en tarjetas con 8 GB o más para Q4_K_M y con 12 GB o más para Q6_K/Q8_0, aunque el autor no publica requisitos oficiales.
- Opciones de despliegue: llama.cpp, Ollama (`ollama run vveerrgg/qwen3-8b-cooking-assistant`) y LM Studio para los GGUF; vLLM y Transformers para los safetensors de precisión completa.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-8B Cooking Assistant v2 (este) | 8,19B | No disponible | Asistente culinario con abstención y escalado | Apache-2.0 | GGUF y safetensors en HF |
| GLM-4-9B Cooking Assistant (Humanjava) | 9B (aprox.) | No disponible | Asistente culinario, misma familia | No disponible en la informacion proporcionada | GGUF en HF, Ollama |
| EuroLLM-9B Cooking Assistant (Humanjava) | 9B (aprox.) | No disponible | Asistente culinario, misma familia | No disponible en la informacion proporcionada | GGUF en HF, Ollama |
| Olmo-3-7B Cooking Assistant (Humanjava) | 7B (aprox.) | No disponible | Asistente culinario, misma familia | No disponible en la informacion proporcionada | GGUF en HF, Ollama |
| Qwen3-8B base | 8,19B | No disponible | Modelo generalista | Apache-2.0 | HF |

La model card indica que cada tarjeta de la familia reporta su propio panel de jueces, por lo que los números no son directamente comparables entre sí. No se dispone de datos de benchmarks cruzados entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- No memoriza recetas: si no se le proporciona la receta, pide que se la den; no debe usarse como base de conocimiento culinario autónoma.
- Tasa de invención no nula: 11,3% de detalles inventados cuando no hay receta mostrada, según la evaluación del autor con panel de jueces; en producción conviene validar las cantidades críticas.
- En preguntas generales de cocina rinde al nivel del modelo base (52,4% frente a 53,7%), sin mejora significativa; no es un asistente generalista mejorado.
- La sonda de escalado de recetas es pequeña (40 recetas) y el propio autor advierte que las diferencias pequeñas caen dentro del ruido de repetición (±3).
- Sesgos conocidos: no documentados en la informacion proporcionada.
- Limitaciones de contexto e idioma: la longitud de contexto no se especifica; aunque se entrena en 26 idiomas y se evalúa en 21, el rendimiento por idioma no se desglosa en la información disponible.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero al derivar de Qwen3-8B conviene verificar las condiciones de la licencia del modelo base y las obligaciones de atribución.
- Es un fine-tune no oficial: no está hecho ni respaldado por Alibaba Cloud ni por el equipo de Qwen.
- El system prompt por defecto inyectado por la plantilla de chat de los GGUF puede alterar el comportamiento esperado si la aplicación envía su propio system prompt; conviene probar ambos escenarios.
- Los resultados de benchmarks proceden de un panel de jueces automáticos, no de evaluación humana; los números de la v1 en la tarjeta original no son comparables con los de la v2.

## Enlaces

- Repositorio GGUF: https://huggingface.co/HumanjavaEnterprises/Qwen3-8B-Cooking-Assistant-GGUF
- Pesos completos en safetensors: https://huggingface.co/HumanjavaEnterprises/Qwen3-8B-Cooking-Assistant
- Dataset de evaluación: https://huggingface.co/datasets/HumanjavaEnterprises/cooking-assistant-eval
- GLM-4-9B Cooking Assistant: https://huggingface.co/HumanjavaEnterprises/GLM-4-9B-Cooking-Assistant-GGUF
- EuroLLM-9B Cooking Assistant: https://huggingface.co/HumanjavaEnterprises/EuroLLM-9B-Cooking-Assistant-GGUF
- Olmo-3-7B Cooking Assistant: https://huggingface.co/HumanjavaEnterprises/Olmo-3-7B-Cooking-Assistant-GGUF
- Ejecución en Ollama: `ollama run vveerrgg/qwen3-8b-cooking-assistant`
