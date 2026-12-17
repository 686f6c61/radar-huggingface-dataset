# divinetribe/Huihui-Qwen3-Coder-Next-Opus-4.6-Reasoning-Distilled-abliterated-4bit-mlx

## Resumen

Este repositorio contiene una conversión a MLX en cuantización de 4 bits de `huihui-ai/Huihui-Qwen3-Coder-Next-Opus-4.6-Reasoning-Distilled-abliterated`, un modelo de código basado en Qwen3-Coder-Next (arquitectura MoE de 80B con 3B activos según el propio autor) al que se le destiló razonamiento de Claude Opus 4.6 y se le aplicó una técnica de *abliteration* para eliminar rechazos. El autor del repositorio, divinetribe, lo publica como ejemplo documentado de lo que no debe hacerse: el modelo está marcado explícitamente como obsoleto, no usable y "cautionary tale" en sus propias etiquetas.

La relevancia de esta ficha es negativa: sirve como caso de estudio de por qué la destilación de razonamiento sobre un modelo de código puede degradar el rendimiento. Según la model card, en pruebas comparativas realizadas en junio de 2026 contra Qwen3-Coder-30B en Apple Silicon con MLX, el modelo falló tareas de generación de código one-shot y también tareas agénticas, con un consumo de tokens muy superior y sin llegar a converger en la respuesta.

El repositorio ocupa 44,9 GB, tiene 561 descargas y 1 me gusta, y su licencia declarada es Apache 2.0. No se dispone de información sobre pipeline, idiomas soportados ni resultados de benchmarks estandarizados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen3-Coder-Next, según model card) |
| Parametros totales | 80B (según model card; no verificado) |
| Parametros activos | 3B (A3B MoE, según model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX 4-bit |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (4-bit) |

## Arquitectura y entrenamiento

La model card describe el modelo base como Qwen3-Coder-Next en configuración MoE de 80B con 3B parámetros activos (A3B), sobre el que se destiló razonamiento de Claude Opus 4.6 y posteriormente se aplicó *abliteration* (eliminación de direcciones de rechazo en los pesos). El autor no detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. La conversión a MLX en 4 bits es un trabajo de cuantización posterior, no un reentrenamiento.

El autor atribuye el fallo del modelo precisamente a esta combinación: un modelo de razonamiento destilado sobre un coder tiende a sobre-generar cadenas de razonamiento y a agotar el presupuesto de tokens antes de cerrar la respuesta. En tareas agénticas, según la model card, el modelo ni siquiera invoca herramientas: narra lo que haría y declara la tarea terminada sin ejecutar acciones.

## Capacidades

- Generación de texto y código en formato one-shot (según la model card, con resultados pobres en la práctica).
- Modo de razonamiento extendido mediante etiquetas think (herencia de la destilación de Opus 4.6).
- Soporte teórico de tool calling y flujos agénticos, aunque la model card reporta que en la práctica no invoca herramientas.
- Capacidades multilingües: no disponibles.
- Visión, audio u otras modalidades: no disponibles.
- *Abliteration* aplicada para reducir rechazos, con las implicaciones de seguridad que ello conlleva.

## Casos de uso

- Caso de estudio docente sobre destilación de razonamiento: el repositorio sirve para ilustrar cómo una destilación mal calibrada puede degradar un modelo de código, comparando sus fallos documentados con el comportamiento de Qwen3-Coder-30B en las mismas tareas.
- Evaluación de pipelines agénticos: puede usarse como caso negativo para validar que un harness de agentes detecta modelos que declaran "DONE" sin ejecutar herramientas ni escribir ficheros.
- Pruebas de presupuesto de tokens: útil para medir el impacto de modelos con razonamiento verboso en el coste de inferencia en Apple Silicon con MLX.
- Referencia para investigación sobre *abliteration*: permite estudiar el efecto combinado de abliteration y destilación de razonamiento sobre la estabilidad de la generación.
- Benchmark interno de hardware Apple Silicon: su tamaño (44,9 GB en 4-bit) lo convierte en una carga de prueba para medir memoria unificada y throughput en chips M-series.
- No se recomienda su uso en producción para generación de código, atención al cliente, agentes autónomos ni ninguna tarea donde se espere convergencia fiable.

## Benchmarks y rendimiento

La model card incluye una comparativa cualitativa frente a Qwen3-Coder-30B en Apple Silicon con MLX, con las mismas prompts:

| Tarea | Qwen3-Coder-30B | Este modelo (80B razonamiento) |
|---|---|---|
| Juego Asteroids (HTML one-shot) | Juego funcional | Monólogo de planificación, sin juego |
| Juego Snake | Correcto en 14 s | Correcto pero 8× más lento y ~7× más tokens |
| Calculadora | Limpio y completo | 56 KB, alcanzó el límite de tokens sin terminar |
| Reloj analógico | Funcional | 56 KB, alcanzó el límite de tokens sin terminar |
| Parser de expresiones (18 tests ocultos, sin `eval()`) | 16/18 | 0/18, sin código, bloque think sin cerrar |
| Tarea agéntica (escribir, ejecutar, corregir con herramientas) | Completada | Cero herramientas, cero ficheros, respondió "DONE" |

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio pesa 44,9 GB en cuantización MLX 4-bit; en Apple Silicon se requiere memoria unificada suficiente para cargar los pesos más el contexto (del orden de 48 GB o más, no confirmado por el autor).
- GPU recomendadas: el formato MLX está orientado a Apple Silicon (chips M-series con memoria unificada amplia); no se documenta soporte para GPU NVIDIA.
- Cabe en GPU de consumo: en el ecosistema Apple, solo configuraciones de memoria unificada alta (M2/M3/M4 Max o Ultra); no aplica a RTX 4090 (24 GB) en su formato nativo.
- Opciones de despliegue: MLX nativo; el autor lo integra en su proyecto Claude Code Local, un servidor MLX con API compatible con Anthropic. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: la model card indica que en Snake fue 8× más lento y consumió ~7× más tokens que Qwen3-Coder-30B en el mismo hardware; no hay cifras absolutas de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en código | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Huihui-Qwen3-Coder-Next-Opus-4.6-Reasoning-Distilled-abliterated-4bit-mlx) | 80B MoE (3B activos, según model card) | no disponible | Fallos documentados en one-shot y agéntico | Apache 2.0 | Hugging Face, marcado como obsoleto |
| Qwen3-Coder-30B-A3B-Instruct | 30B MoE (3B activos) | no disponible | Recomendado por el propio autor como alternativa | Apache 2.0 | Hugging Face |
| huihui-ai/Huihui-Qwen3-Coder-Next-Opus-4.6-Reasoning-Distilled-abliterated | 80B MoE (3B activos) | no disponible | Base del que deriva esta conversión | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- El autor marca explícitamente el modelo como obsoleto y no usable; las etiquetas del repositorio incluyen `deprecated`, `do-not-use` y `cautionary-tale`.
- Riesgo alto de sobre-generación: en tareas one-shot agota el presupuesto de tokens antes de cerrar la respuesta.
- En modo agéntico no invoca herramientas ni escribe ficheros, declarando tareas completadas sin ejecutarlas.
- La *abliteration* reduce los rechazos del modelo, lo que aumenta el riesgo de generar contenido inseguro o inapropiado.
- La destilación de razonamiento de un modelo propietario (Claude Opus 4.6) plantea dudas sobre las condiciones de uso del modelo base y de los datos de destilación, aunque la licencia declarada del repositorio sea Apache 2.0.
- No hay información sobre sesgos, idiomas soportados ni longitud de contexto.
- El tamaño del repositorio (44,9 GB) implica descargas y requisitos de memoria elevados para un modelo que, según el autor, rinde peor que alternativas de menor tamaño.

## Enlaces

- Hugging Face: https://huggingface.co/divinetribe/Huihui-Qwen3-Coder-Next-Opus-4.6-Reasoning-Distilled-abliterated-4bit-mlx
- Modelo base en Hugging Face: https://huggingface.co/huihui-ai/Huihui-Qwen3-Coder-Next-Opus-4.6-Reasoning-Distilled-abliterated
- Proyecto Claude Code Local: https://github.com/nicedreamzapp/claude-code-local
- Perfil del autor en GitHub: https://github.com/nicedreamzapp
- Perfil del autor en Hugging Face: https://huggingface.co/divinetribe
- Leaderboard Agent-12: https://nicedreamzapp.github.io/agent12/
- Patrocinio en GitHub: https://github.com/sponsors/nicedreamzapp
- Software del autor: https://nicedreamzwholesale.com/software/
