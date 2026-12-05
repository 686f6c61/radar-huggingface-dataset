# 11-47/AS.1

## Resumen

Agent-1M-Adaptive es un modelo de lenguaje entrenado desde cero por el usuario 11-47 (identificador de Hugging Face `11-47/AS.1`), publicado el 5 de diciembre de 2026. Se trata de un experimento de escala muy reducida: aproximadamente 950.208 parámetros, lo que lo sitúa varios órdenes de magnitud por debajo de cualquier modelo de propósito general actual. Su objetivo no es competir en capacidad bruta, sino explorar un bucle de aprendizaje adaptativo autónomo sobre tareas de agente con llamadas a herramientas.

El modelo está diseñado específicamente para el formato de trayectoria `instruction` -> etiquetas think -> `function_call` -> `tool_result` -> ... -> `answer`, con un conjunto cerrado de doce herramientas aritméticas y de manipulación de cadenas (add, sub, mul, max, min, sum, sort, reverse, upper, length, remember, recall). Emplea un tokenizador derivado de CodeGemma podado a 343 tokens, con un fichero `vocab_map.json` que mapea los identificadores locales a los de CodeGemma.

Su relevancia es metodológica más que práctica: documenta una estrategia de adaptación autónoma con verificación contra un conjunto held-out y rollback de actualizaciones que degradan la puntuación. Los resultados publicados muestran una mejora marginal agregada (de 0,537 a 0,553) que oculta una brecha severa entre frases vistas (0,993) y no vistas (0,113), un indicador claro de sobreajuste al fraseo de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (transformer entrenado desde cero, segun la model card) |
| Parametros totales | ~950.208 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible (repo de 0.0 GB; tags: pytorch) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna más allá de indicar que el modelo fue entrenado desde cero y que usa pesos en formato PyTorch. El tamaño de ~950.208 parámetros es compatible con un transformer muy pequeño o con una arquitectura recurrente ligera, pero no se especifica el número de capas, dimensiones ocultas ni mecanismo de atención. Tampoco se documenta el número de tokens de entrenamiento ni la composición del corpus.

El aspecto técnico diferencial es el protocolo de aprendizaje adaptativo. El modelo se evalúa contra un conjunto held-out que nunca se usa para entrenamiento, y las actualizaciones que reducen la puntuación en ese conjunto se revierten (rollback). El proceso se registra en `adapt_log.jsonl` (una entrada por ronda) y las trayectorias autogeneradas y verificadas se acumulan en `experience.jsonl`. El tokenizador es CodeGemma podado a 343 tokens, lo que reduce drásticamente el vocabulario efectivo y limita la expresividad lingüística fuera del dominio de instrucciones y herramientas.

## Capacidades

- Generación de trayectorias de agente en el formato instruction -> etiquetas think -> function_call -> tool_result -> answer.
- Llamada a herramientas (function calling) sobre un conjunto cerrado de doce funciones: add, sub, mul, max, min, sum, sort, reverse, upper, length, remember y recall.
- Razonamiento aritmético básico y manipulación de cadenas mediante composición de herramientas.
- Memoria explícita a través de las herramientas remember y recall.
- Aprendizaje adaptativo autónomo con verificación contra held-out y rollback de actualizaciones dañinas.
- Capacidades multilingües: no disponible (el tokenizador podado a 343 tokens sugiere cobertura muy limitada).
- Modo thinking: sí, mediante etiquetas think en el formato de trayectoria.
- Visión, audio y otras modalidades: no disponibles.

## Casos de uso

- Investigación en aprendizaje adaptativo: el modelo sirve como banco de pruebas a pequeña escala para estudiar bucles de autoentrenamiento con verificación held-out y rollback, gracias a los registros `adapt_log.jsonl` y `experience.jsonl`.
- Estudio de sobreajuste al fraseo: la brecha entre 0,993 en frases vistas y 0,113 en no vistas lo convierte en un caso de análisis útil para medir sensibilidad a la paráfrasis en modelos de agente.
- Evaluación de protocolos de tool calling: permite experimentar con formatos de trayectoria y conjuntos cerrados de herramientas sin coste computacional apreciable.
- Docencia y demostraciones: su tamaño inferior a un millón de parámetros permite ejecutarlo en cualquier entorno, incluso CPU, para ilustrar cómo un modelo pequeño aprende a encadenar llamadas a funciones.
- Pruebas de arneses (harness) de agentes: útil para validar el ejecutor de herramientas y el parseo de trayectorias antes de pasar a modelos mayores.
- Investigación sobre tokenizadores reducidos: el mapeo `vocab_map.json` con 343 tokens permite estudiar el efecto de vocabularios mínimos en tareas de instrucción estructurada.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Held-out score, fase A | 0,537 |
| Held-out score tras aprendizaje adaptativo | 0,553 |
| Precisión con fraseo visto | 0,993 |
| Precisión con fraseo no visto | 0,113 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (menos de 4 MB de pesos), por lo que cabe en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: ninguna específica; cualquier GPU con soporte PyTorch es suficiente.
- Cabe en GPU consumer: sí, en todas las tarjetas actuales e integradas.
- Opciones de despliegue: PyTorch nativo; no se documenta soporte para vLLM, llama.cpp, Ollama o TGI, y el formato de pesos no está confirmado.
- Latencia y throughput: no disponibles; dado el tamaño, la latencia vendrá dominada por el arnés de herramientas y no por el modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Agent-1M-Adaptive (11-47/AS.1) | ~950.208 | no disponible | Agente con tool calling y aprendizaje adaptativo | no disponible | Hugging Face |
| Modelos de agente de escala media (p. ej. familias de 1-7B con function calling) | 1.000-7.000 M | 8K-128K | Agente generalista | variables | Hugging Face |
| Modelos de juguete tipo TinyStories / nanoGPT | 1-10 M | 256-1K | Generación de texto | MIT / Apache-2.0 | Hugging Face, GitHub |

La comparación directa con modelos de agente de producción no es significativa por la diferencia de tres a cuatro órdenes de magnitud en parámetros. Frente a modelos de juguete, la diferencia es el protocolo de agente y el bucle adaptativo, no la capacidad lingüística.

## Limitaciones y advertencias

- Sobreajuste severo al fraseo: 0,993 con frases vistas frente a 0,113 con frases no vistas; la mejora agregada de 0,537 a 0,553 es marginal y probablemente no generaliza.
- Vocabulario de 343 tokens: cobertura lingüística muy limitada, sin datos sobre idiomas soportados.
- Licencia no disponible: no se puede asumir uso comercial ni redistribución sin consultar al autor.
- Arquitectura, contexto y formato de pesos no documentados: dificulta la reproducibilidad y el despliegue en frameworks estándar.
- Riesgo de alucinación en el sentido de generar llamadas a herramientas inexistentes o trayectorias inválidas fuera del conjunto de doce funciones.
- Repo de 0.0 GB: los pesos podrían no estar subidos o ser extremadamente pequeños; verificar antes de intentar la descarga.
- Sin datos de benchmarks estándar ni de evaluación humana; no apto para producción en tareas de usuario final.
- El conjunto de herramientas es cerrado y aritmético/de cadenas; no cubre búsqueda, código, APIs externas ni razonamiento simbólico complejo.

## Enlaces

- Hugging Face: https://huggingface.co/11-47/AS.1
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
