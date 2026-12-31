# Asapacsin/qwen3.5-2b-order-b-s42

## Resumen

`Asapacsin/qwen3.5-2b-order-b-s42` es un checkpoint de ajuste fino supervisado (SFT) de un solo estadio sobre el modelo base `Qwen/Qwen3.5-2B`, publicado por Pascal Wong (usuario `Asapacsin`). El modelo pertenece a una línea de trabajo de post-entrenamiento para agentes denominada "Group B" (Stage-1 Off-Policy Trajectory Distillation / Pure SFT) y actúa como punto de partida (warm-start) del modelo final de la serie, `Asapacsin/qwen3.5-2b-order-d-s42`, que añade una segunda etapa de GRPO asíncrono filtrado.

El objetivo del modelo es mejorar el comportamiento agéntico de un modelo multimodal pequeño (pipeline `image-text-to-text`) en tareas de entorno interactivo con uso de herramientas. Según la model card, pasa de un 18,85 % de precisión global del modelo base a un 36,89 % en el conjunto de evaluación `SmolDataEnvs@v1.1` (`eval_verified`, 61 tareas no vistas × 8 ejecuciones = 488 episodios), con una mejora especialmente marcada en tareas de dificultad alta (29,41 %, 4,0× respecto al base).

Su relevancia radica en que documenta de forma reproducible (código en `Asapacsin/agent-post-training-order`) un pipeline de destilación de trayectorias con enmascarado de errores a nivel de paso y limitación de demostraciones por tarea, aplicado a un modelo de 2,2 mil millones de parámetros que puede desplegarse en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (`qwen3_5`, pipeline `image-text-to-text`); detalles internos no disponibles |
| Parametros totales | 2.213.241.664 (2,21 B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; no se documentan cuantizaciones GGUF, AWQ, GPTQ ni FP8) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería `transformers`) |
| Modelo base | Qwen/Qwen3.5-2B |
| Dataset de entrenamiento | FineEnvs/SmolDataEnvs (split `train`, versión v1.1) |
| Tamano del repositorio | 8,9 GB |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-2B`, un modelo multimodal de 2,21 B de parámetros con capacidad de entrada de imagen y texto. La model card no detalla la arquitectura interna (número de capas, atención, dimensiones ocultas ni mecanismo de visión), por lo que esos datos deben consultarse en la ficha del modelo base.

El entrenamiento consiste en un SFT de pesos completos (full-weight SFT) durante 3 épocas, con `lr = 1e-5`, `kl_beta = 0.01` con reinicio del ancla por época y semilla 42. Los datos son 322 trayectorias ganadoras verificadas (190.524 tokens de asistente sin enmascarar), con una composición 50/50 de trayectorias limpias y de recuperación de errores, extraídas únicamente del split `train` de `FineEnvs/SmolDataEnvs@v1.1` (excluyendo explícitamente `eval` y `test`). Se aplican dos técnicas concretas: enmascarado de errores a nivel de paso al estilo SWE-Lego (se asignan `-100` a prompts, salidas de herramientas y turnos del asistente que provocan errores, detectados por un delta positivo en `python_errors`) y limitación por tarea al estilo SWE-Gym (`max_per_task = 2`, priorizando las demostraciones más cortas y con menos turnos). No se menciona RLHF ni DPO en esta etapa; el refuerzo por GRPO aparece solo en el modelo de la etapa 2.

## Capacidades

- Generación de texto y razonamiento dentro de un bucle agéntico de varios turnos (media de 6,38 turnos por episodio).
- Entrada multimodal de imagen y texto (pipeline `image-text-to-text`), heredada del modelo base.
- Uso de herramientas (tool calling) en entornos interactivos: la evaluación registra una tasa de errores de herramienta del 75,6 % y una tasa de recuperación de errores del 32,5 %, lo que indica que el modelo está entrenado para recuperarse de fallos de ejecución.
- Finalización de tareas mediante la acción `submit_answer`, alcanzada en el 74,4 % de los episodios.
- Ejecución de código dentro de entornos con intérprete Python (el enmascarado de errores se basa en `python_errors`).
- Razonamiento multi-paso y comportamiento de agente en entornos `openenv` (etiquetas de la model card: `openenv`, `agent-post-training`).
- Capacidades multilingües: no disponibles (no se documentan idiomas soportados).
- Modo de razonamiento extendido o "thinking": no disponible en la información proporcionada.

## Casos de uso

- Agentes de resolución de tareas en entornos interactivos: el modelo está entrenado específicamente para bucles de varios turnos con observaciones de herramientas, por lo que es adecuado para entornos tipo `openenv` donde el agente debe interpretar resultados de ejecución y corregir errores.
- Automatización de tareas de programación con ejecución de código: el enmascarado de turnos que provocan `python_errors` durante el entrenamiento favorece políticas que evitan repetir el mismo fallo, útil en pipelines donde el modelo escribe y ejecuta código Python.
- Punto de partida (warm-start) para post-entrenamiento con RL: el propio autor lo publica como checkpoint de etapa 1 previo al modelo `qwen3.5-2b-order-d-s42` (SFT → GRPO asíncrono filtrado); es el punto de partida natural si se quiere reproducir o extender esa receta.
- Evaluación comparativa de recetas de SFT agéntico: al estar documentados el número de trayectorias, el enmascarado por paso y el capping por tarea, sirve como referencia reproducible frente a otras variantes del mismo grupo experimental.
- Despliegue en entornos con presupuesto de tokens ajustado: la model card reporta 2.407 tokens por episodio, un 53 % menos que la referencia GRPO-only `C`, lo que lo hace adecuado para agentes con límites estrictos de coste por tarea.
- Investigación académica sobre destilación de trayectorias off-policy: el modelo y su código asociado permiten estudiar el efecto del enmascarado de errores a nivel de paso en modelos pequeños, sin necesidad de infraestructura de RL a gran escala.
- Prototipado de asistentes multimodales ligeros: al aceptar imagen y texto y caber en GPU de consumo, es viable para demos locales de asistencia sobre documentos o capturas, siempre que no se requieran garantías de calidad de producción.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre `SmolDataEnvs@v1.1` (`eval_verified`, 61 tareas no vistas × 8 ejecuciones = 488 episodios):

| Metrica | Este modelo | Base (Qwen3.5-2B) | Diferencia |
|---|---|---|---|
| Precisión global | 36,89 % | 18,85 % | +18,03 pts |
| Tareas mejor / peor / empatadas | 37 / 6 / 18 | — | — |
| Dificultad Easy (n=72) | 80,56 % | No disponible | — |
| Dificultad Medium (n=280) | 29,29 % | No disponible | — |
| Dificultad Hard (n=136) | 29,41 % | No disponible | 4,0× base |
| Tasa de error de herramienta | 75,6 % | No disponible | — |
| Recuperación de errores | 32,5 % | No disponible | — |
| Finalización `submit_answer` | 74,4 % | No disponible | — |
| Turnos medios por episodio | 6,38 | No disponible | — |
| Tokens por episodio | 2.407 | No disponible | 53 % menos que la referencia GRPO-only `C` |

Intervalo de confianza reportado para la mejora global: +0,1803 [+0,1168, +0,2418], con proporción de sorteos por encima de cero igual a 1,000. El modelo de etapa 2 de la misma serie (`qwen3.5-2b-order-d-s42`) alcanza un 44,88 % global y un 38,97 % en Hard, pero no se incluyen tablas comparativas con modelos externos (MMLU, HumanEval, GSM8K u otros benchmarks estándar) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentación. Como referencia basada en el tamaño de pesos (2,21 B de parámetros), en FP16/BF16 los pesos ocupan aproximadamente 4,4 GB y en cuantización de 8 bits unos 2,2 GB; el repositorio en safetensors ocupa 8,9 GB, lo que sugiere pesos en BF16/FP16 junto con componentes adicionales del modelo multimodal.
- GPU recomendadas: no disponibles en la información proporcionada. Por tamaño, el modelo es apto para GPU de consumo con al menos 8 GB de VRAM en BF16 y menos en cuantizaciones de 8 o 4 bits; para servir en producción se recomiendan GPUs de centro de datos (A100, H100) si se requiere alto throughput, aunque no se documentan mediciones.
- Cabe en GPU de consumo: sí, previsiblemente en tarjetas de 8-12 GB o superiores en BF16, y en tarjetas de 6-8 GB con cuantización; no hay confirmación oficial en la model card.
- Opciones de despliegue: `transformers` (librería declarada), endpoints compatibles (etiqueta `endpoints_compatible`); no se documentan recetas para vLLM, llama.cpp, Ollama ni TGI, y no se publican pesos GGUF.
- Latencia y throughput estimados: no disponibles. El único dato de coste es de 2.407 tokens por episodio en la evaluación agéntica, sin mediciones de latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (SmolDataEnvs@v1.1) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Asapacsin/qwen3.5-2b-order-b-s42 (este) | 2,21 B | No disponible | 36,89 % global / 29,41 % Hard | Apache 2.0 | Hugging Face, safetensors |
| Asapacsin/qwen3.5-2b-order-d-s42 (etapa 2, misma serie) | 2,21 B (base Qwen3.5-2B) | No disponible | 44,88 % global / 38,97 % Hard | Apache 2.0 (según etiquetas de la serie) | Hugging Face |
| Qwen/Qwen3.5-2B (modelo base) | 2,21 B | No disponible | 18,85 % global | Apache 2.0 | Hugging Face |
| Referencia GRPO-only "C" (mencionada en la model card) | No disponible | No disponible | No disponible (solo se cita que usa más tokens por episodio) | No disponible | No disponible |

No se dispone de comparativas con modelos externos de la misma categoría (otros agentes multimodales de ~2 B) en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados. Al derivar de `Qwen/Qwen3.5-2B` y de trayectorias sintéticas de `SmolDataEnvs`, hereda los sesgos del modelo base y los del generador de trayectorias, sin análisis publicado.
- Riesgo de alucinación: no evaluado en la model card; el entrenamiento con trayectorias verificadas reduce la probabilidad de acciones inválidas, pero no hay métricas de fidelidad factual.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no están documentados; la evaluación se limita a 61 tareas de un único entorno (`SmolDataEnvs@v1.1`), por lo que la generalización fuera de ese dominio no está demostrada.
- Tasa de error de herramienta del 75,6 % y recuperación de errores del 32,5 %: aunque el modelo está entrenado para recuperarse de fallos, la mayoría de los episodios incluyen errores de herramienta, lo que exige tolerancia a fallos en cualquier sistema que lo integre.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones de la licencia del modelo base y del dataset `FineEnvs/SmolDataEnvs` antes de desplegar en producción.
- Es un checkpoint intermedio (etapa 1) y no el modelo final de la serie; para el mejor rendimiento reportado debe usarse `qwen3.5-2b-order-d-s42`.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso comunitario ni de validación independiente.
- El tamaño del repositorio (8,9 GB) es notablemente superior al de los pesos (2,21 B de parámetros), lo que puede indicar componentes adicionales del modelo multimodal u otros artefactos no documentados; debe revisarse antes de asumir requisitos de almacenamiento.
- No se documentan cuantizaciones oficiales ni soporte en motores de inferencia distintos de `transformers`.

## Enlaces

- Hugging Face: https://huggingface.co/Asapacsin/qwen3.5-2b-order-b-s42
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Modelo de etapa 2 (flagship): https://huggingface.co/Asapacsin/qwen3.5-2b-order-d-s42
- Código y reproducibilidad: https://github.com/Asapacsin/agent-post-training-order
- Perfil del autor en GitHub: https://github.com/Asapacsin
- Perfil del autor en LinkedIn: https://www.linkedin.com/in/pascal-wong-abb77b170/
- Dataset: FineEnvs/SmolDataEnvs (referenciado en la model card; no se proporciona URL directa)
- Resultado de búsqueda web sin relación con el modelo (agregadores DEX en criptomonedas): https://www.coingecko.com/learn/what-are-dex-aggregators-in-crypto
