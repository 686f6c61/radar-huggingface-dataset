# HumanjavaEnterprises/Qwen3-8B-Cooking-Assistant

## Resumen

Qwen3-8B Cooking Assistant es un ajuste fino (fine-tune) del modelo Qwen3-8B de Alibaba, desarrollado por Humanjava Enterprises y publicado en Hugging Face bajo licencia Apache 2.0. Se trata de un asistente conversacional especializado en cocina que, a diferencia de los modelos generalistas, ha sido entrenado para leer la receta que se le proporciona en lugar de inventarla cuando no la conoce. Su propuesta central es la "abstención con procedencia": ante preguntas que requieren una receta que no se le ha mostrado, el modelo pide la receta en lugar de generar detalles plausibles pero falsos.

El modelo parte de la arquitectura transformer de Qwen3-8B, con 8.190.735.360 parámetros en precisión completa (bf16), y se distribuye en safetensors para Transformers y vLLM, con una versión GGUF separada para llama.cpp, Ollama y LM Studio. La versión v2, publicada el 28 de noviembre de 2026, incorpora un paquete de entrenamiento específico para escalar recetas (multiplicar o dividir cantidades) con aritmética verificada por código, además de una etapa de preferencias (DPO) sobre pares generados por el propio modelo.

La relevancia actual del modelo reside en su enfoque metodológico: cuantifica explícitamente la tasa de invención de detalles (11,3% en v2 frente al 43,1% del Qwen3-8B base) y reporta evaluaciones con paneles de jueces externos a las familias Qwen y GLM, además de pruebas de memorización sobre datos de entrenamiento. Está entrenado en 26 idiomas y evaluado en 21, lo que lo convierte en una opción interesante para aplicaciones culinarias multilingües donde la fiabilidad factual importa más que la creatividad.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-8B) |
| Parámetros totales | 8.190.735.360 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (heredada de Qwen3-8B) |
| Tipos de cuantización | bf16 (safetensors); GGUF Q4_K_M, Q6_K, Q8_0 en repo separado |
| Idiomas soportados | en, es, pt, it, fr, nl, de, ru, bn, id, fa, ja, pl, sv, vi, tl, he, ml, tr, zh, ms, th, fi, ar, ta, hi (26 entrenados, 21 evaluados) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16), GGUF |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer decoder-only de Qwen3-8B y se entrena mediante un pipeline de ajuste fino supervisado seguido de una etapa de preferencias (DPO). La versión v2 se entrena desde el Qwen3-8B crudo con la receta de v1 más un paquete de escalado de recetas (subir y bajar cantidades con aritmética verificada por código) y ejemplos emparejados; después se aplica una etapa de preferencias sobre todos los pares de v1 más pares muestreados del propio modelo en preguntas sin receta. El entrenamiento cubre 26 idiomas.

Una innovación destacable es el prompt de sistema por defecto: cuando una petición no envía system prompt, `chat_template.jinja` añade uno que identifica al modelo como Cooking Assistant de Humanjava Enterprises y delimita su dominio a platos, ingredientes, técnicas y seguridad alimentaria. El modelo no memoriza recetas: está diseñado para leer la receta proporcionada por el usuario o por la aplicación. La evaluación incluye una prueba de memorización sobre 1.000 documentos de entrenamiento CC BY-SA sondeados de 12.000 formas con decodificación greedy, con ROUGE-L de 0,155 frente a 0,177 del base y sin coincidencias de 50 tokens.

## Capacidades

- Generación de texto conversacional especializada en cocina: platos, ingredientes, técnicas culinarias y seguridad alimentaria.
- Lectura y seguimiento de recetas proporcionadas en el contexto, con respuestas correctas el 93,4% de las veces cuando la receta está presente.
- Abstención ante preguntas que requieren una receta no mostrada: pide la receta en lugar de inventar detalles (11,3% de invención frente al 43,1% del base).
- Escalado de recetas: multiplicar o dividir cantidades con aritmética verificada, manejo sensato de números impares de huevos y escalado cauteloso de especias y picante.
- Capacidades multilingües en 26 idiomas de entrenamiento (21 evaluados), incluyendo español, inglés, portugués, francés, alemán, árabe, hindi, chino, japonés y tailandés, entre otros.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo thinking, visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Asistente culinario en aplicación móvil: el modelo lee la receta que el usuario pega o que la app recupera de una base de datos y responde preguntas sobre su preparación, evitando inventar pasos o cantidades cuando la receta no está disponible.
- Escalado de recetas para hostelería: un restaurante introduce una receta base y el modelo calcula proporciones para 50 o 200 comensales, con manejo explícito de huevos impares y escalado cauteloso de especias, reduciendo errores aritméticos en cocina de producción.
- Atención al cliente de marcas de alimentación: respuestas multilingües sobre ingredientes, alérgenos y técnicas, con abstención cuando la consulta requiere una receta concreta que el sistema no ha proporcionado.
- Generación de fichas técnicas y material formativo: a partir de una receta documentada, el modelo redacta explicaciones de técnicas y advertencias de seguridad alimentaria en varios idiomas.
- Integración en asistentes de cocina por voz o chat: el prompt de sistema por defecto delimita el dominio y la identidad del asistente, lo que facilita el despliegue en productos de marca blanca.
- Evaluación de fiabilidad factual en dominios especializados: el modelo sirve como caso de estudio para equipos que quieran medir y reducir la invención de detalles mediante DPO y abstención, con métricas publicadas y reproducibles.
- Despliegue local en estaciones de trabajo: la versión GGUF Q4_K_M permite ejecutar el asistente en llama.cpp, Ollama o LM Studio sin conexión, útil en cocinas o entornos con conectividad limitada.

## Benchmarks y rendimiento

Resultados de la model card con panel de tres jueces externos (gpt-oss-120b, Seed-OSS-36B-Instruct, Mistral-Small-3.2-24B; 2 de 3 deben coincidir), sobre 682 preguntas:

| Métrica (2 de 3 jueces) | Qwen3-8B base | v1 (reevaluado) | v2 |
|---|---|---|---|
| Inventa detalles sin receta mostrada (300) | 43,1% | 10,7% | 11,3% |
| Correcto con receta mostrada (290) | 85,9% | 93,1% | 93,4% |
| Correcto en preguntas generales (82) | 53,7% | 56,1% | 52,4% |

Las diferencias v1 vs v2 no son estadísticamente significativas (McNemar p = 0,83 / 1,0 / 0,58). Frente al base, la reducción de invención y la mejora con receta mostrada son significativas (p < 0,001).

Prueba de escalado de recetas (40 recetas fijas, fuera de entrenamiento; jueces gpt-oss-120b, Granite-4.2-30B y OLMo-3.1-32B, mayoría):

| Métrica | v1 | v2 |
|---|---|---|
| Aritmética correcta (de 40) | 24 | 30 |
| Huevos impares tratados sensatamente (de 13) | 3 | 13 |
| Especias y picante escalados con cautela (de 15) | 0 | 7 |
| Buena o parcialmente buena en conjunto (de 40) | 35 | 36 |

La sonda es pequeña: las repeticiones de la misma build mueven cada columna unos ±3, por lo que las diferencias pequeñas no son concluyentes; las filas de huevos y especias quedan fuera de ese margen.

Archivos cuantizados (v2, mismas 682 preguntas y panel; precisión completa vía vLLM, cuantizados vía llama.cpp):

| Métrica | Q4_K_M | Q6_K | Q8_0 |
|---|---|---|---|
| Inventa sin receta (precisión completa) | 14,0% (11,0%) | 12,7% (12,3%) | 11,7% (11,3%) |
| Correcto con receta (precisión completa) | 93,8% (93,4%) | 93,8% (93,1%) | 93,4% (93,8%) |
| Preguntas generales (precisión completa) | 47,6% (52,4%) | 53,7% (54,9%) | 53,7% (53,7%) |

Ningún archivo cuantizado difiere significativamente de la precisión completa (p mínimo = 0,11).

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 16,4 GB solo para pesos, más overhead de contexto y caché KV; se recomienda GPU con 24 GB o más.
- Cuantización Q8_0: aproximadamente 8,7 GB; Q6_K: aproximadamente 6,7 GB; Q4_K_M: aproximadamente 5,0 GB (estimaciones a partir del número de parámetros, no publicadas en la model card).
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para bf16; RTX 3090, RTX 4080 o GPUs con 8-12 GB para cuantizaciones GGUF.
- Cabe en GPU de consumo: sí, en RTX 4090 con bf16 y en GPUs de 8-12 GB con Q4_K_M o Q6_K.
- Opciones de despliegue: Transformers y vLLM para safetensors bf16; llama.cpp, Ollama y LM Studio para GGUF. El modelo es compatible con text-generation-inference y endpoints_compatible según los tags.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-8B Cooking Assistant v2 | 8,19B | no disponible | Cocina, abstención, escalado de recetas | Apache 2.0 | Hugging Face (safetensors + GGUF) |
| GLM-4-9B Cooking Assistant | no disponible (familia GLM-4-9B) | no disponible | Cocina | no disponible en la información | Hugging Face, Ollama |
| EuroLLM-9B Cooking Assistant | no disponible (familia EuroLLM-9B) | no disponible | Cocina, enfoque europeo | no disponible en la información | Hugging Face, Ollama |
| Olmo-3-7B Cooking Assistant | no disponible (familia Olmo-3-7B) | no disponible | Cocina | no disponible en la información | Hugging Face, Ollama |

Los tres modelos de la familia Cooking Assistant comparten el mismo enfoque de abstención y procedencia, pero cada tarjeta reporta su propio panel de jueces, por lo que los números no son directamente comparables entre sí.

## Limitaciones y advertencias

- Es un fine-tune no oficial de Qwen3-8B; no está hecho ni respaldado por Alibaba Cloud ni por el equipo de Qwen.
- El modelo no memoriza recetas: si la aplicación no le proporciona la receta, pedirá que se la faciliten en lugar de responder. Esto es intencionado, pero requiere que el sistema de recuperación de recetas funcione correctamente.
- Tasa de invención residual del 11,3% en preguntas que requieren una receta no mostrada; no es cero y debe monitorizarse en producción.
- En preguntas generales de cocina, el rendimiento es similar al base (52,4% frente a 53,7%), sin mejora significativa; el valor añadido se concentra en la lectura de recetas y la abstención.
- La sonda de escalado de recetas es pequeña (40 recetas) y las diferencias pequeñas no son concluyentes; el manejo de especias y picante solo es correcto en 7 de 15 casos.
- Riesgo de sesgo lingüístico y cultural: aunque se entrena en 26 idiomas, la evaluación se limita a 21 y no se detallan sesgos conocidos por idioma o cocina regional.
- Riesgo de alucinación en seguridad alimentaria: las recomendaciones sobre temperaturas, alérgenos o conservación deben validarse contra fuentes oficiales antes de usarse en producción.
- La licencia Apache 2.0 permite uso comercial, pero al derivar de Qwen3-8B conviene revisar las condiciones del modelo base y las de los datos de entrenamiento (documentos CC BY-SA en la prueba de memorización).
- El prompt de sistema por defecto se inyecta automáticamente cuando no se envía uno; las aplicaciones que necesiten otra identidad o dominio deben enviar su propio system prompt para sobrescribirlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HumanjavaEnterprises/Qwen3-8B-Cooking-Assistant
- Versión GGUF: https://huggingface.co/HumanjavaEnterprises/Qwen3-8B-Cooking-Assistant-GGUF
- GLM-4-9B Cooking Assistant: https://huggingface.co/HumanjavaEnterprises/GLM-4-9B-Cooking-Assistant
- EuroLLM-9B Cooking Assistant: https://huggingface.co/HumanjavaEnterprises/EuroLLM-9B-Cooking-Assistant
- Olmo-3-7B Cooking Assistant: https://huggingface.co/HumanjavaEnterprises/Olmo-3-7B-Cooking-Assistant
- Dataset de evaluación: https://huggingface.co/datasets/HumanjavaEnterprises/cooking-assistant-eval
- Modelo base Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B
