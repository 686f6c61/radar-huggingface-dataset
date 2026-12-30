# Fendrix-Studio/Gerard-AI-Joke-Fun-Edition

## Resumen
Gerard-AI-Joke-Fun-Edition (Fridge AI, versión 1.0.6 "Very Bad Edition") es un modelo conversacional de 1.543.714.304 parámetros publicados en formato GGUF por Fendrix Studio, un equipo de autoría francesa formada por personas menores de 17 años y de carácter no lucrativo. El propio autor lo describe explícitamente como una IA de broma, diseñada "para ser lo más inútil posible", y remite a su modelo Stera AI para usos serios.

El modelo se distribuye como pesos GGUF de 3,9 GB y está pensado para ejecutarse en LM Studio o en las aplicaciones propias del autor, que la model card señala como no disponibles o "coming soon". Su relevancia actual es, por tanto, la de un artefacto de parodia y de prueba de concepto de una comunidad pequeña, no la de un modelo apto para producción: no hay información sobre arquitectura, datos de entrenamiento, idiomas ni licencia.

La ficha se redacta con la información pública disponible (metadatos del Hub y model card), que es muy escasa y en gran parte humorística. Cualquier dato técnico no documentado se marca como no disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parámetros totales | 1.543.714.304 (según metadatos del Hub) |
| Parámetros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q4 (según la model card); no se detallan otras variantes |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento
No se ha publicado información sobre la arquitectura del modelo: ni el tipo de transformer, ni el número de capas, ni si emplea mecanismos de atención alternativos. El tamaño de 1,5B parámetros y la distribución en GGUF Q4 sugieren un modelo pequeño orientado a inferencia local, pero es una inferencia por tamaño, no un dato documentado.

Tampoco se documenta el entrenamiento: no hay número de tokens, composición del dataset, ni información sobre ajuste por instrucciones, RLHF o DPO. La model card no menciona innovaciones técnicas y se limita a constatar que el objetivo declarado es producir respuestas incorrectas y conversación de broma. No hay información verificable sobre el proceso de construcción de los pesos.

## Capacidades
- Conversación general de un solo turno o multi-turno: la model card lo describe como chatbot conversacional; no se garantiza coherencia ni el seguimiento del tema (la propia tabla de benchmarks bromea con "¿pero de qué estábamos hablando?").
- Generación de texto en estilo humorístico y de parodia, con alta confianza y baja fiabilidad declarada.
- No hay evidencia documentada de soporte de tool calling, function calling ni agentes.
- No hay evidencia documentada de razonamiento matemático fiable: la propia model card cita un 12 % en sumas básicas.
- No hay evidencia documentada de visión, audio ni modo de razonamiento explícito.
- Multilingüismo: no disponible. La model card está en inglés y menciona al autor en Francia, pero no declara idiomas soportados.

## Casos de uso
- Demostraciones de humor y parodia: usar el modelo como ejemplo de chatbot deliberadamente poco fiable en talleres, charlas o vídeos sobre IA, aprovechando que el autor declara que no sirve para trabajo serio.
- Prueba de despliegue local de GGUF: al ser un archivo de 3,9 GB en Q4, sirve para validar el flujo completo de carga y ejecución en LM Studio, llama.cpp u Ollama en un equipo doméstico, con fines de aprendizaje de la cadena de herramientas.
- Material docente sobre riesgos de modelos no documentados: ilustra por qué un modelo sin licencia, sin idiomas declarados y sin benchmarks es inadecuado para producción, usando la propia model card como estudio de caso.
- Integración de prueba en prototipos propios de Fendrix Studio: la model card menciona las aplicaciones Gérard AI (no disponible) y Stera OS (próximamente), de modo que el modelo encaja como componente de prueba de esos clientes de chat.
- Evaluación de calidad de respuesta en contextos de baja relevancia: útil para probar políticas de filtrado, moderación o manejo de respuestas incoherentes en interlocutores conversacionales.
- Ejercicio de benchmarking en comunidad: la model card propone una tabla de rendimiento "totalmente real" con métricas humorísticas; puede reproducirse para comparar con modelos pequeños reales y discutir la delimitación entre evaluación y broma.
- No se recomienda su uso en atención al cliente, generación de código, matemáticas, medicina, educación ni cualquier escenario con consecuencias reales; el propio autor lo desaconseja explícitamente.

## Benchmarks y rendimiento
La única tabla publicada está en la model card como broma, con métricas no estándar y resultados que el autor califica de "científicamente poco fiables". El resultado de la suma básica (12 %) y el de "escribir código que compile" (3 %) coinciden con la advertencia del autor de que el modelo responde mal a propósito. No hay resultados de MMLU, HumanEval, GSM8K ni de ningún benchmark reconocido.

| Benchmark (fuente: model card) | Fridge AI | Ornithorhynchus anatinus | Un estuche |
|---|---|---|---|
| Matemáticas (suma básica) | 12 % | 14 % | 0 % |
| Geografía | "Lyon" | 42 | N/A |
| Código que compila | 3 % | 1 % | 0 % |
| Confianza | 100 % | 0 % | 100 % |
| Mantener el tema | "¿de qué hablábamos?" | No | Sí |
| Ser un buen amigo | "Sorprendentemente alto" | Bajo | Alto |

Estos datos son humorísticos y no deben interpretarse como comparaciones de rendimiento. No se han publicado resultados de benchmarks fiables en la información disponible.

## Requisitos de hardware
- Tamaño de pesos: 3,9 GB en el repositorio (GGUF, Q4 según la model card), lo que cabe en GPU de consumo de gama media-alta, por ejemplo una RTX 3060 de 12 GB o una RTX 4090 con amplio margen.
- VRAM estimada para inferencia: aproximadamente 4-6 GB con cuantización Q4, según la memoria de caché de contexto configurada; no hay datos oficiales de longitud de contexto.
- GPU recomendadas: cualquier GPU con 6 GB o más para Q4; también es viable en CPU con llama.cpp, aunque el rendimiento no está documentado.
- Opciones de despliegue: LM Studio (mencionado explícitamente por el autor), llama.cpp u Ollama por ser GGUF, y cualquier servidor compatible con el formato GGUF; la model card no documenta vLLM ni TGI.
- Latencia y throughput: no disponibles.
- No hay datos de consumo para cuantizaciones Q8, Q6 o F16.

## Comparativa con modelos similares
| Modelo | Parámetros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| Gerard-AI-Joke-Fun-Edition (Fridge AI) | 1,543B | no disponible | no disponible | Publicado, GGUF Q4, 557 descargas |
| Stera AI (mismo autor) | no disponible | no disponible | no disponible | Recomendado por el autor como versión seria |
| "Fridge-AI-Fun-Edition" (mencionado como tag/hermano) | no disponible | no disponible | no disponible | No disponible en la información proporcionada |

No se dispone de datos de benchmarks comparativos con modelos de la misma categoría (por ejemplo, familias Qwen, Llama o Gemma de tamaño 1,5B), por lo que la comparativa técnica no está disponible.

## Limitaciones y advertencias
- El autor declara explícitamente que es una IA de broma: no debe usarse para trabajos serios, deberes, medicina ni decisiones de ninguna clase.
- Sin licencia declarada en el Hub: no se puede asumir permiso de uso comercial, redistribución ni modificación. Es un riesgo legal relevante.
- No hay información sobre idiomas soportados, por lo que no se puede garantizar calidad en castellano ni en ningún otro idioma.
- La propia model card sugiere que el modelo produce respuestas incorrectas con alta confianza (confianza del 100 % con precisión del 12 % en sumas), lo que implica un riesgo elevado de alucinación.
- No hay datos sobre sesgos, composición del dataset ni evaluación de seguridad.
- Sin arquitectura ni proceso de entrenamiento documentados, no es auditable ni reproducible.
- Sin longitud de contexto publicada, no es posible planificar tareas de contexto largo.
- El número de descargas (557) y likes (2) indica una base de usuarios mínima; no existe comunidad que reporte fallos.
- Las aplicaciones asociadas (Gérard AI, Stera OS) no están disponibles o figuran como "próximamente" según la model card.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Fendrix-Studio/Gerard-AI-Joke-Fun-Edition
- Stera AI (modelo recomendado por el autor): https://huggingface.co/Fendrix-Studio/Stera-AI
- Vídeo de demostración de Stera OS: https://huggingface.co/Fendrix-Studio/Stera-AI/resolve/main/Stera%20OS.mp4
- Aplicación Stera AI (próximamente): https://stera-ai-fendrix-studio.netlify.app/
- LM Studio: https://lmstudio.ai/
