# 21Spidey12/offbranch-router

## Resumen

OffBranch Router es un paquete de dos modelos de clasificación de texto en ONNX diseñados para enrutar conversaciones dentro de árboles de ramas. Dado un árbol de ramas, el turno anterior y un mensaje nuevo del usuario, cada modelo predice una de 12 acciones de enrutamiento (`continue`, `fork_sibling`, `fork_child`, `correct`, `switch`, `compare`, `merge`, `park`, `rule_out`, `unfork`, `scratch`, `recap`) y, cuando procede, los índices de las ramas objetivo. Ninguno de los dos modelos genera texto: ambos se ejecutan localmente en CPU mediante ONNX Runtime.

El paquete lo publica el usuario 21Spidey12 y deriva de dos modelos base distintos: SmolLM2-135M (decoder causal) y Ettin Encoder 32M (encoder). Ambos se destilaron a partir de un conjunto de cuatro profesores ajustados (dos Ettin 32M, un GLiClass-edge y un SmolLM2-135M) sobre 21.912 ejemplos sintéticos multi-turno. El modelo es relevante para despliegues en dispositivo porque resuelve una tarea de control de flujo conversacional con huella de memoria reducida (148 MB y 74 MB respectivamente) y latencias de decenas de milisegundos en CPU.

La parte más llamativa es su orientación a producto: incluye calibración con umbral de confianza para la acción `switch` y métricas de falsos forks, dos aspectos críticos para que un enrutador no rompa la experiencia del usuario en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `smollm-router`: decoder causal con cabeza recortada a 25 tokens y prefijo de árbol con KV cache; `ettin-router`: encoder con cabezas de clasificación y de objetivo |
| Parametros totales | no disponible (heredados de SmolLM2-135M y Ettin Encoder 32M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | `smollm-router`: 8-bit lineal con block size 32; `ettin-router`: embeddings INT8 y encoder FP32 |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache-2.0 a nivel de repositorio; `ettin-router/` se distribuye bajo MIT |
| Formato de pesos | ONNX (`.onnx`), con `tokenizer.json` y ficheros auxiliares JSON |

## Arquitectura y entrenamiento

El paquete contiene dos variantes con filosofías distintas. `smollm-router` parte de SmolLM2-135M, un decoder causal, y le recorta la cabeza de predicción a 25 tokens; el prefijo del árbol se cachea con KV cache, de modo que el cálculo de cada nueva decisión reutiliza el estado de los turnos anteriores. `ettin-router` parte de Ettin Encoder 32M, un encoder pequeño, y le añade dos cabezas: una de clasificación sobre las 12 acciones y otra de selección de ramas objetivo. Ambos se exportan a ONNX y se ejecutan con ONNX Runtime en CPU.

El entrenamiento es por destilación a partir de un ensemble de cuatro profesores ajustados (dos Ettin 32M, un GLiClass-edge y un SmolLM2-135M). El corpus son 19.197 ejemplos sintéticos multi-turno (`train-v2`) más 2.715 filas de un corpus anterior (`train-v1`), de las que 669 se adaptaron de conjuntos de datos públicos. La model card deja constancia de un incidente de higiene de datos durante la construcción de `train-v2`: el filtro de deduplicación leyó filas de heldout en memoria y descartó 51 filas candidatas; se corrigió el filtro, se restauraron las filas y se reentrenaron ambos modelos.

## Capacidades

- Clasificación de una acción de enrutamiento entre 12 posibles: `continue`, `fork_sibling`, `fork_child`, `correct`, `switch`, `compare`, `merge`, `park`, `rule_out`, `unfork`, `scratch`, `recap`.
- Predicción de índices de rama objetivo cuando la acción lo requiere (fork, switch, merge y similares).
- Procesamiento de árboles de ramas conversacionales con prefijo cacheado (KV cache en `smollm-router`).
- Control de flujo multi-turno: integra el turno anterior y el nuevo mensaje del usuario como contexto de decisión.
- Calibración con umbral de confianza de 0,50 sobre la acción `switch`, con repliegue a `continue`.
- Ejecución completamente local en CPU vía ONNX Runtime, sin dependencia de red.
- Solo inglés.
- No genera texto en ningún caso; es exclusivamente un clasificador de enrutamiento.

## Casos de uso

- Asistentes conversacionales con historial ramificado: el modelo decide en cada turno si la conversación continúa en la rama actual, si el usuario abre una rama hermana o hija, o si debe fusionarse o parkearse. El contexto de árbol cacheado y la ventana típica de 40–50 palabras en la práctica cubren la mayoría de turnos.
- Gestión de subprocesos en agentes con árbol de planes: en un agente que explora hipótesis en paralelo, el enrutador puede asignar cada nuevo mensaje a la rama activa o abrir una nueva con `fork_child`, reduciendo la lógica ad-hoc de control de flujo.
- Aplicaciones on-device y de borde: al ejecutarse en CPU con 74–148 MB de pesos y latencias de 59–103 ms p50, cabe en portátiles, móviles y entornos contenerizados con poca memoria.
- Herramientas de cuaderno o chat cognitivo: cuando el usuario escribe "olvida eso" o "vuelve a la línea anterior", el modelo emite `unfork`, `correct` o `park` según la semántica del turno.
- Corrección y reescritura de respuestas en sistemas tipo árbol de decisiones: la acción `correct` permite enrutar a un nodo previo en lugar de reiniciar la conversación, y `recap` recopila ramas activas.
- Enrutamiento de consultas técnicas frente a cotidianas: la etiqueta nativa de "subconjunto técnico" en la evaluación (91,7% de aciertos en `smollm-router`) sugiere utilidad para separar conversaciones técnicas de charla general antes de despachar a distintos modelos de razonamiento.
- Sistemas de QA con exploración y descarte: las acciones `rule_out` y `scratch` permiten cerrar ramas inválidas o abrir efímeras sin contaminar el historial.

## Benchmarks y rendimiento

| Metrica | `smollm-router` | `ettin-router` |
| --- | ---: | ---: |
| Fresh set — acierto de acción (192) | 88,0% | 85,9% |
| Fresh set — subconjunto cotidiano (144) | 86,8% | 84,7% |
| Fresh set — subconjunto técnico (48) | 91,7% | 89,6% |
| Fresh set — ramas objetivo exactas (55) | 83,6% | 81,8% |
| Fresh set — falsos forks | 0 / 27 | 0 / 22 |
| Fresh set — recall de fork | 84% | 69% |
| Development score (media de 3 conjuntos) | 95,6 | 93,5 |
| Development — falsos forks | 0 / 73 | 0 / 64 |
| Tune split — acción / objetivo | 97,6% / 93,5% | 92,1% / 91,3% |
| RAM pico del proceso | ~420 MB | ~210 MB |
| Latencia p50 / p90 (Node 24, i9-13900H, prefijo caliente) | 71 / 103 ms | 59 / 137 ms |
| Latencia p50 / p90 (prefijo frío) | 389 / 781 ms | 59 / 137 ms |

Con el umbral de confianza de 0,50 sobre `switch` aplicado, el acierto de acción en el fresh set pasa a 170/192 para `smollm-router` y 166/192 para `ettin-router`; el acierto de objetivo de `smollm-router` es 45/55; las puntuaciones de development son 95,4 y 93,1, y las de tune no cambian.

La model card señala que la diferencia entre ambos modelos en el fresh set de 192 mensajes no es estadísticamente significativa (McNemar *p* = 0,54), y advierte de que los splits de desarrollo sobreestiman la generalización: en el fresh set la precisión de acción cae 3–6 puntos para SmolLM2 y 8–15 para los encoders.

## Requisitos de hardware

- VRAM estimada: no aplica; ambos modelos se ejecutan en CPU vía ONNX Runtime.
- Memoria de proceso pico: ~420 MB para `smollm-router` y ~210 MB para `ettin-router` (incluye el runtime y el modelo cargado).
- GPU: no requiere GPU. No se documentan requisitos de tarjeta gráfica.
- Cabe en cualquier equipo: portátiles, Raspberry Pi de gama media y contenedores pequeños son candidatos razonables; la model card cita un Intel i9-13900H como plataforma de referencia.
- Despliegue: ONNX Runtime, invocado a través de la interfaz CLI de OffBranch (`npx offbranch --router smollm --router-dir ...`). No son pipelines `transformers` autónomos; requieren el formateo de prompt y la política de logits de `src/host/router` del proyecto OffBranch.
- Latencia: p50 71 ms y p90 103 ms con prefijo caliente para `smollm-router`; p50 59 ms y p90 137 ms para `ettin-router`. Con prefijo frío, `smollm-router` sube a p50 389 ms y p90 781 ms; `ettin-router` no cambia (es un encoder sin caché).
- Throughput: no disponible.
- Nota de plataforma: la model card indica que no se ha evaluado todavía en macOS.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento en esta tarea | Licencia | Disponibilidad |
| --- | --- | --- | --- | --- | --- | --- |
| `21Spidey12/offbranch-router` (smollm-router) | ONNX decoder recortado (SmolLM2-135M) | no disponible (base 135M) | no disponible | 88,0% acción en fresh set | Apache-2.0 | HF + ONNX Runtime + repo OffBranch |
| `21Spidey12/offbranch-router` (ettin-router) | ONNX encoder (Ettin 32M) | no disponible (base 32M) | no disponible | 85,9% acción en fresh set | MIT | HF + ONNX Runtime + repo OffBranch |
| SmolLM2-135M | Causal decoder generalista | 135M | 8.192 tokens (según model card pública) | no aplica a enrutamiento de árboles | Apache-2.0 | Hugging Face / transformers |
| Ettin Encoder 32M | Encoder de clasificación | 32M | 512 tokens (según model card pública) | no aplica a enrutamiento de árboles | MIT | Hugging Face / transformers |
| Clasificadores de enrutamiento genéricos (p. ej. modelos BERT pequeños) | Encoder de clasificación | ~30–110M | 512 tokens típicos | no hay datos comparables en la información proporcionada | variables | varios |

No se han publicado comparativas con otros enrutadores de árboles conversacionales; los dos modelos del propio paquete son la única referencia de la misma tarea.

## Limitaciones y advertencias

- Solo inglés; no se documenta soporte multilingüe.
- Riesgo de alucinación: no aplica en sentido estricto (no genera texto), pero sí hay errores de clasificación. En concreto, persisten falsos `switch` de alta confianza en turnos de seguimiento: 4 en el fresh set para `smollm-router` y 5 para `ettin-router`.
- Los árboles de entrenamiento tienen como máximo 8 ramas; la selección de objetivo se degrada ligeramente en árboles más grandes para `smollm-router`.
- La latencia p90 de `smollm-router` supera los 180 ms en mensajes de más de ~40 palabras.
- Sin evaluar en macOS.
- La evaluación de la separación es con conjuntos de desarrollo y un fresh set sintético de 192 mensajes; la evaluación ciega en heldout está pendiente.
- Los splits de desarrollo sobreestiman la generalización: la precisión de acción en el fresh set cae entre 3 y 15 puntos según el modelo.
- Incidente documentado de higiene de datos durante `train-v2`: 51 filas de heldout leídas por error en el filtro de deduplicación (corregido y reentrenado; se anota que `train-v1`, ~10% de los datos, usó un filtro equivalente).
- Los ONNX exportados no son pipelines `transformers` autónomos: necesitan el formateo de prompt y la política de logits del proyecto OffBranch; un uso fuera del proyecto requiere reimplementar esa lógica.
- Licencia dual por directorio: el repositorio declara Apache-2.0, pero `ettin-router/` se distribuye bajo MIT; conviene revisar `LICENSE` y `NOTICE` antes de redistribuir.
- El umbral de confianza de 0,50 sobre `switch` reduce la exactitud bruta de acción (170/192 frente a 192/192 de "aciertos sin umbral"), una decisión de producto que hay que asumir explícitamente si se usa la calibración.
- No se han publicado detalles de composición de sesgos del dataset más allá de la mención de 669 filas adaptadas de conjuntos públicos en `NOTICE`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/21Spidey12/offbranch-router
- SmolLM2-135M (base): https://huggingface.co/HuggingFaceTB/SmolLM2-135M
- Ettin Encoder 32M (base): https://huggingface.co/jhu-clsp/ettin-encoder-32m
- Repositorio OffBranch: https://github.com/Spidey13/OffBranch
- Código del formateo de prompt y política de logits: https://github.com/Spidey13/OffBranch/tree/main/src/host/router
- Documentación de benchmarks del enrutador local: https://github.com/Spidey13/OffBranch/blob/main/docs/benchmarks/local-router-exploration.md
