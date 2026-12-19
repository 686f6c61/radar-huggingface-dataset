# GerardDevlin/dkf-vla

## Resumen

DKF-VLA es un conjunto de módulos de compresión de caché KV para políticas de visión-lenguaje-acción (VLA) orientadas a robótica manipulativa, publicado por el usuario GerardDevlin en Hugging Face. No es un modelo base completo, sino un complemento entrenable que se carga sobre checkpoints congelados de OpenVLA-OFT, π₀ y π₀.₅ para acelerar la inferencia en tareas de manipulación evaluadas en los cuatro suites de LIBERO (spatial, object, goal y 10).

La técnica propuesta, Decoupled KV Folding (DKF), mantiene K=64 de los 512 parches visuales como anclas en el flujo residual congelado y pliega los parches omitidos en las claves pre-RoPE, valores y sesgos de masa logarítmica conservada de esas anclas mediante un estado sombra de K ranuras. Para políticas de flow-matching (π₀ y π₀.₅), el mismo proceso de destilación co-destila la caché KV plegada con un corrector de velocidad de 0,01 M parámetros hasta dos pasos de Euler (S=2).

Su relevancia radica en que reduce el coste computacional de la inferencia VLA sin reentrenar el backbone: los 12 checkpoints publicados suman unos 700 MiB y reportan aceleraciones de hasta 9,49× frente a la inferencia densa nativa en π₀, con precisión media en LIBERO entre 92,35 y 97,25.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Módulo de compresión KV (Decoupled KV Folding) sobre backbones VLA congelados: OpenVLA-OFT, π₀ y π₀.₅ |
| Parametros totales | 23,07 M (módulo DKF para OpenVLA-OFT); 11,35 M (módulo DKF para π₀ y π₀.₅); el backbone base no está incluido |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (checkpoints en `best.pt` de precisión nativa de PyTorch) |
| Idiomas soportados | No disponible (modelo orientado a robótica, no a diálogo multilingüe) |
| Licencia | No disponible |
| Formato de pesos | PyTorch (`best.pt`) más `protocol.json` por suite; repo de 0,7 GB con 12 checkpoints y `SHA256SUMS` |

## Arquitectura y entrenamiento

DKF opera sobre el flujo visual de un VLA: de los 512 parches visuales que entran al backbone congelado, conserva K=64 como anclas y pliega los N−K restantes en las claves pre-RoPE (ΔK), los valores (ΔV) y los sesgos de masa logarítmica conservada (log m_c) de esas anclas, gestionados mediante un estado sombra de K ranuras. El módulo entrenable se limita a esos pesos plegados (88,12 MiB para OpenVLA-OFT y 43,38 MiB para π₀/π₀.₅), que se cargan encima del checkpoint base congelado sin modificarlo.

Para las políticas de flow-matching π₀ y π₀.₅, el mismo pase de destilación co-destila la caché KV plegada junto con un corrector de velocidad de 0,01 M parámetros que reduce la integración a dos pasos de Euler (S=2). No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO; la evaluación se realiza sobre los 500 estados iniciales oficiales por suite de LIBERO (10 tareas × 50 arranques, 2.000 episodios por backbone y 6.000 episodios cerrados en total).

## Capacidades

- Compresión de caché KV para políticas VLA con presupuesto K=64 sobre 512 parches visuales.
- Aceleración de la inferencia en bucle cerrado sobre LIBERO sin reentrenar el backbone.
- Soporte para tres backbones: OpenVLA-OFT, π₀ y π₀.₅, con checkpoints por suite (spatial, object, goal y 10).
- Reducción de pasos de integración en flow-matching (S=2) mediante corrector de velocidad.
- Evaluación reproducible con scripts `eval_oft.py`, `eval_openpi.py`, `benchmark_oft.py` y `benchmark_openpi.py`.
- Verificación de integridad de pesos mediante `SHA256SUMS`.
- No se documentan capacidades de generación de texto libre, tool calling, agentes multi-paso, visión general ni audio; el alcance es exclusivamente robótico.

## Casos de uso

- Manipulación robótica en bucle cerrado sobre LIBERO: el módulo DKF se carga sobre el checkpoint base de cada suite y permite ejecutar los 500 estados iniciales oficiales con la misma precisión que la versión densa, reduciendo el coste por paso.
- Despliegue en robots con GPUs de gama media: al recortar la atención a 64 anclas y acelerar el tronco entre 1,87× y 3,42× según backbone, encaja en entornos donde la inferencia densa de un VLA de 7B no cumple el presupuesto de latencia.
- Evaluación comparativa de políticas VLA: los scripts `eval_oft.py` y `eval_openpi.py` permiten alternar `--mode dkf` y `--mode dense` para medir el impacto de la compresión sobre la tasa de éxito.
- Auditoría de latencia en GPU aislada: `benchmark_oft.py` y `benchmark_openpi.py` reportan latencia mediana batch-1 con CUDA-Graph y modo eager, útil para decidir el modo de ejecución en producción.
- Investigación en compresión de atención para VLA: el código y los checkpoints sirven como referencia reproducible para estudiar el plegado de parches visuales en claves y valores pre-RoPE.
- Integración en pipelines de robótica con OpenPI: los checkpoints de π₀ y π₀.₅ se cargan sobre `pi0_libero_pytorch` y `pi05_libero_pytorch`, lo que facilita sustituir la inferencia densa por DKF sin cambiar el runtime.
- Smoke tests rápidos en CI: con `--states-end 1` se ejecuta un test de 10 episodios (1 arranque por tarea) para validar la instalación antes de lanzar la evaluación completa.

## Benchmarks y rendimiento

Resultados en LIBERO sobre 500 estados iniciales oficiales por suite (2.000 episodios por backbone):

| Backbone | Presupuesto | Params | Tamaño | Spatial | Object | Goal | Long | Media | Prec. rel. | Aceleración tronco (Graph / Eager) |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| OpenVLA-OFT | K=64 | 23,07 M | 88,12 MiB | 98,60 | 98,60 | 97,40 | 92,80 | 96,85 | 99,90 % | 1,87× / 1,97× |
| π₀ | K=64, S=2 | 11,35 M | 43,38 MiB | 96,40 | 98,40 | 92,80 | 81,80 | 92,35 | 99,19 % | 3,34× / 3,27× (9,49× vs. nativo) |
| π₀.₅ | K=64, S=2 | 11,35 M | 43,38 MiB | 98,60 | 99,20 | 97,80 | 93,40 | 97,25 | 100,52 % | 2,70× / 3,42× (7,92× vs. nativo) |

La aceleración se mide como latencia mediana batch-1 en una A800 ociosa comparando CUDA-Graph frente a Graph/Eager; para π₀ y π₀.₅ se indica entre paréntesis la comparación de Graph DKF frente a Eager Dense nativo.

## Requisitos de hardware

- VRAM de inferencia: no disponible de forma explícita; depende del backbone base congelado (OpenVLA-OFT, π₀ o π₀.₅) más el módulo DKF (88,12 MiB o 43,38 MiB).
- GPU de referencia para las mediciones: NVIDIA A800 en estado ocioso, con CUDA-Graph y modo eager.
- GPU recomendadas: no se especifican más allá de la A800 usada en los benchmarks; el requisito real lo marca el backbone VLA subyacente.
- Encaje en GPU de consumo: no disponible; no se aportan datos para RTX 4090 ni similares.
- Opciones de despliegue: entorno Linux/CUDA con PyTorch 2.x, el paquete `dkf-vla` instalado con `pip install -e . --no-build-isolation --no-deps`, LIBERO en `PYTHONPATH` y los runtimes de OpenVLA-OFT u OpenPI según el backbone.
- Latencia y throughput: aceleraciones de tronco de 1,87× a 3,42× (Graph/Eager) y hasta 9,49× frente a denso nativo en π₀; no se publican valores absolutos de latencia ni throughput.

## Comparativa con modelos similares

| Modelo | Tipo | Params del módulo | Contexto | Rendimiento LIBERO | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| DKF-VLA (OpenVLA-OFT) | Módulo de compresión KV | 23,07 M | No disponible | 96,85 media | No disponible | Hugging Face, 12 checkpoints |
| DKF-VLA (π₀) | Módulo de compresión KV | 11,35 M | No disponible | 92,35 media | No disponible | Hugging Face, 12 checkpoints |
| DKF-VLA (π₀.₅) | Módulo de compresión KV | 11,35 M | No disponible | 97,25 media | No disponible | Hugging Face, 12 checkpoints |
| Alternativas externas | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

No se han identificado en la información proporcionada modelos comparables de la misma categoría (compresión KV para VLA); la comparación se limita a los tres backbones soportados por el propio proyecto.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar el uso comercial ni la redistribución de los checkpoints.
- El repositorio no incluye los backbones base; es obligatorio descargar por separado los checkpoints congelados de OpenVLA-OFT, `pi0_libero_pytorch` y `pi05_libero_pytorch`.
- Los resultados se limitan a LIBERO (entornos simulados de manipulación); no hay evidencia publicada de transferencia a robots reales.
- No se documentan sesgos, tasas de alucinación ni comportamiento fuera de las tareas LIBERO.
- El módulo está especializado por suite (spatial, object, goal, 10): no es un checkpoint único que cubra todas las tareas.
- Requiere entornos Linux/CUDA separados para OpenVLA-OFT y OpenPI, con LIBERO y el runtime de la política en `PYTHONPATH`, lo que añade complejidad de despliegue.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay validación externa de la comunidad.
- No se especifican requisitos de VRAM ni latencias absolutas, por lo que el dimensionamiento en producción debe medirse directamente.

## Enlaces

- Hugging Face: https://huggingface.co/GerardDevlin/dkf-vla
- LIBERO (entorno de evaluación): https://github.com/Lifelong-Robot-Learning/LIBERO
- PyTorch: https://pytorch.org/
- No se han encontrado en la información disponible enlaces a paper, blog, demo ni repositorio del proyecto DKF-VLA.
