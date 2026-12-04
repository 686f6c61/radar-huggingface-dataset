# DRUPEs/CherryPit-1.1-2B

## Resumen

CherryPit-1.1-2B es un modelo de lenguaje causal de aproximadamente 2.000 millones de parámetros desarrollado por DRUPEs (Dense Representation & Unified Parameter Encoding Systems) como un ajuste fino del modelo base openbmb/MiniCPM5-2B. Se trata de la segunda iteración de la familia CherryPit, y su foco principal es la composición de funcionalidades: la capacidad de generar componentes de software que integran varias características simultáneamente, un escenario sensiblemente más difícil que generar una sola funcionalidad aislada.

La mejora más destacada respecto a la versión 1.0 se concentra en tareas de desarrollo web con múltiples features en un mismo componente, donde el modelo pasa de un 31,6% a un 48,8% en escenarios de dos funcionalidades, de un 16,8% a un 44,9% en tres y de un 6,6% a un 28,3% en cuatro. Estas ganancias se han medido sobre WebApp1K, un benchmark que el modelo no ha visto durante el entrenamiento, ya que los datos de entrenamiento fueron tareas generadas internamente por el autor.

El modelo mantiene la arquitectura Llama estándar del base, con una ventana de contexto de 128K tokens, soporte de tool calling a través de su plantilla de chat integrada y licencia Apache 2.0. Está pensado para despliegue en dispositivo y entornos con recursos limitados, con pesos en bf16 para transformers y vLLM, y una versión GGUF separada para llama.cpp, Ollama y LM Studio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal estandar tipo Llama |
| Parametros totales | 2.516.756.480 (~2B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128K tokens (131.072) |
| Tipos de cuantizacion | bf16 en el repo principal; GGUF disponible en repo separado (DRUPEs/CherryPit-1.1-2B-GGUF) |
| Idiomas soportados | Ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); GGUF en repo aparte |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer causal estándar de tipo Llama, heredada directamente de MiniCPM5-2B, sin modificaciones estructurales respecto al base. Con 2.516.756.480 parámetros en safetensors y un tamaño de repositorio de 5,0 GB, se trata de un modelo denso (no MoE) orientado a inferencia en dispositivo y a bajo coste de despliegue.

El entrenamiento de la versión 1.1 se articula en torno a lo que el autor denomina entrenamiento de composición: aprendizaje por refuerzo sobre aplicaciones web multi-funcionalidad generadas y pipelines de código de varios pasos, complementado con rondas de autoaprendizaje en las que el modelo se entrena con sus propias respuestas que superaron los tests en funcionalidades combinadas, mezcladas con sus respuestas correctas de una sola funcionalidad y de Python para evitar el olvido catastrófico. Los datos de entrenamiento web fueron generados íntegramente por el autor y nunca incluyeron WebApp1K, lo que respalda que las ganancias en Duo, Trio y Quartet se midan sobre un benchmark no visto. También se corrigió el prompt por defecto para que el modelo solo se presente cuando se le pregunta quién es.

## Capacidades

- Generación de texto conversacional en inglés con plantilla de chat integrada.
- Generación de código, con especial énfasis en desarrollo web (componentes React) y pipelines de código multi-paso.
- Composición de funcionalidades: integración de dos, tres o cuatro características en un mismo componente, área donde se concentra la mejora de la versión 1.1.
- Razonamiento matemático, incluyendo modo thinking con presupuestos largos (hasta 32K tokens en las evaluaciones).
- Tool calling / function calling soportado a través de la plantilla de chat integrada.
- Modo thinking activado por defecto en la plantilla; puede desactivarse con `enable_thinking=False` (o `chat_template_kwargs` en vLLM) para respuestas cortas y directas.
- Capacidades multilingües limitadas: solo inglés según la model card.

## Casos de uso

- Generación de componentes React con varias funcionalidades integradas: el modelo está específicamente entrenado para combinar features en un mismo componente, con tasas de éxito del 48,8% en dos features y 44,9% en tres sobre WebApp1K, lo que lo hace adecuado para scaffolding de interfaces con requisitos compuestos.
- Asistente de código en editor o IDE: con 2B parámetros y pesos bf16 de 5 GB, puede ejecutarse en hardware modesto y ofrecer autocompletado y generación de funciones con tool calling para consultar documentación o APIs.
- Automatización de pipelines de código multi-paso: su entrenamiento en pipelines de varios pasos y su ventana de 128K tokens permiten encadenar tareas de refactorización, test y corrección dentro de un mismo contexto.
- Razonamiento matemático con modo thinking: para problemas que requieren cadenas de razonamiento largas, el modo thinking con presupuesto de hasta 32K tokens permite abordar ejercicios de competición (AIME) y problemas de MATH-500 con un rendimiento del 90,6% en este último sin thinking.
- Despliegue en dispositivo y edge computing: el tamaño de 2B y la disponibilidad de GGUF para llama.cpp, Ollama y LM Studio permiten ejecutarlo en portátiles y equipos sin GPU dedicada para tareas de asistencia local.
- Prototipado rápido de aplicaciones web: con WebApp1K de una sola funcionalidad al 82,7%, es útil para generar borradores de componentes que luego se refinan manualmente, reduciendo el tiempo de arranque de prototipos.
- Evaluación de instruction following en producción: con un 88,7% en IFEval strict a nivel de prompt, puede emplearse en tareas donde el cumplimiento estricto de instrucciones de formato es crítico.

## Benchmarks y rendimiento

Resultados publicados por el autor, comparando CherryPit-1.1 con CherryPit-1.0 sobre el mismo harness (bf16 en vLLM, mismos prompts y semillas):

| Benchmark | Configuracion | CherryPit-1.0 | CherryPit-1.1 | Delta |
|---|---|---:|---:|---:|
| WebApp1K-React, 1 feature | sin thinking, 1.000 tareas | 81,9 | 82,7 | +0,8 |
| WebApp1K Duo, 2 features | sin thinking, 1.000 tareas | 31,6 | 48,8 | +17,2 |
| WebApp1K Trio, 3 features | sin thinking, 1.000 tareas | 16,8 | 44,9 | +28,1 |
| WebApp1K Quartet, 4 features | sin thinking, 1.000 tareas | 6,6 | 28,3 | +21,7 |
| LiveCodeBench v6 | sin thinking, media de 4 | 36,6 | 38,3 | +1,7 |
| LiveCodeBench v6 | thinking, 8K | 45,7 | 47,4 | +1,7 |
| HumanEval+ | sin thinking, greedy | 82,9 | 84,1 | +1,2 |
| MBPP+ | sin thinking, greedy | 67,2 | 68,0 | +0,8 |
| MATH-500 | sin thinking, greedy | 87,8 | 90,6 | +2,8 |
| AIME 2025 + 2026 | thinking, 32K, 2 muestras c/u | 70,0 | 67,5 | -2,5 (no significativo) |
| IFEval | strict, nivel de prompt | 87,4 | 88,7 | +1,3 |

El autor indica que ninguna fila empeoró de forma significativa según tests de signos pareados por ítem, y que la caída en AIME no es significativa. No se han publicado comparaciones con modelos de otros autores en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: en torno a 5 GB para los pesos (2,5B parámetros a 2 bytes), más overhead de KV cache; con contexto de 128K el consumo de KV cache crece de forma considerable y conviene limitar `--max-model-len` (el ejemplo de vLLM usa 32.768).
- Cuantización GGUF: disponible en repo separado para reducir huella y permitir ejecución en CPU.
- GPU recomendadas: el modelo cabe con holgura en GPUs consumer como RTX 3060 12 GB, RTX 4060 Ti 16 GB o RTX 4090; para contexto largo conviene una A100 o H100 por el tamaño de la KV cache.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 8 GB en bf16 con contexto moderado, y en CPU vía GGUF.
- Opciones de despliegue: transformers, vLLM (`vllm serve DRUPEs/CherryPit-1.1-2B --max-model-len 32768`), llama.cpp, Ollama y LM Studio mediante el repo GGUF; también es compatible con text-generation-inference y endpoints.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| CherryPit-1.1-2B | ~2B | 128K | Apache 2.0 | HF (safetensors + GGUF) | Foco en composición de features web |
| CherryPit-1.0-2B | ~2B | 128K | Apache 2.0 | HF | Versión anterior; peor en Duo/Trio/Quartet |
| MiniCPM5-2B (base) | ~2B | no disponible | no disponible | HF (openbmb) | Modelo base sin el ajuste de composición |

No se dispone de datos de benchmarks de MiniCPM5-2B ni de otros modelos de 2B en la información proporcionada para establecer una comparación cuantitativa cruzada. La comparativa se limita a la evolución interna de la familia CherryPit.

## Limitaciones y advertencias

- Es un modelo de 2B parámetros: puede responder con seguridad a cuestiones en las que está equivocado; conviene verificar las respuestas relevantes.
- La composición de funcionalidades mejora notablemente pero no está resuelta: cuatro features en un mismo componente pasan el 28% de las veces frente al 83% con una sola.
- El razonamiento matemático con presupuesto largo (thinking de 32K tokens) está a la par que la versión 1.0, no mejor; en AIME se observó una caída de 2,5 puntos no significativa.
- Con thinking desactivado, aproximadamente 1 de cada 20 respuestas a preguntas del tipo "¿qué modelo eres?" sigue dando el nombre del modelo base.
- Solo probado en inglés; no hay evidencia de rendimiento en otros idiomas.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías sobre exactitud ni idoneidad para producción.
- El harness de evaluación se corrigió respecto a la versión 1.0 (las evaluaciones de ruta de texto recibían dos tokens de inicio), por lo que los números de 1.0 en esta ficha difieren de su model card original.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DRUPEs/CherryPit-1.1-2B
- Versión GGUF: https://huggingface.co/DRUPEs/CherryPit-1.1-2B-GGUF
- Versión anterior: https://huggingface.co/DRUPEs/CherryPit-1.0-2B
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-2B
