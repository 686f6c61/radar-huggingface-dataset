# Fendrix-Studio/Fridge-AI-Fun-Edition

## Resumen

Fridge AI Fun Edition (también publicado como Fridge AI Version 1.0.6, subtitulado "Very Bad Edition") es un modelo conversacional de 1.500 millones de parámetros distribuido en formato GGUF por Fendrix Studio, un equipo francés de personas menores de 17 años que se define como organización sin ánimo de lucro. El propio autor lo describe explícitamente como un modelo broma, diseñado para dar respuestas incorrectas y sin utilidad práctica, y remite a su modelo Stera AI para usos serios. La model card lo califica como chatbot de 1,5B en cuantización Q4.

Su relevancia no es técnica sino de ecosistema: sirve como ejemplo de publicación en el Hub con etiquetas de parodia, compatibilidad con endpoints y despliegue sencillo en LM Studio, y muestra cómo se etiquetan modelos no orientados a producción. No hay información sobre arquitectura interna, datos de entrenamiento, idiomas o licencia más allá de los metadatos del Hub.

El repositorio ocupa 3,9 GB, cuenta con unas 555 descargas y 2 likes, y fue actualizado el 27 de diciembre de 2026. La información disponible sobre el modelo es muy limitada y todos los datos ausentes se indican como no disponibles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parámetros totales | 1.543.714.304 (metadatos del Hub) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q4 (según la model card); formato GGUF |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La información disponible no especifica la arquitectura del modelo (transformer, MoE, híbrida u otra), ni detalles del entrenamiento: número de tokens, composición del dataset, técnicas de alineación como RLHF o DPO, ni innovaciones técnicas. Los únicos datos verificables son el recuento de parámetros de los metadatos del Hub (1.543.714.304) y el formato de distribución GGUF con una cuantización Q4 mencionada en la model card.

La model card indica que el modelo se distribuye como chatbot conversacional y que está etiquetado con "endpoints_compatible" en el Hub. No se documenta ningún método de decodificación especulativa, atención lineal ni optimización de inferencia.

## Capacidades

- Generación de texto conversacional en modo chat, según la etiqueta "conversational" del Hub.
- El autor declara explícitamente que el modelo está pensado para producir respuestas incorrectas y no fiables.
- Compatibilidad con endpoints según la etiqueta "endpoints_compatible" del Hub.
- No hay información sobre soporte de tool calling, function calling, agentes, razonamiento multi-paso, matemáticas, código, visión o audio.
- No hay información sobre capacidades multilingües ni sobre idiomas concretos.
- No se documenta ningún modo de razonamiento ni etiquetas think.

## Casos de uso

- Demostración y pruebas de carga en LM Studio: el modelo se puede cargar en LM Studio siguiendo el procedimiento descrito por el autor, útil para verificar el flujo de importación de GGUF y la interfaz de chat.
- Pruebas de integración con endpoints compatibles: al estar etiquetado como "endpoints_compatible", permite comprobar el cableado de clientes que consumen una API de chat sin depender de la calidad de las respuestas.
- Evaluación de flujos de cuantización GGUF en pipelines propios: sirve como caso de prueba de carga de pesos de 1,5B en Q4 con un repositorio de tamaño reducido (3,9 GB).
- Educación sobre riesgos de modelos no verificados: el modelo ilustra cómo un artefacto publicado en el Hub puede carecer de licencia, idiomas y documentación técnica, y por qué conviene revisar los metadatos antes de desplegar.
- Ejercicios de evaluación de calidad de respuestas: útil para construir rúbricas que detecten respuestas incorrectas o incoherentes en un banco de pruebas interno.
- Pruebas de interfaz de usuario en aplicaciones de chat experimentales: el autor menciona una aplicación Stera AI "coming soon" que carga el modelo; puede servir para validar esa integración.

## Benchmarks y rendimiento

La model card incluye una tabla titulada "Totally Real Performance Benchmarks" que el propio autor describe como científicamente no fiable y de broma. No son resultados medidos y no deben interpretarse como benchmarks reales.

| Benchmark (según la model card, no fiable) | Fridge AI | Ornithorhynchus anatinus | A pencil case |
|---|---|---|---|
| Math (basic addition) | 12% | 14% | 0% |
| Geography | Lyon | 42 | N/A |
| Writing code that compiles | 3% | 1% | 0% |
| Confidence | 100% | 0% | 100% |
| Staying on topic | Wait, what was the topic? | No | Yes |
| Being a good friend | Surprisingly high | Low | High |

No se han publicado resultados de benchmarks reales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa, un modelo de ~1,54B parámetros en Q4 ocupa del orden de 1 GB de pesos, pero el dato no está confirmado por el autor.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: no confirmado; el repositorio de 3,9 GB sugiere que el artefacto completo podría cargarse en GPUs de consumo con suficiente memoria, pero no hay datos oficiales.
- Opciones de despliegue: LM Studio (documentado por el autor), aplicaciones Stera AI (no disponibles todavía) y cualquier runtime compatible con GGUF según el formato; no se documentan vLLM, llama.cpp, Ollama ni TGI de forma explícita.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No hay información suficiente para comparar con modelos de la misma categoría. El autor menciona Stera AI, su modelo serio, pero no se proporcionan especificaciones de ese modelo en la información disponible.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Fridge AI Fun Edition | 1.543.714.304 | no disponible | no disponible | GGUF en el Hub |
| Stera AI (Fendrix Studio) | no disponible | no disponible | no disponible | mencionado por el autor |
| Alternativas de 1,5B | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El autor declara que el modelo es una broma y que no debe usarse para trabajo serio, tareas escolares, medicina ni decisiones cotidianas.
- Riesgo de alucinación muy alto por diseño: la model card indica que el objetivo es dar respuestas incorrectas.
- Licencia no disponible: no se puede asumir permiso de uso comercial ni redistribución sin consultar al autor.
- Idiomas no especificados: no se garantiza soporte de castellano ni de otros idiomas.
- Contexto, arquitectura y procedencia de los datos no documentados: imposible auditar sesgos o trazas de entrenamiento.
- Los "benchmarks" publicados son satíricos y no deben citarse como resultados reales.
- No apto para producción ni para integraciones donde la corrección de las respuestas sea crítica.

## Enlaces

- Hugging Face: https://huggingface.co/Fendrix-Studio/Fridge-AI-Fun-Edition
- Modelo Stera AI del mismo autor: https://huggingface.co/Fendrix-Studio/Stera-AI
- Vídeo de demostración de Stera OS: https://huggingface.co/Fendrix-Studio/Stera-AI/resolve/main/Stera%20OS.mp4
- Aplicación Stera AI (anunciada como "coming soon"): https://stera-ai-fendrix-studio.netlify.app/
- LM Studio: https://lmstudio.ai/
