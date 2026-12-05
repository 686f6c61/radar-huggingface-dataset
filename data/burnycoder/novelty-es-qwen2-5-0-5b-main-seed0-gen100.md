# BurnyCoder/novelty-es-qwen2.5-0.5b-main-seed0-gen100

## Resumen

Novelty ES continuation-seed0-gen100 (main) es un ajuste fino de Qwen2.5-0.5B-Instruct desarrollado por BurnyCoder como parte de un experimento de investigación sobre estrategias evolutivas (evolution strategies, ES) aplicadas al entrenamiento de modelos de lenguaje. El modelo no busca mejorar capacidades generales de lenguaje, sino resolver una tarea aritmética concreta tipo "countdown": dado un conjunto de números, construir una expresión legal que alcance un objetivo. Con 494 millones de parámetros, es un modelo pequeño pensado exclusivamente para investigación.

El modelo es la rama "main" de un experimento controlado que compara dos variantes de entrenamiento por ES (una con búsqueda de novedad y otra solo con recompensa) partiendo del mismo checkpoint base. Se entrenó durante 100 generaciones continuando un checkpoint previo de la generación 19, con evaluación sobre un conjunto nuevo de 2048 problemas y sobre el test original. La hipótesis direccional de mejora por novedad no se confirmó en esta semilla.

Es relevante únicamente como artefacto de investigación reproducible: documenta con rigor un protocolo preinscrito, intervalos de confianza y auditoría científica independiente. No es un modelo para uso en producción ni para tareas generales de generación de texto.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), ajustado mediante evolution strategies |
| Parámetros totales | 494.032.768 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada de Qwen2.5-0.5B-Instruct; no especificada en la información) |
| Tipos de cuantización | no disponible (pesos en FP32 según la model card; safetensors) |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen2.5-0.5B-Instruct (revisión 7ae557604adf67be50417f59c2c2f167def9a775) |
| Tamaño del repositorio | 1.0 GB |
| Descargas | 155 |
| Likes | 0 |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen2.5-0.5B-Instruct: un transformer decoder-only de 494 millones de parámetros. Sobre ese checkpoint se aplicó un ajuste mediante evolution strategies, no mediante descenso de gradiente supervisado ni RLHF. El protocolo continúa el checkpoint de la generación 19 de cada rama hasta un objetivo fijo de 100 generaciones, arrastrando el archivo de candidatos, los generadores de números aleatorios y los calendarios globales.

El experimento tiene dos brazos: "main" (con búsqueda de novedad) y "reward_only" (solo recompensa). La intervención de entrenamiento prevista era la duración. La evaluación principal usa un conjunto fresco de 2048 problemas que excluye todas las combinaciones de números anteriores; el test original queda como evaluación secundaria. La recompensa se calcula con un verificador histórico que acepta sintaxis restringida de expresiones Python, ya sea desnuda o dentro de un bloque de respuesta completo. El entrenamiento se interrumpió tras la generación 100 de main y la 31 de control, y una recuperación posterior completó el trabajo con un límite de 10 horas. El checkpoint main se reutilizó sin cambios. No hay datos sobre número de tokens de entrenamiento en términos convencionales: la model card reporta tokens de candidatos comprometidos de forma acumulada.

## Capacidades

- Generación de texto conversacional heredada del modelo base Qwen2.5-0.5B-Instruct.
- Resolución de problemas aritméticos tipo countdown: construir expresiones legales con un conjunto de números para alcanzar un objetivo.
- Producción de expresiones legales en problemas de tres y cuatro números (ambos brazos generan más expresiones legales que el modelo original).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso general.
- Capacidades multilingües: no disponibles (no documentadas).
- No se documenta modo thinking, visión ni audio.

## Casos de uso

- Investigación sobre evolution strategies: el modelo sirve como artefacto reproducible para estudiar si la búsqueda de novedad añade beneficio frente a la recompensa sola en un mismo protocolo preinscrito.
- Reproducción de experimentos: permite replicar la comparación main frente a reward_only con las mismas semillas, configuraciones y conjuntos de evaluación documentados.
- Estudio de verificación de recompensas: el verificador de expresiones Python y las discrepancias de etiquetas balanceadas (39 recompensas de la rama de novedad y 37 de control modificadas) son un caso práctico para analizar robustez de funciones de recompensa.
- Análisis de evaluación estadística: los intervalos de confianza, el test exacto de McNemar (p = 0.3916) y las comparaciones pareadas sirven como ejemplo de metodología para experimentos con una sola semilla.
- Auditoría de artefactos de entrenamiento: el repositorio de artefactos inmutables permite rastrear mediciones crudas y procedencia de checkpoints.
- Docencia sobre limitaciones de modelos pequeños: útil para ilustrar que un ajuste especializado en aritmética no implica mejoras generales de lenguaje.

## Benchmarks y rendimiento

Resultados reportados en la model card (una respuesta greedy por problema; "hard" es el split de cinco números):

| Condición | Precisión fresca greedy | Intervalo 95% | Precisión hard greedy | pass@1 test original | pass@8 test original | Estado |
|---|---|---|---|---|---|---|
| original | 0.24% | 0.05% - 0.49% | 0.10% | 0.12% | 0.89% | completo |
| main | 7.37% | 6.25% - 8.50% | 0.39% | 2.27% | 10.66% | completo |
| reward_only | 7.71% | 6.54% - 8.89% | 0.88% | 2.47% | 11.95% | completo |

El checkpoint main resolvió en solitario 21 problemas y el de control 28. La diferencia de etiquetas balanceadas en las salidas finales es de -0.342 puntos porcentuales (intervalo pareado del 95%: -1.025 a +0.342). La hipótesis de mejora direccional por novedad no se apoyó en esta semilla: main no superó a reward_only y el intervalo pareado incluye cero.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2 GB en FP32 para los 494 millones de parámetros, más overhead de activaciones y contexto; en FP16/BF16 rondaría 1 GB de pesos.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para FP16; una RTX 3060, RTX 4060 o superior es suficiente.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna (GTX 1660 6 GB en adelante) e incluso en CPU para inferencia básica.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (tag endpoints_compatible), llama.cpp u Ollama si se convierte a GGUF (no se proporcionan pesos GGUF en el repositorio).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión fresca greedy | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Novelty ES main (este) | 494 M | no disponible | 7.37% | apache-2.0 | Hugging Face |
| Novelty ES reward_only | 494 M | no disponible | 7.71% | apache-2.0 | Hugging Face (mismo proyecto) |
| Qwen2.5-0.5B-Instruct (original) | 494 M | no disponible | 0.24% | apache-2.0 | Hugging Face |

La comparación con modelos de propósito general del mismo tamaño no es significativa: este modelo solo se ha evaluado en la tarea countdown y su rendimiento en tareas generales no se ha medido.

## Limitaciones y advertencias

- Adaptación aritmética solo para investigación; no hay evidencia de mejoras generales de lenguaje.
- Entrenamiento con una única semilla: los intervalos excluyen la variabilidad entre semillas y no se ha probado la robustez a la semilla.
- La hipótesis de mejora por novedad no se confirmó; main no superó a reward_only y el intervalo pareado incluye cero.
- Las recompensas medidas reflejan el verificador histórico; el resultado de entrenar con etiquetas balanceadas es desconocido (se modificaron 39 recompensas de la rama de novedad y 37 de control).
- El estado de inicialización del checkpoint de recuperación reescrito no puede verificarse actualmente.
- Riesgo de alucinación y sesgos: no documentados específicamente, pero heredados del modelo base y no evaluados.
- Limitaciones de contexto e idioma: no documentadas.
- Licencia apache-2.0 permite uso comercial, pero el modelo no es adecuado para producción dada su naturaleza experimental y su rendimiento en tareas generales no medido.
- El miniLM usado en la evaluación trunca a 256 tokens WordPiece, lo que puede afectar a las mediciones de diversidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BurnyCoder/novelty-es-qwen2.5-0.5b-main-seed0-gen100
- Repositorio del proyecto: https://github.com/BurnyCoder/evolutionary-strategies-novelty-search-llm-training
- Auditoría científica independiente: https://github.com/BurnyCoder/evolutionary-strategies-novelty-search-llm-training/blob/main/reports/reviews/scientific-audit-2026-11-26.md
- Artefactos y mediciones crudas: https://huggingface.co/datasets/BurnyCoder/novelty-es-continuation-seed0-gen100-artifacts/tree/64ca85166e198f2e064f51b70f2228228d65e814
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Configuración de decodificación fijada: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct/blob/7ae557604adf67be50417f59c2c2f167def9a775/generation_config.json
- Modelo de evaluación MiniLM: https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2/blob/1110a243fdf4706b3f48f1d95db1a4f5529b4d41/sentence_bert_config.json
- Referencia de sintaxis Python para el verificador: https://docs.python.org/3.12/reference/expressions.html
