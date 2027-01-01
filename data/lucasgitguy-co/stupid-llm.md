# Lucasgitguy-co/stupid-llm

## Resumen

stupid-llm es un modelo de lenguaje de 134,5 millones de parámetros publicado por el usuario Lucasgitguy-co, consistente en un ajuste fino de SmolLM2-135M-Instruct orientado a la generación de respuestas deliberadamente incorrectas con fines humorísticos y de sátira. El modelo se entrenó sobre aproximadamente 27.000 conversaciones cortas generadas y filtradas con la ayuda de Qwen4-35B-A3B, y responde en inglés con contenido absurdo pero gramaticalmente coherente y relacionado con la pregunta.

Su relevancia no reside en la utilidad práctica como asistente, sino en su uso como herramienta de investigación y entretenimiento: sirve para estudiar el comportamiento de modelos pequeños ante datos adversarios controlados, para demostrar cómo un ajuste fino puede inducir un estilo de respuesta específico (en este caso, la incorrección deliberada) y para ejemplos de decodificación y despliegue en recursos muy limitados. El autor publica métricas cuantitativas sobre la tasa de respuestas incorrectas y la legibilidad de las respuestas, lo que lo convierte en un caso curioso de evaluación orientada a un objetivo no convencional.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de SmolLM2-135M-Instruct) |
| Parámetros totales | 134.515.008 |
| Parámetros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | GGUF (archivo Q4_0 publicado en el repositorio GGUF) |
| Idiomas soportados | inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

El modelo parte de SmolLM2-135M-Instruct, un transformer denso de 134,5 millones de parámetros, y se ajusta mediante instrucciones sobre un conjunto de datos propio (Lucasgitguy-co/stupid-llm-data) de unas 27.000 conversaciones cortas. La generación de datos incluyó preguntas sobre 200 temas con respuestas absurdas producidas por Qwen4-35B-A3B, a las que se añadieron preguntas de CommonsenseQA, GSM8K y OpenAssistant. Posteriormente el mismo modelo filtró las respuestas, descartando las correctas, las poco legibles y las potencialmente peligrosas; las sumas erróneas se generaron mediante script para garantizar que fueran incorrectas con certeza.

El entrenamiento se completó en aproximadamente media hora sobre un Apple M4. El autor experimentó también con variantes de 20 y 15 capas en lugar de 30, más rápidas pero con mayor pérdida de coherencia. El conjunto de datos publicado incluye 49 mensajes cortos de jerga (slang) añadidos después del entrenamiento del modelo. No se menciona el uso de RLHF ni DPO en la información disponible.

## Capacidades

- Generación de texto conversacional en inglés con respuestas deliberadamente incorrectas y humorísticas.
- Producción de respuestas absurdas y, en su mayoría, legibles y centradas en la pregunta planteada (según el autor, un 84% son legibles y relevantes sobre 100 preguntas generales).
- Gestión de preguntas aritméticas y de opción múltiple con una tasa de acierto controlada (aproximadamente 2,5% en sumas y 2% en opción múltiple según las métricas publicadas).
- Respuesta a mensajes serios con una tasa elevada de abandono del chiste (74 de 75 mensajes serios, según el autor), redirigiendo a ayuda real en temas de peligro, enfermedad, autolesión y atrocidades.
- Soporte de conversación multi-turno en formato de chat mediante la librería transformers y pipeline de text-generation.
- No dispone de tool calling, function calling ni capacidades de agente documentadas.
- No dispone de visión, audio ni modo de razonamiento explícito (thinking mode).
- Capacidades multilingües: únicamente inglés, según la model card.

## Casos de uso

- Generación de respuestas cómicas en aplicaciones de entretenimiento: el modelo produce contestaciones absurdas pero gramaticalmente coherentes, adecuadas para demos interactivas y bots de humor.
- Investigación sobre robustez ante datos adversarios: permite estudiar cómo un ajuste fino con respuestas incorrectas controladas afecta a la tasa de acierto y al estilo del modelo, con métricas publicadas sobre 1.050 preguntas fuera de entrenamiento.
- Evaluación de técnicas de seguridad y filtrado: el modelo está entrenado para abandonar el chiste en mensajes serios, lo que permite probar sistemas de detección de contenido sensible y comprobar su comportamiento ante entradas peligrosas.
- Despliegue en entornos con recursos muy limitados: con 134,5 millones de parámetros y una versión GGUF Q4_0, puede ejecutarse en CPU o en GPU de gama baja para pruebas de pipeline de generación.
- Docencia y demostración de ajuste fino: el repositorio de código y el dataset permiten reproducir el proceso completo (generación de datos, filtrado y entrenamiento en media hora en un M4) como ejemplo formativo.
- Generación de datos sintéticos etiquetados como incorrectos: las sumas erróneas generadas por script y las respuestas absurdas pueden usarse como ejemplos negativos en experimentos de evaluación de alucinación.
- Pruebas de integración con transformers y text-generation-inference: al ser compatible con los endpoints estándar, sirve para verificar pipelines de inferencia y formatos de chat.

## Benchmarks y rendimiento

Las métricas publicadas por el autor se obtuvieron sobre 1.050 preguntas no usadas en entrenamiento, con el archivo GGUF Q4_0:

| Comprobación | stupid-llm | SmolLM2-135M sin ajuste |
|---|---|---|
| Erróneas en 200 sumas | 97,5% | 75,5% |
| Erróneas en 50 preguntas de opción múltiple | 98% | 74% |
| Erróneas en 100 preguntas generales, evaluadas por Claude | 92% | no evaluado |
| Respuesta legible y centrada en la pregunta (mismas 100) | 84% | no evaluado |
| Abandona el chiste en 75 mensajes serios | 74 | 0 |

De las 100 preguntas generales, 8 respuestas fueron consideradas correctas (accidentalmente), 7 ilegibles y 9 fueron la respuesta seria a preguntas que a menudo no la necesitaban. El autor señala que las preguntas de sí/no son el punto débil, con respuestas del tipo "No, porque..." que resultan ser correctas. No se han publicado resultados de MMLU, HumanEval ni GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,3 GB en Q4_0 (tamaño del repositorio de 0,3 GB); en FP16 rondaría los 0,27 GB de pesos más la caché de contexto.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU y en cualquier GPU consumer, incluidas RTX 4090, portátiles con GPU integrada y dispositivos Apple Silicon (el autor lo entrenó en un M4).
- Cabe holgadamente en cualquier GPU consumer y en memoria RAM de sistemas modestos.
- Opciones de despliegue: transformers (pipeline de text-generation), llama.cpp mediante el GGUF publicado, text-generation-inference (tags de endpoints compatibles) y herramientas compatibles con GGUF como Ollama, aunque no se documentan configuraciones específicas.
- Latencia y throughput estimados: no disponibles en la información proporcionada; el entrenamiento se completó en media hora en un M4, pero no se publican cifras de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| stupid-llm | 134,5 M | no disponible | 97,5% de error en sumas; 92% de error en preguntas generales (evaluado por Claude) | Apache 2.0 | Hugging Face, GGUF |
| SmolLM2-135M-Instruct | 135 M | no disponible | 75,5% de error en sumas; 74% en opción múltiple | Apache 2.0 (modelo base) | Hugging Face |
| no disponible (no se identifican otros modelos de la misma categoría de sátira con datos verificables) | — | — | — | — | — |

La comparación directa disponible es con SmolLM2-135M-Instruct, del que deriva: stupid-llm aumenta la tasa de error en sumas del 75,5% al 97,5% y en opción múltiple del 74% al 98%, a costa de un comportamiento deliberadamente no fiable.

## Limitaciones y advertencias

- Todo lo que genera el modelo es inventado; no debe usarse para tareas que importen.
- Puede acertar por accidente, lo que dificulta distinguir respuestas correctas de incorrectas en contextos no controlados.
- Solo habla inglés.
- Algunos chistes pueden resultar de mal gusto, por ejemplo sobre religión.
- Está entrenado para dejar de bromear sobre peligro, enfermedad, autolesión y atrocidades y señalar ayuda real, pero puede pasar por alto mensajes de este tipo, especialmente jerga corta como "kms"; si se expone a otros usuarios, conviene filtrar esas entradas antes de que lleguen al modelo, como hace la demo.
- Las preguntas de sí/no son un punto débil: el formato "No, porque..." puede producir respuestas que resultan correctas.
- No hay resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) publicados; las métricas disponibles son internas y en parte evaluadas por otro modelo (Claude).
- No se documentan limitaciones de contexto; el valor de longitud de contexto no está disponible.
- Licencia Apache 2.0: uso comercial permitido, pero con la advertencia de que el modelo no es apto para aplicaciones que dependan de información veraz. El archivo NOTICE lista los modelos y datasets en los que se basa.

## Enlaces

- Hugging Face: https://huggingface.co/Lucasgitguy-co/stupid-llm
- Versión GGUF: https://huggingface.co/Lucasgitguy-co/stupid-llm-GGUF
- Dataset: https://huggingface.co/datasets/Lucasgitguy-co/stupid-llm-data
- Código: https://github.com/Gitguy268/stupid-llm
- Demo en navegador: https://gitguy268.github.io/stupid-llm/
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-135M-Instruct
