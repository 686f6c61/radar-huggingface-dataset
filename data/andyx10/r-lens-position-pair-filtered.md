# andyx10/r-lens-position-pair-filtered

## Resumen

R-Lens, Position-Pair Filtered es un conjunto de matrices de interpretabilidad (lentes) publicadas por el usuario andyx10 para dos modelos de la familia Qwen: Qwen3.5-9B y Qwen3.6-27B. Cada fichero contiene una matriz por capa que proyecta una activación de una capa intermedia del modelo base hacia el espacio de salida de la última capa, de modo que tras aplicar la normalización final y el unembedding del modelo se obtienen palabras interpretables. El objetivo es auditar el "workspace" interno de los modelos (qué conceptos son legibles en cada capa) sin entrenar cabezales adicionales.

La innovación respecto a lentes previas (J-Lens, J++ Lens, R-Lens publicado) es el filtrado por pares de posiciones: la matriz se promedia únicamente sobre el efecto de una posición sobre posiciones posteriores y se excluye la puntuación como fuente. No hay agrupaciones de posiciones ni pesos aprendidos. Según las mediciones del autor con el harness OpenAudit workspace-lens, esta variante mejora el swap top-1 en Qwen3.5-9B (0,556 frente a 0,476 del R-Lens publicado) y en Qwen3.6-27B (0,544 frente a 0,456 del J-Lens), aunque no supera al J++ Lens en readout recall@10 ni en swaps sobre Qwen3.6-27B.

Es relevante ahora porque aporta artefactos pequeños (0,6 GB en total) y directamente cargables con PyTorch para estudiar mecanismos internos de modelos Qwen recientes, con una comparación explícita y honesta frente a lentes publicadas. El repositorio no contiene pesos del modelo base: solo las matrices de la lente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Matrices lineales de proyección por capa (lente de interpretabilidad) sobre un transformer Qwen de base |
| Parametros totales | No disponible (el repo ocupa 0,6 GB; el tamaño exacto de las matrices no se detalla) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (depende del modelo base Qwen3.5-9B / Qwen3.6-27B) |
| Tipos de cuantizacion | No disponible (matrices en punto flotante; el ejemplo usa `.float()`) |
| Idiomas soportados | No disponible (los textos de ajuste son WikiText-103, en inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | `.pt` (PyTorch, cargable con `torch.load(..., weights_only=True)`) |

Ficheros incluidos y capas cubiertas:

| Fichero | Modelo base | Capas | Ajuste |
|---|---|---|---|
| `Qwen3.5-9B_r-lens_position-pair-filtered.pt` | Qwen/Qwen3.5-9B | 4, 8, 12, 16, 20, 24, 28 | 96 textos de WikiText-103 |
| `Qwen3.6-27B_r-lens_position-pair-filtered.pt` | Qwen/Qwen3.6-27B | 8, 16, 24, 32, 40, 48, 56 | 64 textos de WikiText-103 |

## Arquitectura y entrenamiento

Cada fichero contiene un diccionario con la clave `J`, que agrupa una matriz `[d_model, d_model]` por capa fuente, más las claves `source_layers`, `d_model` y `n_prompts`. La matriz `J` de una capa asigna una activación (salida de un bloque en una posición) al espacio de salida de la última capa; después se aplica la normalización final y el unembedding del modelo base para leer palabras. El código de ejemplo usa la capa 16 del modelo de 9B: `J = lens["J"][16].float(); final = J @ activation`.

El ajuste se realiza sobre textos de WikiText-103 (96 textos para el modelo de 9B y 64 para el de 27B). La variante "position-pair filtered" promedia solo el efecto de cada posición sobre posiciones posteriores y excluye la puntuación como posición fuente; no hay grupos de posiciones ni pesos aprendidos. El cálculo matricial es lineal y usa el paso hacia atrás descrito por Blank, Bhatia y Nanda (2026) en el R-Lens; el filtrado por pares de posiciones procede de Yan et al. (2026) y de Xu et al. (2026) para la exclusión de pares de misma posición. El código de ajuste y una prueba previa de lente sobre tokens semánticos siguen el J++ Lens de Ayonrinde y Lindsey (2026). La elección del paso que elimina la puntuación se validó con ítems de readout en retención sobre dos modelos pequeños (Qwen3-1.7B y gemma-2-2b).

## Capacidades

- Proyección de activaciones intermedias a vocabulario para leer qué tokens son legibles en una capa y posición dadas.
- Evaluación de la fidelidad de la lente mediante swap top-1 y readout recall@10 en el harness OpenAudit workspace-lens.
- Aplicable a dos modelos base distintos (Qwen3.5-9B y Qwen3.6-27B) con matrices específicas para cada uno.
- Exclusión de la puntuación como fuente y de pares de misma posición para reducir artefactos en la lectura.
- Uso directo con PyTorch, sin dependencias de entrenamiento ni pesos adicionales.
- No es un modelo generativo: no produce texto, no hace tool calling ni razonamiento. Es un artefacto de análisis.

## Casos de uso

- Auditoría de mecanismos internos en investigación: cargar `J` de una capa concreta, aplicar `J @ activacion`, la norm final y el unembedding para inspeccionar qué conceptos son legibles en capas medias de Qwen3.5-9B o Qwen3.6-27B.
- Comparación de lentes en un pipeline de evaluación: usar el harness OpenAudit para contrastar esta variante con J-Lens, J++ Lens y R-Lens publicado bajo las mismas métricas (swap top-1 y readout recall@10).
- Análisis de flujo de información entre posiciones: al filtrar por pares de posiciones, permite estudiar cómo influye una posición en posiciones posteriores sin contaminación de la puntuación.
- Detección de conceptos en activaciones para experimentos de steering o monitorización: las matrices sirven como sonda lineal para identificar direcciones asociadas a tokens concretos antes de aplicar intervenciones.
- Reproducibilidad de resultados publicados: el repositorio documenta capas, número de textos y métricas, lo que permite replicar las cifras del autor sobre WikiText-103.
- Docencia y formación en interpretabilidad: el formato simple (`torch.load` + producto matricial) y el tamaño reducido (0,6 GB) facilitan demostraciones prácticas con dos modelos de base de escala media.

## Benchmarks y rendimiento

Resultados del harness OpenAudit workspace-lens reportados por el autor:

| Modelo | Lente | Swap top-1 | Readout recall@10 |
|---|---|---|---|
| Qwen3.5-9B | R-Lens, position-pair filtered | 0,556 (35/63) | 0,462 |
| Qwen3.5-9B | R-Lens, publicado | 0,476 (30/63) | 0,379 |
| Qwen3.5-9B | J++ Lens, publicado | 0,460 (29/63) | 0,525 |
| Qwen3.6-27B | R-Lens, position-pair filtered | 0,544 (37/68) | 0,487 |
| Qwen3.6-27B | J-Lens, publicado | 0,456 (31/68) | 0,337 |
| Qwen3.6-27B | J++ Lens, publicado | 0,588 (40/68) | 0,587 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, porque el artefacto no es un modelo de lenguaje sino una lente de interpretabilidad.

## Requisitos de hardware

- VRAM estimada para cargar las matrices: los ficheros suman 0,6 GB en disco; en memoria, una matriz `d_model x d_model` en `float32` para los modelos Qwen de 9B y 27B ocupa unos pocos cientos de MB como máximo. No disponible el detalle exacto de `d_model`.
- VRAM para inferencia real: depende del modelo base que se inspeccione (Qwen3.5-9B o Qwen3.6-27B); ejecutar el modelo base requiere GPU con capacidad suficiente para su tamaño y cuantización.
- GPU recomendadas: no disponible en la información proporcionada; para el modelo base de 27B se necesitaría una GPU de gama alta de datacenter o varias consumer de gran VRAM.
- Cabe en GPU consumer: las matrices de la lente sí caben en cualquier GPU consumer; el modelo base de 9B cabe en GPUs consumer de VRAM alta y el de 27B normalmente no en una sola consumer.
- Opciones de despliegue: la lente se usa desde PyTorch (`torch.load`); el modelo base se despliega con su stack habitual (no detallado aquí).
- Latencia y throughput: no disponibles; el coste de aplicar `J @ activation` es un producto matricial de tamaño `d_model`, despreciable frente al forward del modelo base.

## Comparativa con modelos similares

| Lente | Modelos base | Swap top-1 (9B / 27B) | Readout recall@10 (9B / 27B) | Formato y licencia |
|---|---|---|---|---|
| R-Lens, position-pair filtered | Qwen3.5-9B, Qwen3.6-27B | 0,556 / 0,544 | 0,462 / 0,487 | `.pt`, Apache-2.0 |
| R-Lens, publicado | Qwen3.5-9B (según la tabla) | 0,476 / no disponible | 0,379 / no disponible | no disponible |
| J-Lens, publicado | Qwen3.6-27B (según la tabla) | no disponible / 0,456 | no disponible / 0,337 | no disponible |
| J++ Lens, publicado | Qwen3.5-9B, Qwen3.6-27B | 0,460 / 0,588 | 0,525 / 0,587 | Repositorio `jpp_lens`, licencia no disponible |

## Limitaciones y advertencias

- No sustituye al J++ Lens: según el autor, el J++ Lens tiene mejor readout en ambos modelos y mejor swap en Qwen3.6-27B.
- Las evaluaciones de swap se basan en conjuntos pequeños (63 y 68 ítems), por lo que diferencias de pocos ítems no son evidencia concluyente.
- Es un artefacto de interpretabilidad, no un modelo: no genera texto ni resuelve tareas; requiere el modelo base correspondiente para funcionar.
- El ajuste usa WikiText-103 en inglés; el comportamiento en otros idiomas o dominios no está documentado.
- La exclusión de la puntuación y de pares de misma posición puede sesgar la lectura de fenómenos que dependen precisamente de esos pares.
- Adecuación a producción limitada: no hay pipeline declarado (`pipeline: no disponible`) ni garantías de versionado del modelo base.
- El repositorio no declara idiomas soportados; la ficha no puede asumir cobertura multilingüe.

## Enlaces

- Hugging Face: https://huggingface.co/andyx10/r-lens-position-pair-filtered
- Paper de referencia (Yan et al., 2026): https://arxiv.org/abs/2608.25347
- R-Lens (Blank, Bhatia y Nanda, 2026): https://www.alignmentforum.org/posts/nv8oedrnLXKRzNEL9/r-lens-making-j-lens-more-faithful-on-early-layers
- J++ Lens (Ayonrinde y Lindsey, 2026): https://github.com/safety-research/jpp_lens
- Repositorio de steering de Xu et al. (2026): https://github.com/axmi-28/AlgoverseSU26-Jlens-Steering
