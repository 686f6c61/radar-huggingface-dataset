# codev9/qwen2.5-coder-0.5b-mbpp-grpo

## Resumen

`codev9/qwen2.5-coder-0.5b-mbpp-grpo` es un ajuste fino del modelo Qwen2.5-Coder-0.5B-Instruct de Alibaba, publicado por el usuario codev9. El entrenamiento aplica GRPO (Group Relative Policy Optimization) mediante la librería TRL, con LoRA de rango 16 posteriormente fusionado, sobre el split de entrenamiento del dataset MBPP (Mostly Basic Python Problems) de Google Research. La recompensa utilizada es la fracción de tests unitarios superados por el código generado, ejecutado en un subproceso con un límite de 5 segundos.

El modelo cuenta con 494.032.768 parámetros y está orientado a la generación de funciones Python autocontenidas a partir de una descripción de tarea y un test de aserción. Su relevancia radica en que demuestra un pipeline completo de RL para generación de código sobre un modelo pequeño (0.5B), con mejoras medibles pero modestas: la fracción media de tests superados pasa de 0.421 a 0.441 y pass@1 de 0.340 a 0.350 en el conjunto de test de MBPP (500 problemas).

La licencia es Apache 2.0 y los pesos se distribuyen en formato safetensors, compatible con transformers y text-generation-inference. No se dispone de información sobre idiomas soportados ni de resultados de benchmarks adicionales más allá de los reportados por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen2, decoder-only) |
| Parametros totales | 494.032.768 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantizaciones derivadas no publicadas) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-Coder-0.5B-Instruct, un transformer decoder-only de la familia Qwen2 con 494 millones de parámetros. Sobre esa base se aplica un ajuste fino con GRPO, un algoritmo de optimización de política por refuerzo sin crítico que agrupa múltiples respuestas muestreadas por prompt y calcula ventajas relativas dentro del grupo. El entrenamiento se realiza con la librería TRL y utiliza LoRA con rango 16, que posteriormente se fusiona en los pesos base.

El dataset de entrenamiento es el split de train de MBPP (`google-research-datasets/mbpp`). La función de recompensa es la fracción de tests unitarios superados por el código generado, ejecutado en un subproceso con un tiempo máximo de 5 segundos por problema. El prompt empleado fija un mensaje de sistema que instruye al modelo a escribir una función Python correcta y autocontenida y a responder únicamente con un bloque de código `python`, seguido de la descripción de la tarea y un test de aserción como mensaje de usuario. No se documenta el número total de tokens de entrenamiento, la composición completa del dataset ni si se aplicaron técnicas adicionales como DPO o RLHF convencional.

## Capacidades

- Generación de código Python a partir de descripciones de tarea y tests de aserción, con el formato de prompt específico documentado por el autor.
- Generación de texto conversacional heredada del modelo base Qwen2.5-Coder-0.5B-Instruct.
- Razonamiento y resolución de problemas de programación de nivel básico, orientado a funciones autocontenidas.
- Capacidad multilingüe: no disponible en la información proporcionada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades especiales (modo thinking, visión, audio): no disponibles en la información proporcionada.

## Casos de uso

- Generación de funciones Python para tareas de programación básica: el modelo recibe una descripción y un test de aserción y devuelve una función autocontenida en un bloque de código, lo que encaja con pipelines de generación de utilidades pequeñas y verificables mediante tests.
- Evaluación de pipelines de RL para código: sirve como referencia reproducible para investigadores que quieran replicar el flujo GRPO + TRL + LoRA sobre un dataset de tests unitarios como MBPP, con la recompensa basada en ejecución real de tests.
- Prototipado de asistentes de programación en entornos con recursos limitados: al tener 0.5B de parámetros, puede desplegarse en GPUs de consumo y usarse para sugerencias de código de baja latencia en editores o notebooks.
- Generación de tests unitarios a partir de especificaciones: el formato de prompt con aserciones permite invertir el uso y pedir al modelo funciones que cumplan tests dados, útil en tareas de síntesis guiada por tests.
- Filtrado y aumento de datos para entrenamiento: el modelo puede generar candidatos de funciones Python que luego se validan automáticamente con tests, sirviendo como generador de datos sintéticos para otros modelos o pipelines.
- Educación y práctica de programación: puede emplearse en entornos de aprendizaje para mostrar soluciones a problemas básicos de Python, siempre con validación automática de los tests antes de mostrarlas al usuario.
- Integración en herramientas de CI/CD para verificación de parches: con un prompt adecuado y un runner de tests, puede proponer parches a funciones pequeñas que se validan antes de fusionarse.

## Benchmarks y rendimiento

Resultados reportados por el autor en el conjunto de test de MBPP (500 problemas):

| Metrica | Antes de RL | Despues de RL |
|---|---|---|
| Fraccion media de tests superados | 0.421 | 0.441 |
| pass@1 | 0.340 | 0.350 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GB en fp16/bf16 para los 494M de parámetros; en cuantización de 8 bits o 4 bits el requisito baja por debajo de 1 GB, aunque no se publican cuantizaciones oficiales.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para fp16; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son suficientes y sobradas para este tamaño.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna (incluso integradas con suficiente memoria compartida).
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (tag `text-generation-inference` y `endpoints_compatible` en el Hub), y potencialmente llama.cpp, Ollama o vLLM si se generan conversiones a GGUF o se carga el modelo en safetensors; no se documentan conversiones oficiales.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento MBPP test | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| codev9/qwen2.5-coder-0.5b-mbpp-grpo | 494M | No disponible | pass@1 0.350; fraccion tests 0.441 | Apache 2.0 | Hugging Face |
| Qwen/Qwen2.5-Coder-0.5B-Instruct (base) | 494M | No disponible | pass@1 0.340; fraccion tests 0.421 | Apache 2.0 | Hugging Face |
| Qwen/Qwen2.5-Coder-1.5B-Instruct | 1.5B | No disponible | No disponible en esta ficha | Apache 2.0 | Hugging Face |
| Qwen/Qwen2.5-Coder-3B-Instruct | 3B | No disponible | No disponible en esta ficha | Apache 2.0 | Hugging Face |

La comparativa se limita a la familia Qwen2.5-Coder porque no se dispone de datos de benchmarks de otros modelos en la información proporcionada. La mejora del ajuste GRPO frente al modelo base es de +0.020 en fracción de tests superados y +0.010 en pass@1 sobre MBPP test.

## Limitaciones y advertencias

- El ajuste está especializado en el formato de prompt documentado (mensaje de sistema fijo, descripción de tarea y un assert); fuera de ese formato el rendimiento puede degradarse.
- El entrenamiento se limita al split de train de MBPP, un dataset de problemas Python de nivel básico; la generalización a otros lenguajes, dominios o problemas complejos no está documentada.
- La mejora reportada es modesta (+0.020 en fracción de tests, +0.010 en pass@1), por lo que no debe esperarse un salto cualitativo frente al modelo base.
- Riesgo de alucinación de código: como todo modelo generativo pequeño, puede producir funciones sintácticamente válidas pero incorrectas; se recomienda validación con tests antes de usar el código en producción.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones del dataset MBPP y del modelo base Qwen2.5-Coder-0.5B-Instruct.
- No se documentan cuantizaciones oficiales ni resultados de benchmarks adicionales; el despliegue en producción requeriría validación propia.
- El modelo tiene 0.5B de parámetros, por lo que su capacidad de razonamiento y de manejo de contexto es limitada en comparación con modelos de mayor tamaño.

## Enlaces

- Hugging Face: https://huggingface.co/codev9/qwen2.5-coder-0.5b-mbpp-grpo
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-0.5B-Instruct
- Dataset MBPP: https://huggingface.co/datasets/google-research-datasets/mbpp
- Repositorio con código, notebook y web app: https://github.com/C0D3V9/mbpp-grpo-codegen
