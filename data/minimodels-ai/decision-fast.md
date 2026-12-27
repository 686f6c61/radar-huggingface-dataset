# minimodels-ai/decision-fast

## Resumen

Minimodels Decision Fast (`minimodels-ai/decision-fast`) es un modelo de decisión tipada de 31B parámetros que evalúa un estado de entrada y una pregunta estructurada en una única pasada forward, con cero tokens generados como salida. Lo desarrolla minimodels-ai y deriva de un merge SLERP por capas entre `MachinePulseAI/karpo-decision-31B` y `utopia-lab/utopia-r2-v1`, cuantizado a 4 bits y equipado con una cabeza lineal de decisión en FP32 (`readout.safetensors`).

La propuesta técnica es un modelo de lectura directa (*decision-head readout*): en lugar de generar texto, proyecta los estados ocultos finales normalizados a través de una cabeza de clasificación tipada que devuelve respuestas de tipo `choice`, `noul` (sí/no/abstención) o `score`. El modelo se sirve con el motor de inferencia C++20/AOT-CUDA Minimodels Skyfall 1.1.37, con ventana de contexto de 81920 tokens y binarios precompilados para Blackwell (`sm_120a`), sin compilación en tiempo de ejecución ni dependencias Python en el camino de inferencia.

Su relevancia radica en el coste por decisión y la latencia: al no generar tokens, el modelo reporta una latencia mediana de 158,76 ms y un coste estimado de 0,05487 dólares por cada 1000 decisiones en una RTX PRO 6000 Blackwell, con resultados de 86,24 en JevBench Open-231. Está pensado para sistemas de enrutamiento, validación y evaluación automática donde se necesita una respuesta discreta, no una generación abierta.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de 60 capas, merge SLERP por capas (`alpha` 0,70 -> 0,35); etiqueta `gemma4` en el repo |
| Parametros totales | 31B (según model card) |
| Parametros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | 81920 tokens (`MAX_LEN = 81920`) |
| Tipos de cuantizacion | 4-bit (`group_size=64`); cabeza de decisión `readout.safetensors` en FP32 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (repo de 18,7 GB) |
| Pipeline | `text-classification` (image-text-to-text en etiquetas) |
| Modelos base | `MachinePulseAI/karpo-decision-31B` (b8e6fd74), `utopia-lab/utopia-r2-v1` (ee021e64) |
| Motor de inferencia | Minimodels Skyfall 1.1.37 (C++20 / AOT-CUDA, binario único) |
| Salida | 0 tokens generados (lectura mediante `--decision-head-readout`) |

## Arquitectura y entrenamiento

El backbone está formado por 60 capas resultantes de un merge SLERP capa a capa entre `kapro-decision-31B` y `utopia-r2-v1`, con el coeficiente `alpha` variando de forma lineal de 0,70 a 0,35. Sobre ese backbone cuantizado a 4 bits con `group_size=64` se añade una cabeza lineal de decisión en FP32 que se aplica a los estados ocultos finales normalizados. El formato de prompt es `karpo-blocks-v1`.

El modelo no genera tokens: en una única pasada forward evalúa el estado y la pregunta estructurada y proyecta el vector resultante en una salida tipada. La calibración (`configs/calibration.json`) aplica temperaturas por tipo de pregunta: 0,90 para `choice`, 0,90 para `noul` y 1,125 para `score`, seleccionadas sobre JevBench-231 público (`I_open = 86,17`). El motor Skyfall añade un `--noul-gate` opcional con umbral 0,801 (desactivado por defecto, activado en `entrypoint.sh` para la evaluación Yes/No de JevBench O1S, donde el intervalo `(0,20, 0,80)` se puntúa como abstención).

El binario `prebuilt/linux-x86_64-cuda128/bin/skyfall` incrusta CUBINs precompilados para `sm_120a` Blackwell (4864 kernels de 74 familias) y 142 grafos PTX de MLX, de modo que no hay compilación JIT en el arranque en frío y la ejecución funciona íntegramente offline bajo `docker run --network none`. La model card no detalla el volumen ni la composición del dataset de entrenamiento, ni si se empleó RLHF, DPO u otras técnicas de alineamiento.

## Capacidades

- Evaluación de decisión tipada en una pasada: respuestas `choice`, `noul` (sí/no con banda de abstención) y `score` sin generar tokens.
- Clasificación de texto y enrutamiento por pregunta estructurada (estado + pregunta con instrucciones y criterios).
- API multi-pregunta mediante `POST /v1/systemone`, con hasta 3 preguntas por petición en el ejemplo documentado.
- Gate de abstención configurable (`--noul-gate` / `--no-noul-gate`) para escenarios con banda de "no sé".
- Calibración por tipo de pregunta con temperaturas ajustadas para obtener probabilidades calibradas.
- Servicio offline completo: sin compilación JIT, sin dependencias Python en el proxy y con CUBINs para Blackwell.
- Compatibilidad con endpoints (`endpoints_compatible` en los tags).
- No se documentan capacidades de generación de texto libre, conversación multi-turno, visión, audio ni tool calling.

## Casos de uso

- Validación de acuerdos de nivel de servicio (SLA): el ejemplo de la model card evalúa si un clúster cumple su límite trimestral de minutos sin programar comparando el estado con el criterio, devolviendo una decisión `noul` sin generar explicación; útil en pipelines de monitorización donde la respuesta debe ser discreta y determinista.
- Enrutamiento de solicitudes en un sistema de clasificación: dado un texto y una pregunta `choice` con opciones, el modelo selecciona la etiqueta en una pasada, reduciendo coste frente a un LLM generativo en tareas de enrutamiento de alto volumen.
- Control de calidad automático de contenido: el modelo puntúa cumplimiento o calidad de un texto frente a criterios (`score`), apto para cribado previo antes de revisión humana.
- Gate de abstención en asistente técnico: con `--noul-gate` activo, las preguntas con probabilidad en la banda `(0,20, 0,80)` se marcan como abstención, lo que permite derivar casos inciertos a un modelo mayor o a revisión humana.
- Inferencia offline y air-gapped: el contenedor autocontenido con `--network none` y ejecución sin compilación permite desplegar la decisión en entornos sin salida a internet, como auditoría regulatoria o laboratorios cerrados.
- Evaluación masiva por lotes: con 0 tokens generados y un coste estimado de 0,05487 dólares por 1000 decisiones en RTX PRO 6000, es viable puntuar corpus completos de preguntas tipadas en procesos batch.
- Enrutamiento multi-pregunta en un solo servicio: `POST /v1/systemone` con varias preguntas en la misma petición resuelve tres cuestiones en 288,7 ms con 348 tokens de entrada y 0 de salida, adecuado para checklists de control.

## Benchmarks y rendimiento

Resultados de JevBench y verificación en RTX PRO 6000 Blackwell (Skyfall 1.1.37, binario único):

| Metrica | Valor |
|---|---|
| JevBench Open-231 (`I_open`) | 86,24 |
| JevBench Sealed-600 (`I_sealed`) | 70,30 |
| `Cal_total` | 88,18 |
| `Capability` | 83,22 |
| Arranque en frío hasta `/health` `ready=true` | 23,77 s (16,4 s de warmup) |
| VRAM usada (`nvidia-smi`) | 31 043 MiB (RTX PRO 6000, 96 GiB) |
| Latencia `p50` / `mean` / `p95` / `max` (`n=654`) | 158,76 / 281,40 / 983,58 / 3247,45 ms |
| `p50` ajustado (`2x + 0,15 s`) | 0,4675 s (límite 1,2330 s) |
| Tokens medios entrada / salida | 917,3 / 0,0 |
| Coste estimado por 1000 decisiones | 0,05487 dólares (límite 0,06460) |
| Errores HTTP / timeouts >=10 s | 0 / 0 |
| Multi-pregunta `POST /v1/systemone` (3Q) | 200 OK (288,7 ms, 348 entrada / 0 salida) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 31 043 MiB medidos en RTX PRO 6000 Blackwell con pesos 4-bit y cabeza FP32.
- GPU recomendadas: RTX PRO 6000 Blackwell (96 GiB) como plataforma de referencia; los CUBINs incluidos son para `sm_120a` (Blackwell), por lo que en otras arquitecturas no hay kernels AOT documentados.
- No cabe en GPU de consumo con 24 GiB (RTX 4090) dado el uso medido de más de 30 GiB, sin datos de cuantización inferior.
- Opciones de despliegue: Minimodels Skyfall 1.1.37 en binario único (contenedor Docker offline o `./entrypoint.sh` directo). No se documentan otras opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: `p50` de 158,76 ms y media de 281,40 ms con 917,3 tokens de entrada; arranque en frío de 23,77 s.
- Requisitos adicionales: CUDA 12.8 (`nvidia/cuda:12.8.1-cudnn-runtime-ubuntu24.04`), modo offline posible con `HF_HUB_OFFLINE=1` y verificación `SHA256SUMS`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| minimodels-ai/decision-fast | 31B | 81920 | Decisión tipada, 0 tokens | Apache-2.0 | HF (0 descargas, 0 likes) |
| MachinePulseAI/karpo-decision-31B | No disponible | No disponible | Decisión | No disponible | HF (base) |
| utopia-lab/utopia-r2-v1 | No disponible | No disponible | No disponible | No disponible | HF (base) |

No se dispone de benchmarks comparativos frente a los modelos base ni frente a modelos de clasificación de propósito general; la información proporcionada no incluye resultados de esos modelos.

## Limitaciones y advertencias

- Sesgos: no hay información sobre sesgos de entrenamiento ni idiomas soportados; los "idiomas: no disponibles" en la model card impiden garantizar comportamiento multilingüe.
- Alcance de la tarea: el modelo no genera texto ni explica sus decisiones; solo devuelve salidas tipadas, por lo que no sustituye a un LLM en tareas abiertas.
- Riesgo de alucinación: inherente a la clasificación funcional (falsos positivos/negativos); la banda de abstención `(0,20, 0,80)` con `--noul-gate` mitiga parte del riesgo, pero el gate está desactivado por defecto.
- Contexto: aunque la ventana es de 81920 tokens, en la verificación el prompt medio (917,3 tokens) es tres órdenes de magnitud menor; no se documenta rendimiento con entradas cercanas al límite.
- Licencia: Apache-2.0 en este repo, pero los modelos base deben verificar sus propias licencias.
- Hardware: los kernels AOT son exclusivamente `sm_120a` (Blackwell); no hay garantía de funcionamiento en GPU no Blackwell, y no cabe en GPU de consumo de 24 GiB.
- Madurez: 0 descargas y 0 likes, actualizado el 2026-12-27, sin resultados de benchmarks estándar; el binario minimodels Skyfall es parte del repositorio y exige revisión propia de confianza y seguridad.
- Configuración de referencia limitada a la verificación publicada: no hay datos de escalado a múltiples usuarios concurrentes.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/minimodels-ai/decision-fast
- Modelo base 1: https://huggingface.co/MachinePulseAI/karpo-decision-31B
- Modelo base 2: https://huggingface.co/utopia-lab/utopia-r2-v1
- No se han encontrado papers, blogs, repositorios de código ni demos adicionales en la información disponible.
