# divinetribe/Huihui-Qwen3-Coder-Next-Opus-4.6-Reasoning-Distilled-abliterated-4bit-mlx

## Resumen

Este repositorio contiene una conversión a MLX de 4 bits del modelo `huihui-ai/Huihui-Qwen3-Coder-Next-Opus-4.6-Reasoning-Distilled-abliterated`, un Qwen3-Coder-Next de 80B con arquitectura MoE (A3B) al que se le destilaron trazas de razonamiento de Claude Opus 4.6 y que posteriormente fue sometido a un proceso de abliteration. El autor del repositorio, divinetribe, lo publica ahora bajo las etiquetas `deprecated`, `do-not-use` y `cautionary-tale`, tras comprobar en junio de 2026 que el modelo falla de forma sistemática en tareas reales de programación.

El problema central que documenta la model card es que la destilación de razonamiento sobre un modelo coder produce un comportamiento degenerado: el modelo no converge, sobre-genera monólogos de planificación y agota el presupuesto de tokens antes de entregar código funcional. En pruebas agénticas ni siquiera invoca herramientas, limitándose a narrar lo que haría y declarar la tarea completada. El repositorio se mantiene únicamente como ejemplo documentado de lo que no funciona.

Con 79.674.388.992 parámetros totales y un tamaño de repo de 44,9 GB, la relevancia de esta ficha es fundamentalmente negativa: sirve para que desarrolladores e investigadores eviten descargar 42 GB de pesos y para ilustrar por qué es imprescindible hacer benchmarks propios antes de adoptar un modelo por su reputación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen3-Next, variante A3B) |
| Parametros totales | 79.674.388.992 (~80B) |
| Parametros activos | no disponible (la model card indica A3B, sin cifra exacta) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (MLX) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (conversión MLX) |

## Arquitectura y entrenamiento

El modelo base es un Qwen3-Coder-Next de 80B con arquitectura Mixture of Experts de tipo A3B, sobre el que se aplicó un proceso de destilación de razonamiento a partir de trazas de Claude Opus 4.6. Posteriormente se le aplicó abliteration, una técnica que elimina direcciones de activación asociadas a rechazos, y finalmente divinetribe realizó la conversión a 4 bits para MLX, orientada a inferencia en Apple Silicon. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset de destilación ni si hubo fases de RLHF o DPO.

La innovación técnica declarada —destilar razonamiento de un modelo frontier sobre un coder— es precisamente el origen del fallo documentado. La model card describe el resultado como "lo peor de ambos mundos": el modelo hereda la tendencia a razonar extensamente del profesor, pero no adquiere la capacidad de converger a una respuesta, de modo que en tareas one-shot agota el límite de tokens y en modo agéntico no llega a emitir llamadas a herramientas.

## Capacidades

- Generación de texto y código: teóricamente soportada, pero en la práctica falla en tareas de programación reales según el benchmark del autor.
- Razonamiento: el modelo genera trazas de razonamiento extensas, aunque sin convergencia a una respuesta final en la mayoría de los casos probados.
- Tool calling / function calling: no funcional en las pruebas realizadas; el modelo invocó cero herramientas en la tarea agéntica.
- Agentes y razonamiento multi-paso: no funcional; el modelo narra acciones sin ejecutarlas y declara "DONE" sin haber producido archivos.
- Capacidades multilingües: no disponible.
- Capacidades especiales: modo de razonamiento destilado (etiquetas think), abliteration aplicada; ninguna de ellas reportada como funcional en producción.

## Casos de uso

- Estudio de fallos en destilación de razonamiento: el repositorio sirve como caso documentado para investigar por qué la destilación de trazas de razonamiento sobre un modelo coder puede degradar la convergencia. Adecuado por la comparativa explícita incluida en la model card.
- Referencia para auditorías de modelos: útil para equipos que evalúan si un modelo publicado merece confianza, ya que ilustra la brecha entre reputación declarada y rendimiento medido.
- Docencia sobre evaluación de modelos: ejemplo práctico de por qué es necesario hacer benchmarks propios antes de adoptar un modelo en un pipeline.
- Reproducción de la comparativa MLX: permite replicar en Apple Silicon la comparación frente a Qwen3-Coder-30B descrita en la model card.
- Análisis de abliteration: sirve para estudiar el efecto combinado de abliteration y destilación de razonamiento sobre el comportamiento del modelo.
- No se recomienda ningún caso de uso productivo. El autor indica explícitamente que se use Qwen3-Coder-30B-A3B-Instruct en su lugar.

## Benchmarks y rendimiento

Los únicos datos disponibles son los de la comparativa del autor frente a Qwen3-Coder-30B en Apple Silicon con MLX, con los mismos prompts:

| Tarea | Qwen3-Coder-30B | Este modelo (80B reasoning) |
|---|---|---|
| Juego Asteroids (HTML one-shot) | juego funcional | monólogo de planificación, sin juego |
| Juego Snake | funcional en 14 s | funcional pero 8× más lento y ~7× más tokens |
| Calculadora | limpia y completa | 56 KB, alcanzó el límite de tokens sin terminar |
| Reloj analógico | funcional | 56 KB, alcanzó el límite de tokens sin terminar |
| Parser de expresiones (18 tests ocultos, sin `eval()`) | 16/18 | 0/18, sin código, solo un bloque think sin cerrar |
| Tarea agéntica (escribir, ejecutar y corregir hasta pasar tests) | completada | cero herramientas, cero archivos, solo "DONE" |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 44,9 GB en cuantización de 4 bits; en Apple Silicon unificada se necesita al menos ese espacio más overhead del runtime MLX.
- GPU recomendadas: el formato es MLX, orientado a Apple Silicon (series M1/M2/M3/M4 con memoria unificada suficiente). No hay pesos GGUF ni safetensors estándar para CUDA en este repo.
- GPU de consumo: no cabe en GPUs de consumo típicas con 8-16 GB; requiere equipos Apple con 48 GB o más de memoria unificada.
- Opciones de despliegue: MLX (runtime nativo), a través del servidor Anthropic-API de Claude Code Local del mismo autor.
- Latencia y throughput: no disponibles de forma agregada; la model card indica que en la tarea Snake fue 8× más lento que Qwen3-Coder-30B con ~7× más tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en pruebas del autor | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Qwen3-Coder-Next 80B destilado) | ~80B (MoE A3B) | no disponible | Falla en 5 de 6 tareas; 0/18 en parser | Apache 2.0 | Hugging Face (MLX 4-bit) |
| Qwen3-Coder-30B-A3B-Instruct | ~30B (MoE A3B) | no disponible | 16/18 en parser; completa tareas agénticas | Apache 2.0 | Hugging Face |
| Qwen3-Coder-Next (base, sin destilar) | ~80B (MoE A3B) | no disponible | no disponible | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- El autor marca el modelo como deprecado y "do not use"; no debe desplegarse en producción.
- Falla en tareas de programación one-shot por sobre-generación y agotamiento del presupuesto de tokens.
- Falla en modo agéntico: no invoca herramientas ni escribe archivos, y declara la tarea completada sin ejecutarla.
- La combinación de destilación de razonamiento y abliteration degrada la convergencia del modelo base.
- Riesgo elevado de alucinación en forma de monólogos de planificación que simulan progreso sin producirlo.
- La licencia Apache 2.0 permite uso comercial, pero el autor desaconseja explícitamente cualquier uso.
- Solo disponible en formato MLX 4-bit; no hay pesos para CUDA ni GGUF en este repositorio.
- No hay información sobre sesgos, idiomas soportados ni longitud de contexto.
- Descarga de ~42-45 GB con rendimiento inferior a un modelo de 30B, lo que supone un coste de recursos desproporcionado.

## Enlaces

- Hugging Face: https://huggingface.co/divinetribe/Huihui-Qwen3-Coder-Next-Opus-4.6-Reasoning-Distilled-abliterated-4bit-mlx
- Modelo base en Hugging Face: https://huggingface.co/huihui-ai/Huihui-Qwen3-Coder-Next-Opus-4.6-Reasoning-Distilled-abliterated
- Repositorio Claude Code Local: https://github.com/nicedreamzapp/claude-code-local
- Leaderboard Agent-12: https://nicedreamzapp.github.io/agent12/
- Perfil del autor en GitHub: https://github.com/nicedreamzapp
- Perfil del autor en Hugging Face: https://huggingface.co/divinetribe
- GitHub Sponsors: https://github.com/sponsors/nicedreamzapp
