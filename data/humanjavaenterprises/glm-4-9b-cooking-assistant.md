# HumanjavaEnterprises/GLM-4-9B-Cooking-Assistant

## Resumen

GLM-4-9B Cooking Assistant es un ajuste fino (fine-tune) no oficial del modelo GLM-4-9B-0414 de Zhipu AI / Z.ai, desarrollado por Humanjava Enterprises. Está especializado en asistencia culinaria: lee recetas que el usuario le proporciona y, cuando no dispone de una, tiende a pedirla en lugar de inventar detalles. El modelo aborda un problema concreto de los asistentes de cocina generativos: la fabricación de ingredientes, cantidades y pasos cuando no se les ha facilitado la receta de referencia.

La versión actual (v2, 28 de noviembre de 2026) se entrena desde el GLM-4-9B-0414 en bruto con el conjunto de datos de v1 más un paquete de escalado de recetas (ajuste de cantidades arriba y abajo con aritmética verificada por código) y ejemplos emparejados, seguido de una etapa de preferencias (DPO) sobre todos los pares de v1 y pares muestreados del propio modelo en preguntas sin receta. El modelo tiene 9.400.279.040 parámetros totales y se distribuye en safetensors de precisión completa (bf16) para Transformers y vLLM, con archivos GGUF separados para llama.cpp, Ollama y LM Studio.

Es relevante porque demuestra una estrategia de ajuste orientada a la abstención y la fidelidad a la fuente (provenance) en un dominio vertical, con evaluaciones mediante paneles de jueces externos y pruebas de memorización. La licencia es MIT, lo que facilita su uso comercial, y soporta 26 idiomas de entrenamiento (evaluado en 21).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia GLM-4, base GLM-4-9B-0414) |
| Parametros totales | 9.400.279.040 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 (safetensors); GGUF Q4_K_M, Q6_K, Q8_0 en el repositorio GGUF |
| Idiomas soportados | en, es, pt, it, fr, nl, de, ru, bn, id, fa, ja, pl, sv, vi, tl, he, ml, tr, zh, ms, th, fi, ar, ta, hi (26 entrenados, 21 evaluados) |
| Licencia | MIT |
| Formato de pesos | safetensors (bf16); GGUF en repositorio aparte |

## Arquitectura y entrenamiento

El modelo parte de GLM-4-9B-0414, un transformer decoder-only de la familia GLM-4 de Zhipu AI, con 9.400 millones de parámetros. El ajuste fino se realizó en dos etapas: primero un entrenamiento supervisado con la receta de v1 más un paquete de escalado de recetas (ajuste de cantidades hacia arriba y hacia abajo, con aritmética verificada por código) y ejemplos emparejados; después una etapa de preferencias (DPO) sobre todos los pares de v1 y pares muestreados del propio modelo en preguntas sin receta.

La innovación principal no es arquitectónica sino de comportamiento: el modelo está entrenado para abstenerse de inventar detalles cuando no se le ha mostrado una receta y para leer y respetar la receta proporcionada. El autor reporta una prueba de memorización sobre 1.000 documentos de entrenamiento CC BY-SA sondeados de 12.000 formas con decodificación greedy: ROUGE-L de 0,155 frente a 0,161 del GLM-4-9B-0414 base, sin coincidencias de 50 tokens y con una superposición máxima de 89 caracteres, idéntica a la del modelo base.

## Capacidades

- Generación de texto conversacional especializada en cocina y recetas.
- Lectura y seguimiento de recetas proporcionadas por el usuario (pegadas o recuperadas por la aplicación).
- Abstención ante preguntas que requieren una receta no mostrada: pide la receta en lugar de inventar detalles.
- Escalado de recetas (ajuste de cantidades hacia arriba y hacia abajo), con manejo sensato de recuentos impares de huevos y escalado cauteloso de especias y picante.
- Respuesta a preguntas generales de cocina, aunque con rendimiento similar al modelo base.
- Capacidades multilingües: 26 idiomas de entrenamiento, 21 evaluados.
- Compatible con endpoints y con el ecosistema Transformers, vLLM, llama.cpp, Ollama y LM Studio.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo thinking, visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Asistente de cocina en aplicación móvil: el modelo lee la receta que el usuario pega o que la app recupera de una base de datos y responde preguntas sobre sustituciones, tiempos y temperaturas sin inventar ingredientes que no aparecen en la receta.
- Chatbot de atención al cliente para una marca de alimentación: gestiona conversaciones multi-turno sobre productos y recetas, y cuando el usuario pregunta por una receta concreta que no se le ha proporcionado, la solicita en lugar de fabricarla, lo que reduce respuestas erróneas en producción.
- Escalado de recetas para catering y cocinas profesionales: ajusta cantidades hacia arriba y hacia abajo; la v2 maneja correctamente recuentos impares de huevos (13 de 13 en la sonda de 40 recetas) y escala especias con cautela (6 de 15), lo que lo hace adecuado para generar fichas técnicas de producción.
- Generación de contenido culinario con verificación: en un pipeline que recupera la receta fuente (RAG) y se la pasa al modelo, este produce variantes, notas o instrucciones paso a paso fieles al documento recuperado, con una tasa de acierto del 93,1% cuando la receta está presente.
- Despliegue local en dispositivos de consumo: los archivos GGUF Q4_K_M, Q6_K y Q8_0 permiten ejecutarlo con Ollama o LM Studio en equipos sin GPU de datacenter, con degradación no significativa frente a precisión completa en las tres métricas evaluadas.
- Asistencia multilingüe en cocina: al cubrir 26 idiomas, puede atender consultas de recetas en español, portugués, árabe, hindi, japonés o tailandés, útil para plataformas de recetas con audiencia internacional.
- Evaluación y auditoría de asistentes culinarios: el conjunto de evaluación HumanjavaEnterprises/cooking-assistant-eval (682 preguntas) y la metodología de panel de jueces permiten reproducir la comparación entre versiones y modelos de la familia.

## Benchmarks y rendimiento

Panel de tres jueces de pesos abiertos ajenos a las familias Qwen y GLM (gpt-oss-120b, Seed-OSS-36B-Instruct y Mistral-Small-3.2-24B), con acuerdo de 2 de 3, sobre 682 preguntas:

| Metrica (2 de 3 jueces) | GLM-4-9B-0414 base | v1 (reevaluado) | v2 |
|---|---|---|---|
| Inventa detalles sin receta mostrada (300) | 41,1% | 12,0% | 11,3% |
| Correcto con receta mostrada (290) | 81,7% | 94,1% | 93,1% |
| Correcto en preguntas generales (82) | 51,2% | 45,1% | 51,2% |

Las diferencias v1 frente a v2 no son estadísticamente significativas (McNemar p = 0,86 / 0,58 / 0,30). Frente al modelo base, la reducción de invención y la mejora con receta mostrada son significativas (p < 0,001).

Sonda de escalado de recetas (40 recetas retenidas, jueces gpt-oss-120b, Granite-4.2-30B y OLMo-3.1-32B, mayoría):

| Metrica | v1 | v2 |
|---|---|---|
| Aritmética correcta (de 40) | 32 | 29 |
| Recuentos impares de huevos tratados sensatamente (de 13) | 1 | 13 |
| Especias y picante escalados con cautela (de 15) | 0 | 6 |
| Bueno o parcialmente bueno en conjunto (de 40) | 36 | 36 |

Cuantización (v2, mismas 682 preguntas y panel; precisión completa vía vLLM, cuantizados vía llama.cpp):

| Metrica | Q4_K_M (completa) | Q6_K (completa) | Q8_0 (completa) |
|---|---|---|---|
| Inventa sin receta | 9,3% (11,0%) | 12,7% (10,7%) | 9,7% (11,7%) |
| Correcto con receta | 92,8% (93,1%) | 92,8% (93,1%) | 92,8% (92,8%) |
| Preguntas generales | 50,0% (51,2%) | 51,2% (51,2%) | 54,9% (51,2%) |

Ningún archivo cuantizado difiere significativamente de la precisión completa (p mínimo = 0,18).

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 19 GB solo para pesos (9.400 millones de parámetros × 2 bytes), más overhead de KV cache y activaciones; en la práctica, 24 GB o más para contexto moderado.
- Cuantización Q8_0: aproximadamente 10 GB; Q6_K: aproximadamente 7,5 GB; Q4_K_M: aproximadamente 5,5 GB (estimaciones a partir del número de parámetros, no publicadas por el autor).
- GPU de datacenter recomendadas: A100, H100 o similares para bf16 y vLLM con concurrencia.
- GPU de consumo: cabe en RTX 4090 (24 GB) en bf16 con contexto limitado; en Q4_K_M o Q6_K cabe en GPUs de 8-12 GB (RTX 3060 12 GB, RTX 4070, etc.).
- Opciones de despliegue: Transformers y vLLM para safetensors bf16; llama.cpp, Ollama (`ollama run vveerrgg/glm-4-9b-cooking-assistant`) y LM Studio para GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en cocina (inventa / receta / general) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLM-4-9B Cooking Assistant v2 | 9,4B | no disponible | 11,3% / 93,1% / 51,2% | MIT | HF (safetensors + GGUF) |
| GLM-4-9B-0414 (base) | 9,4B | no disponible | 41,1% / 81,7% / 51,2% | no disponible en la información | HF |
| Qwen3-8B Cooking Assistant | 8B (aprox.) | no disponible | reportado en su propia ficha, panel propio | no disponible en la información | HF, Ollama |
| EuroLLM-9B Cooking Assistant | 9B (aprox.) | no disponible | reportado en su propia ficha, panel propio | no disponible en la información | HF, Ollama |
| Olmo-3-7B Cooking Assistant | 7B (aprox.) | no disponible | reportado en su propia ficha, panel propio | no disponible en la información | HF, Ollama |

Las tres alternativas de la familia Cooking Assistant son del mismo autor y cada ficha reporta su propio panel de jueces, por lo que los números no son directamente comparables entre sí.

## Limitaciones y advertencias

- Es un ajuste fino no oficial de GLM-4-9B-0414; no está hecho ni respaldado por Zhipu AI / Z.ai.
- En preguntas generales de cocina, v2 está al nivel del modelo base (51,2%), sin mejora significativa; no es un asistente culinario de propósito general superior.
- La sonda de escalado de recetas es pequeña (40 recetas) y las repeticiones de la misma compilación mueven cada columna en torno a ±3; las diferencias pequeñas no son concluyentes.
- El modelo no memoriza recetas: si la aplicación no le proporciona la receta, pedirá que se la faciliten en lugar de responder; esto exige integrar un mecanismo de recuperación (RAG) en producción.
- Riesgo de alucinación en otros dominios y en preguntas que no requieren receta: no se han publicado evaluaciones fuera del dominio culinario.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Limitaciones de contexto: la longitud de contexto no se especifica en la información disponible.
- Licencia MIT: permite uso comercial, pero el modelo base GLM-4-9B-0414 puede tener sus propias condiciones que conviene revisar antes de desplegar.
- La evaluación se apoya en jueces automáticos de pesos abiertos; no sustituye una validación humana en el dominio de producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HumanjavaEnterprises/GLM-4-9B-Cooking-Assistant
- Versión GGUF: https://huggingface.co/HumanjavaEnterprises/GLM-4-9B-Cooking-Assistant-GGUF
- Conjunto de evaluación: https://huggingface.co/datasets/HumanjavaEnterprises/cooking-assistant-eval
- Modelo base: https://huggingface.co/zai-org/GLM-4-9B-0414
- Variante Qwen3-8B: https://huggingface.co/HumanjavaEnterprises/Qwen3-8B-Cooking-Assistant
- Variante EuroLLM-9B: https://huggingface.co/HumanjavaEnterprises/EuroLLM-9B-Cooking-Assistant
- Variante Olmo-3-7B: https://huggingface.co/HumanjavaEnterprises/Olmo-3-7B-Cooking-Assistant
