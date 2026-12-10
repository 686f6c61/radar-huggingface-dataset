# irtiqa-research/PromptMate-GGUF

## Resumen

PromptMate v1.0 es un modelo de lenguaje especializado en la generación y mejora de prompts, desarrollado por IRTIQA Research & Innovation Private Limited (Chennai, India). Se trata de un fine-tuning del modelo base Qwen3-0.6B, con 596 millones de parámetros, cuyo propósito es transformar peticiones informales o incompletas del usuario en prompts estructurados y claros que mejoren la interacción con otros sistemas de IA. El modelo produce respuestas organizadas en cinco secciones fijas: Role, Context, Task, Constraints y Output Format.

La relevancia de este modelo radica en su enfoque de despliegue local: al ser un modelo pequeño (0,6B), puede ejecutarse en hardware de consumo y en entornos sin conectividad, lo que lo hace adecuado para herramientas de asistencia en la escritura de prompts integradas en flujos de trabajo personales o de equipo. La distribución en formato GGUF facilita su uso con llama.cpp y Ollama, y la licencia Apache-2.0 permite uso comercial sin restricciones adicionales.

Esta ficha documenta la versión GGUF del modelo, publicada en diciembre de 2026. El modelo completo en precisión nativa está disponible en el repositorio PromptMate del mismo autor. La evaluación publicada por el autor se limita a 50 peticiones de validación y no establece mejoras de rendimiento en modelos downstream.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3-0.6B) |
| Parametros totales | 596.049.920 (aproximadamente 0,6B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | F16, BF16, Q8_0, Q4_K_M |
| Idiomas soportados | Ingles |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors en el repositorio del modelo base) |

## Arquitectura y entrenamiento

PromptMate se construye sobre Qwen3-0.6B, un transformer decoder-only denso de 596 millones de parámetros. El fine-tuning está orientado a una tarea concreta: la reescritura de peticiones informales en prompts estructurados con cinco secciones (Role, Context, Task, Constraints, Output Format). La model card no detalla el volumen de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. Sí se indica que los objetivos de entrenamiento se derivaron de salidas de otros modelos, lo que conviene revisar antes de reutilizar el material de entrenamiento.

El modelo utiliza la plantilla de chat ChatML de Qwen3 con un bloque think vacío tras la etiqueta del asistente, y no emplea system prompt. La evaluación publicada se realizó con decodificación greedy, un límite de 500 tokens de generación y llama.cpp sobre Apple Silicon. No se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de prompts estructurados a partir de peticiones informales, con cinco secciones fijas: Role, Context, Task, Constraints y Output Format.
- Mejora y reescritura de prompts existentes para aumentar su claridad y especificidad.
- Generación de texto en inglés con formato conversacional (plantilla ChatML).
- Ejecución local en entornos con recursos limitados gracias a su tamaño reducido.
- Compatibilidad con llama.cpp y Ollama; vLLM y Transformers se listan como runtimes compatibles pero no fueron probados por el autor en la v1.0.
- No se documentan capacidades de tool calling, function calling, razonamiento multi-paso, agentes, visión, audio ni modo thinking activo.

## Casos de uso

- Asistencia en la escritura de prompts para herramientas de IA generativa: el modelo convierte una idea breve en un prompt con rol, contexto, tarea, restricciones y formato de salida, lo que reduce la iteración manual del usuario.
- Integración en interfaces de chat o asistentes de escritorio: al ejecutarse con Ollama o llama.cpp en hardware de consumo, puede incorporarse como función de "mejorar prompt" dentro de una aplicación local sin depender de servicios en la nube.
- Estandarización de prompts en equipos: permite homogeneizar la estructura de las instrucciones que un equipo envía a distintos modelos, facilitando la revisión y el mantenimiento de bibliotecas de prompts.
- Preprocesamiento en pipelines de generación: puede actuar como paso previo que normaliza la entrada del usuario antes de enviarla a un modelo mayor, mejorando la especificidad de la petición.
- Formación y documentación: útil para generar ejemplos de prompts bien estructurados en materiales didácticos sobre ingeniería de prompts.
- Prototipado rápido en entornos sin conectividad: su tamaño (397 MB en Q4_K_M) permite desplegarlo en portátiles y dispositivos con recursos limitados para pruebas de concepto.
- Herramientas de productividad personal: integrado en editores de texto o navegadores mediante llama.cpp, puede ofrecer reescritura de instrucciones en tiempo real.

## Benchmarks y rendimiento

Evaluación del autor sobre 50 peticiones de validación, decodificación greedy, límite de 500 tokens y llama.cpp en Apple Silicon:

| Formato | Las 5 secciones completas | Token-F1 | Tamano |
|---|---|---|---|
| F16 | 92% | 0,367 | 1,2 GB |
| BF16 | 92% | 0,367 | 1,2 GB |
| Q8_0 | 92% | 0,366 | 639 MB |
| Q4_K_M | 86% | 0,362 | 397 MB |

Las cinco secciones objetivo son Role, Context, Task, Constraints y Output Format. El autor advierte que estos resultados son iniciales y no establecen mejoras de rendimiento downstream en todos los modelos de IA.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,2 GB en F16/BF16, 639 MB en Q8_0 y 397 MB en Q4_K_M, a los que hay que sumar el espacio para el contexto y el runtime.
- GPU recomendadas: cualquier GPU de consumo con al menos 4 GB de VRAM es suficiente; también funciona en CPU. No se requieren A100 ni H100.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU moderna (GTX 1060 6 GB, RTX 3060, RTX 4090, Apple Silicon, etc.).
- Opciones de despliegue: llama.cpp (probado por el autor), Ollama, vLLM y Transformers (listados como compatibles, no probados en la v1.0).
- Latencia y throughput: no disponibles. La evaluación se realizó en Apple Silicon con llama.cpp, pero no se publican métricas de latencia ni tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PromptMate v1.0 (GGUF) | 0,6B | No disponible | Generación de prompts estructurados | Apache-2.0 | Hugging Face (repo indicado como privado en la model card) |
| Qwen3-0.6B (base) | 0,6B | No disponible en la información | Modelo generalista | Apache-2.0 | Hugging Face |
| Alternativas especializadas en prompts de tamaño similar | No disponible | No disponible | Generación de prompts | No disponible | No disponible |

No se dispone de información sobre otros modelos especializados en generación de prompts con los que establecer una comparación cuantitativa fiable.

## Limitaciones y advertencias

- Al ser un modelo de 0,6B parámetros, puede generar detalles que no estaban presentes en la petición original (alucinación de contexto).
- Está especializado en estructuración de prompts, no en conversación general; su uso fuera de ese dominio producirá resultados pobres.
- Los prompts generados deben revisarse antes de usarlos en flujos de trabajo importantes.
- El soporte actual se centra en inglés; no se documenta soporte multilingüe.
- Las capacidades futuras descritas en la hoja de ruta son direcciones planificadas, no funcionalidades disponibles en la v1.0.
- Los objetivos de entrenamiento se derivaron de salidas de otros modelos; conviene revisar los términos aplicables antes de contribuir o reutilizar el material de entrenamiento.
- La model card indica que los repositorios están actualmente privados, por lo que los comandos de descarga requieren acceso público o autenticación en Hugging Face.
- La licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantías sobre el rendimiento downstream.
- No se han publicado métricas de latencia, throughput ni evaluación en benchmarks estándar (MMLU, HumanEval, GSM8K).

## Enlaces

- Repositorio GGUF: https://huggingface.co/irtiqa-research/PromptMate-GGUF
- Modelo completo en precisión nativa: https://huggingface.co/irtiqa-research/PromptMate
- Modelo base Qwen3-0.6B: https://huggingface.co/Qwen/Qwen3-0.6B
- Sitio del desarrollador: https://irtiqa.in/
- Formulario de contribución al dataset: https://docs.google.com/forms/d/e/1FAIpQLScr3_IcrLm0KO967sWVBJcjiWFCxpxjVmsJwOVB3YN6rbKz9Q/viewform
- Formulario de feedback del modelo: https://docs.google.com/forms/d/e/1FAIpQLSf8F1DnifKAI2SsXqGyBTZUiAu1XmEUqHMGZvinlxK6KosDUg/viewform
- Contacto: venkat@irtiqa.in
