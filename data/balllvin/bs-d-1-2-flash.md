# balllvin/BS-D-1.2-Flash

## Resumen

BS-D-1.2-Flash es un modelo de decisión multimodal de 4.000 millones de parámetros desarrollado por el usuario balllvin, especializado en puntuación de recompensas para aprendizaje por refuerzo a nivel de turno, calificación con rúbricas, comparación por pares y crítica visual. Deriva por ajuste fino de `perplexity-ai/pplx-decider-flash-v1.3`, a su vez basado en `Qwen/Qwen3.5-4B` con licencia Apache-2.0, y se publica bajo la misma licencia permisiva.

A diferencia de un modelo generativo convencional, BS-D-1.2-Flash no produce tokens: ejecuta un único forward pass y lee probabilidades calibradas de una cabeza BF16 de 255 filas (`readout.safetensors`) en aproximadamente 37 ms por rollout, con un consumo de 7,94 GB de VRAM. La versión 1.2 fusiona un LoRA de rango 16 sobre el modelo de lenguaje, entrenado con 14.143 ejemplos, junto con límites de lectura más estrictos y calibración v2, manteniendo los 297 tensores de visión idénticos bit a bit.

Su relevancia actual radica en que cubre cuatro tipos de consulta sobre texto o imágenes (`noul` para probabilidad sí/no, `choice` para clasificación multiclase, `score` para rúbricas ordenadas y `locate` para extracción de spans), lo que lo convierte en una pieza útil como verificador o juez dentro de pipelines de RL y de evaluación automática de agentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal derivado de Qwen/Qwen3.5-4B con cabeza de decisión BF16 de 255 filas y LoRA de rango 16 fusionado |
| Parametros totales | 4.000 millones (según model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (valor `max_length` usado en el ejemplo de la model card) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo de 9,6 GB, con `readout.safetensors` y código propio en `source/src`) |

## Arquitectura y entrenamiento

El modelo parte de `perplexity-ai/pplx-decider-flash-v1.3`, construido sobre `Qwen/Qwen3.5-4B`, y conserva la torre de visión completa sin modificaciones (297 tensores bit-identical según la model card). Sobre esa base se añade una cabeza de lectura BF16 de 255 filas que devuelve probabilidades calibradas para cada tipo de pregunta, en lugar de generar texto token a token. La inferencia se realiza en un único forward pass, con opciones de modo `isolated` (codifica el estado una sola vez para varias preguntas del mismo contexto) y `separate`, además de una ruta rápida opcional con `flash-linear-attention`, compilación por capas y CUDA graphs.

El ajuste de la versión 1.2 fusiona un LoRA de rango 16 entrenado sobre 14.143 ejemplos, con límites de lectura más ajustados y una recalibración v2. La calibración se aplica mediante temperaturas por tipo de pregunta almacenadas en `calibration.json` (`noul`: 1,7719; `score`: 1,3542; `choice`: 1,7500), que se usan automáticamente cuando `temperature=None`. No se detalla en la información disponible la composición del dataset de entrenamiento ni si hubo etapas de RLHF o DPO.

## Capacidades

- Puntuación de recompensa a nivel de turno para RL: modo `noul` que devuelve probabilidad sí/no calibrada sobre si un turno avanza la solución sin entrar en bucles.
- Clasificación multiclase (`choice`) con criterios etiquetados, útil para veredictos tipo pass/revise/fail.
- Calificación con rúbricas ordenadas (`score`) con criterios discretos definidos por el usuario.
- Extracción de spans (`locate`) sobre texto o imágenes.
- Evaluación multimodal: acepta imágenes junto al estado textual (por ejemplo, capturas de escritorio y móvil) para crítica visual y juicio de interfaz.
- Comparación por pares: la model card recomienda promediar `(A, B)` y `(B, A)` para comprobaciones de preferencia, con una consistencia de intercambio del 96,45 %.
- Salida de logits crudos mediante `decider.logits(...)` para recompensas de RL o ranking.
- Procesamiento por lotes de alta velocidad en CUDA con `FastOptions(compile="layer", cuda_graphs=True)`.
- No es un modelo generativo: no produce texto libre, tool calling ni razonamiento multi-paso conversacional.

## Casos de uso

- Puntuación de recompensas en RL de agentes: el modelo evalúa cada turno de una trayectoria con la pregunta `noul` y devuelve una probabilidad calibrada en unos 37 ms, lo que permite integrarlo como reward model en bucles de entrenamiento sin coste de generación.
- Verificación de soluciones matemáticas o financieras: con el modo `score` y una rúbrica de cinco niveles (de "Wrong" a "Verified complete"), se puede comprobar si un turno intermedio de un agente que calcula flujos de caja ha avanzado correctamente.
- Evaluación automática de asistentes conversacionales: el modo `choice` con criterios pass/revise/fail permite clasificar respuestas de un chatbot en producción y detectar regresiones tras cambios de prompt o modelo.
- Crítica visual de interfaces: al aceptar imágenes, el modelo puede juzgar capturas de escritorio y móvil para evaluar consistencia de UI, algo útil en pipelines de QA de producto o en benchmarks de agentes que manipulan interfaces.
- Ranking y selección de respuestas candidatas: usando `decider.logits(...)` se obtienen puntuaciones comparables que permiten ordenar múltiples salidas de un generador y elegir la mejor sin un segundo modelo generativo.
- Detección de bucles y turnos improductivos: la pregunta `turn_is_productive` del ejemplo de la model card sirve para filtrar trayectorias de agentes que repiten acciones, reduciendo el coste de entrenamiento en RL.
- Extracción de spans para anotación: el modo `locate` permite señalar fragmentos concretos en texto o imagen, útil en tareas de etiquetado asistido o de verificación de citas.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre un benchmark emparejado de 2.017 etiquetas:

| Modelo | Accuracy | Macro F1 | Brier (menor mejor) | ECE (menor mejor) | Errores con p > 0,9 | Consistencia de intercambio |
|---|---:|---:|---:|---:|---:|---:|
| BS-D-1.2-Flash | 82,10 % | 0,8573 | 0,2576 | 0,0251 | 17 | 96,45 % |
| BS-D-1.1-Flash | 79,77 % | 0,8470 | 0,2962 | 0,0534 | 53 | 95,89 % |
| BS-D-1.0-Flash | 65,34 % | 0,6499 | 0,4948 | 0,1581 | 148 | 53,27 % |

Precisión por suite (n = 2.017 etiquetas):

| Modelo | `sealed_external_bsd` (1.300) | `val_bsd_1_1` (455) | `x_sentiment_gold_72` (216) | `arete_heldout_swap` (46) |
|---|---:|---:|---:|---:|
| BS-D-1.2-Flash | 79,08 % | 90,99 % | 82,41 % | 78,26 % |
| BS-D-1.1-Flash | 76,08 % | 88,13 % | 82,87 % | 86,96 % |
| BS-D-1.0-Flash | 61,46 % | 69,67 % | 81,02 % | 58,70 % |

Sealed Wave 3 y visión Argus:

| Modelo | `swe_turn_prm` (360) | `human_voice` (1.265) | `intentbench` (427) | `threejs_craft` (150) | `ux_interact` (112) | Argus vision (160) |
|---|---:|---:|---:|---:|---:|---:|
| BS-D-1.2-Flash | 96,11 % | 90,28 % | 75,18 % | 100,00 % | 100,00 % | 83,75 % |
| BS-D-1.1-Flash | 92,50 % | 87,27 % | 68,52 % | 66,00 % | 97,32 % | 84,38 % |

## Requisitos de hardware

- VRAM estimada: 7,94 GB en inferencia según la model card, con 0,016 GB en estado de reposo ("asleep").
- GPU recomendadas: no se especifican modelos concretos; la model card menciona rutas CUDA (con `flash-linear-attention` opcional), MPS en Apple Silicon y CPU como alternativas.
- Cabe en GPU de consumo: con 7,94 GB de VRAM, encaja en tarjetas de 12 GB o superiores (por ejemplo, RTX 3060 12 GB, RTX 4070, RTX 4090), aunque la model card no lo confirma explícitamente.
- Opciones de despliegue: el modelo se ejecuta con código propio (`pplx_decider.Decider`) cargado desde `source/src` del repositorio, usando PyTorch, torchvision, transformers, safetensors, pillow y huggingface-hub. No se mencionan vLLM, llama.cpp, Ollama ni TGI, y al ser un modelo de clasificación con cabeza personalizada no se espera compatibilidad directa con esos servidores.
- Latencia y throughput: aproximadamente 37 ms por rollout en el ejemplo de la model card; existe una ruta rápida en CUDA con compilación por capas y CUDA graphs para scoring por lotes de alta velocidad, aunque no se publican cifras de throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BS-D-1.2-Flash | 4.000 M | 32.768 tokens | Decisor multimodal (noul, choice, score, locate) | Apache-2.0 | Hugging Face (36 descargas) |
| BS-D-1.1-Flash | 4.000 M (misma base) | No disponible | Decisor multimodal, versión anterior | Apache-2.0 | Hugging Face |
| BS-D-1.0-Flash | 4.000 M (misma base) | No disponible | Decisor multimodal, versión inicial | Apache-2.0 | Hugging Face |
| pplx-decider-flash-v1.3 | No disponible | No disponible | Decisor base sobre Qwen3.5-4B | Apache-2.0 | Hugging Face (referenciado como base) |

No se dispone de comparativas con modelos de otras familias (por ejemplo, reward models de Qwen o Llama) en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo: no puede producir texto, mantener conversaciones ni ejecutar tool calling; solo devuelve probabilidades o etiquetas sobre preguntas predefinidas.
- Riesgo de alucinación en el sentido de clasificaciones erróneas: aunque la calibración es buena (ECE 0,0251), el 17,9 % de las etiquetas del benchmark emparejado se clasifican incorrectamente y persisten 17 errores con confianza superior a 0,9.
- La consistencia de intercambio es del 96,45 %, por lo que en comparaciones por pares conviene promediar `(A, B)` y `(B, A)` como recomienda la model card.
- El rendimiento en `arete_heldout_swap` (78,26 %) y en Argus vision (83,75 %) es inferior al de la versión 1.1, lo que sugiere regresiones localizadas en ciertos dominios.
- El modelo requiere código personalizado (`custom-code`) y no sigue la interfaz estándar de `transformers`, lo que complica su integración en herramientas de despliegue habituales.
- No se especifican los idiomas soportados; la model card está en inglés y no hay evidencia de capacidades multilingües.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base (`perplexity-ai/pplx-decider-flash-v1.3` y `Qwen/Qwen3.5-4B`) impone sus propias condiciones que conviene revisar.
- El repositorio tiene solo 36 descargas y 0 likes, por lo que no hay evidencia comunitaria de robustez en producción.
- No se publican datos sobre sesgos, composición del dataset de entrenamiento ni evaluaciones de seguridad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/balllvin/BS-D-1.2-Flash
- Versión anterior BS-D-1.1-Flash: https://huggingface.co/balllvin/BS-D-1.1-Flash
- Versión inicial BS-D-1.0-Flash: https://huggingface.co/balllvin/BS-D-1.0-Flash
- Modelo base referenciado: `perplexity-ai/pplx-decider-flash-v1.3` (no se proporciona URL directa en la información disponible)
- Modelo subyacente: `Qwen/Qwen3.5-4B` (no se proporciona URL directa en la información disponible)
