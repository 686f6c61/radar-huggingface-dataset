# gaspardthrl/coilstellaration-paris-neural-forward

## Resumen

PARIS-Neural-Forward (`coilstellaration-paris-neural-forward`) es un modelo neuronal de inferencia forward para diseño de stellarators, desarrollado por el usuario de Hugging Face gaspardthrl como parte de la familia PARIS (*Propose And Refine for Inverse Stellarator design*) sobre el benchmark CoilStellaration, en las categorías `fixed_shape` y `variable_shape`. Resuelve el problema de evaluar y refinar rápidamente configuraciones de bobinas y superficies de plasma en un stellarator sin recurrir a cálculos de equilibrio costosos, proporcionando una salida en un único archivo ONNX.

El modelo combina un inicializador Fourier Transformer toroidal (`G_reflow`, 15,86 M de parámetros) con un refinador neuronal FP16 (`StepBlock`, 9,93 M de parámetros) y un subsolver de corrientes matricial-libre (`CurrentSubsolver`), todo empaquetado en un ONNX Opset-20 autocontenido de 42,47 MiB con inferencia en CPU. Su relevancia actual radica en que evita Jacobianos espaciales de Biot–Savart y resoluciones lineales o de autovalores, usando únicamente campos Biot–Savart forward por bobina, sensibilidades analíticas de corriente (`dr/dI`) y gradientes de repulsión por punto más cercano filtrados por modo.

En el conjunto `dev_val` con equilibrio almacenado DESC (`n = 300`, 8 vCPU con ONNX Runtime), alcanza un 72,3 % de éxito estricto a `1e-3` con una media DESC de 0,9288 y un tiempo de inferencia ONNX de 651 ms por muestra (1,96 h para 10,8k muestras).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Fourier toroidal (`G_reflow`) + refinador neuronal (`StepBlock`) + `CurrentSubsolver` matricial-libre; todo en ONNX Opset-20 |
| Parametros totales | 15,86 M (`G_reflow`) + 9,93 M (`StepBlock`) = 25,79 M aproximados |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 selectivo de 4 pasos en `G_reflow`; FP16 en el refinador `StepBlock` |
| Idiomas soportados | no disponible (modelo fisico, no textual) |
| Licencia | MIT |
| Formato de pesos | ONNX (Opset-20, archivo unico; tamano de repo 42,47 MiB) |

## Arquitectura y entrenamiento

La arquitectura es un pipeline híbrido de física y aprendizaje automático. El inicializador `G_reflow` (15,86 M de parámetros) es un Fourier Transformer de cadena toroidal inicializado a partir de una superficie de devanado conformal analítica (`X_wind`), acompañado de una guarda de enlazado gaussiano de 3 ranuras en grafo. Sobre él actúa un refinador neuronal FP16 `StepBlock` (9,93 M de parámetros, con una mezcla de pesos `0,70/0,30`) y un `CurrentSubsolver` matricial-libre con `H_fine = 24` y una Tier-2 adaptativa con dirección restringida (`H_p2 = 20`, `tb_margin = 0,895`).

El grafo ONNX incorpora física en línea: campo normal de Biot–Savart sobre una malla de medio período `(40, 48)` y comprobaciones de holgura y curvatura con `P = 256` (incluyendo holgura de plasma con stride-2 en `slot0`), además de parada temprana dependiente del objetivo. El modelo utiliza 0 Jacobianos espaciales de Biot–Savart ($\partial B/\partial X$) y 0 resoluciones lineales o de autovalores; emplea campos Biot–Savart forward por bobina (en bucle), sensibilidades analíticas de corriente (`dr/dI`) en `CurrentSubsolver` y gradientes de repulsión por punto más cercano filtrados por modo (`u ⊗ B0(p*)`).

El entrenamiento se realizó sobre 6.578 fronteras del split `train`, con 0 solapamiento con fronteras de evaluación oficial, 0 solapamiento con familias de evaluación `tight` y 29 familias de evaluación `loose`/`medium` compartidas. `dev_val` también se usó para ajuste. Los modos de frontera más allá de `(5, 9)` se truncan.

## Capacidades

- Inferencia forward de configuraciones de stellarator sobre las categorías `fixed_shape` y `variable_shape` de CoilStellaration.
- Inicialización rectificada de superficies de devanado a partir de geometría conformal analítica.
- Refinamiento neuronal de la configuración con física de Biot–Savart evaluada en grafo.
- Comprobaciones de holgura y curvatura con parada temprana dependiente del objetivo.
- Guarda de enlazado gaussiano de 3 ranuras dentro del grafo ONNX.
- Subsolver de corrientes matricial-libre con sensibilidades analíticas (`dr/dI`) y gradientes de repulsión por punto más cercano.
- Inferencia en CPU con un único archivo ONNX Opset-20 (sin GPU ni dependencias de framework pesado).
- Modos de frontera truncados por encima de `(5, 9)`.

## Casos de uso

- Búsqueda de configuraciones de stellarator en CPU: el modelo permite evaluar configuraciones candidatas en 651 ms por muestra con 8 vCPU, lo que facilita cribar miles de fronteras antes de lanzar equilibrios DESC completos.
- Prototipado de pipelines de diseño inverso: al exponer inferencia forward en ONNX, se puede integrar como componente en un bucle *propose-and-refine* junto a optimizadores externos sin dependencias de autodiferenciación.
- Validación rápida en entornos sin GPU: el archivo único de 42,47 MiB corre en CPU con ONNX Runtime, útil para laboratorios con recursos limitados o para despliegues en nodos de cálculo tradicionales.
- Ajuste de corrientes de bobina: el `CurrentSubsolver` matricial-libre con sensibilidades analíticas `dr/dI` permite afinar corrientes sin resoluciones lineales costosas.
- Filtrado previo de familias de frontera: las comprobaciones en grafo de holgura y curvatura con parada temprana descartan configuraciones inviables antes de evaluar el equilibrio.
- Benchmarking reproducible: la combinación de ONNX Opset-20 y cuantización INT8/FP16 permite comparar resultados entre máquinas sin variación por framework.
- Experimentación en investigación de física del plasma: al evitar Jacobianos espaciales y resoluciones de autovalores, reduce la complejidad de implementación para grupos que quieran reproducir o extender el método.

## Benchmarks y rendimiento

Resultados en `dev_val` con equilibrio almacenado DESC (`n = 300`, 8 vCPU con ONNX Runtime):

| Modelo | Tamano | Tracks | Exito estricto `1e-3` [IC 95%] | Media DESC [IC 95%] | `L50` | Linked (all-copy) | CPU ONNX-only (`ms` / `10.8k`) |
|---|---:|---|---:|---:|---:|---:|---:|
| PARIS-Neural-Forward | 42,47 MiB | `fixed_shape`, `variable_shape` | 72,3% [66,8; 77,9] | 0,9288 [0,9091; 0,9462] | 817 | 2/300 | 651 ms (1,96 h) |

Nota de datos: `dev_val` se usó también para ajuste; las proyecciones de CPU cubren solo la inferencia ONNX, excluyendo la puntuación DESC.

## Requisitos de hardware

- VRAM estimada: no aplica para inferencia en CPU; el archivo ONNX ocupa 42,47 MiB. Para ejecución en GPU, la huella sería inferior a 1 GB en FP16 (estimación a partir de ~25,8 M de parámetros), aunque no se publica cifra oficial.
- GPU recomendadas: no disponible; el modelo está diseñado y medido para CPU (8 vCPU con ONNX Runtime).
- Cabe en GPU de consumo: sí, por tamaño (modelo de decenas de millones de parámetros), aunque no hay mediciones publicadas.
- Opciones de despliegue: ONNX Runtime (validado en CPU); otros runtimes ONNX compatibles con Opset-20 no están documentados.
- Latencia y throughput medidos: 651 ms por muestra en 8 vCPU; 1,96 h para 10.800 muestras, solo inferencia ONNX.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos de la misma categoría en la información disponible.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PARIS-Neural-Forward | ~25,8 M (15,86 M + 9,93 M) | no disponible | 72,3% estricto `1e-3` en `dev_val` | MIT | Hugging Face (ONNX) |
| Alternativas de la familia PARIS | no disponible | no disponible | no disponible | no disponible | no disponible |
| Otros modelos de stellarator physics-ML | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modos de frontera truncados por encima de `(5, 9)`: configuraciones con mayor contenido modal quedan fuera del alcance del modelo.
- `dev_val` se utilizó para ajuste, por lo que las métricas publicadas pueden sobreestimar el rendimiento en datos no vistos.
- Las proyecciones de tiempo en CPU (651 ms, 1,96 h) cubren solo la inferencia ONNX y no incluyen la puntuación DESC.
- El dataset de entrenamiento comparte 29 familias de evaluación `loose`/`medium`, lo que reduce la independencia de la evaluación en esas familias.
- Enlace gaussiano muy bajo en `dev_val`: solo 2 de 300 configuraciones quedan enlazadas (all-copy).
- Licencia MIT: permite uso comercial, modificación y redistribución con atribución; no hay restricciones adicionales documentadas.
- No se dispone de información sobre sesgos, idiomas ni casos de produccion fuera del benchmark de stellarator.
- Modelo con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia pública de uso o validación por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/gaspardthrl/coilstellaration-paris-neural-forward
