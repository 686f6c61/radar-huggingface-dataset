# Janechen525/dualsys-vla-qwen35-2b-grpo

## Resumen

DualsysVLA Qwen3.5-2B es un planificador para robots construido sobre el modelo base Qwen/Qwen3.5-2B y ajustado mediante GRPO (Group Relative Policy Optimization) dentro del arnés DualsysVLA H1. El autor, Janechen525, publica tres exportaciones de inferencia en BF16 (pasos GRPO 10, 20 y 30) que actúan como cerebro de planificación en tareas de manipulación robótica evaluadas sobre el benchmark LIBERO.

El modelo no genera acciones motoras directamente: emite llamadas a herramientas (`sam`, `move_to`, `vla(instruction, duration_s)` y `stop`) que orquestan los modelos congelados SAM3 y OpenPI `pi05_libero`. Su relevancia radica en que demuestra que un modelo de 2B parámetros, con contexto de 8192 tokens y hasta 6 imágenes por episodio, puede alcanzar un 55,000 % de éxito estricto en LIBERO160 tras RL, frente al 36,875 % de la inicialización SFT.

La ficha cubre las especificaciones, el proceso de entrenamiento, las capacidades y los límites de estos checkpoints de inferencia, que no son reanudables para continuar el entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) derivado de Qwen/Qwen3.5-2B |
| Parametros totales | 2B (según el nombre del modelo base; no se detalla desglose) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens; límite de respuesta 768 tokens; máximo 6 imágenes por episodio |
| Tipos de cuantizacion | BF16 (exportaciones publicadas); no se indican otras |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (617 tensores BF16 por checkpoint) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B, un transformer multimodal de 2B parámetros, y se inicializa desde un checkpoint SFT local denominado SFT756 (epoch 4, checkpoint-3568), que no es el modelo 4B entrenado con SFT554 publicado. Sobre esa base se aplica GRPO con 840 celdas congeladas de tarea/estado inicial que cubren 35 tareas de LIBERO, excluyendo los estados iniciales de evaluación.

El entrenamiento se ejecutó en cuatro RTX 3090 con FSDP1 FULL_SHARD DP4, un planificador vLLM TP4, batch 32 × rollout 8, micro-batch de actualización 1, 32 slots de entorno y tasa de aprendizaje 5e-7. El cálculo se hizo en BF16 con pesos maestros y gradientes en FP32, aunque las exportaciones solo contienen pesos BF16. El razonamiento (thinking) está desactivado y la temperatura de rollout es 0,6. Los límites de episodio son 20 turnos, 400 pasos de control en tareas cortas y 600 en tareas largas, con un máximo de 600 segundos. Los modelos SAM3 y OpenPI π0.5 permanecen congelados.

## Capacidades

- Planificación robótica multimodal: consume imágenes del robot y contexto textual para emitir llamadas a herramientas.
- Tool calling restringido al protocolo H1: `sam`, `move_to`, `vla(instruction, duration_s)` y `stop`.
- Razonamiento multi-paso dentro de un episodio, con hasta 20 turnos y 6 imágenes por episodio.
- Generación de texto e instrucciones en lenguaje natural para el modelo VLA subyacente.
- Procesamiento de imagen y texto (pipeline image-text-to-text).
- Plantilla de chat incluida y archivos completos de tokenizer y processor.
- Modo thinking desactivado en estas exportaciones.

## Casos de uso

- Evaluación de manipulación robótica en LIBERO: el modelo actúa como planificador que decide qué herramienta invocar en cada turno; con 8192 tokens de contexto puede mantener el historial completo de un episodio de hasta 20 turnos e integrar hasta 6 imágenes.
- Orquestación de SAM3 y OpenPI π0.5: el planificador emite llamadas `sam` para segmentación y `vla(instruction, duration_s)` para ejecutar acciones, manteniendo ambos modelos congelados y separados del bucle de decisión.
- Investigación en RL para robótica: los tres checkpoints (pasos 10, 20 y 30) permiten comparar el efecto de más actualizaciones de GRPO sobre la tasa de éxito estricta (48,125 % → 48,125 % → 55,000 %).
- Desarrollo de arneses de evaluación: el repositorio incluye `evaluation.json` con resultados por suite, distribuciones de turnos y conteos de llamadas a herramientas, útil para reproducir protocolos de evaluación.
- Integración en pipelines de simulación con vLLM: el entrenamiento usó un planificador vLLM TP4, por lo que el checkpoint es desplegable en servidores de inferencia compatibles con endpoints.
- Análisis de eficiencia de planificadores pequeños: con 2B parámetros y BF16, el modelo cabe en GPUs de consumo (RTX 3090 fue la plataforma de entrenamiento), lo que facilita experimentos de bajo coste.

## Benchmarks y rendimiento

| Checkpoint | Paso GRPO | Actualizaciones del optimizador | Éxitos estrictos LIBERO160 | SR | Turnos medios |
|---|---:|---:|---:|---:|---:|
| step-000010 | 10 | 110 | 77/160 | 48,125 % | 10,562 |
| step-000020 | 20 | 206 | 77/160 | 48,125 % | 9,419 |
| step-000030 | 30 | 297 | 88/160 | 55,000 % | 9,025 |
| Inicialización SFT | — | — | 59/160 | 36,875 % | no disponible |

Desglose por suite del paso 30 (40 episodios por suite): Spatial 29, Object 31, Goal 20 y Long 8. El éxito estricto exige alcanzar el éxito del entorno con una llamada final `stop()` válida; los 160 episodios por checkpoint son válidos y sin errores de infraestructura. No se reclama puntuación en LIBERO-PRO800, que estaba pendiente en el momento de la publicación.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio ocupa 13,3 GB en total, repartido entre tres checkpoints BF16 de 617 tensores cada uno.
- GPU de entrenamiento: 4 × RTX 3090 con FSDP1 FULL_SHARD DP4 y un planificador vLLM TP4.
- GPU recomendadas: no disponibles; el entrenamiento se validó en RTX 3090, lo que sugiere que un checkpoint individual en BF16 cabe en GPUs de consumo de gama alta.
- Despliegue: Transformers 5.19.0 con `AutoModelForImageTextToText` y `AutoProcessor`, seleccionando la subcarpeta del checkpoint; vLLM fue usado como planificador durante el entrenamiento.
- Latencia y throughput: no disponibles.
- Herramientas externas: SAM3 y OpenPI `pi05_libero` se descargan por separado y no están incluidos en el repositorio.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DualsysVLA Qwen3.5-2B (este) | 2B | 8192 | 55,000 % SR estricto en LIBERO160 (paso 30) | Apache 2.0 | Hugging Face, tres checkpoints |
| Qwen/Qwen3.5-2B (base) | 2B | no disponible | no disponible | no disponible | Hugging Face |
| DualsysVLA 4B (SFT554) | 4B | no disponible | no disponible | no disponible | mencionado en la model card, sin datos |

No se dispone de comparativas con otros planificadores VLA en la información proporcionada.

## Limitaciones y advertencias

- Los checkpoints son exportaciones de inferencia BF16, no reanudables para continuar el entrenamiento (sin estado del optimizador).
- La raíz del repositorio contiene documentación, no un modelo por defecto: hay que seleccionar explícitamente la subcarpeta del checkpoint.
- Los resultados son del servidor original y no garantizan resultados idénticos en un entorno nuevo.
- Depende de SAM3 y OpenPI `pi05_libero` congelados, que deben descargarse aparte.
- El razonamiento (thinking) está desactivado; no se ha evaluado con modo thinking activo.
- No se ha publicado puntuación en LIBERO-PRO800.
- El modelo es un planificador de herramientas, no un generador de acciones robóticas: no debe interpretarse una respuesta de texto como acción motora.
- El conjunto de datos SFT756 y el checkpoint de inicialización no se incluyen en el repositorio.
- No se dispone de información sobre idiomas soportados ni sesgos conocidos.
- Licencia Apache 2.0 permite uso comercial, pero las herramientas externas (SAM3, OpenPI) tienen sus propias condiciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Janechen525/dualsys-vla-qwen35-2b-grpo
- Dataset RL840: https://huggingface.co/datasets/Janechen525/dualsys-vla-rl840 (revisión `740a98ede5ae937eff55fb895618560b9feab570`)
- Guía de despliegue: https://github.com/BettyChen0616/dualsys-vla/blob/release/3090/docs/deployment/README.md
- Repositorio de código: https://github.com/BettyChen0616/dualsys-vla (rama `release/3090`, etiqueta `v2026.12.14-3090`, commit `b862630f5e7eb01f43a57852e22eeb6d7b47a6b2`)
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
