# DRUPEs/CherryPit-1.1-2B-GGUF

## Resumen

CherryPit-1.1-2B es un modelo de lenguaje causal de aproximadamente 2B parámetros desarrollado por DRUPEs (Dense Representation & Unified Parameter Encoding Systems) y publicado como cuantizaciones GGUF. Se construye sobre el modelo base openbmb/MiniCPM5-2B y es la segunda iteración de la familia CherryPit, tras la versión 1.0. Su foco principal es el desarrollo web y la composición de funcionalidades: la mejora más destacada respecto a 1.0 es la capacidad de combinar dos, tres o cuatro características en un mismo componente de una aplicación web, con incrementos de entre 1,5x y 4x en las tasas de éxito de los benchmarks WebApp1K Duo, Trio y Quartet.

El modelo mantiene el mismo tamano, arquitectura y velocidad que la versión 1.0 (arquitectura Llama estándar, contexto de 128K tokens), e incorpora mejoras en código, matemáticas y seguimiento de instrucciones. Está entrenado mediante rondas de aprendizaje por refuerzo sobre aplicaciones web multi-funcionalidad generadas, combinadas con auto-entrenamiento sobre sus propias respuestas correctas. Soporta tool calling a través de su plantilla de chat integrada y dispone de modo de razonamiento (thinking) activable o desactivable.

La relevancia actual del modelo radica en su orientación a despliegue on-device: con cuantizaciones que van desde 1,56 GB (Q4_K_M) hasta 5,04 GB (F16), es viable en hardware de consumo, y su licencia Apache 2.0 permite uso comercial sin restricciones adicionales. Está pensado para flujos de generación de código web, razonamiento matemático y agentes ligeros con tool calling.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Llama estándar (causal language model) |
| Parámetros totales | 2.516.756.480 (~2B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 128K tokens (131.072) |
| Tipos de cuantización | F16, Q8_0, Q6_K_L, Q6_K, Q5_K_M, Q4_K_M, Q2 (desaconsejado) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); safetensors bf16 en el repo del modelo completo |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer causal de tipo Llama estándar, con aproximadamente 2B parámetros. El contexto máximo es de 131.072 tokens. Parte del modelo base openbmb/MiniCPM5-2B y hereda sus características arquitectónicas fundamentales, sin modificaciones estructurales respecto a la versión 1.0 de CherryPit.

El entrenamiento de la versión 1.1 se centra en la composición de funcionalidades: se aplicó aprendizaje por refuerzo sobre aplicaciones web multi-funcionalidad generadas y pipelines de código multi-paso, evaluadas sobre combinaciones de piezas no vistas durante el entrenamiento. Se incluyeron rondas de auto-entrenamiento en las que el modelo aprendió de sus propias respuestas que pasaban los tests en funcionalidades combinadas, mezcladas con respuestas correctas de funcionalidad única y de Python para evitar olvido catastrófico. Los datos de entrenamiento web fueron generados internamente, sin usar WebApp1K. Adicionalmente, se calibró una nueva importance matrix para las cuantizaciones sobre las trazas de razonamiento largas del propio modelo a 8K de contexto, tratando los tokens especiales del chat como especiales.

## Capacidades

- Generación de texto conversacional en inglés.
- Generación de código, con énfasis en desarrollo web (React y componentes multi-funcionalidad).
- Razonamiento matemático, con modo thinking para problemas complejos.
- Modo de razonamiento (thinking) activable o desactivable mediante la plantilla de chat o el parámetro `enable_thinking`.
- Tool calling / function calling soportado a través de la plantilla de chat integrada.
- Seguimiento de instrucciones estrictas (evaluado con IFEval en modo strict).
- Composición de múltiples funcionalidades en un mismo componente (Duo, Trio, Quartet).
- Capacidad de no mencionar su propio nombre en respuestas ordinarias (corregido respecto a 1.0).

## Casos de uso

- Generación de componentes web multi-funcionalidad: el modelo puede producir un único componente React que combine dos, tres o cuatro características (por ejemplo, formulario con validación, carga diferida y estado persistente), con tasas de éxito del 28-49% en los benchmarks Duo/Trio/Quartet, adecuado para prototipado rápido y scaffolding.
- Asistente de código en editor local: con cuantización Q4_K_M (1,56 GB) puede ejecutarse en un portátil y ofrecer autocompletado y generación de funciones Python o JavaScript con HumanEval+ del 84,1%.
- Resolución de problemas matemáticos con razonamiento paso a paso: activando el modo thinking con 8K o más tokens nuevos, obtiene un 90,6% en MATH-500, útil para tutores automáticos o verificación de cálculos.
- Agente ligero con tool calling: la plantilla de chat integrada permite invocar funciones externas, lo que lo hace apto para asistentes que consultan APIs o bases de datos en entornos con recursos limitados.
- Despliegue on-device en aplicaciones de escritorio: mediante Ollama o LM Studio, el modelo puede integrarse en herramientas locales de asistencia sin conexión, con latencia baja gracias a su tamano reducido.
- Generación de pipelines de código multi-paso: entrenado específicamente en composición de pasos, puede encadenar transformaciones de datos o scripts de build en un solo flujo, útil para automatización de tareas de CI/CD ligeras.
- Filtrado y reescritura de instrucciones: con IFEval del 88,7% en modo strict, puede usarse para normalizar prompts o generar respuestas que sigan formatos estrictos en pipelines de preprocesamiento.

## Benchmarks y rendimiento

Resultados comparados con CherryPit-1.0, medidos en el mismo harness (pesos bf16 en vLLM):

| Benchmark | Configuración | CherryPit-1.0 | CherryPit-1.1 | Delta |
|---|---|---:|---:|---:|
| WebApp1K-React, 1 funcionalidad | sin thinking, 1.000 tareas | 81,9 | 82,7 | +0,8 |
| WebApp1K Duo, 2 funcionalidades | sin thinking, 1.000 tareas | 31,6 | 48,8 | +17,2 |
| WebApp1K Trio, 3 funcionalidades | sin thinking, 1.000 tareas | 16,8 | 44,9 | +28,1 |
| WebApp1K Quartet, 4 funcionalidades | sin thinking, 1.000 tareas | 6,6 | 28,3 | +21,7 |
| LiveCodeBench v6 | sin thinking, media de 4 | 36,6 | 38,3 | +1,7 |
| LiveCodeBench v6 | thinking, 8K | 45,7 | 47,4 | +1,7 |
| HumanEval+ | sin thinking, greedy | 82,9 | 84,1 | +1,2 |
| MBPP+ | sin thinking, greedy | 67,2 | 68,0 | +0,8 |
| MATH-500 | sin thinking, greedy | 87,8 | 90,6 | +2,8 |
| AIME 2025 + 2026 | thinking, 32K, 2 muestras cada uno | 70,0 | 67,5 | -2,5 (no significativo) |
| IFEval | strict, a nivel de prompt | 87,4 | 88,7 | +1,3 |

Notas del autor: el techo de Duo es aproximadamente 88,5 porque cerca del 11% de los ficheros de test no pueden superarse por ninguna respuesta (importan un fichero inexistente). En AIME, el modelo 1.1 resuelve 7 problemas que 1.0 falla y falla 8 que 1.0 resuelve (p = 0,50).

## Requisitos de hardware

- VRAM estimada para inferencia: Q4_K_M ~1,56 GB; Q5_K_M ~1,8 GB (estimado); Q6_K ~2,07 GB; Q6_K_L ~2,20 GB; Q8_0 ~2,68 GB; F16 ~5,04 GB.
- GPU recomendadas: cualquier GPU consumer con al menos 2-3 GB de VRAM libre para cuantizaciones Q4-Q6 (RTX 3060, RTX 4060, RTX 4090); para F16 se recomienda al menos 6 GB. En entornos de servidor, A100 o H100 no son necesarias pero funcionan.
- Cabe en GPU consumer: sí, en la práctica totalidad de GPU dedicadas modernas e incluso en iGPU con suficiente memoria compartida para Q4_K_M.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server con endpoint compatible OpenAI), Ollama (`ollama run hf.co/DRUPEs/CherryPit-1.1-2B-GGUF:Q4_K_M`), LM Studio. El autor menciona vLLM para la evaluación en bf16, aunque el repo distribuido es GGUF.
- Latencia y throughput estimados: no disponibles en la información proporcionada. El autor indica que la velocidad es la misma que la versión 1.0.
- Muestreo recomendado: temperature 1.0, top_p 0.95.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| CherryPit-1.1-2B | ~2B | 128K | Apache 2.0 | GGUF / safetensors | Foco en composición web, tool calling, thinking mode |
| CherryPit-1.0-2B | ~2B | 128K | Apache 2.0 | GGUF | Versión previa; peor en composición multi-funcionalidad |
| MiniCPM5-2B (base) | ~2B | no disponible | no disponible | safetensors | Modelo base sin el ajuste de DRUPEs |
| Modelos comparables de ~2B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de benchmarks cruzados en la información proporcionada |

No se han publicado comparativas directas con otros modelos de tamano similar (por ejemplo, Qwen2.5-1.5B o Gemma-2-2B) en la información disponible.

## Limitaciones y advertencias

- Solo soporta inglés; no se garantiza calidad en otros idiomas.
- Riesgo de alucinación inherente a modelos de 2B parámetros; no se han publicado evaluaciones específicas de factualidad.
- El modo thinking consume más tokens (recomendado 8K o más); respuestas más lentas y costosas en ese modo.
- Las cuantizaciones Q2 están desaconsejadas explícitamente por el autor por pérdida de calidad.
- El benchmark AIME muestra una ligera regresión no significativa (-2,5 puntos) respecto a 1.0; no se debe asumir mejora universal en matemáticas de competición.
- El techo del benchmark Duo es ~88,5 por limitaciones del propio dataset de evaluación, no del modelo.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base MiniCPM5-2B debe verificarse por si impone condiciones adicionales (no detalladas en la información proporcionada).
- Si se renderiza la plantilla de chat manualmente hacia `/completion`, hay que eliminar el `<s>` inicial para evitar doble token de inicio.
- No se han publicado resultados de benchmarks frente a modelos de otros desarrolladores, solo frente a CherryPit-1.0.

## Enlaces

- Modelo GGUF: https://huggingface.co/DRUPEs/CherryPit-1.1-2B-GGUF
- Pesos completos bf16: https://huggingface.co/DRUPEs/CherryPit-1.1-2B
- Versión anterior: https://huggingface.co/DRUPEs/CherryPit-1.0-2B-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-2B
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Ollama: https://ollama.com
- LM Studio: https://lmstudio.ai
