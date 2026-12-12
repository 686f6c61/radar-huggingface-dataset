# davidheineman/r1-1.5b-reuse-max-xor-path-8-questions

## Resumen

Este repositorio contiene un adaptador LoRA denominado "Data reuse — Max xor path — 8 questions", desarrollado por el usuario davidheineman sobre el modelo base deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B. No se trata de un modelo completo, sino de un ajuste fino ligero (PEFT) pensado como "teacher" en un experimento de investigación sobre ciencia de los datos de aprendizaje por refuerzo (science-of-rl-data). El adaptador se entrenó durante 4.096 respuestas utilizando un pool de solo 8 preguntas, lo que lo convierte en una pieza de estudio sobre reutilización de datos más que en un modelo de propósito general.

El modelo base, DeepSeek-R1-Distill-Qwen-1.5B, es una destilación de la familia DeepSeek-R1 sobre la arquitectura Qwen2 de 1.500 millones de parámetros, con capacidades de razonamiento en cadena. El adaptador hereda esa arquitectura y ese tamaño, y añade los pesos LoRA entrenados por el autor. Su relevancia es experimental: ilustra cómo un ajuste con muy pocos ejemplos (8 preguntas) y muchas respuestas generadas puede modificar el comportamiento del modelo, un tema central en la investigación sobre reciclaje de datos y RL.

Dado que el repositorio tiene 0 descargas y 0 likes, y que la model card es mínima, la información disponible es escasa. Esta ficha recoge lo que sí está documentado y marca explícitamente como "no disponible" todo lo que no consta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) con adaptador LoRA (PEFT) |
| Parametros totales | 1.500 millones (modelo base DeepSeek-R1-Distill-Qwen-1.5B) + pesos LoRA del adaptador |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base; no confirmada en la informacion) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT); el modelo base en safetensors |
| Tamano del repositorio | 0,1 GB |
| Libreria | peft |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El adaptador se construye sobre DeepSeek-R1-Distill-Qwen-1.5B, un transformer decoder-only de la familia Qwen2 con 1.500 millones de parámetros, destilado a partir de DeepSeek-R1. Sobre ese modelo se aplica un ajuste fino con LoRA (Low-Rank Adaptation), técnica PEFT que congela los pesos base e inserta matrices de bajo rango entrenables, lo que reduce drásticamente el coste de entrenamiento y el tamaño del artefacto resultante (0,1 GB en el repositorio).

Según la model card, el adaptador se entrenó como "one final LoRA teacher" para la tarea "Max xor path" con 4.096 respuestas generadas a partir de un pool de solo 8 preguntas. Este diseño corresponde a un experimento de reutilización de datos (data reuse) en el contexto de science-of-rl-data: se estudia cómo el modelo aprende o se especializa cuando se le exponen repetidamente muy pocos ejemplos con muchas respuestas. No se documentan en la información proporcionada detalles sobre el dataset completo, el número total de tokens, la composición de los datos ni si hubo RLHF o DPO. La etiqueta reinforcement-learning sugiere un pipeline de RL, pero no se especifican los detalles del algoritmo.

## Capacidades

- Generación de texto: hereda la capacidad de generación del modelo base DeepSeek-R1-Distill-Qwen-1.5B.
- Razonamiento en cadena: el modelo base incorpora etiquetas think para razonamiento paso a paso; el adaptador se entrena sobre esa base.
- Especialización en la tarea "Max xor path": el adaptador está ajustado para responder a un conjunto concreto de 8 preguntas de esa tarea.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado específicamente para el adaptador.
- Capacidades multilingües: no disponible.
- Capacidades especiales (visión, audio, thinking mode): no disponible más allá del razonamiento heredado del base.

## Casos de uso

- Investigación sobre reutilización de datos en RL: el adaptador sirve como artefacto de estudio para analizar cómo 4.096 respuestas sobre 8 preguntas afectan al comportamiento del modelo; es adecuado porque está diseñado explícitamente como "teacher" en ese contexto.
- Reproducción de experimentos de science-of-rl-data: permite a otros investigadores cargar el adaptador con PEFT y comparar resultados con variantes del mismo estudio.
- Análisis de sobreajuste a pocos ejemplos: al entrenarse con solo 8 preguntas, es útil para medir hasta qué punto el modelo se especializa y pierde generalidad.
- Docencia y divulgación sobre LoRA y PEFT: su pequeño tamaño (0,1 GB) y su carga sencilla con `PeftModel.from_pretrained` lo hacen apto para demostraciones prácticas de ajuste fino ligero.
- Evaluación de la tarea "Max xor path": puede emplearse como referencia para comprobar el rendimiento del modelo base frente al ajustado en esa tarea concreta.
- Punto de partida para nuevos ajustes: al ser un adaptador LoRA, puede combinarse o servir de base para experimentos posteriores de destilación o RL, dado que el autor lo describe como "final LoRA teacher".

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 1.500 millones de parámetros en fp16 requiere aproximadamente 3 GB de VRAM; en cuantización de 8 bits, alrededor de 1,5-2 GB; en 4 bits, en torno a 1 GB. El adaptador LoRA añade un coste mínimo (0,1 GB en disco).
- GPU recomendadas: cualquier GPU consumer con al menos 4-6 GB de VRAM (RTX 3060, RTX 4060, RTX 4090) es suficiente para el modelo base en fp16; para cuantizaciones 4-bit basta con GPUs de 4 GB.
- Cabe en GPU consumer: sí, en la mayoría de GPUs modernas, dado el tamaño reducido del modelo base.
- Opciones de despliegue: transformers + peft (según la model card), y previsiblemente llama.cpp, Ollama o vLLM si se fusiona el adaptador con el base y se convierte a GGUF; no confirmado en la información.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| davidheineman/r1-1.5b-reuse-max-xor-path-8-questions (este) | 1,5 B + LoRA | no disponible | no disponible | Hugging Face (0 descargas) |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B (base) | 1,5 B | no disponible en la informacion | no disponible en la informacion | Hugging Face (ampliamente usado) |
| Alternativas de 1,5 B (p. ej. Qwen2.5-1.5B) | 1,5 B | no disponible | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativos en la información proporcionada; la comparativa se limita a parámetros, contexto y disponibilidad.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al heredar el modelo base, puede arrastrar los sesgos de DeepSeek-R1-Distill-Qwen-1.5B, pero no se detallan.
- Riesgo de alucinación: presente, como en cualquier modelo generativo; el ajuste con solo 8 preguntas puede incrementar la especialización y reducir la generalidad.
- Limitaciones de contexto o idioma: no disponible; no se confirma la ventana de contexto ni los idiomas soportados.
- Restricciones de licencia para uso comercial: la licencia figura como "no disponible", por lo que no puede asumirse uso comercial sin verificar los términos del modelo base y del adaptador.
- Caveat para producción: es un artefacto de investigación con 0 descargas y 0 likes, sin benchmarks ni documentación de robustez; no está pensado para despliegue en producción.
- El adaptador está entrenado para un pool muy reducido de 8 preguntas de la tarea "Max xor path", por lo que su comportamiento fuera de ese dominio es incierto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/davidheineman/r1-1.5b-reuse-max-xor-path-8-questions
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B
