# balllvin/BS-D-1.2-Flash

## Resumen

BS-D-1.2-Flash es un modelo de decisión multimodal de 4.000 millones de parámetros desarrollado por el usuario balllvin, calibrado específicamente para puntuar recompensas en RL por turnos, evaluar rúbricas, hacer juicios por pares y crítica visual. Deriva por fine-tuning de `perplexity-ai/pplx-decider-flash-v1.3`, que a su vez parte de `Qwen/Qwen3.5-4B` (Apache-2.0), y es la versión v1.2 tras las iteraciones 1.0 y 1.1.

A diferencia de un modelo generativo, no produce tokens: ejecuta una única pasada forward y lee probabilidades calibradas de una cabeza BF16 de 255 filas (`readout.safetensors`), con un coste aproximado de 37 ms por rollout, 7,94 GB de VRAM en uso y 0,016 GB en reposo. La versión 1.2 fusiona un LoRA de rango 16 entrenado sobre 14.143 ejemplos con límites de readout más ajustados y calibración v2, manteniendo los 297 tensores de visión idénticos bit a bit respecto a la versión anterior.

Su relevancia actual radica en que cubre un hueco poco poblado: modelos pequeños, rápidos y calibrados para servir como verificadores y reward models en pipelines de RL y agentes, con soporte multimodal (texto e imagen) y cuatro modos de consulta (yes/no, elección múltiple, puntuación ordenada y extracción de spans).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal derivado de Qwen3.5-4B (base: `perplexity-ai/pplx-decider-flash-v1.3`), con cabeza de readout BF16 de 255 filas |
| Parámetros totales | 4B (aproximado, según model card) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (configurado en `max_length` del ejemplo de uso) |
| Tipos de cuantización | No disponible (pesos en BF16; el repo ocupa 9,6 GB) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0, con licencia adicional MIT + NO CLAUDE (MITNC-1.0) |
| Formato de pesos | safetensors (PyTorch, `custom-code`) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-4B` a través de `perplexity-ai/pplx-decider-flash-v1.3` y se post-entrena como modelo de decisión: en lugar de generar texto, ejecuta un forward pass y proyecta el estado latente sobre una cabeza de 255 filas en BF16 para obtener probabilidades calibradas. Soporta cuatro tipos de consulta: `noul` (probabilidad sí/no), `choice` (clasificación multiclase), `score` (rúbrica ordenada) y `locate` (extracción de spans). Incluye un modo `isolated` que codifica el estado una sola vez para múltiples preguntas sobre el mismo contexto, y un modo `separate` con `FastOptions(compile="layer", cuda_graphs=True)` para scoring por lotes de alta velocidad en CUDA.

El entrenamiento de la versión 1.2 fusiona un LoRA de rango 16 sobre el LM, entrenado con 14.143 ejemplos, junto con límites de readout más estrictos y calibración v2. Los 297 tensores de visión se mantienen bit-idénticos respecto a la versión 1.1. El checkpoint incluye temperaturas por tipo en `calibration.json` (`noul: 1.7719`, `score: 1.3542`, `choice: 1.7500`) que se aplican automáticamente cuando `temperature=None`. Para recompensas RL o ranking se expone `decider.logits(...)`; para juicios por pares se recomienda promediar `(A, B)` y `(B, A)`.

## Capacidades

- Evaluación de recompensas por turno para RL (`noul`, `score`, `choice`, `locate`).
- Clasificación binaria calibrada (probabilidad sí/no) con temperatura configurable.
- Clasificación multiclase con criterios definidos por el usuario.
- Puntuación ordenada sobre rúbricas (por ejemplo, escalas 0-4).
- Extracción de spans sobre texto o imagen.
- Juicio por pares (pairwise judging) con consistencia de intercambio del 96,45 %.
- Crítica visual multimodal (entrada de imágenes junto al estado textual).
- Scoring por lotes de alta velocidad en CUDA con `cuda_graphs` y compilación por capas.
- Modo `isolated` para codificar un contexto una sola vez y resolver múltiples preguntas.
- No es un modelo generativo: no produce texto libre, tool calling ni razonamiento multi-paso autónomo.

## Casos de uso

- Reward model en RL por turnos: el modelo puntúa cada turno de un agente con `score` o `noul` en ~37 ms por rollout, lo que permite integrarlo en bucles de PPO/GRPO sin cuello de botella en la fase de reward.
- Verificación de soluciones matemáticas o de código en pipelines de evaluación: con `mode="isolated"` se codifica el estado una vez y se lanzan varias preguntas (corrección, completitud, rúbrica) sobre el mismo contexto, reduciendo el coste de encoding.
- Juicio por pares para ranking de respuestas: promediando `(A, B)` y `(B, A)` se obtiene una preferencia robusta frente a sesgo posicional, útil para construir datasets de preferencia o filtrar salidas de modelos generativos.
- Crítica visual en agentes que operan interfaces: los 297 tensores de visión permiten evaluar capturas de escritorio o móvil (suite Argus vision, 83,75 % de acierto) para decidir si una acción de UI ha tenido éxito.
- Filtrado de datos de entrenamiento: clasificación masiva con `choice` sobre pares instrucción-respuesta para descartar ejemplos de baja calidad antes de un SFT, usando `logits(...)` como señal continua de ranking.
- Verificador en pipelines de CI/CD para agentes de código: la suite `swe_turn_prm` (96,11 %) indica que el modelo discrimina turnos productivos frente a bucles en tareas de ingeniería de software, lo que permite cortar rollouts improductivos.
- Evaluación de UX e interacción: las suites `ux_interact` (100 %) y `threejs_craft` (100 %) lo hacen adecuado para puntuar artefactos interactivos generados por agentes en entornos de evaluación cerrados.
- Moderación y análisis de sentimiento fino: la suite `x_sentiment_gold_72` (82,41 %) respalda su uso como clasificador de sentimiento o intención con probabilidades calibradas (ECE 0,0251).

## Benchmarks y rendimiento

Benchmark emparejado global (`n = 2.017` etiquetas):

| Modelo | Accuracy | Macro F1 | Brier (menor mejor) | ECE (menor mejor) | Sobreconfianza en errores (`p > 0,9`) | Consistencia de intercambio |
|---|---:|---:|---:|---:|---:|---:|
| **BS-D-1.2-Flash** | **82,10 %** | **0,8573** | **0,2576** | **0,0251** | **17** | **96,45 %** |
| BS-D-1.1-Flash | 79,77 % | 0,8470 | 0,2962 | 0,0534 | 53 | 95,89 % |
| BS-D-1.0-Flash | 65,34 % | 0,6499 | 0,4948 | 0,1581 | 148 | 53,27 % |

Accuracy por suite (`n = 2.017` etiquetas):

| Modelo | `sealed_external_bsd` (1.300) | `val_bsd_1_1` (455) | `x_sentiment_gold_72` (216) | `arete_heldout_swap` (46) |
|---|---:|---:|---:|---:|
| **BS-D-1.2-Flash** | **79,08 %** | **90,99 %** | 82,41 % | 78,26 % |
| BS-D-1.1-Flash | 76,08 % | 88,13 % | **82,87 %** | **86,96 %** |
| BS-D-1.0-Flash | 61,46 % | 69,67 % | 81,02 % | 58,70 % |

Sealed Wave 3 y visión Argus:

| Modelo | `swe_turn_prm` (360) | `human_voice` (1.265) | `intentbench` (427) | `threejs_craft` (150) | `ux_interact` (112) | Argus vision (160) |
|---|---:|---:|---:|---:|---:|---:|
| **BS-D-1.2-Flash** | **96,11 %** | **90,28 %** | **75,18 %** | **100,00 %** | **100,00 %** | 83,75 % |
| BS-D-1.1-Flash | 92,50 % | 87,27 % | 68,52 % | 66,00 % | 97,32 % | **84,38 %** |

## Requisitos de hardware

- VRAM en inferencia: 7,94 GB en uso en BF16 (según model card); 0,016 GB en reposo.
- GPU recomendadas: cualquier GPU con al menos ~8 GB de VRAM en BF16; el modo `separate` con `FastOptions(compile="layer", cuda_graphs=True)` está pensado para CUDA (A100, H100, RTX 4090, etc.).
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más (por ejemplo, RTX 3060 Ti, RTX 3070, RTX 4060 Ti, RTX 4070 en adelante). También hay ruta para MPS (Apple Silicon) y CPU.
- Despliegue: el modelo se carga vía `huggingface_hub.snapshot_download` + `pplx_decider.Decider` (código custom incluido en el repo). Dependencias: `torch`, `torchvision`, `transformers`, `safetensors`, `pillow`, `huggingface-hub`; opcionalmente `flash-linear-attention` para la ruta CUDA empaquetada.
- Latencia: ~37 ms por rollout en el modo `isolated` (según model card).
- Throughput: no disponible de forma explícita; el modo `separate` con `cuda_graphs` está orientado a scoring por lotes de alta velocidad.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BS-D-1.2-Flash | 4B | 32.768 | Decisor multimodal no generativo | Apache-2.0 + MITNC-1.0 | Hugging Face (55 descargas) |
| BS-D-1.1-Flash | 4B (misma base) | No disponible | Decisor multimodal | Apache-2.0 | Hugging Face |
| BS-D-1.0-Flash | 4B (misma base) | No disponible | Decisor multimodal | Apache-2.0 | Hugging Face |
| `perplexity-ai/pplx-decider-flash-v1.3` | No disponible | No disponible | Decisor (base) | Apache-2.0 | Hugging Face |
| `Qwen/Qwen3.5-4B` | 4B | No disponible | LLM generativo base | Apache-2.0 | Hugging Face |

No se dispone de comparativas con reward models estándar (por ejemplo, basados en Qwen o Llama) en la información proporcionada.

## Limitaciones y advertencias

- El modelo no genera texto: no sirve para tareas generativas, tool calling ni razonamiento multi-paso autónomo.
- La model card no declara idiomas soportados; no hay evidencia de rendimiento multilingüe fuera del inglés.
- El benchmark se ha evaluado sobre suites internas del autor (`sealed_external_bsd`, `val_bsd_1_1`, etc.), lo que limita la comparabilidad con estándares públicos como MMLU o GSM8K.
- En `arete_heldout_swap` la versión 1.2 obtiene 78,26 % frente al 86,96 % de 1.1, y en Argus vision 83,75 % frente a 84,38 %: la mejora no es uniforme entre suites.
- Licencia adicional MIT + NO CLAUDE (MITNC-1.0): restringe usos asociados a Claude/Anthropic; conviene revisar los términos antes de uso comercial.
- Requiere `trust_remote_code` (código custom incluido en el repo), lo que implica ejecutar código del autor.
- Riesgo de sobreconfianza: aunque bajo (17 errores con `p > 0,9` sobre 2.017 etiquetas), no es nulo; para decisiones críticas conviene usar `logits(...)` en lugar de umbrales duros.
- Las temperaturas de calibración vienen fijadas en `calibration.json`; alterarlas sin recalibrar degrada la ECE.
- La base es `Qwen3.5-4B` vía un modelo intermedio de Perplexity; los sesgos heredados de la base no están documentados.
- El recuento de parámetros de la ficha de Hugging Face está marcado como no verificado; el tamaño de 4B proviene de la model card, no de los pesos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/balllvin/BS-D-1.2-Flash
- Versión anterior 1.1: https://huggingface.co/balllvin/BS-D-1.1-Flash
- Versión anterior 1.0: https://huggingface.co/balllvin/BS-D-1.0-Flash
- Licencia MITNC-1.0 (fuente): https://github.com/the-shop/mitnc
