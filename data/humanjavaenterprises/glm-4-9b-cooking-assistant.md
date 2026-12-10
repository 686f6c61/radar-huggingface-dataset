# HumanjavaEnterprises/GLM-4-9B-Cooking-Assistant

## Resumen

GLM-4-9B Cooking Assistant es un ajuste fino no oficial del modelo GLM-4-9B-0414 de Zhipu AI (Z.ai), desarrollado por Humanjava Enterprises. Su propósito es actuar como asistente culinario especializado: lee la receta que se le proporciona y responde en función de ella, en lugar de inventar ingredientes, cantidades o pasos cuando no dispone de la receta. El modelo está entrenado para abstenerse y pedir la receta al usuario cuando la información necesaria no está presente, lo que reduce drásticamente las alucinaciones en el dominio culinario.

La versión actual (v2, de 2026-11-28) parte del GLM-4-9B-0414 en bruto y aplica el recetario de la v1 más un paquete de escalado de recetas con aritmética verificada por código, seguido de una etapa de preferencias (DPO) sobre los pares de la v1 y pares muestreados del propio modelo. El resultado es un modelo de 9.400 millones de parámetros, con licencia MIT, disponible en safetensors bf16 para Transformers y vLLM, y en formatos GGUF para llama.cpp, Ollama y LM Studio.

Es relevante porque demuestra un patrón útil para dominios verticales: en lugar de memorizar conocimiento, el modelo aprende a leer y razonar sobre el documento aportado, con métricas de abstención medidas de forma explícita. Está entrenado en 26 idiomas y evaluado en 21, e incluye comparaciones controladas frente al modelo base y frente a sus propias versiones cuantizadas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia GLM-4) |
| Parámetros totales | 9.400.279.040 (9,4 mil millones) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | bf16 (safetensors); GGUF Q4_K_M, Q6_K, Q8_0 |
| Idiomas soportados | 26 en entrenamiento, 21 evaluados: en, es, pt, it, fr, nl, de, ru, bn, id, fa, ja, pl, sv, vi, tl, he, ml, tr, zh, ms, th, fi, ar, ta, hi |
| Licencia | MIT |
| Formato de pesos | safetensors (bf16), GGUF |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer decoder-only de GLM-4-9B-0414. El ajuste fino se realizó en dos fases: primero un entrenamiento supervisado (SFT) sobre el recetario de la v1 más un paquete de escalado de recetas con aritmética comprobada por código y ejemplos emparejados; después una etapa de preferencias (DPO) sobre todos los pares de la v1 y pares adicionales muestreados del propio modelo en preguntas sin receta. La v2 se entrenó desde el GLM-4-9B-0414 en bruto, no desde la v1.

La innovación principal no es arquitectónica sino de comportamiento: el modelo aprende a distinguir entre preguntas que puede responder con la receta aportada y preguntas que requieren una receta que no se le ha mostrado, en cuyo caso pide la receta en lugar de inventar. El autor reporta una prueba de memorización sobre 1.000 documentos de entrenamiento con licencia CC BY-SA, sondeados de 12.000 formas con decodificación greedy: ROUGE-L de 0,155 frente a 0,161 del base, sin coincidencias de 50 tokens y con una superposición máxima de 89 caracteres, idéntica a la del modelo base. No se especifican el número total de tokens de entrenamiento ni la composición completa del dataset más allá del material culinario y los pares de preferencia.

## Capacidades

- Generación de texto conversacional en el dominio culinario, con lectura y seguimiento de recetas aportadas por el usuario.
- Abstención controlada: pide la receta cuando no la tiene, en lugar de inventar detalles (11,3 % de invención sin receta frente al 41,1 % del base).
- Escalado de recetas (multiplicar o dividir cantidades), con manejo específico de huevos en cantidades impares y de especias y picante con cautela.
- Respuesta a preguntas generales de cocina que no requieren receta.
- Soporte multilingüe en 26 idiomas de entrenamiento, con evaluación en 21.
- Compatible con endpoints (tag `endpoints_compatible`) y con el pipeline de text-generation de Transformers.
- No se documentan tool calling, function calling, capacidades de agente, visión ni audio en la información disponible.

## Casos de uso

- Asistente culinario en aplicación de recetas: el usuario pega una receta y el modelo responde preguntas sobre ella (sustituciones, tiempos, temperaturas) leyendo el texto aportado, lo que evita respuestas inventadas.
- Escalado de recetas para catering o cocina doméstica: multiplicar o dividir una receta manteniendo proporciones, con tratamiento explícito de huevos en cantidades impares y de especias, un caso que la v1 resolvía mal (1 de 13 en huevos) y la v2 resuelve bien (13 de 13).
- Chatbot de atención al cliente para marcas de alimentación: conversaciones multi-turno en varios idiomas con abstención cuando la consulta requiere una receta concreta que no está en el contexto.
- Integración en asistentes de voz o domésticos: despliegue en Ollama o llama.cpp con cuantización Q4_K_M sin degradación significativa frente a precisión completa (diferencias no significativas, p mínimo 0,18).
- Generación de fichas y adaptaciones de recetas: reescritura de recetas existentes en otro idioma o formato, apoyándose en la lectura del documento fuente.
- Evaluación y control de calidad de contenido culinario: usar el modelo como verificador que señala cuándo una receta está incompleta o cuándo una pregunta no puede responderse sin más datos.
- Despliegue en producción con vLLM en bf16 para baja latencia, o con llama.cpp/Ollama para entornos con recursos limitados.

## Benchmarks y rendimiento

Evaluación sobre 682 preguntas con un panel de tres jueces de pesos abiertos ajenos a las familias Qwen y GLM (gpt-oss-120b, Seed-OSS-36B-Instruct y Mistral-Small-3.2-24B), con acuerdo de 2 de 3 y comprobación de reglas. La v1 fue re-puntuada en el mismo panel.

| Métrica (2 de 3 jueces) | GLM-4-9B-0414 base | v1 (re-puntuada) | v2 |
|---|---|---|---|
| Inventa detalles sin receta mostrada (300) | 41,1 % | 12,0 % | 11,3 % |
| Correcto con receta mostrada (290) | 81,7 % | 94,1 % | 93,1 % |
| Correcto en preguntas generales (82) | 51,2 % | 45,1 % | 51,2 % |

Las diferencias v1 frente a v2 no son estadísticamente significativas (McNemar p = 0,86, 0,58 y 0,30). Frente al base, la reducción de invención y la mejora con receta mostrada son significativas (p < 0,001).

Prueba de escalado de recetas (40 recetas retenidas, jueces gpt-oss-120b, Granite-4.2-30B y OLMo-3.1-32B por mayoría):

| Métrica | v1 | v2 |
|---|---|---|
| Aritmética correcta (de 40) | 32 | 29 |
| Huevos en cantidad impar resueltos con sensatez (de 13) | 1 | 13 |
| Especias y picante escalados con cautela (de 15) | 0 | 6 |
| Bueno o parcialmente bueno en conjunto (de 40) | 36 | 36 |

El autor advierte que la sonda es pequeña y que las repeticiones de la misma build mueven cada columna unos ±3, por lo que las diferencias pequeñas no son concluyentes; las filas de huevos y especias sí quedan fuera de ese margen.

Comparación de cuantizaciones (mismas 682 preguntas y panel; precisión completa vía vLLM, cuantizada vía llama.cpp):

| Métrica | Q4_K_M | Q6_K | Q8_0 |
|---|---|---|---|
| Inventa sin receta (precisión completa) | 9,3 % (11,0 %) | 12,7 % (10,7 %) | 9,7 % (11,7 %) |
| Correcto con receta (precisión completa) | 92,8 % (93,1 %) | 92,8 % (93,1 %) | 92,8 % (92,8 %) |
| Preguntas generales (precisión completa) | 50,0 % (51,2 %) | 51,2 % (51,2 %) | 54,9 % (51,2 %) |
| McNemar p, cuantizada frente a completa (inventa / receta / general) | 0,36 / 1 / 1 | 0,21 / 1 / 1 | 0,18 / 1 / 0,25 |

Ninguna cuantización difiere de forma significativa de la precisión completa (p mínimo 0,18).

## Requisitos de hardware

- VRAM estimada en bf16: aproximadamente 19 GB solo para pesos, más overhead de contexto y activaciones; se recomienda GPU de 24 GB o más para inferencia cómoda.
- VRAM estimada en Q8_0: en torno a 10 GB; en Q6_K: unos 8 GB; en Q4_K_M: unos 6 GB.
- GPU recomendadas: A100 40/80 GB o H100 para bf16 con vLLM y concurrencia; RTX 4090 (24 GB) para bf16 en un solo usuario; RTX 3090/4080 (16-24 GB) para cuantizaciones Q6_K o Q8_0.
- Cabe en GPU de consumo: sí, en RTX 4090 en bf16 y en GPUs de 8-12 GB con Q4_K_M o Q6_K.
- Opciones de despliegue: Transformers, vLLM (bf16), llama.cpp, Ollama (`ollama run vveerrgg/glm-4-9b-cooking-assistant`) y LM Studio mediante los GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| GLM-4-9B Cooking Assistant (v2) | 9,4 mil millones | no disponible | MIT | Asistente culinario con abstención | HF safetensors y GGUF |
| Qwen3-8B Cooking Assistant | 8 mil millones (aprox.) | no disponible | no disponible | Mismo recetario sobre Qwen3-8B | HF |
| EuroLLM-9B Cooking Assistant | 9 mil millones (aprox.) | no disponible | no disponible | Mismo recetario sobre EuroLLM-9B | HF |
| Olmo-3-7B Cooking Assistant | 7 mil millones (aprox.) | no disponible | no disponible | Mismo recetario sobre Olmo-3-7B | HF |
| GLM-4-9B-0414 (base) | 9,4 mil millones | no disponible | no disponible | Modelo generalista | HF |

Los tres modelos de la familia Cooking Assistant comparten metodología y panel de evaluación propio; cada tarjeta reporta su propio panel de jueces, por lo que los resultados no son directamente comparables entre sí sin consultar cada una.

## Limitaciones y advertencias

- Es un ajuste fino no oficial: no está hecho ni respaldado por Zhipu AI / Z.ai.
- En preguntas generales de cocina, la v2 está al nivel del base (51,2 %), no lo supera; el modelo está especializado en lectura de recetas, no en conocimiento culinario general.
- La invención sin receta, aunque baja (11,3 %), no es cero; en producción conviene validar respuestas cuando no se aporta receta.
- La prueba de escalado de recetas es pequeña (40 recetas) y las diferencias pequeñas entre versiones no son concluyentes.
- No se documentan sesgos específicos; al ser un ajuste sobre GLM-4-9B, puede heredar los sesgos del modelo base.
- No se especifican la longitud de contexto ni los requisitos exactos de formato de chat; conviene consultar la model card y el formato de Ollama.
- Licencia MIT: permite uso comercial, pero al ser un derivado conviene revisar también las condiciones del modelo base GLM-4-9B-0414.
- Los benchmarks provienen de un panel de jueces automáticos, no de evaluación humana; los resultados deben interpretarse como indicativos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HumanjavaEnterprises/GLM-4-9B-Cooking-Assistant
- GGUF para llama.cpp, Ollama y LM Studio: https://huggingface.co/HumanjavaEnterprises/GLM-4-9B-Cooking-Assistant-GGUF
- Versión sobre Qwen3-8B: https://huggingface.co/HumanjavaEnterprises/Qwen3-8B-Cooking-Assistant
- Versión sobre EuroLLM-9B: https://huggingface.co/HumanjavaEnterprises/EuroLLM-9B-Cooking-Assistant
- Versión sobre Olmo-3-7B: https://huggingface.co/HumanjavaEnterprises/Olmo-3-7B-Cooking-Assistant
- Dataset de evaluación: https://huggingface.co/datasets/HumanjavaEnterprises/cooking-assistant-eval
- Modelo base: https://huggingface.co/zai-org/GLM-4-9B-0414
