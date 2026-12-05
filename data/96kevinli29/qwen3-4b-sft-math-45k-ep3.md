# 96kevinli29/Qwen3-4B-SFT-Math-45k-ep3

## Resumen

Qwen3-4B-SFT-Math-45k-ep3 es un checkpoint de ajuste fino supervisado (SFT) de Qwen3-4B-Base, desarrollado por 96kevinli29 junto con la comunidad Sea-Fill. El modelo se ha entrenado durante tres épocas con ajuste fino de todos los parámetros sobre un subconjunto de 45.000 filas del dataset OpenR1-Math-220k, orientado a razonamiento matemático con cadenas de pensamiento largas (etiquetas think) seguidas de una respuesta final en formato boxed.

Se trata de un modelo de 4.411.424.256 parámetros (aproximadamente 4,4 mil millones) con arquitectura transformer causal derivada de Qwen3, publicado bajo licencia Apache 2.0. Su propósito es servir como checkpoint de investigación para reproducir el barrido de épocas del entrenamiento original y estudiar cómo evoluciona un modelo con warm-start a medida que se acumulan épocas de SFT.

Es relevante ahora porque el autor recomienda el checkpoint de la época 2 (Qwen3-4B-SFT-Math) como versión principal, y esta época 3 se publica explícitamente para reproducibilidad y análisis. No incorpora etapa de RL, por lo que debe considerarse un artefacto de investigación más que un asistente general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (derivada de Qwen3) |
| Parametros totales | 4.411.424.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B-Base, un transformer causal de aproximadamente 4,4 mil millones de parámetros. Sobre esa base se aplica un ajuste fino supervisado de todos los parámetros (full-parameter SFT) durante tres épocas, usando el framework verl con FSDP sobre el clúster MeluXina de LuxProvide. El código de entrenamiento está disponible en el repositorio base-model-sft-verl del autor.

Los datos provienen de un subconjunto de 45.000 filas del dataset open-r1/OpenR1-Math-220k. El formato de entrenamiento consiste en razonamiento largo delimitado por etiquetas think seguido de una respuesta final en caja (boxed). No se menciona ninguna etapa de RLHF, DPO ni refuerzo posterior; el pipeline es exclusivamente SFT. No se detalla en la información disponible la composición exacta del subconjunto ni el número total de tokens de entrenamiento.

## Capacidades

- Generación de texto y razonamiento matemático con cadenas de pensamiento largas (etiquetas think) y respuesta final en formato boxed.
- Resolución de problemas de competición matemática (AIME, AMC) según el barrido reportado por el autor.
- Generación de texto conversacional mediante la plantilla de chat de Qwen, con respuestas terminadas en el token `<|im_end|>` (151645).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad declarada; el razonamiento multi-paso se limita al formato de cadena de pensamiento matemática.
- Capacidades multilingües: limitadas al inglés según la etiqueta de idioma declarada.
- Capacidades especiales: modo de pensamiento largo (long-think) orientado a matemáticas; sin visión ni audio.

## Casos de uso

- Reproducción del barrido de épocas: este checkpoint permite replicar el estudio comparativo de épocas 1, 2 y 3 sobre el conjunto de 100 problemas de competición (30 AIME-2025, 30 AIME-2026, 40 AMC-2023, 16 muestras cada uno) y verificar los valores de pass@1 reportados.
- Investigación sobre warm-start y sobreajuste en SFT: al ser la tercera época de un mismo run, sirve para analizar cómo evoluciona el rendimiento y el comportamiento del modelo al acumular épocas de ajuste fino supervisado.
- Generación de soluciones matemáticas paso a paso: el modelo produce razonamientos largos con etiquetas think y una respuesta final boxed, útil para construir datasets de trazas de razonamiento o para evaluar la calidad de cadenas de pensamiento.
- Evaluación comparativa de checkpoints intermedios: investigadores que estudien la dinámica de entrenamiento pueden contrastar este checkpoint con la época 2 recomendada y con el modelo base sin ajustar.
- Experimentos de destilación o generación de datos sintéticos matemáticos: las trazas de razonamiento generadas pueden servir como material para otros pipelines de entrenamiento, con la cautela de que el modelo es solo matemático.
- Pruebas de formato y plantilla de chat: útil para validar pipelines de inferencia que dependan de la plantilla de Qwen y del token de fin de turno, dado que el autor documenta explícitamente ese formato.
- Referencia para estudiar el efecto de la ausencia de RL: al no incluir etapa de refuerzo, permite aislar la contribución del SFT puro frente a variantes con RL en estudios comparativos.

## Benchmarks y rendimiento

El autor reporta un barrido de épocas sobre 100 problemas de competición (30 AIME-2025, 30 AIME-2026 y 40 AMC-2023), con 16 muestras por problema, medido como pass@1. Los resultados corresponden al run del que este checkpoint forma parte:

| Epoca | pass@1 |
|---|---|
| 1 | 37,0 % |
| 2 | 38,9 % |
| 3 (este checkpoint) | 37,3 % |

No se han publicado en la información disponible resultados de benchmarks estándar como MMLU, HumanEval o GSM8K para este checkpoint.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp16/bf16): aproximadamente 9 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica se recomienda al menos 16-24 GB.
- GPU recomendadas para servicio en fp16: A100, H100, L40S o similares con 24 GB o más.
- Compatibilidad con GPU de consumo: sí, en GPUs con 24 GB o más (por ejemplo RTX 3090, RTX 4090) en fp16; con cuantización a 8 o 4 bits cabría en GPUs de 12-16 GB, aunque no se documentan cuantizaciones oficiales en la información disponible.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (etiqueta endpoints_compatible); otras opciones como vLLM, llama.cpp u Ollama no están confirmadas en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-4B-SFT-Math-45k-ep3 | 4,41 B | no disponible | SFT matemático, época 3 | Apache 2.0 | Hugging Face |
| Qwen3-4B-SFT-Math (época 2, mismo autor) | 4,41 B | no disponible | SFT matemático, época 2 (recomendada) | Apache 2.0 | Hugging Face |
| Qwen3-4B-Base | 4,41 B | no disponible | Modelo base sin ajuste | Apache 2.0 | Hugging Face |

La comparación con alternativas de otros autores no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Modelo solo de matemáticas: el SFT se ha realizado exclusivamente sobre datos matemáticos, por lo que no está pensado como asistente general.
- Sin etapa de RL: es un checkpoint de investigación, no un modelo listo para producción como asistente conversacional.
- Checkpoint no recomendado como principal: el propio autor recomienda la época 2 (Qwen3-4B-SFT-Math), que obtuvo mejor pass@1 (38,9 % frente a 37,3 %).
- Idiomas: solo inglés declarado; el rendimiento en castellano u otros idiomas no está garantizado.
- Riesgo de alucinación: no se documenta mitigación específica; al ser un modelo de razonamiento matemático, puede producir cadenas de pensamiento plausibles pero incorrectas.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Licencia Apache 2.0: permite uso comercial, pero al ser un artefacto de investigación conviene validar su comportamiento antes de desplegarlo.
- Longitud de contexto: no documentada en la ficha; para problemas difíciles el autor recomienda un `max_new_tokens` elevado, lo que implica que las respuestas pueden ser muy largas.
- Formato de salida dependiente de la plantilla de chat de Qwen y del token `<|im_end|>`; los pipelines deben respetarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/96kevinli29/Qwen3-4B-SFT-Math-45k-ep3
- Checkpoint recomendado (época 2): https://huggingface.co/96kevinli29/Qwen3-4B-SFT-Math
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Base
- Dataset de entrenamiento: https://huggingface.co/datasets/open-r1/OpenR1-Math-220k
- Código de entrenamiento del autor: https://github.com/96kevinli29/base-model-sft-verl
- Framework verl: https://github.com/volcengine/verl
- Comunidad Sea-Fill: https://huggingface.co/SeaFill2025
