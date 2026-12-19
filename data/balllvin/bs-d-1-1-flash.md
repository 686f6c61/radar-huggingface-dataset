# balllvin/BS-D-1.1-Flash

## Resumen

BS-D-1.1-Flash es un modelo de decisión multimodal de 4.000 millones de parámetros desarrollado por el usuario balllvin, especializado en evaluación y puntuación (reward scoring, rubric grading, pairwise judging y crítica visual) para flujos de entrenamiento por refuerzo (RL) y verificación de agentes. Deriva de BS-D-1.0-Flash, que a su vez se basa en `perplexity-ai/pplx-decider-flash-v1.3` (construido sobre Qwen3.5-4B con licencia Apache-2.0).

A diferencia de un modelo generativo convencional, no produce tokens: realiza una única pasada forward y lee probabilidades calibradas de una cabeza BF16 de 255 filas (`readout.safetensors`), devolviendo resultados en decenas de milisegundos con un consumo de 7,94 GB de VRAM. Soporta cuatro tipos de consulta: `noul` (probabilidad sí/no), `choice` (clasificación multiclase), `score` (rúbrica ordenada) y `locate` (extracción de spans), tanto sobre texto como sobre imágenes.

La versión 1.1 fusiona un LoRA de rango 16 entrenado sobre 13.057 ejemplos con actualizaciones del readout acotadas por esfera, manteniendo los 297 tensores de visión bit a bit idénticos respecto a la versión anterior. Es relevante porque ofrece una alternativa ligera y calibrada a los modelos verificadores generativos en pipelines de RLHF/PRM, con temperaturas por tipo de pregunta precalibradas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal derivado de Qwen3.5-4B (base: `perplexity-ai/pplx-decider-flash-v1.3`), con cabeza de readout BF16 de 255 filas y LoRA de rango 16 fusionado |
| Parametros totales | 4B (según model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 32.768 tokens (`max_length=32_768` en el ejemplo de uso) |
| Tipos de cuantizacion | No disponible (pesos en BF16; no se documentan variantes GGUF, AWQ ni GPTQ) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y código Python custom (`source/src/pplx_decider`), librería pytorch |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B (probablemente con atención lineal, dado el soporte opcional de `flash-linear-attention` para una ruta rápida empaquetada en CUDA) y añade una cabeza de decisión calibrada de 255 filas en BF16. En lugar de generar texto, ejecuta una pasada forward y extrae probabilidades directamente del readout, lo que reduce la latencia a decenas de milisegundos frente a los cientos de milisegundos o segundos de un modelo generativo equivalente. El modo `isolated` permite agrupar varias preguntas sobre el mismo contexto en una sola petición para codificar el estado una única vez; el modo `separate` con `FastOptions(compile="layer", cuda_graphs=True)` está pensado para scoring en lote de alta velocidad con logits crudos.

El entrenamiento de la versión 1.1 consistió en fusionar un LoRA de rango 16 entrenado sobre 13.057 ejemplos con actualizaciones del readout restringidas a una esfera (sphere-bounded), conservando los 297 tensores de visión sin cambios. La calibración se documenta en `calibration.json` con temperaturas por tipo de pregunta (`noul: 1.8376`, `score: 1.7929`, `choice: 1.4314`), aplicadas por defecto cuando `temperature=None`. No se especifican en la información disponible el número total de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Evaluación binaria de estados y turnos mediante `noul` (probabilidad sí/no calibrada).
- Clasificación multiclase con `choice`, con criterios definidos por el usuario.
- Puntuación con rúbrica ordenada mediante `score` (por ejemplo, escalas 0-4 con descripciones por nivel).
- Extracción de spans con `locate`.
- Evaluación multimodal: acepta imágenes junto al estado de texto (por ejemplo, capturas de pantalla) para crítica visual y juicio de interfaz.
- Scoring de recompensa para RL: acceso a logits crudos con `decider.logits(...)` para recompensas continuas o ranking.
- Comparación por pares: promediando `(A, B)` y `(B, A)` se obtiene consistencia de intercambio (swap consistency) del 95,89 %.
- Calibración por temperatura por tipo de pregunta, aplicada automáticamente.
- Procesamiento por lotes con `mode="isolated"` para codificar un contexto una sola vez y responder múltiples preguntas.
- No es un modelo generativo: no produce texto libre ni mantiene conversaciones.

## Casos de uso

- Puntuación de recompensa en RLHF/GRPO: el modelo evalúa cada turno de una trayectoria de agente y devuelve logits crudos (`decider.logits(...)`) que se usan como señal de recompensa continua, con 92,50 % de precisión en el suite `swe_turn_prm` (360 ejemplos).
- Verificación de trayectorias de agentes de código: en un pipeline donde un agente edita ficheros y ejecuta tests, BS-D-1.1-Flash evalúa si el turno fue productivo (`noul`) y la calidad global de la trayectoria (`score` 0-4), con 88,13 % de precisión en `val_bsd_1_1`.
- Enrutamiento de decisiones en producción: con `choice` se clasifica una acción siguiente (`accept`, `retry`, `escalate`) a partir del estado del sistema, con 97,32 % de precisión en `ux_interact` (112 ejemplos).
- Crítica visual de interfaces: dado un screenshot y una descripción del estado, el modelo puntúa calidad de interacción y estética, con 84,38 % de precisión en el suite Argus vision (160 ejemplos).
- Evaluación de calidad de voz humana y transcripciones: con 87,27 % de precisión en `human_voice` (1.265 ejemplos), sirve para filtrar y puntuar muestras de audio transcrito en pipelines de datos.
- Análisis de sentimiento y clasificación de intención: 82,87 % en `x_sentiment_gold_72` y 68,52 % en `intentbench` (427 ejemplos), útil como clasificador rápido en producción con coste de decenas de milisegundos por petición.
- Juez de pares para preferencias: promediando evaluaciones `(A, B)` y `(B, A)` se obtiene consistencia del 95,89 %, adecuado para construir datasets de preferencias o validar respuestas de modelos generativos.

## Benchmarks y rendimiento

Benchmark emparejado global (`n = 2.017` etiquetas):

| Modelo | Accuracy | Macro F1 | Brier (menor mejor) | ECE (menor mejor) | Errores con p > 0,9 | Consistencia de intercambio |
|---|---:|---:|---:|---:|---:|---:|
| BS-D-1.2-Flash | 82,10 % | 0,8573 | 0,2576 | 0,0251 | 17 | 96,45 % |
| **BS-D-1.1-Flash** | 79,77 % | 0,8470 | 0,2962 | 0,0534 | 53 | 95,89 % |
| BS-D-1.0-Flash | 65,34 % | 0,6499 | 0,4948 | 0,1581 | 148 | 53,27 % |

Precisión por suite (`n = 2.017` etiquetas):

| Modelo | `sealed_external_bsd` (1.300) | `val_bsd_1_1` (455) | `x_sentiment_gold_72` (216) | `arete_heldout_swap` (46) |
|---|---:|---:|---:|---:|
| BS-D-1.2-Flash | 79,08 % | 90,99 % | 82,41 % | 78,26 % |
| **BS-D-1.1-Flash** | 76,08 % | 88,13 % | 82,87 % | 86,96 % |
| BS-D-1.0-Flash | 61,46 % | 69,67 % | 81,02 % | 58,70 % |

Sealed Wave 3 y Argus vision:

| Modelo | `swe_turn_prm` (360) | `human_voice` (1.265) | `intentbench` (427) | `threejs_craft` (150) | `ux_interact` (112) | Argus vision (160) |
|---|---:|---:|---:|---:|---:|---:|
| BS-D-1.2-Flash | 96,11 % | 90,28 % | 75,18 % | 100,00 % | 100,00 % | 83,75 % |
| **BS-D-1.1-Flash** | 92,50 % | 87,27 % | 68,52 % | 66,00 % | 97,32 % | 84,38 % |
| BS-D-1.0-Flash | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: 7,94 GB en BF16 (dato documentado en la model card).
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para inferencia en BF16; para scoring en lote con `FastOptions(compile="layer", cuda_graphs=True)` se recomienda una GPU con mayor memoria y soporte de CUDA graphs (A100, H100, RTX 4090).
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más (RTX 3060 Ti, RTX 3070, RTX 4060 Ti 8 GB, RTX 4070 y superiores). En 8 GB exactos habrá que vigilar el margen con `max_pixels=786_432` y `max_length=32_768`.
- Opciones de despliegue: código Python propio (`pplx_decider.Decider`) con PyTorch, torchvision, transformers, safetensors, pillow y huggingface-hub; opcionalmente `flash-linear-attention` para la ruta CUDA empaquetada. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: se indica "decenas de milisegundos" por pasada forward en GPU; no se publican cifras concretas de throughput ni de latencia por lote.
- Dispositivos alternativos: el código de ejemplo soporta MPS (Apple Silicon) y CPU como fallback, aunque sin cifras de rendimiento.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Accuracy global | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| **BS-D-1.1-Flash** | 4B | 32.768 tokens | 79,77 % (n=2.017) | Apache-2.0 | Hugging Face (balllvin) |
| BS-D-1.2-Flash | 4B (misma familia) | no disponible | 82,10 % (n=2.017) | Apache-2.0 | Hugging Face (balllvin) |
| BS-D-1.0-Flash | 4B (misma familia) | no disponible | 65,34 % (n=2.017) | Apache-2.0 | Hugging Face (balllvin) |
| Qwen3.5-4B (base) | 4B | no disponible | no disponible | Apache-2.0 | Hugging Face (Qwen) |

No se dispone de comparativas con modelos verificadores o reward models de otros autores en la información proporcionada. La model card recomienda usar BS-D-1.2-Flash para trabajos nuevos, ya que supera a 1.1 en la mayoría de suites salvo en `x_sentiment_gold_72` (82,87 % frente a 82,41 %) y en Argus vision (84,38 % frente a 83,75 %).

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la información disponible; al derivar de Qwen3.5-4B hereda los sesgos del modelo base, no evaluados en la model card.
- Riesgo de alucinación: el modelo no genera texto libre, por lo que el riesgo se traslada a falsos positivos y negativos en las decisiones. Se documentan 53 errores con probabilidad superior a 0,9 sobre 2.017 etiquetas (frente a 17 en 1.2 y 148 en 1.0), lo que indica sobreconfianza residual en algunos casos.
- Calibración: el ECE es 0,0534, superior al 0,0251 de BS-D-1.2-Flash. Si se usan los logits crudos para recompensas de RL, conviene aplicar las temperaturas de `calibration.json` o recalibrar.
- Consistencia de intercambio: 95,89 %, lo que implica aproximadamente un 4 % de casos en los que el orden (A, B) frente a (B, A) cambia el resultado en juicios por pares; promediar ambos órdenes es obligatorio para comparaciones fiables.
- Limitaciones de idioma: no se especifican los idiomas soportados; el modelo está orientado a inglés en los ejemplos y suites publicados.
- Contexto: el ejemplo usa `max_length=32_768` y `max_pixels=786_432`; superar esos límites puede degradar la calidad o provocar errores de memoria.
- Licencia: Apache-2.0 permite uso comercial, pero el código es custom (`custom-code` en los tags) y depende de `pplx_decider` incluido en el repositorio; conviene revisar su procedencia y compatibilidad antes de integrarlo en producción.
- Madurez: el modelo tiene 32 descargas y 0 likes en el momento de la consulta, y la model card recomienda explícitamente migrar a BS-D-1.2-Flash para nuevos desarrollos.
- Requiere `trust_remote_code` o ejecución de código propio del repositorio, lo que implica revisar el código antes de desplegarlo en entornos sensibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/balllvin/BS-D-1.1-Flash
- Modelo base BS-D-1.0-Flash: https://huggingface.co/balllvin/BS-D-1.0-Flash
- Versión recomendada BS-D-1.2-Flash: https://huggingface.co/balllvin/BS-D-1.2-Flash
- Modelo de referencia citado en la model card: `perplexity-ai/pplx-decider-flash-v1.3` (no se proporciona URL directa en la información disponible)
- Modelo base subyacente: `Qwen/Qwen3.5-4B` (no se proporciona URL directa en la información disponible)
