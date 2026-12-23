# balllvin/BS-D-1.1-Flash

## Resumen

BS-D-1.1-Flash es un modelo de decisión multimodal de 4B parámetros desarrollado por el usuario balllvin, calibrado para puntuar recompensas en RL por turnos, evaluar rúbricas, hacer juicios por pares y crítica visual. Deriva de `perplexity-ai/pplx-decider-flash-v1.3` (basado en `Qwen/Qwen3.5-4B`, licencia Apache-2.0) y es un post-entrenamiento de `BS-D-1.0-Flash`.

A diferencia de un modelo generativo, no produce tokens: ejecuta un único forward pass y lee probabilidades calibradas de una cabeza BF16 de 255 filas (`readout.safetensors`) en decenas de milisegundos, con un consumo de 7,94 GB de VRAM. Soporta cuatro tipos de consulta: `noul` (probabilidad sí/no), `choice` (multiclase), `score` (rúbrica ordenada) y `locate` (extracción de spans), sobre texto o imágenes.

La versión 1.1 fusiona un LoRA de rango 16 sobre el LM entrenado con 13.057 ejemplos y actualizaciones acotadas por esfera en la cabeza de lectura, manteniendo los 297 tensores de visión bit a bit idénticos. El autor recomienda usar `BS-D-1.2-Flash` para nuevos proyectos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal derivado de Qwen3.5-4B con cabeza de lectura calibrada de 255 filas (BF16) |
| Parametros totales | 4B (según model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (max_length configurable en `Decider.from_pretrained`) |
| Tipos de cuantizacion | no disponible (pesos en BF16; repo de 9,6 GB) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 + MIT + NO CLAUDE License (MITNC-1.0) |
| Formato de pesos | safetensors (con código personalizado en `source/src`) |

## Arquitectura y entrenamiento

El modelo parte de `perplexity-ai/pplx-decider-flash-v1.3`, un decider multimodal construido sobre `Qwen/Qwen3.5-4B`. En lugar de generar texto, el modelo ejecuta un forward pass y proyecta el estado oculto sobre una cabeza de lectura de 255 filas en BF16 que produce logits calibrados para cada tipo de pregunta. La inferencia se apoya en `flash-linear-attention` como ruta rápida empaquetada en CUDA.

El post-entrenamiento de la versión 1.1 combina un LoRA de rango 16 sobre el LM, entrenado con 13.057 ejemplos, con actualizaciones de la cabeza de lectura acotadas por esfera. Los 297 tensores de visión se mantienen bit a bit idénticos respecto a la versión anterior. El checkpoint incluye temperaturas por tipo en `calibration.json` (`noul: 1.8376`, `score: 1.7929`, `choice: 1.4314`) que se aplican automáticamente cuando `temperature=None`. No se detalla la composición del dataset de entrenamiento ni si hubo RLHF o DPO.

## Capacidades

- Evaluación binaria (`noul`) con probabilidad calibrada sí/no.
- Clasificación multiclase (`choice`) con criterios definidos por el usuario.
- Puntuación por rúbrica ordenada (`score`) con niveles definidos.
- Extracción de spans (`locate`) sobre texto o imágenes.
- Juicio multimodal: acepta imágenes junto al estado (por ejemplo, capturas de pantalla) para crítica visual.
- Modo `isolated`: agrupa varias preguntas sobre un mismo contexto en una sola petición para codificar el estado una única vez.
- Modo `separate` con `FastOptions(compile="layer", cuda_graphs=True)` para scoring en lote de alto rendimiento.
- Salida de logits crudos (`decider.logits(...)`) para recompensas de RL o ranking.
- Consistencia de intercambio (swap consistency) del 95,89 %, útil para juicios por pares promediando (A, B) y (B, A).
- No es un modelo generativo: no produce texto libre.

## Casos de uso

- Recompensa por turno en RL: el modelo puntúa cada turno de una trayectoria de agente con `noul` o `score`, devolviendo probabilidades calibradas en decenas de milisegundos, adecuado para bucles de entrenamiento donde la latencia del reward model es crítica.
- Verificación de trayectorias de agentes de código: con `swe_turn_prm` (92,50 % de acierto en la suite del autor), puede evaluar si un turno de agente hizo progreso real sin entrar en bucles ni fabricar resultados.
- Juicio por pares para preferencias: promediando `(A, B)` y `(B, A)` con `choice` o `logits`, se obtiene un juez de preferencias con consistencia de intercambio del 95,89 %.
- Crítica visual de interfaces: la suite Argus vision (84,38 %) y `ux_interact` (97,32 %) indican que puede evaluar capturas de pantalla para detectar problemas de UX o interacción.
- Grading por rúbrica en pipelines de evaluación: con `score` y criterios ordenados (por ejemplo, 0 a 4), se puede automatizar la evaluación de respuestas de otros modelos en benchmarks internos.
- Filtrado de datos de entrenamiento: usar `noul` o `choice` en modo `isolated` para clasificar grandes volúmenes de pares (estado, pregunta) con una sola codificación del contexto por lote.
- Enrutado de decisiones en producción: `choice` con criterios como `accept`/`retry`/`escalate` permite decidir si una salida se acepta, se reintenta o se escala a revisión humana.

## Benchmarks y rendimiento

Benchmark emparejado global (`n = 2.017` etiquetas):

| Modelo | Accuracy | Macro F1 | Brier (menor) | ECE (menor) | Overconf. wrong (`p > 0.9`) | Swap consistency |
|---|---:|---:|---:|---:|---:|---:|
| BS-D-1.2-Flash | 82,10 % | 0,8573 | 0,2576 | 0,0251 | 17 | 96,45 % |
| BS-D-1.1-Flash | 79,77 % | 0,8470 | 0,2962 | 0,0534 | 53 | 95,89 % |
| BS-D-1.0-Flash | 65,34 % | 0,6499 | 0,4948 | 0,1581 | 148 | 53,27 % |

Accuracy por suite (`n = 2.017` etiquetas):

| Modelo | `sealed_external_bsd` (1.300) | `val_bsd_1_1` (455) | `x_sentiment_gold_72` (216) | `arete_heldout_swap` (46) |
|---|---:|---:|---:|---:|
| BS-D-1.2-Flash | 79,08 % | 90,99 % | 82,41 % | 78,26 % |
| BS-D-1.1-Flash | 76,08 % | 88,13 % | 82,87 % | 86,96 % |
| BS-D-1.0-Flash | 61,46 % | 69,67 % | 81,02 % | 58,70 % |

Sealed Wave 3 y Argus vision:

| Modelo | `swe_turn_prm` (360) | `human_voice` (1.265) | `intentbench` (427) | `threejs_craft` (150) | `ux_interact` (112) | Argus vision (160) |
|---|---:|---:|---:|---:|---:|---:|
| BS-D-1.2-Flash | 96,11 % | 90,28 % | 75,18 % | 100,00 % | 100,00 % | 83,75 % |
| BS-D-1.1-Flash | 92,50 % | 87,27 % | 68,52 % | 66,00 % | 97,32 % | 84,38 % |
| BS-D-1.0-Flash | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

## Requisitos de hardware

- VRAM estimada: 7,94 GB según la model card (pesos en BF16).
- GPU recomendadas: no se especifican modelos concretos; el código soporta CUDA (con ruta rápida opcional vía `flash-linear-attention`) y MPS en Apple Silicon.
- Cabe en GPU de consumo: sí, en tarjetas con al menos 8 GB de VRAM (por ejemplo, RTX 3070/4060 en adelante) en BF16.
- Despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI; el modelo se ejecuta mediante el código personalizado `pplx_decider` incluido en el repositorio (`Decider.from_pretrained`), con modos `isolated` y `separate`, y opciones `FastOptions(compile="layer", cuda_graphs=True)`.
- Latencia: la model card indica "decenas de milisegundos" por forward pass; no se publican cifras de throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Accuracy global | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BS-D-1.1-Flash | 4B | 32.768 | 79,77 % | Apache-2.0 + MITNC-1.0 | Hugging Face |
| BS-D-1.2-Flash | 4B (misma familia) | no disponible | 82,10 % | no disponible | Hugging Face |
| BS-D-1.0-Flash | 4B (misma familia) | no disponible | 65,34 % | no disponible | Hugging Face |

No se dispone de comparativas con reward models o verifiers de otras familias en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo: no puede producir texto libre ni mantener conversaciones; solo responde a los cuatro tipos de consulta (`noul`, `choice`, `score`, `locate`).
- El autor recomienda usar `BS-D-1.2-Flash` para nuevos proyectos, lo que sugiere que 1.1 está en modo de mantenimiento.
- Los benchmarks son internos del autor (suites `sealed_external_bsd`, `val_bsd_1_1`, `swe_turn_prm`, etc.) y no se han validado de forma independiente.
- El rendimiento en `threejs_craft` (66,00 %) e `intentbench` (68,52 %) es notablemente inferior al de 1.2, lo que indica regresiones en algunas tareas.
- La licencia adicional MIT + NO CLAUDE (MITNC-1.0) impone restricciones específicas sobre el uso con Claude; revisar antes de uso comercial.
- Requiere código personalizado (`custom-code`) y la librería `pplx_decider` incluida en el repo, lo que complica el despliegue en servidores de inferencia estándar.
- Idiomas soportados no disponibles en la información; no se garantiza cobertura multilingüe.
- Riesgo de sobreconfianza: 53 predicciones erróneas con `p > 0.9` en el benchmark global (frente a 17 en 1.2).
- El recuento de parámetros no está verificado y no debe usarse para inferir tamaño de pesos o VRAM.

## Enlaces

- Hugging Face: https://huggingface.co/balllvin/BS-D-1.1-Flash
- Modelo base: https://huggingface.co/balllvin/BS-D-1.0-Flash
- Versión recomendada: https://huggingface.co/balllvin/BS-D-1.2-Flash
- Licencia MITNC-1.0: https://github.com/the-shop/mitnc
